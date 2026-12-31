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
| 01 | Review corrections: contradictions and errors | — | | done |
| 02 | Review corrections: small security gaps | 01 | | done |
| 03 | The address chooses the lane; one recipient per peer request | 02 | | done |
| 04 | Remove demotion: a failed peer candidate is dropped | 03 | | done |
| 05 | Recovery keeps what was verified; withholding reaches every file | 04 | | todo |
| 06 | The companion is Experimental | 05 | | parked |
| 07 | Review corrections in the core: one sentence each | 05 | | todo |
| 08 | Review corrections in the companion: one sentence each | 04 | | todo |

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
| D6 | Resending after an uncertain hand-off (review finding B05): one rule for both lanes. After an uncertain hand-off the Result is `possibly_sent` and the Runtime does not hand the message to the provider again, a peer message included. The companion's "Resending" permission is removed. | DECIDED 2026-12-28 |
| D7 | The same-principal claim of the peer tree (review finding B10): the text says what establishes it. An edge in the operator's graph is the operator's statement that the two Agents act for the same principal; the Runtime checks the edge and has no other way to know. No new check and no new configuration; issue #42 stays open. | DECIDED 2026-12-28 |
| D8 | Lane selection (review finding B08): the address chooses the lane. Peer addresses are in domains that carry only peer traffic; a recipient in a configured peer domain makes a request a peer request, and any other recipient is mail. A peer request with no edge is never sent as mail. A peer request names exactly one recipient in `draft.to` and none in `draft.cc`, and an Agent that tasks several peers writes one request for each. Group tasking by the Runtime (fan-out from one request, or an alias that expands to several Agents) is not defined in this revision and is recorded as an open question, so that a later revision can add it without a wire break. | DECIDED 2026-12-28 |
| D9 | Demotion is removed (review finding M37, and parts of M24, M29 and M30). With peer domains carrying only peer traffic (D8), a message addressed to a peer address that fails verification, or carries no statement, is dropped with its cause logged, and a Control Notice is sent where the outcome table says so today; it is never handed to mail admission. A message addressed to a mail address is mail, and any peer header on it is ignored. | DECIDED 2026-12-28 |
| D10 | What a Result promises after a restart or a partial acceptance (review findings B04 and B06): three short rules in the core and no new outcome. (1) After a restart in the middle of a hand-off a Runtime either sends the same message again or reports `possibly_sent`; either way the request gets exactly one Result. (2) `recipients` is defined by outcome: for `accepted`, the addresses the provider accepted the message for; for `possibly_sent`, those that may receive it; for a held or rejected Result, the addresses the request named, none of which was sent anything. (3) A partial acceptance is `accepted`, with `recipients` present and listing only the accepted addresses. The recovery mechanics stay in `IMPLEMENTING.md`. | DECIDED 2026-12-28 |
| D11 | Recovery in the companion (review findings B02, B03 and M48): three properties, no recovery mechanism. (1) A placement publishes only content that verified against the statement; on recovery the verifier checks the body and attachments against the statement again, or places from a copy it kept itself. (2) A decided placement goes to the Namespace that was decided, or is not placed. (3) The core's write-side path rule also covers deletion. | DECIDED 2026-12-28 |
| D12 | How far withholding reaches (review finding B15): (1) `preview` is an excerpt of the body the Runtime publishes, and is empty when the body is withheld; (2) `audit/` is the Runtime's record and is not readable from where the Agent or its Connector runs. Removing the audit log from the protocol is proposed for the -02 in an issue, not done in the -01. | DECIDED 2026-12-28 |
| D13 | The companion's intended status is Experimental; the core stays Standards Track. `category` is a rights value (CLAUDE.md, "Posture"), so the change is made only after the operator records the owner's agreement in step 06's brief. | DECIDED 2026-12-28 |
| D14 | What follows a hold (review finding M06): `queued_for_human` is not final. A Runtime that later sends or refuses the held request replaces the Result with that outcome, once, and writes no other Result for the request; a Connector does not submit a held request again. | DECIDED 2026-12-28 |
| D15 | When the wire major changes (review finding M02): the specific rules win. A new Submit Request member and a new value in a closed vocabulary need a new wire major; the exception for a change that travels a per-artifact refusal path does not cover them. | DECIDED 2026-12-28 |
| D16 | The review findings not taken into a step are tracked as issues in the `draft-rapp-ammp-02` milestone, or closed with a reason; threading a mail reply (M05) is among the issues, and the -01 does not change it. | DECIDED 2026-12-28 |
| D17 | A peer request with no edge (found in step 03): the core wins. A peer request that carries no reply key, for a pair with no edge, is a policy miss and is held (`queued_for_human`), on one host and between hosts; the companion adopts the core's rule and no longer has a Runtime refuse it at submission. | DECIDED 2026-12-31 |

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

