#!/usr/bin/env python3
"""Unit tests for scripts/leak_guard.py (pure functions; no git calls)."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]


def load_guard():
    # `python3 -I` omits the script directory from sys.path, so load by path.
    spec = spec_from_file_location("leak_guard", ROOT / "scripts" / "leak_guard.py")
    module = module_from_spec(spec)
    sys.modules["leak_guard"] = module
    spec.loader.exec_module(module)
    return module


guard = load_guard()


class ParseTermsTests(unittest.TestCase):
    def test_comments_blank_lines_and_short_terms(self):
        terms = guard.parse_terms("# note\n\nacme-internal\nabc\n")
        self.assertEqual([label for label, _ in terms.patterns], ["acme-internal"])
        self.assertEqual(terms.skipped, ["abc"])

    def test_regex_and_invalid_regex(self):
        terms = guard.parse_terms("/cust-\\d{6}/\n/([unclosed/\n")
        self.assertEqual([label for label, _ in terms.patterns], ["/cust-\\d{6}/"])
        self.assertEqual(terms.skipped, ["/([unclosed/"])

    def test_exemptions_are_kept_apart(self):
        terms = guard.parse_terms("!acme-internal-demo\nacme-internal\n")
        self.assertEqual(len(terms.exemptions), 1)
        self.assertEqual(len(terms.patterns), 1)


class ScanLineTests(unittest.TestCase):
    def setUp(self):
        self.terms = guard.parse_terms("northwind\n/cust-\\d{6}/\n!northwind-sample\n")

    def test_whole_word_case_insensitive(self):
        self.assertEqual(guard.scan_line("the Northwind rollout", self.terms), "northwind")

    def test_no_match_inside_a_longer_word(self):
        self.assertIsNone(guard.scan_line("northwinds and renorthwind", self.terms))

    def test_hyphenated_neighbor_is_a_different_word(self):
        self.assertIsNone(guard.scan_line("see northwind-labs for details", self.terms))

    def test_regex_term(self):
        self.assertEqual(guard.scan_line("id cust-004211 failed", self.terms), "/cust-\\d{6}/")

    def test_exemption_covers_only_its_own_span(self):
        self.assertIsNone(guard.scan_line("uses northwind-sample data", self.terms))
        self.assertEqual(
            guard.scan_line("northwind-sample came from northwind", self.terms), "northwind"
        )

    def test_clean_line(self):
        self.assertIsNone(guard.scan_line("a synthetic booking app", self.terms))


class AddedLinesTests(unittest.TestCase):
    DIFF = "\n".join(
        [
            "diff --git a/evals/scenarios.md b/evals/scenarios.md",
            "--- a/evals/scenarios.md",
            "+++ b/evals/scenarios.md",
            "@@ -10,0 +11,2 @@ heading",
            "+first added",
            "+second added",
            "@@ -20 +22 @@",
            "-removed line",
            "+replacement",
            "diff --git a/old.md b/old.md",
            "--- a/old.md",
            "+++ /dev/null",
            "@@ -1 +0,0 @@",
            "-gone",
        ]
    )

    def test_paths_and_line_numbers(self):
        self.assertEqual(
            guard.added_lines(self.DIFF),
            [
                ("evals/scenarios.md", 11, "first added"),
                ("evals/scenarios.md", 12, "second added"),
                ("evals/scenarios.md", 22, "replacement"),
            ],
        )

    def test_removed_lines_and_deleted_files_are_ignored(self):
        texts = [text for _, _, text in guard.added_lines(self.DIFF)]
        self.assertNotIn("removed line", texts)
        self.assertNotIn("gone", texts)


class ScanLinesTests(unittest.TestCase):
    def test_reports_where_and_line(self):
        terms = guard.parse_terms("northwind\n")
        hits = guard.scan_lines("msg", enumerate(["ok", "northwind here"], 1), terms)
        self.assertEqual(hits, [guard.Hit("msg", 2, "northwind")])


if __name__ == "__main__":
    unittest.main()
