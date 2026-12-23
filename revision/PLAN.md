# draft-rapp-ammp-01: the plan

The plan `/step` runs. The design is `revision/DESIGN.md`; read it first. Each step
below is a brief: what must be true when the step is done. How to do it is the
planner's job, written to `revision/steps/NN-<slug>.md`.

Stage 1 (steps 01 to 11) was promoted to `main` in #66. Stage 2 (steps 12 to 15)
adds what review asked for without changing the wire and was promoted in #76.
Stage 3 (steps 16 to 21) is the one coordinated wire cutover in issue #49; the
operator's decisions for it are D11 to D14 in `revision/DESIGN.md`.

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
| 10 | Non-goals (#48), #31, references (#30), editorial pass (#36) | 09, 04 | operator | done |
| 11 | Schema descriptions cite the right draft, and a gate keeps them right | 10 | auto | done |
| 12 | Operational failure: restored filesystems, full disks, interrupted drains (#45) | 11 | operator | done |
| 13 | Nested attachments and DNS exfiltration (#47) | 12 | operator | done |
| 14 | How a Connector learns its own agent_id (#24) | 13 | operator | done |
| 15 | Stage 1 leftovers | 14 | auto | done |
| 16 | Bound identifier lengths (#46) | 15 | operator | done |
| 17 | The Result: rename `attestation`, add an outcome for a send that may have happened (#28, #71) | 15 | operator | done |
| 18 | Agent origin on outgoing mail (#41) | 17 | operator | done |
| 19 | The peer statement and Control Notice as compact JWS (#50) | 15 | operator | done |
| 20 | Rename the `AMAP-Peer-*` header fields; Permanent registration (#26, #29) | 19 | auto | done |
| 21 | Reset the wire version to `"1"` (#25) | 16, 17, 18, 19, 20 | auto | done |
| 22 | The explainer site follows the -01 working draft | 21 | auto | done |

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

## Stage 2: additions from review (no wire change)

Every Stage 1 convention holds. In addition:

- **No wire change.** No schema keyword changes, and no fixture changes its result.
  No file moves to a different path on the Volume. A step that finds it needs any
  of these stops and puts it to the operator; the change belongs in Stage 3.
- **Length.** The core stays at most 24,000 words (D1). Its changes appendix stays
  at most 600 words: a step that adds an entry tightens others to make room.
- **New guidance goes into `IMPLEMENTING.md`'s existing sections where one fits**
  (5.1 for identifiers, 7 for operational failure). A section's "Nothing here
  yet" is replaced when the section gets content.

## Step 12: Operational failure: restored filesystems, full disks, interrupted drains (#45)

**Goal.** Under the interop test, one #45 item is draft text: a `req_id` is
never reused, including after the Namespace's `outbound/` tree is restored
from an older copy. Section "Outbound: Submit Request" says so. It names the
property and leaves the mechanism to the guide. The peer-origin profile's rule
for a restored replay store is the precedent. The rest of #45 is guidance in
`IMPLEMENTING.md`:

- **Restore:** §5.1 explains why `max(pending, processed, results) + 1` goes
  backwards after a restore. It gives ways to avoid that, for example a
  high-water mark kept outside the restored tree.
- **Operational failure:** §7 covers four things:
  - a full disk or an exhausted quota, for each class, so that nothing is
    published partially and the failure is surfaced;
  - per-Namespace quotas against an Agent that fills a shared Volume;
  - who removes stale `.tmp` entries, and when;
  - a Runtime that sends and then stops before writing the Result: the
    at-most-once and at-least-once choices, and how to avoid a duplicate send.

**Acceptance.** The `req_id` sentence covers a restore. It has its ledger row
and a real coverage class. Every #45 item is either in the draft or in
`IMPLEMENTING.md` §5.1 or §7. §7 no longer says "Nothing else here yet". No
Deletion-rights row is added. The gate passes.

## Step 13: Nested attachments and DNS exfiltration (#47)

**Goal.** Two sentences.
- **Nested attachments.** One sentence in the inbound attachment text says what a
  Runtime may do with an attachment that is itself a message
  (`message/rfc822`) carrying attachments of its own. The Runtime either
  publishes it as one opaque attachment or flattens it into the Descriptor list.
  The sentence says how a Connector can tell which. It uses the Descriptor
  members that exist today.
- **DNS.** Security Considerations says, in one sentence, that an Agent-chosen
  name reaches the DNS (a recipient domain, a link in a body) before any
  recipient-policy decision is made. It is an exfiltration channel outside the
  protocol's boundary.

**Acceptance.** Each sentence adds an RFC 2119 keyword only if it passes the
interop test; any keyword gets a ledger row and a coverage class. The gate
passes. #47 can be closed against the step's pull request.

## Step 14: How a Connector learns its own agent_id (#24)

**Goal.** The draft contradicts itself today:
- Volume Layout gives a Connector access "only within its own `<agent-id>/`".
- The Binding Record sits at the Volume root.
- Section "Binding Record" says the record exists partly so that a Connector
  can surface the Agent's own address.

After this step, a reader knows how a Connector learns its `agent_id` and
address, and the draft says it once. The planner sets out the options for the
operator before implementing. The options include:
- Volume Layout grants read-only access to `identity.json` at the root;
- the values come from deployment configuration;
- `identity.json` moves into the Namespace. That is a path change, so it is
  Stage 3.

Whichever is chosen, section "Outbound: Submit Request" says where a Connector
that includes `agent_id` takes it from: never from content it received. A
Connector that does not know it omits the member.

**Acceptance.** Volume Layout and "Binding Record" agree. The rule for
`agent_id`'s source has a ledger row and a coverage class. If the operator
chooses the path change, this step records that and makes no draft change;
the move is added to Stage 3. The gate passes.

## Step 15: Stage 1 leftovers

**Goal.** The small items Stage 1 left:
- **The companion's Correlation and Replies table:** its `in_reply_to` row
  (`d2996014c24d`) says "REQUIRED on a reply". It is brought into line with
  the if-and-only-if rule that follows it, as step 11 did for the conformance
  table.
- **WORKFLOWS.md:** the gate paragraph lost an "and," in step 11 and is
  repaired.
- **Coverage:** the 6 unclassified baseline sentences in `draft/coverage.toml`
  (Volume Layout) each get a real class, where the sentence's text supports
  one.

The four sentences that bind "the deployment" are not in scope: the operator
left them in step 10.

**Acceptance.** The gate passes, and the baseline count in CLAUDE.md,
WORKFLOWS.md and `draft/README.md` follows `check_coverage`. Each changed
normative sentence has a ledger row. A sentence left unclassified says why in
its coverage note.

## Stage 3: one coordinated wire cutover

These steps change the wire. They land on `rev-01` one at a time and are
promoted to `main` together, after step 21, so implementations take a single
break (D5, D11). Every Stage 1 convention holds. In addition:

- **The wire changes in `schemas/` and `fixtures/` in the same step as the
  prose** (WORKFLOWS.md). Each change is pinned by fixtures: a `valid/` one that
  shows the new shape and an `invalid/` one that the old or broken shape fails.
  A schema keyword outside `validate.py`'s subset is implemented there in the same
  step, or the fixture proves nothing.
- **No intermediate wire version.** `contract_version` stays `"2"` until step 21
  resets it. Nobody implements an intermediate state of `rev-01`.
- **No compatibility path.** The old shapes (the `k=; s=; b=` field, the
  `AMAP-Peer-*` names, `attestation`) are not accepted alongside the new ones.
- **Length.** The core stays at most 24,000 words (D1). Its changes appendix
  may grow to 800 words for Stage 3 (700 until step 17). The core's Stage 3 changes share one entry
  for the wire changes, which step 16 creates and steps 17, 18 and 21 extend; the
  earlier entries are not tightened to make room.
- **No network.** References are written from what the plan states; a step that
  needs to read an outside document stops and asks.

## Step 16: Bound identifier lengths (#46)

**Goal.** Every identifier that becomes a path component on the Volume has a
`maxLength`: `req_id`, `notice_id`, the `content_ref` prefix and the
`outbound/ext/<name>/` segment (already bounded at 64 in prose). Each limit
leaves room under a 255-byte file name once the longest prefix and suffix the
layout adds is counted (`req-`, `notice-`, `.json`, `.attachments`, `.tmp`). The
draft states each limit once, where the identifier is defined.
`fixtures/validate.py` implements `maxLength` in this step.

The planner sets out the limits and the arithmetic for the operator. Whether
this alone would be MINOR or MAJOR is moot: it lands in the step 21 break (D11).

**Acceptance.** Each bounded identifier has a `valid/` fixture exactly at its
limit and an `invalid/` fixture one over. `validate.py` rejects the over-limit
fixtures because of `maxLength`, not by accident. Ledger rows and coverage
classes for each changed normative sentence. The gate passes.

## Step 17: The Result: rename `attestation`, add an outcome for a send that may have happened (#28, #71)

**Goal.** Two changes to the Result.
- **`attestation` is renamed** (#28), because IETF readers take attestation
  to mean remote attestation of platform state (RFC 9334). The member records the
  marking the Runtime applied to the outgoing message, and step 18 defines that
  marking. The new name fits that meaning (#41 suggested `origin_stamp`). The
  member's claims are defined, not left as an open object with an example.
  The open question on the name is removed.
- **An outcome for a send that may have happened** (#71). A Runtime that
  cannot learn whether the provider accepted a message writes this outcome rather
  than `accepted`, `rejected` or `queued_for_human`. It tells the Agent the
  message may have been sent and must not be resent. `IMPLEMENTING.md` §7.4 is
  updated to use it.

The planner sets out the new names and the outcome's exact meaning for the
operator.

**Acceptance.** The schema, fixtures, golden examples and prose use the new
names; no `attestation` remains in the core except in the changes entry. The new
outcome has fixtures. Ledger rows and coverage classes. The gate passes.

## Step 18: Agent origin on outgoing mail (#41)

**Goal.** A recipient can tell that a message was written by an Agent and
released through a Runtime (D13).
- **`Agent-of`.** On every message an Agent submitted, the Runtime sets the
  `Agent-of` header field defined in draft-chuang-agent-attribution-header-fields
  (cited normatively), naming the principal the Agent acts for.
- **A mediation field.** The Runtime also sets a header field of this
  document's own, naming the Runtime that released the message. Its value can be
  extended later with a signed statement without a break.
- **Only the Runtime sets them.** The Runtime removes any copy of either field
  the Agent supplied, and its domain's DKIM signature covers both. The Result's
  member from step 17 reports what was applied.
- **Scope.** The Non-goals are amended so that this marking is the one part of
  the Runtime's handling of outgoing mail the core specifies. Privacy
  Considerations say what the marking exposes (the principal's address, the
  Runtime). IANA Considerations register the mediation field in the Permanent
  registry (as D14 does for the companion's fields).
- **The next step, documented.** A paragraph in the core's open questions says
  that DKIM and DMARC prove only the domain, that proof of the Agent and the
  principal is needed, and that the likely direction is a signed origin statement
  in the companion's JWS profile (D12), with claims limited to facts (Runtime,
  Agent, principal, time, a binding to the Message-ID and body), keys a recipient
  can discover (DNS or a well-known location), and the result recorded in
  `Authentication-Results`.

The planner sets out for the operator: the mediation field's name and syntax;
where the Runtime learns the principal's address; whether the Runtime also sets
`Auto-Submitted` (RFC 3834, which silences auto-responders); and whether the
marking is MUST or SHOULD under the interop test.

**Acceptance.** The core says all of the above once each. The new header field has
an IANA entry. Each new normative sentence has a ledger row and a coverage class
(operational, unless a fixture can pin it). The gate passes.

## Step 19: The peer statement and Control Notice as compact JWS (#50)

**Goal.** The companion's signed header field carries a compact JWS
(RFC 7515) under a narrow profile (D12), replacing the `k=; s=; b=` encoding.
- **Protected header:** exactly `alg` and `kid`. `alg` is `Ed25519` (RFC 9864).
  Refused: any other `alg` (including `EdDSA` and `none`), `typ`, `jwk`, `jku`,
  `x5u`, `x5c`, `crit`, `b64`, and any unknown member. One sentence says why
  there is no `typ`: the signed `kind`, the separate field names and the key
  reserved for this profile already keep the two documents apart.
- **Payload:** the statement or Control Notice as today, closed, verified before
  it is parsed, never canonicalized. `key_id` is removed from both schemas,
  because `kid` is now signed; the rule that the signed `key_id` equals `k` goes.
  `v` stays 1.
- **Kept:** the strict Ed25519 rules and configured keys in "Keys"; the
  8192-byte statement limit. The 12288-octet field limit is recomputed for the
  JWS header's overhead.
- **Both documents.** Control Notices change the same way.
- **References:** RFC 7515, RFC 8037 and RFC 9864. The open question on JWS is
  answered and removed; the SPIFFE half stays.
- **Fixtures.** `make_cases.py` and `check_cases.py` produce and check JWS;
  every signed case is regenerated. New invalid cases cover at least: `alg`
  `none`, `alg` `EdDSA`, another `alg`, `typ`, an embedded `jwk`, `crit`, an
  unknown header member, a missing `kid`, a wrong number of segments, and
  base64url with padding.

**Acceptance.** The companion's carriage, verification steps, Control Notices,
outcomes table and IANA text describe the JWS form only. `check_cases.py`
reports every case as expected. Ledger rows and coverage classes (in
`draft/peer/coverage.toml`). The gate passes.

## Step 20: Rename the `AMAP-Peer-*` header fields; Permanent registration (#26, #29)

**Goal.** `AMAP-Peer-Statement` and `AMAP-Peer-Control` become
`AMMP-Peer-Statement` and `AMMP-Peer-Control` everywhere: the companion's prose,
tables and IANA text, the schema descriptions, `fixtures/peer-signed/` and the
MIME cases. The IANA request moves to the Permanent Message Header Field Names
registry (RFC 3864 section 4), status "standard", change controller IETF (D14).
CLAUDE.md stops listing the header fields among the names not yet renamed.

The step also removes the old name from what a reader of either draft sees:
- **Schema `$id`s** become `https://ammp-spec/schemas/<name>.schema.json`,
  in `schemas/`, the drafts' copies and the site's.
- **The example Runtime address** becomes neutral: "`runtime@<domain>` or
  equivalent" in the companion's text, and `runtime@...` in its examples, the
  fixtures and `fixtures/peer-signed/` (regenerated), replacing
  `amap.router@...`.
- **Out-of-date prose** that names the protocol AMAP in the present tense
  (CONFORMANCE.md, `draft/README.md`, CLAUDE.md) says AMMP. Sentences that
  record the rename or the dated counsel approval keep the old name.
- **The site's JavaScript names** (`AMAP_SCHEMAS`, `AMAP_EXAMPLES`,
  `AMAPValidator`) are renamed.

The repository name, `draft/draft-amap.xml`, the `amap-*` repository names and
the `~/.amap-spec` mount path are not renamed.

**Acceptance.** No `AMAP-Peer-`, `amap-spec/schemas` or `amap.router` remains
outside the frozen `spec/` files, `revision/` and the changes entries. The gate
passes.

## Step 21: Reset the wire version to `"1"` (#25)

**Goal.** `contract_version` is `"1"` (D11) in every schema, fixture, example
and golden example. The invalid fixtures that refuse the old value
(`notice-version-1`, `directory-version-1`, `roster-version-1`) refuse `"2"`
instead and are renamed to match. The Versioning section's "Why the wire version
is "2"" is replaced by a short statement that this document defines version
`"1"`, and the changes entry says that earlier drafts used `"2"` for a shape
this one replaces. README, CLAUDE.md's version table, `draft/README.md` and
`CONFORMANCE.md` follow.

**Acceptance.** No `"2"` remains as a `contract_version` value outside the frozen
files. The fixture counts in README and CLAUDE.md match the gate. The gate
passes.

## Step 22: The explainer site follows the -01 working draft

**Goal.** The hand-written pages in `site/src/` no longer contradict the working
draft, and say plainly what is in the -01 working source and not yet posted. No
draft, schema or fixture changes, and no normative sentence changes, so the step
has no ledger rows. `docs/` is regenerated, never hand-edited.

- `attestation` becomes `stamp` (step 17): the glossary entry, `identity.html`,
  and `ietf.html`, whose RATS row and open question say the name was settled.
- `identity.html` no longer says the stamp "doesn't mark a message as
  AI-authored". It describes `Agent-of` and `AMMP-Mediated-By` (D13, step 18),
  signed by DKIM, and says per-agent proof is the documented next step.
- The current wire version is `"1"` (D11) on `changelog.html`, `glossary.html`
  and `implementers.html`, with a note that the posted -00 used `"2"`. The
  history of earlier contract versions stays as written. `ietf.html`'s open
  question about resetting it says it was decided.
- `status.html`, `changelog.html` and `ietf.html` name the -01 work in progress:
  the companion `draft-rapp-ammp-peer-00` (peer-origin profile, Peer Directory,
  Fleet Roster), compact JWS for peer statements (step 19), the `AMMP-Peer-*`
  header fields and Permanent registration (step 20), the 64-character
  identifier limit (step 16) and the `possibly_sent` outcome (step 17).
- `validator.html`'s prose agrees with the schemas it now runs.

The site names only what is public (CLAUDE.md, "Posture"): no reviewer names, no
other products, no host paths. Nothing about the -01 or the companion is
described as posted, submitted or adopted. The deliberate "formerly AMAP" notes
stay.

**Acceptance.** No page in `site/src/` gives `"2"` as the current wire version or
calls the Result's member `attestation`. `python3 site/build_site.py --check`
reports that `docs/` matches `site/`, `node site/tools/test_validator.mjs`
agrees, and the gate passes.

## At promotion to `main`

Not a step. When the operator promotes `rev-01` to `main`, one PR, merged by the
operator, also:

- mounts `IMPLEMENTING.md` read-only in `feature.json` (`{ "name":
  "IMPLEMENTING.md", "from": "IMPLEMENTING.md", "mode": "ro" }`), and
- changes CONFORMANCE.md's "it is not mounted here" to say where it is mounted,
  keeping the rule that it is never cited as a requirement.

Sandboxes pick up a new mount at their next launch.

Done for Stage 1 in #66. A later promotion needs only the merge. Stage 3 is
promoted only once step 22 is done.