## Findings from the independent review

An independent review of `draft-rapp-ammp-01` and `draft-rapp-ammp-peer-00`
(December 2026) is kept locally under `reviews/`, which is not committed. The
steps below cite its finding ids (B blocking, M major, N minor) so a planner can
read the full finding there. Each item below was checked against the rendered
text before it was listed. The review's suggested edits are not the brief: a fix
states the property in as few words as the draft's style allows, and adds no
mechanism (`revision/DESIGN.md` section 3, the interop test).

Both steps change normative sentences, so both are `Merge: operator`, each
changed sentence gets a row in `revision/ledger.md`, and each draft's changes
appendix gets an entry. The working source has not been posted, so a tightened
schema is part of the same wire version `"1"` (D11).

---

## Step 01: Review corrections: contradictions and errors

**Goal.** The two drafts no longer contradict themselves or each other on the
points below, and the errors listed are corrected, with no new mechanism.

**Merge.** operator

**Build.**

- **Resending after an uncertain hand-off (B05).** The core's Result rules say
  the Runtime "MUST NOT then hand that message to the provider again"; the
  companion's "Resending" paragraph says a sending Runtime "MAY resend the same
  id". The two agree, as decision D6 says.
- **Kind and tree (B07).** The companion's rule that a document is dropped when
  its `kind` "does not equal the name of the tree it was read from" is restated
  as the pairing it means: `deliver` under `inbound/notices/`, `peer` under
  `peer/notices/`. The sentence in "The Peer-Origin Profile" that calls the rule
  mechanical "because the kind and the tree share a name" follows. In
  "Conformance", the duty to refuse to emit into `peer/` "any document that
  would fail that schema" is scoped to Peer Notices: a peer body uses the
  Inbound Message schema.
- **Reverse replies (B09).** "Correlation and Replies" refuses a resolved key
  whose reverse edge is not permitted "(no declared edge, or an expired
  window)"; "The ledger" permits a reply to a record the Runtime issued
  "without an edge". The first is brought into line with the second.
- **The lineage example (M34).** The `sender_exposure` section says that when a
  sender's reply key names a notice in its mail tree the Runtime records
  `derived_from`; "The ledger" says a mail notice id never resolves, and an
  unresolved key is refused. The example is removed or restated so both hold.
- **Fixture total (M40).** The core's "Conformance Suite" appendix says the
  companion's fixtures "make up the rest of the 132"; the total is 133.
  `draft/tools/check_render.py` checks the stated total against the suite, so
  the number cannot drift again.
- **What the validator runs (M41).** The same appendix says
  `fixtures/validate.py` "exits 0 if and only if" every fixture passes or
  fails as expected; it also runs the companion's signed cases, and the
  sentence says so.
- **The Result after a restart or a partial acceptance (B04, B06; D10).** The
  core's Result rules gain the three rules of D10: the choice a Runtime has
  after a restart in the middle of a hand-off, `recipients` defined by
  outcome, and a partial acceptance reported as `accepted` with `recipients`
  listing only the accepted addresses. The held Result of the figure
  `result-attachments-held.json` then agrees with the definition as it
  stands. `IMPLEMENTING.md` section 7.4 is checked against the new text and
  keeps the mechanics.
