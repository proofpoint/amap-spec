# Step 10: Non-goals (#48), #31, references (#30), editorial pass (#36) (plan)

The step can be planned as briefed. **One point touches a decision in
`revision/DESIGN.md` section 2, and the operator must confirm it before the
step is merged:**

- **D2 says the companion's text "moves verbatim in the companion's -00".**
  This brief edits the companion: #31 demotes a requirement of "The Fleet
  Roster", and the #30 and #36 fixes change its references and a few
  sentences. After this step, `draft-rapp-ammp-peer-00` is no longer the
  verbatim -00 text. The options are:
  (a) read D2's "verbatim" as describing the move (steps 02 and 03, checked
  by their move scripts) and allow reviewed edits afterwards, each listed in
  the companion's "Changes" appendix. This is what the plan does, because
  the brief asks for it explicitly;
  (b) keep the companion's -00 verbatim, and leave its part of this step
  (sections 4.10 to 4.13 below, ledger rows 10-3 and 10-4) to the
  companion's -01. The core's part of the step stands without it.
  If the operator chooses (b), the implementer skips those sections; nothing
  else in the plan depends on them.

This is an `operator` step, so every outcome in section 5 is a proposal for
the editor. The points where the editor's judgment matters most are listed
in section 8. Each has a proposed answer and its alternatives:

1. How JSON Schema 2020-12 is cited (8.1).
2. What happens to `valid/notice-unknown-member.json` when "Golden Examples"
   keeps only the two rejections (8.2).
3. How #31 is resolved (8.3), and the four other sentences that bind "the
   deployment" (8.4, not changed).
4. The non-goal claim that the peer profile has "no discovery mechanism"
   (8.5).
5. The capitalization convention before Terminology (8.6).
6. Where the open question "Identity between Runtimes" goes (8.7).

## 1. Outcome

When the step is done:

- **Non-goals** (`sec-non-goals`) carries the eight exclusions of #48, one
  line each, and the A2A non-goal reads as #42 step 1 asks: no remote task
  execution or capability invocation, no execution semantics in a message,
  and agent-to-agent messages through the runtimes as ordinary use. None of
  it carries a BCP 14 keyword.
- **#31**: the companion's Fleet Roster no longer puts a requirement on "the
  deployment". The exposure the roster depends on is described without a
  keyword.
- **#30**: JSON Schema 2020-12 is cited as the JSON Schema project publishes
  it, Core and Validation together; RFC 8792 is informative in the core and
  cited in the companion, whose blocks it folds; RFC 3864 is normative in the
  companion; `ACP-MERGER` has a target; the Fleet-Roster Schema appendix
  cites JSON Schema like the other schema appendices; and the core cites
  `IMPLEMENTING.md` informatively (D7), as `[AMMP-IMPL]`.
- **#36**: every item that is still open is fixed (section 2, finding 6,
  lists each item and its state).
- **Examples**: sections 5, 6 and 7 show the suite fixtures that "Golden
  Examples" shows today, in place of the four hand-written
  `draft/examples/` documents. "Golden Examples" keeps the two rejections
  and points to the inline examples. The four example files leave the
  repository, and with them their entries in `check_render.py`'s map.
- **Open questions** (`sec-why-ietf`) no longer asks whether the profile
  belongs in a companion, and no longer asks companion questions; the
  question on identity between Runtimes moves to the companion.
- **The changes appendices** are consolidated: the core's
  (`app-history`) is one list in one voice, at most 600 words, each entry
  saying what changed and why; the companion's lists what this step changed
  in it.

Measured in the trial run (finding 9): the core rendering goes from 19,115
words to about 18,600 (the limit is 24,000, D1). Four normative sentences
change: two in the core, two in the companion (section 5).

## 2. Findings

What I checked, and how.

**1. The gate and the counts today.** On `step-10-nongoals-references-editorial`
(from `rev-01` at step 09), `python3 fixtures/validate.py && make -C draft`
passes: "121 fixtures checked, 0 unexpected", "114 signed peer cases and 10
MIME cases checked, RFC 8032 vectors ok, 0 unexpected"; core coverage "91
normative sentences in scope: 24 fixture, 3 informative, 58 operational, 6
unclassified"; companion "160 normative sentences in scope: 64 fixture, 6
informative, 90 operational, 0 unclassified". `wc -w`: core 19,115, companion
19,171. The core's changes appendix renders at 629 words (measured as in
section 7, step 2); the companion's at 100.

