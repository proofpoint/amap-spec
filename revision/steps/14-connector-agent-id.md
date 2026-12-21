# Step 14: How a Connector learns its own agent_id (#24) (plan)

The step can be planned as briefed. It changes no decision in
`revision/DESIGN.md` section 2. It is an `operator` step, so the pull request
stops for the editor.

**The brief asks the editor to choose before anything is implemented.** The
options are in section 0, "Questions for the editor", with draft text and
interop consequences for each. **This plan recommends option B: the Connector
learns its `agent_id` and address from its deployment's configuration, and the
Binding Record stays at the Volume root, where no Connector can reach it.**
Sections 1 to 9 implement B. Section 0.6 lists what changes under the other
options. Under option C (the record moves into the Namespace), this step
changes no file and the move goes to Stage 3.

**One premise of the brief no longer holds.** The brief says section "Binding
Record" claims the record exists partly so that a Connector can surface the
Agent's own address. The -00 said that, in a keyword-free "jobs" bullet, but
step 08 cut the bullet (its plan, table of cut prose: "The Binding Record's
'jobs' bullet: Nowhere; the protocol relies on none of them"). The
contradiction is still in the draft in other places: section "Binding Record"
says "A compromised Agent can edit or delete the file", Security
Considerations calls the Volume "Agent-writable", and so does the schema
description. Under Volume Layout and the definition of Sandbox, no Agent can
reach the file at all. This plan removes those statements (finding 3).

## 0. Questions for the editor

### 0.1 Q1: where does a Connector learn its `agent_id` and address?

**Option A: Volume Layout grants read-only access to `identity.json`.**

Draft text (sketch):

- `sec-4`, first paragraph: "A Connector has access **only** within its own
  `<agent-id>/`, and only to the paths below, except that a deployment MAY
  also give it read-only access to the Binding Record."
- Terminology, **Sandbox**: "The Runtime mounts the Agent's Namespace into it,
  and at most the Binding Record, read-only, besides; nothing else of the
  Volume."
- `sec-9`: "A Volume that carries a Binding Record serves one Agent."
- `sec-5-1`: "A Connector that includes it takes it from the Binding Record or
  from its deployment's configuration, and MUST NOT take it from content it
  received; one that does not know it omits the member."

Interop consequences:

- **The Connector cannot find the file.** The sandbox mounts the Namespace at
  whatever path the deployment chooses, and the Volume root is not mounted, so
  the record has no location inside the sandbox. A Connector that is to read
  it needs a defined path for it there. That is a new path, close to the
  path change of option C, and outside Stage 2.
- **Isolation.** The record names one Agent. On a Volume that serves several
  Agents, a read grant gives each Agent another Agent's binding, against
  "Isolation is structural rather than enforced by policy" (`sec-3-3`). So A
  also needs a new rule: a Volume with a Binding Record serves one Agent.
- **No source is removed.** The record is OPTIONAL, so a Connector still needs
  configuration when it is absent: A adds a second source, it does not replace
  the first.
- Two new keyword sentences (the `MAY` grant and the source rule), a changed
  definition, and still a false "A compromised Agent can edit or delete the
  file" (read-only).

**Option B (recommended, and planned): the values come from deployment
configuration.**

Draft text (exact; section 4 of this plan):

- `sec-5-1`, the `agent_id` bullet: "A Connector learns it, and its Agent's
  address, from its deployment's configuration (Section 9). A Connector that
  includes agent_id MUST NOT take it from a Notice, a message or other content
  it received, and one that does not know it omits the member."
- `sec-9`: "The Binding Record, identity.json, is written by the Runtime or a
  provisioner at the Volume root, outside every Namespace and so beyond any
  Connector's reach (Section 4). It records the mailbox the Volume is bound
  to, for the operator and the provisioner to check; since it names one
  Agent, it is meaningful only on a Volume that serves one Agent. A Connector
  learns its Agent's agent_id and address as Section 5.1 says."
- The false statements about an Agent-writable record go (`sec-9-1`,
  `sec-11-5`, the schema description).

Interop consequences:

- **None on the wire.** No path, schema keyword or fixture result changes.
- The Connector's value and the Runtime's come from the same place, the
  deployment. `sec-4-1` already says the Runtime knows each Namespace's
  `<agent-id>` "from its own configuration", so the deployment that tells the
  Runtime which Namespace is which tells the Connector too.
- The Binding Record keeps its shape and its rules. Only who reads it changes
  in the prose: the operator and the provisioner, not a Connector. No
  Connector could read it under the draft as it stands (finding 3), so no
  conforming Connector loses anything.
- One new normative sentence (the source rule, ledger `add`).

**Option C: `identity.json` moves into the Namespace.** This is a path change,
so it belongs to Stage 3 (the brief). Draft text, for Stage 3 (sketch):

- the layout figure lists `identity.json` under `<agent-id>/`, beside
  `directory.json`;
- `sec-9`: "The Binding Record, `<agent-id>/identity.json` at the Namespace
  root, is written by the Runtime or a provisioner and names the mailbox bound
  to that Namespace's Agent";
- `sec-5-1`: "A Connector that includes it takes it from the Binding Record or
  from its deployment's configuration, and MUST NOT take it from content it
  received; one that does not know it omits the member."

Interop consequences:

- A coordinated cutover. Runtimes write the new path, and Connectors that want
  to read it look there.
- One record per Namespace, so a Volume that serves several Agents has one for
  each.
- The record is now inside the Agent's reach. If the Namespace root is
  Agent-writable, "A compromised Agent can edit or delete the file" becomes
  true again, and the closed envelope's anti-secret-leak lint matters more:
  credential material in the file would be in the Agent's hands.
- **In this step:** no file changes. The implementer writes nothing outside
  `revision/steps/`. The pull request records the decision. Adding the move to
  Stage 3 in `revision/PLAN.md` is the operator's change (only the operator
  adds a row).