- **"Duplicate index" (M09).** The list of malformed attachments names "a
  duplicate index"; a Submit Request's Descriptors carry no index. The phrase
  goes, and the Result's own index rule stays.
- **Reachable causes (M22).** Check 5(b) of the companion's verification order
  ("every rule ... that the schema cannot express") takes in the `asserted_by`
  rule, so check 8 and its cause `exposure_signer` are never reached. The
  `asserted_by` comparison belongs to check 8 only.
- **The roster and the deployment (M45).** The companion's changes list says
  the Fleet Roster "no longer requires anything of the deployment"; "The Fleet
  Roster" still says a deployment that points an Agent at the roster "MUST
  convey" what membership means. One of the two changes.
- **Small corrections.**
  - N01: DMARC is not a proof of a signing domain; the "Proof of origin"
    paragraph says what DKIM and DMARC each show.
  - N04: the validator's diagnostic in the binding counterexample names the
    path inside `message`.
  - N05: the peer-statement schema's `subject` pattern holds a literal DEL
    (0x7F) character; it becomes the escape `\u007f`, with the same meaning.
  - N06: the Result schema's `req_id` carries the 64-character limit and the
    pattern that the core's changes list says the schemas carry, and the
    companion's changes entry about two renamed bullets names what the text now
    says.
  - N12: the non-goal "One writer and one drainer" and the rule for a tree with
    more than one writer agree: one Connector writer and one Runtime drainer
    per `outbound/`, and several Runtime writers under `inbound/` as "Tree
    rules" allows.

**Acceptance.**
- Each item above is changed in the draft that holds it, and `dist/` and `docs/`
  are regenerated.
- No sentence of either draft contradicts the corrected ones: the planner lists
  every other place that states each corrected rule, and the verifier reads
  them.
- A fixture pins each schema change: an `invalid/result-*` fixture with a
  65-character `req_id`, and a signed case whose subject ends in DEL keeps its
  result.
- `check_render.py` fails when the stated fixture total is wrong (shown on a
  copy).
- Every invalid fixture still fails for the reason it failed before.
- The gate, `python3 site/build_site.py --check` and
  `node site/tools/test_validator.mjs` pass.

---

## Step 02: Review corrections: small security gaps

**Goal.** Each gap below is closed by the shortest rule that states the
property; none adds a mechanism.

**Merge.** operator

**Build.**

- **`peer/` is not writable from the sandbox (B01).** The companion applies
  every `inbound/` obligation to `peer/` "unchanged", including "it MAY be
  mounted read-only", and the write-authority check probes only the admitting
  component. An Agent that can write `peer/` can forge the one origin a
  Connector presents as authenticated. For `peer/`, neither the Agent nor the
  Connector may be able to create, change or remove anything, and the
  prescribed check includes a write attempt from where the Agent runs.
- **Key validity and a clock that steps back (B12).** The key check uses the
  receiver's current clock; the freshness check already uses H, the latest time
  observed. A key that has expired stays expired when the clock steps back.
- **One key, one owner (B11).** The configuration a receiver must refuse to
  load names a key id that occurs twice. It also names one public key
  configured under two key ids or for two Runtimes.
- **The id in a document equals the id in its file name (B14).** The core says
  the file name is the authority for paths and says nothing of a document
  whose own `req_id` or `notice_id` differs. Such a document is malformed: the
  Runtime rejects the request under the file name's id, and a Connector drops
  the Notice, treats the body as not resolved, or ignores the Result.
- **Peer message ids are bounded (M21).** `id`, `in_reply_to` and the entries
  of `references` on a Peer Notice, the same members of the Peer Statement,
  and `id` and `about` of the Control Notice are at most 64 characters, in the
  schemas and in the prose, so that `<id@domain>` fits a header line.
- **A Peer Notice shows only verified content (B13).** "What is published"
  lists what the receiver takes from the verified statement and omits
  `preview`. The preview comes from the verified body or is empty, and no
  member of a Peer Notice or its body is taken from a header or from unsigned
  mail content.
- **Same principal (B10).** The tree asserts "authenticated, same-principal
  peer origin", and no check establishes the principal. The text follows
  decision D7.
