# Step 17: The Result: rename `attestation`, add an outcome for a send that may have happened (#28, #71) (plan)

The step can be planned as briefed. It changes no decision in
`revision/DESIGN.md` section 2: D11 provides for the new outcome, and D13 says
the renamed member reports the marking step 18 defines. `contract_version`
stays `"2"` (Stage 3 conventions). It is an `operator` step, so the pull request
stops for the editor.

**The brief asks the editor to choose before anything is implemented.** Section
0 sets out four questions, each with options and a recommendation, and one
budget warning. **This plan recommends:**

- **Q1, the member's name: `marking`.**
- **Q2, its claims: exactly two, both required strings: `principal` (the
  address the Runtime named as the party the Agent acts for) and `runtime` (the
  identifier the Runtime named for itself as the Runtime that released the
  message).** `form`, `token` and `claims` are dropped.
- **Q3, the outcome's name: `possibly_sent`.**
- **Q4, its meaning:** the Runtime handed the message to the provider, or began
  to, and cannot establish whether the provider accepted it. One new normative
  sentence: such a Result MUST be `possibly_sent`, and the Runtime MUST NOT
  then hand the message off again. The schema requires `recipients` (at least
  one) and a non-null `message_id` on it (one `if`/`then`).

Sections 1 to 9 implement the recommendations. Each question says what changes
under its other options. The whole plan was prototyped on a scratch copy of
this branch: with it, the gate passes (132 fixtures, 0 unexpected), `make -C
draft` passes, and `normdiff` shows exactly one added sentence.

## 0. Questions for the editor

### 0.1 Q1: the member's name

What the member is after D13: the Runtime's report, to the Agent, of the
marking it applied to the outgoing message (`Agent-of` and the core's mediation
header field, step 18). It is not a proof and carries none; proof is the
documented next step (D13).

| Option | For | Against |
|---|---|---|
| **A. `marking` (recommended)** | The word the plan already uses for the thing (step 18: "the outgoing-mail marking", "this marking is the one part of the Runtime's handling of outgoing mail the core specifies"), so the member and step 18's prose name it the same way. Says what was done (fields applied), claims nothing about proof. Short, no collision in the core or the companion. | Generic on its own; the prose has to say "marking of the message as one an Agent submitted". |
| B. `origin_stamp` | #41's suggestion. | "Origin" collides with the companion's origin class and the peer-origin profile, which mean something else (the tree a Notice arrived in). "Stamp" suggests a token or seal, which is exactly the proof D13 defers. |
| C. `disclosure` | What #41's latest comment calls the marking ("Disclosure, set only by the Runtime"). | Reads as a privacy term; step 18's Privacy Considerations will discuss what the marking discloses, and the member would then be named after a side effect. |
| D. `agent_marking` | Unambiguous. | Longer; the Result is already about an Agent's request, so the prefix adds nothing. |

Under B, C or D, replace `marking` in every file in section 3 and in the fixture
names (`result-<name>-missing-principal.json`, and so on).

### 0.2 Q2: the claims

Step 18 still has four open questions for the operator (the mediation field's
name and syntax; where the Runtime learns the principal's address;
`Auto-Submitted`; MUST or SHOULD). The claims must not depend on those answers.