**Option D: B now, and C in Stage 3.** The two compose. B is right for the
draft as it stands. If C lands later, the `sec-5-1` sentence gains "or from
the Binding Record" and `sec-9` changes its location.

**Recommendation: B.** It is the only option that fixes the contradiction
without a new path or a new deployment constraint, and the only one that does
not leave a Connector needing configuration anyway. C is worth considering
in Stage 3 only if the editor wants a Connector to read its address from the
Volume. Interoperability does not need that.

### 0.2 Q2: a Volume that serves several Agents (#24's second ask)

Issue #24 asks whether such a Volume carries one record per Namespace. With
the record at the root, there can only be one.

- **(a) Recommended, and planned.** A keyword-free clause in `sec-9`: "since
  it names one Agent, it is meaningful only on a Volume that serves one
  Agent." It describes the record and constrains nobody. No party relies on
  the record, so nothing more is needed.
- **(b)** Say nothing. #24's question then stays open.
- **(c)** "A Runtime MUST NOT write a Binding Record on a Volume that serves
  more than one Agent." This is a new obligation that protects nobody, since
  no protocol party reads the record. Not recommended.

### 0.3 Q3: does the source rule carry a keyword?

- **(a) Recommended, and planned.** `MUST NOT` take it from content received.
  The brief asks for a ledger row and a coverage class. The safety case is in
  the ledger row (section 5): a correspondent who could choose the Agent's
  `agent_id` could make every request it sends fail. The companion's roster
  rule ("A consumer MUST NOT derive its own identity from the roster") is the
  precedent.
- **(b)** No keyword: "takes it from its deployment's configuration, never
  from content it received". A Connector that broke it would harm only its own
  lane. Under (b), no ledger row and no coverage entry, which departs from the
  brief's acceptance.

### 0.4 Q4: "for the operator and the provisioner to check"

Step 08 cut the record's "jobs" bullet. Once a Connector does not read the
record, a reader of `sec-9` will ask who does. The plan answers in eight
words, without restoring the bullet. **Recommended: keep.** Dropping it
changes nothing else.

### 0.5 Q5: the schema description and the site

The binding-record schema's `description` says "the volume is agent-writable,
so a consumer MUST treat contents as untrusted data". The site's glossary and
implementers pages say "the agent can edit it". **Recommended: cut the clause
from the description and correct the two site sentences** (sections 4.8 and
4.9). This changes description text only, as step 11 did, and changes no
validation result. The alternative is to leave all three. They then
contradict `sec-9` as rewritten.

### 0.6 What changes under the other options

- **A:** sections 4.1 to 4.5 are replaced by the A text of 0.1. Terminology's
  Sandbox definition changes. Ledger gains an `add` row for the `MAY` grant.
  `sec-9-1`'s first bullet still drops "A compromised Agent can edit or delete
  the file". The plan's acceptance would need a check that the Sandbox
  definition and `sec-4` agree. This plan does not recommend A and has not
  prototyped it.
- **C:** no draft, schema, site or coverage change. No ledger row. The
  verifier checks that `git diff --name-only rev-01` lists only files under
  `revision/`. The changes appendix is untouched.
- **Q2 (b):** drop the clause "; since it names one Agent, it is meaningful
  only on a Volume that serves one Agent" from 4.3 and end that sentence at
  "check.". The appendix measurement is unaffected (the clause is not in the
  appendix).
- **Q3 (b):** in 4.2, replace the second new sentence with "A Connector that
  includes `agent_id` takes it from there, never from a Notice, a message or
  other content it received; one that does not know it omits the member." No
  coverage entry, no ledger row. `normdiff` then reports nothing.
- **Q5 (leave):** skip 4.8 and 4.9. `schemas/`, `site/` and `docs/` do not
  change.

## 1. Outcome

When the step is done (option B):

- Section "Outbound: Submit Request" (`sec-5-1`), the `agent_id` bullet, says
  that a Connector learns its `agent_id` and its Agent's address from its
  deployment's configuration. It says that a Connector that includes
  `agent_id` MUST NOT take it from a Notice, a message or other content it
  received, and that one that does not know it omits the member. That is the
  draft's one statement of the source. `sec-9` points to it.
- Section "Binding Record" (`sec-9`) says the record is outside every
  Namespace and beyond any Connector's reach, matching Volume Layout (`sec-4`)
  and the definition of Sandbox. It says who the record is for, and that it is
  meaningful only on a Volume that serves one Agent. The false sentence "A
  compromised Agent can edit or delete the file" is gone. So is "on an
  Agent-writable Volume" in `sec-11-5`.
- The Volume Layout figure marks `identity.json` as outside every Namespace.
- Appendix "Conformance Suite" (`app-h`) lists the new obligation among those
  a green run does not prove.
- The binding-record schema's `description` loses "the volume is
  agent-writable, so". Its block in the draft is resynced, and `docs/` is
  rebuilt. Two site sentences say the same as the draft.
- The core's changes appendix turns "Two gaps closed." into "Three gaps
  closed." and tightens older entries to pay for it. It measures 599 words
  (limit 600).
- One normative sentence is added, with ledger row 14-1 and an `operational`
  entry in `draft/coverage.toml`. The gate passes. #24 can be closed against
  the pull request.

## 2. Findings

