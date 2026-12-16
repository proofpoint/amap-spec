# Step 08: Interop rewrite: Submit Request, Result, Notice, Correlation, Binding Record (plan)

The step can be planned as briefed. Nothing here changes a decision in
`revision/DESIGN.md` section 2. This is an `operator` step: every outcome in
section 5 is a proposal for the editor. Five points need the editor's
judgment in particular; the plan proposes an answer to each, and section 8
gives the alternatives:

1. **`req_id` (row 08-4, the step 07 carry-over).** `sec-5-1` now says only
   that a `req_id` MUST NOT be reused for the life of the Namespace's
   `outbound/` tree. "Monotonic" and the formula `max(pending, processed,
   results) + 1` leave the draft; the formula goes to `IMPLEMENTING.md`
   section 5.1, next to the counter step 07 put there. This matches step 07's
   `sec-4-2` row ("MUST NOT thereby reuse a `req_id`"). The alternative keeps
   "monotonic per Namespace" in the sentence. One consequence either way is
   reported in 8.1: the `submit-request` schema's `req_id` description says
   "monotonic per namespace", and this step may not change a schema.
2. **Field glosses that restate a schema leave the prose** (28 `demote`
   rows). "(REQUIRED)", "(OPTIONAL)", "(nullable)", member lists and enums
   that the schema in the appendix already states are cut; the prose keeps
   only what a schema cannot say. Each section now says "The normative shape
   is Appendix X", so the schema's status is explicit. See 8.2.
3. **The unknown-member and advisory-value tolerance rules are stated once,
   in `sec-10-1`** (rows 08-17, 08-33, 08-45, 08-48, 08-54). Step 09 owns
   `sec-10-1` and must keep `3c4216a3c86e` and `f85e8efed467` there. See 8.3.
4. **`reason_code` SHOULD (row 08-23)** is kept, though no counterpart needs
   it to interoperate. `demote` is the alternative. See 8.4.
5. **Eight unchanged baseline sentences in these sections get their real
   coverage class**, so the core's unclassified baseline falls from 78 to 27.
   The brief did not ask for it; it is the review this step already does.
   See 8.5.

## 1. Outcome

Sections 5 to 9 (`sec-5` "Outbound: Submit Request" through `sec-9-1`
"Binding Record", "Field semantics and obligations") state what a schema
cannot: the meaning of members, the obligations of each side, and the
security properties. The shapes are the schemas in Appendices A to E. The
derivation formula for `req_id` and the HMAC example for `task_id` are in
`IMPLEMENTING.md` (sections 5.1 and 11), with the header-composition advice
(section 8). Repeated rationale is cut; it is still in `sec-3`, `sec-10-1`
and `sec-11`.

Measured in the trial run (section 2):

- Sections 5 to 9 render at 2103 words, against 4264 at -00 (limit 2132).
- The core rendering goes from 24528 to 22397 words. The companion does not
  change (19171).
- Of the 70 normative sentences in these sections, 40 are `keep` (16 of them
  unchanged), 2 `restate` and 28 `demote`. No sentence is added or moved.
- Core coverage goes from 129 to 101 sentences in scope, and the
  unclassified baseline from 78 to 27.

## 2. Findings

All commands were run from the repository root on
`step-08-message-sections-rewrite` (= `rev-01` at the step 07 merge), with a
clean tree. The trial edits were made only in a `git archive HEAD` copy
under the session scratchpad; the repository was not touched.

1. **Baseline.** `make -C draft` passes: core coverage `129 normative
   sentences in scope: 8 fixture, 2 informative, 41 operational, 78
   unclassified`; companion `160 ... 64 fixture, 6 informative, 90
   operational, 0 unclassified`; fixture gate `121 fixtures checked, 0
   unexpected.` and `114 signed peer cases and 10 MIME cases checked, RFC
   8032 vectors ok, 0 unexpected.` `xml2rfc --version` is 3.34.1. `wc -w
   dist/*.txt` gives 24528 (core) and 19171 (companion).
2. **Length, by step 07's measure** (accepted by the operator on PR #59:
   rendered words, without page headers and footers, table rule lines and
   `|` separators; figures count). The function `secwords` in section 7,
   step 2 is step 07's, with the section headings as parameters. At -00
   (`git show main:dist/draft-rapp-ammp-00.txt`), from `5.  Outbound: Submit
   Request` to `10.  The Peer Directory` (the -00 section 10), it gives
   4264, so the limit is 2132. On `rev-01` today, from `5.  Outbound: Submit
   Request` to `10.  Versioning`, it gives 4261. The text in 4.1 gives 2103.
   - Per section at -00: 171, 739, 97, 555, 162, 1179, 588, 257, 177, 75,
     264 (5, 5.1, 6, 6.1, 7, 7.1, 7.2, 7.3, 8, 9, 9.1).
   - Proposed: 118, 314, 85, 298, 130, 440, 303, 141, 105, 51, 118. The
     four illustrative JSON examples and the Binding Record fixture are
     about 240 of the 2103 words, and are unchanged.
   - **Do not lengthen the text in 4.1 without re-measuring.** The margin is
     29 words. The first trial was 2401.
3. **The sentence inventory.** `normative.extract` finds 70 normative
   sentence ids in `sec-5`, `sec-5-1`, `sec-6`, `sec-6-1`, `sec-7`,
   `sec-7-1`, `sec-7-2`, `sec-7-3`, `sec-8`, `sec-9` and `sec-9-1` (1, 15,
   1, 14, 2, 21, 7, 1, 4, 0 and 4). Coverage today: 5 fixture, 16
   operational, 49 baseline (unclassified). The splitter (`SPLIT` in
   `draft/tools/normative.py`) breaks only before a capital, `*`, `"`, a
   backtick, `(` or `[`, so a sentence that starts with `<tt>` or a
   lower-case word joins the one before it. The new text is written so that
   every normative sentence starts a split (finding 9 lists two traps).
4. **The companion depends on these sections by number and by content.**
   `check_render.py --core` fails if a cited core section is renumbered: the
   step adds and removes no `<section>` (`grep -c '<section'` is 68 before
   and after). By content, the companion cites:
   - section 5: "Every address is one bare addr-spec"; a sending Agent
     "writes an ordinary Submit Request";
   - section 5.1: "the same pattern and exclusions that ... fixes for
     `draft.to`" (kept: the exclusion list stays in 5.1);
   - section 6 and 6.1: the Result as the only report of what happened;
     `reason_code` as "an open vocabulary" (kept: "The vocabulary is open");
   - section 7 and 7.1: the presentation rule and obligations ("with one
     prohibition and two additions": the mail-tree-only MUST stays mail-tree
     only), the untrusted-content posture, the drop rule, the mail `from`
     rule, and "the split between Runtime assertions and sender claims"
     (now a lead-in of its own in 7.1);
   - section 7.2: the Descriptor rules, and "the byte sniffing, caps and
     `disposition` rules" (sniffing and `disposition` stay; caps were never
     in 7.2, they are in `sec-4-1`);
   - section 8: correlation, not trust;
   - section 9: the Binding Record's `address`, and tolerance of its
     absence.
   All of these still hold in the text of 4.1.
5. **Other places in the core that cite these sections** (every `xref` to
   `sec-5` ... `sec-9-1` from outside them was read; 69 of them). All still
   hold, except one: `sec-10-2` says "`contract_version` ... is OPTIONAL on
   the Binding Record (`sec-9-1`)", and 9.1 no longer says that (row 08-70).
   4.2 re-points that xref to `app-e`. An xref renders as nothing in
   `normative.py`'s text, so the sentence id (`bccfc4f93264`) does not
   change. Places checked and still true: Introduction "The approach" (the
   Runtime owns the sending identity, which is why 5.1's identity bullet
   could go); "Why This Work Is Brought to the IETF" (attestation as an
   identity stamp, `sec-6-1`; the narrow ASCII addr-spec, `sec-5-1`);
   `sec-3-2` (recipient policy over the transmitted set; the digest as an
   integrity aid; byte-absence, `sec-5-1`, `sec-7-2`); `sec-3-5`'s list;
   `sec-10-1`, `sec-10-3`; `sec-11-5` to `sec-11-10`, `sec-11-15`;
   `sec-iana-open` (`reason_code`); the appendix A to E intros; the Golden
   Examples' `pins` text; `app-h` (including "Compose-time header-boundary
   stripping ... CR, LF, and NUL (`sec-5-1`)", which 5.1 still says); `app-i`
   (`task_id` unguessable, never sequential).
6. **What the schemas already say** (read from `schemas/*.schema.json`):
   required members, `minItems: 1` on `draft.to`, no `minLength` on
   `subject` or `body_text`, `sha256` as `^[a-f0-9]{64}`, the enums, the
   clean-gating conditionals, and descriptions for `req_id` ("monotonic per
   namespace; filename-safe ..."), the recipient profile, `sender_standing`
   and `provenance` (their known values and tolerance), and each root.
   Every root description cites a section **name**: "Outbound: Submit
   Request", "Outbound: Result", "Inbound: Deliver Notice and Inbound
   Message", "The Inbound Message (body spool)", "Binding Record",
   "Obligations", "Versioning". No section name changes.
7. **`IMPLEMENTING.md`'s Serves lines quote names in the draft** (step 05's
   A5 check). Those touching these sections are "Outbound: Submit Request",
   "Field semantics and obligations", "Recipient syntax and
   header-injection discipline" (a lead-in, kept word for word), "Outbound:
   Result", "Inbound: Deliver Notice and Inbound Message", "The Inbound
   Message (body spool)", and the new section 11's "Task Correlation". With
   4.5 applied, the check prints `21 Serves lines, 33 names, 0 missing []`.
