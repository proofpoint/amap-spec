# Step 04: Remove demotion: a failed peer candidate is dropped

Merge: operator. The step can be done as briefed. No row of the Decisions table, of
`revision/DESIGN.md` section 2, or of `CLAUDE.md` "Posture" has to change. No `.claude/`,
`STEP-LOOP.md`, `.github/` or `spec/` edit is needed. The fixture count changes, so three
lines of `CLAUDE.md` go stale; section 3 lists them for the orchestrator.

## Questions for the operator

The plan is written for the recommended option of each.

**Q1. A mail system's delivery-failure report sent to a peer address.** A Runtime signs a
peer message and the mail system cannot deliver it. The mail system may then send a report to
the message's return path. If that is a peer address, the report carries no statement, and D9
as written drops it. The text can leave this unsaid, say it, or make an exception.
- A (recommended): no exception, and the text says so. The report is dropped and logged like
  any other unsigned mail. One sentence without a keyword tells an operator who wants the
  reports to use a return path at a mail address. Cost: with a return path in a peer domain, a
  failed delivery is visible only in the receiver's log of dropped messages.
- B: an exception: the Runtime reads such reports and tells the sending Agent. Anyone can forge
  one, so it needs rules for matching and trusting a report. That is new mechanism, and it
  changes D9.
- C: say nothing. The outcome is that of A, but an implementer finds it by surprise.

Confidence: high. Reversal of A to C: one paragraph (P11), a clause of the changes entry. To B:
a later step of its own.

**Q2. Where a Runtime address lives.** Control Notices travel between Runtime addresses. The
draft gives them as "`runtime@<domain>` or equivalent" and does not say that the domain is one
of the Runtime's peer domains. Under D9 a Control Notice delivered for an address outside a peer
domain is mail and its header field is ignored, so it would be lost.
- A (recommended): one sentence without a keyword in "Keys": the Runtime address is in one of
  the domains configured for that Runtime. Every example already complies, and step 03's plan
  assumed it.
- B: widen the definition of a candidate to "an address in a peer domain, or a Runtime address".
  It allows a Runtime address in a mail domain, but adds a second kind of address on the peer
  lane, and departs from D9's "a message addressed to a mail address is mail".

Confidence: high. Reversal: P18, one clause of P31. No schema, fixture or normative sentence.

## 1. Outcome

A mail message delivered for an address in a peer domain is a peer candidate. It becomes a Peer
Notice, is accepted as a Control Notice, or is dropped or refused with its cause logged; it is
never handed to mail admission. A message delivered for any other address is mail, and a peer
header field on it is ignored. The Control Notice's `outcome` is `refused` or `dropped`. An id in
`In-Reply-To` is encoded with the domain of the Agent that sent the message it names. 147
fixtures (51 valid, 96 invalid), 141 signed cases and 10 MIME cases.

## 2. Findings

Everything in section 4 except the ledger was applied to a clone of `HEAD` in a scratch
directory (since deleted) and run. Every "Replace" text occurs exactly once in its file when
the edits are applied in order.

1. **Baseline.** 146 fixtures, 141 signed cases, core 21,091 words, companion 21,888.
2. **Prototype result.** The gate passes; core coverage 104 (25 fixture, 3 informative, 76
   operational), companion 163 (65, 6, 92), 0 unclassified. `make -C draft reproducible`,
   `build_site.py --check` and `test_validator.mjs` (`AGREE`) pass. Core 21,091 words,
   companion 22,569.
3. **`normdiff`**: core, no change; companion, 2 added, 2 removed, 5 changed.
4. **The cases do not name a recipient address.** A candidate in `cases/` is what the verifier
   reads, so it cannot show that a message to a mail address is mail. That rule is operational.
   The docstrings and the companion now say that every candidate in the cases was delivered for
   a peer address. Do not add a recipient to the case format: nothing in the verifier reads it.
5. **The case names say "mail".** 59 cases are called `mail-*` because that was their outcome.
   They become `drop-*`; no new name collides with one that exists. `make_cases.py` deletes the
   old files itself. An id comes from a counter, not from the case name, so no signature moves.
6. **`make -C draft` does not rewrite the JSON blocks.** Run `make -C draft sync` after the
   schema edits, or `check_render` reports that a block differs from disk.
7. **The checker already dispatches as the new text says**: control field first, then both,
   then neither. Only the value `mail` changes.
8. **A search for "demot" in the companion also reads fixture names**, so the invalid fixture is
   called `control-outcome-retired.json`.
9. **The companion's schema appendix has a sentence listing the three outcomes** (P33), which is
   outside the JSON block and is not rewritten by `sync`.
10. **Not used:** network. Nothing here depends on an outside document.

## 3. Files

| File | Change |
|---|---|
| `draft/peer/draft-ammp-peer.xml` | P1 to P34, then `make -C draft sync` for two schema blocks |
| `draft/draft-amap.xml` | C1: the suite total only |
| `schemas/peer-control.schema.json`, `schemas/peer-statement.schema.json` | J1 to J5 |
| `fixtures/valid/control-demoted-body-digest.json` | renamed `control-dropped-body-digest.json`, with `"outcome": "dropped"` |
| `fixtures/invalid/control-outcome-retired.json` | new: the old document, with `"outcome": "demoted"` |
| `fixtures/peer-signed/make_cases.py`, `check_cases.py` | 4.2 |
| `fixtures/peer-signed/cases/`, `mime/` | regenerated by `make_cases.py` |
| `fixtures/validate.py` | V1, V2: the NOT-CHECKED docstring only |
| `draft/peer/coverage.toml` | 4.3 |
| `revision/ledger.md` | 4.4 |
| `README.md`, `CONTRIBUTING.md` | D1, D2: the count |
| `site/src/` `identity`, `implementers`, `glossary`, `validator`, `changelog` | S1 to S5 |
| `site/assets/validator-schemas.js`, `dist/`, `docs/` | regenerated, never by hand |

**For the orchestrator, `CLAUDE.md`** (a step does not edit it): the row "`README.md` claims"
(146 to 147), the row "Actual gate result" (`147 fixtures (51 valid, 96 invalid)`), and
"Verified: `146 fixtures checked`" in "Running the gate" (147). The signed-case counts stay.

Read, and stating none of the changed rules: `CONFORMANCE.md`, `WORKFLOWS.md`,
`IMPLEMENTING.md`, `draft/README.md`, `draft/coverage.toml`, the other schema descriptions, the
other pages of `site/src/`, and the core apart from C1. `draft/peer/examples/` and
`fixtures.toml` have nothing to change.

**Order of work.** 4.1; the script and the edits of 4.2; `make_cases.py`; `make -C draft sync`;
coverage; ledger; `make -C draft`; `node site/tools/gen_validator_schemas.mjs`;
`python3 site/build_site.py`.

## 4. Interfaces

### 4.1 Exact replacements

Apply in this order. Each "Replace" text occurs exactly once in its file.

**C1** `draft/draft-amap.xml`. Replace:

```xml
make up the rest of the 146.</t>
```

with:

