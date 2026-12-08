---
description: Run the plan → implement → verify loop for steps of revision/PLAN.md, using the step-planner, step-implementer and step-verifier agents. Each verified step goes to the `rev-01` branch through a pull request; a step whose Merge column says `auto` is merged once CI is green, a step marked `operator` stops with its pull request open for the editor.
argument-hint: "[step number, e.g. 06; omit for the next todo step] [--one]"
---

Run the revision loop starting at step $ARGUMENTS of `revision/PLAN.md`. If no
step number is given, start at the first `todo` step in the status table whose
dependencies are all `done`. You are the orchestrator: you dispatch the three
agents and decide what happens between them. You do not plan, implement, or
verify a step yourself, because the loop depends on those three roles having
separate contexts.

By default this is an outer loop: each step that passes and is merged into
`rev-01` is followed by the next step. With `--one`, run a single step and stop
after it.

Never edit anything under `.claude/` as part of a step. The loop does not change
itself.

**The gate** is `python3 fixtures/validate.py && make -C draft`. It must pass
before and after every step. Below, "the gate" means that command.

## Rules that hold for the whole run

- **One repository.** Work out `REPO` as the `owner/name` of `origin`
  (`git remote get-url origin`) and pass `-R "$REPO"` to every `gh` command. Never
  push to, or open a pull request against, any other repository.
- **`main` is never touched.** Nothing is pushed to it and nothing is merged into
  it. Promoting `rev-01` to `main` is the operator's act.
- **Never force-push, never amend a pushed commit, and never merge a pull request
  whose checks are not green.**
- **Never merge a step whose Merge column says `operator`.** Open its pull
  request and stop; the operator merges it or asks for changes.
- **Nothing is published outward.** No push to any other remote, no release, no
  Internet-Draft submission, no package upload, no message to anyone but the
  operator in this session. Submitting a revision to the IETF is the editor's act
  on the owner's decision (CLAUDE.md, "Posture").
- **A model's refusal is a stop.** If a worker refuses a task on policy grounds, do
  not rephrase it and do not hand it to another worker. Stop the loop and bring the
  refusal to the operator.
- **`.github/` and `.claude/` are not edited by a step.** A step that needs a
  workflow change ships it as `revision/steps/NN-<slug>.<name>.patch`, stops with
  the pull request open, and gives the operator the exact commands to apply and
  push it (a "host action").
- **`.git/config` may be read-only in this sandbox.** Push with an explicit remote
  and branch (`git push origin step-NN-<slug>`), never with `-u`, and never run a
  command that writes git config.
- Follow this session's own rules for commit attribution lines.

## Before the first step of a run

1. The working tree is clean. If there are uncommitted changes you did not expect,
   stop and ask.
2. `git fetch origin`. Check out `rev-01`. If `origin` has no `rev-01` branch yet,
   stop and tell the operator to push it. If it has one, fast-forward the local
   branch to it; if that is not a fast-forward, stop and ask.
3. `gh auth status` succeeds and `gh repo view -R "$REPO"` works. If not, stop and
   tell the operator what to set up.
4. `xml2rfc --version` reports the pinned version (`draft/README.md`), and the gate
   passes on `rev-01`. If either fails, stop: the loop does not start on a red or
   unverifiable baseline. Report what failed.
5. Read `revision/DESIGN.md` section 2. If any row is still marked `ASSUMED`, stop
   and ask the operator to confirm or change it before the first step.

## For each step

Read the status table and the step's brief in `revision/PLAN.md`. If a step it
depends on is not `done`, stop and say so. Create the step's branch from the
current `rev-01`: `step-NN-<slug>`, the slug being a few lowercase words from the
title. Note the time the step started.

1. **Plan.** Dispatch `step-planner` with the step number. When it returns, read
   `revision/steps/NN-<slug>.md`. If the planner reports that the step cannot be
   done as briefed, or made a decision that changes what the operator decided in
   `revision/DESIGN.md` section 2, stop the loop and put that to the operator
   before implementing. When the operator answers a question, append an "Operator
   answers (date)" section to the step's plan before implementing, so that the
   implementer and the verifier see the decision.