| Option | Shape | For | Against |
|---|---|---|---|
| **A. Semantic claims (recommended)** | `"marking": { "principal": "owner@example.com", "runtime": "relay.example.com" }`, both required, both `string`, `minLength: 1` | Named for what they mean, not for header fields step 18 has not named yet. Step 18 says "`principal` is the address `Agent-of` names; `runtime` is the identifier the mediation field names" without reshaping anything. A later signed origin statement (D13's next step) becomes one more optional member of `marking`: the Result is open, so that is additive. | A Connector that wants the exact header text does not get it. |
| B. Verbatim field values | `{ "agent_of": "<field value>", "mediation": "<field value>" }` | Literally "what was applied". | Ties member names to step 18's choices; a Connector parses header syntax; if step 18 puts a signed statement into the mediation field's value later, the claim's content changes meaning. |
| C. A list of fields | `{ "fields": [ { "name": "Agent-of", "value": "..." }, ... ] }` | Never needs reshaping, covers `Auto-Submitted` if step 18 adds it. | Hardly "defined claims": the brief asks for claims that are defined, and this is a typed key-value bag. |
| D. A, plus `signing_domain` | A, and an optional DKIM `d=` | Names the domain a recipient's DMARC check will rest on. | In a Runtime built from several components (`sec-3-5`) the drain side may not know which domain signs; D13 already requires the Runtime's domain to sign. |

Under every option, `form` (`self-stamp` / `verifiable`), `token` and the open
`claims` object go: `verifiable` described a proof that does not exist, and D13
documents it as the next step rather than specifying it.

`marking` stays optional in the schema in this step. Whether it is required on
an `accepted` Result depends on step 18's MUST-or-SHOULD answer; if MUST, step 18
adds that (section 9).

### 0.3 Q3: the outcome's name

The vocabulary today: `accepted`, `queued_for_human`, `rejected`. The failure
#71 describes is a reader taking the new value for "not sent" and resending.

| Option | For | Against |
|---|---|---|
| **A. `possibly_sent` (recommended)** | Reads as the warning itself: a Connector author who never opens the draft still does not resend. Same descriptive snake_case as `queued_for_human`. | "Sent" is not the word `accepted` uses ("accepted for relay"); the prose bridges it. |
| B. `unconfirmed` | Short; matches the changes entry's "a send the Runtime cannot confirm". | Reads as "not confirmed yet", suggesting a later Result will follow; there is exactly one Result. |
| C. `indeterminate` | Precise, and final in tone. | Says nothing about which way the risk runs. |

### 0.4 Q4: the outcome's exact meaning

**Recommended text** (core `sec-6-1`, a second paragraph in the `outcome`
bullet):

> `possibly_sent` means that the Runtime handed the message to the provider, or
> began to, and cannot establish whether the provider accepted it: some or all
> of `recipients` may receive it, and submitting it again may deliver it twice.
> A Result for a message whose acceptance the Runtime cannot establish MUST be
> `possibly_sent`, never `accepted`, `rejected` or `queued_for_human`, and the
> Runtime MUST NOT then hand that message to the provider again. Such a Result
> carries the `recipients` and the `message_id` the Runtime used, by which a
> person can find out what happened.

What it fixes, and what it leaves alone:

- **No deadline.** The sentence binds the Result the Runtime writes, not when.
  A Runtime may still look the message up with the provider first and then
  write `accepted` or `rejected`; the draft's "exactly one Result, no
  deadline" rule is unchanged.
- **Final.** Exactly one Result per request means `possibly_sent` is never
  followed by `accepted`. "MUST NOT then hand that message to the provider
  again" makes the Agent's decision safe: after this Result, only a new
  submission (a new `req_id`) can send the message again, and the outcome warns
  against that.
- **No Connector obligation.** The definition is what a Connector relies on. A
  keyword binding how a Connector presents the value to its Agent was
  considered and is not recommended: the draft places no such obligation on
  the other three values either.
- **Schema.** One `if`/`then` on the Result: when `outcome` is
  `possibly_sent`, `recipients` (at least one) and `message_id` (a non-empty
  string, not `null`) are required. The `message_id` is the only handle a
  person has for asking the provider or the recipients. `accepted` does not
  require it, because there the verdict is already known.

Options:

| Option | Difference |
|---|---|
| **A. As above (recommended)** | One `add` row; three fixtures (one valid, two invalid). |
| B. No schema condition | Drop the `if`/`then` and the last sentence of the paragraph; only the enum grows. Fixtures: `valid/result-possibly-sent.json` only (the brief's "has fixtures"); the existing `invalid/result-bad-outcome.json` keeps pinning the closed enum. The brief's Stage 3 convention asks for an `invalid/` fixture per change, so B would be a deviation. |
| C. MAY instead of MUST | "A Runtime MAY write `possibly_sent` ..." and keep `IMPLEMENTING.md` §7.4's wait. Leaves #71's defect half-open: a Runtime could still write `rejected` or `queued_for_human` for an uncertain send. Not recommended. |

### 0.5 The changes appendix budget (for the operator's information)

The core's changes appendix measures **638 words today** (the awk command of
section 7), against the Stage 3 cap of 700. This step's line costs about 25
(prototype: 663). That leaves about **37 words for steps 18 and 21 together**.
The Stage 3 conventions forbid tightening earlier entries to make room. Step
18's entry (a new header field, a Non-goals amendment, an IANA entry) is
unlikely to fit beside step 21's in 37 words. Nothing in this step depends on
it, but the operator may want to raise the cap, or allow step 21 to rewrite the
appendix's opening sentence ("Only the last entry below alters the wire;
`contract_version` is still "2".", which step 21 must change anyway), before
step 18 is planned.

## 1. Outcome

When the step is done:

- The Result's optional member `attestation` is gone. In its place,
  `marking` (Q1) has two required string members, `principal` and `runtime`
  (Q2), defined in core `sec-6-1`.
- The Result's `outcome` vocabulary has a fourth value, `possibly_sent` (Q3),
  with the meaning and the one normative sentence of Q4, and the schema
  requires `recipients` and a non-null `message_id` with it.
- Fixtures pin both changes: 3 new (1 valid, 2 invalid), 2 invalid fixtures
  renamed and rewritten for `marking`, 2 valid fixtures updated. 132 fixtures
  (47 valid, 85 invalid).
- The open question on the member's name is removed from "Why This Work Is
  Brought to the IETF"; the shared "Wire changes" entry gains one line.
- `IMPLEMENTING.md` §7.4 tells an at-most-once Runtime to write
  `possibly_sent` instead of waiting indefinitely, and an at-least-once one to
  write it when it stops retrying.
- Counts follow (README, CONTRIBUTING, the core's roster sentence; CLAUDE.md
  via the orchestrator), and the site's validator and `docs/` are regenerated.

## 2. Findings

What was checked, and how.

1. **Every occurrence of the old name.** `grep -rln attestation` outside
   `.git`, `spec/` and `revision/`: core draft lines 329 to 332 (open
   question) and 1116 (`sec-6-1`) and 1510 (`sec-10-2` table) and the synced
   schema block in `app-b`; `schemas/result.schema.json`; `fixtures/valid/
   result-accepted.json`, `result-unknown-member.json`; `fixtures/invalid/
   result-attestation-missing-form.json`, `result-bad-attestation-form.json`;
   CLAUDE.md lines 375 to 379; `site/src/glossary.html`, `identity.html`,
   `ietf.html`, and their `docs/` builds; `dist/`. The companion's one
   occurrence (line 71, "keys (distribution and attestation)") is the RATS
   sense, about SPIFFE, and stays. Neither invalid fixture is named in any
   `coverage.toml`, `fixtures.toml`, gate script or doc, so renaming them
   breaks no reference (`grep -rn "result-attestation\|result-bad-attestation"`).
   `result-accepted.json` and `result-unknown-member.json` are named in
   `draft/coverage.toml` (lines 140, 171, 222, 673) and keep their names.
2. **Every occurrence of the outcome vocabulary** (`grep -n
   "queued_for_human\|<tt>accepted</tt>\|<tt>rejected</tt>"`): the core's
   `sec-3-5` bullet "`accepted` only once the provider has accepted" is the one
   place, besides `sec-6-1`, that lists what an outcome means; it gains
   `possibly_sent`. `sec-10-1` already lists the top-level `outcome` among the
   three closed vocabularies whose new values need a new wire major; that is
   the step 21 break (D11) and needs no edit. `sec-11-11` names `outcome`
   generically. The companion's `rejected` Results are unaffected. In
   `IMPLEMENTING.md`, only §7.4 (lines 458 to 530) discusses the uncertain
   send.
3. **Sentence keys.** `draft/tools/normative.py` splits sentences on
   `(?<=[.!?])\s+(?=[A-Z*"`(\[])`, so a sentence beginning with
   `<tt>possibly_sent</tt>` (lowercase) does **not** split from the sentence
   before it. **Dead end:** appending the new text inside the existing `<t>`
   would merge it with "A Runtime MUST NOT send such a request, and MUST NOT
   drop it without a Result." (`ec35f5d24e7f`) and re-key that sentence. The
   new text therefore goes in a **new `<t>`** in the same `<li>`. Prototyped:
   `check_coverage --emit` reports exactly one new sentence,
   `6b891c4f085b`; the six existing `sec-6-1` entries (`37a192ca9ea5`,
   `ec35f5d24e7f`, `cbe4cd0c4b93`, `abf2672974fd`, `bbf3497e49b5`,
   `ffe04cc24d7b`) are unchanged.
4. **`fixtures/validate.py` supports what the schema change needs.** Read
   lines 235 to 290: `enum`, `required`, `minLength`, `minItems`, `type`
   (including a narrowing of `["string","null"]` to `"string"` in a `then`),
   and `if`/`then` applied wherever a schema object carries both (line 284).
   `if`/`then` already appears in five schemas. Prototype errors:
   `result-marking-missing-principal` → `$.marking: missing required
   'principal'`; `result-marking-missing-runtime` → `... 'runtime'`;
   `result-possibly-sent-message-id-null` → `$.message_id: type NoneType !=
   string`; `result-possibly-sent-no-recipients` → `$: missing required
   'recipients'`. Each fails for the reason its name gives, and nothing else.
   No keyword outside the subset is used, so neither `validate.py` nor CLAUDE.md's
   keyword list changes.
5. **Dead end: pinning "`marking` only on `accepted` or `possibly_sent`".**
   That needs `not` or a `false` subschema, neither in `validate.py`'s subset.
   The plan states it in prose only. (Adding `not` to both validators for one
   descriptive rule is not worth it.)
6. **Dead end: an invalid fixture for "the old shape".** The Result is open
   (`sec-10-1`), so a Result that still carries `attestation` is **valid**: the
   member is unknown and a consumer ignores it (emitting it is producer
   non-conformance). The "no compatibility path" convention holds in that sense:
   nothing reads `attestation` any more. The invalid fixtures pin the broken
   new shape instead (a `marking` missing a claim; a `possibly_sent` Result
   missing its handles).
7. **The site.** `site/assets/validator.js` handles `if`/`then`; after `node
   site/tools/gen_validator_schemas.mjs`, `node site/tools/test_validator.mjs`
   printed "browser validator: 132 fixtures checked, 0 unexpected ... AGREE",
   and `python3 site/build_site.py` then `--check` printed "docs/ matches
   site/". Without the regeneration the browser validator would disagree on
   the new fixtures, as step 16 found for `maxLength`.
8. **Measurements on the prototype.** Core `wc -w dist/draft-rapp-ammp-01.txt`:
   19,129 before, about 19,270 after (cap 24,000). Changes appendix: 638
   before, 663 after (cap 700; section 0.5). The companion's dist files do not
   change.
9. **Prototype gate.** `python3 fixtures/validate.py`: "132 fixtures checked,
   0 unexpected", then "114 signed peer cases and 10 MIME cases checked, RFC
   8032 vectors ok, 0 unexpected". `make -C draft`: both `check_render` OK
   (roster 68/25/43 for the core), `check_coverage` core "94 normative
   sentences in scope: 25 fixture, 3 informative, 66 operational, 0
   unclassified". `make -C draft normdiff BASE=rev-01`: core "1 added, 0
   removed, 0 changed"; companion none.
10. **References.** No RFC 9334 entry exists in `draft/bib/`, and the step has
    no network. The changes entry gives the reason for the rename in words, with
    no citation.
11. **Issues read** (`gh -R proofpoint/amap-spec issue view`): #28 (rename;
    "a rename is a wire change to the Result"), #71 (the three wrong outcomes;
    the question of an outcome "may have been sent; do not resend"), #41 (the
    D13 direction; its comment calls the member "the Result member that
    replaces `attestation`" and the marking "Disclosure, set only by the
    Runtime").

## 3. Files

| File | Change |
|---|---|
| `schemas/result.schema.json` | `outcome` enum gains `possibly_sent`; `attestation` replaced by `marking`; one top-level `if`/`then` |
| `fixtures/valid/result-accepted.json` | `attestation` → `marking` |
| `fixtures/valid/result-unknown-member.json` | `attestation` → `marking` with an unknown nested member |
| `fixtures/invalid/result-attestation-missing-form.json` | `git mv` to `result-marking-missing-principal.json`, rewritten |
| `fixtures/invalid/result-bad-attestation-form.json` | `git mv` to `result-marking-missing-runtime.json`, rewritten |
| `fixtures/valid/result-possibly-sent.json` | new |
| `fixtures/invalid/result-possibly-sent-message-id-null.json` | new |
| `fixtures/invalid/result-possibly-sent-no-recipients.json` | new |
| `draft/draft-amap.xml` | `sec-why-ietf` bullet removed; `sec-3-5` bullet; `sec-6-1` two bullets; `sec-10-2` table row; `app-h` roster sentence; `app-history` "Wire changes" line; `app-b` schema block by `make -C draft sync` |
| `draft/coverage.toml` | one new entry, `6b891c4f085b`, `operational` |
| `IMPLEMENTING.md` | §7.4, the "At most once" and "At least once" paragraphs |
| `revision/ledger.md` | row 17-1 |
| `README.md` | line 27: 129 → 132 |
| `CONTRIBUTING.md` | line 36: 129 → 132 |
| `site/assets/validator-schemas.js` | regenerated by `node site/tools/gen_validator_schemas.mjs` |
| `docs/*` | regenerated by `python3 site/build_site.py`, never edited |
| `dist/*` | regenerated by `make -C draft`, never edited |
| `CLAUDE.md` | **not by the implementer**: the orchestrator makes the edits in section 4.10 with the operator's approval |

## 4. Text changes

All anchors are in `draft/draft-amap.xml` unless said otherwise. Wording is
the recommended option's; under another option, substitute the names.

### 4.1 `schemas/result.schema.json`

- `"enum": ["accepted", "queued_for_human", "rejected"]` becomes
  `"enum": ["accepted", "possibly_sent", "queued_for_human", "rejected"]`.
- Replace the whole `"attestation": { ... },` property with:

```json
    "marking": {
      "type": "object",
      "required": ["principal", "runtime"],
      "properties": {
        "principal": { "type": "string", "minLength": 1 },
        "runtime":   { "type": "string", "minLength": 1 }
      }
    },
```

- After the closing brace of `"properties"` (the line `  },` before the final
  `}`), add at the top level:

```json
  "if": { "required": ["outcome"], "properties": { "outcome": { "const": "possibly_sent" } } },
  "then": {
    "required": ["recipients", "message_id"],
    "properties": {
      "recipients": { "minItems": 1 },
      "message_id": { "type": "string", "minLength": 1 }
    }
  }
```

  (The `"properties"` close becomes `  },` followed by these lines and the
  final `}`.) The `description` and `$id` are unchanged: the description cites
  "Outbound: Result" and "Versioning", both unchanged. The envelope stays
  open: no `additionalProperties` anywhere.

### 4.2 Fixtures

Exact contents (two-space indentation, LF, trailing newline, as the files
beside them):

`fixtures/valid/result-accepted.json`: replace the `"attestation": {...}`
member (the last one) with

```json
  "marking": {
    "principal": "owner@example.com",
    "runtime": "relay.example.com"
  }
```

`fixtures/valid/result-unknown-member.json`: replace its `"attestation"` member
with

```json
  "marking": {
    "principal": "owner@example.com",
    "runtime": "relay.example.com",
    "x_marking_injected": "also surprise"
  }
```

(It still shows an unknown member at the top level, `x_injected`, and one
nested; that is what its coverage entries cite it for.)

`git mv fixtures/invalid/result-attestation-missing-form.json
fixtures/invalid/result-marking-missing-principal.json`, then write it as
`result-accepted.json`'s members with a `marking` holding only `"runtime":
"relay.example.com"`. `git mv fixtures/invalid/result-bad-attestation-form.json
fixtures/invalid/result-marking-missing-runtime.json`, likewise with only
`"principal": "owner@example.com"`. Both keep `req_id` `"00000001"`, `outcome`
`accepted`, `detail` null, `reason_code` `allowlisted`, `ts`
`2026-07-20T04:06:00Z`, `recipients`, `message_id`
`<00000001@relay.example.com>` and `job_id` `0bfdc9ba`.

`fixtures/valid/result-possibly-sent.json`:

```json
{
  "contract_version": "2",
  "req_id": "00000020",
  "outcome": "possibly_sent",
  "detail": "provider connection lost during hand-off; acceptance not established",
  "ts": "2026-07-20T04:09:00Z",
  "recipients": ["owner@example.com"],
  "message_id": "<00000020@relay.example.com>",
  "marking": {
    "principal": "owner@example.com",
    "runtime": "relay.example.com"
  },
  "job_id": null
}
```

`fixtures/invalid/result-possibly-sent-message-id-null.json`: the same, with
`"message_id": null` and no `marking`.
`fixtures/invalid/result-possibly-sent-no-recipients.json`: the same as the
valid one with the `recipients` line and the `marking` member removed.

Neither new fixture goes into `draft/fixtures.toml` (the inline set stays at
its current size).

### 4.3 `sec-why-ietf`: the open question

Remove the whole `<li>` whose `<t>` begins `<strong>The name of the
<tt>attestation</tt> member.</strong>` (four lines of text, lines 328 to 333
today). The other four bullets are untouched.

### 4.4 `sec-3-5`: the composite Runtime's list

The bullet

```xml
            <t><tt>accepted</tt> only once the provider has accepted the message for relay
(<xref target="sec-6-1"/>);</t>
```

becomes

```xml
            <t><tt>accepted</tt> only once the provider has accepted the message for relay,
and <tt>possibly_sent</tt> when the Runtime cannot establish whether it did
(<xref target="sec-6-1"/>);</t>
```

(The section is informative and has no keyword; the bullet names an
obligation that is easy to lose when an inner component never answers, which
is exactly the case #71 found.)

### 4.5 `sec-6-1`: the `outcome` bullet

Leave the existing `<t>` byte-identical. After its closing `</t>` (the one
ending `drop it without a Result.</t>`) and before `</li>`, add a new `<t>`:

```xml
            <t><tt>possibly_sent</tt> means that the Runtime handed the message to the
provider, or began to, and cannot establish whether the provider accepted it:
some or all of <tt>recipients</tt> may receive it, and submitting it again may
deliver it twice. A Result for a message whose acceptance the Runtime cannot
establish MUST be <tt>possibly_sent</tt>, never <tt>accepted</tt>,
<tt>rejected</tt> or <tt>queued_for_human</tt>, and the Runtime MUST NOT then
hand that message to the provider again. Such a Result carries the
<tt>recipients</tt> and the <tt>message_id</tt> the Runtime used, by which a
person can find out what happened.</t>
```

The keyword sentence must stay exactly "A Result for a message whose
acceptance the Runtime cannot establish MUST be possibly_sent, never accepted,
rejected or queued_for_human, and the Runtime MUST NOT then hand that message
to the provider again." once tags are stripped, so that its key is
`6b891c4f085b`. If the wording changes, re-key the coverage entry and the
ledger row with `check_coverage.py --emit`.

### 4.6 `sec-6-1`: the `recipients` / `attestation` bullet

```xml
            <t><tt>recipients</tt> is the set the Runtime transmitted to, and
<tt>message_id</tt> the <xref target="RFC5322"/> message identifier it
assigned. <tt>attestation</tt> is the identity stamp the Runtime applied: a
<tt>self-stamp</tt> cannot be verified by a stranger, a <tt>verifiable</tt>
one can. A Connector surfaces it and does not verify it.</t>
```

becomes

```xml
            <t><tt>recipients</tt> is the set the Runtime transmitted to, and
<tt>message_id</tt> the <xref target="RFC5322"/> message identifier it
assigned. <tt>marking</tt>, on an <tt>accepted</tt> or
<tt>possibly_sent</tt> Result, reports how the Runtime marked the message as
one an Agent submitted: <tt>principal</tt> is the address it named as the
party the Agent acts for, and <tt>runtime</tt> the identifier it named for
itself as the Runtime that released the message. A Connector surfaces it and
does not verify it.</t>
```

No keyword: the bullet defines the members. The marking itself, and the header
fields these values appear in, are step 18's; step 18 adds the cross-reference
(section 9).

### 4.7 `sec-10-2`: the table's `result` row

In the Optional cell, `<tt>detail, reason_code, ts, recipients, message_id,
job_id, attestation</tt> (requires <tt>form</tt>; <tt>token</tt> and
<tt>claims</tt> optional), <tt>attachments[]</tt>` becomes `<tt>detail,
reason_code, ts, recipients, message_id, job_id, marking</tt> (requires
<tt>principal, runtime</tt>), <tt>attachments[]</tt>`. The rest of the row is
unchanged. (The table summarizes the schemas; it does not list conditional
requirements such as the `content_ref` gating either, so the `possibly_sent`
condition is not added.)

### 4.8 `app-h` and `app-history`

- `app-h`: `<strong>65 fixtures — 24 valid and 41 invalid</strong>` becomes
  `<strong>68 fixtures — 25 valid and 43 invalid</strong>`, and `make up the
  rest of the 129.` becomes `make up the rest of the 132.` (`check_render.py
  --roster` checks the first; the second is checked by the verifier.)
- `app-history`, the "Wire changes" sub-list: after the `<li>` that ends `The
  schemas that carry them say so.</t>`, add:

```xml
            <li>
              <t>In the Result, <tt>marking</tt> replaces <tt>attestation</tt>,
which IETF readers take to mean remote attestation, and
<tt>possibly_sent</tt> reports a send the Runtime cannot confirm
(<xref target="sec-6-1"/>).</t>
            </li>
```

  Nothing else in the appendix changes; its opening "Only the last entry below
  alters the wire" stays true. Target: the appendix at most 665 words by the
  awk command of section 7.

Then `make -C draft sync` (rewrites the `app-b` schema block) and `make -C
draft`.

### 4.9 `IMPLEMENTING.md` §7.4

Section numbers do not change. No uppercase BCP 14 keyword.

Replace the paragraph that begins `**At most once.**` (through `the
`req_id` can still cause a duplicate.`) with:

```markdown
**At most once.** The Runtime does not hand the message off again. If the
provider can say whether it accepted the message, for example by looking it
up by its `message_id`, the Runtime asks and writes the Result that follows.
If it cannot find out, it writes `possibly_sent`, naming the recipients and
the `message_id` of the hand-off, and reports the unconfirmed send to its
operator by a channel that does not depend on the Volume (section 7.2).
`accepted` would be untrue, and `rejected` or `queued_for_human` would tell
the Agent that nothing was sent; a person who approved a held request could
then send the message twice. How long the Runtime tries to find out first is
its own choice: the draft sets no deadline for a Result, and an Agent cannot
tell "not yet" from "never" while it waits. Once `possibly_sent` is written,
the Runtime never hands that message off again, so a duplicate can come only
from a new submission under a new `req_id`, which the outcome warns against.
```

In the paragraph that begins `**At least once.**`, after the sentence ending
`(section 5.1).`, insert: `If the provider never answers and the Runtime
stops retrying, it writes `possibly_sent`, as above.`

The "After a restart" paragraph and the rest of §7.4 are unchanged.

### 4.10 Counts and CLAUDE.md

Implementer:
- `README.md` line 27: `**129 fixtures**` → `**132 fixtures**`.
- `CONTRIBUTING.md` line 36: `# 129 fixtures checked, 0 unexpected.` →
  `# 132 fixtures checked, 0 unexpected.`

**CLAUDE.md edits, for the orchestrator with the operator's approval** (the
implementer does not edit CLAUDE.md):
1. Version table, "`README.md` claims": `**129 fixtures**` → `**132
   fixtures**`.
2. Version table, "Actual gate result": `**129 fixtures (46 valid, 83
   invalid), 0 unexpected**` → `**132 fixtures (47 valid, 85 invalid), 0
   unexpected**`.
3. "Running the gate": `Verified: \`129 fixtures checked, 0 unexpected.\`` →
   `132`.
4. "Known-wrong, unfixed": remove the bullet "**The `attestation` field name
   collides with IETF RATS usage** ..." (five lines); on `rev-01` the member is
   `marking`. Suggested replacement, at the end of that section's "Cleared"
   notes or as a one-line note: "Cleared on `rev-01` (step 17): the Result's
   `attestation` is renamed `marking` (#28)."

## 5. Proposed ledger

The sections the step covers are `sec-6-1` (all its normative sentences
listed), `sec-why-ietf`, `sec-3-5`, `sec-10-2` (the `result` row) and the
appendices, which carry no keyword in the text touched.

| Sentence (key) | Section | Proposed outcome | Note |
|---|---|---|---|
| "Any policy miss — allowlist, rate limit, DLP hold, halt — MUST produce queued_for_human." (`37a192ca9ea5`) | `sec-6-1` | keep (unchanged) | No row: not changed. |
| "A Runtime MUST NOT send such a request, and MUST NOT drop it without a Result." (`ec35f5d24e7f`) | `sec-6-1` | keep (unchanged) | No row. Kept unchanged by placing the new text in a new `<t>` (finding 3). |
| "A Runtime SHOULD set a reason on every Result, successes included." (`cbe4cd0c4b93`) | `sec-6-1` | keep (unchanged) | No row. No new suggested `reason_code`: the outcome carries the meaning. |
| "The vocabulary is open: a consumer MUST treat a code ... MUST NOT infer the outcome from any code." (`abf2672974fd`) | `sec-6-1` | keep (unchanged) | No row. |
| "Each entry's index MUST equal its own position in the array ()." (`bbf3497e49b5`) | `sec-6-1` | keep (unchanged) | No row. |
| "Per-attachment outcomes are diagnostic detail ... MUST NOT send part of a request on their strength." (`ffe04cc24d7b`) | `sec-6-1` | keep (unchanged) | No row. |
| (new) "A Result for a message whose acceptance the Runtime cannot establish MUST be possibly_sent, never accepted, rejected or queued_for_human, and the Runtime MUST NOT then hand that message to the provider again." (`6b891c4f085b`) | `sec-6-1` | **add** | Row 17-1 below. |

Row to append to `revision/ledger.md`:

| 17-1 | `sec-6-1` (`outcome` bullet) | (new; no -00 sentence) | add | "A Result for a message whose acceptance the Runtime cannot establish MUST be possibly_sent, never accepted, rejected or queued_for_human, and the Runtime MUST NOT then hand that message to the provider again." (`6b891c4f085b`). Interoperability: the Agent decides whether to submit a message again from the Result alone. Before this, no outcome was true for an uncertain hand-off: `accepted` claimed acceptance, and `rejected` and `queued_for_human` read as "not sent", inviting a resend that can deliver twice (#71). The second clause makes the outcome final, so the Agent's decision is safe. Pinned in shape by the new `possibly_sent` enum value and the `if`/`then` requiring `recipients` and a non-null `message_id` (`valid/result-possibly-sent.json`, `invalid/result-possibly-sent-message-id-null.json`, `invalid/result-possibly-sent-no-recipients.json`); the obligation itself is classified `operational` in `draft/coverage.toml`. The same step renames `attestation` to `marking` (#28), which changes no normative sentence. Operator answers Q1 to Q4 (date) | `IMPLEMENTING.md` section 7.4 (when an at-most-once or at-least-once Runtime writes it) |

Where the row is uncertain: whether the second clause ("MUST NOT then hand
that message to the provider again") is needed for interoperability or is
Runtime behaviour. The plan argues it is needed, because it is what makes
`possibly_sent` mean the same thing from every Runtime; the editor decides
(Q4).

The `draft/coverage.toml` entry:

```toml
[[sentence]]
id = "6b891c4f085b"
section = "sec-6-1"
class = "operational"
note = "Whether the Runtime could establish the provider's acceptance, and whether it handed the message off again, is not visible in any document; valid/result-possibly-sent.json shows only the shape."
text = "A Result for a message whose acceptance the Runtime cannot establish MUST be possibly_sent, never accepted, rejected or queued_for_human, and the Runtime MUST NOT then hand that message to the provider again."
```

Place it after the other `sec-6-1` entries or at the end of the file, as the
file's existing order allows.

## 6. Acceptance

| # | Criterion | Check |
|---|---|---|
| A1 | (brief) The schema, fixtures, golden examples and prose use the new names; no `attestation` remains in the core except in the changes entry. | `grep -n attestation draft/draft-amap.xml` prints exactly one line, in `app-history`. `grep -rln attestation schemas fixtures IMPLEMENTING.md README.md CONFORMANCE.md draft/README.md` prints nothing. `grep -c '"marking"' schemas/result.schema.json` ≥ 1. The `app-b` block equals the schema (`sync_sources.py` in `make -C draft`). The inline Result (`fx-result-attachments-held`) carries neither member, so needs no change. |
| A2 | (brief) The member's claims are defined, not an open object with an example. | `schemas/result.schema.json`'s `marking` has `required: ["principal", "runtime"]` and a typed property for each; no `claims`, `form` or `token` anywhere in `schemas/`; `sec-6-1` defines both members in prose. |
| A3 | (brief) The open question on the name is removed. | `grep -n "The name of the" draft/draft-amap.xml` prints nothing; the open-questions list has four bullets. |
| A4 | (brief) The new outcome has fixtures. | `ls fixtures/valid/result-possibly-sent.json fixtures/invalid/result-possibly-sent-*.json` lists 3 files; each invalid one fails for the reason its name gives (the one-liner in section 7). |
| A5 | (brief) `IMPLEMENTING.md` §7.4 uses it. | `grep -n possibly_sent IMPLEMENTING.md` finds both paragraphs of §7.4; `grep -nE '\b(MUST|SHOULD|SHALL|REQUIRED|RECOMMENDED|MAY|OPTIONAL)\b' IMPLEMENTING.md` adds no line in §7.4; the headings (`grep -n '^##' IMPLEMENTING.md`) are unchanged. |
| A6 | (brief) Ledger rows and coverage classes. | `revision/ledger.md` has row 17-1 with key `6b891c4f085b`; `draft/coverage.toml` classifies it `operational` with a note; `make -C draft normdiff BASE=rev-01` shows core "1 added, 0 removed, 0 changed" and companion none. |
| A7 | (brief) The gate passes. | `python3 fixtures/validate.py && make -C draft` exits 0; "132 fixtures checked, 0 unexpected"; `make -C draft reproducible`; `git diff --exit-code -- dist/` after the build. |
| A8 | (Stage 3) Each change pinned by a valid and an invalid fixture; the invalid ones fail because of the new keywords. | For `marking`: `valid/result-accepted.json` and the two `invalid/result-marking-missing-*`. For `possibly_sent`: `valid/result-possibly-sent.json` and the two `invalid/result-possibly-sent-*`. The one-liner in section 7 prints exactly one error each, naming the missing claim, the `null` `message_id`, or the missing `recipients`. |
| A9 | (Stage 3) No intermediate wire version; no compatibility path. | `grep -rn '"contract_version"' schemas/result.schema.json` still `"2"`; the schema has no `attestation` property. |
| A10 | (Stage 3) Length. | Core `wc -w dist/draft-rapp-ammp-01.txt` ≤ 24,000 (expected about 19,270); core changes appendix ≤ 700 by the awk command (expected about 663); no earlier entry of the appendix changed (`git diff rev-01 -- draft/draft-amap.xml` shows only the added `<li>` in `app-history`). |
| A11 | (own) Counts follow. | Core `app-h` says 68/25/43 and "the rest of the 132"; README and CONTRIBUTING say 132; `grep -rn '\b129\b' README.md CONTRIBUTING.md draft/draft-amap.xml` prints nothing. CLAUDE.md is the orchestrator's (section 4.10). |
| A12 | (own) The browser validator agrees, and `docs/` is what `site/` builds. | `node site/tools/test_validator.mjs` ends "AGREE" with 132 fixtures; `python3 site/build_site.py --check` prints "docs/ matches site/". |
| A13 | (own) Existing coverage keys unchanged. | `check_coverage.py` reports no stale entry; the six existing `sec-6-1` ids are still present in `draft/coverage.toml`. |
| A14 | (own) Scope. | `git diff --stat rev-01 -- spec .github .claude draft/peer schemas/peer-* fixtures/peer-signed` is empty; only `schemas/result.schema.json` changes under `schemas/`. |

## 7. Verification

```sh
cd "$(git rev-parse --show-toplevel)"

# 1. gate (A7)
python3 fixtures/validate.py && make -C draft && make -C draft reproducible
git diff --exit-code -- dist/

# 2. normative diff (A6): core 1 added, 0 removed, 0 changed; companion none
make -C draft normdiff BASE=rev-01

# 3. each new or renamed invalid fixture fails for its own reason (A4, A8)
python3 -c "
import sys, json; sys.path.insert(0, 'fixtures'); import validate as v
for f in ['result-marking-missing-principal', 'result-marking-missing-runtime',
          'result-possibly-sent-message-id-null', 'result-possibly-sent-no-recipients']:
    print(f, v.check_document(f + '.json', json.load(open('fixtures/invalid/' + f + '.json'))))"
# expected, one error each:
#   $.marking: missing required 'principal'
#   $.marking: missing required 'runtime'
#   $.message_id: type NoneType != string
#   $: missing required 'recipients'

# 4. names (A1 to A3, A9)
grep -n attestation draft/draft-amap.xml          # one line, in app-history
grep -rln attestation schemas fixtures IMPLEMENTING.md README.md CONFORMANCE.md draft/README.md   # nothing
grep -n "The name of the" draft/draft-amap.xml    # nothing
grep -n possibly_sent draft/draft-amap.xml IMPLEMENTING.md schemas/result.schema.json

# 5. lengths (A10)
wc -w dist/draft-rapp-ammp-01.txt                 # <= 24000
awk '/^Appendix [A-Z]\.  Changes since draft-rapp-ammp-00$/{f=1} /^Authors. Addresses$/{f=0} f' \
  dist/draft-rapp-ammp-01.txt \
  | grep -v -E '^Rapp & Adams .*\[Page [0-9]+\]$|^Internet-Draft .*AMMP' | wc -w   # <= 700; about 663

# 6. counts (A11)
grep -rn '\b129\b' README.md CONTRIBUTING.md draft/draft-amap.xml   # nothing
grep -n "fixtures — " draft/draft-amap.xml                          # 68 / 25 / 43

# 7. site (A12)
node site/tools/test_validator.mjs                # AGREE, 132
python3 site/build_site.py --check                # docs/ matches site/

# 8. IMPLEMENTING.md (A5)
grep -n '^##' IMPLEMENTING.md                     # headings unchanged
sed -n '/^### 7.4/,/^## 8/p' IMPLEMENTING.md | grep -nE '\b(MUST|SHOULD|SHALL|REQUIRED|RECOMMENDED|MAY|OPTIONAL)\b'   # nothing

# 9. scope (A14)
git diff --stat rev-01 -- spec .github .claude draft/peer fixtures/peer-signed
git diff --stat rev-01 -- schemas                 # result.schema.json only
```

The verifier's own question for row 17-1: would an implementation built
without the sentence fail to interoperate, or be unsafe against the other side?
Without it, a Runtime may report an uncertain hand-off as `rejected` or
`queued_for_human`, and an Agent that trusts the Result sends the message
twice.

## 8. Deviations

1. **Two fixtures are renamed and rewritten, not kept.** The Stage 1
   convention says no fixture is deleted. `invalid/result-attestation-missing-form.json`
   and `invalid/result-bad-attestation-form.json` test a member and an enum
   (`form`) that no longer exist; they are moved with `git mv` to the two
   `result-marking-missing-*` fixtures, so the invalid count for the member
   is unchanged and each still fails one required-member rule. The `form`
   enum leg disappears with `form`. Nothing is loosened: the Result had no
   other constraint they covered.
2. **No invalid fixture shows "the old shape fails".** It cannot: the Result is
   open, so a Result still carrying `attestation` is valid and the member is
   ignored (finding 6). The invalid fixtures pin the broken new shape.
3. **The site's prose is not updated.** `site/src/glossary.html` (the
   "Attestation" and "Outcome" entries), `identity.html` (lines 22 and 54),
   `ietf.html` (the RATS row and the -00's open-questions list),
   `how-it-works.html` (line 93) and `implementers.html` (line 118) describe
   the posted -00, as the site has throughout Stage 1 and 2 (for example,
   `ietf.html` still lists the -00's document-structure question). Only the
   validator's schemas and the `docs/` build are regenerated, because the
   browser validator otherwise disagrees with the gate. The prose is for the
   site refresh at promotion (section 9).
4. **The changes entry carries no citation of RFC 9334.** No reference entry
   exists and the step has no network (Stage 3 conventions).

## 9. Out of scope

- **Step 18** defines the marking: `Agent-of`, the mediation header field and
  its syntax, where the principal's address comes from, `Auto-Submitted`, and
  MUST or SHOULD. It then: adds a cross-reference from the `marking` bullet
  of `sec-6-1` to its section; says that `principal` is the address `Agent-of`
  names and `runtime` the identifier the mediation field names (if its syntax
  differs from the example value `relay.example.com`, it updates the three
  fixtures' values, not the shape); defines "principal" if the core needs the
  term; and, if the marking is MUST, decides whether `marking` becomes required
  on an `accepted` Result (one more `if`/`then` branch, which would need an
  `allOf` around the two pairs). Until step 18 lands, `sec-6-1` names a
  marking that the core does not yet define. Nobody implements an intermediate
  state of `rev-01`, so this is acceptable for one step.
- **Step 21** resets `contract_version` to `"1"` in the new fixtures too, and
  is the break in which the closed `outcome` vocabulary grows (`sec-10-1`
  requires a new wire major for a new value of it).
- **The changes appendix budget** for steps 18 and 21 (section 0.5) is the
  operator's call.
- **Site prose** about `attestation` and the outcome list (deviation 3), at
  promotion.
- **Issue closure.** #28 and #71 can be closed against this step's pull
  request once it merges; #41 stays open for step 18.

## Operator answers (2026-12-22)

- **Q1, the member's name: `stamp`** (not the plan's recommended `marking`).
  Replace `marking` with `stamp` everywhere the plan uses it as the member name,
  in every file of section 3 and in the fixture names
  (`result-stamp-missing-principal.json`, and so on). The member's definition
  says, in one sentence, that in this document a stamp is not a proof: it
  reports what the Runtime applied, and nothing in it is signed. (The operator
  chose the name because the documented next step, a signed origin statement,
  would become an optional member inside `stamp`; the draft does not say that.)
  Where the plan's prose says "the marking" for the thing on the outgoing
  message, the draft may say "the stamp", so step 18 can use the same word.
- **Q2, the claims: option A.** `stamp` holds `principal` and `runtime`, both
  required, non-empty strings; `form`, `token` and `claims` go. `stamp` stays
  optional on the Result in this step.
- **Q3, the outcome's name: `possibly_sent`** (option A).
- **Q4, its meaning: option A**, the recommended text, the MUST, and the schema
  `if`/`then` requiring `recipients` (at least one) and a non-empty
  `message_id`, with one valid and two invalid fixtures.
- **The changes-appendix budget:** the cap for the core's changes appendix rises
  to **800 words** for the rest of Stage 3. The orchestrator records this in
  `revision/PLAN.md` in this change; the implementer does not edit `PLAN.md`.
- **The two renamed invalid fixtures** (the `form` fixtures, `git mv` and
  rewritten): approved.
- **`CLAUDE.md`:** the orchestrator makes the edits the plan lists (counts to
  132 fixtures, 47 valid, 85 invalid; `132 fixtures checked`; the
  "Known-wrong" bullet on `attestation` and RATS removed, with a one-line
  cleared note), approved by the operator. The implementer does not edit
  `CLAUDE.md`.

The orchestrator made the approved `CLAUDE.md` edits (2026-12-22): counts to
132 fixtures (47 valid, 85 invalid), and the "Known-wrong" `attestation` bullet
replaced by a cleared note.