- **The invariant's last sentence (M16).** "A compromised Agent or Connector
  can at most write a well-formed request that the Runtime then refuses"
  overstates it: such an Agent can also cause any send that policy allows. The
  sentence says what holds: it cannot use the Runtime's credentials or get
  past the Runtime's enforcement. The planner proposes the wording for the
  operator.

**Acceptance.**
- Each rule is in the draft that holds it, classified in its coverage file,
  with a ledger row.
- Fixtures pin each schema change: for every newly bounded member, a `valid/`
  document at 64 characters and an `invalid/` one at 65; and signed cases for a
  configuration with one key under two ids and for a key that expired before H.
- The companion's operational checks name the write attempt against `peer/`
  from the Agent's side.
- Every invalid fixture still fails for the reason it failed before.
- The core stays at or under 24,000 words.
- The gate, `python3 site/build_site.py --check` and
  `node site/tools/test_validator.mjs` pass.

---

## Step 03: The address chooses the lane; one recipient per peer request

**Goal.** A sender chooses the lane by the address it writes, a peer request
reaches exactly one Agent, and nothing sent as a peer request can go out as
ordinary mail (D8; review finding B08).

**Merge.** operator

**Build.** All in the companion, with the core touched only where it repeats a
changed rule.

- **Peer domains carry only peer traffic.** "Addressing" recommends that an
  Agent with a bound mailbox use it as its peer address, "so that the Agent
  has one identity on both lanes". That recommendation is removed. A peer
  address is in a domain configured as a peer domain, and such a domain carries
  no ordinary mail.
- **The lane follows the recipient's domain.** "Sending needs no new wire
  shape" stays. A request whose recipient is in a configured peer domain, the
  Runtime's own or a peer Runtime's, is a peer request; a request to any other
  address is mail and is never routed to the peer lane.
- **No edge, no mail.** A peer request whose pair has no edge is held or
  rejected as the existing rules for a recipient that policy does not allow
  say, and is never sent as mail.
- **One recipient.** A peer request names exactly one address in `draft.to`
  and none in `draft.cc`; a Runtime rejects any other before any hand-off. An
  Agent that tasks several peers writes one request for each.
- **Group tasking is an open question.** The sentence in "Addressing" that
  calls a pool "a Runtime alias that expands to several addresses" is removed.
  "Open Questions" gains one item: group tasking by the Runtime, whether
  fan-out from one request or an alias that expands to several Agents, is not
  defined in this revision, and can be added later without a wire break,
  since `draft.to` is already a list and the Result is an open document.
- **Examples follow.** Every example, fixture and figure that shows a peer
  address shows it in a peer-only domain, and none shows one address on both
  lanes. The explainer site follows where it describes peer addressing.

**Acceptance.**
- The companion states each rule once, classified in
  `draft/peer/coverage.toml`, with a ledger row for every changed normative
  sentence.
- The companion's operational checks name three cases: a request with two
  recipients of which one is a peer address is rejected with nothing handed
  off; a peer request with no edge produces no mail hand-off; a request to a
  mail address is not placed in a peer tree.
- No text in either draft or on the site still recommends one address for
  both lanes, and no example shows it.
- Every invalid fixture still fails for the reason it failed before.
- The gate, `python3 site/build_site.py --check` and
  `node site/tools/test_validator.mjs` pass.

---

## Step 04: Remove demotion: a failed peer candidate is dropped

**Goal.** The receiver's lane is chosen by the address, as the sender's is: a
message for a peer address either becomes a Peer Notice or is dropped, and is
never handed to mail admission (D9).

**Merge.** operator

**Build.** In the companion:

- **Which messages are candidates.** A message addressed to an address in a
  peer domain is a peer candidate. A message addressed to a mail address is
  mail, and an `AMMP-Peer-Statement` or `AMMP-Peer-Control` field on it is
  ignored and is never evidence of who sent it.
- **Outcomes.** In the table "Outcomes for a candidate from another host", the
  rows "mail, no statement" and "mail, demoted" become drops with a logged
  cause. The Control Notice column keeps its recommendations for the checks
  that have them today.