```xml
make up the rest of the 147.</t>
```

**P1** `draft/peer/draft-ammp-peer.xml` (`sec-peer-corr`, M33). Replace:

```xml
<tt>&lt;id@domain&gt;</tt>, where <tt>domain</tt> is the domain of the sender's
address (<xref target="sec-peer-verify"/>). The encoding is applied
```

with:

```xml
<tt>&lt;id@domain&gt;</tt>, where <tt>domain</tt> is the domain of the Agent that
sent the message the id names, and so belongs to the Runtime that issued the id.
In <tt>Message-ID</tt> that is the domain of <tt>from</tt>
(<xref target="sec-peer-verify"/>); in <tt>In-Reply-To</tt> and
<tt>References</tt> it is the domain of the sender of each message named, which
for a reply is not the replying Agent's. The encoding is applied
```

**P2** `draft/peer/draft-ammp-peer.xml` (`sec-peer-corr`). Replace:

```xml
the id (<xref target="sec-peer-edges"/>). The statement is not demoted to mail
either: its origin was verified, only its correlation claim failed, and
routing it as mail would be a third silent transformation.</t>
```

with:

```xml
the id (<xref target="sec-peer-edges"/>).</t>
```

**P3** `draft/peer/draft-ammp-peer.xml` (`sec-peer-xhost`). Replace:

```xml
<t>Peer traffic between hosts is mail. The sending Runtime signs it with its
```

with:

```xml
<t>Peer traffic between hosts travels as mail. The sending Runtime signs it with its
```

**P4** `draft/peer/draft-ammp-peer.xml` (`sec-peer-xhost`). Replace:

```xml
when every rule in this section holds. Otherwise it hands the message to mail
admission, drops it, or refuses it, as <xref target="sec-peer-outcomes"/>
specifies.</t>
```

with:

```xml
when every rule in this section holds. Otherwise it drops or refuses the message,
as <xref target="sec-peer-outcomes"/> specifies.</t>
        <t><strong>The address decides what is a candidate.</strong> On reception, as
on sending, the address chooses the lane (<xref target="sec-peer-addr"/>). A mail
message delivered for an address in a peer domain is a <em>peer candidate</em>,
whatever its header fields say. A Runtime MUST NOT hand a peer candidate to mail
admission, the path by which mail reaches <tt>inbound/</tt>. A message delivered
for any other address is mail. On mail, a Runtime MUST ignore an
<tt>AMMP-Peer-Statement</tt> or <tt>AMMP-Peer-Control</tt> field, even one whose
signature would verify, and MUST NOT take it as evidence of who sent the message.
The address meant here is the recipient the mail system delivers the message for,
not one that a header field shows. For a candidate that is placed, the
statement's <tt>to</tt> selects the Namespace
(<xref target="sec-peer-carriage"/>).</t>
```

**P5** `draft/peer/draft-ammp-peer.xml` (`sec-peer-carriage`). Replace:

```xml
the encoded forms (<xref target="sec-peer-corr"/>), so that mail threads
coherently and a demoted message still threads as mail.</t>
```

with:

```xml
the encoded forms (<xref target="sec-peer-corr"/>), so that mail threads
coherently.</t>
```

**P6** `draft/peer/draft-ammp-peer.xml` (`sec-peer-carriage`). Replace:

```xml
attachment count or the body digest, and so to be demoted.</t>
```

with:

```xml
attachment count or the body digest, and so to be dropped.</t>
```

**P7** `draft/peer/draft-ammp-peer.xml` (`sec-peer-verify`, M23). Replace:

```xml
          <t>The receiver applies these checks in this order. The first one that fails
decides
```

with:

```xml
          <t><strong>Which field a candidate carries is decided first.</strong> A field
carried as a marker (<xref target="sec-peer-carriage"/>) counts as present.</t>
          <ul spacing="normal">
            <li>
              <t>With an <tt>AMMP-Peer-Control</tt> field and no
<tt>AMMP-Peer-Statement</tt> field, the candidate is a Control Notice, and
<xref target="sec-peer-control"/> says what is done with it.</t>
            </li>
            <li>
              <t>With both fields, it is dropped.</t>
            </li>
            <li>
              <t>With neither, it carries no statement, and is dropped.</t>
            </li>
            <li>
              <t>With an <tt>AMMP-Peer-Statement</tt> field and no
<tt>AMMP-Peer-Control</tt> field, the checks below apply.</t>
            </li>
          </ul>
          <t>The receiver applies these checks in this order. The first one that fails
decides
```

**P8** `draft/peer/draft-ammp-peer.xml` (`sec-peer-verify`, check 1). Replace:

```xml
<tt>AMMP-Peer-Statement</tt> field; with none, the message is not a peer
candidate, and is ordinary mail. A message that also carries an
<tt>AMMP-Peer-Control</tt> field is dropped
(<xref target="sec-peer-control"/>). The field body is ASCII and is not
```

with:

```xml
<tt>AMMP-Peer-Statement</tt> field. The field body is ASCII and is not
```

**P9** `draft/peer/draft-ammp-peer.xml` (`tab-peer-outcomes`). Replace:

```xml
                <td align="left">mail, no statement</td>
                <td align="left">No <tt>AMMP-Peer-Statement</tt> field.</td>
```

with:

```xml
                <td align="left">drop: no statement</td>
                <td align="left">Neither an <tt>AMMP-Peer-Statement</tt> nor an <tt>AMMP-Peer-Control</tt> field.</td>
```

**P10** `draft/peer/draft-ammp-peer.xml` (`tab-peer-outcomes`). Replace:

```xml
                <td align="left">mail, demoted</td>
                <td align="left">A failure of check 1 (other than the both-fields drop below), 3, 4, 5, 6, 7, 8, 9, 10 or 11.</td>
```

with:

```xml
                <td align="left">drop: failed check</td>
                <td align="left">A failure of check 1, 3, 4, 5, 6, 7, 8, 9, 10 or 11.</td>
```

**P11** `draft/peer/draft-ammp-peer.xml` (`sec-peer-outcomes`). Replace:

```xml
          <t><strong>Mail, demoted.</strong> Demotion is a classification, not a delivery.
The candidate goes to ordinary mail admission and the deployment's lane policy;
where that policy gives the pair no mail lane, it is not delivered. The demoted
notice MUST NOT carry <tt>sender_exposure</tt>, the statement or the
signature, and carries the mail-admission verdict the admitting component
attached. Mail admission MUST NOT treat an invalid statement as evidence of who
sent the message.</t>
          <t><strong>Drop and refuse.</strong> A dropped or refused candidate is neither
placed nor handed to mail admission. Every outcome other than <tt>peer</tt> and
"mail, no statement" MUST be logged with its cause. A refusal is not demoted,
because the origin was verified and only an authorization or correlation claim
failed; routing it as mail would be a silent transformation
(<xref target="sec-peer-corr"/>).</t>
```

with:

```xml
          <t><strong>Drop and refuse.</strong> A dropped or refused candidate is not
placed and, like every candidate, is not handed to mail admission
(<xref target="sec-peer-xhost"/>). Every outcome other than <tt>peer</tt> MUST be
logged with its cause.</t>
          <t><strong>Unsigned mail to a peer address.</strong> Any mail system can send
a message to a peer address. One that carries neither field of this profile is
dropped, whatever it says. That includes a mail system's report that it could not deliver a peer
message: the report is unauthenticated, so it is not evidence of what happened to
that message. An operator who wants to read such reports can give the messages
its Runtime sends a return path at a mail address, outside every peer domain.</t>
```

**P12** `draft/peer/draft-ammp-peer.xml` (`sec-peer-outcomes`). Replace:

```xml
          <t>A "dropped, duplicate" notice (check 12) tells the sender that a record
```

with:

```xml
          <t>A Control Notice for a failed check (5(b) to 11) reports on one copy of a
message. Another copy, sent or replayed before or after it, may have been placed,
so the notice does not prove that the task failed. A "dropped, duplicate" notice
(check 12) tells the sender that a record
```

**P13** `draft/peer/draft-ammp-peer.xml` (`sec-peer-replay`). Replace:

```xml
least 300 and at most 86400. A message that arrives later than P is demoted,
which is visible to the sender. A longer P costs
```

with:

```xml
least 300 and at most 86400. A message that arrives later than P is dropped, and
the sending Runtime learns of it only if a Control Notice reaches it
(<xref target="sec-peer-control"/>). A longer P costs
```

**P14** `draft/peer/draft-ammp-peer.xml` (`sec-peer-replay`). Replace:

```xml
has lapsed fails freshness, so it is demoted and never placed. Duplicate
```

with:

```xml
has lapsed fails freshness, so it is dropped and never placed. Duplicate
```

**P15** `draft/peer/draft-ammp-peer.xml` (`sec-peer-replay`). Replace:

```xml
copy while the record is retained, and freshness demotes it after that.</t>
```

with:

```xml
copy while the record is retained, and check 7 drops it after that.</t>
```

**P16** `draft/peer/draft-ammp-peer.xml` (`sec-peer-replay`). Replace:

```xml
intake, and nothing is placed or demoted on a window the receiver cannot define.
```

with:

```xml
intake, and nothing is placed or dropped on a window the receiver cannot define.
```

**P17** `draft/peer/draft-ammp-peer.xml` (`sec-peer-edges`). Replace:

```xml
unresolved reply"; if permission fails, it is "refuse: no edge". Neither is
demoted.</t>
```

with:

```xml
unresolved reply"; if permission fails, it is "refuse: no edge".</t>
```

**P18** `draft/peer/draft-ammp-peer.xml` (`sec-peer-keys`, Q2). Replace:

```xml
peer Runtime's domain set, its Runtime address
(<tt>runtime@&lt;domain&gt;</tt> or equivalent), and its key set. Trust
```

with:

```xml
peer Runtime's domain set, its Runtime address
(<tt>runtime@&lt;domain&gt;</tt> or equivalent), and its key set. The Runtime
address is in one of those domains, so that a Control Notice sent to it is a peer
candidate (<xref target="sec-peer-xhost"/>). Trust
```

**P19** `draft/peer/draft-ammp-peer.xml` (`sec-peer-control`). Replace:

```xml
<tt>about</tt>, <tt>outcome</tt>, <tt>cause</tt>, and <tt>policy_code</tt>
(with cause <tt>policy</tt>).</t>
```

with:

```xml
<tt>about</tt>, <tt>outcome</tt>, <tt>cause</tt>, and <tt>policy_code</tt>
(with cause <tt>policy</tt>). <tt>outcome</tt> is <tt>refused</tt> or
<tt>dropped</tt>, as in <xref target="sec-peer-outcomes"/>, and <tt>cause</tt>
says why.</t>
```

**P20** `draft/peer/draft-ammp-peer.xml` (`sec-peer-control`). Replace:

```xml
id, is dropped. A "dropped, duplicate" report means that a record for the
message exists at the receiver, whose disposition may have been placement; it is
not proof that the task failed.</t>
```

with:

```xml
id, is dropped. A "dropped" report for a failed check or a duplicate is not proof
that the task failed, because another copy may have been placed
(<xref target="sec-peer-outcomes"/>).</t>
```

**P21** `draft/peer/draft-ammp-peer.xml` (`sec-peer-intake`). Replace:

```xml
prescribed layout. A message admitted from a shared transport that presents as a
peer or control candidate MUST be held, until it is disposed of, in a location
```

with:

```xml
prescribed layout. A peer candidate (<xref target="sec-peer-xhost"/>), a Control
Notice included, MUST be held, until it is disposed of, in a location
```

**P22** `draft/peer/draft-ammp-peer.xml` (`sec-peer-intake`). Replace:

```xml
(<xref target="sec-peer-replay"/>); or it hands it to mail admission, which, if
it delivers, places it in <tt>inbound/</tt> under a <tt>notice_id</tt> minted
there; or it drops or refuses it, logging the cause. A candidate held while peer
```

with:

```xml
(<xref target="sec-peer-replay"/>); or it drops or refuses it, logging the cause;
or it accepts it as a Control Notice (<xref target="sec-peer-control"/>). A candidate held while peer
```

**P23** `draft/peer/draft-ammp-peer.xml` (`sec-peer-exposure`). Replace:

```xml
it is taken only from the verified statement, and is removed on demotion
(<xref target="sec-peer-outcomes"/>). A Runtime
```

with:

```xml
it is taken only from the verified statement. A Runtime
```

**P24** `draft/peer/draft-ammp-peer.xml` (`sec-peer-presentation`). Replace:

```xml
exposure, signature verdict, and any demotion or refusal cause) to the per-Agent
```

with:

```xml
exposure, signature verdict, and any drop or refusal cause) to the per-Agent
```

**P25** `draft/peer/draft-ammp-peer.xml` (`sec-peer-conformance`). Replace:

```xml
location, and hashing of bytes by the verifier itself
(<xref target="sec-peer-xhost"/>); and
```

with:

```xml
location, no peer candidate handed to mail admission, peer header fields ignored
on mail, and hashing of bytes by the verifier itself
(<xref target="sec-peer-xhost"/>); and
```

**P26** `draft/peer/draft-ammp-peer.xml` (`sec-peer-security`). Replace:

```xml
domain, with no edges, while Agents may still hold addresses in it.</t>
```

with:

```xml
domain, with no edges, while Agents may still hold addresses in it. On reception,
a peer domain missing from the receiver's configuration makes a peer message
ordinary mail: its statement is ignored, so it gains no peer origin, and mail
admission judges it as it judges any other message.</t>
      <t><strong>No fallback to mail.</strong> A peer candidate that fails verification
is dropped, and never delivered as mail (<xref target="sec-peer-xhost"/>). A task
that was altered, stripped of its statement, or replayed after its record was
pruned therefore cannot reach the Agent by another path. The cost is that a
message a mail system alters or delays is lost; whoever can alter a message on
the path could also have deleted it. The receiver's log and, where one is sent,
a Control Notice are the only signs of the loss.</t>
```

