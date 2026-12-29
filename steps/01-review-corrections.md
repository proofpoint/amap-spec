# Step 01: Review corrections: contradictions and errors

Merge: operator. The step can be done as briefed, and no row of the Decisions
table has to change. No `.claude/`, `STEP-LOOP.md`, `.github/`, `spec/` or
`CLAUDE.md` edit is needed from the implementer; the four `CLAUDE.md` lines whose
counts go stale are listed in section 3 for the orchestrator.

**Convention not fully kept.** "No existing test edited unless the brief names
it": one valid fixture changes one member (Q5), and two signed cases change
their `description` only. Both follow from D10 and D6 (section 8).

## Questions for the operator

The plan is written for the recommended option of each.

**Q1. How D6 and D10(1) fit together.** D6 says that after an uncertain
hand-off the Result is `possibly_sent` and the message is not handed over
again. D10(1) says that after a restart in the middle of a hand-off a Runtime
may send the same message again. A restart leaves an uncertain hand-off, so read
alone they conflict.
- A (recommended): D10(1) is the one exception. A Runtime that restarts may hand
  the same message over again before it writes the Result; in every other
  uncertain case (a timeout, a lost connection) it does not repeat the hand-off.
  Holds for both lanes. Honours both rows as written. Cost: the "at least once"
  option of `IMPLEMENTING.md` section 7.4 no longer covers repeated retries.
- B: any hand-off may be repeated until `possibly_sent` is written. Closest to
  today's `IMPLEMENTING.md`, but contradicts D6.
- C: no exception; after a restart always `possibly_sent`. Contradicts D10(1).

Confidence: high. Reversal: one paragraph of core `sec-6-1`, one of
`sec-peer-replay`, `IMPLEMENTING.md` 7.4, and two coverage entries and ledger rows.

**Q2. What replaces the companion's "Resending" permission.** D6 removes it.
Without more, a Runtime using the restart exception could sign the same `id`
again with a fresh `ts`, and the receiver places it twice once the first record
is pruned (`seq-resign-after-retention` shows this).
- A (recommended): one new sentence, "A Runtime MUST NOT sign a second statement
  for the same `id`." It replaces three removed normative sentences, and makes
  "the same message" in D10(1) exact on this lane.
- B: say the same without a keyword. One fewer requirement, but the only party
  that can see the harm is the other Runtime, so the interop test is met.
- C: delete and add nothing. Leaves the double placement open.

Confidence: high. Reversal: one sentence, one coverage entry, one ledger row.