**2. Which sentences are normative, and which tool reads them.** I read
`draft/tools/normative.py`. `normdiff.py` reads every normative sentence in
`<middle>` and `<back>` (not `<figure>`, `<sourcecode>`, `<name>` or
`<references>`). `check_coverage.py` reads only `in_coverage_scope`: anchors
`sec-3` to `sec-10` in the core, `sec-directory`, `sec-roster` and
`sec-peer*` in the companion. `sec-1`, its subsections (`sec-non-goals`,
`sec-why-ietf`, ...), `terminology`, `sec-11`, `sec-12` and the appendices
are outside coverage but inside normdiff. Outside `sec-4` to `sec-10`, the
core has exactly six normative sentences today: `5825f08c1461`
(`terminology`, Drop), `387752d33fd2`, `4d3b08b9491e`, `a29a62f8a8ee`,
`e5e56ee6d643` (`sec-11`), and `a673c816eda5` in `app-g`
(`fx-notice-unknown-member`: "The Runtime-authored envelope is OPEN: a
consumer MUST ignore a member it does not recognize, at every level ()."). The
Introduction, including Non-goals and the open questions, has none, and must
not gain one (section 6, A6).

**3. How the examples are synced, and what removing them breaks.** I read
`draft/tools/sync_sources.py`, `check_render.py` and `drafts.py`:

- `sync_sources.py` maps `ex-<stem>` to every `*.json` in the draft's own
  `examples/` directory, and `<anchor>-src` to each `fixtures.toml` entry. A
  JSON block whose anchor maps to no file fails ("UNMAPPED"); a listed
  fixture with no block fails ("NOT IN DRAFT"); an example file with no block
  does **not** fail (the `missing` list skips `ex-` and `schema-`). So the
  example files must be deleted, not just their figures: "leave the sync
  roster" means leave `draft/examples/`.
- `check_render.py` check 7 validates each example against a schema named in
  `EXAMPLE_SCHEMAS`, and fails on a map entry that no draft's `examples/`
  holds ("stale map entry"). Deleting the four core examples therefore makes
  the gate fail until their four entries (`deliver-notice.json`,
  `inbound-message.json`, `result.json`, `submit-request.json`) leave the
  map. That is the gate asking for its own cleanup, not a loosening: the
  check still runs on `draft/peer/examples/directory.json`, and an unmapped
  file in any `examples/` still fails.
- `check_render.py` check 1 compares every figure whose anchor does not start
  `ex-` with the file its `<name>` caption names. A fixture figure in the
  body works exactly as `fx-identity-basic-src` in `sec-9` does today.
- `fixtures.toml`'s `[policy] max_inline = 10, min_inline = 6` and its
  `placement` field are read by no tool (`grep -rn 'min_inline\|placement'
  draft/tools fixtures` finds nothing in the draft tools). `placement` is a
  record for people; set it to `"body"` for the four moved fixtures. With
  `notice-unknown-member` removed (8.2) six entries remain, which still meets
  `min_inline`.

**4. JSON Schema 2020-12, and what the draft actually uses.** Checked on the
web (2026-12-16):

- datatracker: `draft-bhutton-json-schema-01`, "JSON Schema: A Media Type
  for Describing JSON Documents", Wright, Andrews, Hutton, Dennis, revision
  -01 dated 2022-06-10, **Expired Internet-Draft (individual)**. Also
  `draft-bhutton-json-schema-validation-01`, "JSON Schema Validation: A
  Vocabulary for Structural Validation of JSON", Wright, Andrews, Hutton,
  2022-06-10, expired.
- json-schema.org: `https://json-schema.org/draft/2020-12/json-schema-core`
  and `.../json-schema-validation` carry the same titles and authors (editors
  Wright, Andrews, Hutton; Dennis on Core), dated **16 June 2022**. The
  specification page (`https://json-schema.org/specification`) lists Core and
  Validation as the 2020-12 specification.
- The draft's reference today has the json-schema.org target, the datatracker
  date, and an `Internet-Draft` seriesInfo: #30's mismatch.
- The schemas use `type`, `const`, `enum`, `minLength`, `pattern`,
  `minItems` and `minimum` (validation vocabulary, defined in the Validation
  document) as well as `properties`, `items`, `allOf`, `if`/`then` and
  `additionalProperties` (applicators, in Core). Citing Core alone leaves
  most of the keywords the schemas use without a citation. The plan cites
  both, as one `<referencegroup>` under the existing anchor, so no `xref`
  changes.
- **xml2rfc 3.34.1 renders the `<referencegroup>` offline with no warning**
  (trial render of the core with the group and the `ACP-MERGER` target, in
  the scratch copy; the group prints both entries under
  `[JSON-SCHEMA-2020-12]`). `normative.py` skips `references` and
  `reference`, so the group adds no normative sentence.

**5. `ACP-MERGER`.** The announcement is the LF AI & Data community blog post
"ACP Joins Forces with A2A" (its heading), by Kate Blair (IBM Research) and
Todd Segal (Google), at
`https://lfaidata.foundation/communityblog/2025/08/29/acp-joins-forces-with-a2a-under-the-linux-foundations-lf-ai-data/`,
dated 29 August 2025 by its URL (the page shows "last updated" 4 September
2025). The draft's entry has a different title ("Agent Communication
Protocol merges into the Agent2Agent project"), the organization as author,
and no target. The plan gives it the target and the post's real title and
authors.

**6. #36, item by item, against the text as it is now.**

| #36 item | State now | This step |
|---|---|---|
| "runtime"/"Runtime", "agent"/"Agent" mixed before Terminology | Abstract all lowercase; Introduction lowercase except step 06's sentence in `sec-why-a-filesystem-namespace-rather-than-an-api-rpc-or-queue`, the peer bullet of `sec-non-goals`, and `sec-why-ietf` (capitalized) | Lowercase throughout the Abstract and Section 1 (4.2, 8.6) |
| Inside Terminology: "runtime-owned" (Volume), "0-based ordinal" (Sidecar), "the peer tree" (Admitting Component) | All three still there; Admitting Component is now in the companion | Fixed (4.3, 4.11) |
| The invariant quoted three ways | Abstract and "The approach" agree; `sec-3-2` reads "may depend on the Agent or the Connector behaving" | `sec-3-2` brought to the same words (4.4) |
| "Every message defined by this document is a JSON text" | Still in `sec-2` | Fixed (4.3) |
| Volume: "No implementation may depend on that name or any other" | Still in `terminology`; `sec-4` repeats the `<volume-root>` point | Sentence cut; `sec-4`'s repeat cut (4.3, 4.5) |
| "the gate" used before the suite is defined | `app-b` ("the conformance gate"), `app-g` twice ("The conformance gate's own errors"); companion `app-g` once, `app-h` twice | "the validator" (4.8, 4.11) |
| Figure 1 uses "(S9)" and "(S7.2)" | Still in `ex-volume-layout` | Cut (4.5) |
| Inbound presentation's untrusted-content list | Gone since step 08 (`sec-7-1` says "Every sender-originated string in the Notice and the Inbound Message is untrusted content") | Nothing |
| Inbound attachments: "its own Namespace's inbound/notices/ tree" | Still in `sec-7-2` (`14fd39c68c4a`) | Names the tree the Notice was read from (4.6, row 10-2) |
| "A Connector relays only deliver Notices" | Still in `sec-7-1` | Scoped to `inbound/` (4.6) |
| "Written whole and atomically" titles (directory, roster) | Both still there | Retitled (4.11) |
| Deletion table: inbound row "Runtime only", then the Connector may move or delete | Still in `sec-4-2` | "Runtime only." becomes "Runtime." (4.5) |
| "Its first use is a Connector's per-Notice outcome file" | Gone from `sec-4-1`; still in `sec-11-15` ("Its first use, a per-Notice outcome file") | "One use" (4.7) |
| peer-notice schema `in_reply_to`: "REQUIRED on a result by prose" | Still in `schemas/peer-notice.schema.json` | **Not here**: a schema description is step 11's (section 9) |
| Peer: "floor" has no initial value | Still so in `sec-peer-replay` | Stated (4.11); `fixtures/peer-signed/check_cases.py` line 241 treats an unset floor as no bound (`max(lb, floor) if floor is not None else lb`) |
| Peer: key-rotation rationale gives the wrong cause for +F | Still in `sec-peer-keys` | Gives clock skew (4.11) |
| Peer: Presentation's `from` omits "or a verified statement" | Still in `sec-peer-presentation` (`6f7ddfd9708b`); `sec-peer-addr` already says "from the restricted write path or from a verified statement" | Fixed (4.11, row 10-4) |
| Security Considerations, digest MUST; multiply-linked SHOULD | Settled in step 09 (`sec-11` opening names `sec-11-8` as stating its own requirement; `sec-11-2` no longer states a link rule) | Nothing |
| Appendix K: "three modes: move, ledger, and in-memory" | Still in `app-i` | Cut (4.9) |

**7. The open questions (`sec-why-ietf`).** "Document structure" asks whether
the profile belongs in a companion: settled by D2. "Registries" names the
Control Notice's vocabularies, which are the companion's (the core's
`sec-iana-open` no longer mentions them; the companion's `sec-iana-open`
asks the same question). "Identity between Runtimes" is about the
companion's statement and keys (#27, #50). The other four questions are the
core's.

**8. The Non-goals claims, checked against the drafts.**

- "No rule in this document depends on a file's creation, access or
  modification time": true of the core. The only age rules are retention
  (`sec-4-2`: "Runtime-side deletion SHOULD be age-based and generous";
  "retention MUST be conservative and age-based"), which say nothing about
  how age is measured. The companion's time rules use document members
  (`ts`, `written_at`, `sender_since`), not file times; the non-goal speaks
  for the core only.
- "Single writer and single drainer": `sec-4-1`, `147b9121c88b`.
- Atomic rename and refusing symbolic links and special files: `sec-4-1`
  ("All writes are atomic", "Write-side path discipline", "Read-side
  discipline"). The non-goal names these properties, not the system calls
  #48 names (`O_NOFOLLOW`, `openat`), which step 07 removed from the draft.
- Size caps: `sec-4-1`, `32ca35df3273`.
- "The seam is not the record": `app-i`, and `sec-11-13` ("The Runtime's
  record of what it sent belongs outside this protocol").
- #48's backup item says "the restore hazard is covered under Operational
  Considerations". The core has no such section; that is #45, Stage 2. The
  plan's bullet does not mention it.
- The current A2A bullet says the profile defines "no discovery mechanism".
  Since step 03 the companion defines the Fleet Roster ("naming the instances
  the Runtime has admitted"), which a reader may well call discovery (8.5).

**9. Trial run.** I copied the working tree (without `.git`) to the session
scratch directory and applied the examples part of section 4 there: moved
the four fixture figures into `sec-5`, `sec-6`, `sec-7` and `sec-7-3`,
removed the four `app-g` subsections and `fx-notice-unknown-member`,
removed the `notice-unknown-member` entry from `fixtures.toml`, deleted
`draft/examples/`, and removed the four `EXAMPLE_SCHEMAS` entries. `make -C
draft` passed: "draft/draft-amap.xml: 12 json blocks mapped to files, 0
differ, 0 unmapped, 0 expected but absent", both `check_render` OK, coverage
unchanged, fixtures green. The figures render as Figures 2 to 5 at sections
5, 6, 7 and 7.3. The core went to 18,518 words before the other edits; the
other edits add roughly 100 to 200 words in all, and the consolidated
changes appendix removes about 40. Separately, the trial render with the
`<referencegroup>` produced no xml2rfc warning beyond the two that the
current drafts already produce (`consensus`, document date).

**10. Dead ends for the implementer.**

- Do not remove only the `ex-*` figures and leave the files: the gate passes,
  but the brief's "leave the sync roster" is not met. Do not remove the files
  and leave `EXAMPLE_SCHEMAS`: `check_render` fails on stale entries.
- Do not rename the moved figures' anchors. `sync_sources.py` maps
  `<fixtures.toml anchor>-src`; a renamed figure is "UNMAPPED" and the entry
  "NOT IN DRAFT".
- Do not use `xi:include` or a bibxml fetch for the new references: the build
  is offline (`check_render` check 5). Write each `<reference>` inline, like
  the existing ones.
- Do not add a `section=` attribute to any core xref to `AMMP-PEER`; core
  xrefs to the companion are bare today and `check_render` checks section
  numbers only in the other direction.
- Do not reflow or re-indent unrelated XML: reviewers read normdiff and the
  XML diff, and xml2rfc ignores the whitespace.
- `make -C draft sync` writes only JSON blocks; it does not move figures.
  Move the figure XML by hand, then run `sync` (it should report 0 differ).
- The document date (`<date year="2026" month="October" day="21"/>`) draws an
  xml2rfc warning. Leave it: it is set when the editor submits.

## 3. Files

| File | Change |
|---|---|
| `draft/draft-amap.xml` | Sections 4.1 to 4.9 |
| `draft/peer/draft-ammp-peer.xml` | Sections 4.10 to 4.13 (only under D2 option (a)) |
| `draft/fixtures.toml` | Four entries get `placement = "body"`; the `notice-unknown-member` entry is removed (8.2) |
| `draft/examples/deliver-notice.json`, `inbound-message.json`, `result.json`, `submit-request.json` | `git rm` (the directory goes with them) |
| `draft/tools/check_render.py` | Remove the four core entries from `EXAMPLE_SCHEMAS`; update the check-7 docstring (4.14) |
| `draft/coverage.toml` | Re-key `14fd39c68c4a` to the reworded sentence (4.15) |
| `draft/peer/coverage.toml` | Remove `cbdca96264c7`; re-key `6f7ddfd9708b` (4.15) |
| `dist/draft-rapp-ammp-01.xml`, `.txt`; `dist/draft-rapp-ammp-peer-00.xml`, `.txt` | Regenerated by `make -C draft`, never edited |
| `draft/README.md` | Layout line for the core's `examples/` (4.16) |
| `CLAUDE.md` | The known-open timestamp bullet no longer says the unknown-member fixture is printed in the draft (4.16) |
| `revision/ledger.md` | Rows 10-1 to 10-4 (section 5) |

Not changed: `schemas/`, `fixtures/`, `IMPLEMENTING.md`, `CONFORMANCE.md`,
`README.md` (no count, name or version changes), `spec/`, `site/`,
`.github/`, `revision/PLAN.md`.

## 4. Text changes

Wording in quotes is the proposed text. The implementer may rewrap lines; any
other change of wording is a deviation to report. Lines not mentioned stay
byte-identical.

### 4.1 `<section anchor="sec-non-goals">`: replace the list

Keep the section's closing paragraph ("Every obligation in this document is
grounded ...") unchanged. Replace the `<ul>` with these eleven items, in this
order (the first and third are today's, unchanged):

1. **"AMMP is not a mail transport."** Unchanged.
2. **A2A (#42 step 1)**, replacing today's second item:

   > **AMMP is not agent-to-agent RPC.** It defines no remote task execution
   > or capability invocation, and it does not replace direct
   > agent-interaction protocols such as A2A (`<xref target="sec-3-4"/>`). A
   > message carries no execution semantics: its recipient, a person or an
   > agent, decides what to do with it under its own runtime's policy.
   > Agents can write to one another through their runtimes, as messages.
   > The optional peer-origin profile (`<xref target="AMMP-PEER"/>`) gives
   > messages between agents of one principal their own tree, and carries
   > them between hosts as ordinary mail signed by the sending runtime; it
   > defines no call or return semantics and no transport of its own.

   #42's draft wording had "Agents MAY exchange messages ..." and pointed to
   a new informative section. The keyword is dropped (the Introduction
   carries no requirements, and the sentence binds no conformance class), and
   the section is #42 step 2, not in -01. "No discovery mechanism" is dropped
   (8.5).
3. **"AMMP is not a policy language."** Unchanged.
4. > **AMMP is not a high-throughput queue.** Throughput is not a goal
   > (`<xref target="sec-3-3"/>`): millions of pending requests, deep or
   > date-sharded directory trees, and requests bundled into archives are
   > out of scope.
5. > **One writer and one drainer.** Several writers or drainers on one
   > namespace, parallel processing, failover and redundant storage
   > locations are out of scope: the safety argument rests on a single writer
   > and a single drainer per namespace (`<xref target="sec-4-1"/>`). High
   > availability belongs inside the runtime, not at this boundary.
6. > **No object-store or remote-file backends.** The volume needs a
   > filesystem with atomic rename, on which the runtime can refuse symbolic
   > links and special files (`<xref target="sec-4-1"/>`). Object stores and
   > remote-file protocols, such as S3-style storage or SFTP, do not in
   > general provide these.
7. > **No streaming.** Long-running writes and sparse files are out of scope:
   > each document and attachment is written whole before it is published,
   > and the runtime caps sizes (`<xref target="sec-4-1"/>`).
8. > **No mailbox folders.** This document does not map a mail store's
   > folders onto the tree.
9. > **No backup coordination.** Pausing or synchronizing either side for a
   > backup is an operator concern outside this protocol.
10. > **No journaling or compliance archive.** The volume is not the record of
    > what was exchanged; a runtime that needs one keeps it outside this
    > protocol (`<xref target="sec-11-13"/>`).
11. > **No dependence on file timestamps.** No rule in this document depends
    > on a file's creation, access or modification time. Where a rule depends
    > on age, as retention does (`<xref target="sec-4-2"/>`), how the runtime
    > measures it is its own choice.

All of it is lowercase for the defined terms, per 4.2. None of it carries an
uppercase BCP 14 keyword (A6). `<strong>` titles as in the existing items.

### 4.2 Abstract and Section 1: lowercase defined terms (#36)

Convention (8.6): before Terminology, "runtime", "connector", "agent",
"namespace" and "volume" are ordinary lowercase words; from Section 2 on,
the defined terms are capitalized, as today. Section 1 means `sec-1` and all
its subsections, including `sec-non-goals` and `sec-why-ietf`.

Changes, all keyword-free:

- `sec-why-a-filesystem-namespace-rather-than-an-api-rpc-or-queue`: in the
  sentences step 06 added ("The Volume is therefore a trust boundary ...
  through one Namespace."), "Volume", "Runtime", "Agent", "Agents" and
  "Namespace" become lowercase.
- `sec-why-ietf`: "a Runtime and Connectors built separately" becomes "a
  runtime and connectors built separately"; "cooperating Agents" becomes
  "cooperating agents"; "how an Agent's identity is established" becomes "how
  an agent's identity is established"; in the remaining questions, "Runtime"
  and "Connector" become lowercase where they appear (for example "whether a
  connector should be able to tell its runtime that a notice has been
  handled"). Member names in `<tt>` are untouched.
- `sec-non-goals`: per 4.1.
- The Abstract: "the JSON message shapes" becomes "the JSON document shapes"
  (the #36 point about "message" in Conventions applies here too). Nothing
  else changes; it is already lowercase.

The implementer runs the check in section 7, step 9, which lists every
capitalized defined term left in the Abstract and Section 1; the only
expected survivors are inside `<tt>`, in titles of references or protocols
("Agent Mediated Messaging Protocol", "Agent2Agent"), and at the start of a
sentence.

### 4.3 `<section anchor="sec-2">` and `<section anchor="terminology">` (#36)

- `sec-2`, first paragraph after the boilerplate: "Every message defined by
  this document is a JSON text as defined by ..." becomes "Each document
  defined in Sections 5 to 9 is a JSON text as defined by ...", with
  "Sections 5 to 9" written as `Sections <xref format="counter"
  target="sec-5"/> to <xref format="counter" target="sec-9"/>` (the form
  `sec-10-3` already uses). The rest of the paragraph is unchanged.
- `terminology`, **Volume**: "the runtime-owned filesystem tree" becomes
  "the Runtime-owned filesystem tree"; the last sentence, "No implementation
  may depend on that name or any other.", is cut (the preceding "nothing in
  the protocol derives from its name" already says it).
- `terminology`, **Sidecar**: "with each blob named by a 0-based ordinal"
  becomes "with each blob named by its Ordinal".

No normative sentence changes. (`5825f08c1461`, Drop, is not touched.)

### 4.4 `<section anchor="sec-3-2">`: the invariant (#36)

The invariant becomes, word for word, the one "The approach" quotes, with the
defined terms capitalized:

> **Invariant.** No security property depends on the Agent — or on the
> Connector speaking for it — behaving correctly. Enforcement is entirely
> Runtime-side. A compromised Agent or Connector can at most write a
> well-formed request that the Runtime then refuses.

The Abstract quotes the first sentence only, in lowercase, as today. Keyword
check: "may" leaves the sentence; there was no uppercase keyword.

### 4.5 `<section anchor="sec-4">` and `<section anchor="sec-4-2">` (#36)

- Cut the paragraph "`<volume-root>` is a deployment's name for the Volume
  root; nothing in this protocol derives from it." It repeats Terminology
  (Volume).
- `ex-volume-layout` (a `type="text"` block, not synced): in the line
  `identity.json           # runtime/provisioner: Binding Record (S9)` cut
  ` (S9)`; in the line `#   ordinals 0 1 2 ... (S7.2)` cut ` (S7.2)`. No
  other change to the figure.
- `sec-4-2`, the inbound row, "May be deleted by" cell: "Runtime only." becomes
  "Runtime." The sentence after it ("Where a deployment leaves inbound
  writable, the Connector MAY move or delete ...") is unchanged, so its id
  does not change.

### 4.6 `<section anchor="sec-5">` to `<section anchor="sec-7-3">`: the examples, and two #36 fixes

**Examples.** Replace each illustrative figure with the fixture figure
"Golden Examples" holds today, moved byte for byte (then re-indented to its
new depth) with its anchor and `<name>` unchanged:

| Section | Figure removed | Figure moved in (from `app-g`) |
|---|---|---|
| `sec-5` | `ex-submit-request` (`draft/examples/submit-request.json`) | `fx-request-attachments-src` (`fixtures/valid/request-attachments.json`) |
| `sec-6` | `ex-result` | `fx-result-attachments-held-src` (`fixtures/valid/result-attachments-held.json`) |
| `sec-7` | `ex-deliver-notice` | `fx-notice-clean-ref-src` (`fixtures/valid/notice-attachment-clean-ref.json`) |
| `sec-7-3` | `ex-inbound-message` | `fx-message-clean-src` (`fixtures/valid/message-clean.json`) |

Each figure sits where the removed one sat. The `pins` sentences that
introduce them in `app-g` are not carried over: each says something the
section around the new position already states (`sec-4-1` and `sec-5-1` for
ordinals and no outbound `content_ref`; `sec-7-2` and `sec-10-3` for the
binding and "relaying, not fetching"; `sec-7-3` for keying on the notice
identifier; `sec-6-1` for the index binding and one governing outcome).
Instead, the sentence that already names each section's schema gains a
pointer to the figure:

- `sec-5`: "The normative shape is `<xref target="app-a"/>`." becomes "The
  normative shape is `<xref target="app-a"/>`, and
  `<xref target="fx-request-attachments-src"/>` is a valid request from the
  conformance suite." The rest of that paragraph is unchanged.
- `sec-6`: "Its normative shape is `<xref target="app-b"/>`, and it is open
  (`<xref target="sec-10-1"/>`)." becomes "Its normative shape is
  `<xref target="app-b"/>`, and it is open (`<xref target="sec-10-1"/>`);
  `<xref target="fx-result-attachments-held-src"/>` is a valid Result from
  the conformance suite."
- `sec-7`: the same pattern for `<xref target="app-c"/>`, ending
  "`<xref target="fx-notice-clean-ref-src"/>` is a valid Notice from the
  conformance suite."
- `sec-7-3`: "Its normative shape is `<xref target="app-d"/>`, and its
  Descriptors follow `<xref target="sec-7-2"/>`." becomes "... follow
  `<xref target="sec-7-2"/>`; `<xref target="fx-message-clean-src"/>` is a
  valid Inbound Message from the conformance suite."

The sentence in `sec-5` "An Agent's only outbound action is writing a Submit
Request to `outbound/req-<id>.json` in its Namespace, as a JSON text
`<xref target="RFC8259"/>`, after any Sidecar bytes" loses ", as a JSON
text `<xref target="RFC8259"/>`," (stated once, in `sec-2`, 4.3). No keyword.

None of these sentences carries a keyword; the `sec-5` sentence "The
envelope is closed at every level: a Runtime MUST reject ..." is a different
sentence and is not touched (the split falls at its period).

**`sec-7-1` (#36).** "A Connector relays only `deliver` Notices." becomes
"From `<tt>inbound/</tt>`, a Connector relays only `deliver` Notices." It is
its own keyword-free sentence (the `MUST drop` sentence after it is not
touched).

**`sec-7-2` (#36), row 10-2.** The sentence "A Connector MUST resolve
published bytes only within its own Namespace's `inbound/notices/` tree and
MUST reject any `content_ref` that does not match the pinned pattern."
(`14fd39c68c4a`) becomes:

> A Connector MUST resolve published bytes only within the
> `<tt>notices/</tt>` directory of the tree it read the Notice from, in its
> own Namespace, and MUST reject any `<tt>content_ref</tt>` that does not
> match the pinned pattern.

This is the tree rule of `sec-4-1` ("`content_ref` resolves only within the
`notices/` directory of the tree the enclosing document was read from")
applied here. In the core alone the one tree is `inbound/`, so the
requirement is unchanged for an implementation without the profile (`keep`).
Expected id `1179040d9242`; confirm with `check_coverage.py --emit`.

### 4.7 `<section anchor="sec-11-15">` (#36)

"Its first use, a per-Notice outcome file, is written by the receiving Agent
..." becomes "One use, a per-Notice outcome file, is written by the receiving
Agent ...". Keyword-free; the `MUST NOT` sentence later in the paragraph is
not touched.

### 4.8 Appendices `app-b` and `app-g` (examples, #36)

- `app-b`: "is enforced as a named post-check by the conformance gate
  (`<xref target="app-h"/>`)" becomes "is enforced as a named post-check by
  the suite's validator (`<xref target="app-h"/>`)".
- `app-g`: remove the subsections `fx-request-attachments`,
  `fx-notice-clean-ref`, `fx-message-clean` and `fx-result-attachments-held`
  (their figures moved, 4.6) and `fx-notice-unknown-member` (8.2). Keep
  `fx-notice-ref-mismatch` and `fx-request-extra-field`, in that order. In
  each, "The conformance gate's own errors for this document:" becomes "The
  validator's own errors for this document:".
- `app-g`, the introductory paragraph, becomes:

  > *(Normative.)* The two documents below are reproduced byte-verbatim from
  > the conformance suite (`<xref target="app-h"/>`): two rejections that
  > schema validation alone does not explain, or that a reader might expect
  > to pass. A valid example of each document type is shown with the section
  > that defines it: a Submit Request in `<xref target="sec-5"/>`, a Result
  > in `<xref target="sec-6"/>`, a Deliver Notice in
  > `<xref target="sec-7"/>`, an Inbound Message in
  > `<xref target="sec-7-3"/>` and a Binding Record in
  > `<xref target="sec-9"/>`. The suite itself is the authority.

  `fx-notice-ref-mismatch` is referenced from `app-h` and keeps its anchor.

Removing `fx-notice-unknown-member` removes the one normative sentence in
`app-g`, `a673c816eda5` (row 10-1).

### 4.9 `<section anchor="app-i">` (#36)

"Today exactly one reference Connector carries a private workaround for the
underlying problem — a writability-probing fallback with three modes: move,
ledger, and in-memory. There is no second data point yet ..." becomes "Today
one Connector carries a private workaround for the underlying problem. There
is no second data point yet ...". Keyword-free (`app-i` carries none, and must
not).

### 4.10 `<section anchor="sec-why-ietf">`: the open questions

- The paragraph "Much of this document records why a rule is the way it is,
  because the reasoning is what a reviewer needs in order to disagree with
  it." begins instead "Where this document records why a rule is the way it
  is, it does so because the reasoning is what a reviewer needs in order to
  disagree with it." (Stage 1 cut most of the rationale.) The rest of the
  paragraph is unchanged.
- **Registries**: "Whether the wire version, the Result `reason_code`
  vocabulary, or the Control Notice's outcome and cause vocabularies should
  be governed by IANA (`<xref target="sec-12"/>`)." becomes "Whether the wire
  version or the Result `reason_code` vocabulary should be governed by IANA
  (`<xref target="sec-12"/>`). `<xref target="AMMP-PEER"/>` asks the same of
  its own vocabularies."
- **Identity between Runtimes**: removed from the core; it moves to the
  companion (4.12, 8.7). If the operator chooses D2 option (b), it stays in
  the core unchanged instead.
- **Document structure**: removed (settled by D2).
- The other four questions stay (lowercase per 4.2).

### 4.11 Companion: #31, the #36 items, and the gate wording

Only under D2 option (a).

**`sec-roster`, #31, row 10-3.** In the bullet "Readability is split between
the parties that can observe it.", replace "The deployment MUST expose that
location read-only to each Agent it points at the roster, and SHOULD stop
pointing Agents at the roster before, or together with, ceasing to expose
it." (`cbdca96264c7`) with:

> Exposing that location, read-only, to each Agent it points at the roster
> is the deployment's part, and so is ceasing to point Agents at the roster
> before, or together with, ceasing to expose it; neither is an obligation of
> a conformance class.

The bullet's other sentences ("A Runtime cannot observe a mount.", the
Runtime's `MUST` (`7267ff5ab634`), "A roster written where nothing is
exposed is inert, not a violation ...") are unchanged. The "Conveyed" bullet
(`6e9aa8a5b268`) is not changed (8.4).

**`sec-roster` and `sec-directory`, the "Written whole and atomically"
titles.**

- `sec-directory`: the bullet title becomes "**Adopted before published.**"
  The sentence is unchanged (`6586e6a85b8d`). The directory's atomic write is
  the core's `sec-4-1` rule, since `directory.json` is in the Volume tree.
- `sec-roster`: the bullet title becomes "**Adopted before listed.**" The
  sentences are unchanged (`dd0bd74c212f`). The roster's location is the
  deployment's, outside the Volume tree, so nothing in either draft requires
  it to be written atomically; the old title implied a rule no sentence
  stated. Whether to add one is an `add` for the editor, not this step (8.3).

**`sec-conventions`, Admitting Component.** "It does not hold write authority
over the peer tree" becomes "It does not hold write authority over the
`<tt>peer/</tt>` Tree" (Tree is a core term, which `sec-conventions` imports).

**`sec-peer-replay`, the floor.** The list item "**floor** is set only by
recovery and by window changes, both below." gains: "Until one of them sets
it, there is no floor, and `<tt>lower</tt>` is `<tt>H − P</tt>`." Keyword-free;
it states what `check_cases.py` already does.

**`sec-peer-keys`, the key-retirement bound.** "... receivers keep the old key
valid until at least T + F + P, because a statement signed at T can carry a
`ts` up to T + F, and arrive up to P after that." becomes "... receivers keep
the old key valid until at least T + F + P: a receiver accepts a `ts` up to F
ahead of its own clock, to allow for clock skew, so a statement signed at T
can carry a `ts` up to T + F, and it can arrive up to P after that."
Keyword-free.

**`sec-peer-presentation`, row 10-4.** "on this tree, `message.from` is
asserted by the Runtime from the restricted write path
(`<xref target="sec-peer-addr"/>`)" becomes "on this tree, `message.from` is
asserted by the Runtime from the restricted write path or from a verified
statement (`<xref target="sec-peer-addr"/>`)", the words `sec-peer-addr`
already uses. The requirement ("MUST NOT convey that the sender is
unauthenticated") is unchanged (`keep`). Expected id `037f2b87993f`; confirm
with `--emit`.

**"the gate".** `app-g`: "The conformance gate's own errors for this
document:" becomes "The validator's own errors for this document:". `app-h`:
"exists for the gate alone" becomes "exists for this self-check alone"; "Also
invisible to the gate:" becomes "Also invisible to the validator:".

### 4.12 Companion: the open question moved in

Only under D2 option (a). Add, as the last child of
`<section anchor="sec-intro">`, a subsection
`<section anchor="sec-open-questions" removeInRFC="true">` named "Open
Questions", with one paragraph: the core's "Identity between Runtimes"
bullet, verbatim from "The peer-origin profile signs traffic between hosts
..." to "... nor carry the statement's members.", with two edits: "The
peer-origin profile signs" becomes "This document signs", and the xref to
`AMMP-PEER` becomes `<xref target="sec-peer-keys"/>`. Precede it with the
bold lead-in "**Identity between Runtimes.**". As a subsection of
`sec-intro` it renumbers no top-level section of the companion, and the core
cites the companion only with bare xrefs.

### 4.13 Companion: references (#30)

Only under D2 option (a).

- `JSON-SCHEMA-2020-12`: replace the `<reference>` with the same
  `<referencegroup>` as the core (4.17), byte for byte.
- `RFC3864`: move the entry from "Informative References" to "Normative
  References", unchanged. The informative references section then holds
  `RFC8792` (next item) and nothing else.
- `RFC8792`: add an informative entry, a copy of the core's, and in
  `sec-conventions` after the BCP 14 paragraph add the core's paragraph on
  folding, verbatim ("Long lines in the JSON examples and schemas in this
  document are folded using the single-backslash strategy of
  `<xref target="RFC8792"/>`. Each folded block begins ..."). Every schema
  block in the companion carries the RFC 8792 header line and nothing cites
  the RFC today.
- `app-roster`: "JSON Schema 2020-12; governs the fleet roster" becomes "JSON
  Schema 2020-12 `<xref target="JSON-SCHEMA-2020-12"/>`; governs the fleet
  roster", as in `app-directory`.

### 4.14 `draft/tools/check_render.py`

- `EXAMPLE_SCHEMAS`: remove the entries for `deliver-notice.json`,
  `inbound-message.json`, `result.json` and `submit-request.json`. Keep
  `directory.json`.
- Docstring, check 7: replace the sentence that names the four files ("none
  of "deliver-notice.json", ... carries the `notice-`/`message-`/`result-`
  prefix ...") with a general statement that keeps the reason: "An example's
  filename need not carry the prefix fixtures/validate.py dispatches on, and
  CLAUDE.md is explicit that picking a schema by filename for a real artifact
  is the wrong move." Nothing else in the file changes.

### 4.15 Coverage files

- `draft/coverage.toml`: the entry `id = "14fd39c68c4a"` gets the new id and
  text (4.6); class stays `fixture` with the same two fixtures; its note
  becomes "The fixtures pin the pattern; confining resolution to the notices/
  directory of the tree the Notice was read from is read behaviour, checked
  operationally." The header's history comment is unchanged (no baseline
  sentence moves). Counts stay 91 / 24 / 3 / 58 / 6.
- `draft/peer/coverage.toml`: delete the entry `id = "cbdca96264c7"` (the
  sentence no longer carries a keyword). Re-key `id = "6f7ddfd9708b"` to the
  new id and text (4.11), class `operational`, note unchanged. Counts go from
  160 (64 / 6 / 90) to 159 (64 / 6 / 89).

Use `python3 draft/tools/check_coverage.py <XML> --emit` to get each new
entry's id and text exactly as the tool extracts them.

### 4.16 Repository documents

- `draft/README.md`, section 0 (Layout): remove the line `examples/
  the core's illustrative JSON shapes (hand-written)`. The `peer/` line and
  the table row `ex-<stem>` stay (the companion still has an example).
- `CLAUDE.md`, the known-open bullet "Some fixtures break the timestamp
  definition": "`valid/notice-unknown-member.json`, printed in the Golden
  Examples, and 22 invalid ..." becomes "`valid/notice-unknown-member.json`
  and 22 invalid ...". (If the editor keeps the fixture inline, 8.2, this
  edit is dropped.)
- No count, version or file name in README, CONFORMANCE.md or CLAUDE.md's
  version table changes.

### 4.17 Core references (#30)

- `JSON-SCHEMA-2020-12` (normative): replace the `<reference>` with:

  ```xml
  <referencegroup anchor="JSON-SCHEMA-2020-12" target="https://json-schema.org/specification">
    <reference anchor="JSON-SCHEMA-CORE" target="https://json-schema.org/draft/2020-12/json-schema-core">
      <front>
        <title>JSON Schema: A Media Type for Describing JSON Documents</title>
        <author fullname="Austin Wright" initials="A." surname="Wright" role="editor"/>
        <author fullname="Henry Andrews" initials="H." surname="Andrews" role="editor"/>
        <author fullname="Ben Hutton" initials="B." surname="Hutton" role="editor"/>
        <author fullname="Greg Dennis" initials="G." surname="Dennis"/>
        <date month="June" day="16" year="2022"/>
      </front>
      <refcontent>JSON Schema 2020-12</refcontent>
    </reference>
    <reference anchor="JSON-SCHEMA-VALIDATION" target="https://json-schema.org/draft/2020-12/json-schema-validation">
      <front>
        <title>JSON Schema Validation: A Vocabulary for Structural Validation of JSON</title>
        <author fullname="Austin Wright" initials="A." surname="Wright" role="editor"/>
        <author fullname="Henry Andrews" initials="H." surname="Andrews" role="editor"/>
        <author fullname="Ben Hutton" initials="B." surname="Hutton" role="editor"/>
        <date month="June" day="16" year="2022"/>
      </front>
      <refcontent>JSON Schema 2020-12</refcontent>
    </reference>
  </referencegroup>
  ```

  indented to match the surrounding entries. Every existing
  `<xref target="JSON-SCHEMA-2020-12"/>` keeps working. (Alternative: 8.1.)
- `RFC8792`: move from "Normative References" to "Informative References",
  unchanged.
- `ACP-MERGER`: becomes

  ```xml
  <reference anchor="ACP-MERGER" target="https://lfaidata.foundation/communityblog/2025/08/29/acp-joins-forces-with-a2a-under-the-linux-foundations-lf-ai-data/">
    <front>
      <title>ACP Joins Forces with A2A</title>
      <author fullname="Kate Blair" initials="K." surname="Blair"/>
      <author fullname="Todd Segal" initials="T." surname="Segal"/>
      <date day="29" month="August" year="2025"/>
    </front>
    <refcontent>LF AI &amp; Data community blog</refcontent>
  </reference>
  ```
- `AMMP-IMPL` (new, informative; D7):

  ```xml
  <reference anchor="AMMP-IMPL" target="https://github.com/proofpoint/amap-spec/blob/main/IMPLEMENTING.md">
    <front>
      <title>Implementing AMMP</title>
      <author initials="D." surname="Rapp" fullname="Daniel Rapp">
        <organization>Proofpoint, Inc.</organization>
      </author>
      <author initials="T." surname="Adams" fullname="J. Trent Adams">
        <organization>Proofpoint, Inc.</organization>
      </author>
      <date year="2026"/>
    </front>
  </reference>
  ```

  The URL resolves once the operator promotes `rev-01` to `main` (the guide
  is on `rev-01` only today), which happens before any posting. Cite it once
  in the body: in `sec-10-3`, the first paragraph's last sentence
  "... is checked operationally; `<xref target="app-h"/>` lists those
  obligations." becomes "... is checked operationally;
  `<xref target="app-h"/>` lists those obligations, and
  `<xref target="AMMP-IMPL"/>` describes ways to meet them." Keyword-free. The
  changes appendix cites it too (4.18).

After this, `draft-amap.xml` cites every reference it lists (xml2rfc warns
otherwise; the trial render had no such warning).

### 4.18 `<section anchor="app-history">`: consolidate (core)

Replace the whole section body (after `<name>`) with the text below. It is
written once, in one voice, without overlap between entries, and replaces
every earlier step's entry. Measured as plain text it is about 560 words;
rendered (section 7, step 2) it must be at most 600 (A3).

> *(Informative.)*
>
> AMMP was specified and implemented before it was brought to the IETF. Its
> contract was versioned on its own scale, from 1.0.0 to 3.1.0, separately
> from the wire version (`<xref target="sec-10-1"/>`), and draft-rapp-ammp-00
> corresponds to contract 3.1.0. That history, with the reasons it gives for
> several rules in this document, is in the Historical Background appendix
> of draft-rapp-ammp-00, in the frozen contract text (`<tt>spec/contract.md</tt>`)
> and in the version control history of the repository at
> `<eref target="https://github.com/proofpoint/amap-spec"/>`. This appendix
> lists what has changed since draft-rapp-ammp-00. None of it changes the
> wire: `<tt>contract_version</tt>` is still `<tt>"2"</tt>`.
>
> - **The peer lane is a companion document.** The peer-origin profile, the
>   Peer Directory and the Fleet Roster moved to `<xref target="AMMP-PEER"/>`,
>   with their schemas, conformance requirements and cases, security
>   considerations and header-field registrations. This document keeps the
>   Volume rules a profile builds on, so an implementation that does not
>   support the profile is unaffected.
> - **Requirements state properties, not mechanism.** Reviewers found the
>   -00 too long, and much of it was detail a second implementation does not
>   need in order to interoperate. Each requirement now states what
>   interoperability or safety needs, and any means that achieves it
>   conforms. `<xref target="sec-4"/>` states what a Runtime's writes and
>   reads in a Namespace achieve (no symbolic link followed, no special file
>   blocked on, a created file always new, bounded reads) instead of the
>   system calls that achieve them, and no longer prescribes how each side
>   keeps to a single instance or how writers sharing a tree keep notice
>   identifiers distinct. Sections `<xref format="counter" target="sec-5"/>`
>   to `<xref format="counter" target="sec-9"/>` state only what a schema
>   cannot. `<xref target="sec-10"/>` and `<xref target="sec-11"/>` no longer
>   repeat requirements of earlier sections: Security Considerations
>   describes each threat and names the section that counters it.
>   `<xref target="AMMP-IMPL"/>` describes the mechanism, without
>   requirements.
> - **Two rules changed scope.** A `<tt>req_id</tt>` is never reused for the
>   life of a Namespace's `<tt>outbound/</tt>` tree. It need not be
>   monotonic, and the formula that derived it from the directory contents is
>   gone, because any value that is never reused interoperates. Rejecting or
>   stripping CR, LF and NUL now applies to each Agent-authored string
>   composed into a header field, with `<tt>body_text</tt>` placed only after
>   the header section the Runtime terminated, since a plain-text body
>   carries line breaks.
> - **Conformance.** A claim of either class covers validating the documents
>   the implementation emits and every obligation of Sections
>   `<xref format="counter" target="sec-4"/>` to
>   `<xref format="counter" target="sec-9"/>` that no validator can observe.
>   `<xref target="app-h"/>` keeps what a claim needs; its table of fixture
>   names, which the filename prefixes already determine, is gone.
> - **Framing and scope.** `<xref target="sec-3-3"/>` and the Introduction
>   say that the Volume is a trust boundary and not a queue, and why ingest
>   is by copy. The Non-goals now also exclude what readers had taken to be
>   in scope: high-throughput queueing, several writers or drainers,
>   object-store backends, streaming, mailbox folders, backup coordination,
>   journaling, and dependence on file timestamps. They also say that a
>   message carries no execution semantics.
> - **Definitions and examples.** `<xref target="sec-2"/>` defines every
>   timestamp as an `<xref target="RFC3339"/>` date-time. Sections
>   `<xref format="counter" target="sec-5"/>` to
>   `<xref format="counter" target="sec-7"/>` show conformance fixtures
>   instead of hand-written examples, so every example in this document is
>   checked by the suite.
> - **References.** JSON Schema 2020-12 is cited as the JSON Schema project
>   publishes it, Core and Validation together, rather than as an expired
>   Internet-Draft; RFC 8792 is informative.

Notes for the implementer:

- Step 09's "Orchestrator additions" put "the description of `req_id` in the
  schema of Appendix A is corrected separately" into the old entry. The
  consolidated text drops it: it describes a future step, and step 11 writes
  its own entry if one is needed.
- "every example in this document is checked by the suite": after this step
  the only JSON examples in the core are synced schemas and fixtures. The
  `type="text"` blocks (the volume layout, `app-i`'s sketch, the validator's
  error output) are not JSON documents.

### 4.19 `<section anchor="app-history" removeInRFC="true">`: the companion's "Changes"

Only under D2 option (a). Replace the body after `<name>` with:

> *(Informative.)*
>
> This is the first revision of this document, but not of its content. The
> peer-origin profile, the Peer Directory and the Fleet Roster, with their
> schemas, conformance requirements and conformance cases, were part of
> draft-rapp-ammp-00, the revision of `<xref target="AMMP"/>` before this one.
> They are carried here with their requirements unchanged except as listed
> below, citing the core document instead of being part of it. Their history
> before draft-rapp-ammp-00 is recorded where the core's is (see the appendix
> "Changes since draft-rapp-ammp-00" of `<xref target="AMMP"/>`).
>
> - **The Fleet Roster no longer requires anything of the deployment.** A
>   deployment is neither conformance class, so that requirement could be
>   neither claimed nor tested. Exposing the roster's location to Agents is
>   described as the deployment's part (`<xref target="sec-roster"/>`).
> - **Corrections.** The replay floor's initial state is stated; the
>   key-retirement bound gives clock skew as the reason for F; Presentation
>   names a verified statement as the other source of `<tt>message.from</tt>`;
>   and two bullets titled "Written whole and atomically" are titled for the
>   ordering rule they state.
> - **References.** RFC 3864 is normative, since IANA Considerations follows
>   its procedure; JSON Schema 2020-12 is cited as in `<xref target="AMMP"/>`;
>   and RFC 8792 is cited for the folded blocks.
> - **The open question on identity between Runtimes** moved here from
>   `<xref target="AMMP"/>` (`<xref target="sec-open-questions"/>`).

## 5. Proposed ledger

Rows to append to `revision/ledger.md`, after row 09-43. Ids in parentheses
are `normative.sentence_id`; confirm the new ones with `--emit`.

| Id | Section (anchor) | -00 sentence (start) | Outcome | New text, or where the property is stated | Mechanism now lives |
|---|---|---|---|---|---|
| 10-1 | `app-g` (`fx-notice-unknown-member`) | "The Runtime-authored envelope is OPEN: a consumer MUST ignore a member it does not recognize, at every level ()." (`a673c816eda5`) | demote | Duplicate: `sec-10-1` `3c4216a3c86e` ("A consumer MUST ignore members it does not recognize, at every level of the document, and MUST NOT reject, drop, or fail the artifact on their account."), classified `fixture` with `valid/notice-unknown-member.json`. The fixture leaves the draft's inline examples; it stays in the suite. Editor: plan 8.2 | — (duplicate) |
| 10-2 | `sec-7-2` | "A Connector MUST resolve published bytes only within its own Namespace's inbound/notices/ tree and MUST reject any content_ref that does not match the pinned pattern." (`14fd39c68c4a`) | keep | "A Connector MUST resolve published bytes only within the notices/ directory of the tree it read the Notice from, in its own Namespace, and MUST reject any content_ref that does not match the pinned pattern." (expected `1179040d9242`). The `sec-4-1` tree rule applied here; in the core the one tree is `inbound/` (#36) | — |
| 10-3 | companion `sec-roster` | "The deployment MUST expose that location read-only to each Agent it points at the roster, and SHOULD stop pointing Agents at the roster before, or together with, ceasing to expose it." (`cbdca96264c7`) | demote | Binds no conformance class (#31). Property still stated in `sec-roster`: the Runtime "MUST publish the roster only into a location the deployment designates for it, and MUST NOT create that location" (`7267ff5ab634`), and "A roster written where nothing is exposed is inert, not a violation: an Agent is only ever pointed at a roster its deployment exposes." The deployment's part is described there without a keyword. Editor: plan 8.3 | Companion `sec-roster`, keyword-free (deployment practice, not a class obligation) |
| 10-4 | companion `sec-peer-presentation` | "It MUST NOT convey that the sender is unauthenticated: on this tree, message.from is asserted by the Runtime from the restricted write path (), and saying otherwise …" (`6f7ddfd9708b`) | keep | "… asserted by the Runtime from the restricted write path or from a verified statement (), and saying otherwise contradicts the mechanism the tree exists to provide." (expected `037f2b87993f`); the words of `sec-peer-addr` (#36) | — |

Uncertain, for the editor: row 10-1 under the alternative in 8.2 becomes
either no row (the fixture is shown inline in `sec-10-1` with a keyword-free
caption) or stays `demote`. Row 10-3 under the alternative in 8.3 becomes a
`restate` (a Runtime obligation to document what the deployment provides).

No sentence moves to the companion verbatim (the "Identity between Runtimes"
question carries no keyword), and nothing is added.

## 6. Acceptance

From the brief:

| # | Criterion | Check |
|---|---|---|
| A1 | The core rendering is at most 24,000 words (D1) | `wc -w dist/draft-rapp-ammp-01.txt` ≤ 24000 (expected about 18,600) |
| A2 | The gate passes | `python3 fixtures/validate.py && make -C draft` exits 0; counts as in A9 |
| A3 | The core's changes appendix is at most 600 words, one voice, no overlap; each entry says what changed and why | Section 7 step 2 prints ≤ 600; read 4.18's text in the rendering: one list, no two entries describing the same change, each with a reason |
| A4 | The open-questions section is consistent with what moved to the companion | `sec-why-ietf` has no "Document structure" item, no "Identity between Runtimes" item, and no mention of the Control Notice (section 7 step 6) |
| A5 | Non-goals expanded (#48) and #42 step 1 | `sec-non-goals` has the eleven items of 4.1; the A2A item says there are no execution semantics and that agents can write to one another through their runtimes |
| A6 | #31 resolved in the companion | `cbdca96264c7` absent from the companion and its coverage file; no sentence in `sec-roster` has "deployment" as the subject of an uppercase keyword (section 7 step 6) |
| A7 | #30 reference fixes | Section 7 step 7: no `Internet-Draft` seriesInfo for JSON Schema; RFC8792 informative in the core and present in the companion; RFC3864 normative in the companion; `ACP-MERGER` has a target; `app-roster` cites JSON-SCHEMA-2020-12 |
| A8 | #36 editorial pass | Each "This step" item of finding 6 checked by section 7 step 8 |
| A9 | Examples: inline in sections 5, 6, 7; Golden Examples keeps the two rejections; unused examples leave the sync roster | `draft/examples/` does not exist; `sync_sources.py` reports "draft/draft-amap.xml: 12 json blocks mapped to files, 0 differ, 0 unmapped, 0 expected but absent"; `app-g` has exactly the subsections `fx-notice-ref-mismatch` and `fx-request-extra-field`; the four figures are inside `sec-5`, `sec-6`, `sec-7`, `sec-7-3` (section 7 step 5) |

Added:

| # | Criterion | Check |
|---|---|---|
| A10 | Every changed normative sentence has a ledger row, and only those | normdiff against `rev-01` reports, for the core, "1 removed, 1 changed" (`a673c816eda5`; `14fd39c68c4a` → new), and for the companion "1 removed, 1 changed" (`cbdca96264c7`; `6f7ddfd9708b` → new), or the equivalent under the operator's D2 choice; rows 10-1 to 10-4 match one to one |
| A11 | No BCP 14 keyword enters the Introduction, `app-i`, or any keyword-free sentence this step writes | Section 7 step 3: the core's normative sentences outside `sec-4`…`sec-10` are exactly `5825f08c1461`, `387752d33fd2`, `4d3b08b9491e`, `a29a62f8a8ee`, `e5e56ee6d643` |
| A12 | Coverage counts | core "91 normative sentences in scope: 24 fixture, 3 informative, 58 operational, 6 unclassified"; companion "159 normative sentences in scope: 64 fixture, 6 informative, 89 operational, 0 unclassified" |
| A13 | No fixture, schema or IMPLEMENTING.md change; no `spec/`, `site/` or `.github/` change | `git diff --stat rev-01 -- schemas fixtures IMPLEMENTING.md spec site .github` is empty |
| A14 | The companion's citations of the core still resolve | `check_render.py ... --core` OK (part of A2) |
| A15 | Repository rules | No host path or personal identifier added (check_render check 4); `ipr`, `submissionType`, `category`, author lists and dates unchanged (section 7 step 10); `dist/` equals the sources (part of A2) |
| A16 | Every reference is cited, and the rendering has no new xml2rfc warning | Section 7 step 7 |

## 7. Verification

Run from the repository root.

```sh
# 1. the gate (A2, A9, A12, A14, A15)
python3 fixtures/validate.py && make -C draft
make -C draft reproducible

# 2. length (A1, A3)
wc -w dist/draft-rapp-ammp-01.txt dist/draft-rapp-ammp-peer-00.txt
awk '/^Appendix [A-Z]\.  Changes since draft-rapp-ammp-00$/{f=1} /^Authors. Addresses$/{f=0} f' \
  dist/draft-rapp-ammp-01.txt \
  | grep -v -E '^Rapp & Adams .*\[Page [0-9]+\]$|^Internet-Draft .*AMMP' | wc -w   # <= 600

# 3. normative diff and keyword-free text (A10, A11)
make -C draft normdiff BASE=rev-01
(cd draft/tools && python3 -c "
import normative as n
for a,s in n.extract(open('../draft-amap.xml').read()):
    if not n.in_coverage_scope(a): print(n.sentence_id(s), a)")
# expected exactly: 5825f08c1461 terminology; 387752d33fd2 sec-11-8;
# 4d3b08b9491e sec-11-15; a29a62f8a8ee sec-11-16; e5e56ee6d643 sec-11-16

# 4. ledger (A10)
grep -c '^| 10-' revision/ledger.md                     # 4 (2 under D2 option (b))

# 5. examples (A9)
test ! -e draft/examples && echo "examples gone"
grep -n '"deliver-notice.json"\|"submit-request.json"\|"result.json"\|"inbound-message.json"' draft/tools/check_render.py  # nothing
python3 - <<'EOF'
import xml.etree.ElementTree as ET
r = ET.parse('draft/draft-amap.xml').getroot()
def sec(a): return next(e for e in r.iter('section') if e.get('anchor') == a)
for a, f in [('sec-5','fx-request-attachments-src'), ('sec-6','fx-result-attachments-held-src'),
             ('sec-7','fx-notice-clean-ref-src'), ('sec-7-3','fx-message-clean-src')]:
    print(a, f, any(x.get('anchor') == f for x in sec(a).iter('figure')))
print([s.get('anchor') for s in sec('app-g').findall('section')])
print([x.get('anchor') for x in r.iter('figure') if (x.get('anchor') or '').startswith('ex-')])
EOF
# expected: four True; ['fx-notice-ref-mismatch', 'fx-request-extra-field']; ['ex-volume-layout', 'ex-ack-sketch']

# 6. open questions and #31 (A4, A6)
python3 - <<'EOF'
import re, xml.etree.ElementTree as ET
r = ET.parse('draft/draft-amap.xml').getroot()
s = next(e for e in r.iter('section') if e.get('anchor') == 'sec-why-ietf')
t = ' '.join(s.itertext())
print('Document structure' in t, 'Identity between Runtimes' in t, 'Control Notice' in t)  # False False False
p = open('draft/peer/draft-ammp-peer.xml').read()
print('cbdca96264c7' in open('draft/peer/coverage.toml').read(),
      bool(re.search(r'[Dd]eployment (MUST|SHOULD)', p)))                                 # False False
EOF

# 7. references (A7, A16)
grep -n 'draft-bhutton' draft/draft-amap.xml draft/peer/draft-ammp-peer.xml   # nothing
grep -n 'anchor="RFC8792"\|anchor="RFC3864"\|anchor="ACP-MERGER"\|anchor="AMMP-IMPL"\|anchor="JSON-SCHEMA' \
  draft/draft-amap.xml draft/peer/draft-ammp-peer.xml
# read each hit's enclosing <references> name: RFC8792 informative (both), RFC3864 normative (companion),
# ACP-MERGER has target=, AMMP-IMPL informative (core)
for f in draft/draft-amap.xml draft/peer/draft-ammp-peer.xml; do
  xml2rfc --v3 --no-network --text "$f" -o /dev/null 2>&1 | grep -i warning | grep -v 'consensus\|document date'
done   # nothing
grep -c 'target="JSON-SCHEMA-2020-12"' draft/peer/draft-ammp-peer.xml   # 3

# 8. #36 items (A8)
grep -n '(S9)\|(S7.2)\|No implementation may depend\|runtime-owned filesystem\|Every message defined\|conformance gate\|for the gate alone\|invisible to the gate\|Its first use\|three modes\|Runtime only\.\|Written whole and atomically\|over the peer tree' \
  draft/draft-amap.xml draft/peer/draft-ammp-peer.xml       # nothing
grep -n 'or from a verified statement' draft/peer/draft-ammp-peer.xml   # two hits: sec-peer-addr, sec-peer-presentation
grep -n 'there is no floor' draft/peer/draft-ammp-peer.xml               # one hit
grep -n 'named by its Ordinal' draft/draft-amap.xml                       # one hit (Terminology, Sidecar)
grep -n 'clock skew, so a statement signed at T' draft/peer/draft-ammp-peer.xml  # one hit (after rewrap, search a shorter phrase)
grep -n 'From <tt>inbound/</tt>, a Connector relays only' draft/draft-amap.xml    # one hit

# 9. capitalized defined terms left in the Abstract and Section 1 (4.2)
python3 - <<'EOF'
import re, xml.etree.ElementTree as ET
r = ET.parse('draft/draft-amap.xml').getroot()
def text(e):
    out = []
    def walk(n):
        if n.tag in ('tt', 'xref', 'eref'):
            out.append(' '); out.append(n.tail or ''); return
        out.append(n.text or '')
        for c in n: walk(c)
        out.append(n.tail or '')
    walk(e); return ''.join(out)
abstract = next(r.iter('abstract')); s1 = next(e for e in r.iter('section') if e.get('anchor') == 'sec-1')
for part in (abstract, s1):
    t = re.sub(r'\s+', ' ', text(part))
    for m in re.finditer(r'(?<![.:] )(?<!^)\b(Runtimes?|Connectors?|Agents?|Namespaces?|Volume)\b', t):
        print(part.tag, t[max(0, m.start()-30):m.end()+20])
EOF
# expected: only "Agent Mediated Messaging Protocol", "Agent2Agent", "Agent Communication
# Protocol", "Agent Client Protocol" and sentence-initial words

# 10. rights statements and dates unchanged (A15)
git diff rev-01 -- draft/draft-amap.xml draft/peer/draft-ammp-peer.xml | grep -E '^[-+].*(ipr=|submissionType=|category=|<author |<date year="2026" month="October")'  # nothing

# 11. nothing outside the step's files (A13)
git diff --stat rev-01 -- schemas fixtures IMPLEMENTING.md spec site .github   # empty

# 12. read the rendering
# dist/draft-rapp-ammp-01.txt: Section 1.5 (Non-goals), 1.6 (open questions), 3.2, 5, 6, 7,
# 7.3, Appendix F, Appendix I, the References. dist/draft-rapp-ammp-peer-00.txt: 1.1 (Open
# Questions), the Fleet Roster, the References, the Changes appendix.
```

## 8. Deviations

### 8.1 How JSON Schema is cited (#30)

#30 offers two options. The plan takes the second: cite the JSON Schema
project's published 2020-12 documents as stable non-IETF references, Core and
Validation together in one `<referencegroup>` under the existing anchor
(4.17). Reasons: the I-D is expired with no stream, and a normative "Work in
Progress" reference holds up publication; the json-schema.org copies are the
ones the project maintains; and the schemas use the validation vocabulary,
which Core does not define (finding 4).

Alternatives for the editor:

- (a) Point at the datatracker (`https://datatracker.ietf.org/doc/html/draft-bhutton-json-schema-01`),
  keep the `Internet-Draft` seriesInfo and the 2022-06-10 date, and add the
  validation draft the same way. xml2rfc then renders "Work in Progress".
- (b') The plan's choice, but Core only. Smaller, and leaves the validation
  keywords uncited.

The dates differ by source (datatracker 2022-06-10; json-schema.org 16 June
2022). The plan uses the date of the copy it targets.

### 8.2 `valid/notice-unknown-member.json` leaves the draft

The brief says "Golden Examples" keeps only the two rejections, and that
sections 5 to 7 show the four fixtures it uses for valid documents. The fifth
valid fixture there, `notice-unknown-member.json`, fits neither. The plan
removes it from the draft (it stays in the suite, and `sec-10-1`'s rule cites
it through coverage). That also removes the one valid example in the draft
that breaks the timestamp definition (`"ts": "t"`, CLAUDE.md known-open), and
the one normative sentence in an appendix (row 10-1).

Alternative: show it inline in `sec-10-1`, after "Unknown members are
tolerated in one direction only", with `placement = "body"` and no caption
sentence; no ledger row, and the CLAUDE.md bullet keeps "printed". It costs
about 60 words and prints `"ts": "t"` in the body until step 11. Step 11's
brief also says the fixture is "printed in 'Golden Examples'"; under the
plan's choice that phrase is out of date, and the operator may want to
adjust it (the plan does not edit `revision/PLAN.md`).

### 8.3 #31: describe, rather than require

#31 offers two resolutions: restate without a keyword, or make it a Runtime
obligation to document what the deployment must provide. The plan takes the
first. A Runtime cannot observe a mount (the bullet says so), and a
requirement to "document" something is a promise about prose that no fixture
or operational check can test, so the second would replace one untestable
sentence with another. Interoperability does not depend on it: a roster that
no Agent can read is inert, which the bullet already says.

Alternative: "A Runtime that publishes the roster MUST document, for its
operator, that the location it is given must be exposed read-only to each
Agent pointed at it." (row 10-3 becomes `restate`, coverage `operational`).

The roster's atomic write: retitling the bullet (4.11) removes an implied
rule no sentence states. If the editor wants the roster written atomically,
that is a new requirement (`add`), better taken in Stage 2.

### 8.4 Not changed: four other sentences that bind a deployment

The same defect as #31 is in four more sentences, which the brief does not
name, so the plan leaves them and lists them for the editor:

- companion `sec-roster`, "Whatever points an Agent at the roster, whether a
  Connector that surfaces it or a deployment that tells the Agent where to
  read it, MUST convey ..." (`6e9aa8a5b268`). Its coverage note records a
  deliberate rewording (2026-09-24) "so the duty falls on whatever points the
  agent at the roster", so changing it would reverse an editor's decision.
- companion `sec-peer-addr`, "... the deployment SHOULD use it, so that the
  Agent has one identity on both lanes." (`02705e4de4e3`)
- companion `sec-peer-replay`, "A deployment that cannot accept that MUST
  forbid signing again in its own deployment profile ..." (`8559369e5d48`)
- core `sec-11-16`, "A deployment's own mail system that is authoritative for
  such a name may carry it, and then MUST NOT relay it onward."
  (`e5e56ee6d643`, kept in step 09).

### 8.5 "No discovery mechanism" is dropped from the A2A non-goal

Today's bullet says the peer profile "defines no call or return semantics, no
discovery mechanism, and no transport of its own". Since step 03 the
companion carries the Fleet Roster, which names the instances a Runtime has
admitted; a reviewer can fairly call that discovery. The plan keeps "no call
or return semantics and no transport of its own". If the editor prefers to
keep the claim, a narrower one is true: "no discovery beyond one principal's
own fleet".

### 8.6 The capitalization convention (#36)

#36 asks for one convention before Terminology. The plan chooses lowercase
for the Abstract and all of Section 1, because that is what the Abstract and
most of the Introduction already use (about 45 lowercase uses against about
15 capitalized ones, most of them in `sec-why-ietf` and in step 06's
sentence), and because the terms are defined only in Section 2. The
alternative, capitalizing from the Introduction on, touches about 50 words
and makes the Introduction use terms before they are defined.

### 8.7 "Identity between Runtimes" moves to the companion

The question is about the companion's statement and keys (#27, #50), so the
plan moves it to a new `removeInRFC` subsection of the companion's
Introduction (4.12). Alternative: keep it in the core, since
"Why This Work Is Brought to the IETF" speaks for the whole work, and say in
it that the question is the companion's. Under D2 option (b) it stays in the
core.

### 8.8 Edits outside the brief's named items

- `draft/tools/check_render.py` loses four map entries (4.14): the gate
  requires it once the files go (finding 3).
- The informative reference to `IMPLEMENTING.md` (`AMMP-IMPL`, 4.17): D7 says
  the draft cites the guide, and steps 07 and 09 left the reference to this
  step.
- The companion gets an RFC 8792 citation and the core's folding paragraph
  (4.13): the same defect as #30's RFC 8792 item, in the other draft.
- `ACP-MERGER`'s title and authors are corrected along with its target
  (finding 5).
- `sec-5` loses its repeated "as a JSON text" (4.6), and `sec-4` its repeated
  `<volume-root>` paragraph (4.5): each idea stated once, as the conventions
  ask.

## 9. Out of scope

- The peer-notice schema's `in_reply_to` description ("REQUIRED on a result
  by prose", #36): a schema description, step 11's work. The operator may
  want to add it to step 11's brief, which does not name it.
- Step 11's other work: the schemas' section citations, the `req_id`
  description, and the fixtures' `"ts": "t"` values (including the
  companion's printed Golden Example, `peer-kind-deliver.json`).
- #42 steps 2 and 3 (the informative use-case section and the Agent
  Organization Profile), and #45's restore rule (Stage 2).
- The four deployment-binding sentences of 8.4.
- The 6 unclassified baseline sentences in `sec-4-1` and `sec-4-2`.
- The document dates and any counsel-gated value.
- The site (`site/`), which describes the posted -00, and `revision/PLAN.md`.
- `revision/COUNT.jsonl` (the orchestrator's).

## Operator answers (2026-12-17)

The operator answered "go with the plan":

- **D2:** option (a). "Moves verbatim in the companion's -00" describes the move
  made in steps 02 and 03. Later reviewed edits to the companion are allowed,
  and each is listed in the companion's Changes appendix. The companion's part
  of this step goes ahead.
- **Section 8 questions:** every one is taken as the plan proposes:
  - 8.1: JSON Schema is cited from json-schema.org, Core and Validation together.
  - 8.2: `notice-unknown-member.json` leaves the draft.
  - 8.3: #31 is described without a keyword.
  - 8.4: the four other sentences that bind a deployment are left as they are.
  - 8.5: "no discovery mechanism" is dropped.
  - 8.6: the Abstract and Section 1 use lowercase.
  - 8.7: "Identity between Runtimes" moves to the companion.
  - 8.8: the edits made outside the brief are approved.