**P27** `draft/peer/draft-ammp-peer.xml` (`app-h`, the roster). Replace:

```xml
              <tt>valid/control-demoted-body-digest.json</tt></td>
```

with:

```xml
              <tt>valid/control-dropped-body-digest.json</tt></td>
```

**P28** `draft/peer/draft-ammp-peer.xml` (`app-h`, the roster). Replace:

```xml
              <tt>invalid/control-outcome-cause-mismatch.json</tt></td>
            <td align="left">
              <tt>peer-control.schema.json</tt></td>
          </tr>
```

with:

```xml
              <tt>invalid/control-outcome-cause-mismatch.json</tt></td>
            <td align="left">
              <tt>peer-control.schema.json</tt></td>
          </tr>
          <tr>
            <td align="left">
              <tt>invalid/control-outcome-retired.json</tt></td>
            <td align="left">
              <tt>peer-control.schema.json</tt></td>
          </tr>
```

**P29** `draft/peer/draft-ammp-peer.xml` (`app-h`, the cases). Replace:

```xml
<tt>receiver-host-a.json</tt> MUST reach. Single-step cases
```

with:

```xml
<tt>receiver-host-a.json</tt> MUST reach. Every candidate in them was delivered for
an address in a peer domain. Single-step cases
```

**P30** `draft/peer/draft-ammp-peer.xml` (`app-h`, what a green run does not prove). Replace:

```xml
any Agent Namespace; verification placement in a component holding peer
```

with:

```xml
any Agent Namespace; no peer candidate handed to mail admission, and peer header
fields ignored on mail; verification placement in a component holding peer
```

**P31** `draft/peer/draft-ammp-peer.xml` (`app-history`, the entry "The address chooses the lane"). Replace:

```xml
question (<xref target="sec-open-questions"/>). No address is in both lists of the
Peer Directory (<xref target="sec-directory"/>).</t>
        </li>
```

with:

```xml
question (<xref target="sec-open-questions"/>). No address is in both lists of the
Peer Directory (<xref target="sec-directory"/>).</t>
        </li>
        <li>
          <t><strong>Demotion is removed.</strong> A message delivered for an address in
a peer domain is a peer candidate, and is never handed to mail admission; one
delivered for any other address is mail, and a peer header field on it is ignored
and is no evidence of who sent it (<xref target="sec-peer-xhost"/>). A candidate
that fails a check was demoted to mail, and one with neither field of this
profile was ordinary mail; each is now dropped, and its cause is logged
(<xref target="sec-peer-outcomes"/>). A mail system's report that it could not
deliver a message carries neither field, and is dropped like any other. The rules
for a demoted notice are gone. A candidate that carries only a Control Notice, or
both fields, or neither, is told apart before the checks
(<xref target="sec-peer-verify"/>). Every peer candidate is held in the intake
location, which no longer has mail admission as a way out
(<xref target="sec-peer-intake"/>). <xref target="sec-peer-conformance"/> names
both rules of <xref target="sec-peer-xhost"/>. The Control Notice's
<tt>outcome</tt> no longer has the value <tt>demoted</tt>; <tt>dropped</tt> takes
its causes, which are unchanged (<xref target="sec-peer-control"/>). <tt>v</tt>
stays 1, because no receiver reads a Control Notice of draft-rapp-ammp-00, whose
form and field name differ. A notice about a failed check does not prove that the
task failed (<xref target="sec-peer-outcomes"/>). The text no longer says that a
message later than P is always visible to its sender
(<xref target="sec-peer-replay"/>). A Runtime address is in one of its Runtime's
domains (<xref target="sec-peer-keys"/>).</t>
        </li>
        <li>
          <t><strong>The domain of an encoded id.</strong> In <tt>In-Reply-To</tt> and
<tt>References</tt>, an id is encoded with the domain of the Agent that sent the
message it names, not that of the Agent that replies
(<xref target="sec-peer-corr"/>).</t>
        </li>
```

**P32** `draft/peer/draft-ammp-peer.xml` (`app-history`, "Header field names"). Replace:

```xml
profile's fields, so a message carrying only that is ordinary mail. IANA is
```

with:

```xml
profile's fields, so a peer candidate carrying only that is dropped. IANA is
```

**J1** `schemas/peer-control.schema.json`. Replace:

```json
that it did not place (refused, dropped, or demoted).
```

with:

```json
that it did not place (refused or dropped).
```

**J2** `schemas/peer-control.schema.json`. Replace:

```json
        "refused",
        "dropped",
        "demoted"
      ]
```

with:

```json
        "refused",
        "dropped"
      ]
```

**J3** `schemas/peer-control.schema.json`. Replace:

```json
              "duplicate",
              "misrouted"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "outcome": {
            "const": "demoted"
          }
        },
        "required": [
          "outcome"
        ]
      },
      "then": {
        "properties": {
          "cause": {
            "enum": [
              "statement_value",
```

with:

```json
              "duplicate",
              "misrouted",
              "statement_value",
```

**J4** `schemas/peer-statement.schema.json`. Replace:

```json
and the message is demoted to mail (sections
```

with:

```json
and the message is dropped (sections
```

**J5** `schemas/peer-statement.schema.json` (`in_reply_to`, M33). Replace:

```json
bare, minted by the other runtime under the same pattern. Absent
```

with:

```json
bare, minted under the same pattern by the runtime that sent that message. Absent
```

**V1** `fixtures/validate.py` (docstring). Replace:

```python
    - intake isolation: shared-transport peer candidates are held in a
      location that is neither `inbound/` nor `peer/`, unreachable from any
      agent namespace, until the verifier places them exactly once.
```

with:

```python
    - lane on reception: a mail message delivered for an address in a peer
      domain is a peer candidate, whatever its header fields say, and is never
      handed to mail admission; one delivered for any other address is mail,
      and an AMMP-Peer-* field on it is ignored. The address is the recipient
      the mail system delivers for, which the signed cases do not model: every
      candidate in them is for a peer address.
    - intake isolation: peer candidates are held in a location that is neither
      `inbound/` nor `peer/`, unreachable from any agent namespace, until the
      verifier disposes of each exactly once.
```

**V2** `fixtures/validate.py` (docstring). Replace:

```python
      `rejected` (closed envelope); cross-host it is taken only from the
      verified statement and stripped on downgrade.
```

with:

```python
      `rejected` (closed envelope); cross-host it is taken only from the
      verified statement.
```

**D1** `README.md`. Replace:

```
Conformance gate: **146 fixtures**
```

with:

```
Conformance gate: **147 fixtures**
```

**D2** `CONTRIBUTING.md`. Replace:

```
# 146 fixtures checked, 0 unexpected.
```

with:

```
# 147 fixtures checked, 0 unexpected.
```

**S1** `site/src/identity.html`. Replace:

```html
A message that fails verification is treated as ordinary mail (companion, § Peer Traffic Between Hosts).</li>
```

with:

```html
A message to a peer address that is unsigned, or fails verification, is dropped and never delivered as ordinary mail (companion, § Peer Traffic Between Hosts).</li>
```