All on the branch `step-14-connector-agent-id`, which is `rev-01` at "step 13:
Nested attachments and DNS exfiltration (#47) (#72)" (`git status` clean).

1. **The gate is green at the base.** `python3 fixtures/validate.py`: "121
   fixtures checked, 0 unexpected", then "114 signed peer cases and 10 MIME
   cases checked, RFC 8032 vectors ok, 0 unexpected". `make -C draft`: green;
   `check_coverage (draft/draft-amap.xml): 91 normative sentences in scope: 24
   fixture, 3 informative, 58 operational, 6 unclassified`; the companion's
   reports `159 … 63 fixture, 6 informative, 90 operational, 0 unclassified`.
   `wc -w dist/draft-rapp-ammp-01.txt`: 18,970. Changes appendix (the awk
   measure of section 7): **596**.

2. **Issue #24** (`gh -R proofpoint/amap-spec issue view 24`; no comments).
   It lists three candidate sources, each with a problem: the Binding Record
   (at the root, outside the Connector's Namespace; and "A compromised Agent
   can edit or delete this file", which a confined Connector could not); the
   mount path (Terminology says nothing derives from the Volume's name); and
   deployment configuration ("works in practice, but outside the protocol").
   It proposes deciding where the record lives, saying whether a Volume with
   several Namespaces has one record per Namespace, and adding the
   `sec-5-1` sentence on the source of `agent_id`.

3. **What the draft says today.** Each of these was read in
   `draft/draft-amap.xml`:
   - Terminology, **Sandbox**: "The Runtime mounts the Agent's Namespace into
     it and nothing else of the Volume". **Volume**: "one Namespace per Agent
     plus an optional Binding Record at its root". **Binding Record**: "at the
     Volume root naming which mailbox the Volume is bound to".
   - `sec-3-1` (Actors): the Connector reaches "its own Namespace on the
     Volume".
   - `sec-4`: "A Connector has access **only** within its own `<agent-id>/`,
     and only to the paths below." The figure puts `identity.json` at
     `<volume-root>/`, beside `<agent-id>/`.
   - `sec-4-1`, "Attribution by Namespace": "A Runtime MUST know the
     `<agent-id>` of every Namespace it serves: from its own configuration
     or, where its own layout carries it, from the Namespace's path, and MUST
     NOT take it from anything the Agent writes." This is the Runtime-side
     counterpart of the rule this step adds.
   - `sec-5-1`: "`agent_id` is a cross-check, never the source of attribution
     (Section 4.1)." Nothing says where a Connector gets it.
   - `sec-9`: "at the Volume root (not in a Namespace)". `sec-9-1`:
     "Informational, not authoritative. A compromised Agent can edit or
     delete the file." **This contradicts `sec-4` and Sandbox: the Agent
     cannot reach the file.** It is a leftover of the -00's "The Volume is an
     Agent-writable filesystem", from the frozen `spec/contract.md` section 9.
     The "jobs" bullet ("letting a Connector surface the Agent's own address")
     was cut in step 08 (`git show draft-rapp-ammp-00:draft/draft-amap.xml`
     has it; `rev-01` does not).
   - `sec-9-1`, `6244989acdd0`: "nothing in this protocol requires a Runtime
     to write it or a Connector to read it, and both sides MUST work
     correctly without it." This stays true under B (for a Connector,
     trivially), so it is left alone. Rewording it would re-key a classified
     sentence for no gain.
   - `sec-9-1`, the lint bullet: "catching a provisioner that writes
     credential material to an Agent-readable Volume". This is left alone. The
     Volume *is* Agent-readable, each Agent reading its Namespace, and a
     credential on it is one mounting mistake away from an Agent. It does not
     say the record itself is readable.
   - `sec-11-5`: "The Binding Record, on an Agent-writable Volume, is likewise
     untrusted and grants nothing." The record is not on any Agent-writable
     part of the Volume.
   - `schemas/binding-record.schema.json` `description`: "the volume is
     agent-writable, so a consumer MUST treat contents as untrusted data".
     The draft prints it in Appendix E.
   - The Deletion-rights row for `identity.json` (Runtime or provisioner) and
     the `sec-10-2` table row are consistent with B and do not change.

4. **No document a Connector reads tells it its own `agent_id` or address.**
   - The deliver-notice `message` object has no recipient member (CLAUDE.md,
     "The `to` trap").
   - The Inbound Message's `to` is the recipient list **as the sender wrote
     it**, so it is content a correspondent controls. That is the concrete
     case the new `MUST NOT` covers.
   - A Result carries no `agent_id`.
   - The companion's Peer Directory "MUST NOT carry the Agent's own address"
     (`sec-directory`, "Per-instance projection").
   - The companion's roster rule: "A consumer MUST NOT derive its own
     identity from the roster … an address read from a file is a claim rather
     than an identity" (`sec-roster`). That is the companion's precedent for
     the new sentence.

   So the deployment is the only source under B. The companion's "Where an
   Agent has a bound mailbox (the Binding Record's `address`, …), the
   deployment SHOULD use it" binds the deployment, not a Connector, and is
   unaffected.

5. **Why the source rule passes the interop test.** The Runtime "MUST reject
   a Submit Request whose `agent_id`, when present, does not match the
   Namespace" (`1984d7dfd72d`). A Connector that took the value from received
   content (an Inbound Message's `to`, a subject, a body) would let whoever
   wrote that content decide whether every request the Agent sends is
   rejected. The other side here is a hostile correspondent. The sentence
   names no mechanism: "its deployment's configuration" is keyword-free and
   covers an environment variable, a launch argument, a file outside the
   Namespace or a mount the deployment names after the id, at the deployment's
   choice. "Omits the member" is keyword-free. It states what the OPTIONAL
   member already allows, and a guess either matches or is rejected.

6. **Tools checked, by reading the source and by running them.**
   - `draft/tools/normative.py`: a sentence is split by `SPLIT`
     (`(?<=[.!?])\s+(?=[A-Z*"`(\[])`), keeps `<tt>` text, and drops an
     `<xref>`'s rendering. So the new sentence's id is computed on "A Connector
     that includes agent_id MUST NOT take it from a Notice, a message or other
     content it received, and one that does not know it omits the member."
     and is **`b24681b49141`**. That id was taken with `normative.sentence_id`
     on the prototype, and `python3 draft/tools/check_coverage.py
     draft/draft-amap.xml --emit` on the prototype printed the same stub.
   - `in_coverage_scope("sec-5-1")` is true, so the sentence needs an entry
     in `draft/coverage.toml`. An entry must not be `unclassified` (it would
     need `baseline = true`, which the gate refuses for new sentences), and
     `operational` needs a `note`.
   - `draft/tools/sync_sources.py` (`make -C draft sync`) rewrites the
     binding-record block in Appendix E from the schema file. On the
     prototype, after the description change, it reported "0 differ" once
     run.
   - `check_render.py` checks schema-description citations by name. The
     description still cites `AMMP, section "Binding Record"` and `section
     "Versioning"`, both unchanged, and it passed on the prototype.
   - `site/build_site.py` copies `schemas/` verbatim into `docs/schemas/`, so
     the description change needs `python3 site/build_site.py`. `--check`
     fails otherwise.
   - `fixtures/validate.py` ignores `description`. All 121 fixtures keep their
     results on the prototype.

7. **Prototype.** `git archive HEAD` was unpacked into a scratch directory.
   There I applied every change of section 4 (the script there asserts each
   `old` occurs exactly once), the coverage entry of 4.7 and the schema
   change of 4.8. Then I ran `make -C draft sync`, `make -C draft`, `make -C
   draft reproducible`, `python3 fixtures/validate.py` and `python3
   site/build_site.py` followed by `--check`. Results:
   - all green;
   - `check_coverage (draft/draft-amap.xml): 92 normative sentences in scope:
     24 fixture, 3 informative, 59 operational, 6 unclassified`, with the
     companion unchanged;
   - `normative.extract` before and after: 96 → 97 sentences, one added
     (`sec-5-1`, `b24681b49141`), none removed or changed, in either draft;
   - core rendering **19,042** words (limit 24,000); changes appendix
     **599** (limit 600);
   - `reproducible: identical` for both drafts;
   - "site: 15 pages, docs/ matches site/".

   Earlier versions of the appendix edits measured 601. The wording in 4.6
   is the one that measured 599. If the implementer measures more than 600,
   report the number. Do not cut the new clause.

8. **Closing #24.** The pull request targets `rev-01`, so a "Closes #24"
   keyword would not fire (GitHub closes issues only on merges into the
   default branch; step 13's plan, finding 10). The pull request body says
   "Resolves #24", and the operator closes it on merge.

9. **Dead ends to avoid.**
   - Do not touch `6244989acdd0`, `ccdda575029e` or `077fa6156ca8`
     (`sec-9-1`). Their text must stay byte-identical so their ids and
     coverage entries hold. In 4.4, only the sentence before
     `077fa6156ca8` goes.
   - Do not move `identity.json` in the figure or anywhere else. That is
     option C, Stage 3.
   - Do not add the source rule to `fixtures/validate.py`'s NOT-CHECKED
     docstring. That list is "runtime-enforced only", and this is a
     Connector obligation. `app-h` is the draft's list (4.5).
   - Do not write the rule as "MUST take it from its deployment's
     configuration". That names the mechanism. The property is "not from
     content it received" (DESIGN.md section 3).
   - Do not edit the companion. Its references to core section 9 (`section="9"`)
     still resolve, and this step adds or removes no section, so
     `check_render`'s companion section-number check is unaffected.
   - Do not edit `IMPLEMENTING.md`. The brief asks for no guide text, and
     "deployment configuration" needs none (section 9).

## 3. Files

| File | Change |
|---|---|
| `draft/draft-amap.xml` | 4.1 to 4.6 |
| `draft/coverage.toml` | 4.7: one `operational` entry |
| `schemas/binding-record.schema.json` | 4.8: `description` text only |
| `site/src/glossary.html`, `site/src/implementers.html` | 4.9: one sentence each |
| `docs/` | regenerated by `python3 site/build_site.py`, never edited (changes `docs/schemas/binding-record.schema.json` and the two pages) |
| `dist/draft-rapp-ammp-01.xml`, `dist/draft-rapp-ammp-01.txt` | regenerated by `make -C draft` |
| `revision/ledger.md` | row 14-1 (section 5) appended after the last row |

Nothing else: not the companion, `fixtures/`, `draft/fixtures.toml`,
`IMPLEMENTING.md`, `CONFORMANCE.md`, `README.md`, `CLAUDE.md`, `WORKFLOWS.md`
or `draft/README.md`. No fixture count, version or file name changes, and no
document quotes the coverage counts (`grep -rn "58 operational" --include=*.md`
finds nothing outside `revision/steps/`). `revision/COUNT.jsonl` is the
orchestrator's.

## 4. Text changes

The draft changes are all in `draft/draft-amap.xml`. Each `old` block occurs
exactly once. Replace it byte for byte with the `new` block. Keep the line
breaks as given so that the measurements of finding 7 hold.

### 4.1 `<section anchor="sec-4">`, the layout figure (`ex-volume-layout`)

old:

```
  identity.json           # runtime/provisioner: Binding Record
```

new:

```
  identity.json           # runtime/provisioner: Binding Record,
                          #   outside every Namespace
```

The continuation is indented like the figure's other continuations
(`#   ordinals 0 1 2 ...`). The paragraph above the figure does not change.

### 4.2 `<section anchor="sec-5-1">`, the `agent_id` bullet

old:

```xml
            <t><strong><tt>agent_id</tt></strong> is a cross-check, never the source of
attribution (<xref target="sec-4-1"/>).</t>
```

new:

```xml
            <t><strong><tt>agent_id</tt></strong> is a cross-check, never the source of
attribution (<xref target="sec-4-1"/>). A Connector learns it, and its
Agent's address, from its deployment's configuration (<xref target="sec-9"/>).
A Connector that includes <tt>agent_id</tt> MUST NOT take it from a Notice, a
message or other content it received, and one that does not know it omits
the member.</t>
```

It renders as:

> agent_id is a cross-check, never the source of attribution (Section 4.1).
> A Connector learns it, and its Agent's address, from its deployment's
> configuration (Section 9). A Connector that includes agent_id MUST NOT
> take it from a Notice, a message or other content it received, and one
> that does not know it omits the member.

This is the draft's one statement of where a Connector gets both values.

### 4.3 `<section anchor="sec-9">`, the first paragraph

old:

```xml
      <t>The Binding Record, <tt>identity.json</tt> at the Volume root (not in a
Namespace), is written by the Runtime or a provisioner and names the mailbox
the Volume is bound to. Its normative shape is <xref target="app-e"/>.</t>
```

new:

```xml
      <t>The Binding Record, <tt>identity.json</tt>, is written by the Runtime
or a provisioner at the Volume root, outside every Namespace and so beyond any
Connector's reach (<xref target="sec-4"/>). It records the mailbox the
Volume is bound to, for the operator and the provisioner to check; since it
names one Agent, it is meaningful only on a Volume that serves one Agent.
A Connector learns its Agent's <tt>agent_id</tt> and address as
<xref target="sec-5-1"/> says. Its normative shape is
<xref target="app-e"/>.</t>
```

No keyword. The last-but-one sentence points to 4.2 and does not restate it.

### 4.4 `<section anchor="sec-9-1">`, the first bullet

old:

```xml
            <t><strong>Informational, not authoritative.</strong> A compromised Agent can
edit or delete the file. This record grants nothing, and a Runtime MUST NOT consult it for
enforcement.</t>
```

new:

```xml
            <t><strong>Informational, not authoritative.</strong> This record
grants nothing, and a Runtime MUST NOT consult it for enforcement.</t>
```

Only the false keyword-free sentence goes. The normative sentence
`077fa6156ca8` ("This record grants nothing, and a Runtime MUST NOT consult it
for enforcement.") keeps its exact text and its id. The other three bullets of
`sec-9-1` do not change.

### 4.5 `<section anchor="sec-11-5">` and `<section anchor="app-h">`

`sec-11-5`, old:

```xml
another Agent. The Binding Record, on an Agent-writable Volume, is likewise
untrusted and grants nothing (<xref target="sec-9-1"/>).</t>
```

new:

```xml
another Agent. The Binding Record is likewise untrusted and grants nothing
(<xref target="sec-9-1"/>).</t>
```

`app-h`, the last item of "What a green run does not prove", old:

```xml
authorization (<xref target="sec-8"/>), and never taking verified identity from
a mail <tt>message.from</tt>.</t>
```

new:

```xml
authorization (<xref target="sec-8"/>), never taking verified identity from
a mail <tt>message.from</tt>, and never taking a Connector's <tt>agent_id</tt>
from content it received (<xref target="sec-5-1"/>).</t>
```

`sec-10-3` says Appendix H lists the obligations of Sections 4 to 9 that no
validator can observe, so the new one is listed there. Neither change carries
a keyword.

### 4.6 `<section anchor="app-history" removeInRFC="true">`

There are seven replacements, in document order. The first six tighten older
entries without changing what they say. The seventh extends "Two gaps closed."
with this step's change.

**(a) The opening paragraph, first cut.** old:

```xml
3.1.0. That history, which gives the reasons for several rules here,
is in
```

new:

```xml
3.1.0. That history, with the reasons for several rules,
is in
```

**(b) The opening paragraph, second cut.** old:

```xml
contract text (<tt>spec/contract.md</tt>) and the repository's version
control history at
```

new:

```xml
contract text (<tt>spec/contract.md</tt>) and the repository's
history at
```

**(c) "Requirements state properties, not mechanism."** old:

```xml
Reviewers found the -00 too long, much of it detail that a second
implementation does not need to interoperate. Each requirement now
```

new:

```xml
Reviewers found the -00 too long, much of it detail that interoperation
does not need. Each requirement now
```

**(d) The same entry.** old:

```xml
<xref target="sec-10"/> and <xref target="sec-11"/> no longer repeat
```

new:

```xml
Sections <xref format="counter" target="sec-10"/> and
<xref format="counter" target="sec-11"/> no longer repeat
```

(It renders "Sections 10 and 11" instead of "Section 10 and Section 11", the
form the same entry already uses for "Sections 5 to 9".)

**(e) "Conformance."** old:

```xml
which the filename prefixes already determine, is gone.</t>
```

new:

```xml
which the filename prefixes determine, is gone.</t>
```

**(f) "Definitions and examples."** old:

```xml
defines every timestamp as an <xref target="RFC3339"/> date-time, and every
timestamp in the conformance fixtures is one. Sections
```

new:

```xml
defines every timestamp as an <xref target="RFC3339"/> date-time, and the
fixtures follow it. Sections
```

**(g) "Two gaps closed." becomes "Three gaps closed."** old:

```xml
          <t><strong>Two gaps closed.</strong> The -00 did not say how an
attached message with its own attachments is published
(<xref target="sec-7-2"/>), or that Agent-chosen names can leak data through
the DNS (<xref target="sec-11-7"/>).</t>
```

new:

```xml
          <t><strong>Three gaps closed.</strong> The -00 did not say how an
attached message with its own attachments is published
(<xref target="sec-7-2"/>), that Agent-chosen names can leak data through the
DNS (<xref target="sec-11-7"/>), or where a Connector, which cannot read the
Binding Record, learns its <tt>agent_id</tt> and address
(<xref target="sec-5-1"/>).</t>
```

It renders as: "*Three gaps closed.* The -00 did not say how an attached
message with its own attachments is published (Section 7.2), that
Agent-chosen names can leak data through the DNS (Section 11.7), or where a
Connector, which cannot read the Binding Record, learns its agent_id and
address (Section 5.1)." It says what changed (Section 5.1 now says it, and the
record is outside the Connector's reach) and why (the -00 did not say). No
keyword.

Measured with 4.1 to 4.6 applied: appendix **599**, core **19,042** (finding
7).

### 4.7 `draft/coverage.toml`

Insert this entry directly after the entry whose `id = "560e8812bb2c"` (the
`in_reply_to` sentence of `sec-5-1`), with one blank line before it:

```toml
[[sentence]]
id = "b24681b49141"
section = "sec-5-1"
class = "operational"
note = "Where a Connector takes the agent_id it writes is behaviour no document shows: a request carrying the right value looks the same whatever its source. Check: deliver a Notice and an Inbound Message that name another agent_id (in to, the subject or the body), and confirm that the Connector's next request carries its configured value, or none. Added in step 14 (#24)."
text = "A Connector that includes agent_id MUST NOT take it from a Notice, a message or other content it received, and one that does not know it omits the member."
```

If `check_coverage` reports a different id, the text of 4.2 was not applied
byte for byte. Fix the text, not the id.

### 4.8 `schemas/binding-record.schema.json`

In `description`, old:

```
INFORMATIONAL, NOT AUTHORITATIVE: the volume is agent-writable, so a consumer MUST treat
```

new:

```
INFORMATIONAL, NOT AUTHORITATIVE: a consumer MUST treat
```

(Both strings are on one line in the file. Nothing else in the schema
changes.) Then run `make -C draft sync`, which rewrites the Appendix E block,
then `make -C draft`, then `python3 site/build_site.py`.

### 4.9 Site sources

`site/src/glossary.html`, in `<dd>` for `binding-record`, old:

```html
It is optional and <strong>informational, not authoritative</strong>: the agent can edit it, so it is never consulted for enforcement (§ Binding Record).
```

new:

```html
It is optional and <strong>informational, not authoritative</strong>: it is never consulted for enforcement, and it sits outside every namespace, so no connector reads it (§ Binding Record).
```

`site/src/implementers.html`, the paragraph after the documents table, old:

```html
The record is also <strong>informational, not authoritative</strong>. The agent can edit it, so it is never consulted for enforcement (§ Binding Record).
```

new:

```html
The record is also <strong>informational, not authoritative</strong>: it is never consulted for enforcement (§ Binding Record). It sits outside every namespace, so a connector learns its agent's <code>agent_id</code> and address from its deployment's configuration, never from mail it received (§ Outbound: Submit Request).
```

Then `python3 site/build_site.py`. Never edit `docs/` by hand. The site names
nothing that is not public, and these sentences add nothing new to it.

## 5. Proposed ledger

One row, appended to `revision/ledger.md`:

| Id | Section (anchor) | -00 sentence (start) | Outcome | New text, or where the property is stated | Mechanism now lives |
|---|---|---|---|---|---|
| 14-1 | `sec-5-1` | (new; no -00 sentence) | add | "A Connector that includes agent_id MUST NOT take it from a Notice, a message or other content it received, and one that does not know it omits the member." (`b24681b49141`). Interoperability and safety: the Runtime rejects a request whose agent_id does not match its Namespace (`1984d7dfd72d`), so a value taken from content a correspondent controls (an Inbound Message's `to`, a subject, a body) would let that correspondent make every request the Agent sends fail. The preceding keyword-free sentence names the source, the deployment's configuration, without prescribing a means, and `sec-9` points here (#24). The companion's roster rule is the precedent ("A consumer MUST NOT derive its own identity from the roster"). Classified `operational` in `draft/coverage.toml` | — |

For the record, these are the normative sentences of the sections the step
touches, and none of them changes (ids from `normative.sentence_id`, checked
on the prototype):

| Section | Id | Sentence (start) | Outcome |
|---|---|---|---|
| `sec-4` | `f37e4469507b` | "The inbound/ subtree is Runtime-owned and MAY be mounted read-only." | unchanged, no row |
| `sec-5-1` | `dcd80991c55d`, `82169b416424`, `560e8812bb2c`, `e9ec434f3f0d`, `ca90a67f70f2`, `09738eef8e5d`, `432fbc167c14`, `ba95c068f646` | the other bullets | unchanged, no row |
| `sec-9-1` | `077fa6156ca8` | "This record grants nothing, and a Runtime MUST NOT consult it for enforcement." | unchanged (the sentence before it goes; 4.4), no row |
| `sec-9-1` | `ccdda575029e` | "Consumers MUST tolerate its absence, and MUST treat its contents as untrusted data …" | unchanged, no row |
| `sec-9-1` | `6244989acdd0` | "The file is OPTIONAL: nothing in this protocol requires a Runtime to write it or a Connector to read it …" | unchanged, no row (finding 3) |
| `sec-9`, `sec-11-5`, `app-h`, `app-history` | — | no normative sentence | — |

The schema description's "MUST" is inside a `<sourcecode>` block, which
`normative.py` never reads, so it is not a draft sentence.

## 6. Acceptance

| # | Criterion | Check |
|---|---|---|
| A1 | (brief) A reader knows how a Connector learns its `agent_id` and address, and the draft says it once. | The script of section 7 finds, in `sec-5-1`, the sentence "A Connector learns it, and its Agent's address, from its deployment's configuration". The phrase "deployment's configuration" occurs in exactly one `<t>` of the core outside `app-history`. `sec-9` points to `sec-5-1` rather than restating it. |
| A2 | (brief) Section "Outbound: Submit Request" says where a Connector that includes `agent_id` takes it from: never from content it received; a Connector that does not know it omits the member. | The script finds `b24681b49141` in `sec-5-1`. |
| A3 | (brief) Volume Layout and "Binding Record" agree. | The script checks: `sec-9` says "outside every Namespace" and "beyond any Connector's reach"; the figure's `identity.json` line is followed by "outside every Namespace"; neither "A compromised Agent can edit or delete" nor "Agent-writable Volume" occurs anywhere in the core. Reader's check: Terminology (Sandbox, Volume, Binding Record), `sec-3-1`, `sec-4`, `sec-9`, `sec-9-1`, `sec-11-5` and Appendix E's description say nothing contrary to each other. |
| A4 | (brief) The rule for `agent_id`'s source has a ledger row and a coverage class. | Row 14-1 is in `revision/ledger.md`. `draft/coverage.toml` has `id = "b24681b49141"` with `class = "operational"` and a note. `make -C draft normdiff BASE=rev-01` reports for the core "1 added, 0 removed, 0 changed" with that sentence, and for the companion "No normative sentence was added, removed or changed." |
| A5 | (brief) If the operator chooses the path change, this step records that and makes no draft change. | Applies only under option C (0.6): `git diff --name-only rev-01` lists only files under `revision/`. |
| A6 | (brief) The gate passes. | `python3 fixtures/validate.py && make -C draft`: 121 fixtures, 0 unexpected; 114 signed peer cases and 10 MIME cases, 0 unexpected; core `92 normative sentences in scope: 24 fixture, 3 informative, 59 operational, 6 unclassified`; companion unchanged. |
| A7 | (Stage 2) No wire change. | `git diff rev-01 -- fixtures draft/peer draft/fixtures.toml` is empty. In `schemas/`, the only change is the `description` string of `binding-record` (the script compares the parsed schema with `rev-01`'s with `description` removed). The fixture counts are as in A6. |
| A8 | (Stage 2) Lengths. | Core rendering ≤ 24,000 (expected 19,042). Changes appendix ≤ 600 (expected 599), by the awk command of section 7. |
| A9 | (added) The tightened changes entries say what they said, and the new clause says what changed and why. | Read the rendered appendix against `git show rev-01:dist/draft-rapp-ammp-01.txt`: each of 4.6 (a) to (f) removes words, not content. |
| A10 | (added) Generated files are generated. | `make -C draft reproducible`; after `make -C draft`, `git status --short dist/` is empty; `python3 site/build_site.py --check` reports "docs/ matches site/". `check_render` reports no host paths or personal identifiers. Reader's check: no reviewer or other product is named. |
| A11 | (added) The step stays inside itself. | `git diff --name-only rev-01` lists exactly the files of section 3: `draft/draft-amap.xml`, `draft/coverage.toml`, `schemas/binding-record.schema.json`, `site/src/glossary.html`, `site/src/implementers.html`, `docs/schemas/binding-record.schema.json`, `docs/glossary.html`, `docs/implementers.html`, `dist/draft-rapp-ammp-01.xml`, `dist/draft-rapp-ammp-01.txt`, `revision/ledger.md`, plus `revision/steps/14-connector-agent-id.md` and `revision/COUNT.jsonl`, which the loop adds. If `build_site.py` legitimately rewrites another `docs/` file, the verifier confirms that it follows from the site sources alone. |
| A12 | (added) #24 can be closed against the pull request. | The pull request body says "Resolves #24" (finding 8). A1 to A3 cover the issue's three asks, and 4.3's clause covers its question about several Namespaces (Q2). |

## 7. Verification

Run from the repository root on the step's branch.

```sh
# 1. the gate (A6, A10)
python3 fixtures/validate.py && make -C draft
make -C draft reproducible
git status --short dist/            # empty
python3 site/build_site.py --check

# 2. normative diff (A4): core "1 added, 0 removed, 0 changed"; companion none
make -C draft normdiff BASE=rev-01

# 3. lengths (A8)
wc -w dist/draft-rapp-ammp-01.txt   # <= 24000; expected 19042
awk '/^Appendix [A-Z]\.  Changes since draft-rapp-ammp-00$/{f=1} /^Authors. Addresses$/{f=0} f' \
  dist/draft-rapp-ammp-01.txt \
  | grep -v -E '^Rapp & Adams .*\[Page [0-9]+\]$|^Internet-Draft .*AMMP' | wc -w   # <= 600; expected 599

# 4. scope (A7, A11)
git diff --stat rev-01 -- fixtures draft/peer draft/fixtures.toml IMPLEMENTING.md   # empty
git diff --name-only rev-01

# 5. the text (A1 to A4, A7)
python3 - <<'EOF'
import json, re, subprocess, sys, tomllib
sys.path.insert(0, "draft/tools")
import normative

ok = True
def check(cond, msg):
    global ok
    print(("ok   " if cond else "FAIL ") + msg)
    ok &= bool(cond)

def at(ref, path):
    return subprocess.run(["git", "show", f"{ref}:{path}"], capture_output=True,
                          text=True, check=True).stdout

xml = open("draft/draft-amap.xml", encoding="utf-8").read()
base = at("rev-01", "draft/draft-amap.xml")
new = {normative.sentence_id(s): (a, s) for a, s in normative.extract(xml)}
old = {normative.sentence_id(s): (a, s) for a, s in normative.extract(base)}
check(set(new) - set(old) == {"b24681b49141"}, "exactly one sentence added: b24681b49141")
check(not (set(old) - set(new)), "no sentence removed or changed")
check(new.get("b24681b49141", ("",))[0] == "sec-5-1", "the new sentence is in sec-5-1")
for i in ("077fa6156ca8", "ccdda575029e", "6244989acdd0", "1984d7dfd72d"):
    check(i in new, f"{i} unchanged")

cov = tomllib.load(open("draft/coverage.toml", "rb"))["sentence"]
e = [s for s in cov if s["id"] == "b24681b49141"]
check(len(e) == 1 and e[0]["class"] == "operational" and e[0].get("note"),
      "coverage entry b24681b49141 is operational with a note")
check("| 14-1 | `sec-5-1` |" in open("revision/ledger.md", encoding="utf-8").read(),
      "ledger row 14-1 present")

def section(text, anchor):
    m = re.search(r'<section anchor="%s"[^>]*>(.*?)(?=<section |</section>)' % re.escape(anchor), text, re.S)
    return m.group(1) if m else ""
plain = lambda s: " ".join(re.sub(r"<[^>]+>", "", s).split())

s51 = plain(section(xml, "sec-5-1"))
check("A Connector learns it, and its Agent's address, from its deployment's configuration" in s51,
      "sec-5-1 names the source of agent_id and address")
paras = [plain(p) for p in re.findall(r"<t>(.*?)</t>", xml.split('<section anchor="app-history"')[0], re.S)]
check(sum("deployment's configuration" in p for p in paras) == 1,
      "the source is stated in one paragraph of the core (outside the changes appendix)")
s9 = plain(section(xml, "sec-9"))
for needle in ["outside every Namespace", "beyond any Connector's reach",
               "meaningful only on a Volume that serves one Agent", "address as says"]:
    check(needle in s9, f"sec-9 contains {needle!r}")
check(re.search(r"identity\.json +# runtime/provisioner: Binding Record,\n +#   outside every Namespace", xml),
      "the layout figure marks identity.json outside every Namespace")
for gone in ["A compromised Agent can edit or delete", "Agent-writable Volume"]:
    check(gone not in plain(xml), f"{gone!r} is gone from the core")
check("never taking a Connector's agent_id from content it received" in plain(section(xml, "app-h")),
      "app-h lists the obligation")
hist = plain(xml.split('<section anchor="app-history"')[1])
check("Three gaps closed." in hist and "which cannot read the Binding Record" in hist,
      "changes entry present")
check(not normative.KEYWORDS.search(hist.split("</section>")[0]), "changes appendix carries no keyword")

sch = json.load(open("schemas/binding-record.schema.json", encoding="utf-8"))
sch0 = json.loads(at("rev-01", "schemas/binding-record.schema.json"))
check("agent-writable" not in sch["description"], "schema description drops agent-writable")
d1, d0 = dict(sch), dict(sch0); d1.pop("description"); d0.pop("description")
check(d1 == d0, "binding-record schema unchanged apart from description")
other = subprocess.run(["git", "diff", "--name-only", "rev-01", "--", "schemas"],
                       capture_output=True, text=True).stdout.split()
check(other == ["schemas/binding-record.schema.json"], "no other schema changed")
sys.exit(0 if ok else 1)
EOF
```

(`plain()` drops an `<xref>` element and collapses whitespace, so
"address as <xref target="sec-5-1"/> says" reads "address as says" in the
check.)

The verifier also reads:

- the rendered `sec-4`, `sec-5-1`, `sec-9`, `sec-9-1`, `sec-11-5` and
  Appendix E, together with Terminology's Sandbox, Volume and Binding Record,
  to confirm they agree (A3);
- row 14-1 against DESIGN.md section 3: the `add` names why interoperability
  or safety needs the sentence, and the sentence names no mechanism;
- the changes appendix, rendered, against `rev-01`'s (A9);
- the two site sentences in `docs/glossary.html` and `docs/implementers.html`.

## 8. Deviations

- **The brief's third premise is stale** (top of plan; finding 3). The
  contradiction it describes is resolved where it now lives (`sec-9-1`,
  `sec-11-5`, the schema description), not in a bullet that no longer exists.
- **`schemas/` and `site/` are touched** (Q5), for description and prose
  only, as step 11 did for descriptions. No keyword, pattern, required list
  or fixture result changes. If the editor declines, skip 4.8 and 4.9.
- **Appendix H gains a clause** (4.5). The brief did not ask for it.
  `sec-10-3` says Appendix H lists the obligations a validator cannot see, so
  leaving it out would make that list incomplete.
- **A purpose clause returns to `sec-9`** ("for the operator and the
  provisioner to check"; Q4). Step 08 cut the longer "jobs" bullet. Without a
  Connector as reader, a reader of `sec-9` needs to know whom the record
  serves.
- **"Two gaps closed." is extended** instead of a new entry being added. A
  separate entry would cost about 32 words against 4 of room. The cuts in
  4.6 (a) to (f) pay for the clause.

## 9. Out of scope

- **Option C**, moving `identity.json` into the Namespace. Stage 3, if the
  editor wants it (0.1).
- **Guide text** on how a deployment hands a Connector its configuration
  (`IMPLEMENTING.md`, a new section 12 at the end). The brief does not ask
  for it, and the draft names no mechanism that needs explaining. If the
  editor wants it, possible examples are an environment variable, a launch
  argument, and a read-only file in the sandbox outside the Namespace.
- **The `attestation` name**, **#26's header rename** and the other open
  questions: other issues.
- **Rewording `6244989acdd0`** ("… or a Connector to read it …"). It is true
  as it stands (finding 3).
- Step 15.

## Operator answers (2026-12-21)

1. **Q1: option B.** The Connector learns its `agent_id` and address from its
   deployment's configuration; the Binding Record stays at the Volume root,
   outside every Namespace. No Stage 3 row is added (not option D).
2. **Q2: (a).** The keyword-free clause that the record is meaningful only on
   a Volume that serves one Agent.
3. **Q3: (a).** The source rule carries `MUST NOT`, with ledger row 14-1
   (`add`) and an `operational` coverage class.
4. **Q4: keep** "for the operator and the provisioner to check".
5. **Q5: fix all three.** The binding-record schema description loses the
   false "agent-writable" reason (no validation keyword changes), the two site
   sentences (glossary, implementers) are corrected, and `docs/` is rebuilt
   with `python3 site/build_site.py`.

Implement the plan's sections for option B as written.