8. **References.** `RFC2183`, `RFC2046`, `RFC2047` and `RFC2231` are cited
   only in 7.2's "MIME edges". The text keeps that paragraph, with all four
   citations, so no reference becomes unused (removing references is step
   10's work, #30). `RFC8259` and `RFC2045` keep citations elsewhere too.
9. **Splitter traps hit in the trial, and avoided in 4.1.**
   - "... grounds for trust (`sec-8`). `<tt>message.task_id</tt>` is
     Runtime-minted" joined the two sentences and changed the id of the
     unchanged `b20f84eba8a3`. The `task_id` sentence now comes first.
   - "`<strong>Runtime assertions and sender claims.</strong>
     <tt>message.from</tt>` ..." put the lead-in inside the normative
     sentence. It now reads "The sender chooses `message.from` ...".
10. **The coverage gate after the change** (trial). `check_coverage.py`
    reports 54 stale entries and 26 new sentences. With 4.4 applied it
    prints `check_coverage (draft/draft-amap.xml): 101 normative sentences
    in scope: 15 fixture, 2 informative, 57 operational, 27 unclassified`
    and `check_coverage: OK`. Of the 54 removed entries, 43 were baseline.
11. **The rest of the gate, in the trial.** `make -C draft` exits 0: sync
    0 differ for both drafts; both `check_render: OK`, the companion's with
    "section numbers for the core match it"; fixture gate unchanged; `make
    -C draft reproducible` reports "identical" for both drafts.
    `normdiff.py HEAD` reports `9 added, 37 removed, 17 changed`, all in
    sections 5 to 9, nothing in the back matter, nothing in the companion.
    The ledger check (section 7, step 6) prints `rows: 70`, `sec-5..9 ids
    at base: 70 , without a row: 0`, `removed without a row: []`, `added
    without a row: []`, and `Counter({'keep': 40, 'demote': 28, 'restate':
    2})`.
12. **Things that still state the old text and are left alone** (other
    steps own them):
    - `sec-11-13`: "Deletion interacts with `req_id` monotonicity ... MUST
      preserve monotonicity by other durable means". Step 09 rewrites
      `sec-11` (step 07 already listed it). Under 1 above it contradicts
      nothing (monotonic implies never reused) but is stricter.
    - `sec-11-6`, `sec-11-7`, `sec-11-8`: they restate the `message.from`
      example, the overlooked header fields and the digest rationale that
      5.1 and 7.1 now leave to them. Step 09 must keep that content
      somewhere in Security Considerations.
    - The `submit-request` schema's `req_id` description ("monotonic per
      namespace"); see 8.1.
13. **Dead ends.**
    - Do not paraphrase the XML of 4.1. The ids in 4.4 and section 5 are
      those of the text as given; whitespace and line breaks do not matter,
      words and punctuation do. Extract the block from this file with the
      script in 4.1 rather than retyping it.
    - Do not change a figure, a section name, an anchor, or the lead-in
      "Recipient syntax and header-injection discipline".
    - Do not cut "MIME edges" (finding 8).
    - Do not touch `schemas/`, `fixtures/`, `draft/fixtures.toml`,
      `draft/examples/`, the companion or `spec/`.
    - Do not use `wc -w` on the section: it counts table and page furniture.
      Use `secwords`.

## 3. Files

| File | Change |
|---|---|
| `draft/draft-amap.xml` | `sec-5` to the end of `sec-9` replaced (4.1); one xref in `sec-10-2` (4.2); one bullet in `app-history` (4.3) |
| `dist/draft-rapp-ammp-01.xml`, `dist/draft-rapp-ammp-01.txt` | regenerated by `make -C draft`, never edited |
| `draft/coverage.toml` | 54 stale entries removed, 26 added, 8 baseline entries classified, header comment updated (4.4) |
| `IMPLEMENTING.md` | text added to 5.1 and 8; new section 11 at the end (4.5) |
| `CLAUDE.md`, `WORKFLOWS.md`, `draft/README.md` | the unclassified and in-scope counts (4.6); one known-open bullet in `CLAUDE.md` (4.7) |
| `revision/ledger.md` | rows 08-1 to 08-70 appended (section 5) |

Nothing else changes. In particular these are untouched: `draft/peer/`,
`dist/draft-rapp-ammp-peer-00.*`, `draft/fixtures.toml`, `draft/examples/`,
`schemas/`, `fixtures/`, `spec/`, `site/`, `docs/`, `CONFORMANCE.md`,
`README.md`, `.github/`, `.claude/`, `revision/PLAN.md` and
`revision/DESIGN.md`. `revision/COUNT.jsonl` is the orchestrator's.

## 4. Text changes

### 4.1 `<section anchor="sec-5">` through `<section anchor="sec-9">`: replace

Replace everything from the line `    <section anchor="sec-5">` up to, but
not including, the line `    <section anchor="sec-10">` with the block
below, exactly. The five `<figure>` elements in it are the current ones,
byte for byte (four `ex-*` examples and `fx-identity-basic-src`); run `make
-C draft sync` anyway, which must report 0 blocks rewritten.

Copy it with a script, not by hand. From the repository root:

```sh
python3 - <<'EOF'
import re
plan = open('revision/steps/08-message-sections-rewrite.md').read()
block = re.search(r'<!-- BEGIN 4.1 -->\n```xml\n(.*?)```\n<!-- END 4.1 -->', plan, re.S).group(1)
p = 'draft/draft-amap.xml'
x = open(p).read()
a = x.index('    <section anchor="sec-5">')
b = x.index('    <section anchor="sec-10">')
open(p, 'w').write(x[:a] + block + x[b:])
EOF
```

<!-- BEGIN 4.1 -->
```xml
    <section anchor="sec-5">
      <name>Outbound: Submit Request</name>
      <t>An Agent's only outbound action is writing a Submit Request to
<tt>outbound/req-&lt;id&gt;.json</tt> in its Namespace, as a JSON text
<xref target="RFC8259"/>, after any Sidecar bytes (<xref target="sec-4-1"/>).</t>
      <figure anchor="ex-submit-request">
        <name>draft/examples/submit-request.json (illustrative — not a fixture)</name>
        <sourcecode type="json" name="submit-request.json"><![CDATA[
NOTE: '\' line wrapping per RFC 8792

{
  "contract_version": "2",
  "req_id": "00000001",
  "agent_id": "agent.research",
  "ts": "2026-07-20T04:10:56Z",
  "in_reply_to": "1721457600000000000-4242",
  "draft": {
    "to": ["owner@example.com"],
    "cc": [],
    "subject": "Run report",
    "body_text": "The run finished; details below.",
    "reply_to_message_id": null,
    "attachments": [
      {
        "filename": "report.pdf",
        "media_type": "application/pdf",
        "size_bytes": 48213,
        "sha256": "970e441b6c4ecd37abf2541e1276c680bdec8481cef9368ff\
    1d010fd6b784b07"
      }
    ]
  }
}
]]></sourcecode>
      </figure>
      <t>The normative shape is <xref target="app-a"/>. The envelope is closed at every level: a
Runtime MUST reject a request carrying a member the schema does not define
(<xref target="sec-10-1"/>).</t>
      <section anchor="sec-5-1">
        <name>Field semantics and obligations</name>
        <ul spacing="normal">
          <li>
            <t><strong><tt>contract_version</tt></strong> is the wire major version. A Runtime MUST check it before schema
validation and MUST fail closed on an absent, lower, or higher major
(<xref target="sec-10-1"/>).</t>
          </li>
          <li>
            <t><strong><tt>req_id</tt></strong> MUST NOT be reused for the life of the
Namespace's <tt>outbound/</tt> tree.</t>
          </li>
          <li>
            <t><strong><tt>agent_id</tt></strong> is a cross-check, never the source of
attribution (<xref target="sec-4-1"/>).</t>
          </li>
          <li>
            <t><strong><tt>in_reply_to</tt></strong> names the inbound work this request
answers: a <tt>notice_id</tt>, or a mail message identifier
<xref target="RFC5322"/>. It is a hint from an untrusted party and MUST NOT by
itself widen what the request is permitted to do (<xref target="sec-8"/>).</t>
          </li>
          <li>
            <t><strong><tt>draft.body_text</tt></strong> is plain text; this document
defines no other body representation. <tt>draft.reply_to_message_id</tt>, a
message identifier, becomes the <tt>In-Reply-To:</tt> header.</t>
          </li>
          <li>
            <t><strong>Recipient syntax and header-injection discipline.</strong> Each
<tt>draft.to</tt> and <tt>draft.cc</tt> element is one bare addr-spec, with no
display name, address list, quoted local part, comment, IP literal, or folding
whitespace. This is deliberately narrower than <xref target="RFC5322"/>
(<xref target="sec-11-7"/>), and internationalized addresses are out of scope
for now. A
Runtime MUST reject — with a top-level <tt>rejected</tt> Result — a request whose
recipient entries do not parse under this profile, MUST evaluate recipient
policy over exactly the recipient set it will transmit to, and MUST NOT
transmit to any address not present in <tt>draft.to</tt> or <tt>draft.cc</tt>.</t>
            <t>A Runtime MUST NOT allow any Agent-authored string, including
<tt>body_text</tt> where it abuts the headers, to introduce a header boundary
in the composed message. It MUST reject or strip CR, LF, and NUL in each such
string before composition, even where schema validation was bypassed
upstream.</t>
          </li>
          <li>
            <t><strong>Attachments.</strong> Each Descriptor's <tt>size_bytes</tt>
and <tt>sha256</tt> in <tt>draft.attachments[]</tt> MUST describe the exact
bytes of its Sidecar blob. There is no outbound <tt>content_ref</tt>
(<xref target="sec-4-1"/>). An empty array is equivalent to an absent one,
and the Sidecar directory MUST then be absent. The digest is an integrity
check, not a trust boundary (<xref target="sec-11-8"/>).</t>
          </li>
        </ul>
      </section>
    </section>
    <section anchor="sec-6">
      <name>Outbound: Result</name>
      <t>A Result is the Runtime's verdict on one consumed Submit Request
<tt>req-&lt;id&gt;.json</tt>, written to
<tt>outbound/results/&lt;id&gt;.json</tt>. Its normative shape is
<xref target="app-b"/>, and it is open (<xref target="sec-10-1"/>).</t>
      <figure anchor="ex-result">
        <name>draft/examples/result.json (illustrative — not a fixture)</name>
        <sourcecode type="json" name="result.json"><![CDATA[
{
  "contract_version": "2",
  "req_id": "00000001",
  "outcome": "accepted",
  "detail": null,
  "reason_code": "allowlisted",
  "ts": "2026-08-09T19:14:00Z",
  "recipients": ["owner@example.com"],
  "message_id": "<20260809191400.1@example.org>",
  "job_id": null,
  "attestation": {
    "form": "self-stamp",
    "token": "selfstamp.v1.abcdef",
    "claims": {
      "agent": "agent.research",
      "acts_for": "owner@example.com",
      "issued_at": "2026-08-09T19:14:00Z"
    }
  },
  "attachments": [
    { "index": 0, "outcome": "accepted", "detail": null }
  ]
}
]]></sourcecode>
      </figure>
      <section anchor="sec-6-1">
        <name>Field semantics and obligations</name>
        <ul spacing="normal">
          <li>
            <t><strong>The Runtime writes exactly one Result per Submit Request it consumes.</strong>
A request the Runtime never consumes gets no Result, and no signal in this
protocol distinguishes "not yet" from "never."</t>
          </li>
          <li>
            <t><strong><tt>outcome</tt></strong> is the sole authoritative verdict, from a
closed vocabulary (<xref target="sec-10-1"/>). <tt>accepted</tt> means the
provider accepted the message for relay, nothing more. <strong>Any policy miss — allowlist, rate limit, DLP hold, halt — MUST produce
<tt>queued_for_human</tt>.</strong> A Runtime MUST NOT send such a request, and MUST NOT
drop it without a Result.</t>
          </li>
          <li>
            <t><strong><tt>reason_code</tt></strong> names the policy path that produced the
outcome; <tt>detail</tt> is human-readable text with no machine semantics. A
Runtime <strong>SHOULD</strong> set a reason on every Result, successes included.
The suggested codes are <tt>recipient_bound</tt>, <tt>allowlisted</tt>,
<tt>no_verified_counterparty</tt>, <tt>recipient_not_allowlisted</tt>,
<tt>dlp_hold</tt>, <tt>no_screener</tt>, <tt>halted</tt>,
<tt>rate_limited</tt>, and <tt>unsupported_contract_version</tt>, the last for a
version-refused request (<xref target="sec-10-1"/>). The vocabulary is open: a
consumer MUST treat a code it does not recognize as opaque, never as an error,
and MUST NOT infer the <tt>outcome</tt> from any code.</t>
          </li>
          <li>
            <t><tt>recipients</tt> is the set the Runtime transmitted to, and
<tt>message_id</tt> the <xref target="RFC5322"/> message identifier it
assigned. <tt>attestation</tt> is the identity stamp the Runtime applied; a
Connector surfaces it and does not verify it.</t>
          </li>
          <li>
            <t><strong><tt>attachments[]</tt></strong> holds one diagnostic entry per
submitted attachment. Each entry's <tt>index</tt> MUST equal its own position
in the array (<xref target="app-h"/>).</t>
            <t><strong>Two paths, kept apart.</strong> A <em>malformed</em> attachment — a size or
digest mismatch, a missing or extra Sidecar, a duplicate index — fails the
whole request with a top-level <tt>rejected</tt>. A <em>policy hold</em> — DLP,
a disallowed type, a size cap, or no screener available — is
<tt>queued_for_human</tt>.
Per-attachment outcomes are diagnostic detail under <strong>one</strong> governing
top-level outcome, and a Runtime MUST NOT send part of a request on their
strength.</t>
          </li>
        </ul>
      </section>
    </section>
    <section anchor="sec-7">
      <name>Inbound: Deliver Notice and Inbound Message</name>
      <t>The Runtime writes one Deliver Notice per <strong>delivered</strong> message.
Quarantined or unverified mail produces <strong>no Notice</strong>: a Runtime
MUST NOT write a Notice for it. The Notice is a pointer and summary; the body
is spooled separately (<xref target="sec-7-3"/>). Its normative shape is
<xref target="app-c"/>, and it is open (<xref target="sec-10-1"/>).</t>
      <figure anchor="ex-deliver-notice">
        <name>draft/examples/deliver-notice.json (illustrative — not a fixture)</name>
        <sourcecode type="json" name="deliver-notice.json"><![CDATA[
{
  "contract_version": "2",
  "notice_id": "1721457600000000000-4242",
  "ts": "2026-07-20T04:00:00Z",
  "kind": "deliver",
  "message": {
    "id": "42",
    "from": "Alex Doe <owner@example.com>",
    "subject": "status?",
    "preview": "hey, how is the run going",
    "mailbox": "inbox",
    "task_id": "0f1e2d3c4b5a6978",
    "thread_id": "T-9182",
    "in_reply_to": "<20260719120000.7@example.com>",
    "references": ["<20260718090000.3@example.com>"],
    "sender_standing": "known",
    "provenance": "external",
    "verdict": {
      "auth": "dmarc-pass",
      "screen": "clean",
      "entitlement": "task-counterparty"
    },
    "attachments": [
      {
        "filename": "invoice.pdf",
        "media_type": "application/pdf",
        "size_bytes": 12345,
        "disposition": "unscanned"
      }
    ]
  }
}
]]></sourcecode>
      </figure>
      <section anchor="sec-7-1">
        <name>Field semantics and obligations</name>
        <t><strong>The drop rule.</strong> A Connector relays only <tt>deliver</tt> Notices.
It MUST drop, not surface, a Notice that fails either of two independent
checks:</t>
        <ol spacing="normal" type="1"><li>
            <t><strong>Schema failure.</strong> The Notice fails validation against the
deliver-notice schema for any reason other than an unrecognized member. <strong>A Connector MUST NOT drop a Notice because it carries an unrecognized member</strong>
(<xref target="sec-10-1"/>); that is the one carve-out from "fails schema
validation."</t>
          </li>
          <li>
            <t><strong>The <tt>content_ref</tt> binding.</strong> Every <tt>content_ref</tt>
equals <tt>&lt;notice_id&gt;.attachments/&lt;i&gt;</tt> for its own array
position <tt>i</tt> (<xref target="sec-7-2"/>). A
Connector MUST run this check independently of schema validation and MUST
drop the Notice on failure exactly as it would a schema failure.</t>
          </li>
        </ol>
        <t><strong>Field obligations.</strong></t>
        <ul spacing="normal">
          <li>
            <t><strong><tt>message.id</tt></strong> is the mail store's identifier for the message
(an IMAP UID, for example), not its <xref target="RFC5322"/> Message-ID; it is
external and not character-set-safe, and MUST NOT be used as a path component
anywhere.</t>
          </li>
          <li>
            <t><strong>Runtime assertions and sender claims.</strong> The
sender chooses <tt>message.from</tt>, display name included, and it MUST NOT
be used for any trust decision, nor rendered to a human or to an
Agent as verified identity. Verified sender identity is only what the
Runtime summarizes into <tt>sender_standing</tt> and <tt>verdict</tt>. Every
sender-originated string in the Notice and the Inbound Message is untrusted
content.</t>
          </li>
          <li>
            <t><strong>Presentation obligations.</strong> A Connector that presents a
message body to its Agent MUST convey that quoted or forwarded material in the
body carries no authority of its own, and that an attachment's
<tt>disposition</tt> is the Runtime's assertion about handling, not a scanner
verdict. It MUST NOT imply that bytes have been screened, and MUST NOT
contradict the per-attachment status the Runtime published. A Connector MUST
also convey that an attachment's <tt>filename</tt> and <tt>media_type</tt> are
sender-chosen display strings on the mail tree; on a tree whose sender the
Runtime authenticated it SHOULD. On the mail tree a Connector MUST
additionally convey that the sender is not authenticated beyond the standing
the Runtime summarized, and that <tt>message.from</tt> is sender-chosen text.
Any wording its reader can act on satisfies these obligations, and they MUST
be satisfiable by a literal string the Connector carries, with no lookup or
computation when a body is presented.</t>
          </li>
          <li>
            <t><strong><tt>message.sender_standing</tt></strong> and
<strong><tt>message.provenance</tt></strong> are open, advisory vocabularies
(<xref target="sec-10-1"/>); how the Runtime computes them is its own policy.
<strong><tt>message.verdict</tt></strong> carries the upstream authentication,
screening and entitlement results the Runtime consumed. A Connector MUST NOT
present <tt>provenance</tt> or <tt>verdict</tt> as license for an Agent to obey
body content.</t>
          </li>
          <li>
            <t><strong><tt>message.task_id</tt></strong> is Runtime-minted
(<xref target="sec-8"/>). <strong><tt>message.thread_id</tt></strong>, <strong><tt>message.in_reply_to</tt></strong>, and
<strong><tt>message.references</tt></strong> carry provider and <xref target="RFC5322"/>
threading identity. They grant correlation, and a consumer MUST NOT treat them as
grounds for trust (<xref target="sec-8"/>).</t>
          </li>
        </ul>
      </section>
      <section anchor="sec-7-2">
        <name>Inbound attachment Descriptors</name>
        <t><strong><tt>disposition</tt> is the Runtime's assertion, not a scanner verdict.</strong>
Its closed vocabulary (<xref target="sec-10-1"/>) is <tt>clean</tt>,
<tt>stripped</tt>, <tt>quarantined</tt>, and <tt>unscanned</tt>. On what basis a
Runtime asserts <tt>clean</tt> is its own policy. A Runtime that cannot make
the determination MUST NOT assert <tt>clean</tt>: it emits <tt>unscanned</tt>,
or <tt>stripped</tt> or <tt>quarantined</tt> where it made that decision, and
publishes no bytes.</t>
        <t><strong>Byte publication and the access grant.</strong> A Runtime MAY publish an
attachment's bytes at <tt>inbound/notices/&lt;notice-id&gt;.attachments/&lt;index&gt;</tt>
          <strong>only</strong> for a Descriptor it asserts <tt>disposition == "clean"</tt>, and only then
MAY it emit <tt>content_ref</tt> and <tt>sha256</tt> (<xref target="sec-11-9"/>).</t>
        <t><strong>The <tt>content_ref</tt> binding.</strong> <tt>content_ref</tt>'s leading <tt>notice_id</tt> prefix
MUST equal the enclosing document's own <tt>notice_id</tt>, and its trailing
<tt>&lt;index&gt;</tt> MUST equal the Descriptor's own 0-based array index. The array
index is the binding authority (<xref target="sec-4-1"/>): a consumer that
resolves bytes MUST derive the path from the enclosing <tt>notice_id</tt> and
the index, and MUST NOT use the <tt>content_ref</tt> text as the path.</t>
        <t><strong>A grant, not a directive.</strong> A consumer MUST tolerate a Descriptor whose
bytes it does not resolve — relaying the Notice as usual — and MUST NOT
treat the presence of <tt>content_ref</tt> as a requirement to fetch. A Connector
MUST resolve published bytes only within its own Namespace's
<tt>inbound/notices/</tt> tree and MUST reject any <tt>content_ref</tt> that does not
match the pinned pattern.</t>
        <t><strong>Display strings and declared sizes.</strong> A <tt>clean</tt>
assertion covers the bytes, never the truth of <tt>filename</tt> or
<tt>media_type</tt>. Inbound <tt>size_bytes</tt> is declared by the provider
and is not verified by the Runtime.</t>
        <t><strong>MIME edges.</strong> <tt>filename</tt> is the <xref target="RFC2047"/> / <xref target="RFC2231"/>-<strong>decoded</strong>,
Runtime-sanitized display string. An attachment is any part carrying
<tt>Content-Disposition: attachment</tt> <xref target="RFC2183"/>, or any named or
non-inline part, inline images and <tt>multipart/related</tt> parts included
(<xref target="RFC2045"/>, <xref target="RFC2046"/>). The declared
<tt>media_type</tt> is display-only: the Runtime sniffs the bytes, and the
sniffed type governs its policy.</t>
      </section>
      <section anchor="sec-7-3">
        <name>The Inbound Message (body spool)</name>
        <t>The Runtime spools the delivered message at
<tt>inbound/messages/notice-&lt;id&gt;.json</tt>, keyed on the notice identifier
(<xref target="sec-4-1"/>). Its normative shape is <xref target="app-d"/>, and its
Descriptors follow <xref target="sec-7-2"/>.</t>
        <figure anchor="ex-inbound-message">
          <name>draft/examples/inbound-message.json (illustrative — not a fixture)</name>
          <sourcecode type="json" name="inbound-message.json"><![CDATA[
{
  "contract_version": "2",
  "notice_id": "1721457600000000000-4242",
  "id": "42",
  "date": "Mon, 20 Jul 2026 04:00:00 +0000",
  "from": "Alex Doe <owner@example.com>",
  "to": "agent@example.org",
  "subject": "status?",
  "body_text": "hey, how is the run going",
  "attachments": [
    {
      "filename": "report.pdf",
      "media_type": "application/pdf",
      "size_bytes": 48213,
      "disposition": "unscanned"
    }
  ]
}
]]></sourcecode>
        </figure>
        <t><strong>Resolution.</strong> A Connector MUST resolve a notice identifier to a
body from this artifact only, and MUST NOT fetch the body from the provider.</t>
        <t><strong>Enforcement by absence.</strong> A body that is withheld, never
delivered, or removed under retention (<xref target="sec-4-2"/>) is absent,
and a read returns "not resolved", with no other signal and no fallback
fetch.</t>
      </section>
    </section>
    <section anchor="sec-8">
      <name>Task Correlation</name>
      <t>The Runtime mints <tt>task_id</tt>; a Connector reads it to correlate a
Notice with prior work.</t>
      <ul spacing="normal">
        <li>
          <t><strong><tt>task_id</tt> MUST be unguessable and Runtime-minted.</strong>
It MUST NOT be a sequential or otherwise guessable value, and it MUST NOT be a
capability an inbound sender can assert.</t>
        </li>
        <li>
          <t><strong>Matching a <tt>task_id</tt>, by itself, MUST NOT grant a message entry into
that task.</strong> A subaddress or header token
supplied by an inbound sender is a hint only, and a Runtime MUST NOT treat
it as authoritative.</t>
        </li>
        <li>
          <t><strong>Threading grants correlation, not trust.</strong> A message that threads
onto a known task does not inherit the task's standing.</t>
        </li>
      </ul>
    </section>
    <section anchor="sec-9">
      <name>Binding Record</name>
      <t>The Binding Record, <tt>identity.json</tt> at the Volume root (not in a
Namespace), is written by the Runtime or a provisioner and names the mailbox
the Volume is bound to. Its normative shape is <xref target="app-e"/>.</t>
      <figure anchor="fx-identity-basic-src">
        <name>fixtures/valid/identity-basic.json</name>
        <sourcecode type="json" name="identity-basic.json"><![CDATA[
{
  "contract_version": "2",
  "agent_id": "agent-research",
  "address": "agent@example.org",
  "provisioned_ts": "2026-07-20T04:10:56Z"
}
]]></sourcecode>
      </figure>
      <section anchor="sec-9-1">
        <name>Field semantics and obligations</name>
        <ul spacing="normal">
          <li>
            <t><strong>Informational, not authoritative.</strong> A compromised Agent can
edit or delete the file. This record grants nothing, and a Runtime MUST NOT consult it for
enforcement.</t>
          </li>
          <li>
            <t><strong>Consumers MUST tolerate its absence</strong>, and <strong>MUST treat its contents as
untrusted data</strong>: a reader MUST NOT crash, or change its protocol behavior,
because of a malformed, oversized, or hostile file.</t>
          </li>
          <li>
            <t><strong>The file is OPTIONAL</strong>: nothing in this protocol requires a
Runtime to write it or a Connector to read it, and both sides MUST work
correctly without it.</t>
          </li>
          <li>
            <t>The envelope is closed as an anti-secret-leak lint,
catching a provisioner that writes credential material to an Agent-readable
Volume; it is not a compatibility surface.</t>
          </li>
        </ul>
      </section>
    </section>
```
<!-- END 4.1 -->

What changed, section by section (the ledger in section 5 has every
sentence):

- **`sec-5`.** The path and Sidecar paragraph shrinks to one sentence; the
  closed-envelope sentence keeps its MUST and drops the rationale (in
  `sec-10-1`).
- **`sec-5-1`.** `contract_version`'s check is unchanged. `req_id` keeps
  only non-reuse. `agent_id` becomes a pointer to `sec-4-1`, which holds
  the rule. `ts` and the sending-identity bullet go (the Introduction says
  the Runtime owns the sending identity). `in_reply_to` keeps its MUST NOT.
  The `draft.to`/`cc`/`subject`/`body_text` presence rules go to the schema;
  "plain text" stays. The recipient profile, its three MUSTs and the header
  rule stay; the list of fields at risk of header injection collapses to
  "any Agent-authored string", and the overlooked-fields paragraph goes
  (it is in `sec-11-7` and `IMPLEMENTING.md` 8). Attachments keep the digest
  rule, "no outbound `content_ref`", and the empty-array rule.
- **`sec-6`, `sec-6-1`.** One Result per consumed request, the policy-miss
  rule, the partial-send rule, the `reason_code` rules and the index rule
  stay. The open-envelope MUST is a pointer to `sec-10-1`. Member glosses
  shrink to the ones that carry meaning (`recipients`, `message_id`,
  `attestation`).
- **`sec-7`.** The quarantine MUST stays, without "and logs it on its own
  side instead". The open-envelope MUST is a pointer.
- **`sec-7-1`.** The drop rule keeps both checks and its three MUSTs; the
  "not a closure" paragraph (in `sec-10-3` and `app-h`), the version-refusal
  paragraph (in `sec-10-1`) and the peer cross-lock sentence (in the
  companion) go. Field obligations keep `message.id`, `message.from`, the
  presentation obligations (all legs), the advisory-metadata MUST NOT and
  the threading MUST NOT. Tolerance of unknown values and members is a
  pointer to `sec-10-1`.
- **`sec-7-2`.** `disposition`, the clean gate, the `content_ref` binding,
  the grant rules, display strings, declared size and MIME edges stay,
  shorter. The confirmation-oracle reason is a pointer to `sec-11-9`.
- **`sec-7-3`.** Resolution is unchanged; enforcement by absence is one
  sentence.
- **`sec-8`.** The HMAC example goes to `IMPLEMENTING.md` 11, and so does
  "Authoritative correlation is header threading plus per-message verified
  sender identity" (Runtime policy, keyword-free). The four MUSTs stay.
- **`sec-9`, `sec-9-1`.** The duplicate "names which mailbox ... not
  consulted for enforcement" paragraph goes. The three normative bullets
  stay; the "jobs" bullet and the member list go; the closure reason stays,
  because `sec-10-1` and Appendix E point to it.

### 4.2 `<section anchor="sec-10-2">`: one xref (no change to the sentence id)

In the first paragraph, replace

```xml
It is OPTIONAL on the
Binding Record (<xref target="sec-9-1"/>).
```

with

```xml
It is OPTIONAL on the
Binding Record (<xref target="app-e"/>).
```

### 4.3 `<section anchor="app-history">`: add a bullet

After the `<li>` whose text begins `<t><strong>Volume Layout states
properties, not mechanism.</strong>`, add:

```xml
        <li>
          <t><strong>The message sections state what a schema cannot.</strong>
Sections <xref format="counter" target="sec-5"/> to
<xref format="counter" target="sec-9"/> no longer restate which members each
schema requires or allows, or the tolerance of unknown members and values
that <xref target="sec-10-1"/> states for every Runtime-authored document;
the schemas are the shapes. The one rule left on <tt>req_id</tt> is that it
is never reused for the life of a Namespace's <tt>outbound/</tt> tree: the
formula that derived it from the directory contents, and the word
"monotonic", are gone, because any value that is never reused
interoperates. The <tt>task_id</tt> minting example
and rationale repeated from <xref target="sec-11"/> were cut; the guide
(<tt>IMPLEMENTING.md</tt>) describes both mechanisms.</t>
        </li>
```

It carries no capitalised BCP 14 keyword; keep it that way (`normdiff`
reads the back matter). If the editor keeps "monotonic" (8.1), replace the
sentence beginning "The one rule left" with: "The formula that derived a
<tt>req_id</tt> from the directory contents is gone; a Connector may choose
the next one any way that keeps it monotonic."

### 4.4 `draft/coverage.toml`

Three edits, all made by the script below:

- **Remove** the 54 entries whose sentences are gone (the `STALE` list of
  `check_coverage.py`, also the old ids of section 5).
- **Add** the 26 entries in the TOML block below, at the end of the file.
- **Classify** 8 baseline entries whose sentences are unchanged: each loses
  `baseline = true` and gets the class, fixtures and note given in the
  script.

Then change the header comment. Replace the two lines

```
# to the companion, classified; 78 after the -01 rewrite of Volume Layout gave
# each sentence it reworded its real class). Classify them — fixture,
```

with the three lines

```
# to the companion, classified; 78 after the -01 rewrite of Volume Layout gave
# each sentence it reworded its real class; 27 after the -01 rewrite of the
# message sections classified every sentence in them). Classify them — fixture,
```

<!-- BEGIN 4.4 -->
```toml
[[sentence]]
id = "3ce0fb822ea2"
section = "sec-5"
class = "fixture"
fixtures = ["invalid/request-extra-field.json", "invalid/request-attachment-content-ref.json"]
note = "Reworded for draft-rapp-ammp-01 (step 08): the closed-direction rationale is in Versioning."
text = "The envelope is closed at every level: a Runtime MUST reject a request carrying a member the schema does not define ()."

[[sentence]]
id = "cb720990a0c6"
section = "sec-5-1"
class = "operational"
note = "Non-reuse is state across the life of a Namespace; one document cannot show it. The schema pins only the character set. Reworded for draft-rapp-ammp-01 (step 08): the derivation formula and \"monotonic\" left the draft (IMPLEMENTING.md section 5.1)."
text = "req_id MUST NOT be reused for the life of the Namespace's outbound/ tree."

[[sentence]]
id = "560e8812bb2c"
section = "sec-5-1"
class = "operational"
note = "What a Runtime permits on the strength of in_reply_to is policy behaviour, invisible in any document."
text = "It is a hint from an untrusted party and MUST NOT by itself widen what the request is permitted to do ()."

[[sentence]]
id = "3a38019054df"
section = "sec-5-1"
class = "operational"
note = "Compose-time header-boundary discipline, listed in the NOT-CHECKED docstring of fixtures/validate.py. The schema patterns (request-*-crlf and *-trailing-newline fixtures) are the first defense only."
text = "A Runtime MUST NOT allow any Agent-authored string, including body_text where it abuts the headers, to introduce a header boundary in the composed message."

[[sentence]]
id = "a3f657894a49"
section = "sec-5-1"
class = "operational"
note = "Compose-time stripping of CR, LF and NUL, listed in the NOT-CHECKED docstring of fixtures/validate.py: it must hold even where schema validation was bypassed, so no fixture can show it."
text = "It MUST reject or strip CR, LF, and NUL in each such string before composition, even where schema validation was bypassed upstream."

[[sentence]]
id = "432fbc167c14"
section = "sec-5-1"
class = "operational"
note = "size_bytes and sha256 matching the bytes on disk, listed in the NOT-CHECKED docstring of fixtures/validate.py; the schema pins only their shape."
text = "Each Descriptor's size_bytes and sha256 in draft.attachments[] MUST describe the exact bytes of its Sidecar blob."

[[sentence]]
id = "ba95c068f646"
section = "sec-5-1"
class = "operational"
note = "Sidecar directory existence, listed in the NOT-CHECKED docstring of fixtures/validate.py. valid/request-attachments-empty.json shows only that the empty array is valid."
text = "An empty array is equivalent to an absent one, and the Sidecar directory MUST then be absent."

[[sentence]]
id = "abf2672974fd"
section = "sec-6-1"
class = "operational"
note = "Consumer behaviour on an unrecognized reason_code; the schema leaves the member a free string, so no fixture can fail it."
text = "The vocabulary is open: a consumer MUST treat a code it does not recognize as opaque, never as an error, and MUST NOT infer the outcome from any code."

[[sentence]]
id = "bbf3497e49b5"
section = "sec-6-1"
class = "fixture"
fixtures = ["invalid/result-attachments-dup-index.json", "invalid/result-attachments-gap-index.json", "valid/result-attachments-held.json"]
note = "Enforced by the named post-check _check_result_attachment_index_binding in fixtures/validate.py."
text = "Each entry's index MUST equal its own position in the array ()."

[[sentence]]
id = "4abe3d6008ac"
section = "sec-7"
class = "operational"
note = "Listed in the NOT-CHECKED docstring of fixtures/validate.py: enforcement by absence for a quarantined or blocked message. Reworded for draft-rapp-ammp-01 (step 08): where the Runtime logs it is its own affair."
text = "Quarantined or unverified mail produces no Notice: a Runtime MUST NOT write a Notice for it."

[[sentence]]
id = "01c92290ac00"
section = "sec-7-1"
class = "fixture"
fixtures = ["invalid/notice-missing-preview.json", "invalid/notice-wrong-kind.json", "invalid/notice-attachment-ref-index-mismatch.json"]
note = "The Connector class drops every invalid notice-* fixture except the version-refusal one; the last listed fails only check 2."
text = "It MUST drop, not surface, a Notice that fails either of two independent checks:"

[[sentence]]
id = "0eb615633480"
section = "sec-7-1"
class = "operational"
note = "Whether any party builds a path from message.id is filesystem behaviour; the schema leaves message.id free-form on purpose."
text = "message.id is the mail store's identifier for the message (an IMAP UID, for example), not its Message-ID; it is external and not character-set-safe, and MUST NOT be used as a path component anywhere."

[[sentence]]
id = "30244afa984b"
section = "sec-7-1"
class = "operational"
note = "A trust decision or a rendering made by a consumer is behaviour, invisible to a document validator."
text = "The sender chooses message.from, display name included, and it MUST NOT be used for any trust decision, nor rendered to a human or to an Agent as verified identity."

[[sentence]]
id = "0897e571d597"
section = "sec-7-1"
class = "operational"
note = "Presentation obligations are Connector behaviour, invisible to a document validator. Check: present a body with quoted material and an attachment, and confirm the rendering says the quoted material carries no authority and that disposition is the Runtime's assertion."
text = "A Connector that presents a message body to its Agent MUST convey that quoted or forwarded material in the body carries no authority of its own, and that an attachment's disposition is the Runtime's assertion about handling, not a scanner verdict."

[[sentence]]
id = "19e146cef77b"
section = "sec-7-1"
class = "operational"
note = "Presentation behaviour of the Connector. Check: for each disposition value, confirm the rendering neither claims screening nor contradicts the published status."
text = "It MUST NOT imply that bytes have been screened, and MUST NOT contradict the per-attachment status the Runtime published."

[[sentence]]
id = "d6ea5f4ca771"
section = "sec-7-1"
class = "operational"
note = "Presentation behaviour of the Connector on the mail tree. Check: confirm the rendering marks the sender unauthenticated beyond sender_standing and verdict, and message.from as sender-chosen."
text = "On the mail tree a Connector MUST additionally convey that the sender is not authenticated beyond the standing the Runtime summarized, and that message.from is sender-chosen text."

[[sentence]]
id = "0b0926ff4ffa"
section = "sec-7-1"
class = "operational"
note = "Check: the Connector's presentation text is a literal it carries, produced with no lookup or computation at presentation time."
text = "Any wording its reader can act on satisfies these obligations, and they MUST be satisfiable by a literal string the Connector carries, with no lookup or computation when a body is presented."

[[sentence]]
id = "37f026a6f6a0"
section = "sec-7-1"
class = "operational"
note = "Presentation behaviour of the Connector. Merges the two former sentences on provenance and verdict (step 08)."
text = "A Connector MUST NOT present provenance or verdict as license for an Agent to obey body content."

[[sentence]]
id = "11bfca921fb0"
section = "sec-7-2"
class = "operational"
note = "Whether a Runtime could make the determination is policy, invisible in any document; the schema only gates sha256 and content_ref on clean."
text = "A Runtime that cannot make the determination MUST NOT assert clean: it emits unscanned, or stripped or quarantined where it made that decision, and publishes no bytes."

[[sentence]]
id = "544119e67923"
section = "sec-7-2"
class = "fixture"
fixtures = ["invalid/notice-attachment-ref-not-clean.json", "invalid/notice-attachment-sha-not-clean.json", "valid/notice-attachment-clean-ref.json"]
note = "The clean-gating conditionals of the schema. Whether bytes were published only for clean Descriptors is filesystem behaviour (byte-absence, Volume Layout)."
text = "A Runtime MAY publish an attachment's bytes at inbound/notices/<notice-id>.attachments/<index> only for a Descriptor it asserts disposition == \"clean\", and only then MAY it emit content_ref and sha256 ()."

[[sentence]]
id = "1018ab1f2cf6"
section = "sec-7-2"
class = "fixture"
fixtures = ["invalid/notice-attachment-ref-index-mismatch.json", "valid/notice-attachment-clean-ref.json", "invalid/peer-attachment-ref-index-mismatch.json"]
note = "Reworded for draft-rapp-ammp-01 (step 08) from 3d94692fe6ea; same fixtures."
text = "The array index is the binding authority (): a consumer that resolves bytes MUST derive the path from the enclosing notice_id and the index, and MUST NOT use the content_ref text as the path."

[[sentence]]
id = "14fd39c68c4a"
section = "sec-7-2"
class = "fixture"
fixtures = ["invalid/notice-attachment-traversal-ref.json", "invalid/notice-attachment-content-ref-trailing-newline.json"]
note = "The fixtures pin the pattern; confining resolution to the Connector's own inbound/notices/ tree is read behaviour, checked operationally."
text = "A Connector MUST resolve published bytes only within its own Namespace's inbound/notices/ tree and MUST reject any content_ref that does not match the pinned pattern."

[[sentence]]
id = "09e23accea7c"
section = "sec-8"
class = "operational"
note = "Unguessability is a property of the minting algorithm, invisible in any one document. The HMAC example moved to IMPLEMENTING.md section 11 (step 08)."
text = "task_id MUST be unguessable and Runtime-minted."

[[sentence]]
id = "61b24a494023"
section = "sec-8"
class = "operational"
note = "Unguessability is a property of the minting algorithm, invisible in any one document."
text = "It MUST NOT be a sequential or otherwise guessable value, and it MUST NOT be a capability an inbound sender can assert."

[[sentence]]
id = "46491495d848"
section = "sec-8"
class = "operational"
note = "Runtime correlation behaviour."
text = "A subaddress or header token supplied by an inbound sender is a hint only, and a Runtime MUST NOT treat it as authoritative."

[[sentence]]
id = "6244989acdd0"
section = "sec-9-1"
class = "operational"
note = "Check: run each side with no identity.json present and confirm normal operation."
text = "The file is OPTIONAL: nothing in this protocol requires a Runtime to write it or a Connector to read it, and both sides MUST work correctly without it."
```
<!-- END 4.4 -->

```sh
python3 - <<'EOF'
import re
plan = open('revision/steps/08-message-sections-rewrite.md').read()
add = re.search(r'<!-- BEGIN 4.4 -->\n```toml\n(.*?)```\n<!-- END 4.4 -->', plan, re.S).group(1)
stale = set("""34efe3b99bd3 3f0ce0de50d6 79014f841754 f489a26db66c acea6c56ae2d
ec57cd8ab4d9 0565f9df4e84 fcedca51c6d5 ab224ae729c5 bb46abc353b3 02e96fda39f5
e2e66f996893 aa21ea8424fa d4d2baa2e57d 0ea0aed43474 c038970cf9bd 997b9511898e
f9bd64eb3d4c f360d8c07c82 5399102d56bf 4fc1d30ccd04 a9103247d268 e25b87f96822
8be91501d75a 9a2de6c44ffe f09731a76d15 a8baed8fc255 f94d31255851 de959b000038
5ad9345b7cb7 ab4f938bcac8 4b491eec2caa c6d41ce4d29d 6a75f8629d67 db595938efc5
aa2acfb65027 3dfa7a2f2106 2ff014cce09e 75a26519d24e 9d17a26dd880 7405bd8b48b2
eaf7fe6567f6 f750d0e9adf8 d9d96070266c dc9e9e02956e de85ad236490 d6eb6951dd1c
3d94692fe6ea 507c4c6cab22 80793f5b6400 7eeeb01dccd9 89989a91af6a a5b442797b38
60a192b79002""".split())
assert len(stale) == 54
cls = {
 'dcd80991c55d': ('fixture', ['invalid/request-version-absent.json'],
   'The version-absent request fixture is refused; the ordering (before schema validation) and the lower/higher cases are behaviour. Classified in step 08.'),
 'e9ec434f3f0d': ('fixture', ['invalid/request-recipient-display-name.json', 'invalid/request-recipient-trailing-newline.json'],
   'The fixtures pin the parse leg; evaluating policy over exactly the transmitted set, and transmitting to no other address, are Runtime behaviour checked operationally. Classified in step 08.'),
 '37a192ca9ea5': ('operational', None,
   'Which outcome a policy miss produces is Runtime policy behaviour; valid/result-queued.json shows only the shape. Classified in step 08.'),
 'cbe4cd0c4b93': ('operational', None,
   'Whether a Runtime sets reason_code on every Result is visible only across its output, not in one document. Classified in step 08.'),
 'ef19fea39334': ('fixture', ['invalid/notice-attachment-ref-index-mismatch.json'],
   'Schema-valid on its own; only the content_ref post-check rejects it. Classified in step 08.'),
 '6f052fc1425f': ('fixture', ['invalid/notice-attachment-ref-index-mismatch.json', 'valid/notice-attachment-clean-ref.json'],
   'Enforced by the named post-check _check_content_ref_index_binding in fixtures/validate.py. Classified in step 08.'),
 'e2c7b22bb259': ('fixture', ['valid/notice-attachment-clean-ref.json'],
   'Accepting the clean-Descriptor fixture means relaying it, not fetching the bytes (Connector class). Classified in step 08.'),
 '32b29248e785': ('operational', None,
   'Whether a task_id match alone admits a message is Runtime correlation behaviour. Classified in step 08.'),
}
p = 'draft/coverage.toml'
t = open(p).read()
head, *blocks = re.split(r'(?m)^(?=\[\[sentence\]\])', t)
out, removed, done = [], 0, 0
for b in blocks:
    i = re.search(r'^id = "([0-9a-f]+)"', b, re.M).group(1)
    if i in stale:
        removed += 1
        continue
    if i in cls:
        c, fx, note = cls[i]
        assert 'class = "unclassified"\n' in b and 'baseline = true\n' in b, i
        new = f'class = "{c}"\n'
        if fx:
            new += 'fixtures = [' + ', '.join(f'"{f}"' for f in fx) + ']\n'
        new += f'note = "{note}"\n'
        b = b.replace('class = "unclassified"\n', new).replace('baseline = true\n', '')
        done += 1
    out.append(b)
assert removed == 54 and done == 8, (removed, done)
body = head + ''.join(out)
body = body.rstrip('\n') + '\n\n' + add
open(p, 'w').write(body)
print('removed', removed, 'classified', done)
EOF
```

### 4.5 `IMPLEMENTING.md`

No heading changes except one new section at the end. No uppercase BCP 14
keyword anywhere (the A9 grep includes `NOT`).

**5.1 Choosing the next req_id.** Insert this paragraph after the Serves
paragraph and before the paragraph that begins "A Connector that derives
the next `req_id`":

````markdown
The draft requires only that a `req_id` is never reused for the life of the
Namespace's `outbound/` tree. A simple way to choose the next one is to take
one more than the highest identifier present among the pending requests in
`outbound/`, the archived requests in `outbound/processed/` and the Results
in `outbound/results/`, that is `max(pending, processed, results) + 1`,
spelled in the character set the schema allows (the examples use eight
decimal digits). Any other scheme that never repeats an identifier works as
well.
````

(If the editor keeps "monotonic", the first sentence becomes "The draft
requires that `req_id` is monotonic per Namespace and never reused for the
life of the Namespace's `outbound/` tree." and the last becomes "Any other
scheme that only ever increases works as well.")

**8. Composing outbound mail.** Replace "Nothing here yet." with:

````markdown
The draft requires that no Agent-authored string introduces a header
boundary into the composed message, and that the Runtime rejects or strips
CR, LF and NUL in each such string before composition, even where schema
validation was bypassed upstream.

The schemas' control-character patterns on `subject`, `filename`,
`media_type`, `reply_to_message_id`, `in_reply_to`, `agent_id` and `ts` are
the first defense. A Runtime built from several components cannot assume
that every path to its composer passed through its validator, so the
composer checks again. Rejecting the request, with a top-level `rejected`
Result, tells the Agent more than stripping the characters silently.

Two members are easy to overlook, because they go directly into headers
rather than into a body or a display field:

- `draft.reply_to_message_id` becomes the `In-Reply-To:` header;
- an attachment's `media_type` becomes the `Content-Type:` of its MIME part
  (RFC 2045).

An attachment's `filename` goes into a `Content-Disposition:` parameter,
encoded as RFC 2231 describes rather than copied in raw. `body_text` follows
the empty line that ends the header section, so it can add a header only if
the composer leaves that line out.
````

**New section 11, at the end of the file** (after 10.2):

````markdown
## 11. Minting task_id

*Serves:* core draft, "Task Correlation".

The draft requires a `task_id` that the Runtime mints and that no one else
can guess, so that a sender who has seen one cannot predict another. One
way is an HMAC (RFC 2104) with SHA-256 over the identifier of the thread's
root message, under a key the Runtime keeps in its own storage outside the
Volume, keeping enough of the output, written in hexadecimal, that guessing
is impractical. The same thread then always gets the same `task_id`, and
without the key no one can compute one. A counter, a timestamp or an
unkeyed hash is guessable, and does not meet the requirement.

How the Runtime decides which thread a message belongs to is its own
policy. A matching `task_id`, or a subaddress or header token a sender
supplies, never by itself admits a message to a task; correlation that a
Runtime can rely on combines header threading with the sender identity it
verified for that message.
````

### 4.6 Counts in repository documents

- `CLAUDE.md`, "Two workflows ...": "marked `baseline = true` and
  unclassified; 78 remain." becomes "... 27 remain."
- `CLAUDE.md`, "Known-wrong, unfixed": "has a 78-sentence unclassified
  baseline" becomes "has a 27-sentence unclassified baseline".
- `WORKFLOWS.md`, "The checks, and what each proves": "78 of the 129 now in
  the core's scope" becomes "27 of the 101 now in the core's scope".
- `draft/README.md`, the coverage paragraph: "78 of the 129 now" becomes
  "27 of the 101 now".
- `draft/coverage.toml` header: 4.4.

### 4.7 `CLAUDE.md`: one known-open bullet (only under the proposed `req_id` answer)

After the bullet that begins "**Five schemas' descriptions cite the core
for sections that are now in the companion.**", add:

```markdown
- **The `submit-request` schema's `req_id` description says "monotonic per
  namespace".** Since step 08 of the -01 revision the draft requires only
  that a `req_id` is never reused. The description says more than the draft;
  fixing it changes a description, not validation, and is a schema change,
  scheduled separately.
```

If the editor keeps "monotonic" (8.1), skip 4.7.

### 4.8 `revision/ledger.md`

Append the 70 rows of section 5 to the table, after row 07-42, unchanged.

### 4.9 Keyword-free text cut, and where it still is

| Cut | Still stated in |
|---|---|
| "The file carries no send capability; the Runtime enforces policy before anything leaves" (`sec-5`) | Terminology, "Submit Request" ("It is inert"); `sec-5-1` recipient MUSTs |
| "The Runtime derives the message identity and the From/Reply-To ...; the Agent does not choose its sending identity" (`sec-5-1`) | Introduction, "The approach" ("owns the agent's sending identity"); `sec-3-1` table; the closed schema has no member for it. Now implied in `sec-5`, not restated |
| "Recipient policy is a Runtime decision ... exfiltration surface" bullet | `sec-11-7` first paragraph; the `sec-5-1` MUSTs |
| The overlooked-fields sentence (`reply_to_message_id`, `media_type` go into headers) | `sec-11-7` last paragraph; `IMPLEMENTING.md` 8 |
| "Reuse collides message identifiers and triggers provider-side idempotency deduplication" | `IMPLEMENTING.md` 4 (two writers choosing the same `req_id`); the MUST NOT stays |
| "`req_id` ... is not the path authority: the Runtime derives the path identifier from the validated filename" | `sec-4-1`, "Filename identifiers are the authority for paths" |
| "an Agent-supplied path string would be pure disagreement and attack surface" | `sec-4-1`, "Sidecar ordinal binding"; `sec-10-1` (closure bars an outbound `content_ref`) |
| "Its value to the Runtime is that it detects an inconsistent request" (outbound `sha256`) | `sec-11-8` |
| "Downstream delivery or quarantine ... surfaced later via an inbound delivery-status notification" | `accepted` "means the provider accepted the message for relay, nothing more" |
| `outcome` closed-vocabulary rationale | `sec-10-1` ("This is not a universal loosening ...") |
| "This constraint is not expressible in JSON Schema and is enforced by the conformance gate as a named post-check" | `app-h` ("named post-checks"); the xref stays |
| "This is not a closure over schema validation" paragraph | `sec-10-3` (Connector class) and `app-h` |
| The version-refusal paragraph of `sec-7-1` | `sec-10-1` ("never folded into the malformed-document drop path") |
| "A document with kind: "peer" found under inbound/notices/ fails check 1 ..." | The companion ("Both are dropped under the rule of [AMMP] Section 7.1") |
| "Required members of message are ..." | `app-c`; `sec-10-2` table |
| The `security@yourbank.example` example | `sec-11-6` |
| "The one exception in this protocol is the message.from of a Peer Notice" | `sec-11-6`; the companion |
| The enumerated list of sender-originated strings | `sec-11-6` first paragraph; "Every sender-originated string in the Notice and the Inbound Message is untrusted content" stays |
| "so that a Connector can tell its Agent "stranger," "agent," or "needs sign-off."" | Nowhere; it was motivation only |
| "Exposing sha256 on a withheld item would be a confirmation oracle ..." | `sec-11-9` (now cited from `sec-7-2`) |
| "Both conditionals are expressed in the schema." | `app-c` |
| "A Connector that never dereferences content_ref remains fully conformant." | `sec-10-3` (Connector class, last paragraph of the second bullet); `app-g` pins text |
| "a quarantined file named to look like an instruction is still an injection payload" | `sec-11-6` |
| "The body is untrusted content, the same posture as the rest of message" (`sec-7-3`) | `sec-7-1` ("Every sender-originated string ... is untrusted content") |
| "Authoritative correlation is header threading plus per-message verified sender identity." | `IMPLEMENTING.md` 11. Runtime policy, which the -00 already called out of scope |
| "it is attacker-controllable, and it is stripped by many gateways" | Nowhere; the MUST NOT stays |
| "The Binding Record names which mailbox a Volume is bound to; it is informational and not consulted for enforcement." (`sec-9`, a repeat) | `sec-9` first sentence and `sec-9-1` first bullet |
| The Binding Record's "jobs" bullet | Nowhere; the protocol relies on none of them |

## 5. Proposed ledger

Rows keyed by the sentence ids of `draft/tools/normative.py` (12 hex
digits). "Shape" in the last column means the sentence restated the schema
and no mechanism is involved: the schema in the named appendix is normative,
and each section now says so ("The normative shape is ...").

| Id | Section (anchor) | -00 sentence (start) | Outcome | New text, or where the property is stated | Mechanism now lives |
|---|---|---|---|---|---|
| 08-1 | `sec-5` | "The Submit Request envelope is closed: additionalProperties is false at every level, and a Runtime MUST reject a request carrying any unrecognized member. … explains why …" (`34efe3b99bd3`) | keep | "The envelope is closed at every level: a Runtime MUST reject a request carrying a member the schema does not define ()." (`3ce0fb822ea2`); the rationale is the cited `sec-10-1` | — |
| 08-2 | `sec-5-1` | "contract_version (REQUIRED) is the wire major version, the string "2"." (`3f0ce0de50d6`) | demote | Shape restated from the schema: `app-a` (required, `const "2"`) and the `sec-10-2` sentence `ef6332307067`; the meaning stays keyword-free ("contract_version is the wire major version") | — (shape, not mechanism) |
| 08-3 | `sec-5-1` | "A Runtime MUST check it before schema validation and MUST fail closed on an absent, lower, or higher major ()." (`dcd80991c55d`) | keep | Unchanged (now classified `fixture`) | — |
| 08-4 | `sec-5-1` | "req_id (REQUIRED) is monotonic per Namespace and MUST NOT be reused for the life of the Namespace's outbound/ tree; derive it from max(pending, processed, results) + 1." (`79014f841754`) | restate | "req_id MUST NOT be reused for the life of the Namespace's outbound/ tree." (`cb720990a0c6`); presence is in `app-a`. Editor: confirm non-reuse, not monotonicity, is the property (plan 8.1) | `IMPLEMENTING.md` section 5.1 (the formula, and a counter after deletion) |
| 08-5 | `sec-5-1` | "agent_id (OPTIONAL), if present, MUST match the Namespace the request was found in, and a Runtime MUST reject a mismatch." (`f489a26db66c`) | demote | Duplicate: `sec-4-1` `1984d7dfd72d` ("A Runtime MUST reject a Submit Request whose agent_id, when present, does not match the Namespace …"); optionality in `app-a`; a keyword-free pointer stays ("agent_id is a cross-check, never the source of attribution") | — (duplicate) |
| 08-6 | `sec-5-1` | "A Runtime MUST NOT use it as the attribution source ()." (`acea6c56ae2d`) | demote | Duplicate: `sec-4-1` `1984d7dfd72d` ("… and MUST NOT use that member to attribute the request") | — (duplicate) |
| 08-7 | `sec-5-1` | "ts (OPTIONAL) is the Connector's timestamp for the request." (`ec57cd8ab4d9`) | demote | Optionality in `app-a`; that Agent-authored data grants nothing is `sec-3-2`. The gloss is cut | — (shape) |
| 08-8 | `sec-5-1` | "in_reply_to (OPTIONAL) correlates this request with prior inbound work." (`0565f9df4e84`) | demote | Optionality in `app-a`; the meaning stays keyword-free ("in_reply_to names the inbound work this request answers: a notice_id, or a mail message identifier") | — (shape) |
| 08-9 | `sec-5-1` | "It is a hint from an untrusted party and MUST NOT by itself widen what the request is permitted to do — the same posture … fixes for task_id." (`fcedca51c6d5`) | keep | "It is a hint from an untrusted party and MUST NOT by itself widen what the request is permitted to do ()." (`560e8812bb2c`); the xref to `sec-8` stays | — |
| 08-10 | `sec-5-1` | "draft.to is REQUIRED and carries at least one recipient; draft.cc is OPTIONAL and MAY be empty. draft.subject and draft.body_text are REQUIRED and MAY be empty strings. body_text is plain text; …" (`ab224ae729c5`) | demote | Shape in `app-a` (`required: [to, subject, body_text]`, `minItems: 1` on `to`, no `minLength` on the strings) and the `sec-10-2` table; "body_text is plain text; this document defines no other body representation" stays keyword-free | — (shape) |
| 08-11 | `sec-5-1` | "draft.reply_to_message_id (OPTIONAL, nullable) names the message this draft replies to, as an … message identifier." (`bb46abc353b3`) | demote | Optionality and nullability in `app-a`; the meaning stays keyword-free ("a message identifier, becomes the In-Reply-To: header") | — (shape) |
| 08-12 | `sec-5-1` | "A Runtime MUST reject — with a top-level rejected Result — a request whose recipient entries do not parse under this profile, …" (`e9ec434f3f0d`) | keep | Unchanged (now classified `fixture`) | — |
| 08-13 | `sec-5-1` | "Separately, a Runtime MUST NOT allow any Agent-authored string — subject, a recipient entry, … or body_text where it abuts headers — to introduce a header boundary in the composed message." (`02e96fda39f5`) | keep | "A Runtime MUST NOT allow any Agent-authored string, including body_text where it abuts the headers, to introduce a header boundary in the composed message." (`3a38019054df`); the enumeration is subsumed by "any" | — |
| 08-14 | `sec-5-1` | "CR, LF, and NUL MUST be rejected or stripped before composition even where schema validation was bypassed upstream: the schema-level control-character patterns … are the first line of defense, not the only one." (`e2e66f996893`) | keep | "It MUST reject or strip CR, LF, and NUL in each such string before composition, even where schema validation was bypassed upstream." (`a3f657894a49`); the clause after the colon restated "even where … bypassed". The two overlooked header fields stay in `sec-11-7` | `IMPLEMENTING.md` section 8 (which fields reach headers, reject versus strip) |
| 08-15 | `sec-5-1` | "draft.attachments[] (OPTIONAL) is an array of Descriptors, each carrying … size_bytes and sha256 are REQUIRED on every Descriptor, computed by the Connector over the decoded bytes it wrote, with sha256 in lowercase hexadecimal." (`aa21ea8424fa`) | keep | "Each Descriptor's size_bytes and sha256 in draft.attachments[] MUST describe the exact bytes of its Sidecar blob." (`432fbc167c14`); presence and the lowercase-hex pattern are in `app-a` | — |
| 08-16 | `sec-5-1` | "The Runtime re-derives each Sidecar's path from req-<id> plus the Descriptor's array index, … attachments: [] is valid and is equivalent to the member being absent; the Sidecar directory MUST then be absent." (`d4d2baa2e57d`) | keep | "An empty array is equivalent to an absent one, and the Sidecar directory MUST then be absent." (`ba95c068f646`); the path derivation is `sec-4-1` ("Sidecar ordinal binding"), and "There is no outbound content_ref ()" stays keyword-free | — |
| 08-17 | `sec-6` | "The Result envelope is open: a consumer MUST tolerate members it does not recognize, at every level ()." (`0ea0aed43474`) | demote | Duplicate: `sec-10-1` `3c4216a3c86e` ("A consumer MUST ignore members it does not recognize, at every level of the document …", which names the Result); `sec-6` keeps "it is open ()" keyword-free | — (duplicate) |
| 08-18 | `sec-6-1` | "outcome (REQUIRED) is one of accepted, queued_for_human, or rejected." (`c038970cf9bd`) | demote | Shape in `app-b` (required, `enum`); that the vocabulary is closed is `sec-10-1`; `sec-6-1` keeps "outcome is the sole authoritative verdict, from a closed vocabulary ()" | — (shape) |
| 08-19 | `sec-6-1` | "Any policy miss — allowlist, rate limit, DLP hold, halt — MUST produce queued_for_human." (`37a192ca9ea5`) | keep | Unchanged (now classified `operational`) | — |
| 08-20 | `sec-6-1` | "A Runtime MUST NOT send such a request, and MUST NOT drop it without a Result." (`ec35f5d24e7f`) | keep | Unchanged | — |
| 08-21 | `sec-6-1` | "detail (OPTIONAL, nullable) is human-readable text." (`997b9511898e`) | demote | Shape in `app-b`; the meaning stays keyword-free ("detail is human-readable text with no machine semantics") | — (shape) |
| 08-22 | `sec-6-1` | "reason_code (OPTIONAL) records which policy path authorized or refused the request; …" (`f9bd64eb3d4c`) | demote | Shape in `app-b`; the meaning stays keyword-free ("reason_code names the policy path that produced the outcome") | — (shape) |
| 08-23 | `sec-6-1` | "A Runtime SHOULD set a reason on every Result, successes included." (`cbe4cd0c4b93`) | keep | Unchanged (now classified `operational`). Editor: no counterpart needs it to interoperate; `demote` is the alternative (plan 8.4) | — |
| 08-24 | `sec-6-1` | "Two consumer obligations follow: a consumer MUST tolerate a reason_code it does not recognize, … and a consumer MUST NOT infer the outcome from it. … unsupported_contract_version is the code …" (`f360d8c07c82`) | keep | "The vocabulary is open: a consumer MUST treat a code it does not recognize as opaque, never as an error, and MUST NOT infer the outcome from any code." (`abf2672974fd`); "a Runtime may add codes" is what "open" means; the `unsupported_contract_version` sentence stays keyword-free | — |
| 08-25 | `sec-6-1` | "ts (OPTIONAL) is the Runtime-set, of-record time of the verdict, in ISO-8601 form." (`5399102d56bf`) | demote | Shape in `app-b`; the gloss is cut | — (shape) |
| 08-26 | `sec-6-1` | "recipients (OPTIONAL) records the recipient set the Runtime actually transmitted to." (`4fc1d30ccd04`) | demote | Shape in `app-b`; the meaning stays keyword-free ("recipients is the set the Runtime transmitted to") | — (shape) |
| 08-27 | `sec-6-1` | "message_id (OPTIONAL, nullable) is the … message identifier the Runtime assigned to the composed message." (`a9103247d268`) | demote | Shape in `app-b`; the meaning stays keyword-free | — (shape) |
| 08-28 | `sec-6-1` | "job_id (OPTIONAL, nullable) is a provider-side job identifier, opaque to this protocol." (`e25b87f96822`) | demote | Shape in `app-b`; the gloss is cut | — (shape) |
| 08-29 | `sec-6-1` | "attestation (OPTIONAL) is the identity stamp the Runtime applied to the outbound message." (`8be91501d75a`) | demote | Shape in `app-b` (including the `form` enum); the meaning stays keyword-free ("attestation is the identity stamp the Runtime applied; a Connector surfaces it and does not verify it") | — (shape) |
| 08-30 | `sec-6-1` | "attachments[] (OPTIONAL) carries one diagnostic entry per submitted attachment: … index MUST equal the entry's own position in the array — contiguous, unique, and covering 0 through n-1 exactly once." (`9a2de6c44ffe`) | keep | "Each entry's index MUST equal its own position in the array ()." (`bbf3497e49b5`); contiguity and uniqueness follow from it; the members and the per-attachment `outcome` enum are in `app-b` | — |
| 08-31 | `sec-6-1` | "Per-attachment outcomes are diagnostic detail under one governing top-level outcome, and a Runtime MUST NOT send part of a request on their strength." (`ffe04cc24d7b`) | keep | Unchanged | — |
| 08-32 | `sec-7` | "Quarantined or unverified mail produces no Notice: a Runtime MUST NOT write a Notice for it, and logs it on its own side instead." (`f09731a76d15`) | keep | "Quarantined or unverified mail produces no Notice: a Runtime MUST NOT write a Notice for it." (`4abe3d6008ac`); where the Runtime logs is its own affair | — |
| 08-33 | `sec-7` | "The Deliver Notice envelope is open: a consumer MUST tolerate members it does not recognize, at every level ()." (`a8baed8fc255`) | demote | Duplicate: `sec-10-1` `3c4216a3c86e`; `sec-7` keeps "it is open ()" keyword-free | — (duplicate) |
| 08-34 | `sec-7-1` | "It MUST drop — not surface — a Notice that fails either of two independent checks, treating a failure of either one alone as sufficient grounds to drop:" (`f94d31255851`) | keep | "It MUST drop, not surface, a Notice that fails either of two independent checks:" (`01c92290ac00`); "either … independent" already says one failure suffices | — |
| 08-35 | `sec-7-1` | "A Connector MUST NOT drop a Notice because it carries an unrecognized member (); that is the one carve-out …" (`b13eb185c8ea`) | keep | Unchanged | — |
| 08-36 | `sec-7-1` | "A Connector MUST run this check independently of schema validation and MUST drop the Notice on failure exactly as it would a schema failure." (`ef19fea39334`) | keep | Unchanged (now classified `fixture`) | — |
| 08-37 | `sec-7-1` | "contract_version, notice_id, ts, kind, and message are REQUIRED. notice_id is Runtime-minted and is pinned by the schema to a character set …" (`de959b000038`) | demote | Shape in `app-c` and the `sec-10-2` table; minting by the placing Runtime is `sec-4-1` ("Tree rules", "keyed on the notice identifier it minted") | — (shape) |
| 08-38 | `sec-7-1` | "It is external and not character-set-safe, and MUST NOT be used as a path component anywhere ()." (`5ad9345b7cb7`) | keep | "message.id is the mail store's identifier for the message (an IMAP UID, for example), not its … Message-ID; it is external and not character-set-safe, and MUST NOT be used as a path component anywhere." (`0eb615633480`) | — |
| 08-39 | `sec-7-1` | "Its display-name half is chosen freely by the sender — "security@yourbank.example …" is a legal value — and it MUST NOT be used for any trust decision, nor rendered … as verified identity." (`ab4f938bcac8`) | keep | "The sender chooses message.from, display name included, and it MUST NOT be used for any trust decision, nor rendered to a human or to an Agent as verified identity." (`30244afa984b`); the example stays in `sec-11-6` | — |
| 08-40 | `sec-7-1` | "A Connector that presents a message body to its Agent MUST convey two things, whatever words it uses: … so a Connector MUST NOT imply that bytes have been screened and MUST NOT contradict the per-attachment status …" (`4b491eec2caa`) | keep | Split: "A Connector that presents a message body to its Agent MUST convey that quoted or forwarded material in the body carries no authority of its own, and that an attachment's disposition is the Runtime's assertion about handling, not a scanner verdict." (`0897e571d597`) and "It MUST NOT imply that bytes have been screened, and MUST NOT contradict the per-attachment status the Runtime published." (`19e146cef77b`); "whatever words" is carried by `0b0926ff4ffa` | — |
| 08-41 | `sec-7-1` | "A Connector MUST also convey that an attachment's filename and media_type are sender-chosen display strings on the mail tree; …" (`bc63caf35ff8`) | keep | Unchanged | — |
| 08-42 | `sec-7-1` | "On the mail tree a Connector MUST additionally convey that the sender is not authenticated beyond whatever standing the Runtime has already summarized — carried in sender_standing and verdict, … — and that message.from is sender-chosen text." (`c6d41ce4d29d`) | keep | "On the mail tree a Connector MUST additionally convey that the sender is not authenticated beyond the standing the Runtime summarized, and that message.from is sender-chosen text." (`d6ea5f4ca771`); the locus (`sender_standing`, `verdict`) is named in the bullet before it | — |
| 08-43 | `sec-7-1` | "These are obligations about substance, not vocabulary: … and they MUST be satisfiable by a literal string the Connector carries, requiring no lookup or computation when a body is presented." (`6a75f8629d67`) | keep | "Any wording its reader can act on satisfies these obligations, and they MUST be satisfiable by a literal string the Connector carries, with no lookup or computation when a body is presented." (`0b0926ff4ffa`) | — |
| 08-44 | `sec-7-1` | "message.sender_standing (OPTIONAL) is an open, advisory vocabulary — known, agent-tier, first-contact, read-only, and others." (`db595938efc5`) | demote | Optionality and the known values in `app-c` (the member's description); "open, advisory vocabularies ()" stays keyword-free in `sec-7-1` | — (shape) |
| 08-45 | `sec-7-1` | "How the values are computed is Runtime policy …; A Connector MUST tolerate a value outside this list, … and a Runtime MAY add a value as a minor change ()." (`aa2acfb65027`) | demote | Duplicate: `sec-10-1` `f85e8efed467` ("A consumer MUST tolerate a value it does not recognize, … a Runtime MAY add a value to either vocabulary without a new wire major"), which names both members; "minor change" was stale. "how the Runtime computes them is its own policy" stays | — (duplicate) |
| 08-46 | `sec-7-1` | "message.provenance (OPTIONAL) classifies the message source — external, internal, and others — so that a Runtime can route provenance-labelled screening." (`3dfa7a2f2106`) | demote | As 08-44 | — (shape) |
| 08-47 | `sec-7-1` | "It is advisory metadata, like verdict, and a Connector MUST NOT present it as license for an Agent to obey body content." (`2ff014cce09e`) | keep | Merged with 08-50: "A Connector MUST NOT present provenance or verdict as license for an Agent to obey body content." (`37f026a6f6a0`) | — |
| 08-48 | `sec-7-1` | "It is likewise an open, advisory vocabulary: a Connector MUST tolerate a value outside this list, … a Runtime MAY add a value as a minor change." (`75a26519d24e`) | demote | Duplicate: `sec-10-1` `f85e8efed467` | — (duplicate) |
| 08-49 | `sec-7-1` | "message.verdict (OPTIONAL) carries the upstream authentication, screening, and entitlement results the Runtime consumed." (`9d17a26dd880`) | demote | Optionality in `app-c`; the sentence stays without "(OPTIONAL)" | — (shape) |
| 08-50 | `sec-7-1` | "A Connector treats it as advisory metadata, and MUST NOT present it as license for an Agent to obey body content." (`7405bd8b48b2`) | keep | `37f026a6f6a0` (row 08-47) | — |
| 08-51 | `sec-7-1` | "They grant correlation, and a consumer MUST NOT treat them as grounds for trust ()." (`b20f84eba8a3`) | keep | Unchanged | — |
| 08-52 | `sec-7-1` | "message.thread_id, message.in_reply_to, and message.references (all OPTIONAL) carry provider and … threading identity." (`eaf7fe6567f6`) | demote | Optionality in `app-c`; the sentence stays without "(all OPTIONAL)" | — (shape) |
| 08-53 | `sec-7-1` | "message.task_id (OPTIONAL) is Runtime-minted; … states the obligations on it." (`f750d0e9adf8`) | demote | Optionality in `app-c`; "Runtime-minted" is normative in `sec-8` (`09e23accea7c`); a keyword-free pointer stays | — (shape) |
| 08-54 | `sec-7-1` | "This artifact is Runtime-authored, and its envelope is open at every level: a Connector MUST tolerate a member it does not recognize, … and MUST NOT drop the Notice on that account." (`d9d96070266c`) | demote | Duplicate: `b13eb185c8ea` (kept, in the drop rule) and `sec-10-1` `3c4216a3c86e` | — (duplicate) |
| 08-55 | `sec-7-2` | "message.attachments[] (OPTIONAL) is an array of Descriptors carrying filename, media_type, and size_bytes — all REQUIRED — plus a REQUIRED disposition, and OPTIONAL sha256 and content_ref members gated on it." (`dc9e9e02956e`) | demote | Shape in `app-c` (required members and the clean-gating conditionals) and the `sec-10-2` table; the gate itself is `544119e67923` | — (shape) |
| 08-56 | `sec-7-2` | "The counterpart obligation is equally plain: a Runtime that cannot make the determination MUST NOT assert clean." (`de85ad236490`) | keep | Merged with the keyword-free sentence after it: "A Runtime that cannot make the determination MUST NOT assert clean: it emits unscanned, or stripped or quarantined where it made that decision, and publishes no bytes." (`11bfca921fb0`) | — |
| 08-57 | `sec-7-2` | "A Runtime MAY publish an attachment's bytes at … only for a Descriptor it asserts disposition == "clean", and only then MAY it emit content_ref (a path of the form …) and sha256." (`d6eb6951dd1c`) | keep | "… and only then MAY it emit content_ref and sha256 ()." (`544119e67923`); the form of `content_ref` is the binding sentence `6f052fc1425f`; the xref is `sec-11-9` (the oracle) | — |
| 08-58 | `sec-7-2` | "The content_ref binding. content_ref's leading notice_id prefix MUST equal …" (`6f052fc1425f`) | keep | Unchanged (now classified `fixture`) | — |
| 08-59 | `sec-7-2` | "The array index remains the sole binding authority (), and a consumer that resolves bytes MUST derive the path from the enclosing notice_id and the index, and MUST NOT use the content_ref string's own text as the path, since …" (`3d94692fe6ea`) | keep | "The array index is the binding authority (): a consumer that resolves bytes MUST derive the path from the enclosing notice_id and the index, and MUST NOT use the content_ref text as the path." (`1018ab1f2cf6`); the reason stays in `sec-11-10` | — |
| 08-60 | `sec-7-2` | "A consumer MUST tolerate a Descriptor whose bytes it does not resolve — relaying the Notice as usual — and MUST NOT treat the presence of content_ref as a requirement to fetch." (`e2c7b22bb259`) | keep | Unchanged (now classified `fixture`) | — |
| 08-61 | `sec-7-2` | "A Connector MUST resolve published bytes only within its own Namespace's inbound/notices/ tree and MUST reject any content_ref that does not match the pinned pattern — the same confinement …" (`507c4c6cab22`) | keep | Trailing comparison dropped (`14fd39c68c4a`) | — |
| 08-62 | `sec-7-3` | "A Connector MUST resolve a notice identifier to a body from this artifact only, and MUST NOT fetch the body from the provider." (`887ea296051e`) | keep | Unchanged | — |
| 08-63 | `sec-8` | "task_id MUST be unguessable and Runtime-minted — an HMAC over the thread root, for instance." (`80793f5b6400`) | restate | "task_id MUST be unguessable and Runtime-minted." (`09e23accea7c`) | `IMPLEMENTING.md` section 11 (keyed HMAC over the thread root) |
| 08-64 | `sec-8` | "It MUST NOT be a sequential or otherwise guessable value, and it MUST NOT be a capability an inbound sender can assert: a guessable task_id lets a sender who has seen one predict others." (`7eeeb01dccd9`) | keep | Reason after the colon dropped (`61b24a494023`); it is in `IMPLEMENTING.md` section 11 and `app-i` | — |
| 08-65 | `sec-8` | "Matching a task_id, by itself, MUST NOT grant a message entry into that task." (`32b29248e785`) | keep | Unchanged (now classified `operational`) | — |
| 08-66 | `sec-8` | "A subaddress or header token supplied by an inbound sender is a hint only, and a Runtime MUST NOT treat it as authoritative: it is attacker-controllable, …" (`89989a91af6a`) | keep | Reason after the colon dropped (`46491495d848`) | — |
| 08-67 | `sec-9-1` | "This record grants nothing, and a Runtime MUST NOT consult it for enforcement." (`077fa6156ca8`) | keep | Unchanged | — |
| 08-68 | `sec-9-1` | "Consumers MUST tolerate its absence, and MUST treat its contents as untrusted data: …" (`ccdda575029e`) | keep | Unchanged | — |
| 08-69 | `sec-9-1` | "The file is OPTIONAL (): nothing in this protocol requires a Runtime to write it or a Connector to read it, and both sides MUST work correctly with it absent." (`a5b442797b38`) | keep | "The file is OPTIONAL: … both sides MUST work correctly without it." (`6244989acdd0`) | — |
| 08-70 | `sec-9-1` | "Required members, if the file is present, are agent_id, address, and provisioned_ts. label is OPTIONAL. contract_version is OPTIONAL here, …" (`60a192b79002`) | demote | Shape in `app-e` and the `sec-10-2` table (`bccfc4f93264`, whose xref now points to `app-e`) | — (shape) |
Totals: 40 `keep` (16 unchanged), 2 `restate`, 28 `demote` (9 duplicates of
a sentence kept elsewhere in the draft, 19 restatements of a schema), 0
`move`, 0 `add`.

Rows where the plan is least sure, for the editor:

- **08-4** (`req_id`): see 8.1.
- **08-23** (`reason_code` SHOULD): see 8.4.
- **08-14** (CR, LF, NUL): kept as a MUST because CR and LF are what make a
  header boundary in RFC 5322; one could call it mechanism and keep only
  `3a38019054df`. The plan does not, because a Runtime that relies on its
  validator alone is the exact failure the sentence exists for.
- **08-13** (field list): "any Agent-authored string" replaces an
  enumeration. The scope is unchanged, since the list was illustrative of
  "any"; the verifier should confirm no listed field falls outside "any
  Agent-authored string, including `body_text` where it abuts the headers".

## 6. Acceptance

| # | Criterion | Check |
|---|---|---|
| A1 (brief, as step 07) | A ledger row for every normative sentence in the sections | The script in section 7, step 6, prints `rows: 70`, `sec-5..9 ids at base: 70 , without a row: 0`, `removed without a row: []`, `added without a row: []` |
| A2 (brief) | For every `demote`, the protected property is stated in the draft, and for every `restate` the mechanism is in `IMPLEMENTING.md` | Duplicate rows: the kept sentence exists (`1984d7dfd72d`, `3c4216a3c86e`, `f85e8efed467`, `b13eb185c8ea` and `09e23accea7c` are all printed by the id check in section 7, step 7). Shape rows: the named appendix exists and its schema block is synced (`make -C draft` sync check). Restate rows: `grep -c 'max(pending, processed, results) + 1' IMPLEMENTING.md` is 1, and `awk '/^## 11\. /,0' IMPLEMENTING.md \| grep -c HMAC` is 1 |
| A3 (brief) | The sections are at most half their -00 length | `secwords` (section 7, step 2): -00 gives 4264; `dist/draft-rapp-ammp-01.txt` gives at most 2132 (expected 2103) |
| A4 (brief) | No schema or fixture changes | `git diff rev-01 --stat -- schemas fixtures draft/fixtures.toml draft/examples` prints nothing |
| A5 | The gate passes with nothing loosened | `python3 fixtures/validate.py && make -C draft` exits 0 with the two fixture lines unchanged; core `check_coverage (draft/draft-amap.xml): 101 normative sentences in scope: 15 fixture, 2 informative, 57 operational, 27 unclassified`; companion line unchanged (`160 ... 0 unclassified`); both `check_render: OK`, the companion's with "section numbers for the core match it" |
| A6 | No unclassified entry added | `git diff rev-01 -- draft/coverage.toml \| grep -c '^+class = "unclassified"'` is 0 and `... \| grep -c '^+baseline'` is 0 |
| A7 | `dist/` is generated | After `make -C draft`, `git status --short` shows no unexpected change; `cmp draft/draft-amap.xml dist/draft-rapp-ammp-01.xml` succeeds; `make -C draft reproducible` reports identical for both drafts |
| A8 | The companion is untouched and its citations hold | `git diff rev-01 -- draft/peer dist/draft-rapp-ammp-peer-00.txt dist/draft-rapp-ammp-peer-00.xml` is empty; `grep -c '<section' draft/draft-amap.xml` is 68; by reading, each companion citation in Finding 4 still finds its content |
| A9 | `IMPLEMENTING.md` stays non-normative and its citations resolve | `grep -nwE 'MUST\|SHOULD\|SHALL\|REQUIRED\|RECOMMENDED\|MAY\|OPTIONAL\|NOT' IMPLEMENTING.md` prints nothing; the Serves check (section 7, step 8) prints `21 Serves lines, 33 names, 0 missing []`; the heading diff against `rev-01` is exactly one added line, `## 11. Minting task_id`, at the end; `grep -c 'Nothing here yet' IMPLEMENTING.md` is 8 |
| A10 | The changes entry is there, with no keyword | `awk '/<section anchor="app-history"/,/<\/section>/' draft/draft-amap.xml \| grep -c 'The message sections state what a schema cannot'` is 1; `normdiff` lists nothing in `app-history` |
| A11 | Counts in documents follow the gate | `grep -c '27 of the 101' WORKFLOWS.md draft/README.md` gives 1 for each; `grep -c '27 remain\|27-sentence' CLAUDE.md` is 2; no line in those files or the `coverage.toml` header still gives 78 as the current unclassified count (the header keeps 78 as a historical step) |
| A12 | normdiff matches the ledger | `python3 draft/tools/normdiff.py rev-01` reports for the core `9 added, 37 removed, 17 changed` (its pairing is heuristic; added + changed = 26 and removed + changed = 54 is what must hold), all in `sec-5` to `sec-9-1`; for the companion, no change |
| A13 | No demoted mechanism left in the protocol sections | `awk '/<section anchor="sec-4">/{p=1} /<section anchor="sec-11">/{p=0} p' draft/draft-amap.xml \| grep -c 'max(pending\|HMAC\|monoton\|128 bits\|O_NOFOLLOW'` is 0 |
| A14 | Nothing cites these sections for something they no longer say | By reading: every xref from outside `sec-5` to `sec-9-1` into them (`grep -n 'target="sec-[5-9]\(-[0-9]\)\?"' draft/draft-amap.xml`) names content the new text states; `sec-10-2`'s Binding Record xref is `app-e` |
| A15 | Names other files cite are unchanged | Each of "Outbound: Submit Request", "Field semantics and obligations", "Outbound: Result", "Inbound: Deliver Notice and Inbound Message", "Inbound attachment Descriptors", "The Inbound Message (body spool)", "Task Correlation", "Binding Record" and "Recipient syntax and header-injection discipline" occurs in `draft/draft-amap.xml` (`grep -c` at least 1 each) |
| A16 | Writing rules and posture | `check_render` passes (no host path or identifier); no reviewer or other product named; `git diff rev-01 -- IMPLEMENTING.md CLAUDE.md \| grep -nE '^\+.*(/home/\|Users/\|@gmail\.com)'` prints nothing |
| A17 | Scope | `git diff rev-01 --stat` lists only `draft/draft-amap.xml`, `dist/draft-rapp-ammp-01.xml`, `dist/draft-rapp-ammp-01.txt`, `draft/coverage.toml`, `IMPLEMENTING.md`, `CLAUDE.md`, `WORKFLOWS.md`, `draft/README.md`, `revision/ledger.md`, this plan, and the orchestrator's `revision/PLAN.md` and `revision/COUNT.jsonl` |
| A18 | Word count reported | `wc -w dist/draft-rapp-ammp-01.txt dist/draft-rapp-ammp-peer-00.txt` gives 22397 (was 24528) and 19171 |

## 7. Verification

```sh
cd <repository root>
git diff rev-01 --stat                                       # A17
git diff rev-01 --stat -- schemas fixtures draft/fixtures.toml draft/examples   # A4: empty

# 1. the gate (A5, A7)
python3 fixtures/validate.py
make -C draft
make -C draft reproducible
git status --short
cmp draft/draft-amap.xml dist/draft-rapp-ammp-01.xml

# 2. length (A3, A18)
secwords() {
  T=$1
  a=$(grep -n "^$2" "$T" | head -1 | cut -d: -f1)
  b=$(grep -n "^$3" "$T" | head -1 | cut -d: -f1)
  awk -v a="$a" -v b="$b" 'NR>=a && NR<b' "$T" \
   | grep -v '^Rapp & Adams .*\[Page [0-9]*\]$' | grep -v '^Internet-Draft  ' \
   | grep -v '^ *+[=+-]*+ *$' | tr '|' ' ' | wc -w
}
git show main:dist/draft-rapp-ammp-00.txt > <scratch>/ammp-00.txt
secwords <scratch>/ammp-00.txt '5\.  Outbound: Submit Request' '10\.  The Peer Directory'   # 4264
secwords dist/draft-rapp-ammp-01.txt '5\.  Outbound: Submit Request' '10\.  Versioning'     # <= 2132 (2103)
wc -w dist/draft-rapp-ammp-01.txt dist/draft-rapp-ammp-peer-00.txt                         # 22397, 19171

# 3. normative diff (A10, A12)
python3 draft/tools/normdiff.py rev-01

# 4. companion and structure (A8)
git diff rev-01 -- draft/peer dist/draft-rapp-ammp-peer-00.txt dist/draft-rapp-ammp-peer-00.xml
grep -c '<section' draft/draft-amap.xml                      # 68

# 5. coverage (A6)
git diff rev-01 -- draft/coverage.toml | grep -c '^+class = "unclassified"'   # 0
git diff rev-01 -- draft/coverage.toml | grep -c '^+baseline'                 # 0

# 6. ledger completeness (A1)
python3 - <<'EOF'
import re, subprocess, sys
from collections import Counter
sys.path.insert(0, 'draft/tools')
import normative
old = subprocess.run(['git', 'show', 'rev-01:draft/draft-amap.xml'],
                     capture_output=True, text=True, check=True).stdout
new = open('draft/draft-amap.xml').read()
o = normative.extract(old); n = normative.extract(new)
oi = {normative.sentence_id(s) for a, s in o}
ni = {normative.sentence_id(s) for a, s in n}
rows = [l for l in open('revision/ledger.md') if l.startswith('| 08-')]
ids = set(re.findall(r'`([0-9a-f]{12})`', ''.join(rows)))
S = ('sec-5', 'sec-5-1', 'sec-6', 'sec-6-1', 'sec-7', 'sec-7-1', 'sec-7-2',
     'sec-7-3', 'sec-8', 'sec-9', 'sec-9-1')
s = [normative.sentence_id(x) for a, x in o if a in S]
print('rows:', len(rows))
print('sec-5..9 ids at base:', len(s), ', without a row:', len([i for i in s if i not in ids]))
print('removed without a row:', sorted((oi - ni) - ids))
print('added without a row:', sorted((ni - oi) - ids))
print(Counter(r.split('|')[4].strip() for r in rows))
EOF

# 7. the sentences duplicate rows point to still exist (A2)
python3 - <<'EOF'
import sys
sys.path.insert(0, 'draft/tools')
import normative
ids = {normative.sentence_id(s): a for a, s in normative.extract(open('draft/draft-amap.xml').read())}
for i in ['1984d7dfd72d', '3c4216a3c86e', 'f85e8efed467', 'b13eb185c8ea', '09e23accea7c', 'ef6332307067', 'bccfc4f93264']:
    print(i, ids.get(i, 'MISSING'))
EOF
grep -c 'max(pending, processed, results) + 1' IMPLEMENTING.md            # 1
awk '/^## 11\. /,0' IMPLEMENTING.md | grep -c HMAC                          # 1

# 8. the guide (A9)
grep -nwE 'MUST|SHOULD|SHALL|REQUIRED|RECOMMENDED|MAY|OPTIONAL|NOT' IMPLEMENTING.md   # nothing
grep -c 'Nothing here yet' IMPLEMENTING.md                                            # 8
diff <(git show rev-01:IMPLEMENTING.md | grep -E '^#{1,3} ') <(grep -E '^#{1,3} ' IMPLEMENTING.md)   # one added line
python3 - <<'EOF'
import re, html
x = open('draft/draft-amap.xml').read()
t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x)))
g = open('IMPLEMENTING.md').read()
paras = [re.sub(r'\s+', ' ', p) for p in g.split('\n\n') if p.startswith('*Serves:*')]
names = sorted({n for p in paras for n in re.findall(r'"([^"]+)"', p)})
bad = [n for n in names if n not in t]
print(len(paras), 'Serves lines,', len(names), 'names,', len(bad), 'missing', bad)
EOF
# expected: 21 Serves lines, 33 names, 0 missing []

# 9. mechanism and names (A13, A15)
awk '/<section anchor="sec-4">/{p=1} /<section anchor="sec-11">/{p=0} p' draft/draft-amap.xml \
  | grep -c 'max(pending\|HMAC\|monoton\|128 bits\|O_NOFOLLOW'                         # 0
for n in 'Outbound: Submit Request' 'Field semantics and obligations' 'Outbound: Result' \
  'Inbound: Deliver Notice and Inbound Message' 'Inbound attachment Descriptors' \
  'The Inbound Message (body spool)' 'Task Correlation' 'Binding Record' \
  'Recipient syntax and header-injection discipline'; do
  printf '%s: ' "$n"; grep -cF "$n" draft/draft-amap.xml; done

# 10. changes entry and counts (A10, A11)
awk '/<section anchor="app-history"/,/<\/section>/' draft/draft-amap.xml | grep -c 'The message sections state what a schema cannot'
grep -n '78\b' CLAUDE.md WORKFLOWS.md draft/README.md | grep -v 'BCP 78'
grep -n '27 of the 101\|27 remain\|27-sentence' CLAUDE.md WORKFLOWS.md draft/README.md

# 11. read the rendering (A14)
sed -n '/^5\.  Outbound: Submit Request/,/^10\.  Versioning/p' dist/draft-rapp-ammp-01.txt
grep -n 'target="sec-[5-9]\(-[0-9]\)\?"' draft/draft-amap.xml
```

The verifier should also, by reading:

- Put the DESIGN section 3 question to every `demote` and `restate` row:
  would an implementation built without the old sentence, and with the new
  text and the schemas, fail to interoperate or be unsafe against the other
  side? For the 19 shape rows, check that the schema really states what the
  sentence said (finding 6).
- Read the new 7.1 against the companion's "Presentation" bullet (its
  "one prohibition and two additions") and its "Sender Exposure" section
  ("the split between Runtime assertions and sender claims").
