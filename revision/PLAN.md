# draft-rapp-ammp-01: Stage 1 plan

The plan `/step` runs. The design is `revision/DESIGN.md`; read it first. Each step
below is a brief: what must be true when the step is done. How to do it is the
planner's job, written to `revision/steps/NN-<slug>.md`.

Stage 2 and Stage 3 (issue #49) are planned after Stage 1 is promoted to `main`.

## Status

| Step | Title | Depends on | Merge | Status |
|---|---|---|---|---|
| 01 | Build and gate two drafts | — | auto | done |
| 02 | Move the peer-origin profile to the companion | 01 | auto | done |
| 03 | Move the Peer Directory and Fleet Roster to the companion | 02 | auto | done |
| 04 | Cut Historical Background to "Changes since -00" | 01 | auto | done |
| 05 | Create IMPLEMENTING.md and point CONFORMANCE.md at it | 01 | auto | done |
| 06 | Framing: a trust boundary, not a queue (#44) | 03 | operator | done |
| 07 | Interop rewrite: Volume Layout | 05, 06 | operator | done |
| 08 | Interop rewrite: Submit Request, Result, Notice, Correlation, Binding Record | 07 | operator | done |
| 09 | Interop rewrite: Versioning and Conformance, Security Considerations | 08 | operator | done |
| 10 | Non-goals (#48), #31, references (#30), editorial pass (#36) | 09, 04 | operator | todo |
| 11 | Schema descriptions cite the right draft, and a gate keeps them right | 10 | auto | todo |

Status is `todo` or `done`. A step inserted later takes a letter suffix (`07a`) so
existing numbers never move. Only the operator adds a row or changes a Merge value.

## Loop settings

| Setting | Value |
|---|---|
| Integration branch | `rev-01` |
| Gate | `python3 fixtures/validate.py && make -C draft` |
| CI | required (`.github/workflows/gates.yml` runs on every pull request) |
| Round cap | 4 failed verify rounds, then stop and ask |

## The count

The orchestrator appends one line to `revision/COUNT.jsonl` in each step's commit:

    {"step": "01", "title": "<Title>", "rounds": 1, "verdicts": ["PASS"],
     "stops": [], "human_items": 0, "started": "<UTC time>", "finished": "<UTC time>",
     "words": {"core": <n>, "peer": <n or null>},
     "ledger": {"keep": 0, "restate": 0, "demote": 0, "move": 0, "add": 0},
     "tokens": {"planner": null, "implementer": null, "verifier": null}}

It is written on one line. `words` is `wc -w` of each rendered draft in `dist/`
after the step. A token count the runtime does not report is `null`.

## Conventions for every step

- **The gate passes with nothing loosened:** no fixture deleted or reclassified, no
  gate script weakened, no `coverage.toml` entry added unclassified.
- **Every changed normative sentence has a ledger row** (`revision/DESIGN.md`
  section 3, format in `revision/ledger.md`).
- **The repository's rules hold** (CLAUDE.md): `dist/` generated, never edited;
  JSON blocks written by `make -C draft sync`; `spec/` frozen; no absolute host
  paths or personal identifiers in shipped text; no other product named or alluded
  to; no change to `ipr`, `submissionType`, `category` or the author list.
- **Write for people.** Plain sentences; each idea stated once, in one place;
  rationale only where a reader would otherwise get it wrong. Shipped text does not
  name reviewers.
- **Documentation moves with the text.** A step that changes a file name, a version
  or a count updates README, CLAUDE.md's version table, `draft/README.md` and
  `CONFORMANCE.md` in the same change.
- **Each step writes its own changes entry.** A step that changes a requirement,
  or what a section means, adds or updates its entry in the draft's changes
  appendix ("Changes since draft-rapp-ammp-00" in the core, "Changes" in the
  companion), saying what changed and why. Step 10 consolidates the entries.
- **Stay inside the step.**

---

## Step 01: Build and gate two drafts

**Goal.** `make -C draft` builds and gates both the core draft (now
`draft-rapp-ammp-01`) and a companion skeleton (`draft-rapp-ammp-peer-00`), with
no change to any normative sentence.

**Build.**
- The core's docName and rendered name move to `draft-rapp-ammp-01`; `dist/`
  carries the -01 rendering (the -00 renderings leave `dist/`; the -00 is on the
  Datatracker and in git).
- `draft/peer/draft-ammp-peer.xml`: a valid xml2rfc v3 skeleton titled for the
  peer-origin profile, with front matter copied from the core (same `ipr`,
  `submissionType`, `category`, authors), an Introduction that says it extends
  the core, a normative reference to the core, and empty section shells for what
  steps 02 and 03 will move in.
- `draft/peer/coverage.toml` and `draft/peer/fixtures.toml`.
- `draft/tools/` (`sync_sources.py`, `check_render.py`, `check_coverage.py`,
  `normdiff.py`, `preflight.sh` as needed) take the draft as a parameter instead of
  hardcoding `draft/draft-amap.xml`; the Makefile runs them for both drafts.
- `normdiff.py` still works against a base that has only the -00.

**Acceptance.**
- The gate passes; `make -C draft reproducible` passes; `dist/` matches the build.
- `normdiff.py origin/main` reports no normative change in the core.
- Breaking the companion (for example, an unclassified normative sentence in it)
  makes `make -C draft` fail: the companion is really gated.
- CI needs no workflow change (`gates.yml` runs `make -C draft`).

## Step 02: Move the peer-origin profile to the companion

**Goal.** The section "The Peer-Origin Profile (Optional)" and its schema appendix
are in the companion, verbatim; the core keeps the generic hooks.

**Build.**
- Move the profile section, the "Peer-Origin Profile Schemas" appendix, the peer
  subsection of Security Considerations, the peer parts of Versioning and
  Conformance and of the conformance suite, and the IANA registration of the
  `AMAP-Peer-*` header fields to the companion.
- The core keeps the tree rules and `outbound/ext/<name>/` in Volume Layout, and
  says in one sentence that a profile may define other trees, citing the companion
  informatively.
- Move the peer entries of `fixtures.toml` and the peer sentences of
  `coverage.toml`.
- References each draft no longer needs leave it; the companion gains the ones it
  needs.

**Acceptance.**
- Every normative sentence removed from the core appears verbatim in the companion
  (ledger rows `move`, checked by script).
- The core contains no `sec-peer*` anchor and no reference to a section that has
  moved.
- The gate passes for both drafts.

## Step 03: Move the Peer Directory and Fleet Roster to the companion

**Goal.** As step 02, for the sections "The Peer Directory" and "The Fleet Roster"
and their schema appendices.

**Acceptance.** As step 02. `draft/examples/directory.json` moves to
`draft/peer/examples/`.

## Step 04: Cut Historical Background to "Changes since -00"

**Goal.** The Historical Background appendix becomes a short list of what changed
since -00, still marked for removal before publication, and pointing to
`spec/contract.md` and git for the earlier history.

**Acceptance.** The appendix is under 300 words. No normative sentence changes.
The "Historical Background" references elsewhere in the draft and in CLAUDE.md and
WORKFLOWS.md still resolve or are updated.

## Step 05: Create IMPLEMENTING.md and point CONFORMANCE.md at it

**Goal.** `IMPLEMENTING.md` exists as the non-normative home for mechanism
(D7), with section headings for what steps 07 to 09 will demote into it;
`CONFORMANCE.md` names the -01 rendering and points implementers to the guide.

**Build.**
- `IMPLEMENTING.md`: purpose (non-normative; the draft is the authority), and empty
  or seeded sections: path handling, ingest and staging, single-instance operation,
  identifier derivation, retention, operational failure.
- `CONFORMANCE.md`: the mount listing names `dist/draft-rapp-ammp-01.txt` and the
  companion rendering, and says where the guide is and that it is not normative.

**Acceptance.** No draft text changes. The gate passes.

## Step 06: Framing: a trust boundary, not a queue (#44)

**Goal.** Near the top (Introduction or Architecture and Trust Model), one short
passage states that the Volume is a trust boundary with a hostile writer on one
side, not a queue, and the scale it is designed for. Later steps cut repeated
rationale against it.

**Acceptance.** Under 250 words added. Ledger rows for any normative sentence
touched.

## Step 07: Interop rewrite: Volume Layout

**Goal.** Volume Layout states the interoperable surfaces (layout, write
authority, publish signal, atomic visibility, identifier rules, tree rules,
deletion rights) and the properties that protect the Runtime, with mechanism
demoted to `IMPLEMENTING.md`.

**Research.** Read the whole section and the Security Considerations subsections it
cross-references before proposing outcomes.

**Acceptance.**
- A ledger row for every normative sentence in the section.
- For every `demote`, the protected property is stated in the draft and the
  mechanism is in `IMPLEMENTING.md`.
- The section is at most half its -00 length.

## Step 08: Interop rewrite: Submit Request, Result, Notice, Correlation, Binding Record

**Goal.** As step 07, for sections "Outbound: Submit Request" through "Binding
Record". The schemas are the shapes; the prose states only what a schema cannot.

**Acceptance.** As step 07. No schema or fixture changes.

## Step 09: Interop rewrite: Versioning and Conformance, Security Considerations

**Goal.** Versioning and Conformance states the version rule and the conformance
classes without restating obligations from earlier sections. Security
Considerations describes threats and countermeasures in general terms (RFC 3552),
with the system-call recipes in `IMPLEMENTING.md`.

**Acceptance.** As step 07. The conformance suite appendix is cut to what a
conformance claim needs.

**Keep.** Two rules in "Versioning" are no longer restatements after step 08:
they are the draft's only statement that a consumer ignores members it does
not recognize (`3c4216a3c86e`) and tolerates unknown advisory values
(`f85e8efed467`). They stay normative.

**Header-field scope.** Step 08 scoped compose-time CR/LF/NUL handling to
strings composed into a header field, with `body_text` placed after the header
section (sections "Outbound: Submit Request" and "Recipient policy and header
injection"). The conformance suite appendix's compose-time item still states
the unscoped rule and is brought into line.

## Step 10: Non-goals (#48), #31, references (#30), editorial pass (#36)

**Goal.** The finishing pass: Non-goals expanded (#48, including #42 step 1), the
Fleet Roster sentence of #31 resolved in the companion, the reference fixes of #30,
and the editorial pass of #36 across both drafts.

**Examples.** Sections "Outbound: Submit Request", "Outbound: Result" and
"Inbound: Deliver Notice and Inbound Message" show the suite fixture inline that
"Golden Examples" uses today, as "Binding Record" already does, in place of the
illustrative `draft/examples/` documents. "Golden Examples" keeps only the two
rejections and points to the inline examples. The `draft/examples/` files the
draft no longer uses leave the sync roster.

**Acceptance.** The core rendering is at most 24,000 words (D1). The gate passes.
The open-questions section is consistent with what moved to the companion.
The changes appendices are consolidated into one voice, without overlap: the
core's is at most 600 words. Each entry still says what changed and why.

---

## Step 11: Schema descriptions cite the right draft, and a gate keeps them right

**Goal.** Each schema's `description` cites a section that exists in the draft
it names. The five peer-lane schemas (`peer-notice`, `peer-statement`,
`peer-control`, `directory`, `roster`) cite `AMMP-PEER, section "..."`. The
five core schemas cite the core's section names as they stand after step 10.
`draft/tools/check_render.py` fails when an `AMMP, section "X"` citation names
no section of the core, or an `AMMP-PEER, section "X"` citation names no
section of the companion.
The `submit-request` schema's `req_id` description says the value is never
reused for the life of the Namespace's `outbound/` tree, not "monotonic per
namespace", matching the draft since step 08.
The `peer-notice` schema's `message.in_reply_to` description drops "REQUIRED
on a result by prose" (#36) and states the companion's rule in section
"Correlation and Replies": a Peer Notice carries `in_reply_to` if and only if
the placing Runtime resolved it from its own ledger to a peer message id it
issued or placed.

**The companion's `in_reply_to` summary.** The companion's conformance table
(section "Conformance", anchor `sec-peer-conformance`) says "`in_reply_to` is
REQUIRED on a reply". That is looser than its own rule in "Correlation and
Replies", which the schema description above states. The table's wording is
brought into line with that rule, or points to it. This is the one companion
prose edit in this step. Its normative sentence gets a ledger row, and its
entry in `draft/peer/coverage.toml` is re-keyed with its real class.

**Timestamps in fixtures.** Since step 08 the core defines every `ts` and
`provisioned_ts` as an RFC 3339 date-time ("Conventions and Terminology"), but
`valid/notice-unknown-member.json` (no longer printed in the draft since step 10) and 22
invalid fixtures (12 `notice-*`, 10 `peer-*`) carry `"ts": "t"`. Each of those
values becomes an RFC 3339 date-time. An invalid fixture must still fail for
the reason its name gives, not for its timestamp. The schemas stay at
`minLength: 1`: enforcing the format is not part of this step.

**Acceptance.** No schema keyword changes; schema `description` text and the
fixtures' `ts` values are the only changes to `schemas/` and `fixtures/`. The
only change to either draft's prose is the companion's `in_reply_to` summary,
with its ledger row, apart from blocks resynced from the changed files and
the step's own changes entries. Every
fixture keeps its validation result, and the fixture gate's counts are
unchanged. No fixture carries a `ts` or `provisioned_ts` that is not an RFC 3339
date-time. The synced blocks match (`make -C draft sync`). The new check fails
on a deliberately wrong citation and passes on the tree. CLAUDE.md's known-open
bullets about the five schema descriptions, the `req_id` description and the
timestamp fixtures are removed.

---

## At promotion to `main`

Not a step. When the operator promotes `rev-01` to `main`, one PR, merged by the
operator, also:

- mounts `IMPLEMENTING.md` read-only in `feature.json` (`{ "name":
  "IMPLEMENTING.md", "from": "IMPLEMENTING.md", "mode": "ro" }`), and
- changes CONFORMANCE.md's "it is not mounted here" to say where it is mounted,
  keeping the rule that it is never cited as a requirement.

Sandboxes pick up a new mount at their next launch.
