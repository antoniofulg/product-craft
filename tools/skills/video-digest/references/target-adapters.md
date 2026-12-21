# Target Adapters & Verification Matrices

Choose the adapter that matches the active workspace in **Phase 0**, apply its
implementation rules in **Phase 4**, and run its verification suite in
**Phase 6**.

---

## Adapter A — Skill-Package Repository (e.g., `product-craft`)

**Detection signals:** `skills/*/SKILL.md` directories, optionally `shared/` +
`shared/manifest.json`, `scripts/sync_shared.py`, `scripts/validate_package.py`,
`evals/trigger-queries.json`, `evals/scenarios.md`.

### Implementation Rules
1. **Shared sources first (when `shared/` exists):** Edit shared references
   only in `shared/`, never in generated copies inside
   `skills/<name>/references/`. Update `shared/manifest.json` when adding a new
   shared reference, then run `python3 scripts/sync_shared.py` at the end of
   Phase 4 (and after any Phase 5 shared fixes).
2. **Self-contained installs:** Keep every link inside `skills/<name>/` pointing
   within that skill folder. A shared module synced to multiple skills may only
   link to sibling files present in **every** consumer skill.
3. **Single-line frontmatter & additive triggers:** Keep `name` and
   `description` as single-line YAML fields matching the repo validator (avoid
   unquoted `: ` in descriptions). Only add discovery phrases — never drop
   active trigger phrases without checking `evals/trigger-queries.json` (when
   present).
4. **First-hop protections:** Keep task-critical safety rails and routing rules
   inline in `SKILL.md` or the primary reference loaded for that task.
5. **Protect regression fixes:** Before deleting or softening existing rules,
   apply the repo's regression check (e.g., `AGENTS.md` / `evals/scenarios.md`
   when present). Remember that package validators check fixture structure, not
   model behavior.
6. **File & metadata budgets:** Stay within the repo's limits (e.g.,
   `SKILL.md <= 300` lines soft, references `<= 46,080 B` soft, `description`
   `<= 980` chars soft / `<= 1024` chars **hard**) by splitting cleanly into
   modular references — never by stripping observable failure criteria.
7. **Attribution, evals, scripts & release docs (when present in the repo):**
   - Record source URL, date, license/ideas-only note, and rejected items in
     each touched skill's `SOURCES.md` (scrubbing any local filesystem paths).
   - If adding helper scripts or adapted license notices to a public skill,
     update the repo's validator registries (e.g., `REQUIRED_SCRIPTS` /
     `REQUIRED_LICENSES` in `scripts/validate_package.py`) if used.
   - Add positive/negative trigger queries and internal route evals in
     `evals/trigger-queries.json`.
   - Add realistic synthetic regression cases (including negative controls for
     defaults and hard floors) in `evals/scenarios.md` with zero private client
     details.
   - Bump affected skill versions (`SKILL.md`, `README.md`, `CHANGELOG.md`) when
     preparing a release.
   - Keep internal maintainer skills outside `skills/` and `.agents/skills/`
     (e.g., under `tools/skills/` registered via `.agents/skills.json`) so
     default `npx skills add . --list` exposes only public packages.

### Phase 6 Verification Suite (Run All Applicable)
1. **Package integrity, copy-drift & budget audit (run BEFORE any extra sync so
   accidental edits to generated copies are caught rather than silently
   overwritten):**
   `python3 -I scripts/validate_package.py --audit`
   *(If `shared/` was edited in Phase 4/5, `sync_shared.py` should already have
   run at the end of that phase.)*
2. **Private-term leak guard (when `.leak-terms` exists):**
   - Run `python3 -I scripts/leak_guard.py --all` (scans **tracked** files).
   - Because Phase 6 stops before staging/committing, `--all` skips newly
     created **untracked** files. Also scan every new untracked text file
     (`git ls-files --others --exclude-standard`) against `.leak-terms` (or
     re-run `python3 -I scripts/leak_guard.py --staged` right after
     user-approved staging), and report any unscanned untracked files.
3. **Public installer discovery (verify only intended public skills appear):**
   `npx skills add . --list`
4. **Programmatic GFM `#anchor` check across all touched `.md` files** (not just
   `shared/` and `skills/`, also `AGENTS.md`, `README.md`, `evals/`,
   `tools/skills/`): verify every relative Markdown link with a `#anchor`
   fragment and every same-file `#anchor` link resolves to an actual
   GitHub-Flavored Markdown heading slug (`validate_package.py` verifies file
   paths but ignores URL fragments).
5. **JSON & helper unit tests (when present):** verify
   `evals/trigger-queries.json` parses cleanly and run all repo helper tests
   (e.g., `python3 -I scripts/test_validate_package.py`,
   `python3 -I scripts/test_leak_guard.py`, and any skill script test suites).
6. **Workspace cleanliness:**
   `git status --short && git diff --stat`

---

## Adapter B — General Software, Docs, or Playbook Repository

**Detection signals:** Codebase, docs site, `docs/`, `AGENTS.md`, `CLAUDE.md`,
playbooks, prompts, or templates without `skills/*/SKILL.md` packaging.

### Implementation Rules
1. Match the repository's existing architecture and tone (ADRs, runbooks,
   guidelines, prompts, modules, or tests).
2. Prefer small, composable modules/docs over one giant dump; link new playbooks
   from the project's existing index (`README.md`, `AGENTS.md`, or docs TOC).
3. When video techniques translate into code or automation, write unit/regression
   tests proving the new behavior and edge-case guards.
4. Keep ideas rewritten in original project terms; cite the video URL and author
   in the ADR/doc header or changelog (never local filesystem paths).

### Phase 6 Verification Suite (Run All Applicable)
1. Project build, typecheck, linter, and test suite (e.g., `npm test`, `pytest`,
   `cargo test`, `go test ./...`).
2. Internal Markdown link & `#anchor` check on all modified and newly created
   docs.
3. Secret / private-term check across both modified and new untracked files.
4. `git status --short && git diff --stat` (when in a git repo).

---

## Adapter C — Standalone Research / Digest-Only Mode

**Detection signals:** User requested digest only (`digest-only`), or no target
repository files should be modified.

### Deliverable Rules
1. Still run Phases 0–3: full transcript read (chunked if large), 5-way triage,
   and parallel specialist audit when the video is `>= 10 min` (single pass for
   `< 10 min`).
2. Save a single clean **Digest & Actionable Playbook** in the harness artifact
   directory (or `<scratch_dir>/digest-<slug>.md` — never as an untracked file
   in the target repo root) containing:
   - Video metadata & timestamped coverage table
   - Distilled frameworks rewritten operationally (rules, checklists, examples)
   - Explicit `Rejected / Caveats` section with hard-floor explanations
   - Concrete next-step backlog ready to apply to any target project later.
3. Verify zero unintended workspace modifications (`git status --short` when in
   a git repo).