- **Text that describes demotion goes.** The paragraph "Mail, demoted" and the
  rules for a demoted notice; "A message that arrives later than P is demoted,
  which is visible to the sender"; the clauses that say a refusal or an
  unresolved reply is "not demoted"; and the Intake Location's disposal "it
  hands it to mail admission". Each is removed or restated for a drop.
- **A message that carries only a Control Notice (M23).** Check 1 of
  "Verification" says that with no statement field a message "is not a peer
  candidate, and is ordinary mail", while "Control Notices" says a Control
  Notice is never handed to mail admission. The rewritten rule dispatches on
  which field is present, and the Control Notice case is stated first.
- **The domain in an encoded id (M33).** "Correlation and Replies" encodes an
  id in a mail header as `<id@domain>`, "where domain is the domain of the
  sender's address". In `In-Reply-To` and `References` that names the wrong
  domain for a reply; the domain is that of the Runtime that issued the id.
  The sentence that says these headers let "a demoted message" thread as mail
  goes with demotion.
- **The Control Notice vocabulary.** The `demoted` value of the Control Notice
  schema and the prose that explains it are replaced by the value for a
  dropped candidate, and the cause vocabulary is unchanged.
- **The signed cases.** `fixtures/peer-signed/` is regenerated with
  `make_cases.py`, so that each case that expected demotion expects a drop
  with the same cause.
- **Security Considerations, the changes list and the site** follow.

**Acceptance.**
- The companion no longer describes handing a peer candidate to mail
  admission. A search for "demot" finds only the changes list.
- Every signed case that expected demotion expects a drop with the same cause,
  and no other case changes its expected outcome (shown by a comparison of the
  case list before and after).
- A Control Notice fixture with the old `demoted` value is in `invalid/`.
- The counts in `README.md` match the gate; the lines of `CLAUDE.md` that
  state counts are listed in the plan for the orchestrator.
- The gate, `python3 site/build_site.py --check` and
  `node site/tools/test_validator.mjs` pass.

---

## Step 05: Recovery keeps what was verified; withholding reaches every file

**Goal.** What a peer tree shows is what was verified, even after a restart,
and content a Runtime withholds from an Agent is not readable in another file
(D11, D12).

**Merge.** operator

**Build.**

- **Recovery keeps what was verified (B02, B03, M48; D11).** The companion's
  "Reservation, decision and effect" says a decided placement "is placed if
  the notice is absent" and does not say from which bytes or into which
  Namespace, while the candidate waits in an intake location the admitting
  component can write. The three properties of D11 are stated: only content
  that verified is published, a decided placement goes to the Namespace that
  was decided or is not placed, and the core's write-side path rule covers
  deletion as it covers writes and renames.
- **`preview` (B15; D12).** A Notice's `preview` is a required string that
  the core never defines. It is an excerpt of the body the Runtime publishes,
  and it is empty when the body is withheld. The same holds for a Peer Notice,
  where step 02 already ties it to the verified body.
- **The audit log is not readable by the Agent (B15; D12).** The core's layout
  shows `audit/log.jsonl` inside the Namespace and says only that a Connector
  must not delete it. The core says that `audit/` is the Runtime's record and
  is not readable from where the Agent or its Connector runs. The companion's
  rule that the Runtime logs every candidate it disposes of stays.

**Acceptance.**
- Each rule is stated once, classified in its coverage file, with a ledger
  row.
- A signed case, or an operational check named in the companion, covers a
  candidate whose attachment changes after it verified: nothing is published
  from the changed bytes.
- The core's operational checks name a read attempt on `audit/` from the
  Agent's side, which fails.
- Every invalid fixture still fails for the reason it failed before.
- The core stays at or under 24,000 words.
- The gate, `python3 site/build_site.py --check` and
  `node site/tools/test_validator.mjs` pass.

---

## Step 06: The companion is Experimental

**Parked.** This step changes `category`, which is a rights value. It stays
`parked` until the operator writes the owner's agreement, with its date, on the
line below and sets the status to `todo`.