**S2** `site/src/implementers.html`. Replace:

```html
to task several peers, write one request for each (companion, § Addressing).</p>
```

with:

```html
to task several peers, write one request for each (companion, § Addressing).</p>
<p>On the way in, the address chooses the lane too. A mail message delivered for an address in a peer domain is a peer message that verifies and is placed in <code>peer/</code>, or a control notice between runtimes, or it is dropped or refused with its cause logged. The runtime never hands it to mail admission, even when it is unsigned. A message delivered for a mail address is mail, and a peer header field on it is ignored (companion, § Peer Traffic Between Hosts).</p>
```

**S3** `site/src/glossary.html`. Replace:

```html
an address in a configured peer domain is on the peer lane, and any other is mail (companion, § Addressing).</dd>
```

with:

```html
an address in a configured peer domain is on the peer lane, and any other is mail (companion, § Addressing). A receiving runtime goes by the address a message was delivered for, and never moves a message from the peer lane to mail (companion, § Peer Traffic Between Hosts).</dd>
```

**S4** `site/src/validator.html`. Replace:

```html
that a peer request names one recipient, who may write the peer tree,
```

with:

```html
that a peer request names one recipient, that a message for a peer address is never handed to mail, who may write the peer tree,
```

**S5** `site/src/changelog.html`. Replace:

```html
Tasking a group through one request is an open question.</li>
```

with:

```html
Tasking a group through one request is an open question.</li>
      <li>Also in the companion, a message that arrives for a peer address unsigned, or fails verification, is dropped. It was handed to ordinary mail before. A control notice reports it as <code>dropped</code>, and a peer header field on ordinary mail is ignored.</li>
```

**P33** `draft/peer/draft-ammp-peer.xml` (`app-f`, before the peer-control schema). Replace:

```xml
(refused, dropped or demoted) to the configured sending Runtime in a signed Control
```

with:

```xml
(refused or dropped) to the configured sending Runtime in a signed Control
```

**P34** `draft/peer/draft-ammp-peer.xml` (`app-h`, the count). Replace:

```xml
<strong>75 fixtures — 25 valid and 50 invalid</strong>.</t>
```

with:

```xml
<strong>76 fixtures — 25 valid and 51 invalid</strong>.</t>
```

### 4.2 Fixtures and signed cases

Run once from the repository root, after 4.1:

```sh
git mv fixtures/valid/control-demoted-body-digest.json fixtures/valid/control-dropped-body-digest.json
cp fixtures/valid/control-dropped-body-digest.json fixtures/invalid/control-outcome-retired.json
sed -i 's/"outcome": "demoted"/"outcome": "dropped"/' fixtures/valid/control-dropped-body-digest.json

M=fixtures/peer-signed/make_cases.py
sed -i -E 's/\b(one|hcase)\("mail-/\1("drop-/; s/\b(pre|ctl)\("mail", /\1("drop", /g; s/\{"mail": "demoted", "drop"/{"drop"/' $M
C=fixtures/peer-signed/check_cases.py
sed -i -E 's/\bOutcome\("mail"/Outcome("drop"/g; s/\bfail\("mail"/fail("drop"/g; s/\bOutcome\(fail, /Outcome("drop", /g; s/\{"mail": "demoted", "drop"/{"drop"/; s/schema_name, fail\):/schema_name):/; s/"statement", "mail"\)/"statement")/; s/"control", "drop"\)/"control")/' $C
sed -i 's#peer-signed/cases/mail-#peer-signed/cases/drop-#g' draft/peer/coverage.toml
```

Then apply these edits (they assume the script has run), and run
`python3 fixtures/peer-signed/make_cases.py`. It prints `wrote 141 cases and 10 MIME cases`.

**T1** `fixtures/peer-signed/make_cases.py` (docstring). Replace:

```python
A case is a sequence of steps run against a fresh receiver (receiver.json
unless the case names receiver-host-a.json). A step is either a candidate (as
```

with:

```python
A case is a sequence of steps run against a fresh receiver (receiver.json
unless the case names receiver-host-a.json). Every candidate was delivered for
an address in a peer domain: a message for any other address is mail, and never
reaches the verifier. A step is either a candidate (as
```

**T2** `fixtures/peer-signed/make_cases.py`. Replace:

```python
    one("drop-no-statement", "No statement field: ordinary mail, nothing logged as a verification "
        "failure, no control notice.", cand(st, header=False), pre("drop", "no_statement"))
```

with:

```python
    one("drop-no-statement", "Neither field of this profile, on a message for a peer address: dropped, "
        "with no control notice and never handed to mail. A mail system's report that it could not "
        "deliver a message ends the same way.", cand(st, header=False), pre("drop", "no_statement"))
```

**T3** `fixtures/peer-signed/make_cases.py`. Replace:

```python
         "demoted; it records nothing, so the intact copy is still placed.",
```

with:

```python
         "dropped; it records nothing, so the intact copy is still placed.",
```

**T4** `fixtures/peer-signed/make_cases.py`. Replace:

```python
         "a duplicate, not demoted for key validity.",
```

with:

```python
         "a duplicate, not for key validity.",
```

**T5** `fixtures/peer-signed/make_cases.py`. Replace:

```python
         "as a duplicate (the statement digest matches) rather than demoted for the body.",
```

with:

```python
         "as a duplicate (the statement digest matches), not for the body.",
```

**T6** `fixtures/peer-signed/make_cases.py`. Replace:

```python
         "record and fails the window: demoted, never placed. No exactly-once claim beyond retention.",
```

with:

```python
         "record and fails the window: dropped, never placed. No exactly-once claim beyond retention.",
```

**T7** `fixtures/peer-signed/make_cases.py`. Replace:

```python
"15:06:01. The replay at 15:02 is below the floor: demoted, not placed a second time. A new "
```

with:

```python
"15:06:01. The replay at 15:02 is below the floor: dropped, not placed a second time. A new "
```

**T8** `fixtures/peer-signed/make_cases.py`. Replace:

```python
could already have been accepted before the loss and is demoted; "
```

with:

```python
could already have been accepted before the loss and is dropped; "
```

**T9** `fixtures/peer-signed/make_cases.py`. Replace:

```python
the floor is C + F + 1 s = 15:05:01, so the replay is demoted "
```

with:

```python
the floor is C + F + 1 s = 15:05:01, so the replay is dropped "
```

**T10** `fixtures/peer-signed/make_cases.py`. Replace:

```python
         "1 s = 15:05:01, not 14:55, and the replay at 15:01 is demoted.",
```

with:

```python
         "1 s = 15:05:01, not 14:55, and the replay at 15:01 is dropped.",
```

**T11** `fixtures/peer-signed/make_cases.py`. Replace:

```python
         "the replay at 15:10 is demoted, and
```

with:

```python
         "the replay at 15:10 is dropped, and
```

**T12** `fixtures/peer-signed/make_cases.py`. Replace:

```python
A candidate reaching check 7 is held in intake, not demoted. "
```

