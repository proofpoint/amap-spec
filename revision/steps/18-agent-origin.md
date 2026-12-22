# Step 18: Agent origin on outgoing mail (#41) (plan)

The step can be planned as briefed. It changes no decision in
`revision/DESIGN.md` section 2: D13 requires the marking, the normative
citation of draft-chuang-agent-attribution-header-fields, a mediation field of
the core's own, removal of Agent copies and DKIM coverage, and leaves the proof
of origin as documented future work. `contract_version` stays `"2"` (Stage 3
conventions). It is an `operator` step, so the pull request stops for the
editor.

**The brief asks the editor to choose before anything is implemented.**
Section 0 sets out seven questions. **This plan recommends:**

- **Q1, the mediation field:** named `AMMP-Mediated-By`. Its value is a DKIM
  tag-list (RFC 6376 section 3.2) with one tag defined now, `r=`, the Runtime's
  domain name: `AMMP-Mediated-By: r=relay.example.com`. Unknown tags are
  ignored, so a signed statement can be added later as a new tag without a
  break. The DKIM signature that covers the stamp is made by that domain or a
  parent of it.
- **Q2, the principal's address:** from the Runtime's own configuration, never
  from anything the Agent wrote.
- **Q3, `Auto-Submitted`:** not required. One keyword-free sentence says it is
  the Runtime's policy.
- **Q4, MUST or SHOULD:** MUST, as D13's "on every message" reads.
- **Q5, `stamp` on the Result:** a MUST in prose ("in every `accepted` or
  `possibly_sent` Result for a message that carried the stamp"). The schema
  stays as step 17 left it, with `stamp` optional, because on the companion's
  same-host peer lane an `accepted` Result is for a message that never became
  mail and carried no stamp.
- **Q6, step 17's sentence** "nothing in it is signed" is reworded so it cannot
  read against D13's DKIM requirement. The operator dictated that sentence, so
  this needs the operator's yes.
- **Q7, the bibliographic entry** for the Chuang draft needs its exact title,
  which the facts given to this plan do not include.

Sections 1 to 9 implement the recommendations, and each question says what
changes under its other options. The whole plan was prototyped on a scratch
copy of this branch. With the recommendations applied and the five new
sentences classified, `make -C draft` passes, the fixture gate is unchanged
(132 fixtures, 0 unexpected), and `normdiff` against `rev-01` shows exactly 5
added sentences and nothing removed or changed.

**Two risks for the operator. Neither changes a decision.**

1. **The normative reference is a downref.** The Chuang draft is an individual
   draft in the Independent stream, intended Experimental. A Standards Track
   document's normative reference to it is a downward reference, and the core
   could not be published before it is. D13 chose this. The plan only records
   it.
2. **A Runtime that sends through a hosted provider may not be able to meet the
   DKIM rule** unless it signs the message itself before hand-off. Some
   providers sign only a fixed set of header fields. The Chuang draft has the
   same requirement for `Agent-of`, so the core adds no new burden here.
   `IMPLEMENTING.md` section 8 says how to meet it.

## 0. Questions for the editor

### 0.1 Q1: the mediation field's name and syntax

What the field is for (D13): it names the Runtime that released the message.
Its value must be extensible later with a signed statement, without a break.
The operator's word for the whole marking is **the stamp**. The stamp is
`Agent-of` plus this field, and the Result's `stamp` member reports both
(`principal`, `runtime`).

**Name.**

| Option | For | Against |
|---|---|---|
| **A. `AMMP-Mediated-By` (recommended)** | Says what the field means ("mediated by relay.example.com"), echoes the protocol's name, and uses the `AMMP-` prefix D14 gives the companion's fields. It is distinct from "the stamp", which is the pair of fields. | Longer. |
| B. `AMMP-Stamp` | The same word as the member and the section, and a future signed statement would sit inside it, as the operator foresees for the member. | "The stamp" would then name both the pair of fields and one of them. Normative text such as "the stamp covers both fields" becomes ambiguous. |
| C. `AMMP-Runtime` | Short, and parallels `stamp.runtime`. | Reads as a property of the message rather than an act. |
| D. `Mediated-By` (no prefix) | Generic, so another protocol could reuse it. | Claims a generic name for one protocol's semantics, and overlaps with whatever the Chuang draft's `Agent-attribution` becomes. |

**Value syntax.**

| Option | Shape | For | Against |
|---|---|---|---|
| **A. DKIM tag-list (recommended)** | `AMMP-Mediated-By: r=relay.example.com` | Reuses an existing grammar and its rules (RFC 6376 section 3.2): an unknown tag is ignored and a duplicated tag makes the list invalid. A tag value may contain folding whitespace, so a long signed statement can later be added as a tag such as `s=` and folded, as DKIM's `b=` is. The companion already uses this style (`k=; s=; b=`). | A one-letter tag is terse. |
| B. A domain, then `;` parameters | `AMMP-Mediated-By: relay.example.com; ...` | Reads naturally. | The rules for unknown or duplicated parameters and for folding have to be written out here. |
| C. A bare domain | `AMMP-Mediated-By: relay.example.com` | Simplest. | Has no extension point, so a signed statement would need a new field. That fails D13's "without a break". |

**What `r=` holds, and how it relates to the signature.**

| Option | Rule | For | Against |
|---|---|---|---|
| **A. A domain name, signed by that domain or a parent (recommended)** | "The Runtime MUST sign ... with a signing domain equal to the domain that `AMMP-Mediated-By` names or a parent of it, and that signature MUST cover both fields." | A recipient can check that the named Runtime's domain applied the field: the signing domain (`d=`) equals `r` or is a suffix of it on a label boundary. No public-suffix logic is needed. Allows `r=relay.example.com` with `d=example.com`. | Ties naming to signing. A Runtime that cannot sign for its own domain cannot comply. |
| B. A domain name, with no tie to the signature | "... a DKIM signature by the Runtime's domain covers both fields" | Looser. | `r=` becomes an unverifiable label: any signer could name any Runtime. |
| C. An opaque identifier, or the Runtime's address (`runtime@<domain>`) | | Matches the companion's example Runtime address. | An opaque identifier cannot be checked. An address adds a local part that means nothing here. |

The fixtures already carry `"runtime": "relay.example.com"` (step 17), which
fits A.

### 0.2 Q2: where the Runtime learns the principal's address

| Option | For | Against |
|---|---|---|
| **A. Runtime configuration (recommended)** | The Runtime "owns each Agent's identity" (Terminology), and attribution already travels by Runtime configuration (`sec-3-5`). One sentence carries the safety property: "The Runtime MUST take that address from its own configuration, never from the Submit Request or anything else the Agent wrote." How a deployment provisions it, whether a table, a directory or the provider's record of the mailbox owner, is mechanism. | None at the wire. |
| B. A new Binding Record member, for example `principal` | Lets a Connector show the principal. | The Binding Record is informational, and "a Runtime MUST NOT consult it for enforcement" (`sec-9-1`). It is also closed, so a new member is a schema change, and no Connector can read it (`sec-4`). The Runtime would still need A. Not recommended. |
| C. A Submit Request member naming the principal | | An Agent-written value: a compromised Agent could attribute its mail to any person, which breaks `sec-3-2`. Rejected. |

One constraint follows from the Chuang draft, as reported to this plan:
receivers check DMARC relaxed alignment between the address `Agent-of` names
and a passing DKIM signing domain. The principal's address must therefore be in
a domain the deployment can sign for. If the principal's organizational domain
differs from the Runtime's, the message needs a second signature (`sec-5-2`
says so in a keyword-free sentence, and `IMPLEMENTING.md` section 8 explains
it). The Chuang draft also says `Agent-of` names the responsible *human*, which
must be reachable by SMTP. The plan's text says "an address at which a person
responsible for the Agent can be reached", without a keyword. That is the Chuang
draft's rule restated, not a new one.