- Read the new 5.1 against `sec-11-7` and the new 7.2 against `sec-11-9`
  and `sec-11-10`, and confirm none of them now contradicts it.

## 8. Deviations

### 8.1 `req_id`: never reused, not monotonic (row 08-4)

The -00 sentence carries three things: monotonic per Namespace, never
reused, and a formula. The formula is the mechanism DESIGN section 3 names
("formulas for deriving an identifier where only uniqueness matters"). What
a counterpart needs is that a `req_id` never names two requests: the Result
file, the Runtime's message identifier and provider deduplication all key
on it. Nothing in the draft orders requests by `req_id`, and nothing on the
Runtime side may depend on the order (`sec-4-2` forbids relying on
`processed/` as state). So the plan proposes non-reuse alone, which is what
step 07 wrote into `sec-4-2` and the operator merged.

The alternative is to keep "monotonic": the sentence becomes "`req_id` is
monotonic per Namespace and MUST NOT be reused for the life of the
Namespace's `outbound/` tree." (id `76271ee72e42`; 2108 words in total,
measured). Then: the row becomes `restate` with that text; its coverage entry
in 4.4 changes id and text (same class and note, without "and \"monotonic\""
in the note); the alternative texts in 4.3 and 4.5 apply; 4.7 is skipped;
A13's grep drops `monoton`.