with:

```python
A candidate reaching check 7 is held in intake, not dropped. "
```

**T13** `fixtures/peer-signed/make_cases.py`. Replace:

```python
its ts 15:00 is below the floor, so it is demoted. A statement at "
```

with:

```python
its ts 15:00 is below the floor, so it is dropped. A statement at "
```

**T14** `fixtures/peer-signed/make_cases.py`. Replace:

```python
persisted high-water time, so the replay is demoted, not placed.",
```

with:

```python
persisted high-water time, so the replay is dropped, not placed.",
```

**T15** `fixtures/peer-signed/make_cases.py`. Replace:

```python
which seq-store-loss-h-lost places, are both demoted; a statement at "
```

with:

```python
which seq-store-loss-h-lost places, are both dropped; a statement at "
```

**T16** `fixtures/peer-signed/make_cases.py`. Replace:

```python
"and the schema rejects it: check 5(a), mail, demoted, with no control notice.",
```

with:

```python
"and the schema rejects it: check 5(a), dropped, with no control notice.",
```

**T17** `fixtures/peer-signed/make_cases.py`. Replace:

```python
no AMMP-Peer-Statement field, so ordinary mail. The old "
```

with:

```python
no AMMP-Peer-Statement field, so it is dropped. The old "
```

**T18** `fixtures/peer-signed/make_cases.py`. Replace:

```python
neither field of this profile is present, so ordinary "
        "mail. The old name is not accepted."
```

with:

```python
neither field of this profile is present, so it is "
        "dropped. The old name is not accepted."
```

**T19** `fixtures/peer-signed/make_cases.py`. Replace:

```python
(and fails check 1, mail, header_size)
```

with:

```python
(and fails check 1: dropped, header_size)
```

**T20** `fixtures/peer-signed/check_cases.py` (docstring). Replace:

```python
   against a fresh receiver built from the named receiver file, with every
   step's declared outcome, cause, published fields and control notice. A
```

with:

```python
   against a fresh receiver built from the named receiver file, with every
   step's declared outcome, cause, published fields and control notice. Every
   candidate was delivered for an address in a peer domain. A
```

**T21** `fixtures/peer-signed/check_cases.py`. Replace:

```python
        try:
            k, signing_input, sb, sig = parse_field(values[0])
        except Outcome as o:
            raise Outcome("drop", o.result["cause"])
```

with:

```python
        k, signing_input, sb, sig = parse_field(values[0])
```

### 4.3 Coverage entries

In `draft/peer/coverage.toml` (the script of 4.2 has already renamed the case files it cites),
remove the seven entries in the "Replaces" column and add these seven.
`python3 draft/tools/check_coverage.py draft/peer/draft-ammp-peer.xml --emit` prints the texts.
If the replacement texts are used unchanged, the ids are these.

| New id | Section | Class | Replaces | Fixtures or note |
|---|---|---|---|---|
| `cd96beb45346` | `sec-peer-xhost` | fixture | `d34df7c23a83` | `peer-signed/cases/drop-no-statement.json`, `drop-signature-invalid.json`, `drop-body-digest.json` |
| `7d2f3eea15a1` | `sec-peer-xhost` | operational | `0d07b9ba3203` | Listed in the NOT-CHECKED docstring of fixtures/validate.py: lane on reception. Check: deliver a message with a valid statement to an Agent's mail address, with its peer address in the To field; nothing is placed in peer/, and what mail admission decides is what it decides for the same message without the field. |
| `d896280f3c6b` | `sec-peer-carriage` | fixture | `45b0f097f7df` | `peer-signed/cases/drop-message-id.json`, `drop-message-id-wrong-domain.json` |
| `55f9ae6bf13a` | `sec-peer-outcomes` | operational | `be01354d83f3` | Logging behaviour. |
| `f851a983996a` | `sec-peer-replay` | fixture | `0b22ff22fb29` | `peer-signed/cases/seq-store-loss-h-lost.json`, `seq-store-loss-h-and-f-history-lost.json` |
| `9eb56f7c4674` | `sec-peer-intake` | operational | `6f032aa5f77c` | Listed in the NOT-CHECKED docstring of fixtures/validate.py: intake isolation. |
| `d9a0deba4ce9` | `sec-peer-conformance` | operational | `f880c0dc5bfe` | The profile's operational obligations, listed in the NOT-CHECKED docstring of fixtures/validate.py. |

### 4.4 Ledger rows

Six columns as in the existing rows; quote the old and new text with their ids. All in the
companion.

| Id | Section | Old id | Outcome | New id and reason to record |
|---|---|---|---|---|
| P04-1 | `sec-peer-outcomes` to `sec-peer-xhost` | `d34df7c23a83` | restate | `cd96beb45346`. There is no demoted notice, so there is nothing to strip from one: a peer candidate never reaches mail admission (D9). `normdiff` lists the old sentence as removed and the new one as added |
| P04-2 | `sec-peer-outcomes` to `sec-peer-xhost` | `0d07b9ba3203` | restate | `7d2f3eea15a1`. The invalid statement on demoted mail becomes any peer field on mail: ignored, and no evidence of who sent the message (D9). Listed as removed and added |
| P04-3 | `sec-peer-carriage` | `45b0f097f7df` | restate | `d896280f3c6b`. The clause on a demoted message goes. With P1, `domain` in `In-Reply-To` and `References` is that of the sender of the message named, not of the replying Agent |
| P04-4 | `sec-peer-outcomes` | `be01354d83f3` | restate | `55f9ae6bf13a`. The exception for "mail, no statement" goes: that candidate is now dropped, and its cause is logged |
| P04-5 | `sec-peer-replay` | `0b22ff22fb29` | restate | `f851a983996a`. "Demoted" becomes "dropped"; the duty to close admission is unchanged |
| P04-6 | `sec-peer-intake` | `6f032aa5f77c` | restate | `9eb56f7c4674`. What is held follows from the address, not from how a message presents itself |
| P04-7 | `sec-peer-conformance` | `f880c0dc5bfe` (row P03-7) | restate | `d9a0deba4ce9`. The class duty names rows P04-1 and P04-2 |
| P04-8 | `sec-peer-corr`, `sec-peer-xhost`, `sec-peer-verify`, `sec-peer-outcomes`, `sec-peer-replay`, `sec-peer-edges`, `sec-peer-keys`, `sec-peer-control`, `sec-peer-intake`, `sec-peer-exposure`, `sec-peer-presentation`, `sec-peer-security`, `app-f`, `app-h`; `peer-control.schema.json` | (no keyword) | restate | What a peer candidate is, and that the address is the one the mail system delivers for; the dispatch on which field is present, a Control Notice first; the two table rows that become drops; unsigned mail to a peer address, a delivery-failure report included (Q1); the domain in an encoded id; the Runtime address in one of its Runtime's domains (Q2); a notice about a failed check reports on one copy and does not prove failure; a late message is not always visible to its sender; the intake's way out to mail admission removed; the `demoted` value removed and its causes taken by `dropped`; the threat paragraphs "Lane selection" and "No fallback to mail" |

