# AMMP: plan after the -01

The plan `/step-loop:step` runs. Each step below is a brief: what must be true when
the step is done. How to build it is the planner's job, written to
`steps/NN-<slug>.md`. The loop's settings are in `STEP-LOOP.md`.

The -01 revision (steps 01 to 22) is complete; its plan, step plans, ledger and
count are in `revision/`, and its decisions in `revision/DESIGN.md` section 2 stay
in force unless a row below changes one.

## Status

| Step | Title | Depends on | Tier | Status |
|---|---|---|---|---|
| 01 | <Title of the first step> | — | | todo |

Tier is `full` (the default, if empty), `lite` (the implementer plans; a reduced
verifier checks) or `trivial` (documentation only; no verifier). A lighter step
that turns out bigger moves to `full` by itself; only the operator sets a lighter
tier, though the loop may suggest one when they are present.

Status is `todo`, `done`, or `parked` (set in dark mode when a step needs the
operator; the operator sets it back to `todo`). A step inserted later takes a letter suffix (`07a`) so
existing numbers never move. Only the operator adds a row.

## Decisions

The operator's decisions for this plan. No agent changes a row. A row marked
`ASSUMED` was proposed by an agent and is not yet confirmed; no step starts while
one remains. The operator confirms a row by replacing `ASSUMED` with
`DECIDED <date>`. In dark mode (`/step-loop:dark`) the loop may take an `ASSUMED`
row as written and mark it `DARK <date>`; it is in force, but no step starts on it
outside dark mode until the operator reviews it (`/step-loop:dark off`).

| Id | Decision | Status |
|---|---|---|
| D1 | Steps merge into `rev-01`; `main` is promoted by the operator only. | DECIDED 2026-12-23 |
| D2 | A step merges only on green CI (`ci: required`). | DECIDED 2026-12-23 |
| D3 | A step never edits `.github/`, `spec/` or `CLAUDE.md`; the orchestrator edits CLAUDE.md with the operator's approval. | DECIDED 2026-12-23 |
| D4 | `revision/` stays as the -01's record; this root plan holds the work after it. `revision/DESIGN.md` section 2 (D1 to D14) stays in force. | DECIDED 2026-12-23 |
| D5 | A step whose brief says `Merge: operator` stops with its pull request open; any step that changes a normative sentence is `Merge: operator` unless the operator says otherwise. | DECIDED 2026-12-23 |

## The count

The orchestrator appends one line to `COUNT.jsonl` in each step's commit:

    {"step": "01", "title": "<Title>", "rounds": 1, "verdicts": ["PASS"],
     "stops": [], "human_items": 0, "dark_items": 0, "tier": "full", "escalated": null,
     "started": "<UTC time>", "finished": "<UTC time>",
     "tokens": {"planner": null, "implementer": null, "verifier": null}}

It is written on one line. `rounds` counts verify rounds. `stops` lists each stop
with its reason. `human_items` counts everything that went to the operator for the
step, including stops after the pull request is open (red CI, a host check). A fix
after red CI is a further verify round and updates this line in its own commit. `tokens` sums each
role's dispatches across rounds (two verifier rounds add up). `dark_items` counts the choices the loop took for the step in
dark mode. A token count the runtime does not report is `null`.

## Conventions for every step

- **The gate is the `gate` in `STEP-LOOP.md`** and it must pass with nothing
  loosened: no skipped, deleted or weakened test, and no existing test edited
  unless the brief names it. One test suite at a time.
- **Every acceptance criterion has a check that would fail if the behaviour were
  removed.** Assert the property, not the presence of a mechanism. A check that
  only exercises a fake proves nothing.
- **Mutation-test the guard, on a copy** in a scratch directory, never in this
  checkout.
- **Faked and real are stated.** Each step's plan says, for each criterion, whether
  its proof is against a fake or the real thing.
- **Stay inside the step.** Leave later steps' work alone even when it would be
  easy to do now.
- **Documentation moves with the code.** A change a user can see updates the
  document that describes it.
- **The wire changes in `schemas/` and `fixtures/` in the same step as the prose**
  (WORKFLOWS.md), each change pinned by a `valid/` and an `invalid/` fixture.

---

## Step 01: <Title of the first step>

**Goal.** <What is true when the step is done, in one sentence.>

**Merge.** auto | operator

**Build.** <The files or parts the step adds.>

**Acceptance.**
- <A criterion that a check can prove.>