The schema's `req_id` description says "monotonic per namespace". Under the
proposed answer the description says more than the draft. CLAUDE.md says
the two must agree and a disagreement is a finding to report, and this step
may not change a schema. 4.7 records it as known-open. Step 11 changes
schema descriptions and nothing else; the operator may want to add this
description to its brief.

### 8.2 Shape restatements leave the prose (19 rows)

The brief says "The schemas are the shapes; the prose states only what a
schema cannot." A "(REQUIRED)" or "(OPTIONAL)" in a field bullet restates
the schema's `required` list, so each is `demote` with the appendix as the
place the property is stated. The appendices are normative (each section
says "The normative shape is ..."). Two kinds of text that look like shape
are kept because the schema cannot say them: what a value means (`accepted`,
`recipients`, `message.id`, `attestation`), and relations between a value
and something outside the document (the digest describes the blob; the
Sidecar directory is absent when the array is empty).

`sec-10-2`'s table also restates the required members. It is step 09's, and
whether it stays is step 09's question; nothing in sections 5 to 9 depends
on it.

### 8.3 The tolerance rules live only in `sec-10-1` (rows 08-17, 08-33, 08-45, 08-48, 08-54)

Five sentences repeated, per artifact, the open-envelope and advisory-value
rules that `sec-10-1` states for all Runtime-authored documents
(`3c4216a3c86e`, `f85e8efed467`). They become keyword-free pointers ("it is
open", "open, advisory vocabularies"). `b13eb185c8ea` stays in the drop
rule, because the drop rule needs its one carve-out stated where it is
defined. Step 09's brief says Versioning and Conformance should not
restate obligations from earlier sections; after this step these two are
not restatements but the only statement, and step 09 must keep them.

### 8.4 The `reason_code` SHOULD stays (row 08-23)

No counterpart needs a `reason_code` on every Result: a Connector already
tolerates its absence, and `outcome` is the only verdict. By the interop
test it could be demoted. The plan keeps it because it costs 11 words, it
is what makes `reason_code` useful across Runtimes, and the companion
leans on the same member (`reason_code` SHOULD be `peer_routed`). If the
editor demotes it, the sentence and its coverage entry go and the section
is 11 words shorter; there is no mechanism to move.

### 8.5 Eight unchanged baseline sentences are classified

The brief does not ask for it. The step reads every sentence in these
sections anyway, and CLAUDE.md calls working the baseline down real
progress. The classes are in 4.4's script. The other choice is to leave
them `unclassified`; the unclassified count is then 35, not 27, and 4.6's
numbers change to match.

### 8.6 Edits outside sections 5 to 9

One xref in `sec-10-2` (4.2), so that it does not point at a sentence that
left 9.1. The sentence id does not change. Nothing else outside the
sections changes except the changes entry.

### 8.7 The illustrative examples stay

The four `draft/examples/*.json` figures are about 240 of the 2103 words,
and Appendix G shows fixtures of the same four shapes. Dropping them from
the body would leave a margin of about 270 words, but a reader of section 5
or 7 would lose the example next to the prose. The plan keeps them; the
editor may prefer the other way in step 10.

## 9. Out of scope

- `sec-10` and `sec-11`, including `sec-10-2`'s table, the `sec-11-13`
  monotonicity sentence, and the content of `sec-11-6` to `sec-11-10` that
  sections 5 to 9 now leave to them (step 09).
- `app-h`'s lists (step 09); its compose-time item still matches 5.1.
- Any change to `schemas/` (the `req_id` description, 8.1), to
  `draft/fixtures.toml` or to `draft/examples/`.
- The companion, including its sentences that cite these sections.
- `IMPLEMENTING.md` sections 6, 9.2, 9.3 and 10 (other steps), and the
  informative reference to the guide (step 10).
- Consolidating the changes entries (step 10).
- The site (`site/`), which describes the posted -00.

## Orchestrator additions

Added after the first verification round (approved by the orchestrator), so
that the draft does not contradict the proposed `req_id` answer (8.1), as
step 07 did with `sec-10-3`:

1. **`sec-11-13`.** The lead-in becomes "Deletion interacts with `req_id`
   non-reuse.", and the sentence "... removes exactly the state from which
   the next `req_id` is derived, and MUST preserve monotonicity by other
   durable means." (`4c0bb09ad78a`) becomes "... removes state from which a
   simple implementation derives the next `req_id`, and MUST NOT thereby
   reuse a `req_id` (`sec-5-1`)." (`3169c3737445`). Ledger row 08-71
   (`restate`). `sec-11` is outside `check_coverage.py`'s scope, so no
   coverage entry is added and the counts do not change.
2. **`sec-11-4`.** The list of atomicity guarantees names "the non-reuse of
   `req_id`" instead of "the derivation of `req_id` from the maximum of the
   pending, processed, and result sets". The sentence carries no BCP 14
   keyword, so it has no ledger row.
3. **The changes entry** (4.3) adds: "`sec-11-13` and `sec-11-4` now say the
   same; the description of `req_id` in the schema of Appendix A is
   corrected separately."
4. **`CLAUDE.md`'s known-open bullet** (4.7) says the schema fix is proposed
   for step 11.

After these, "monoton" occurs in the core only in the Appendix A schema
block (the synced `req_id` description, left alone) and in the changes
entry; `max(pending` occurs nowhere in either draft. normdiff against
`rev-01` reports `9 added, 37 removed, 18 changed`; sections 5 to 9 still
measure 2103 words.

## Operator answers (2026-12-16)

The editor reviewed PR #60 and decided these; implement them as a second
commit on the same branch. Take the wording as given (minor rewrapping only).

1. **`req_id`: keep "never reused"** (the plan's proposed answer, as
   implemented). Nothing to change in the draft. The schema description is
   fixed in step 11 (the operator adds that to step 11's brief separately).
2. **CR/LF/NUL scope.** In sec-6 ("Field semantics and obligations" of the
   Submit Request), replace the two sentences beginning "A Runtime MUST NOT
   allow any Agent-authored string, including body_text ..." with:

   > A Runtime MUST NOT allow any Agent-authored string to introduce a header
   > boundary in the composed message. It MUST reject or strip CR, LF, and NUL
   > in each Agent-authored string it composes into a header field, even where
   > schema validation was bypassed upstream, and MUST place `body_text` only
   > after the header section it has itself terminated.

   In sec-11-7, scope the matching sentence the same way: "Any Agent-authored
   string that is composed into a header field can attempt to introduce a
   header boundary with CR, LF, or NUL. ... a Runtime MUST also reject or
   strip those characters at composition time ...", keeping the rest of the
   paragraph. Each changed normative sentence gets a ledger row (`restate`;
   continue the 08- numbering) and, where in coverage scope, a coverage entry
   with a real class.
3. **Timestamp format.** Add one definitional sentence, with no BCP 14
   keyword, to "Conventions and Terminology" (sec-2), after the paragraph on
   JSON texts:

   > Every timestamp member (`ts`, `provisioned_ts`) is a date-time as defined
   > in RFC 3339, Section 5.6.

   with an xref to a new normative reference RFC3339 (Klyne, G. and C. Newman,
   "Date and Time on the Internet: Timestamps", RFC 3339, July 2002), written
   like the existing RFC references. Add a ledger row with outcome `add` (a
   definition, not a requirement). No schema change.
4. **Attestation `form`.** In sec-6, the sentence "`attestation` is the
   identity stamp the Runtime applied; a Connector surfaces it and does not
   verify it." becomes:

   > `attestation` is the identity stamp the Runtime applied: a `self-stamp`
   > cannot be verified by a stranger, a `verifiable` one can. A Connector
   > surfaces it and does not verify it.

   If that sentence is normative-scoped, give it its ledger row and coverage.
5. **`reason_code` SHOULD: keep** (row 08-23 unchanged).
6. **The illustrative examples: unchanged in this step** (step 10 handles them).
7. **MIME edges: leave as implemented** (dropping "text" resolved a
   contradiction with "inline images ... count").

Update the changes-appendix entry if needed so it stays accurate (for
example, the timestamp definition and the header-field scoping are new in
the -01). Acceptance: sections 5 to 9 stay at most 2132 words by the plan's
measure (if they would not, stop and report rather than cut); the gate
passes; every changed normative sentence has a ledger row; normdiff against
origin/rev-01 is consistent with the ledger.