**Q3. The roster and the deployment (M45): which of the two texts changes.**
- A (recommended): "The Fleet Roster" changes. The MUST binds a Connector that
  points its Agent at the roster; a deployment's telling the Agent the same is
  "the deployment's part", without a keyword. This is how the same section
  already treats exposing the file (the -01's ledger row 10-3), and a deployment
  is not a conformance class. Cost: an Agent pointed at the roster by its
  deployment alone has no normative guarantee of being told what it means. The
  wording being replaced was chosen deliberately on 2026-09-24 so that the duty
  fell on whatever points the Agent at the file.
- B: the changes list says that one requirement on the deployment remains. Keeps
  the guarantee on paper, but nobody can claim or test it.

Confidence: high. Reversal: one bullet of `sec-roster`, one changes entry, one
coverage entry.

**Q4. Binding a reply to its recipient at submission.** Once the text says a
reply needs no declared edge at submission (B09), a Runtime that checks only the
submitting Agent would let B use A's message to write to C. "At submission" says
"the same binding" as the receiver's, but then names only the submitting Agent.
- A (recommended): add "and the request's recipient is its remote Agent". The
  receiver already binds both; this makes "the same" true.
- B: leave it and file an issue. The B09 correction then opens a path to an Agent
  no edge allows.

Confidence: high. Reversal: one clause. Step 03's one-recipient rule fits it.

**Q5. A valid fixture that contradicts D10(2).**
`valid/result-attachments-rejected-malformed.json` is `rejected` with
`"recipients": []`, while D10 defines `recipients` on a rejected Result as the
addresses the request named, and a request always names one.
- A (recommended): change it to `["owner@example.com"]`, the recipient of the
  request with the same `req_id` (`valid/request-attachments.json`). It still
  passes, and still shows what it was for.
- B: remove the member (it is optional).
- C: leave it, and ship a valid example that contradicts the text.

Confidence: high. Reversal: one line.

## Operator answers (2026-12-28)

The operator answered "go with the recommendations": option A on each of Q1
to Q5.

- Q1: A. A restart is the one exception to D6, on both lanes.
- Q2: A. One new sentence: a Runtime MUST NOT sign a second statement for the
  same `id`.
- Q3: A. "The Fleet Roster" changes; the MUST binds a Connector.
- Q4: A. At submission a reply's recipient is the record's remote Agent.
- Q5: A. `valid/result-attachments-rejected-malformed.json` lists
  `owner@example.com` in `recipients`.

The DMARC wording stays unverified against its RFC: no network check was
approved. The `CLAUDE.md` lines are the orchestrator's, with the operator's
approval, and are not part of the implementer's work.

## Orchestrator additions

After verify round 2:

- The "Running it" sentence of the core's "Conformance Suite" appendix (C10) names
  all three sets that `fixtures/validate.py` runs after the fixtures: the signed
  cases, the MIME cases and the RFC 8032 vectors. A failure in any of them makes it
  exit 1. The sentence has no BCP 14 keyword, so it needs no ledger row and no
  coverage class.

## 1. Outcome

The core and the companion agree with themselves and each other on every point
of the brief. After an uncertain hand-off there is one rule for both lanes, with
one exception, a restart. The Result's `recipients` is defined by outcome, and a
partial acceptance is `accepted`. The Result schema bounds `req_id` in length and
characters; the peer-statement schema spells DEL as an escape.
`check_render.py` checks the stated suite total. Suite: 136 fixtures (48 valid,
88 invalid) and 138 signed cases.

## 2. Findings

Everything in section 4 was applied to a copy of `HEAD` in a scratch directory
(since deleted) and run. Every "Replace" text occurs exactly once in its file.

1. **Baseline.** 133 fixtures (47 valid, 86 invalid), 137 signed cases, core
   20,516 and companion 20,376 words. The brief's 133 is today's total; this
   step's three fixtures make it 136.
2. **Prototype result.** `fixtures/validate.py`: `136 fixtures checked, 0
   unexpected.` and `138 signed peer cases and 10 MIME cases checked, RFC 8032
   vectors ok, 0 unexpected.` `make -C draft` passes; coverage in scope is core
   101 (25 fixture, 3 informative, 73 operational) and companion 158 (63, 6, 89),
   0 unclassified in both. `make -C draft reproducible`, `build_site.py --check`
   pass; `test_validator.mjs` prints 136 twice and `AGREE`. Core 20,771 words
   (cap 24,000), companion 20,483.
3. **Reasons unchanged.** Comparing the error lists of every `invalid/` fixture
   before and after, only four differ, each only in the path of the
   `content_ref` post-check (`$.attachments` to `$.message.attachments`):
   `notice-attachment-content-ref-trailing-newline`,
   `notice-attachment-ref-index-mismatch`, `notice-attachment-traversal-ref`,
   `peer-attachment-ref-index-mismatch`. That is N04 itself.
4. **Signed cases.** With `description` removed, no existing case differs and one
   is added. Ids come from a counter (`nid()`), so the new case goes at the very
   end of `build()`; anywhere else it changes the id of every later case.
5. **DEL.** `schemas/peer-statement.schema.json` holds the literal byte 0x7F in
   `subject`'s pattern, invisible in most editors: change it with a script, not by
   retyping the line. Both spellings parse to the same schema (compared).
   `site/assets/validator-schemas.js` and its copy in `docs/` still hold literal
   DELs afterwards, since `JSON.stringify` does not escape it. They are generated
   and correct; leave them.
6. **No signed case had a subject ending in DEL**, so one is new.
7. **Two validators print the diagnostic**: `fixtures/validate.py` and
   `site/assets/validator.js`. `test_validator.mjs` compares verdicts, not
   messages, so it will not catch a change to one alone.
8. **Check 8 is already right in the reference receiver**: `check_cases.py` has no
   `asserted_by` test at 5(b), and `mail-exposure-signer` and
   `mail-exposure-signer-not-runtime` expect `exposure_signer`. M22 is prose only.
9. **M34 agrees with the suite**: `refuse-reply-to-mail-id` refuses a reply key
   that is a mail notice id. The figure `peer-exposure-true.json` shows a
   `derived_from`, which stays valid: the member remains, for a derivation the
   Runtime observed itself.
10. **Coverage reads a sentence through the end of its `<t>` or full stop**, and an
    xref contributes no text ("()"). Rewrapping a line does not change an id;
    changing a word does.
11. **Not checked.** RFC 9989 could not be read (no network). The new DMARC wording
    relies on what DMARC has always done, alignment of the From domain with an
    authenticated identifier, and names no mechanism besides DKIM so that no new
    reference is needed.

## 3. Files

| File | Change |
|---|---|
| `draft/draft-amap.xml` | C1 to C13; the result schema block by sync |
| `draft/peer/draft-ammp-peer.xml` | P1 to P14; the peer-statement schema block by sync |
| `draft/coverage.toml`, `draft/peer/coverage.toml` | section 4.3 |
| `schemas/result.schema.json`, `schemas/peer-statement.schema.json` | X1, X2 |
| `fixtures/valid/result-attachments-rejected-malformed.json` | X3 (Q5) |
| `fixtures/valid/result-reqid-max-length.json`, `fixtures/invalid/result-reqid-too-long.json`, `fixtures/invalid/result-traversal-reqid.json` | new, 4.4 |
| `fixtures/validate.py`, `site/assets/validator.js` | the diagnostic's path (V1, V2, V3) |
| `fixtures/peer-signed/make_cases.py` | one new case, two descriptions (4.5) |
| `fixtures/peer-signed/cases/` | regenerated: 1 new file, 2 descriptions |
| `draft/tools/check_render.py` | the suite total (4.6), and check 2 in the docstring |
| `IMPLEMENTING.md` | I1 to I3, section 7.4 |
| `revision/ledger.md` | the rows in 4.7 |
| `README.md`, `CONTRIBUTING.md` | R1 to R3, counts |
| `site/src/implementers.html` | S1 to S3 |
| `dist/`, `docs/`, `site/assets/validator-schemas.js` | regenerated, never by hand |

`CONFORMANCE.md`, `WORKFLOWS.md` and `draft/README.md` were read; they state none
of the changed rules or counts.

**For the orchestrator, `CLAUDE.md`** (not the implementer): line 63
`**133 fixtures**` to `**136 fixtures**`; line 64 to
`**136 fixtures (48 valid, 88 invalid), 0 unexpected**, then **138 signed peer cases ...`;
line 155 `133` to `136`; line 157 `137` to `138`.

**Order of work.** Edit sources, schemas and fixtures; then
`python3 fixtures/peer-signed/make_cases.py` (prints `wrote 138 cases and 10 MIME
cases`); `make -C draft sync`; coverage; `make -C draft`;
`node site/tools/gen_validator_schemas.mjs`; `python3 site/build_site.py`.

## 4. Interfaces

### 4.1 Exact replacements

Apply each to the named file. JSON schema blocks inside the drafts are left to
`make -C draft sync`.

**C1** `draft/draft-amap.xml`. Replace:

```xml
            <t><strong>One writer and one drainer.</strong> Several writers or drainers
on one namespace, parallel processing, failover and redundant storage
locations are out of scope: the safety argument rests on a single writer and a
single drainer per namespace (<xref target="sec-4-1"/>). High availability
belongs inside the runtime, not at this boundary.</t>
```

with:

```xml
            <t><strong>One writer and one drainer.</strong> Each namespace's
<tt>outbound/</tt> has one connector that writes it and one runtime that drains
it, and the safety argument rests on both (<xref target="sec-4-1"/>). Several
of either on one namespace, parallel processing, failover and redundant storage
locations are out of scope: high availability belongs inside the runtime, not
at this boundary. Several components of a runtime may still write under
<tt>inbound/</tt>, as the tree rules allow (<xref target="sec-4-1"/>).</t>
```

**C2** `draft/draft-amap.xml`. Replace:

```xml
(<xref target="sec-5-2"/>) is covered by a DKIM signature, and DKIM
<xref target="RFC6376"/> and DMARC <xref target="RFC9989"/> prove only the
signing domain: a recipient learns which domain released the message, not
which Agent wrote it or for whom.
```

with:

```xml
(<xref target="sec-5-2"/>) is covered by a DKIM signature. DKIM
<xref target="RFC6376"/> shows which domain signed a message, and DMARC
<xref target="RFC9989"/> whether the domain in its From field is aligned with
one that DKIM or another check authenticated: a recipient learns which domain
released the message, not which Agent wrote it or for whom.
```

**C3** `draft/draft-amap.xml`. Replace:

```xml
with a single writer and a single drainer (<xref target="sec-4-1"/>); a
```

with:

```xml
with a single writer and a single drainer of its <tt>outbound/</tt>
(<xref target="sec-4-1"/>); a
```

**C4** `draft/draft-amap.xml`. Replace:

```xml
<tt>recipients</tt> and the <tt>message_id</tt> the Runtime used, by which a
person can find out what happened.</t>
```

with:

```xml
<tt>recipients</tt> and the <tt>message_id</tt> the Runtime used, by which a
person can find out what happened.</t>
            <t>A Runtime that restarts in the middle of a hand-off MAY instead
hand the same message, with the same recipients and <tt>message_id</tt>, to the
provider again before it writes the Result; if it does not, it reports
<tt>possibly_sent</tt>. Either way the request gets exactly one Result. In no
other case does a Runtime repeat a hand-off whose outcome it cannot
establish.</t>
```

**C5** `draft/draft-amap.xml`. Replace:

```xml
            <t><tt>recipients</tt> is the set the Runtime transmitted to, and
<tt>message_id</tt> the <xref target="RFC5322"/> message identifier it
assigned. <tt>stamp</tt> reports
```

with:

```xml
            <t><tt>recipients</tt> is defined by the outcome. For
<tt>accepted</tt>, it lists the addresses the provider accepted the message
for; for <tt>possibly_sent</tt>, those that may receive it; and for
<tt>queued_for_human</tt> or <tt>rejected</tt>, those the request named, none of
which was sent anything. When the provider accepts the message for some of its
recipients and refuses the others, the Result MUST be <tt>accepted</tt>, with
<tt>recipients</tt> present and listing only the accepted addresses.</t>
          </li>
          <li>
            <t><tt>message_id</tt> is the <xref target="RFC5322"/> message
identifier the Runtime assigned. <tt>stamp</tt> reports
```

**C6** `draft/draft-amap.xml`. Replace:

```xml
digest mismatch, a missing or extra Sidecar, a duplicate index — fails the
```

with:

```xml
digest mismatch, or a missing or extra Sidecar — fails the
```

**C7** `draft/draft-amap.xml`. Replace:

```xml
non-reuse of <tt>req_id</tt> all assume a single writer and a single drainer
per Namespace, and none of them provides mutual exclusion
```

with:

```xml
non-reuse of <tt>req_id</tt> all assume a single writer and a single drainer
of each <tt>outbound/</tt>, and none of them provides mutual exclusion
```

**C8** `draft/draft-amap.xml`. Replace:

```xml
$.attachments[0].content_ref: 'OTHER-NOTICE.attachments/7' !=
```

with:

```xml
$.message.attachments[0].content_ref: 'OTHER-NOTICE.attachments/7' !=
```

**C9** `draft/draft-amap.xml`. Replace:

```xml
<strong>68 fixtures — 25 valid and 43 invalid</strong>; the fixtures of the
companion document <xref target="AMMP-PEER"/> make up the rest of the 132.</t>
```

with:

```xml
<strong>71 fixtures — 26 valid and 45 invalid</strong>; the fixtures of the
companion document <xref target="AMMP-PEER"/> make up the rest of the 136.</t>
```

**C10** `draft/draft-amap.xml` (reworded after verify round 2; see "Orchestrator
additions"). Replace:

```xml
no arguments and needs no counterpart, network, or dependency. It exits 0 if
and only if every fixture under <tt>valid/</tt> passes and every fixture under
<tt>invalid/</tt> fails: <strong>the fixtures are the other side.</strong></t>
```

with:

```xml
no arguments and needs no counterpart, network, or dependency. It exits 0 if
and only if every fixture under <tt>valid/</tt> passes, every fixture under
<tt>invalid/</tt> fails, and the signed cases, MIME cases and RFC 8032 vectors
of <xref target="AMMP-PEER"/>, which it runs after them, all give their expected
results: <strong>the fixtures are the other side.</strong></t>
```

**C11** `draft/draft-amap.xml`. Replace:

```xml
          <t>Single writer and single drainer per Namespace.</t>
```

with:

```xml
          <t>Single writer and single drainer of each <tt>outbound/</tt>.</t>
```

**C12** `draft/draft-amap.xml`. Replace:

```xml
expired Internet-Draft; RFC 8792 is informative.</t>
        </li>
```

with:

```xml
expired Internet-Draft; RFC 8792 is informative.</t>
        </li>
        <li>
          <t><strong>Corrections.</strong> <xref target="sec-6-1"/> says what a
Runtime may do when it restarts in the middle of a hand-off, defines
<tt>recipients</tt> by outcome, reports a partial acceptance as
<tt>accepted</tt>, and no longer lists a "duplicate index", which a Submit
Request has no member for. The rule of one writer and one drainer is stated for
<tt>outbound/</tt>.</t>
        </li>
```

**C13** `draft/draft-amap.xml`. Replace:

```xml
fits in 255 octets; the -00 set no limit. The schemas that carry them say
so.</t>
```

with:

```xml
fits in 255 octets; the -00 set no limit. The schemas that carry them say
so, and the Result's <tt>req_id</tt> also has the Submit Request's
character set.</t>
```

**P1** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
Because the kind and the tree share a name, the rule that a document's
<tt>kind</tt> equals the name of the tree it was read from is mechanical.</t>
```

with:

```xml
Each tree holds Notices of one <tt>kind</tt>, <tt>deliver</tt> under
<tt>inbound/notices/</tt> and <tt>peer</tt> under <tt>peer/notices/</tt>, so
checking a Notice against its tree is mechanical.</t>
```

**P2** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
document. A document whose <tt>kind</tt> does not equal the name of the tree it
was read from is dropped under the rule of <xref target="AMMP" section="7.1" relative="#sec-7-1"/>. A Connector
```

with:

```xml
document. The <tt>kind</tt> of a Notice is <tt>deliver</tt> under
<tt>inbound/notices/</tt> and <tt>peer</tt> under <tt>peer/notices/</tt>; a Notice
with any other pairing is dropped under the rule of
<xref target="AMMP" section="7.1" relative="#sec-7-1"/>. A Connector
```

**P3** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
          <t>MUST refuse to emit into <tt>peer/</tt> any document that would fail that
schema, and MUST NOT emit a <tt>peer</tt> document into <tt>inbound/</tt>
(<xref target="sec-peer-tree"/>);</t>
```

with:

```xml
          <t>MUST refuse to emit into <tt>peer/notices/</tt> any Notice that would
fail that schema, and MUST NOT emit a <tt>peer</tt> Notice into
<tt>inbound/</tt>; a peer body uses the Inbound Message schema
(<xref target="sec-peer-tree"/>);</t>
```

**P4** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
A key that resolves but whose reverse edge is not permitted (no declared edge,
or an expired window) MUST likewise produce a <tt>rejected</tt> Result
(<tt>reason_code</tt> <tt>peer_reply_window_expired</tt>, or the Runtime's own
code), and MUST NOT be re-routed. A Peer Notice MUST carry
```

with:

```xml
A reply to a message the Runtime placed for the submitting Agent, addressed to
that message's sender, needs no declared edge. A key whose reply window has
expired, or one that names a message the submitting Agent itself sent when the
edge that a follow-up needs is not declared (<xref target="sec-peer-edges"/>),
MUST likewise produce a <tt>rejected</tt> Result
(<tt>reason_code</tt> <tt>peer_reply_window_expired</tt> for the first, or the
Runtime's own code), and MUST NOT be re-routed. A Peer Notice MUST carry
```

**P5** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
a reply key resolves only if the submitting Agent is the record's local Agent.
```

with:

```xml
a reply key resolves only if the submitting Agent is the record's local Agent
and the request's recipient is its remote Agent.
```

**P6** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
It validates against the schema. (b) Every
rule of <xref target="sec-peer-stmt"/> that the schema cannot express holds.</t>
```

with:

```xml
It validates against the schema. (b) Every
rule of <xref target="sec-peer-stmt"/> that the schema cannot express holds,
except the rule for <tt>asserted_by</tt>, which is check 8.</t>
```

**P7** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
          <t><strong>Resending.</strong> A sending Runtime whose hand-off was ambiguous MAY
resend the same <tt>id</tt>, signed again with a new <tt>ts</tt>. If the first
copy arrived and is retained, the resend is dropped at check 12, and the control
notice tells the sender so; if the first copy did not arrive, the resend is
placed. A sending Runtime that resends MUST keep the same <tt>id</tt>, including
across a resend that a person approved.</t>
          <t>This permission is idempotent only within retention. Once the first
copy's record has been pruned, a resend of the same <tt>id</tt> under a fresh
<tt>ts</tt> finds no record, and is placed a second time. A deployment that
cannot accept that MUST forbid signing again in its own deployment profile, and
resend only the original bytes, which check 2 drops or freshness demotes. The
permission is kept for portability, not as a recommendation.</t>
```

with:

```xml
          <t><strong>An uncertain hand-off.</strong> The rules of
<xref target="AMMP" section="6.1" relative="#sec-6-1"/> hold for a peer message
as for any other: a sending Runtime that cannot establish whether the provider
accepted it reports <tt>possibly_sent</tt>, and does not hand it over again. A
Runtime MUST NOT sign a second statement for the same <tt>id</tt>. A message
handed over again after a restart, as that section allows, therefore carries the
statement already signed, and is never placed twice: check 2 drops the second
copy while the record is retained, and freshness demotes it after that.</t>
```

**P8** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
only where the Runtime observed the derivation itself (the sender's reply key
named a notice in its mail tree).</t>
```

with:

```xml
only where the Runtime observed the derivation itself.</t>
```

**P9** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
the case where it is least needed; and a forgeable member invites readers to
trust it. Most of its value is recovered without one: when a sender's reply key
names a notice in its <em>mail</em> tree, the Runtime knows which external
message the peer message derives from, and records that as its own observation
(<tt>derived_from</tt>, and the audit log).</t>
```

with:

```xml
the case where it is least needed; and a forgeable member invites readers to
trust it. Nor does a reply key carry lineage: one that names a mail notice does
not resolve, and the request is refused (<xref target="sec-peer-corr"/>).</t>
```

**P10** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
The
profile does not promise exactly-once delivery, and says so; a deployment that
needs it beyond the retention period has to forbid re-signing.</t>
```

with:

```xml
The
profile does not promise exactly-once delivery, and says so.</t>
```

**P11** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
          <t><strong>Conveyed, where the consumer is an Agent.</strong> Whatever points an
Agent at the roster, whether a Connector that surfaces it or a deployment that
tells the Agent where to read it, MUST convey that membership is neither
authorisation nor a prediction of acceptance, that the roster is not the
Agent's identity and its own entry is not a peer, and that an absent or stale
roster means unknown. Stating these in text the Agent receives whenever it is
pointed at the roster satisfies this; no tool is required.</t>
```

with:

```xml
          <t><strong>Conveyed, where the consumer is an Agent.</strong> A Connector
that points its Agent at the roster MUST convey that membership is neither
authorisation nor a prediction of acceptance, that the roster is not the
Agent's identity and its own entry is not a peer, and that an absent or stale
roster means unknown. Stating these in text the Agent receives whenever it is
pointed at the roster satisfies this; no tool is required. Where the deployment
itself tells the Agent where to read the roster, telling it the same is the
deployment's part, and not an obligation of a conformance class.</t>
```

**P12** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
<tt>message.from</tt>; two bullets titled "Written whole and atomically" are
titled for the ordering rule they state; and the summaries of
```

with:

```xml
<tt>message.from</tt>; the two bullets draft-rapp-ammp-00 titled "Written whole
and atomically" are "Adopted before published" (<xref target="sec-directory"/>)
and "Adopted before listed" (<xref target="sec-roster"/>), after the rule each
states; and the summaries of
```

**P13** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
<tt>cases/</tt>: 137 sequences
```

with:

```xml
<tt>cases/</tt>: 138 sequences
```

**P14** `draft/peer/draft-ammp-peer.xml` (the clause on the recipient of a reply
added after verify round 2). Replace:

```xml
where they had asked for the member
on every reply.</t>
        </li>
```

with:

```xml
where they had asked for the member
on every reply.</t>
        </li>
        <li>
          <t><strong>Contradictions removed.</strong> A sending Runtime no longer
may resend an <tt>id</tt> under a new signature: the rule of
<xref target="AMMP" section="6.1" relative="#sec-6-1"/> for an uncertain hand-off
holds on the peer lane too (<xref target="sec-peer-replay"/>). A Notice's
<tt>kind</tt> is checked against its tree by the pairing the schemas state, not
by the tree's name (<xref target="sec-peer-origin"/>), and the duty to refuse an
invalid document covers Notices, not peer bodies. A reply within its window needs
no declared edge at submission, as at reception
(<xref target="sec-peer-corr"/>), and there too its recipient must be the other
Agent of the message it answers (<xref target="sec-peer-edges"/>). A reply key that names a mail notice is no
longer given as a source of <tt>derived_from</tt>, since it is refused
(<xref target="sec-peer-exposure"/>). The <tt>asserted_by</tt> rule is applied at
check 8 only (<xref target="sec-peer-verify"/>).</t>
        </li>
```

**I1** `IMPLEMENTING.md`. Replace:

```text
`accepted` only once the provider has accepted the message for relay. It
does not say whether a message is sent at most once or at least once; that
is the Runtime's choice.
```

with:

```text
`accepted` only once the provider has accepted the message for relay. After
a restart in the middle of a hand-off it leaves the Runtime a choice: hand
the same message over again before writing the Result, or report
`possibly_sent`. While it runs, a Runtime does not repeat a hand-off whose
outcome it cannot establish.
```

**I2** `IMPLEMENTING.md`. Replace:

```text
3. Hand the message to the provider, and record its answer.
```

with:

```text
3. Hand the message to the provider, and record its answer, for each
   recipient. A message accepted for some recipients and refused for others
   is `accepted`, and the Result's `recipients` lists only the accepted ones.
```

**I3** `IMPLEMENTING.md`. Replace:

```text
`Message-ID`. A message can then be sent twice, but it is never lost. If the
provider never answers and the Runtime stops retrying, it writes
`possibly_sent`, as above.
```

with:

```text
`Message-ID`. A message can then be sent twice, but it is not lost to the
restart. If the outcome of that hand-off cannot be established either, the
Runtime writes `possibly_sent`, as above, and does not try again. For a peer
message between hosts, the record also holds the signed statement: the same
statement is sent again, never a new one for the same `id` (companion draft,
"The Replay Store, Windows and Recovery").
```

**S1** `site/src/implementers.html`. Replace:

```html
<code>accepted</code> means the provider accepted the message for relay, not that it was delivered.</li>
```

with:

```html
<code>accepted</code> means the provider accepted the message for relay, not that it was delivered. If the provider accepted it for only some recipients, <code>recipients</code> lists only those.</li>
```

**S2** `site/src/implementers.html`. Replace:

```html
The runtime must not hand it over again, and the result carries
```

with:

```html
The runtime must not then hand it over again, and the result carries
```

**S3** `site/src/implementers.html` (added after verify round 1). Replace:

```html
and <code>kind</code> must equal the tree name (§ Volume Layout, tree rules; companion, § Origin Class Follows the Tree).
```

with:

```html
and each tree holds notices of one <code>kind</code>: <code>deliver</code> under <code>inbound/notices/</code>, <code>peer</code> under <code>peer/notices/</code> (companion, § Origin Class Follows the Tree).
```

**V1** `fixtures/validate.py`. Replace:

```python
    if isinstance(message, dict):
        atts = message.get("attachments")  # deliver-notice shape
    else:
        atts = doc.get("attachments")  # inbound-message shape
```

with:

```python
    if isinstance(message, dict):
        atts, where = message.get("attachments"), "$.message"  # notice shape
    else:
        atts, where = doc.get("attachments"), "$"  # inbound-message shape
```

**V2** `fixtures/validate.py`. Replace:

```python
errs.append(f"$.attachments[{i}].content_ref: {got!r} != {want!r}")
```

with:

```python
errs.append(f"{where}.attachments[{i}].content_ref: {got!r} != {want!r}")
```

**R1** `README.md`. Replace:

```text
**133 fixtures**
```

with:

```text
**136 fixtures**
```

**R2** `CONTRIBUTING.md`. Replace:

```text
# 133 fixtures checked
```

with:

```text
# 136 fixtures checked
```

**R3** `CONTRIBUTING.md`. Replace:

```text
# 137 signed
```

with:

```text
# 138 signed
```

**X1** `schemas/result.schema.json`. Replace:

```json
    "req_id": { "type": "string", "minLength": 1 },
```

with:

```json
    "req_id": { "type": "string", "minLength": 1, "maxLength": 64, "pattern": "^[A-Za-z0-9_][A-Za-z0-9_.-]*(?!\\n)$" },
```

**X3** `fixtures/valid/result-attachments-rejected-malformed.json`. Replace:

```json
"recipients": [],
```

with:

```json
"recipients": ["owner@example.com"],
```

**X2** `schemas/peer-statement.schema.json`, property `subject`: in `pattern`,
replace the single byte 0x7F with the six characters `\u007f`, giving
`"^[^\u0000-\u001f\u007f]*(?!\\n)$"`.

**V3** `site/assets/validator.js`, `checkContentRefIndexBinding`: the message starts
with `(isObj(message) ? "$.message" : "$") + ".attachments["` instead of
`"$.attachments["`. The rest of the message is unchanged. The Result's own index
check keeps `$.attachments[`: a Result's array is at the top level.

### 4.2 Result, as specified after the step

| `outcome` | `recipients` |
|---|---|
| `accepted` | addresses the provider accepted; required when acceptance was partial |
| `possibly_sent` | addresses that may receive it; required by the schema already |
| `queued_for_human`, `rejected` | addresses the request named; none was sent anything |

`req_id`: 1 to 64 characters, the Submit Request's pattern. The partial-acceptance
rule stays out of the schema: whether acceptance was partial is not visible in the
document.

### 4.3 Coverage entries

Compute texts with `python3 draft/tools/check_coverage.py <xml> --emit`. If the
replacement texts are used unchanged the ids are these.

| New id | File | Class | Replaces | Note or fixtures |
|---|---|---|---|---|
| `f390b09a63e0` | core | operational | (new) | What a Runtime does after a restart is not visible in one document. Check: stop the Runtime between the hand-off and the recorded answer, restart it, and confirm exactly one Result, and that a second hand-off, if any, carries the same recipients and message_id (IMPLEMENTING.md section 7.4). |
| `85d4744d9e91` | core | operational | (new) | Which recipients the provider accepted is not visible in the Result. Check: submit a request with two recipients to a provider that refuses one, and confirm accepted with recipients listing the other. |
| `e8ecc50a0c28` | peer | operational | `6e9aa8a5b268` | What an Agent is told is the Connector's presentation behaviour, checked operationally. The duty is the Connector's, since a deployment is not a conformance class. |
| `69af489a74d5` | peer | operational | `bdf299852c10` | Submit-time Runtime behaviour. Check: with only the edge from A to B declared, a reply from B to a message placed for it is routed; one whose window has expired is rejected. |
| `aef94f8ce4e0` | peer | operational | `5dd336f1d9b7` | Sender behaviour across hand-offs. seq-resign-after-retention shows what a receiver does with a second statement for one id once the record is pruned. |
| `a3ebf0c6eb2d` | peer | operational | `8609ce08557a` | Submit-time sender behaviour. Check: a reply key for a message from A, on a request addressed to C, is rejected. |
| `f59ee70191eb` | peer | fixture | `65f0fe37761a` | `invalid/notice-kind-peer.json`, `invalid/peer-kind-deliver.json` (as before) |

Delete `6bb0a9084183` and `8559369e5d48` (their sentences are gone).

### 4.4 New fixtures

All are `contract_version "1"`, `outcome "rejected"`, and
`detail "schema validation failed"`; they differ in `req_id` only.
- `valid/result-reqid-max-length.json`: `0123456789abcdef` four times (64).
- `invalid/result-reqid-too-long.json`: the same plus `0` (65). Fails only with
  `longer than maxLength 64`.
- `invalid/result-traversal-reqid.json`: `../x`. Fails only on the pattern.

### 4.5 Signed cases (`make_cases.py`)

- New, the last thing in `build()`, after `mail-old-control-field`:
  `one("mail-statement-subject-del", ..., cand(st), pre("mail", "statement_schema"))`
  with `st = stmt(subject="Run the conformance suite\x7f")`. No Control Notice, as
  for every 5(a) failure.
- Descriptions of `seq-resend-same-id` and `seq-resign-after-retention`: they speak
  of a permitted resend and of "the profile's MAY". Reword to "a second statement
  signed for the same id, which a sending Runtime must not make". Steps and
  expected outcomes do not change; both still pin what a receiver does.

### 4.6 `check_render.py`, `check_roster`

Count every fixture on disk (both directories, any prefix). Find
`rest\s+of\s+the\s+(\d+)` in the draft's XML text. Each number found must equal that
count, else `suite total says N, disk has M fixtures`. For the core
(`drafts.CORE`) finding none is an error too, so that rewording the sentence cannot
switch the check off. The companion states no total and need not. Extend check 2 in
the module docstring by a sentence.

### 4.7 Ledger rows

Ids already run `02-1` to `21-1` for the -01's own steps, and those numbers will
recur. Use `P01-<n>`, and add to the ledger's header: "Rows `P<step>-<n>` belong to
the steps of the root `PLAN.md`." Six columns as in the existing rows; quote old
and new text with their ids.

| Id | Section | Old id | Outcome | Reason to record |
|---|---|---|---|---|
| P01-1 | `sec-6-1` | (new) | add | `f390b09a63e0`. D10(1), the exception to `6b891c4f085b`, which is unchanged. The Agent must know that one Result follows either way. Mechanism: `IMPLEMENTING.md` 7.4 |
| P01-2 | `sec-6-1` | (new) | add | `85d4744d9e91`. D10(3). Without it one Runtime reports `rejected` and the Agent sends again to an address that already has the message |
| P01-3 | companion `sec-roster` | `6e9aa8a5b268` | restate | `e8ecc50a0c28`. Q3; as row 10-3 |
| P01-4 | companion `sec-peer-corr` | `bdf299852c10` | restate | `69af489a74d5`. A reply within its window needs no edge, as `sec-peer-edges` says; the refusal stays for an expired window and for a follow-up without its edge |
| P01-5 | companion `sec-peer-replay` | `5dd336f1d9b7` | restate | `aef94f8ce4e0` and the core's `6b891c4f085b`. D6: the permission is removed |
| P01-6 | companion `sec-peer-replay` | `6bb0a9084183` | restate | Same property, stronger: one statement per `id` (`aef94f8ce4e0`) |
| P01-7 | companion `sec-peer-replay` | `8559369e5d48` | restate | Its deployment option is now the rule (`aef94f8ce4e0`) |
| P01-8 | companion `sec-peer-edges` | `8609ce08557a` | restate | `a3ebf0c6eb2d`. Q4; both participants bound, as at reception |
| P01-9 | companion `sec-peer-conformance` | `65f0fe37761a` | keep | `f59ee70191eb`. Scoped to Notices; a peer body has its own schema |
| P01-10 | companion `app-h` | `4e13c5117210` | keep | `bec7f60c56c4`. 137 to 138; outside coverage scope |

`normdiff` lists exactly these: core 2 added; companion 2 added, 4 removed, 4 changed.

## 5. Behaviour and edge cases

- **"then" in the core's rule stays.** The sentence "MUST be `possibly_sent` ... and
  the Runtime MUST NOT then hand that message to the provider again" is not touched.
  The new paragraph follows it, and its last sentence closes every case but a
  restart.
- **"The same message"** means the same recipients and `message_id`, and on the peer
  lane the same signed bytes. A repeat to recipients who already have it is possible
  after a restart; that is the choice D10 allows.
- **Partial acceptance is not a partial send by the Runtime.** The rule against
  sending part of a request on the strength of per-attachment outcomes, and the rule
  that policy covers exactly the set transmitted, are unchanged: the whole set was
  handed over and the provider refused some.
- **A provider that refuses every recipient** leaves `rejected` or a hold with nothing
  sent. The step adds no rule for it.
- **A request whose file name carries an invalid id** has no valid Result now that
  `req_id` is bounded. A Runtime could not safely build `results/<id>.json` from such
  a name before either. A request whose file name is valid but whose own `req_id` is
  not is answered under the file name's id; step 02 (B14) states that.
- **Reply, follow-up, new task.** A reply (the key names a message placed for the
  submitting Agent, sent back to its sender) needs no edge. A follow-up (the key names
  a message the submitting Agent issued) needs its edge. A key that resolves to
  neither is `unresolved_reply`. An expired key is `peer_reply_window_expired` at
  submission; at a receiver it does not resolve. That difference is existing text.
- **`derived_from` keeps its place in both schemas**; only its example goes.
- **M09**: `invalid/result-attachments-dup-index.json` stays. It pins the Result's own
  index rule, which remains.
- **N12**: only the outbound side has one writer and one drainer. Do not touch the
  MUST NOT in "Single writer, single drainer", which already names drains and
  Connector writers, or "Tree rules".
- **`IMPLEMENTING.md`** takes no uppercase BCP 14 keyword and keeps its numbering.

**Every other place that states a corrected rule** (read, and consistent after the
step unless listed in 4.1; the verifier reads them again):

| Rule | Places |
|---|---|
| Uncertain hand-off (B05, B04) | core `sec-3-5` bullets, `sec-6-1`, `sec-11-4` ("two concurrent drains can send one request twice"), `app-history`; companion `sec-peer-outcomes` ("dropped, duplicate"), `sec-peer-replay` (Retention, An uncertain hand-off), `sec-peer-control`, `sec-peer-security` (P10); `IMPLEMENTING.md` 7.4; site `implementers.html`, `glossary.html` |
| `recipients`, partial acceptance (B06) | core `sec-3-5`, `sec-5-1`, Figure `result-attachments-held.json`, `sec-10-2` table, `app-b`; every `valid/result-*` fixture |
| Kind and tree (B07) | core `sec-4-1` Tree rules, `sec-7-1`; companion `sec-peer-scope`, `sec-peer-tree` (cross-lock), `sec-peer-origin`, `sec-peer-conformance`; peer-notice schema description; site `implementers.html` |
| Reply without an edge (B09) | companion `sec-peer-corr` (Reverse edges; An unresolved reply key), `sec-peer-edges` (Permission; At submission), `sec-peer-verify` (decision list), `sec-peer-outcomes` table |
| Lineage (M34) | companion `sec-peer-exposure` (Shape; last paragraph), `sec-peer-edges` (The ledger) |
| Totals (M40) | core `app-h`; companion `app-h` (own part 65, unchanged); `README.md`, `CONTRIBUTING.md`, `CLAUDE.md` |
| Validator's scope (M41) | core `app-h`, `sec-10-3`; companion `app-h` |
| `asserted_by` (M22) | companion `sec-peer-stmt`, `sec-peer-verify` 5(b) and 8; peer-statement schema description (already names both checks) |
| Roster (M45) | companion `sec-roster`, `app-history` |
| DKIM and DMARC (N01) | core `sec-why-ietf`, `sec-6-1`, `sec-11-17` (DKIM only, correct) |
| Id length (N06) | core `sec-4-1`, `app-history`; companion `app-history` |
| One writer, one drainer (N12) | core `sec-non-goals`, `sec-3-3`, `sec-4-1`, `sec-11-4`, `app-h`; `IMPLEMENTING.md` 4, 5.2, 7.1 |

## 6. Tests

No fakes are added. "Document" means the real validator on a real file; "model" means
the suite's reference receiver, a self-check and not an implementation; "reading" means
prose no document can show, whose operational check is in the coverage note.

| # | Criterion | Proof |
|---|---|---|
| A1 | Each item is changed, and `dist/` and `docs/` regenerated | Diff against 4.1; `make -C draft`; `build_site.py --check`. Reading |
| A2 | No sentence contradicts a corrected one | The table in section 5. Reading |
| A3 | The Result's `req_id` is bounded | `valid/result-reqid-max-length`, `invalid/result-reqid-too-long`, `invalid/result-traversal-reqid`. Document |
| A4 | A subject ending in DEL keeps its result | `mail-statement-subject-del`; run also with the old schema file, where it passes too. Model |
| A5 | A wrong stated total fails | M1, M2 below, on a copy. Real tool |
| A6 | Every invalid fixture fails for its old reason | Compare `check_document` errors before and after; only the four path changes of finding 3. Document |
| A7 | (own) No signed case changes its outcome | Compare case files without `description`: 1 added, none changed. Model |
| A8 | (own) Both validators print the corrected path, matching the draft's example | Run each on `notice-attachment-ref-index-mismatch.json`; on a `message-*` document with a wrong `content_ref` the path stays `$.attachments` |
| A9 | (own) The schema's meaning is unchanged by N05 | `json.load` of the old and new peer-statement schema are equal; no 0x7F byte in `schemas/`, `draft/`, `dist/`, `fixtures/` |
| A10 | (own) Every normative change has a ledger row and a class | `normdiff` against 4.7; `check_coverage` OK in both |
| A11 | (own) Every `valid/result-*` agrees with 4.2 | Read `outcome` and `recipients` in each. Document |
| A12 | (own) Length and counts | Core at most 24,000 words; 136 and 138 in `README.md`, `CONTRIBUTING.md` and both drafts |
| A13 | The gate, the site check and the browser validator pass | Section 7 |

## 7. Verification

```
python3 fixtures/validate.py && make -C draft
make -C draft reproducible
make -C draft normdiff BASE=rev-01
python3 site/build_site.py --check
node site/tools/test_validator.mjs
git diff --exit-code -- dist docs        # after rebuilding a committed tree
wc -w dist/draft-rapp-ammp-01.txt
grep -rlP '\x7f' schemas draft dist fixtures     # prints nothing
grep -nE 'resend|sign(ed)? again|share a name|duplicate index' draft/draft-amap.xml draft/peer/draft-ammp-peer.xml
```

The last prints only the changes lists (`duplicate index` in the core; the companion's
"may resend"). Also rerun `make_cases.py`, `gen_validator_schemas.mjs` and
`build_site.py` and confirm that the tree does not change.

Mutations, each on a whole copy of the repository (the tools locate files from their
own path). M1 to M4 and M6 were tried on the prototype and fail as stated:

| # | Mutation | Must fail |
|---|---|---|
| M1 | "the rest of the 136" to 135 in the core | `check_render`: `suite total says 135, disk has 136 fixtures` |
| M2 | Remove that clause from the core | `check_render`: states no total |
| M3 | Result `req_id` back to `minLength` only | both new invalid Result fixtures pass, so the gate fails |
| M4 | Delete `\u007f` from the subject pattern | `mail-statement-subject-del` is placed |
| M5 | Add a fixture without changing the total | `check_render` |
| M6 | Restore the check-5(b) `asserted_by` test in `check_cases.py` | the two `mail-exposure-signer*` cases |

## 8. Deviations

1. **136, not 133.** The brief's total is the one before its own new fixture. Two more
   are added because `PLAN.md` wants a valid and an invalid fixture for each schema
   change, and the Result's `req_id` gains a pattern as well as a length.
2. **One valid fixture edited** (Q5), and two signed cases' descriptions, which spoke
   of the permission D6 removes.
3. **Two normative sentences beyond the letter of the brief**, Q2 and Q4. Each closes
   something the brief's own correction would otherwise open.
4. **`IMPLEMENTING.md` changes, not only checked**: section 7.4 allowed repeated
   retries, which D6 rules out.
5. **The non-goal's sibling sentences** in `sec-3-3`, `sec-11-4` and `app-h` follow
   N12, so that they say `outbound/` too.

## 9. Out of scope

- An id in a document that differs from its file name, `peer/` writability, key
  ownership and expiry, id length on peer message ids: step 02.
- One recipient per peer request, and what a request without an edge gets: step 03.
- Demotion, and every "demoted" in text this step touches: step 04.
- The hold that is later released (D14), the version rules, I-JSON: step 07.
- What `accepted` means on the peer lane: step 08.
- How a Runtime observes a derivation for `derived_from`, now that the text gives no
  example: worth a note on the -02 issues; not needed for agreement.
- The entropy rule in "The Statement" is a sender's duty that check 5(b) also seems to
  take in. Not in the brief; harmless, since no receiver can test it.
- The site's "a single writer and a single drainer per namespace": shorthand, left.
