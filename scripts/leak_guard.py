#!/usr/bin/env python3
"""Block private terms from reaching a commit.

Eval cases and source notes in this repository must not carry private project
details. This guard reads a local, untracked term list and fails when a term
appears in the lines being committed, in a commit message or in tracked files.

Term list: `.leak-terms` at the repository root (gitignored), one entry a line.

    # comment
    acme-internal          plain term: whole word, case-insensitive, 4+ chars
    /cust-\\d{6}/           regular expression between slashes
    !acme-internal-demo    exemption: a line is not reported for a match that
                           lies inside this longer, allowed term

Usage:
    python3 -I scripts/leak_guard.py --staged          # added lines in the index
    python3 -I scripts/leak_guard.py --all             # every tracked text file
    python3 -I scripts/leak_guard.py --message <file>  # a commit message file

Exit 0 when clean or when no term list exists, 1 on a hit, 2 on a usage error.
Standard library only; it runs `git` and reads files, nothing else.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path
from typing import Iterable, List, NamedTuple, Optional, Sequence, Tuple

ROOT = Path(__file__).resolve().parents[1]
TERMS_FILE = ".leak-terms"
MIN_TERM_CHARS = 4
MAX_FILE_BYTES = 2_000_000


class Terms(NamedTuple):
    patterns: List[Tuple[str, "re.Pattern[str]"]]
    exemptions: List["re.Pattern[str]"]
    skipped: List[str]


class Hit(NamedTuple):
    where: str
    line_no: int
    label: str


def parse_terms(text: str) -> Terms:
    patterns: List[Tuple[str, "re.Pattern[str]"]] = []
    exemptions: List["re.Pattern[str]"] = []
    skipped: List[str] = []
    for raw in text.splitlines():
        entry = raw.strip()
        if not entry or entry.startswith("#"):
            continue
        if entry.startswith("!"):
            term = entry[1:].strip()
            if term:
                exemptions.append(re.compile(re.escape(term), re.IGNORECASE))
            continue
        if len(entry) >= 3 and entry.startswith("/") and entry.endswith("/"):
            try:
                patterns.append((entry, re.compile(entry[1:-1], re.IGNORECASE)))
            except re.error:
                skipped.append(entry)
            continue
        if len(entry) < MIN_TERM_CHARS:
            skipped.append(entry)
            continue
        word = r"(?<![\w-])" + re.escape(entry) + r"(?![\w-])"
        patterns.append((entry, re.compile(word, re.IGNORECASE)))
    return Terms(patterns, exemptions, skipped)


def scan_line(line: str, terms: Terms) -> Optional[str]:
    """Return the label of the first term found in the line, or None."""
    allowed = [m.span() for ex in terms.exemptions for m in ex.finditer(line)]
    for label, pattern in terms.patterns:
        for match in pattern.finditer(line):
            start, end = match.span()
            if any(a <= start and end <= b for a, b in allowed):
                continue
            return label
    return None


def scan_lines(where: str, numbered: Iterable[Tuple[int, str]], terms: Terms) -> List[Hit]:
    hits = []
    for line_no, line in numbered:
        label = scan_line(line, terms)
        if label is not None:
            hits.append(Hit(where, line_no, label))
    return hits


def added_lines(diff: str) -> List[Tuple[str, int, str]]:
    """Parse `git diff -U0` output into (path, new line number, text) for added lines."""
    out: List[Tuple[str, int, str]] = []
    path = ""
    line_no = 0
    for line in diff.splitlines():
        if line.startswith("+++ "):
            target = line[4:].strip()
            path = "" if target == "/dev/null" else target[2:] if target.startswith("b/") else target
        elif line.startswith("@@"):
            match = re.match(r"@@ -\d+(?:,\d+)? \+(\d+)", line)
            line_no = int(match.group(1)) if match else 0
        elif line.startswith("+") and not line.startswith("+++"):
            if path:
                out.append((path, line_no, line[1:]))
            line_no += 1
    return out


def git(args: Sequence[str]) -> str:
    done = subprocess.run(
        ["git", *args], cwd=ROOT, check=True, capture_output=True, text=True, errors="replace"
    )
    return done.stdout


def load_terms() -> Optional[Terms]:
    path = ROOT / TERMS_FILE
    if not path.is_file():
        return None
    return parse_terms(path.read_text(encoding="utf-8", errors="replace"))


def collect_hits(args: argparse.Namespace, terms: Terms) -> List[Hit]:
    hits: List[Hit] = []
    if args.staged:
        diff = git(["diff", "--cached", "-U0", "--no-color", "--diff-filter=ACMR"])
        for path, line_no, text in added_lines(diff):
            label = scan_line(text, terms)
            if label is not None:
                hits.append(Hit(path, line_no, label))
    if args.all:
        for rel in git(["ls-files"]).splitlines():
            path = ROOT / rel
            if not path.is_file() or path.stat().st_size > MAX_FILE_BYTES:
                continue
            data = path.read_bytes()
            if b"\0" in data[:8000]:
                continue
            lines = data.decode("utf-8", errors="replace").splitlines()
            hits.extend(scan_lines(rel, enumerate(lines, 1), terms))
    if args.message:
        message = Path(args.message).read_text(encoding="utf-8", errors="replace")
        lines = [line for line in message.splitlines() if not line.startswith("#")]
        hits.extend(scan_lines("commit message", enumerate(lines, 1), terms))
    return hits


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--staged", action="store_true", help="scan added lines in the index")
    parser.add_argument("--all", action="store_true", help="scan every tracked text file")
    parser.add_argument("--message", metavar="FILE", help="scan a commit message file")
    args = parser.parse_args(argv)
    if not (args.staged or args.all or args.message):
        parser.print_usage(sys.stderr)
        return 2

    terms = load_terms()
    if terms is None:
        print(f"leak guard: no {TERMS_FILE} file, nothing checked", file=sys.stderr)
        return 0
    for entry in terms.skipped:
        print(f"leak guard: skipped entry (too short or invalid): {entry}", file=sys.stderr)

    hits = collect_hits(args, terms)
    for hit in hits:
        print(f"{hit.where}:{hit.line_no}: private term matched: {hit.label}")
    if hits:
        print(
            f"leak guard: {len(hits)} line(s) carry a term from {TERMS_FILE}. "
            "Rewrite them with synthetic details, or add a '!' exemption if the match is intended.",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