### 0.3 Q3: does the Runtime also set `Auto-Submitted` (RFC 3834)?

| Option | For | Against |
|---|---|---|
| **A. Its own policy (recommended)** | One keyword-free sentence: "Whether a Runtime also sets `Auto-Submitted` [RFC3834], which asks automatic responders not to answer, is its own policy; the stamp does not depend on it." `Agent-of` already tells a receiver that wants to treat agent mail differently. Setting `Auto-Submitted` also has costs that only a deployment can weigh: it silences out-of-office replies the Agent's principal may want, and some mailing lists and ticketing systems drop or deprioritize auto-submitted mail, which would silently break legitimate agent traffic. Whether an agent's composed mail is "auto-generated" in RFC 3834's sense is also debatable. | Leaves auto-responder loops to each deployment. |
| B. SHOULD set `Auto-Submitted: auto-generated` (`auto-replied` on a reply) | Widely honoured, and prevents loops with auto-responders. | It is not interoperability between the two sides of the boundary (the test of DESIGN section 3), and it carries the costs above. Adds one normative sentence (`add`, operational). |
| C. MUST | | As B, and removes the deployment's choice. |

### 0.4 Q4: is the marking MUST or SHOULD?

Under the interop test: the Runtime and the Connector do not need the stamp to
interoperate. The parties who rely on it are recipients, the outside world the
protocol protects. Only the Runtime can set it, because the Agent cannot. The
property "a recipient can tell" holds only if every conforming Runtime sets it.
Its safety parts, "principal from configuration" and "only the Runtime's
copy", protect recipients and named people from a compromised Agent.

| Option | Text | For | Against |
|---|---|---|---|
| **A. MUST (recommended)** | "A Runtime MUST set the stamp on every message it hands to the provider for a Submit Request." | D13 says "on every message an Agent submitted". A recipient can rely on it from every conforming Runtime. | Every message discloses the principal's address. Privacy Considerations says so. |
| B. SHOULD | "A Runtime SHOULD set ..."; the other sentences become "When it sets the stamp, the Runtime MUST ..." | Lets a deployment that may not disclose the principal opt out. | Departs from D13's "every message", so the operator would have to amend D13. A recipient can rely on nothing. |
| C. MUST for `AMMP-Mediated-By`, SHOULD for `Agent-of` | Splits the first sentence in two. | Always discloses that the message was mediated, and names a person only where the deployment allows it. | Also departs from D13, which names `Agent-of` on every message. |

Under every option, the other three `sec-5-2` sentences stay MUST: the source of
the principal, exactly one instance of each field, and the signature.

### 0.5 Q5: does `stamp` become required on `accepted` and `possibly_sent` Results?

Step 17's operator answer kept `stamp` optional "in this step". Step 17's plan
said: "if MUST, step 18 adds that". The finding that decides it: the
companion's same-host peer lane. "The Runtime's recipient policy recognizes a
declared edge and routes the request to the peer tree rather than to mail"
(companion `sec-peer-addr`). The sender's Result is then `accepted`, with
`message_id` set to the peer message id (`tab-peer-corr`). On one host that
message never becomes mail and carries no stamp. Peer traffic between hosts
does travel as mail, so the core's rule stamps it like any other message, and
the companion needs no change.

| Option | Change | For | Against |
|---|---|---|---|
| **A. A MUST in prose; schema unchanged (recommended)** | `sec-6-1`: "A Runtime MUST include `stamp` in every `accepted` or `possibly_sent` Result for a message that carried the stamp." Coverage `operational`. | Exact. The condition (the message carried the stamp) is not visible in the document, so a schema rule would be wrong for the peer lane. No fixture, count or site change. | Not pinned by a fixture. |
| B. Required by the schema | Wrap the existing `if`/`then` in `allOf` and add `{"if": {"required": ["outcome"], "properties": {"outcome": {"enum": ["accepted", "possibly_sent"]}}}, "then": {"required": ["stamp"]}}`. Add `stamp` to `valid/result-attachments-accepted.json`. Add `invalid/result-accepted-no-stamp.json` and `invalid/result-possibly-sent-no-stamp.json`. Counts become 134 (47 valid, 87 invalid), the core's own part 70 (25 valid, 45 invalid), in README, CONTRIBUTING, `app-h` and CLAUDE.md. `validate.py`'s docstring changes "a single if/then pair" to "if/then (no else), also inside allOf". Regenerate the site validator and `docs/`. `sec-10-2`'s table row moves `stamp` to Required with a condition. | Pinned by fixtures. `validate.py` (lines 279 to 290) and `site/assets/validator.js` (lines 305 to 310) already evaluate `if`/`then` inside `allOf`; `peer-control.schema.json` does exactly that. | A same-host peer-routed `accepted` Result would need a `stamp` reporting fields that were never set. That contradicts "it reports what the Runtime applied" unless the companion is changed too. Not recommended. |
| C. Optional, with no keyword | Say only what `stamp` reports. | Minimal. | A Connector can never rely on seeing what was disclosed in its Agent's name. |

### 0.6 Q6: step 17's sentence about signatures (from the step 17 verifier)

The current text in `sec-6-1`, dictated by the operator in step 17:

> In this document a stamp is not a proof: it reports what the Runtime applied,
> and nothing in it is signed.

After this step the stamp on the message *is* covered by a DKIM signature
(D13), so "nothing in it is signed" would read against `sec-5-2`. Proposed
(keyword-free, so no ledger row):

> In this document a stamp is not a proof of who wrote a message or for whom:
> the member carries no signature, and the DKIM signature over the fields on
> the message proves only which domain applied them (Section 11.17).

This keeps the operator's opening, "In this document a stamp is not a proof",
and says what is and is not signed. Alternative: drop the clause and keep only
"In this document a stamp is not a proof: it reports what the Runtime applied."
That loses the pointer to what the signature does prove.

### 0.7 Q7: the Chuang draft's bibliographic entry