Owner's agreement: (not yet recorded)

**Goal.** `draft-rapp-ammp-peer-00` states Experimental as its intended status
(D13). The core is unchanged.

**Merge.** operator

**Build.**

- `draft/peer/draft-ammp-peer.xml`: `category="exp"`. `ipr`,
  `submissionType` and the author list are not touched.
- The companion's text follows where it speaks of its own status, and its
  "IANA Considerations" follow: the status its header-field registrations
  ask for, and whether the Permanent registry (D14 of
  `revision/DESIGN.md`) still fits a document that is Experimental. The
  planner states what RFC 3864 requires and puts the choice to the operator;
  it does not decide it.
- `draft/README.md` ("Counsel gates"), `README.md` and the site's status and
  IETF pages say that the companion is Experimental. The lines of
  `CLAUDE.md` that state the companion's values are listed for the
  orchestrator.

**Acceptance.**
- The rendered companion says "Intended status: Experimental", and the
  rendered core still says "Standards Track".
- No other rights value differs from `rev-01` before the step (shown by a
  diff of the two `<rfc>` elements).
- Nothing in the repository or on the site calls the companion Standards
  Track.
- The gate, `python3 site/build_site.py --check` and
  `node site/tools/test_validator.mjs` pass.

---

## Step 07: Review corrections in the core: one sentence each

**Goal.** Ten findings of the independent review that a sentence or two
settles are settled in the core, with no new mechanism. Each was checked
against the rendered text before it was listed.

**Merge.** operator

**Build.** In `draft/draft-amap.xml`, with `schemas/` and `fixtures/` where
named:

- **One reading of a JSON text (M01).** "Conventions" says each document is a
  JSON text under RFC 8259, which lets two parsers read a repeated member name
  differently. Each document is an I-JSON message (RFC 7493, a normative
  reference), and a document with a repeated member name at any depth is
  malformed. `fixtures/validate.py` rejects a repeated member name, and one
  `invalid/request-*` fixture pins it.
- **An absent version (M02).** "Versioning" calls an absent major a version
  refusal, while `contract_version` is optional on the Binding Record. The
  refusal applies where the artifact requires the member, and a value that is
  not a string of decimal digits is treated as absent.
- **The exception does not undo the rules before it (M02; D15).** One
  sentence after the per-artifact exception says that it does not cover a new
  Submit Request member or a new value in a closed vocabulary.
- **The retired wire version (M42).** The posted -00 and the implementations
  built on it use `"2"`. "Versioning" says that `"2"` is not used again, and
  that the major after `"1"` is `"3"`.
- **What follows a hold (M06; D14).** The Result rules say that
  `queued_for_human` is not final: a Runtime that later sends or refuses the
  held request replaces the Result with that outcome, once, and a Connector
  does not submit a held request again. "The Runtime writes exactly one Result
  per Submit Request it consumes" is restated to agree, and "Volume Layout"
  allows this one replacement by rename.
- **A Result or a body that fails validation (M08).** A Connector that reads a
  Result that fails validation treats the outcome as unknown, and that is no
  ground to submit again. An Inbound Message that fails validation is not
  resolved, as an absent one is not.
- **The Notice is published last (M10).** The commit sentinel orders an
  outbound request and its Sidecars; nothing orders the inbound side. The
  Runtime publishes the Inbound Message and any attachment bytes before the
  Notice that refers to them.
- **A broken single-writer rule (M12).** "Behavior under violation is
  unspecified" gains a clause: the Runtime's obligations on its own reads,
  writes and copies hold whatever a Connector does. Caps stay set by the
  deployment.
- **"Unverified" (M13).** "Quarantined or unverified mail produces no Notice"
  uses a word the document does not define. It becomes mail that the
  Runtime's policy did not admit.
- **Structure inside a header field (M15).** The header-injection rule covers
  CR, LF and NUL. `media_type` and `filename` accept any text without control
  characters, so a value can still add a parameter. The Runtime composes each
  header field and MIME parameter so that Agent-authored text cannot add a
  parameter or change the field's structure.