2. **Implement.** Dispatch `step-implementer` with the step number and the plan's
   path. If it stops because the plan is wrong, send its findings back to a
   `step-planner` to revise the plan, then implement again. If you add scope of your
   own, have the implementer record it in the plan under "Orchestrator additions"
   so the verifier knows it was approved.
3. **Verify.** Record a fingerprint of the working tree, then dispatch
   `step-verifier` with the step number and the plan's path. Do not pass it the
   implementer's reply or your own view of the work. When it returns, take the
   fingerprint again; if it changed, the read-only verifier changed something, and
   that is a failed round whatever its verdict says.

       fp() { { git status --porcelain=v1 -uall; git diff HEAD; \
                git ls-files -o --exclude-standard -z | xargs -0 sha256sum; } | sha256sum; }

4. **On `VERDICT: FAIL`,** send the blocking findings to the implementer, by
   continuing the same agent if it is still addressable, otherwise to a new one,
   then verify again with a fresh verifier. After four failed rounds, stop the loop
   and bring the findings to the operator.
5. **On `VERDICT: PASS`:**
   - Read the diff once yourself for two things only: documentation the step should
     have updated and did not (README, CLAUDE.md's version table, CONFORMANCE.md,
     `draft/README.md`), and ledger rows that are missing for a normative sentence
     the diff changes. Send anything you find back through step 4; do not fix it
     yourself.
   - Set the step to `done` in the status table.
   - Append one line to `revision/COUNT.jsonl` for the step (format in
     `revision/PLAN.md`, "The count").
   - Commit everything as one commit titled `step NN: <Title>`, using the title
     from the status table.
   - Push the step branch (`git push origin step-NN-<slug>`) and open a pull
     request: `gh pr create -R "$REPO" --base rev-01 --head step-NN-<slug>
     --title "step NN: <Title>"`, with the verifier's report as the body, followed
     by this step's rows of `revision/ledger.md` if it has any.
   - **Wait for CI** on the pushed commit. Poll
     `gh run list -R "$REPO" --commit <sha>` until runs appear, for at most five
     minutes. If none appear, stop and tell the operator that no workflow ran for
     the commit; do not merge. Then wait for every run, not only one:
     `gh run watch -R "$REPO" <id> --exit-status` for each.
   - If any run fails, stop the loop, leave the pull request open, and bring the
     failure to the operator. Do not start the next step on a red build. If the fix
     belongs to this step, it goes in as a second commit on the pull request.
   - **If the step's Merge column is `operator`,** stop the loop here with the
     pull request open and green. Report it (step 6) and tell the operator that the
     next step waits for them to merge this one. A later `/step` run picks up once
     the step's pull request is merged; set its row to `done` only in the commit
     that the operator merges.
   - **If it is `auto`,** merge on green:
     `gh pr merge -R "$REPO" <number> --squash --delete-branch`. Then check out
     `rev-01` and fast-forward it from `origin` (`git pull --ff-only origin rev-01`).
     If that is not a fast-forward, stop and ask.
6. **Report and continue.** Give the operator a short report for the step: the
   verdict, the pull request, the CI result, the word counts before and after, the
   number of ledger rows by outcome, the verifier's notes, and the unverified
   items. Then, unless `--one` was given or the step was `operator`, move on to the
   next step: the first `todo` row in the status table whose dependencies are all
   `done`. Stop when no such step remains.

Stop the loop early for anything that needs the operator: a decision from the planner
that changes `revision/DESIGN.md` section 2, four failed verify rounds, a red or
absent CI run, a host action, a model's refusal, an `operator` step's pull request,
a step that cannot be verified without something this machine lacks and the plan
does not cover, or the operator asking to stop. When the loop ends, say why it
ended and which steps are now unblocked.

**Unattended running.** Only if the operator says in this session that they are
away: for a planner's question that is not on the stop list above, take the
planner's recommended option, and log the question, the options and the choice in
`decisions/<date>.md` (gitignored) for the operator's review. Everything on the stop
list still stops.