The plan writes the entry by hand from the facts the orchestrator gathered
(Datatracker, 2026-12-21):
`draft-chuang-agent-attribution-header-fields-01`, W. Chuang and
E. Gustafsson, 2026-11-16. **The facts do not include the document's title.**
The implementer must not invent one. **The operator (or the orchestrator, from
the same session's notes) supplies the exact title with the answers.** Without
it, the implementer stops before writing the reference. The anchor proposed is
`AGENT-ATTRIBUTION`, because the draft defines two fields, `Agent-of` and
`Agent-attribution`.

## 1. Outcome

When the step is done:

- Core section 5.2, "The Stamp" (anchor `sec-5-2`, new), defines the stamp:
  `Agent-of` (cited normatively) and `AMMP-Mediated-By` (defined here, with
  ABNF and one example). It carries four normative sentences: every message,
  the principal from configuration, exactly one instance of each, and DKIM
  coverage. It also has a keyword-free sentence on `Auto-Submitted`.
- `sec-6-1`'s `stamp` text ties `principal` and `runtime` to the two fields,
  requires `stamp` on `accepted` and `possibly_sent` Results for a stamped
  message (one MUST), and rewords the step 17 sentence (Q6).
- The Non-goals say the stamp is the one part of the Runtime's handling of
  outgoing mail the core specifies. The Abstract mentions the stamp, and
  Terminology defines Principal and Stamp.
- Security Considerations gains section 11.17, "What the stamp shows". A new
  Privacy Considerations section says what the stamp exposes. IANA
  Considerations requests `AMMP-Mediated-By` in the Permanent registry.
- "Why This Work Is Brought to the IETF" gains the "Proof of origin" open
  question.
- `sec-3-5`'s list and `app-h`'s "does not prove" list each gain a bullet.
  The changes appendix's "Wire changes" entry gains one sub-bullet.
- `IMPLEMENTING.md` section 8 says how to compose and sign the stamp.
  `fixtures/validate.py`'s NOT-CHECKED docstring names the stamp. README's
  "What AMMP is not" follows the Non-goals.
- No schema, fixture, count or site change (under Q5 option A).

## 2. Findings

What was checked, and how.

1. **Where the normative text must live.** `draft/tools/normative.py`
   `in_coverage_scope` puts a sentence in coverage scope only if its innermost
   section anchor matches `sec-(\d+)` with 3 to 10, or is `sec-directory`,
   `sec-roster` or `sec-peer*`. A new section anchored `sec-stamp` would put its
   MUSTs out of scope, silently unclassified. The brief requires each to have a
   class. Hence `sec-5-2`, a subsection of "Outbound: Submit Request", which
   already holds the compose-time rules (header injection).
2. **Numbering must not move.** `check_render.py --core` (`check_core_citations`)
   fails if the companion's `<xref target="AMMP" section="N">` numbers no longer
   match the core's. The companion cites 1.5, 2.1, 3.1, 3.2, 4, 4.1, 4.2, 5,
   5.1, 6, 6.1, 7, 7.1, 7.2, 8, 9, 10, 10.1, 10.2, 11.15, C, D and G (counted
   with `grep -o`). Adding `sec-5-2` after 5.1, `sec-11-17` after 11.16, and
   Privacy Considerations after section 11 (making IANA section 13) moves none
   of those. A new top-level section between 6 and 7 would renumber 7 to 11 and
   fail the gate, so it was rejected. `grep` found no "Section 12" or "§12"
   citation in non-frozen files.
3. **Prototype.** A copy of this branch was made in the scratchpad, every text
   change in section 4 was applied, and `make -C draft` was run. xml2rfc 3.34.1
   rendered it, including `<sourcecode type="abnf">`, with only the two
   warnings it always prints (consensus, document date). `check_render` passed
   for both drafts ("section numbers for the core match it"). `sync_sources`
   passed. `check_coverage` failed only on the 5 new sentences, then passed once
   they were classified. `validate.py` printed "132 fixtures checked, 0
   unexpected" and the peer cases line unchanged.
   `make -C draft normdiff BASE=rev-01` printed "5 added, 0 removed, 0 changed"
   for the core and nothing for the companion.
4. **Sentence splitting (a trap avoided).** `normative.py` splits sentences
   only before a capital, a quote, a parenthesis or a bracket. An
   `<xref target="X"/>` with no text vanishes from the extracted text. In the
   first draft, "... MUST cover both fields. `<xref AGENT-ATTRIBUTION/>` also
   requires ..." merged two sentences into one entry, because the next visible
   word was "also". The plan's wording starts that sentence with
   `<tt>Agent-of</tt>`. **Keep the texts in section 4 exactly**, or re-emit the
   ids with `python3 draft/tools/check_coverage.py draft/draft-amap.xml --emit`.
5. **Sentence ids** from the prototype (valid only for the exact texts in
   section 4): `c71cfd0b564b`, `4a6764726768`, `6b1774ed0c6d`, `885288bdcc05`
   (`sec-5-2`), and `b472ff398c24` (`sec-6-1`).
6. **Lengths.** Core `wc -w dist/draft-rapp-ammp-01.txt`: 19286 today, 20566
   with the prototype (cap 24,000). The changes appendix (step 17's awk command,
   section 7): 664 today, 711 with the prototype (cap 800). That leaves 89 words
   for step 21.
7. **The validators.** Under Q5 option B, `validate.py` (`validate()`, lines
   279 to 290) recurses into `allOf` subschemas and evaluates `if`/`then` in each.
   `site/assets/validator.js` does the same (lines 305 to 310). Option A changes
   no schema, so neither validator is touched.
8. **The peer lane.** Companion `sec-peer-addr` ("Sending needs no new wire
   shape ... routes the request to the peer tree rather than to mail") and
   `tab-peer-corr` (`message_id` on the sender's Result is the peer message id).
   These are why the Result rule is conditioned on "a message that carried the
   stamp", and why the first rule says "hands to the provider". Peer traffic
   between hosts is mail and gets stamped. The companion's carriage rules sign
   their own fields and are unaffected.
9. **The Agent cannot set header fields in the core today.** The Submit Request
   is closed and has no header member. CR, LF and NUL are rejected or stripped
   in composed header fields (`sec-5-1`), and `body_text` follows the header
   section the Runtime ends. An Agent copy can still arrive by other routes: an
   inner path in a Runtime built from several components (`sec-3-5`), or a
   future member. So D13's "removes any copy the Agent supplied" is stated as
   the property ("exactly one instance of each field, the one the Runtime set"),
   and the removal itself goes to `IMPLEMENTING.md` section 8.
10. **References were written without network access** (Stage 3 convention).
    RFC 3864 is copied from the companion's entry. RFC 5234, 6376, 3834, 6973,
    7489 and 8601 are written from the plan's knowledge (section 4.13). The
    section numbers cited inside RFC 6376 (3.2, Tag=Value Lists; 3.5, the
    DKIM-Signature field, where `domain-name` is defined) are from memory and
    could not be checked offline: **the editor confirms them before posting.**
    Also for the editor: RFC 7489 may since have been obsoleted by DMARCbis. If
    so, the citation changes at posting.
11. **What the Chuang draft says** is taken from the orchestrator's summary,
    not read (no network). It has no IANA actions, so `Agent-of` is
    unregistered. The core does not register it, because it is not ours, and
    IANA Considerations says so.
12. **`fixtures/validate.py`'s docstring** lists what a green run does not
    prove, and coverage notes cite it. Adding a bullet changes no check.
13. **Dead ends.**
    - Do not put the stamp rules in Privacy, IANA or Security
      Considerations: they are out of coverage scope.
    - Do not cite the removed-in-RFC section `sec-why-ietf` from `sec-5-2`. It
      disappears at publication.
    - Do not write `@gmail.com` in any example: `check_render.py` forbids that
      substring.
    - Do not use `<xref section=...>` to cite the Chuang draft: its section
      numbers were not checked.

## 3. Files

| File | Change |
|---|---|
| `draft/draft-amap.xml` | Section 4's text changes (4.1 to 4.13) |
| `draft/coverage.toml` | 5 new entries, class `operational`, notes as in section 4.14 |
| `IMPLEMENTING.md` | Section 8: "Serves" line and three paragraphs (section 4.15) |
| `fixtures/validate.py` | Docstring only: one NOT-CHECKED bullet (section 4.16). No code change |
| `README.md` | "What AMMP is not", "Not a mail transport" bullet (section 4.17) |
| `revision/ledger.md` | Rows 18-1 to 18-5 (section 5) |
| `dist/draft-rapp-ammp-01.xml`, `dist/draft-rapp-ammp-01.txt` | Regenerated by `make -C draft`, never edited |

Not changed under the recommendations: `schemas/`, `fixtures/valid/`,
`fixtures/invalid/`, `draft/peer/`, `site/`, `docs/`, `CONFORMANCE.md`,
`draft/README.md`, `CONTRIBUTING.md`, `spec/`, `.github/`, `.claude/`,
`revision/PLAN.md`, `revision/DESIGN.md`. Q5 option B would add the files
listed in its row.

**CLAUDE.md** (made by the orchestrator with the operator's approval, never by
the implementer). No edit is required under the recommendations: no count,
file name or version changes, and the "not a mail transport" line still holds.
One optional edit is proposed for "Known-open items":

> - **The core cites draft-chuang-agent-attribution-header-fields normatively**
>   (D13) for `Agent-of`: an individual, Independent-stream draft, intended
>   Experimental. That is a downward reference, and `Agent-of` has no IANA
>   registration yet. Tracked, not a defect.

## 4. Text changes

All in `draft/draft-amap.xml` unless stated. Text in blocks is the new XML,
indented as its neighbours. Each old text was matched exactly once in the
prototype.

### 4.1 Abstract (second `<t>`)

Replace:

```
including a direction-aware
unknown-member tolerance rule; and two conformance classes.
```

with:

```
including a direction-aware
unknown-member tolerance rule; the header fields with which a runtime marks
mail an agent submitted; and two conformance classes.
```

### 4.2 `sec-non-goals`, first bullet ("AMMP is not a mail transport")

Replace `whatever the runtime does with a mail
provider is out of scope.</t>` with:

```
whatever the runtime does with a mail
provider is out of scope, except the stamp (<xref target="sec-5-2"/>): the
header fields that mark a message as one an Agent submitted.</t>
```

### 4.3 `sec-why-ietf`, the open-questions list

Insert a new `<li>` before the one starting `<strong>A consumption
signal.</strong>`:

```
          <li>
            <t><strong>Proof of origin.</strong> The stamp
(<xref target="sec-5-2"/>) is covered by a DKIM signature, and DKIM
<xref target="RFC6376"/> and DMARC <xref target="RFC7489"/> prove only the
signing domain: a recipient learns which domain released the message, not
which Agent wrote it or for whom. Proof of the Agent and the principal is the
likely next step: a signed origin statement, in the form
<xref target="AMMP-PEER"/> uses for its peer statement, whose claims are
limited to facts (the Runtime, the Agent, the principal, the time, and a
binding to the Message-ID and the body), signed with keys a recipient can
discover in the DNS or at a well-known location, and whose verification a
recipient records in Authentication-Results <xref target="RFC8601"/>. It could
travel as a new tag of <tt>AMMP-Mediated-By</tt>, or in the Agent-attribution
field that <xref target="AGENT-ATTRIBUTION"/> reserves; the authors would
rather converge on one carrier than define two.</t>
          </li>
```

"in the form AMMP-PEER uses for its peer statement" is deliberate. It is true
before and after step 19 (D12's compact JWS), which may land after this step.
The last sentence, about Agent-attribution, goes beyond the brief's list. It
answers the "Alignment with related work" bullet in the same section, and the
operator may cut it.

### 4.4 `terminology`

Insert, in alphabetical position, before the `<li>` for **Result**:

```
        <li>
          <t><strong>Principal</strong> — the party an Agent acts for. The stamp
names it by an address (<xref target="sec-5-2"/>).</t>
        </li>

```

and before the `<li>` for **Submit Request**:

```
        <li>
          <t><strong>Stamp</strong> — the header fields with which a Runtime marks
each message an Agent submitted as written by an Agent and released by that
Runtime (<xref target="sec-5-2"/>); the Result's <tt>stamp</tt> member
reports them.</t>
        </li>

```

### 4.5 `sec-3-5` (informative), the list of obligations easy to lose

Insert before the `<li>` starting `attribution is carried between components by
Runtime configuration,`:

```
          <li>
            <t>the stamp is set, and covered by the Runtime's DKIM signature, on
every message handed to the provider, whichever component composes or signs it
(<xref target="sec-5-2"/>);</t>
          </li>
```

### 4.6 New `sec-5-2`, "The Stamp"

Insert after the closing `</section>` of `sec-5-1`, before the `</section>`
that closes `sec-5`:

```
      <section anchor="sec-5-2">
        <name>The Stamp</name>
        <t>The <strong>stamp</strong> lets a recipient tell that a message was
written by an Agent and released through a Runtime. It is two header fields
that the Runtime sets: <tt>Agent-of</tt>, defined in
<xref target="AGENT-ATTRIBUTION"/>, names the principal, and
<tt>AMMP-Mediated-By</tt>, defined here, names the Runtime. The Result reports
the stamp (<xref target="sec-6-1"/>).</t>
        <ul spacing="normal">
          <li>
            <t><strong>Every message.</strong> A Runtime MUST set the stamp on
every message it hands to the provider for a Submit Request.</t>
          </li>
          <li>
            <t><strong>The principal.</strong> <tt>Agent-of</tt> names the
principal by an address at which a person responsible for the Agent can be
reached. The Runtime MUST take that address from its own configuration, never
from the Submit Request or anything else the Agent wrote.</t>
          </li>
          <li>
            <t><strong>Only the Runtime's.</strong> The message MUST carry
exactly one instance of each field, the one the Runtime set, so that no copy
the Agent supplied, by any route, reaches a recipient.</t>
          </li>
          <li>
            <t><strong>Signed.</strong> The Runtime MUST sign the message with
DKIM <xref target="RFC6376"/>, with a signing domain equal to the domain that
<tt>AMMP-Mediated-By</tt> names or a parent of it, and that signature MUST
cover both fields. <tt>Agent-of</tt> also needs a signature aligned with
the principal's address (<xref target="AGENT-ATTRIBUTION"/>), which may be a
second one.</t>
          </li>
        </ul>
        <t>The syntax of <tt>AMMP-Mediated-By</tt>, in ABNF
<xref target="RFC5234"/>, is:</t>
        <sourcecode type="abnf"><![CDATA[
ammp-mediated-by = "AMMP-Mediated-By:" tag-list CRLF
                     ; tag-list: [RFC6376], Section 3.2
mediated-r-tag   = %x72 [FWS] "=" [FWS] domain-name
                     ; domain-name: [RFC6376], Section 3.5
]]></sourcecode>
        <t>The value follows the rules of <xref target="RFC6376" section="3.2"/>:
a tag that a reader does not recognize is ignored, so a later revision can add
one, such as a signed statement, without a break. This document defines one
tag, <tt>r</tt>, which the field always carries: the Runtime's domain name.
For example:</t>
        <sourcecode type="text"><![CDATA[
Agent-of: owner@example.com
AMMP-Mediated-By: r=relay.example.com
]]></sourcecode>
        <t>Whether a Runtime also sets <tt>Auto-Submitted</tt>
<xref target="RFC3834"/>, which asks automatic responders not to answer, is
its own policy; the stamp does not depend on it.</t>
      </section>
```

Under the other options:
- Q1 name B, C or D: replace `AMMP-Mediated-By` throughout (this section,
  4.3, 4.7, 4.8, 4.10, 4.11, 4.12, 4.15, 4.17).
- Q1 syntax B: replace the ABNF and the paragraph after it with a domain
  followed by `*( [CFWS] ";" [CFWS] token "=" ( token / quoted-string ) )`, and
  say that unknown parameters are ignored and that a value may be folded.
- Q1 signature B: the **Signed** sentence becomes "The Runtime MUST sign the
  message with DKIM, under a domain it is authorized to sign for, and that
  signature MUST cover both fields."
- Q3 B: the last paragraph becomes "A Runtime SHOULD also set
  `Auto-Submitted: auto-generated` [RFC3834], or `auto-replied` on a reply, so
  that automatic responders do not answer." That is a sixth ledger row (`add`,
  operational), and RFC 3834 moves to the normative references.
- Q4 B or C: as in section 0.4.

### 4.7 `sec-6-1`, the `recipients` / `stamp` bullet

Replace:

```
assigned. <tt>stamp</tt>, on an <tt>accepted</tt> or
<tt>possibly_sent</tt> Result, reports how the Runtime marked the message as
one an Agent submitted: <tt>principal</tt> is the address it named as the
party the Agent acts for, and <tt>runtime</tt> the identifier it named for
itself as the Runtime that released the message. In this document a stamp is
not a proof: it reports what the Runtime applied, and nothing in it is signed.
A Connector surfaces it and does not verify it.</t>
```

with:

```
assigned. <tt>stamp</tt> reports the stamp the Runtime set on the message
(<xref target="sec-5-2"/>): <tt>principal</tt> is the address its
<tt>Agent-of</tt> field names, and <tt>runtime</tt> the domain its
<tt>AMMP-Mediated-By</tt> field names. A Runtime MUST include <tt>stamp</tt>
in every <tt>accepted</tt> or <tt>possibly_sent</tt> Result for a message that
carried the stamp. In this document a stamp is not a proof of who wrote a
message or for whom: the member carries no signature, and the DKIM signature
over the fields on the message proves only which domain applied them
(<xref target="sec-11-17"/>). A Connector surfaces it and does not verify
it.</t>
```

Q5 option C: drop the MUST sentence. Q5 option B: replace it with "The
schema requires it on an `accepted` or `possibly_sent` Result." and apply option
B's file changes. Q6 alternative: replace the "In this document ..." sentence
with "In this document a stamp is not a proof: it reports what the Runtime
applied."

### 4.8 New `sec-11-17`, "What the stamp shows"

Insert after the closing `</section>` of `sec-11-16`, inside `sec-11`:

```
      <section anchor="sec-11-17">
        <name>What the stamp shows</name>
        <t>An Agent that could set <tt>Agent-of</tt> could attribute its mail
to any person; the Runtime sets it from its own configuration and lets no
copy the Agent supplied through (<xref target="sec-5-2"/>). The DKIM
signature that covers the stamp stops a party after the Runtime from altering
it. An instance added after signing is not covered, and a signature that lists
each field name once more than the field occurs makes such an addition break
it (<xref target="AMMP-IMPL"/>, section 8). The signature proves the signing
domain only: a recipient learns which domain released the message as one an
Agent wrote, not which Agent wrote it, nor that the principal approved it. A
message without a stamp is not evidence that a person wrote it, since only a
Runtime that implements this document sets one.</t>
      </section>
```

(Keyword-free, so no sentence id depends on it. The prototype used this exact
text.)

### 4.9 New Privacy Considerations section

Insert after the closing `</section>` of `sec-11`, before `<section
anchor="sec-12">`:

```
    <section anchor="sec-privacy">
      <name>Privacy Considerations</name>
      <t>The stamp (<xref target="sec-5-2"/>) discloses three things to every
recipient, and to every system that carries or stores the message
<xref target="RFC6973"/>: that an Agent wrote the message; the principal's
address, which links the Agent's correspondence to a person who may not
otherwise appear in it; and the Runtime's domain, which can identify the
organization or service that operates the Agent. The deployment chooses the
address it configures for the principal, knowing that recipients will see it
and may use it. The Result's <tt>stamp</tt> tells the Agent the same facts, so
what was disclosed in its name is visible on its side of the boundary. Apart
from the stamp, this protocol defines nothing that leaves the Runtime's
host.</t>
    </section>
```

Keyword-free, which is required: the anchor is outside coverage scope.

### 4.10 `sec-12`, IANA Considerations

Replace the first `<t>` ("This document requests no IANA action. ... registered
by `<xref target="AMMP-PEER"/>`.") with:

```
      <t>IANA is requested to register the following header field in the
"Permanent Message Header Field Names" registry, following the procedure of
<xref target="RFC3864"/>:</t>
      <table anchor="tab-iana-headers">
        <name>Header field registration</name>
        <thead>
          <tr>
            <th align="left">Header Field Name</th>
            <th align="left">Protocol</th>
            <th align="left">Status</th>
            <th align="left">Reference</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td align="left">AMMP-Mediated-By</td>
            <td align="left">mail</td>
            <td align="left">standard</td>
            <td align="left"><xref target="sec-5-2"/> of this document</td>
          </tr>
        </tbody>
      </table>
      <t>Change controller: IETF.</t>
      <t>This document does not register <tt>Agent-of</tt>, which
<xref target="AGENT-ATTRIBUTION"/> defines. The header fields that the
peer-origin profile carries between hosts are registered by
<xref target="AMMP-PEER"/>.</t>
```

The columns match the companion's table, which step 20 moves to the Permanent
registry (D14). `sec-iana-open` is unchanged ("This document creates no
registry" is still true).

### 4.11 `app-h`, "What a green run does not prove"

Insert before the last `<li>` (the one starting `What an implementation does
with a valid document`):

```
        <li>
          <t>The stamp on each message handed to the provider: both fields set
once, the principal taken from the Runtime's configuration, the DKIM signature
covering both, and <tt>stamp</tt> in the Result (<xref target="sec-5-2"/>,
<xref target="sec-6-1"/>).</t>
        </li>
```

### 4.12 `app-history`, the "Wire changes" entry

After the sub-bullet that ends `<tt>possibly_sent</tt> reports a send the
Runtime cannot confirm (<xref target="sec-6-1"/>).</t></li>`, add:

```
            <li>
              <t>A Runtime stamps every message an Agent submitted:
<tt>Agent-of</tt> <xref target="AGENT-ATTRIBUTION"/> names the principal, a
new <tt>AMMP-Mediated-By</tt> field names the Runtime, and a DKIM signature
covers both (<xref target="sec-5-2"/>). The Result's <tt>stamp</tt> reports
them, and the Non-goals, a new Privacy Considerations section and IANA
Considerations follow.</t>
            </li>
```

The appendix's opening "Only the last entry below alters the wire" stays true.
No earlier entry is tightened (Stage 3 convention). The total is 711 of 800
words.

### 4.13 References

`sortRefs="true"` orders them, so insert anywhere in each group.

**Normative** (inside `<references anchor="sec-normative-references">`):

```
        <reference anchor="AGENT-ATTRIBUTION" target="https://datatracker.ietf.org/doc/draft-chuang-agent-attribution-header-fields/">
          <front>
            <title><!-- the exact title, from the operator's answer to Q7 --></title>
            <author initials="W." surname="Chuang"/>
            <author initials="E." surname="Gustafsson"/>
            <date year="2026" month="November" day="16"/>
          </front>
          <seriesInfo name="Internet-Draft" value="draft-chuang-agent-attribution-header-fields-01"/>
        </reference>
        <reference anchor="RFC3864" target="https://www.rfc-editor.org/info/rfc3864">
          <front>
            <title>Registration Procedures for Message Header Fields</title>
            <author fullname="G. Klyne" initials="G." surname="Klyne"/>
            <author fullname="M. Nottingham" initials="M." surname="Nottingham"/>
            <author fullname="J. Mogul" initials="J." surname="Mogul"/>
            <date month="September" year="2004"/>
          </front>
          <seriesInfo name="BCP" value="90"/>
          <seriesInfo name="RFC" value="3864"/>
          <seriesInfo name="DOI" value="10.17487/RFC3864"/>
        </reference>
        <reference anchor="RFC5234" target="https://www.rfc-editor.org/info/rfc5234">
          <front>
            <title>Augmented BNF for Syntax Specifications: ABNF</title>
            <author fullname="D. Crocker" initials="D." role="editor" surname="Crocker"/>
            <author fullname="P. Overell" initials="P." surname="Overell"/>
            <date month="January" year="2008"/>
          </front>
          <seriesInfo name="STD" value="68"/>
          <seriesInfo name="RFC" value="5234"/>
          <seriesInfo name="DOI" value="10.17487/RFC5234"/>
        </reference>
        <reference anchor="RFC6376" target="https://www.rfc-editor.org/info/rfc6376">
          <front>
            <title>DomainKeys Identified Mail (DKIM) Signatures</title>
            <author fullname="D. Crocker" initials="D." role="editor" surname="Crocker"/>
            <author fullname="T. Hansen" initials="T." role="editor" surname="Hansen"/>
            <author fullname="M. Kucherawy" initials="M." role="editor" surname="Kucherawy"/>
            <date month="September" year="2011"/>
          </front>
          <seriesInfo name="STD" value="76"/>
          <seriesInfo name="RFC" value="6376"/>
          <seriesInfo name="DOI" value="10.17487/RFC6376"/>
        </reference>
```

**Informative** (inside `<references anchor="sec-informative-references">`):

```
        <reference anchor="RFC3834" target="https://www.rfc-editor.org/info/rfc3834">
          <front>
            <title>Recommendations for Automatic Responses to Electronic Mail</title>
            <author fullname="K. Moore" initials="K." surname="Moore"/>
            <date month="August" year="2004"/>
          </front>
          <seriesInfo name="RFC" value="3834"/>
          <seriesInfo name="DOI" value="10.17487/RFC3834"/>
        </reference>
        <reference anchor="RFC6973" target="https://www.rfc-editor.org/info/rfc6973">
          <front>
            <title>Privacy Considerations for Internet Protocols</title>
            <author fullname="A. Cooper" initials="A." surname="Cooper"/>
            <author fullname="H. Tschofenig" initials="H." surname="Tschofenig"/>
            <author fullname="B. Aboba" initials="B." surname="Aboba"/>
            <author fullname="J. Peterson" initials="J." surname="Peterson"/>
            <author fullname="J. Morris" initials="J." surname="Morris"/>
            <author fullname="M. Hansen" initials="M." surname="Hansen"/>
            <author fullname="R. Smith" initials="R." surname="Smith"/>
            <date month="July" year="2013"/>
          </front>
          <seriesInfo name="RFC" value="6973"/>
          <seriesInfo name="DOI" value="10.17487/RFC6973"/>
        </reference>
        <reference anchor="RFC7489" target="https://www.rfc-editor.org/info/rfc7489">
          <front>
            <title>Domain-based Message Authentication, Reporting, and Conformance (DMARC)</title>
            <author fullname="M. Kucherawy" initials="M." role="editor" surname="Kucherawy"/>
            <author fullname="E. Zwicky" initials="E." role="editor" surname="Zwicky"/>
            <date month="March" year="2015"/>
          </front>
          <seriesInfo name="RFC" value="7489"/>
          <seriesInfo name="DOI" value="10.17487/RFC7489"/>
        </reference>
        <reference anchor="RFC8601" target="https://www.rfc-editor.org/info/rfc8601">
          <front>
            <title>Message Header Field for Indicating Message Authentication Status</title>
            <author fullname="M. Kucherawy" initials="M." surname="Kucherawy"/>
            <date month="May" year="2019"/>
          </front>
          <seriesInfo name="RFC" value="8601"/>
          <seriesInfo name="DOI" value="10.17487/RFC8601"/>
        </reference>
```

`draft/bib/` need not gain these files; it is a convenience store, and the
build reads only the inlined entries.

### 4.14 `draft/coverage.toml`

Append five entries, all `class = "operational"`, each with `section`,
`id`, `text` exactly as `check_coverage.py --emit` prints them, and these
notes (end each with "Classified in step 18."):

- `c71cfd0b564b` (`sec-5-2`, every message): "The stamp is a property of
  the mail message, not of any Volume document; listed in the NOT-CHECKED
  docstring of fixtures/validate.py. Check: submit a valid request, capture the
  message as handed to the provider, and confirm one Agent-of naming the
  configured principal and one AMMP-Mediated-By whose r= is the Runtime's
  domain; repeat for a request held for human review and then released
  (IMPLEMENTING.md section 8)."
- `4a6764726768` (`sec-5-2`, principal from configuration): "Runtime
  configuration is not a document. Check: submit requests whose subject, body
  and an attached message/rfc822 part carry an Agent-of line naming another
  address, and confirm that the sent message's Agent-of names only the
  configured principal."
- `6b1774ed0c6d` (`sec-5-2`, exactly one instance): "A property of the
  composed message. Check: in a Runtime built from several components, add an
  Agent-of and an AMMP-Mediated-By field to the message before the component
  that signs it, and confirm that the message handed to the provider carries
  exactly one of each, the Runtime's (IMPLEMENTING.md section 8)."
- `885288bdcc05` (`sec-5-2`, signed): "A property of the DKIM signature on
  the sent message. Check: verify the signature on a captured message, and
  confirm that its d= equals the r= domain or a parent of it and that its h=
  lists Agent-of and AMMP-Mediated-By."
- `b472ff398c24` (`sec-6-1`, stamp in the Result): "The schema pins the
  member's shape only (valid/result-accepted.json,
  valid/result-possibly-sent.json; invalid/result-stamp-missing-principal.json,
  invalid/result-stamp-missing-runtime.json). Whether a Result was for a
  message that carried the stamp (mail, as against the companion's same-host
  peer lane) is not visible in the document. Check: submit a request and
  confirm that the accepted Result's stamp equals the Agent-of address and the
  r= domain on the sent message."

### 4.15 `IMPLEMENTING.md` section 8, "Composing outbound mail"

Keep the heading and number. Replace the *Serves* line with:

```
*Serves:* core draft, "Outbound: Submit Request", "Field semantics and
obligations": "Recipient syntax and header-injection discipline", and "The
Stamp"; "Security Considerations": "Recipient policy and header injection" and
"What the stamp shows".
```

Append at the end of the section, before `## 9.`:

```
The stamp is set last, just before the message is signed. The composer
removes any `Agent-of` or `AMMP-Mediated-By` field already present in what it
was handed, then sets each once: `Agent-of` from the principal configured for
the Agent's Namespace, and `AMMP-Mediated-By: r=<domain>` with the Runtime's
own domain. In a Runtime built from several components, the component that
signs cannot assume that an earlier one removed them, so it removes them
again. A Runtime with no principal configured for an Agent has a
configuration fault, not a policy decision to make; it refuses that Agent's
requests with a `rejected` Result rather than sending them unstamped. The
Result's `stamp` copies the values set: `principal` is the address in
`Agent-of`, and `runtime` the domain in `r=`.

The DKIM signature lists `Agent-of` and `AMMP-Mediated-By` in its `h=` tag
once more than each occurs in the message. RFC 6376 describes this: a header
field name listed in `h=` with no matching instance signs the absence of
another, so an instance added after signing breaks the signature. Its signing
domain is the `r=` domain or a parent of it.

The draft-chuang-agent-attribution-header-fields document asks receivers to
check that the address in `Agent-of` is aligned with a passing DKIM signing
domain. Where the principal's address is in a different organizational domain
from the Runtime's, the message therefore carries two signatures: one by the
Runtime's domain, and one aligned with the principal's address. A Runtime that
hands messages to a hosted provider that signs only a fixed set of header
fields signs the message itself before handing it over, since the provider's
signature may cover neither field.
```

No uppercase BCP 14 keyword. The verifier's grep in section 7 checks that.

### 4.16 `fixtures/validate.py`, docstring only

In the NOT-CHECKED list, after the bullet "compose-time header protection
...", add:

```
  - the stamp on outgoing mail (the draft's "Outbound: Submit Request", "The
    Stamp"): exactly one Agent-of and one AMMP-Mediated-By on each message
    handed to the provider, the principal taken from runtime configuration,
    both covered by a DKIM signature of the runtime's domain, and `stamp` in
    the accepted or possibly_sent result for such a message: properties of a
    mail message and of runtime configuration, which no document validator
    sees.
```

### 4.17 `README.md`, "What AMMP is not"

The first bullet becomes:

```
- **Not a mail transport.** It neither defines nor replaces SMTP or IMAP, and
  composes with provider-side infrastructure rather than displacing it. The
  AMMP interface is between a runtime and its agent connector, not between
  the mail systems of two companies. Its one mark on outgoing mail is the
  stamp: header fields that tell a recipient an agent wrote the message and
  which runtime released it.
```

## 5. Proposed ledger

Five `add` rows, all in the core. The ids are those of the texts in section 4.
Append to `revision/ledger.md` in its format. Write "Operator answers Q1 to Q7
(date)" where the operator's answers change a row.

| Id | Section (anchor) | -00 sentence (start) | Outcome | New text, or where the property is stated | Mechanism now lives |
|---|---|---|---|---|---|
| 18-1 | `sec-5-2` | (new; no -00 sentence) | add | "A Runtime MUST set the stamp on every message it hands to the provider for a Submit Request." (`c71cfd0b564b`). Why: D13. A recipient can tell that a message was written by an Agent and released through a Runtime only if every conforming Runtime marks it, and only the Runtime can, because the Agent has no header path. This binds the Runtime toward the outside world rather than toward the Connector. Its interop partner is a recipient implementing `AGENT-ATTRIBUTION`. MUST rather than SHOULD is the operator's Q4. "Hands to the provider" keeps the companion's same-host peer lane, which is not mail, out of scope. | `IMPLEMENTING.md` section 8 |
| 18-2 | `sec-5-2` | (new) | add | "The Runtime MUST take that address from its own configuration, never from the Submit Request or anything else the Agent wrote." (`4a6764726768`). Safety against the other side: an Agent-supplied principal would let a compromised Agent attribute its mail to any person (`sec-3-2`, `sec-11-17`). The sentence names only the forbidden source; how the configuration is provisioned is mechanism. | `IMPLEMENTING.md` section 8 |
| 18-3 | `sec-5-2` | (new) | add | "The message MUST carry exactly one instance of each field, the one the Runtime set, so that no copy the Agent supplied, by any route, reaches a recipient." (`6b1774ed0c6d`). D13's "removes any copy the Agent supplied", stated as the property, not the removal. Safety: a second `Agent-of` beside the Runtime's would carry an Agent-chosen name to recipients. | `IMPLEMENTING.md` section 8 (removal in each signing component) |
| 18-4 | `sec-5-2` | (new) | add | "The Runtime MUST sign the message with DKIM, with a signing domain equal to the domain that AMMP-Mediated-By names or a parent of it, and that signature MUST cover both fields." (`885288bdcc05`). D13 ("its DKIM signature covers both"). Interop: a recipient can rely on the fields only if a signature by the named Runtime's domain covers them. The domain tie (Q1) makes `r=` checkable. Unsure: whether a deployment that sends through a hosted provider can meet it without signing itself (see the plan's risks). | `IMPLEMENTING.md` section 8 (`h=` listing each name once more than it occurs; two signatures) |
| 18-5 | `sec-6-1` (`recipients` / `stamp` bullet) | (new) | add | "A Runtime MUST include stamp in every accepted or possibly_sent Result for a message that carried the stamp." (`b472ff398c24`). Interop: a Connector surfaces to its Agent what was disclosed in the Agent's name, and can rely on seeing it only if it is always present. Not in the schema (Q5): the condition is not visible in the document, and the companion's same-host peer-routed `accepted` Results carry no stamp. Unsure: under the strict interop test this could be a SHOULD, since nothing breaks without it; the editor decides. | — |

The keyword-free rewording of step 17's sentence (Q6) and the new keyword-free
paragraphs need no rows. `normdiff` confirms they are not normative.

## 6. Acceptance

| # | Criterion | Check |
|---|---|---|
| A1 | (brief) `Agent-of` is set on every submitted message, naming the principal, with the Chuang draft cited normatively | `sec-5-2` has 18-1 and 18-2. `grep -n 'anchor="AGENT-ATTRIBUTION"' draft/draft-amap.xml` finds it inside `sec-normative-references` (one hit, between the normative `<references>` tags) |
| A2 | (brief) A mediation field of the core's own names the Runtime and is extensible without a break | `sec-5-2` has the ABNF, the "unknown tag is ignored" sentence and the example |
| A3 | (brief) Only the Runtime sets them; any Agent copy removed; DKIM covers both; the Result's member reports them | Rows 18-3, 18-4 and 18-5. The `sec-6-1` text ties `principal` and `runtime` to the fields |
| A4 | (brief) Non-goals amended; Privacy Considerations say what is exposed; IANA registers the field in the Permanent registry | Sections 4.2, 4.9 and 4.10 are present. `grep -n 'Permanent Message Header Field Names' draft/draft-amap.xml` gives one hit, in `sec-12` |
| A5 | (brief) The open question documents DKIM/DMARC's limit and the likely direction: a signed statement in the companion's profile, factual claims, discoverable keys, `Authentication-Results` | Section 4.3's bullet is in `sec-why-ietf` |
| A6 | (brief) The core says each of these once | `grep -c 'Permanent Message Header Field Names'` is 1. "Proof of origin" appears once. The stamp's four rules appear only in `sec-5-2` (`normdiff`: the four `sec-5-2` sentences) |
| A7 | (brief) Each new normative sentence has a ledger row and a coverage class | `normdiff` lists exactly 5 added sentences (core), 0 removed, 0 changed; companion none. Rows 18-1 to 18-5 cite those 5 ids. `check_coverage` passes, and the 5 entries are `operational` with notes |
| A8 | (brief) The gate passes | `python3 fixtures/validate.py && make -C draft` exits 0 |
| A9 | (own) Q6: no sentence in `sec-6-1` says the stamp is unsigned without saying what DKIM covers | `grep -n 'nothing in it is signed' draft/draft-amap.xml` finds nothing. The new sentence is present |
| A10 | (own) Lengths | `wc -w dist/draft-rapp-ammp-01.txt` ≤ 24000 (about 20,570). Changes appendix ≤ 800 (about 711) |
| A11 | (own) The companion's citations of the core still resolve, with no renumbering | `make -C draft` output includes "section numbers for the core match it" |
| A12 | (own) Out-of-scope sections carry no BCP 14 keyword | Section 7, item 5 |
| A13 | (own) `IMPLEMENTING.md` keeps its numbering and has no keyword | `grep -n '^##' IMPLEMENTING.md` is unchanged against `rev-01`. Section 8 has no uppercase keyword |
| A14 | (own) Scope: nothing outside section 3's files | `git diff --stat rev-01` lists only those files |
| A15 | (own) The Chuang entry's title is the operator's, not invented | The `<title>` matches the answer to Q7 |
| A16 | (own) The fixture gate's counts are unchanged | "132 fixtures checked, 0 unexpected" |

## 7. Verification

```sh
cd "$(git rev-parse --show-toplevel)"

# 1. gate (A8, A11, A16)
python3 fixtures/validate.py && make -C draft && make -C draft reproducible
git diff --exit-code -- dist/

# 2. normative diff (A7): core 5 added, 0 removed, 0 changed; companion none
make -C draft normdiff BASE=rev-01

# 3. ledger ids match normdiff (A7)
for id in c71cfd0b564b 4a6764726768 6b1774ed0c6d 885288bdcc05 b472ff398c24; do
  grep -c "$id" revision/ledger.md draft/coverage.toml; done   # each >= 1 in both

# 4. placement and once-only (A1, A4, A6, A9)
grep -n 'anchor="sec-5-2"\|anchor="sec-11-17"\|anchor="sec-privacy"' draft/draft-amap.xml
grep -c 'Permanent Message Header Field Names' draft/draft-amap.xml     # 1
grep -c 'Proof of origin' draft/draft-amap.xml                          # 1
grep -n 'nothing in it is signed' draft/draft-amap.xml                  # nothing
python3 - <<'EOF'
import re
s = open('draft/draft-amap.xml').read()
n = s.index('<references anchor="sec-normative-references">')
i = s.index('<references anchor="sec-informative-references">')
a = s.index('anchor="AGENT-ATTRIBUTION"')
print('AGENT-ATTRIBUTION normative:', n < a < i)
EOF

# 5. no keyword where coverage cannot see it (A12)
python3 - <<'EOF'
import sys; sys.path.insert(0, 'draft/tools'); import normative
for sec, s in normative.extract(open('draft/draft-amap.xml').read()):
    if sec in ('sec-11-17', 'sec-privacy', 'sec-12', 'sec-why-ietf', 'sec-non-goals', 'terminology'):
        print(sec, s)
EOF
# expected: exactly one line, the existing terminology "Drop" sentence
# ("Where this document says a consumer drops an artifact, ... MUST NOT act on it."),
# which rev-01 already has

# 6. lengths (A10)
wc -w dist/draft-rapp-ammp-01.txt                 # <= 24000
awk '/^Appendix [A-Z]\.  Changes since draft-rapp-ammp-00$/{f=1} /^Authors. Addresses$/{f=0} f' \
  dist/draft-rapp-ammp-01.txt \
  | grep -v -E '^Rapp & Adams .*\[Page [0-9]+\]$|^Internet-Draft .*AMMP' | wc -w   # <= 800; about 711

# 7. IMPLEMENTING.md (A13)
diff <(git show rev-01:IMPLEMENTING.md | grep '^##') <(grep '^##' IMPLEMENTING.md)   # no output
sed -n '/^## 8\./,/^## 9\./p' IMPLEMENTING.md | grep -nE '\b(MUST|SHOULD|SHALL|REQUIRED|RECOMMENDED|MAY|OPTIONAL)\b'   # nothing

# 8. scope (A14)
git diff --stat rev-01
git diff --stat rev-01 -- schemas fixtures/valid fixtures/invalid draft/peer site docs spec .github .claude   # nothing
git diff rev-01 -- fixtures/validate.py | grep '^[-+]' | grep -v '^[-+][-+]'   # docstring lines only
python3 site/build_site.py --check                # docs/ matches site/
```

The verifier's own questions: for 18-1 to 18-4, would a Runtime built without
the sentence leave a recipient unable to tell agent mail, or let a compromised
Agent name a person of its choosing? For 18-5, is a MUST justified, or is this
a SHOULD? The row says the planner is unsure.

## 8. Deviations

1. **D13's "removes any copy the Agent supplied" is stated as a property**
   ("exactly one instance of each field, the one the Runtime set"). The removal
   is mechanism, in `IMPLEMENTING.md` section 8. Same meaning; the DESIGN
   section 3 test applied.
2. **No fixture.** The Stage 3 convention asks that each wire change be pinned
   by a valid and an invalid fixture. The stamp is a property of a mail
   message, not of any document `validate.py` reads, and under Q5 option A no
   schema changes. The brief allows for this ("operational, unless a fixture
   can pin it"). Q5 option B would add two invalid fixtures.
3. **Two additions beyond the brief's list.** The domain tie in the DKIM
   sentence (Q1) makes `r=` checkable. The convergence clause about
   `Agent-attribution` in the open question answers the draft's own "Alignment
   with related work". The operator may cut either.
4. **Step 17's operator-dictated sentence is reworded** (Q6), at the
   orchestrator's request. It needs the operator's yes.
5. **New Abstract clause and Terminology entries.** Not named in the brief.
   They follow the convention "documentation moves with the text": the Abstract
   lists what the document specifies, and "principal" and "stamp" are new terms
   used across several sections.

## 9. Out of scope

- **The signed origin statement** (proof of the Agent and the principal):
  documented as the next step, not specified (D13).
- **The companion.** No change. Peer mail between hosts is stamped by the
  core's rule. The same-host peer lane is not mail. Step 19 (JWS) and step 20
  (header rename and Permanent registration) are separate.
- **Registering `Agent-of`.** It belongs to the Chuang draft.
- **Site prose.** `site/src/identity.html` says "An attestation stamps sender
  identity. It doesn't mark a message as AI-authored", and `glossary.html` and
  `ietf.html` describe `attestation`. After this step the first claim is wrong
  for the working draft. Step 17 left site prose to the promotion refresh
  (step 17's deviation 3). This plan does the same, but the operator should
  know that this sentence becomes false, not merely stale.
- **`CLAUDE.md`.** Only the optional "Known-open" bullet in section 3, through
  the orchestrator.
- **`draft/bib/`** entries for the new RFCs: optional, not needed by the build.
- **Issue closure.** #41 can be closed against this step's pull request once
  it merges.

## Operator answers (2026-12-22)

- **Q1 to Q6: the plan's recommendations**, as written: `AMMP-Mediated-By:
  r=<domain>` in DKIM tag syntax; the principal's address from the Runtime's
  own configuration; `Auto-Submitted` left to Runtime policy, keyword-free;
  MUST; `stamp` required on `accepted` and `possibly_sent` Results in prose only,
  optional in the schema; and step 17's sentence reworded to the Q6 text.
- **Q7, the title:** "Agent Attribution Header Fields"
  (draft-chuang-agent-attribution-header-fields-01, 16 November 2026; authors
  W. Chuang and E. Gustafsson; individual, Independent stream, Experimental).
- **References, checked against the RFC Editor and Datatracker (2026-12-22)
  at the operator's request.** Use these, not the plan's entries where they
  differ:
  - **DMARC: cite RFC 9989, not RFC 7489.** RFC 7489 is obsoleted by RFC 9989
    (also 9990 and 9991). Entry: anchor `RFC9989`, title "Domain-Based Message
    Authentication, Reporting, and Conformance (DMARC)", T. Herr (Ed.) and
    J. Levine (Ed.), May 2026, `seriesInfo` RFC 9989, DOI 10.17487/RFC9989.
    Informative, as the plan had RFC 7489. Replace every `RFC7489` xref.
  - RFC 6376: confirmed (title, date, STD 76, the three editors); section 3.2
    is "Tag=Value Lists" with the `tag-list` ABNF; `domain-name` is defined in
    section 3.5 (corroborated by RFC 8601).
  - RFC 3864 (BCP 90), RFC 8601, RFC 3834, RFC 6973 and RFC 5234: confirmed as
    the plan gives them; none is obsoleted.
- **`CLAUDE.md`:** the operator approved the plan's optional "Known-open"
  bullet (the downward reference to the Chuang draft, and `Agent-of` not yet
  registered with IANA). The orchestrator writes it; the implementer does not
  edit `CLAUDE.md`.

The orchestrator added the approved "Known-open" bullet to `CLAUDE.md`
(2026-12-22): the downward reference to the Chuang draft, and `Agent-of` not
yet registered with IANA.