`normdiff` lists exactly P04-1 to P04-7: 2 added and 2 removed (P04-1, P04-2), 5 changed.

## 5. Behaviour and edge cases

### Cases and outcomes

Each row was read against every section named, with the text of 4.1 in place.

| Mail message | Outcome | Control Notice | Sections that decide it |
|---|---|---|---|
| Peer address, valid statement, edge or permitted reply | placed in `peer/` | none | `sec-peer-xhost`, `sec-peer-verify`, `sec-peer-edges` |
| Peer address, one statement field, fails check 1, 3, 4 or 5(a) | dropped, logged, nothing recorded | none | `sec-peer-verify`, `tab-peer-outcomes`, "Who is told", `sec-peer-control` "When" |
| Peer address, two statement fields, or one field and a marker | the same: check 1 | none | the same; `sec-peer-carriage` (markers) |
| Peer address, fails 5(b), 6, 7, 8, 9, 10 or 11 | dropped, logged, nothing recorded | SHOULD: `dropped` with the check's cause | the same |
| Peer address, passes, but `to` is not hosted here | dropped, logged, recorded | SHOULD: `dropped`, `misrouted` | `sec-peer-verify`, `sec-peer-outcomes` |
| Peer address, passes, but no edge, unresolved reply or policy | refused, logged, recorded | SHOULD: `refused` | `sec-peer-corr`, `sec-peer-edges`, `sec-peer-policy` |
| Peer address, no field of this profile | dropped, logged | none: nothing is authenticated | `sec-peer-verify` (dispatch), `tab-peer-outcomes`, "Unsigned mail to a peer address" |
| Peer address, one control field only | a Control Notice: accepted, or dropped and logged; never placed, mailed or answered | never | `sec-peer-verify` (dispatch), `sec-peer-control`, `sec-peer-intake` |
| Peer address, two control fields and no statement field | dropped, logged: check 1 as `sec-peer-control` applies it | never | the same |
| Peer address, both fields | dropped, logged | none | `sec-peer-verify` (dispatch), `tab-peer-outcomes`, `sec-peer-control` "Failures" |
| Mail address, any peer field, valid or not | mail: the field is ignored, mail admission decides, nothing in `peer/` | none | `sec-peer-xhost`, `sec-peer-origin`, core `sec-7` |
| A known statement, record retained | dropped, duplicate (check 2) | none | `sec-peer-verify`, `sec-peer-replay`, "Who is told" |
| A new statement under a known id | dropped, duplicate (check 12) | SHOULD: `dropped`, `duplicate` | the same |
| A known statement after its record is pruned | dropped at check 7, never placed | SHOULD: `dropped`, `ts_window`; no proof that the task failed | `sec-peer-replay` "Retention", `sec-peer-outcomes` |
| A mangled copy, then the intact one | first dropped with nothing recorded, second placed | for the first; no proof that the task failed | `sec-peer-replay` "Recording", `sec-peer-outcomes` |
| A statement that reaches check 7 while admission is closed | held in intake; evaluated in arrival order when it reopens, then placed, dropped or refused as above. One that fails check 1 to 6 is dropped at once | none while held; then as above | `sec-peer-verify` check 7, `sec-peer-replay` "With H lost", `sec-peer-intake` |
| A mail system's delivery-failure report to a peer address | dropped, logged. A field inside the returned message it attaches does not count: only the report's own header is read | none | "Unsigned mail to a peer address" |
| The same report to a mail address | mail | none | `sec-peer-xhost` |

### Decisions easy to get wrong

- **"Delivered for" is the envelope recipient.** With the `To` field instead, anyone could make
  mail to a mailbox disappear by writing a peer address in `To`, or reach mail admission from a
  peer address by writing a mail address there. A message with recipients of both kinds is a
  candidate for the first and mail for the second.
- **The admitting component routes by address and does not verify.** Choosing the lane needs no
  signature, so `sec-peer-origin` holds. It hands every candidate over, unsigned ones too.
- **Refusing a message during the mail transfer is not disposal.** A mail system may refuse
  unsigned mail to a peer domain before accepting it. That message was never admitted, so it is
  no candidate. The draft does not discuss it.
- **The statement's `to`, not the delivery address, selects the Namespace.** This is unchanged.
- **The dispatch counts a marker as a field**, so one unreadable control field beside a
  statement still means both.
- **"Drop: failed check" records nothing.** Only a candidate that reaches check 12 is recorded.
  This is unchanged: a mangled copy must not suppress the intact one.
- **A "dropped" notice about a copy is not a failed task.** With `demoted` gone, the sender tells
  the cases apart by `cause`. P12 and P20 say so.
- **`v` stays 1.** The draft has not been posted, and no receiver reads a -00 Control Notice.
- **`dropped` with a cause of `refused` stays invalid**, as
  `invalid/control-outcome-cause-mismatch.json` pins.
- **`outcome` in the case files is `drop`; in a Control Notice it is `dropped`.** This is the
  existing convention.

### Every other place that touches a changed rule

Read, and consistent after the step; the verifier reads them again.

| Rule | Places |
|---|---|
| The address chooses the lane | `sec-peer-addr` (peer domains, domain comparison), `sec-peer-origin` (admitting component, verification placement), `sec-peer-security`; core `sec-7`, Lane; `validate.py`; site `implementers`, `glossary` |
| Never handed to mail admission | `sec-peer-control` "Failures" (kept: its id does not change), `sec-peer-intake`, `sec-peer-conformance`, `app-h` |
| Which field is present | `sec-peer-control` "Receiving one" and "Failures", `tab-peer-outcomes`, `app-history` "Header field names" |
| The encoded id | `sec-peer-corr`, `sec-peer-stmt` "Ids", `sec-peer-carriage` (`Message-ID`, "Comparisons"), check 11; `peer-statement.schema.json` (`id`, `in_reply_to`) |
| The `outcome` vocabulary | `sec-peer-control`, `app-f`, `peer-control.schema.json`, `sec-iana-open` (names no value) |

**Sentences that a later step also names:** the Runtime's log of every candidate, one word
changed here (05 keeps the rule); "Reservation, decision and effect" and `preview`, untouched
(05); the suite total in the core and `README.md` (07 adds a fixture); core "Quarantined or
unverified mail", untouched (07); the sender's field limit, next to P5, "Deployment Admission
Policy", at-most-once and `accepted`, untouched (08).

## 6. Tests

No fake is added. The signed cases run against the model in `check_cases.py`, which is a
self-check of the fixtures, not a Runtime. "Reading" means prose that no document can show.