- **The digest (N02).** The core names `sha256` and cites no definition; the
  companion cites one. The core cites the same one where it first states the
  member, and says the value is 64 lower-case hexadecimal digits.

**Acceptance.**
- Each item is changed in the core, each changed normative sentence has a row
  in `revision/ledger.md` and a class in `draft/coverage.toml`, and the changes
  appendix has an entry.
- A fixture with a repeated member name is in `invalid/` and fails for that
  reason; with the validator's new check removed on a copy, it passes.
- `IMPLEMENTING.md` is checked against D14 and M10 and follows where it
  describes a held request or the order of inbound writes.
- The core stays under the word cap in `STEP-LOOP.md`.
- The fixture totals stated in both drafts and in `README.md` match the gate;
  the lines of `CLAUDE.md` that state counts are listed in the plan for the
  orchestrator.
- The gate, `python3 site/build_site.py --check` and
  `node site/tools/test_validator.mjs` pass.

---

## Step 08: Review corrections in the companion: one sentence each

**Goal.** Six findings of the independent review that a sentence or two
settles are settled in the companion, with no new mechanism, and the companion
adopts the core's rule for a peer request with no edge (D17). Each finding was
checked against the rendered text before it was listed.

**Merge.** operator

**Build.** In `draft/peer/draft-ammp-peer.xml`, with `schemas/` where named:

- **What `accepted` means on the peer lane (M07).** The core defines
  `accepted` as the provider's acceptance; on one host there is no provider.
  On the peer lane `accepted` means that the Runtime placed the Peer Notice
  (one host) or that the provider accepted the message that carries the
  statement (between hosts). It never reports that the receiving Runtime
  placed it.
- **The sender's limit equals the receiver's (M20).** A receiver treats a
  field body over 12288 octets as oversize, measured as transmitted; a sender
  "may insert folding whitespace anywhere". The sender's field body, folding
  included, is at most 12288 octets.
- **At most once (M27).** "A Connector MUST NOT cause it to be acted on more
  than once" does not say what is counted, and speaks of what the Agent does.
  It is scoped to one Peer Notice handed to one target, in "Addressing" and in
  "Conformance".
- **Requiring `sender_exposure` (M35).** The member "MUST NOT drive routing or
  treatment", while "Deployment Admission Policy" gives as an example a
  requirement that every delegation carry it. A deployment may require the
  member to be present; its value still drives nothing.
- **Which address a Runtime asserts (M47).** `message.from` is "asserted by
  the Runtime from the restricted write path". On one host it is the peer
  address that the Runtime's configuration gives the Namespace in which the
  request was found.
- **"Sorted" (N07).** Three schema descriptions (`directory.schema.json`
  twice, `roster.schema.json` once) call a list sorted; the prose does not
  require it. The word goes from the descriptions.
- **A peer request with no edge is held (D17).** The core holds a policy
  miss ("Policy and Outcomes"). The companion's "At submission" says a Runtime
  "SHOULD also refuse at submission a message it already knows the receiver
  will refuse, such as one for a pair it knows has no edge or is held by
  policy", and "Addressing" says such a request is held "or, between hosts,
  refused at submission". Both are changed: a peer request that carries no
  reply key, for a pair with no edge, is held, on one host and between hosts.
  The prescribed submissions in "Addressing" and the changes list follow.
  The planner lists every other place where the companion gives `rejected`
  for a missing edge, among them the follow-up in "Correlation and Replies"
  whose edge is not declared ("MUST likewise produce a rejected Result"), and
  brings each to the operator: D17 does not decide them.

**Acceptance.**
- Each item is changed in the companion or its schemas, each changed
  normative sentence has a row in `revision/ledger.md` and a class in
  `draft/peer/coverage.toml`, and the changes appendix has an entry.
- No sentence of either draft contradicts the changed ones: the planner lists
  every other place that states each rule, and the verifier reads them.
- No fixture or signed case changes its expected outcome, unless one pins a
  refusal at submission for a missing edge; the planner names any such case.
- The gate, `python3 site/build_site.py --check` and
  `node site/tools/test_validator.mjs` pass.
