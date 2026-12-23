---
# step-loop settings for this repository. This is the operator's file: no step,
# and no agent of the loop, edits it. /step-loop:step stops if it changes during a run.
step_loop: 1
gate: "python3 fixtures/validate.py && make -C draft"
focused_test: ""
integration_branch: rev-01
protected_branch: main
ci: required
issues: false
commit_title: "step <NN>: <Title>"
pr_title: "step <NN>: <Title>"
issue_trailer: ""
read_only_paths:
  - .github/
  - spec/
  - CLAUDE.md
rules_file: CLAUDE.md
docs_that_move:
  - README.md
  - CLAUDE.md (version table; edited by the orchestrator with the operator's approval)
  - CONFORMANCE.md
  - draft/README.md
  - CONTRIBUTING.md
  - IMPLEMENTING.md
  - WORKFLOWS.md
  - the changes appendix of each draft (core and companion)
regenerate:
  - "make -C draft"
  - "python3 site/build_site.py"
  - "node site/tools/gen_validator_schemas.mjs"
  - "python3 fixtures/peer-signed/make_cases.py"
operator_decisions:
  - revision/DESIGN.md section 2
  - CLAUDE.md, "Posture" (the counsel gates)
  - each step plan's "Operator answers" section
process_limit: null
suite_end_markers:
  - "fixtures checked, 0 unexpected."
  - "RFC 8032 vectors ok, 0 unexpected."
models:
  planner: opus
  implementer: opus
  verifier: opus
  verifier_lite: opus
tier_limits: {lines: 150, files: 6}
trivial_paths: []
test_paths:
  - "fixtures/**"
  - "draft/tools/check_*.py"
  - "site/tools/test_validator.mjs"
fingerprint_ignored_paths: []
unattended_log: decisions/
---

# Step loop: settings for this repository

These settings are read by the `step-loop` plugin's `/step-loop:step` skill and its
planner, implementer and verifier. They can add rules to the loop, never loosen it.

## Sandbox rules

- This runs in a sandbox where `.git/config`, `.github/workflows/` and `.claude/`
  are read-only. Push with `git push origin <branch>`, never with `-u`, and never
  run a command that writes git config. A "could not write config" warning after
  a fetch, pull or merge is harmless.
- Pass `-R` with the `owner/name` of `origin` to every `gh` command. Merges are
  squash merges.
- **Never run `kdrfc`.** When it cannot run a local xml2rfc it sends the XML to an
  outside service. The toolchain is xml2rfc 3.34.1 and Python 3.11 or later.
- No network access beyond `gh` on this repository, unless the operator approves a
  specific check in the session.
- Never hand-edit `dist/` or `docs/`: `make -C draft` and
  `python3 site/build_site.py` write them. Never edit the frozen files in `spec/`.
- Nothing is submitted to the IETF, and `ipr`, `submissionType`, `category` and
  the author list never change (CLAUDE.md, "Posture"). Shipped text names no
  reviewers and no other products, and carries no host paths or personal
  identifiers.
- One gate run at a time.

## Platform caveats

- Without network access, reference details (RFC titles, section numbers, outside
  drafts) are reported as unverified unless the operator approved a check.
- CI also checks that `dist/` equals its source and that the build is
  reproducible (`make -C draft reproducible`); a local run covers these only if
  the step runs them.

## Notes

Stricter rules carried over from the -01 loop (`revision/`):

- **Operator merges.** A step whose brief in `PLAN.md` says `Merge: operator`
  stops with its pull request open and green; the operator merges it. Any step
  that changes a normative sentence of either draft is `Merge: operator` unless
  the operator says otherwise.
- **The ledger.** Every added, removed or changed normative (BCP 14) sentence gets
  a row in `revision/ledger.md`, judged by the interop test in
  `revision/DESIGN.md` section 3. `make -C draft normdiff BASE=<ref>` lists them.
- **Coverage.** Every normative sentence is classified in `draft/coverage.toml`
  or `draft/peer/coverage.toml`; never add an unclassified entry.
- **Length.** The core stays at or under 24,000 words (D1).
- **`IMPLEMENTING.md`** keeps its section numbers, adds new sections at the end,
  and carries no uppercase BCP 14 keyword.
- **CLAUDE.md** is edited only by the orchestrator, with the operator's approval
  in the session.
- The -01 revision's plan, step plans, ledger and count stay in `revision/` as its
  record. The root `PLAN.md`, `steps/` and `COUNT.jsonl` are for work after it.