| # | Criterion | Proof |
|---|---|---|
| A1 | The companion no longer describes handing a candidate to mail admission; "demot" is only in the changes list | The greps of section 7; reading. Real |
| A2 | Every case that expected demotion expects a drop with the same cause, and no other case changes | The comparison script of section 7, over all 141 cases. Real files; the outcomes come from the model |
| A3 | A Control Notice with `demoted` is in `invalid/` | `invalid/control-outcome-retired.json`; mutation M1. Real schema |
| A4 | The counts match the gate; the `CLAUDE.md` lines are listed | `validate.py`, `check_render --roster`; section 3 |
| A5 | The gate, the site check and the browser validator pass | Section 7 |
| A6 | (own) `dropped` carries the causes that `demoted` had | `valid/control-dropped-body-digest.json`; M3. Real schema |
| A7 | (own, M23) A message that carries only a Control Notice is handled as one | the `control-*` cases; M5. Model |
| A8 | (own, M33) The domain in `In-Reply-To` is that of the sender of the message named | Reading of `sec-peer-corr`. No receiver reads the field, so no case can show it |
| A9 | (own) A peer field on mail is ignored | Reading; the operational check in the note of `7d2f3eea15a1` |
| A10 | (own) Every invalid fixture fails for its old reason | Only `control-outcome-retired.json` is new; `git diff rev-01 -- fixtures/invalid` shows nothing else |
| A11 | (own) The changes list and the ledger cover every rule in 4.4 | Compare P31 with P04-1 to P04-8. Reading |
| A12 | (own) The core stays under 24,000 words, with no normative change | `wc -w`; `normdiff` |

What no test here proves: that a real Runtime routes by the envelope recipient, or keeps an
unsigned message to a peer address out of `inbound/`.

## 7. Verification

```
python3 fixtures/validate.py && make -C draft
make -C draft reproducible
make -C draft normdiff BASE=rev-01
python3 site/build_site.py --check
node site/tools/test_validator.mjs
wc -w dist/draft-rapp-ammp-01.txt
grep -rniE 'demot' draft/peer schemas fixtures site/src site/assets
grep -nE 'mail admission|ordinary mail|peer candidate' dist/draft-rapp-ammp-peer-00.txt
grep -rnE 'cases/mail-|"outcome": "mail"' draft/peer fixtures/peer-signed
git diff --stat rev-01 -- fixtures/invalid
```

The first grep prints lines of the entry "Demotion is removed" in the companion, and
`invalid/control-outcome-retired.json`. The third prints nothing. For A2, from the repository
root:

```python
import json, subprocess
from pathlib import Path
def git(*a): return subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout
D = "fixtures/peer-signed/cases/"
old = {p: json.loads(git("show", f"rev-01:{p}")) for p in git("ls-tree", "-r", "--name-only", "rev-01", D).split()}
def want(x):
    if isinstance(x, list): return [want(i) for i in x]
    if not isinstance(x, dict): return x
    x = {k: want(v) for k, v in x.items() if k != "description"}
    if x.get("outcome") in ("mail", "demoted"):
        x["outcome"] = {"mail": "drop", "demoted": "dropped"}[x["outcome"]]
    return x
new = {str(p): json.loads(p.read_text()) for p in Path(D).glob("*.json")}
for d in new.values(): d.pop("description")
exp = {p.replace(D + "mail-", D + "drop-"): want(d) for p, d in old.items()}
assert len(exp) == len(old) and exp == new, "a case changed beyond the rule"
print(len(new), "cases;", sum(json.dumps(d) != json.dumps({k: v for k, v in old[p].items() if k != "description"}) if p in old else 1 for p, d in new.items()), "renamed or changed")
```

It prints `141 cases; 73 renamed or changed` (59 renamed, and 14 sequences and control cases).

Also rerun `make_cases.py`, `gen_validator_schemas.mjs` and `build_site.py` on the committed
tree and confirm that nothing changes.

Mutations, each on a copy of the repository (all five were tried on the prototype):

| # | Mutation | Must fail |
|---|---|---|
| M1 | Put `"demoted"` back in the `outcome` enum of `peer-control.schema.json` | `validate.py`: `control-outcome-retired.json` should FAIL but passed |
| M2 | In `check_cases.py`, return `mail` for `no_statement` | `drop-no-statement` and the two `drop-old-*` cases |
| M3 | Remove `body_digest` from the causes of `dropped` | `control-dropped-body-digest.json` should PASS |
| M4 | Change "MUST NOT hand a peer candidate" to "SHOULD NOT" | `check_coverage`: one UNCLASSIFIED and one STALE |
| M5 | In `check_cases.py`, treat a message with only a control field as a statement (`if CONTROL in names and STATEMENT in names`) | 15 `control-*` steps |

## 8. Deviations

1. **Two normative sentences are changed beyond the brief.** What the intake location holds (P21)
   follows from the new definition of a candidate. The class duty in "Conformance" (P25) names
   the two new rules, as step 03 did for its own.
2. **The cases are renamed `drop-*`.** The brief asks only for their outcome. A name that states
   an outcome the profile no longer has would mislead an implementer.
3. **Sentences without a keyword are added beyond the brief**: Q1's paragraph (P11), Q2's
   sentence (P18), "reports on one copy" (P12, P20), the two values of `outcome` (P19), and the
   threat paragraph "No fallback to mail" (P26). P12 and P20 are needed because `demoted` was
   what told a sender that the notice was about a copy.
4. **The `in_reply_to` description in the statement schema is corrected** (J5). It said that the
   other Runtime minted the id, which is wrong for a follow-up; it is part of finding M33.
5. **"Peer traffic between hosts is mail" becomes "travels as mail"** (P3), since "mail" now
   names the other lane.
6. **No new signed case.** The existing ones cover every dispatch outcome that the case format
   can express.

## 9. Out of scope

- Content after a restart, `preview` and the audit log's readability: step 05. Corrections in
  the core: 07. The companion's one-sentence corrections: 08.
- **A Control Notice that arrives while admission is closed.** The text holds candidates that
  reach check 7, and a Control Notice is not said to reach it; the model evaluates it at once.
  The draft was already unclear here and this step does not change it. It belongs with the issue
  on the peer ledger and Control Notices in the `draft-rapp-ammp-02` milestone.
- Repeated notices about repeated bad copies, the size of a whole candidate, and undecodable
  MIME parts: the -02 issues.

## Orchestrator additions (2026-12-31)

- **`PLAN.md` carries an operator decision that is not part of this step.** While this step
  was being planned, the operator decided the question step 03 left open: a peer request
  with no edge is held, as the core says, and the companion adopts that. The orchestrator
  recorded it as decision D17 and as an item in step 08's brief. Those lines of `PLAN.md`
  are in this step's commit; they change no file this step builds, and step 08 makes the
  change in the companion. Until then the companion still says "or, between hosts, refused
  at submission", and this step leaves that sentence alone.

## Operator answers (2026-12-31)

- **Q1: A.** A mail system's delivery-failure report sent to a peer address is dropped like
  any other unsigned mail, and the text says so (P11).
- **Q2: A.** One sentence without a keyword in "Keys": the Runtime address is in one of that
  Runtime's domains (P18).
- **"Delivered for" is the envelope recipient**, not the `To` field: accepted (P4).
- **The two normative sentences beyond the brief are accepted**: what the intake location
  holds (P21) and the Runtime's class duty in "Conformance" (P25).
- **The 59 `mail-*` signed cases are renamed `drop-*`**: accepted.
