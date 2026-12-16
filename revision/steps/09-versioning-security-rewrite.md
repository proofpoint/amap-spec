# Step 09: Interop rewrite: Versioning and Conformance, Security Considerations (plan)

The step can be planned as briefed. Nothing here changes a decision in
`revision/DESIGN.md` section 2. This is an `operator` step: every outcome in
section 5 is a proposal for the editor. Five points need the editor's
judgment in particular; the plan proposes an answer to each, and section 8
gives the alternatives:

1. **The `sec-10-2` table stays** (8.1). The brief says Versioning and
   Conformance should not restate obligations from earlier sections. The
   table restates the schemas, not earlier sections, and the companion
   extends it ("This document's artifacts, as rows of the table in [AMMP]
   Section 10.2"). Cutting it would mean editing the companion, which this
   step does not touch. The plan keeps it and says above it that the
   schemas are normative and the table summarizes them.
2. **The version-refused Submit Request** (row 09-3, 8.2). The -00 says a
   Runtime MAY answer a version-refused request with a `rejected` Result,
   and MUST "for the version-absent request fixture". The plan words the
   MUST for the case the fixture stands for: "a request that carries no
   `contract_version`".
3. **One conformance sentence for both classes** (rows 09-17, 09-19, 09-20,
   09-26, 8.3). The four producing-side and behavioral bullets become one
   sentence: an implementation claiming either class validates what it
   emits and meets the obligations of Sections 4 to 9 that no validator
   can observe. The -00 named Sections 4 to 8 for the Runtime, and only
   Volume Layout's write-ordering, atomicity and read discipline for the
   Connector.
4. **Security Considerations keeps three requirements of its own**
   (rows 09-33, 09-41, 09-42, 09-43, 8.4): the outbound digest
   (`sec-11-8`), outcomes never rewriting the Runtime's record
   (`sec-11-15`), and special-use domain names (`sec-11-16`). The other 13
   normative sentences there repeated a requirement stated earlier and
   become keyword-free (`demote`, duplicate). The section's opening now
   names the three exceptions.
5. **Two edits outside the draft** (8.5): the `fixtures/validate.py`
   NOT-CHECKED docstring (docstring only; step 07 handed it to this step)
   and CLAUDE.md's paraphrase of it stop describing the three conjunctive
   legs and the unscoped compose-time rule.

## 1. Outcome

Versioning and Conformance (`sec-10`) states the version rule, the
tolerance rules for unknown members and values, when the wire major
changes, and the two conformance classes, without repeating requirements
of Sections 4 to 9. Security Considerations (`sec-11`) describes each
threat in general terms and names the section whose requirement counters
it; it no longer restates those requirements or the system calls that
meet them (they are in `IMPLEMENTING.md` sections 2.1 to 2.4 since step
07). The Conformance Suite appendix (`app-h`) keeps what a conformance
claim needs: the suite, how to run it, how a fixture maps to a schema, the
two post-checks, the pattern-anchoring note, and what a green run does and
does not prove. Its fixture table goes, and the advice for regex engines
without lookahead moves to `IMPLEMENTING.md` section 10.2; section 10.1
describes how to run the read-only inbound check.

Measured in the trial run (section 2):

- `sec-10` renders at 1157 words, against 2656 at -00 (limit 1328).
- `sec-11` renders at 1714 words, against 3674 at -00 (limit 1837).
- `app-h` renders at 562 words, against 1819 at -00 (half: 909).
- The core rendering goes from 22530 to 19115 words. The companion does
  not change (19171).
- Of the 43 normative sentences in `sec-10` and `sec-11`, 23 are `keep`
  (15 of them unchanged) and 20 `demote` (all duplicates of a sentence
  kept elsewhere in the draft). None is restated, moved or added. `app-h`
  has no normative sentence.
- Core coverage goes from 101 to 91 sentences in scope, and the
  unclassified baseline from 27 to 6 (all 6 in `sec-4`).

## 2. Findings

All commands were run from the repository root on
`step-09-versioning-security-rewrite` (= `rev-01` with steps 01 to 08 and
the PLAN briefs for 09 to 11), with a clean tree. The trial edits were made
only in a `git archive HEAD` copy under the session scratchpad; the
repository was not touched.

1. **Baseline.** `make -C draft` passes: core coverage `101 normative
   sentences in scope: 15 fixture, 2 informative, 57 operational, 27
   unclassified`; companion `160 ... 64 fixture, 6 informative, 90
   operational, 0 unclassified`; fixture gate `121 fixtures checked, 0
   unexpected.` and `114 signed peer cases and 10 MIME cases checked, RFC
   8032 vectors ok, 0 unexpected.` `xml2rfc --version` is 3.34.1. `wc -w
   dist/*.txt` gives 22530 (core) and 19171 (companion). xml2rfc prints the
   same two warnings before and after the change (consensus, document
   date).
2. **Length, by step 07's measure** (rendered words without page furniture,
   table rules and `|`; figures and tables count). With `secwords` (section
   7, step 2) on `git show main:dist/draft-rapp-ammp-00.txt`:
   - `13.  Versioning and Conformance` to `14.  Security Considerations`:
     2656 (13.1 1173, 13.2 417, 13.3 1062), so the limit is 1328. Today
     (`10.` to `11.`): 2196 (10.1 1175, 10.2 240, 10.3 777). Trial: 1157
     (about 637, 174, 345).
   - `14.  Security Considerations` to `15.  IANA Considerations`: 3674
     (3142 without 14.17, the peer subsection that step 02 moved; the plan
     uses the full section, as steps 07 and 08 did), so the limit is 1837.
     Today (`11.` to `12.`): 3133. Trial: 1714. The first trial was 2320;
     do not lengthen section 4.1's `sec-11` text without re-measuring
     (margin 123 words).
   - `Appendix J.  Conformance Suite` to `Appendix K.`: 1819. Today
     (`Appendix G.` to `Appendix H.`): 1139. Trial: 562. The brief sets no
     number for the appendix; the plan holds it to half anyway (A4).
3. **The sentence inventory.** `normative.extract` finds 43 normative
   sentence ids in `sec-10-1` (8), `sec-10-2` (5), `sec-10-3` (13) and
   `sec-11-1` to `sec-11-16` (17). `app-h` has none ("does NOT prove" carries
   no keyword in `normative.KEYWORDS`). Coverage today: `sec-10-*` holds 21
   of the 27 baseline (unclassified) entries, plus 5 classified ones;
   `sec-11` is outside `check_coverage.py`'s scope (`in_coverage_scope`
   takes `sec-3` to `sec-10`), so its sentences have no entries and need
   none. The splitter breaks only before a capital, `*`, `"`, a backtick,
   `(` or `[`. The first trial appended "`<tt>kind</tt>`, the top-level and
   per-attachment `outcome` ... stay closed" after `f85e8efed467`, which
   joined the two and changed the id the brief says to keep; the text now
   says "Three vocabularies stay closed: ...". Every normative sentence in
   section 4.1 starts a split.
4. **The brief's two Keep sentences** (`3c4216a3c86e`, `f85e8efed467`) are
   kept byte for byte, so their ids do not change, and so are `6f905975cfe8`
   and `436ef98bd322`. `3c4216a3c86e`'s lead-in no longer lists the Peer
   Notice: "Runtime-authored documents are open, the Binding Record
   excepted" still covers it, and the companion states it itself
   (`7c2e44006304`, and "Runtime-authored and therefore open (AMMP 10.1)"
   for the Peer Notice, directory and roster schemas).
5. **The companion depends on these sections by number and by content.**
   `check_render.py --core` checks every `<xref target="AMMP"
   section=... relative=...>`. The companion cites `sec-10` (the versioning
   rules and classes it extends), `sec-10-1` (six times: Runtime-authored
   documents are open; the Submit Request is closed; "Unlike the
   Runtime-authored notices"), `sec-10-2` ("as rows of the table in"),
   `sec-11-15` ("the Runtime's own delivery record is authoritative over
   it") and `app-h` (its own list is "in addition to the list in" the
   core's). The step adds and removes no `<section>` (`grep -c '<section'`
   is 68 before and after), keeps `sec-10-2`'s table, keeps "authoritative
   over it" in `sec-11-15`, and keeps the core's "What a green run does not
   prove" list, so every citation still finds its content. The trial's
   companion `check_render` reports "section numbers for the core match
   it".
6. **What earlier steps left to `sec-11`, and where it is now.** Step 07's
   ledger cites `sec-11-2` (the symlink and FIFO threats: kept),
   `sec-11-4` (the consequence of two writers or drains: kept),
   `sec-11-12` first paragraph (read-only mount, not permission bits:
   kept), `sec-11-15` (forgeable by construction: kept), `sec-3-1` and
   `sec-11-3` (the well-formedness argument: `sec-11-3` keeps a short
   form). Step 08's ledger and its finding 12 cite `sec-11-6` (the
   `security@yourbank.example` example: kept), `sec-11-7` (the overlooked
   header fields, scoped to header fields: kept), `sec-11-8` (the digest
   rationale: kept), `sec-11-9` (the oracle: kept), `sec-11-10` (why the
   path comes from the index: kept) and `sec-11-13` (non-reuse after
   deletion: a keyword-free pointer kept, so step 08's changes entry,
   "`sec-11-13` and `sec-11-4` now say the same", stays true).
7. **Other places that cite `sec-10`, `sec-11` or `app-h`** (every xref
   from outside them was read). Still true: `sec-3-2` and "Why This Work Is
   Brought to the IETF" (`sec-11-14` says what is wire-verifiable, now by
   pointing to `app-h`); `sec-4-1` (`sec-11-1`, `sec-11-2`, `sec-11-4`,
   `sec-11-15`); `sec-5`, `sec-5-1` (`sec-10-1`, `sec-11-7`, `sec-11-8`);
   `sec-6`, `sec-6-1` (`sec-10-1`, `app-h`); `sec-7`, `sec-7-1`
   (`sec-10-1`); `sec-iana-open` (`sec-10-1`); the Golden Examples' pins
   (`draft/fixtures.toml`): `fx-notice-ref-mismatch` cites `sec-10-3`,
   which still requires a Connector to drop that fixture, and the two
   envelope pins cite `sec-10-1`, which still states both rules. The
   step 08 coverage note on `3ce0fb822ea2` ("the closed-direction rationale
   is in Versioning") stays roughly true: Versioning points to `sec-11-11`,
   which holds it.
8. **References.** Every reference cited in the old `sec-10`, `sec-11` and
   `app-h` is still cited (RFC5322, RFC2045, RFC6761, JSON-SCHEMA-2020-12,
   AMMP-PEER), so none becomes unused.
9. **`IMPLEMENTING.md`.** Sections 2.1, 2.2 and 2.3 already carry the
   system-call recipes that `sec-11-2` described (three legs, `O_EXCL`,
   the FIFO and `O_NONBLOCK`, `fstat`), from step 07; nothing is added
   there. Sections 10.1 and 10.2 ("Nothing here yet") serve "Conformance"
   and "Conformance Suite", and take the read-only check's mechanism and the
   regex-engine advice. With 4.5 applied the Serves check prints `21 Serves
   lines, 33 names, 0 missing []`, and `grep -c 'Nothing here yet'` falls
   from 8 to 6. No section name the guide quotes changes.
10. **Tool behaviour checked.** `check_render.py` (read): its roster check
    needs the sentence "N fixtures — V valid and I invalid" in `app-h`, not
    the table, so the table can go; it compares JSON blocks only, so the
    `type="text"` block for the validator command can go too.
    `check_coverage.py` (read): it fails on stale entries and on new
    unclassified ones, and does not compare an entry's `section`.
    `normdiff.py` (read): its "changed" pairing is a 0.6 similarity
    heuristic. `fixtures/validate.py`: the docstring edit of 4.7 leaves the
    module's code unchanged (an `ast.dump` of the module without its
    docstring is identical before and after, A13).
11. **The coverage gate after the change** (trial). `check_coverage.py`
    reports 15 stale entries and 5 new sentences. With 4.4 applied it
    prints `check_coverage (draft/draft-amap.xml): 91 normative sentences
    in scope: 24 fixture, 3 informative, 58 operational, 6 unclassified`
    and `check_coverage: OK`. Of the 15 removed entries, 14 were baseline.
12. **The rest of the gate, in the trial.** `make -C draft` exits 0: sync
    0 differ for both drafts; both `check_render: OK`; fixture gate
    unchanged; `make -C draft reproducible` reports "identical" for both
    drafts. A replica of `normdiff.py`'s pairing against `HEAD` gives `3
    added, 26 removed, 2 changed` for the core (`db837b04d5bf` →
    `981d3850511d`, `9cb9945556a1` → `dd44923cea45`), nothing in the back
    matter, and no change in the companion. The ledger check (section 7,
    step 6) prints `rows: 43`, `ids at base: 43 , without a row: 0`,
    `removed without a row: []`, `added without a row: []`,
    `Counter({'keep': 23, 'demote': 20})`.
13. **Mechanism left in the sections.** After the change, `sec-10` to the
    end of `sec-11`, and `app-h`, contain none of `O_NOFOLLOW`, `O_EXCL`,
    `fstat`, `openat`, `O_NONBLOCK`, `flock`, "OS-level lock", `RE2` (A12).
    "sniffing the bytes" stays in `sec-11-8`'s kept sentence: it names a
    policy, not a system call.
14. **Dead ends.**
    - Do not paraphrase the XML of 4.1 to 4.3; extract it with the script.
      Whitespace and line breaks do not change an id; words and punctuation
      do.
    - Do not cut the `sec-10-2` table or rename `sec-10-2`: the companion
      cites the table by number (finding 5).
    - Do not add or remove a `<section>`, or rename one: `IMPLEMENTING.md`
      quotes the `sec-11` subsection names, and the companion cites
      `sec-11-15` by number.
    - Do not cite `IMPLEMENTING.md` from the draft's body (step 07's plan,
      8.6: references are step 10's). Only the changes entry names it.
    - Do not touch the companion, `schemas/`, the fixtures themselves,
      `draft/fixtures.toml`, `draft/examples/` or `spec/`. In `fixtures/`,
      only `validate.py`'s docstring changes.
    - Do not use `wc -w` on a section; use `secwords`.

## 3. Files

| File | Change |
|---|---|
| `draft/draft-amap.xml` | `sec-10` through the end of `sec-11` replaced, keeping `sec-10-2`'s table and `sec-11-16` byte for byte (4.1); `app-h` replaced (4.2); one bullet added to `app-history` (4.3) |
| `dist/draft-rapp-ammp-01.xml`, `dist/draft-rapp-ammp-01.txt` | regenerated by `make -C draft`, never edited |
| `draft/coverage.toml` | 15 stale entries removed, 5 added, 7 baseline entries classified, header comment updated (4.4) |
| `IMPLEMENTING.md` | text in sections 10.1 and 10.2, replacing "Nothing here yet." (4.5); no heading changes |
| `CLAUDE.md`, `WORKFLOWS.md`, `draft/README.md` | the unclassified and in-scope counts (4.6); CLAUDE.md's paraphrase of the NOT-CHECKED list (4.7) |
| `fixtures/validate.py` | four bullets of the module docstring's NOT-CHECKED list (4.7); no code change |
| `revision/ledger.md` | rows 09-1 to 09-43 appended (section 5) |

Nothing else changes. In particular these are untouched: `draft/peer/`,
`dist/draft-rapp-ammp-peer-00.*`, `draft/fixtures.toml`, `draft/examples/`,
`schemas/`, every fixture file, `fixtures/peer-signed/`, `spec/`, `site/`,
`docs/`, `CONFORMANCE.md`, `README.md`, `.github/`, `.claude/`,
`revision/PLAN.md` and `revision/DESIGN.md`. `revision/COUNT.jsonl` is the
orchestrator's.

## 4. Text changes

### 4.0 Applying 4.1 to 4.3

Copy the blocks with this script, from the repository root, not by hand.
It takes `sec-10-2`'s `<table>` and the whole `sec-11-16` section from the
current file, so neither is retyped.

```sh
python3 - <<'PYEOF'
import re
plan = open('revision/steps/09-versioning-security-rewrite.md').read()
def blk(n):
    return re.search(r'<!-- BEGIN %s -->\n```[a-z]*\n(.*?)```\n<!-- END %s -->' % (n, n),
                     plan, re.S).group(1)
p = 'draft/draft-amap.xml'
x = open(p).read()
s = x.index('      <section anchor="sec-10-2">')
t0 = x.index('        <table>', s)
t1 = x.index('        </table>\n', t0) + len('        </table>\n')
table = x[t0:t1]
s = x.index('      <section anchor="sec-11-16">')
e = x.index('      </section>\n', s) + len('      </section>\n')
sec1116 = x[s:e]
new = blk('4.1a') + table + blk('4.1b') + blk('4.1c') + sec1116 + '    </section>\n'
a = x.index('    <section anchor="sec-10">'); b = x.index('    <section anchor="sec-12">')
x = x[:a] + new + x[b:]
a = x.index('    <section anchor="app-h">'); b = x.index('    <section anchor="app-i">')
x = x[:a] + blk('4.2') + x[b:]
i = x.index('<t><strong>Timestamps are defined.</strong>')
j = x.index('</li>\n', i) + len('</li>\n')
x = x[:j] + blk('4.3') + x[j:]
open(p, 'w').write(x)
PYEOF
```

In the trial this produced a file whose SHA-256 is
`3be8ba2b2a77d2e2c01f7eae9fd457a820f25e274746b2dbd8541a2ded0d72a2`
(`sha256sum draft/draft-amap.xml`, before `make`). If the hash differs, the
blocks were not copied exactly; find out why before going on. Then run
`make -C draft sync` (it must rewrite no block) and `make -C draft`.

### 4.1 `<section anchor="sec-10">` through the end of `<section anchor="sec-11">`: replace

Everything from the line `    <section anchor="sec-10">` up to, but not
including, `    <section anchor="sec-12">` is replaced by: block 4.1a, the
current `sec-10-2` `<table>` element unchanged, block 4.1b, block 4.1c, the
current `<section anchor="sec-11-16">` unchanged, and the closing
`    </section>` of `sec-11`.

What changes, section by section:

- **`sec-10-1`.** The fail-closed rule and the ordering rule become one
  paragraph (`6f905975cfe8` unchanged; `db837b04d5bf` reworded). The
  "checking first makes fail-closed implementable" rationale moves to
  `sec-11-11`. The outbound asymmetry paragraph becomes two sentences
  (row 09-3; the duplicate `reason_code` MUST goes, row 09-4). The
  "version signal, not member rejection" paragraph merges into "When the
  wire major changes". The tolerance bullets keep `3c4216a3c86e` and
  `436ef98bd322` unchanged; their rationale and the "additionalProperties
  is absent from ..." schema note go (the rationale is in `sec-11-11`;
  the schemas show the rest). The Submit Request bullet keeps the rule
  keyword-free (its MUST is `sec-5`'s, row 09-7). The Peer Statement and
  Control Notice clause goes (the companion says it: "Unlike the
  Runtime-authored notices ..."). The value-tolerance paragraph keeps
  `f85e8efed467` unchanged and drops its rationale; the closed-enum
  paragraph is folded into it. "Why `"2"`" and "Change control" stay,
  shorter.
- **`sec-10-2`.** The two `contract_version` sentences stay; the "reflects
  what implementations emit today" sentence becomes "The table below
  summarizes the schemas (...), which are normative." The table is
  unchanged. The `processed/` paragraph (row 09-13) and the "Emission of
  `contract_version` ... is mandatory" paragraph (it repeated REQUIRED)
  go.
- **`sec-10-3`.** The two framing paragraphs become one. The two classes
  keep their produce and consume bullets (`d9dd5972956a`, `05bab06db4ea`
  unchanged; `9cb9945556a1`, `48fdec845fb9` reworded). The producing-side
  and behavioral bullets of both classes become one sentence after them
  (`f31f9fcdce6a`, rows 09-17, 09-19, 09-20, 09-26). The bullets that
  repeated `sec-7-3`, `sec-9-1` and `sec-4-1` go (rows 09-23 to 09-25), and
  so do the "two independent conditions" paragraph (now one sentence in
  `app-h`) and the clean-Descriptor paragraph (now "Accepting a Notice
  means relaying it, not fetching its bytes"). The read-only check stays,
  and cites `sec-11-12` for why permission bits are not enough.
- **`sec-11` opening.** Says the section describes threats and how the
  obligations counter them, and names the three subsections with a
  requirement of their own (8.4). The threat-actor paragraph is unchanged.
- **`sec-11-1` to `sec-11-15`.** Each keeps its threat and names the
  section whose requirement counters it. Thirteen MUSTs that repeated an
  earlier requirement become keyword-free (rows 09-27 to 09-40, except
  09-33). `sec-11-2` loses the three-leg bullets, the `O_EXCL` and
  non-blocking audit-log paragraph and the read-side recipe (all in
  `IMPLEMENTING.md` 2.1 to 2.3 since step 07); it keeps the threats (path
  swaps, planted links, FIFOs and hard links, unbounded files) and the
  caps. `sec-11-12`'s second paragraph (strictness is not the control)
  merges into `sec-11-11`. `sec-11-14`'s list goes: `app-h` holds the one
  list. `sec-11-8`, `sec-11-15` and `sec-11-16` keep their own MUSTs
  unchanged.

Section 4.9 lists the keyword-free content cut and where it still is.

<!-- BEGIN 4.1a -->
```xml
    <section anchor="sec-10">
      <name>Versioning and Conformance</name>
      <section anchor="sec-10-1">
        <name>Versioning</name>
        <t><strong>The version rule.</strong> <tt>contract_version</tt> is a
major-version string. A consumer MUST check it before any schema validation,
comparing majors as non-negative decimal integers. A consumer that reads a
<strong>higher major</strong> than it speaks MUST <strong>fail closed</strong>
— refuse to process the artifact — and MUST NOT silently mis-parse it. An
absent, lower, or higher major is a <strong>version refusal</strong>: a
distinct outcome, never folded into the malformed-document drop path of
<xref target="sec-7-1"/> (<xref target="sec-11-11"/>).</t>
        <t>A Runtime that refuses a Submit Request by version MAY carry the
refusal on the ordinary rejection path, a top-level <tt>rejected</tt> Result
with <tt>reason_code</tt> <tt>"unsupported_contract_version"</tt>
(<xref target="sec-6-1"/>), and MUST do so for a request that carries no
<tt>contract_version</tt>. A Connector has no document in which to report a
version-refused Notice, so an inbound refusal stays on the Connector's
side.</t>
        <t><strong>Unknown members are tolerated in one direction only.</strong></t>
        <ul spacing="normal">
          <li>
            <t><strong>Runtime-authored documents are open</strong>, the Binding
Record excepted: in this document, the Deliver Notice, the Inbound Message and
the Result. A consumer MUST ignore members it does not recognize, at
every level of the document, and MUST NOT reject, drop, or fail the
artifact on their account. Emitting an unknown member is still a
<strong>producer</strong> non-conformance: a Runtime MUST NOT emit members this
document does not define.</t>
          </li>
          <li>
            <t><strong>The Submit Request is closed</strong> at every level
(<xref target="sec-5"/>). It is Agent-authored, and an unrecognized member
earns a legible <tt>rejected</tt> Result, never a silent loss
(<xref target="sec-11-11"/>).</t>
          </li>
          <li>
            <t><strong>Consequently</strong>, adding an optional member to a
Runtime-authored document needs no new wire major; adding any member to the
Submit Request requires one.</t>
          </li>
          <li>
            <t>The Binding Record is closed, for the reason given in
<xref target="sec-9-1"/>.</t>
          </li>
        </ul>
        <t><strong>Unknown values.</strong> An optional, explicitly advisory enum
on a Runtime-authored artifact — <tt>message.sender_standing</tt> and
<tt>message.provenance</tt> (<xref target="sec-7-1"/>) — is scoped the same way. A consumer
MUST tolerate a value it does not recognize, treating it as opaque or as the
member being absent, and MUST NOT reject, drop, or fail the artifact on
that account; a Runtime MAY add a value to either vocabulary without a new wire
major. Three vocabularies stay closed: <tt>kind</tt>, the top-level and
per-attachment <tt>outcome</tt>, and the inbound Descriptor's
<tt>disposition</tt>. Each selects a processing path or gates byte publication
(<xref target="sec-7-2"/>), so a new value in any of them requires a new wire
major.</t>
        <t><strong>When the wire major changes.</strong> A change that a consumer
of the current major would reject or misread as a whole document requires a new
wire major, so that the consumer refuses it by version and both sides upgrade
deliberately; rejecting an unrecognized member is not a version mechanism. A
change whose only incompatibility already travels a designed, per-artifact
refusal path (a <tt>rejected</tt> Result for one request, or the drop of one
Notice under <xref target="sec-7-1"/>) does not require one, since a new major
would make every counterpart on the old one refuse all traffic. Revisions of
this document are not wire versions: a revision that requires no new wire major
leaves <tt>contract_version</tt> unchanged.</t>
        <t><strong>Why the wire version is <tt>"2"</tt>.</strong> Before this
document, implementations exchanged an earlier, incompatible shape under
<tt>"1"</tt>, with no attachments and closed envelopes. Reusing <tt>"1"</tt>
would give one major two meanings and defeat the fail-closed rule where it is
needed, so the wire version starts at <tt>"2"</tt>, which is also what current
implementations emit and check (<xref target="app-history"/>). The authors would
be glad of the community's view on whether a reset is nonetheless worth its
cost.</t>
        <t><strong>Change control.</strong> A capability change starts with a
change to this document, its schemas, and its fixtures, before either side
implements it; neither a Runtime nor a Connector may invent a wire member
locally. A change that breaks an existing fixture is taken deliberately by both
sides, and requires a new wire major only under the rule above.</t>
      </section>
      <section anchor="sec-10-2">
        <name>Required versus optional</name>
        <t><tt>contract_version</tt> is REQUIRED on the Submit Request, the Deliver
Notice, the Inbound Message and the Result.
It is OPTIONAL on the
Binding Record (<xref target="app-e"/>). The table below summarizes the
schemas (<xref target="app-a"/> to <xref target="app-e"/>), which are
normative.</t>
```
<!-- END 4.1a -->

The current `sec-10-2` `<table>` element goes here, unchanged. Then block 4.1b:

<!-- BEGIN 4.1b -->
```xml
      </section>
      <section anchor="sec-10-3">
        <name>Conformance</name>
        <t><strong>The fixtures are the other side.</strong> An implementation
proves conformance by passing them with <strong>no counterpart present</strong>
(<xref target="app-h"/>). An obligation about how an implementation acts on a
filesystem or applies policy, rather than about the shape of a document, lies
outside the fixtures and is checked operationally; <xref target="app-h"/> lists
those obligations.</t>
        <t>This document defines two conformance classes. An implementation MAY claim
both. Claiming either without the corresponding fixture run, and without
the prescribed operational check for that class's behavioral obligations,
is not conformance.</t>
        <t><strong>Runtime conformance class.</strong> An implementation claiming Runtime
conformance:</t>
        <ul spacing="normal">
          <li>
            <t>MUST produce Deliver Notice documents valid against the deliver-notice
schema (<xref target="app-c"/>) and Result documents valid against the result schema
(<xref target="app-b"/>); MAY produce Inbound Message documents, which when produced
MUST be valid against the inbound-message schema (<xref target="app-d"/>); and MAY
produce a Binding Record valid against the binding-record schema
(<xref target="app-e"/>).</t>
          </li>
          <li>
            <t>MUST consume Submit Request documents: it MUST accept every valid
<tt>request-*</tt> fixture and MUST reject every invalid <tt>request-*</tt> fixture.</t>
          </li>
        </ul>
        <t><strong>Connector conformance class.</strong> An implementation claiming Connector
conformance:</t>
        <ul spacing="normal">
          <li>
            <t>MUST produce Submit Request documents valid against the
submit-request schema (<xref target="app-a"/>).</t>
          </li>
          <li>
            <t>MUST accept every valid <tt>notice-*</tt>, <tt>message-*</tt>, and
<tt>result-*</tt> fixture, including those carrying unrecognized members or
unrecognized advisory values, and MUST drop every invalid <tt>notice-*</tt>
fixture under the rule of <xref target="sec-7-1"/>, except
<tt>invalid/notice-version-1.json</tt>, which it MUST refuse by version
instead (<xref target="sec-10-1"/>). Accepting a Notice means relaying it, not
fetching its bytes (<xref target="sec-7-2"/>).</t>
          </li>
        </ul>
        <t>An implementation claiming either class MUST validate the documents it
emits against their schemas, and MUST meet the obligations of Sections
<xref format="counter" target="sec-4"/> through <xref format="counter" target="sec-9"/>
that no document validator can observe, which <xref target="app-h"/>
lists. The peer-origin profile <xref target="AMMP-PEER"/> defines two further
sub-classes.</t>
        <t><strong>Read-only inbound tolerance — the prescribed operational check.</strong> Run
the Connector against an inbound tree it cannot write — a genuinely read-only
mount, not merely cleared permission bits (<xref target="sec-11-12"/>) — and
confirm that it starts, relays every pending Notice, resolves bodies, and
submits outbound requests, without requiring any write under
<tt>inbound/</tt> to succeed (<xref target="sec-4-1"/>).</t>
      </section>
    </section>
```
<!-- END 4.1b -->

Block 4.1c, which the current `sec-11-16` section and the closing `    </section>` of `sec-11` follow:

<!-- BEGIN 4.1c -->
```xml
    <section anchor="sec-11">
      <name>Security Considerations</name>
      <t>This section describes the threats this protocol's obligations address
and how those obligations counter them. Except in
<xref target="sec-11-8"/>, <xref target="sec-11-15"/> and
<xref target="sec-11-16"/>, every requirement it refers to is stated in
Sections <xref format="counter" target="sec-4"/> through
<xref format="counter" target="sec-10"/>. Throughout, enforcement is
Runtime-side, and no property depends on the Agent or its Connector behaving
(<xref target="sec-3-2"/>).</t>
      <t>The threat actor assumed throughout is a <strong>fully compromised Agent</strong> with
write access to its own Namespace, running as a uid that owns the files it
creates, able to act concurrently with the Runtime, and able to observe or
predict the filenames the Runtime is about to use.</t>
      <section anchor="sec-11-1">
        <name>Path authority and traversal</name>
        <t>If an identifier from a file's contents named a write path, the Agent,
which writes those contents, could direct a Runtime-privileged write anywhere
the Runtime can reach. The Runtime therefore derives every path from validated
filenames and data it controls (<xref target="sec-4-1"/>), and keys inbound
artifacts on the notice identifier it minted, never on the provider
<tt>message.id</tt>, which is external and arbitrary. The schemas pin
<tt>notice_id</tt> and <tt>req_id</tt> to character sets safe as path
components; <tt>message.id</tt> is never used as one.</t>
      </section>
      <section anchor="sec-11-2">
        <name>Symlinks, descriptors, and open discipline</name>
        <t>A filesystem shared with an untrusted party makes every path-based check
racy. The Agent can swap any component of a path it owns for a symbolic link
between a Runtime's check and its act, plant a link, a FIFO, or a hard link at a
name the Runtime will use, and present files of any size. A link in a parent
directory redirects a write as surely as one at the final name, and a FIFO, not
being a link, can block an open that refuses links.
<xref target="sec-4-1"/> counters each of these with a property of the object
the Runtime acts on. Its size and count caps are not optional hardening: without
them an Agent can exhaust the Runtime with an unbounded Sidecar or request.</t>
      </section>
      <section anchor="sec-11-3">
        <name>Time-of-check to time-of-use, and ingest by copy</name>
        <t>Validating a file in place and then using it is a race: the Agent can
rewrite the bytes in between, so the document that passed policy need not be
the one sent. Ingest by copy (<xref target="sec-4-1"/>) closes it, since every
check and all composition run on the Runtime's private copy. It also means that
"the request approved is the request sent" never rests on the Connector leaving
a published file alone (<xref target="sec-3-2"/>).</t>
      </section>
      <section anchor="sec-11-4">
        <name>Concurrency</name>
        <t>The <tt>.tmp</tt>-then-rename publish, the commit sentinel, and the
non-reuse of <tt>req_id</tt> all assume a single writer and a single drainer
per Namespace, and none of them provides mutual exclusion
(<xref target="sec-4-1"/>). Two concurrent drains can send one request twice;
two concurrent writers can collide on a <tt>req_id</tt> and overwrite a
published request, so that a verdict names a request that no longer exists as
written.</t>
      </section>
      <section anchor="sec-11-5">
        <name>Attribution spoofing</name>
        <t>Attribution is the Namespace a file arrived in, never an identifier
inside it (<xref target="sec-4-1"/>): a compromised Agent can write any
<tt>agent_id</tt> it likes, and the mount, not the member, stops it naming
another Agent. The Binding Record, on an Agent-writable Volume, is likewise
untrusted and grants nothing (<xref target="sec-9-1"/>).</t>
      </section>
      <section anchor="sec-11-6">
        <name>Untrusted content</name>
        <t>Inbound mail is an injection vector aimed at the Agent's reasoning, and
every sender-originated string is untrusted content (<xref target="sec-7-1"/>).
Two cases are often assumed safe.</t>
        <t><strong><tt>message.from</tt> is attacker-controlled display data.</strong>
<tt>"security@yourbank.example &lt;attacker@evil.example&gt;"</tt> is a legal
value, and renders convincingly. Verified sender identity is only what the
Runtime summarizes into <tt>sender_standing</tt> and <tt>verdict</tt>, or, on a
Peer Notice, the <tt>message.from</tt> the Runtime asserts
(<xref target="AMMP-PEER"/>).</t>
        <t><strong>An attachment <tt>filename</tt> is an injection payload.</strong>
A quarantined file named to look like an instruction reaches the Agent's
context although its bytes were withheld: a disposition speaks about bytes,
never about the strings that describe them. <tt>media_type</tt> is likewise a
declaration, so policy follows the Runtime's own sniffing of the bytes.</t>
        <t>None of <tt>verdict</tt>, <tt>sender_standing</tt>, or
<tt>provenance</tt> licenses an Agent to obey body content; what an Agent does
with a message is Connector and deployment policy.</t>
      </section>
      <section anchor="sec-11-7">
        <name>Recipient policy and header injection</name>
        <t>Recipient policy is the exfiltration boundary, and a Runtime decision:
<tt>draft.to</tt> and <tt>draft.cc</tt> are requests, not instructions. Because
policy is evaluated over exactly the set transmitted to
(<xref target="sec-5-1"/>), it cannot pass one parse of the recipients while
another is sent, and a Runtime-side addition such as a bcc cannot escape it.
The narrow addr-spec profile removes the forms (display names, lists, quoted
local parts, comments, IP literals, folding whitespace) on which two parsers
can disagree about whether an address matches the allowlist; the cost is that
some legitimate <xref target="RFC5322"/> addresses cannot be expressed.</t>
        <t>Any Agent-authored string that is composed into a header field can
attempt to introduce a header boundary with CR, LF, or NUL. A document can reach
composition by a path that bypassed schema validation, which is why the
Runtime also rejects or strips them there (<xref target="sec-5-1"/>). The
members most easily overlooked go straight into headers:
<tt>reply_to_message_id</tt> becomes <tt>In-Reply-To:</tt>, and an
attachment's <tt>media_type</tt> becomes a MIME part's <tt>Content-Type:</tt>
<xref target="RFC2045"/>.</t>
      </section>
      <section anchor="sec-11-8">
        <name>The outbound digest is not a trust boundary</name>
        <t>The Agent controls both an outbound attachment's bytes and its
<tt>sha256</tt>, so a matching digest shows only that the request is
consistent; it catches corruption, and authenticates nothing. A
Runtime MUST NOT treat a digest match as evidence about the content's
safety, and MUST apply its own policy — sniffing the bytes, applying type
and size rules — to the staged copy regardless. Inbound, <tt>size_bytes</tt>
is provider-declared and advisory (<xref target="sec-7-2"/>).</t>
      </section>
      <section anchor="sec-11-9">
        <name>Confirmation-oracle avoidance</name>
        <t>An inbound <tt>sha256</tt> appears only where the Runtime asserts
<tt>clean</tt> (<xref target="sec-7-2"/>). A digest of a withheld attachment
would let an Agent confirm whether a guessed file was the one quarantined, and
has no integrity value without the bytes. For the same reason, quarantined mail
produces no Notice at all.</t>
      </section>
      <section anchor="sec-11-10">
        <name>Byte-absence and artifact-absence as the access gate</name>
        <t>The access gate is the absence of bytes, not a flag in a document: only
<tt>clean</tt> bytes are published, and <tt>content_ref</tt> exists only for
them (<xref target="sec-4-1"/>), so an Agent that ignores every disposition
still cannot read what was never written. A withheld body is likewise not
spooled, and a Connector has no fallback fetch (<xref target="sec-7-3"/>);
"retired" and "never spooled" look the same to it, by design. Deriving the byte
path from the <tt>notice_id</tt> and the index, never from the
<tt>content_ref</tt> text (<xref target="sec-7-2"/>), stops a Descriptor naming
another Notice's Sidecar directory, whose bytes the Agent was never
granted.</t>
      </section>
      <section anchor="sec-11-11">
        <name>Fail-closed version handling, and the cost of tolerance</name>
        <t>The version check runs before schema validation so that "wrong
version" and "malformed" stay distinct (<xref target="sec-10-1"/>); folding them
together loses mail silently. Tolerance of unknown members is direction-aware.
On a Runtime-authored document, strictness defends nothing, since an attacker
able to write a Notice at all (a writable inbound tree) can write a
schema-valid one, and the control there is the mount
(<xref target="sec-11-12"/>); strictness only loses mail. On the
Agent-authored Submit Request, closure makes an outbound <tt>content_ref</tt>,
or any other smuggled member, a legible rejection rather than something a
Runtime might one day interpret. Unknown values are tolerated only in the two
advisory vocabularies, because <tt>kind</tt>, <tt>outcome</tt>, and
<tt>disposition</tt> select processing paths, where an unknown value treated as
opaque would silently select a default.</t>
      </section>
      <section anchor="sec-11-12">
        <name>Inbound integrity and the writability of the inbound tree</name>
        <t>A read-only inbound mount is what makes a delivered Notice unforgeable
(<xref target="sec-4"/>); permission bits are not, since a same-uid Agent can
change a mode it owns. A deployment that leaves inbound writable accepts that
an Agent can forge or alter a Notice. A Connector that needs to write under
<tt>inbound/</tt> breaks against any Runtime enforcing inbound integrity.</t>
      </section>
      <section anchor="sec-11-13">
        <name>Retention, deletion, and lost verdicts</name>
        <t>Deletion rights are named per artifact (<xref target="sec-4-2"/>)
because an unnamed right becomes unbounded growth or a data-loss path. A Result
deleted unread is a lost verdict, and nothing tells a Runtime it was read. A
Connector deleting from <tt>processed/</tt> or <tt>results/</tt> removes state
a simple implementation derives the next <tt>req_id</tt> from, which is why the
non-reuse of <tt>req_id</tt> survives deletion (<xref target="sec-4-2"/>); the
same deletions are why a Runtime cannot keep durable state in
<tt>processed/</tt>.
The Runtime's record of what it sent belongs outside this protocol.</t>
      </section>
      <section anchor="sec-11-14">
        <name>What is wire-verifiable, and what is a Runtime obligation</name>
        <t>A green conformance run proves that documents have the right shape,
and nothing about a filesystem or a policy; <xref target="app-h"/> lists what
is checked another way. Two limits belong to the trust model.
<tt>disposition == "clean"</tt> is the Runtime's assertion, on a basis this
document does not specify, never a proof. And this protocol cannot make a
Runtime trustworthy: it can only make everything the Agent contributes inert
until a Runtime acts on it, and whatever the Runtime asserts legible and
attributable to the Runtime.</t>
      </section>
      <section anchor="sec-11-15">
        <name>The extension space, and outcomes as claims</name>
        <t><tt>outbound/ext/&lt;name&gt;/</tt> (<xref target="sec-4-1"/>) is
Agent-writable and has no shape in this document, and nothing
security-relevant may be built on it. Its first use, a per-Notice outcome file,
is written by the receiving Agent and is forgeable by construction: it can
claim a delivery that did not happen, deny one that did, or hide a refusal. An
outcome is therefore a claim, and the Runtime's own delivery record is
authoritative over it (<xref target="sec-4-1"/>). A Runtime that reads outcomes may let them change
what a sender is told or what an operator sees; it MUST NOT let them
change what its own record says happened. There is no inbound extension space,
because an inbound tree is a Runtime assertion about origin
(<xref target="sec-7-1"/>), and a Connector cannot know what a vendor-named
assertion means.</t>
      </section>
```
<!-- END 4.1c -->

### 4.2 `<section anchor="app-h">`: replace

Everything from `    <section anchor="app-h">` up to, but not including,
`    <section anchor="app-i">` is replaced by block 4.2 (the script in 4.0
does it). What changes:

- The fixture table (59 rows mapping each fixture to its schema) goes: the
  filename prefix already determines the schema, and the roster sentence,
  which `check_render.py` checks, stays word for word in its counted part
  ("59 fixtures — 21 valid and 38 invalid").
- The `sourcecode` block with the validator command becomes inline text.
- The keyword subset the validator implements goes to `IMPLEMENTING.md`
  10.2; the dialect and the two post-checks stay.
- The "Connector claim requires both checks" paragraph stays, as one
  sentence, and is the only place that says it (`sec-10-3` points to
  `sec-7-1`).
- The pattern-anchoring note keeps the reason and the disclosed cost (an
  engine without lookahead cannot compile the patterns, and fails loudly);
  which engines, and what an implementer on one does, go to
  `IMPLEMENTING.md` 10.2. "Seven fixtures" becomes "the fixtures whose
  names end in `trailing-newline`" (there are 7 across both drafts; 6 are
  the core's).
- "What a green run does NOT prove" keeps every item, shorter; items that
  belonged together are merged (Sidecar existence, digest and ordinal
  binding; Staging location and ingest by copy; write-side and read-side
  properties with caps). The read-only item points to `sec-10-3` instead
  of repeating the check. **The compose-time item is brought into line
  with step 08's header-field scope** (the brief): "CR, LF, and NUL
  rejected or stripped in each Agent-authored string composed into a
  header field, even where schema validation was bypassed upstream, and
  `body_text` placed after the header section the Runtime terminated".
  The closing paragraph on Sections 7 and 8 becomes the last item.

<!-- BEGIN 4.2 -->
```xml
    <section anchor="app-h">
      <name>Conformance Suite</name>
      <t><em>(Normative for the classes of <xref target="sec-10-3"/>, including
the list of what a green run does not prove.)</em></t>
      <t>The suite is the golden documents under <tt>fixtures/valid/</tt> and
<tt>fixtures/invalid/</tt>, and a validator, <tt>fixtures/validate.py</tt>.
This document's part of the suite contains
<strong>59 fixtures — 21 valid and 38 invalid</strong>; the fixtures of the
companion document <xref target="AMMP-PEER"/> make up the rest of the 121.</t>
      <t><strong>Running it.</strong> <tt>python3 fixtures/validate.py</tt> takes
no arguments and needs no counterpart, network, or dependency. It exits 0 if
and only if every fixture under <tt>valid/</tt> passes and every fixture under
<tt>invalid/</tt> fails: <strong>the fixtures are the other side.</strong></t>
      <t><strong>How a fixture is mapped to a schema.</strong> By filename prefix — <tt>request-</tt> to
the submit-request schema, <tt>notice-</tt> to deliver-notice, <tt>result-</tt> to
result, <tt>message-</tt> to inbound-message, <tt>identity-</tt> to binding-record, and,
for the artifacts of <xref target="AMMP-PEER"/>, <tt>peer-</tt> to peer-notice,
<tt>statement-</tt> to peer-statement, <tt>control-</tt> to peer-control,
<tt>directory-</tt> to peer-directory and <tt>roster-</tt> to roster.</t>
      <t><strong>What the validator checks.</strong> Schema validation in the
JSON Schema 2020-12 dialect <xref target="JSON-SCHEMA-2020-12"/>, plus two
<strong>named post-checks</strong> that standard JSON Schema cannot
express:</t>
      <ul spacing="normal">
        <li>
          <t>on a Result, <tt>attachments[i].index == i</tt>
(<xref target="sec-6-1"/>);</t>
        </li>
        <li>
          <t>on a Notice, an Inbound Message, or a Peer Notice, every
<tt>content_ref</tt> equals <tt>&lt;notice_id&gt;.attachments/&lt;i&gt;</tt> for
its own array position <tt>i</tt> (<xref target="sec-7-2"/>).</t>
        </li>
      </ul>
      <t>Exactly one invalid <tt>notice-*</tt> fixture, and its <tt>peer-*</tt>
counterpart, is schema-valid and fails only the second post-check
(<xref target="fx-notice-ref-mismatch"/>), so a Connector conformance claim
requires running both checks of <xref target="sec-7-1"/>.</t>
      <t><strong>Pattern anchoring.</strong> Every schema pattern that ends in
<tt>$</tt> is written <tt>(?!\n)$</tt>, because a bare <tt>$</tt> matches
before a final newline in several widely used regular-expression engines,
unlike the ECMA-262 dialect that JSON Schema specifies; the fixtures whose
names end in <tt>trailing-newline</tt> pin that case. An engine without
lookahead cannot compile these patterns, and fails loudly rather than
validating loosely.</t>
      <t><strong>What a green run proves.</strong> That every document shape this protocol
defines is accepted or rejected as specified, by an implementation's own
parser, with no counterpart present.</t>
      <t><strong>What a green run does not prove.</strong> No document validator
can observe the following. They are obligations of the conformance classes
regardless (<xref target="sec-10-3"/>), and are checked operationally:</t>
      <ul spacing="normal">
        <li>
          <t>Sidecar files on disk: an extra or a missing file, a directory
present when the Descriptor array is empty or absent, and <tt>size_bytes</tt>
and <tt>sha256</tt> matching the bytes (<xref target="sec-4-1"/>,
<xref target="sec-5-1"/>).</t>
        </li>
        <li>
          <t><tt>filename</tt> display sanitization, and its never-a-path rule.</t>
        </li>
        <li>
          <t>Inbound Sidecar directories and body spools keyed on the
Runtime-minted notice identifier, not the provider <tt>message.id</tt>.</t>
        </li>
        <li>
          <t>Staging out of every Agent's reach, and ingest by copy.</t>
        </li>
        <li>
          <t>Write ordering and atomic publication: Sidecars before
<tt>req-&lt;id&gt;.json</tt>, and <tt>.tmp</tt> then rename.</t>
        </li>
        <li>
          <t>The write-side and read-side path properties, and caps, allowlists,
and quotas.</t>
        </li>
        <li>
          <t>Single writer and single drainer per Namespace.</t>
        </li>
        <li>
          <t>No spooled body for a quarantined or blocked message
(<xref target="sec-7-3"/>).</t>
        </li>
        <li>
          <t>A Connector's tolerance of a read-only <tt>inbound/</tt> tree, by the
check of <xref target="sec-10-3"/>.</t>
        </li>
        <li>
          <t>Compose-time header protection: CR, LF, and NUL rejected or stripped
in each Agent-authored string composed into a header field, even where schema
validation was bypassed upstream, and <tt>body_text</tt> placed after the
header section the Runtime terminated (<xref target="sec-5-1"/>).</t>
        </li>
        <li>
          <t>What an implementation does with a valid document: the
untrusted-content posture and the presentation obligations
(<xref target="sec-7-1"/>), <tt>task_id</tt> as correlation rather than
authorization (<xref target="sec-8"/>), and never taking verified identity from
a mail <tt>message.from</tt>.</t>
        </li>
      </ul>
    </section>
```
<!-- END 4.2 -->

### 4.3 `<section anchor="app-history">`: add a bullet

After the `<li>` whose text begins `<t><strong>Timestamps are
defined.</strong>`, add block 4.3 (the script in 4.0 does it). It carries
no capitalised BCP 14 keyword; keep it that way (`normdiff` reads the back
matter).

<!-- BEGIN 4.3 -->
```xml
        <li>
          <t><strong>Versioning, conformance and security considerations say each
thing once.</strong> <xref target="sec-10"/> states the version rule, the
tolerance rules and the two conformance classes without repeating requirements
of earlier sections. A conformance claim of either class now covers validating
the documents the implementation emits and every obligation of Sections
<xref format="counter" target="sec-4"/> to <xref format="counter" target="sec-9"/>
that no validator can observe. <xref target="sec-11"/> describes each threat
and names the section whose requirement counters it, instead of restating the
requirement or the system calls that meet it. <xref target="app-h"/> keeps what
a conformance claim needs: the table of fixture names, which the filename
prefixes already determine, is gone, and the advice for regular-expression
engines without lookahead is in the guide (<tt>IMPLEMENTING.md</tt>). Its
compose-time item now matches the header-field scope of
<xref target="sec-5-1"/>.</t>
        </li>
```
<!-- END 4.3 -->

### 4.4 `draft/coverage.toml`

Three edits, made by the script below:

- **Remove** the 15 entries whose sentences are gone (the `STALE` list of
  `check_coverage.py`): `db837b04d5bf`, `f28d9bc5a4ab`, `f6cbedb9ad19`,
  `685a7be1d43a`, `e93a0b375208`, `6aee3e29744b`, `8744fcb46179`,
  `d2ed3dfa8978`, `9cb9945556a1`, `48fdec845fb9`, `b9b51804f8b4`,
  `bee2b3ffb909`, `4fb9ae48a08a`, `36b8f36a7885`, `98b723a602db`.
- **Classify** the 7 baseline entries whose sentences are unchanged: each
  loses `baseline = true` and gets the class, fixtures and note given in
  the script.
- **Add** the 5 entries of block 4.4 at the end of the file.

It also extends the header comment by one clause ("6 after the -01
rewrite of Versioning and Conformance did the same").

```sh
python3 - <<'PYEOF'
import re
plan = open('revision/steps/09-versioning-security-rewrite.md').read()
add = re.search(r'<!-- BEGIN 4.4 -->\n```toml\n(.*?)```\n<!-- END 4.4 -->', plan, re.S).group(1)
p = 'draft/coverage.toml'
t = open(p).read()
STALE = ['db837b04d5bf', 'f28d9bc5a4ab', 'f6cbedb9ad19', '685a7be1d43a', 'e93a0b375208',
         '6aee3e29744b', '8744fcb46179', 'd2ed3dfa8978', '9cb9945556a1', '48fdec845fb9',
         'b9b51804f8b4', 'bee2b3ffb909', '4fb9ae48a08a', '36b8f36a7885', '98b723a602db']
CLASSIFY = {
 '6f905975cfe8': ('fixture', ['invalid/notice-version-1.json'],
   'A notice of another major is refused; the fixture carries major 1.'),
 '3c4216a3c86e': ('fixture', ['valid/notice-unknown-member.json', 'valid/message-unknown-member.json', 'valid/result-unknown-member.json'],
   'Each fixture carries a member the schema does not define and must be accepted.'),
 '71e1e29504dc': ('fixture', ['valid/message-clean.json', 'invalid/message-missing-body.json'],
   'Table row summarizing the inbound-message schema; that the artifact is optional is stated in Versioning and Conformance (the Runtime class MAY produce it).'),
 'e5c1d60f40fa': ('fixture', ['valid/identity-basic.json', 'invalid/identity-missing-address.json'],
   'Table row summarizing the binding-record schema; that the file is optional is stated in Binding Record.'),
 'd03d5231fffd': ('informative', None,
   'A permission to claim both classes; it asks nothing checkable of an implementation.'),
 'd9dd5972956a': ('fixture', ['valid/notice-minimal.json', 'valid/result-accepted.json', 'valid/message-clean.json', 'valid/identity-basic.json'],
   'The shapes a Runtime produces are those the valid fixtures of each prefix satisfy.'),
 '05bab06db4ea': ('fixture', ['valid/request-minimal.json', 'valid/request-attachments.json', 'invalid/request-extra-field.json', 'invalid/request-version-absent.json'],
   'The request-* fixtures are the documents a Runtime must accept or reject.'),
}
blocks = re.split(r'(?=^\[\[sentence\]\]$)', t, flags=re.M)
out = []; removed = 0; done = 0
for b in blocks:
    m = re.search(r'^id = "([0-9a-f]{12})"', b, re.M)
    if m and m.group(1) in STALE:
        removed += 1; continue
    if m and m.group(1) in CLASSIFY:
        cls, fx, note = CLASSIFY[m.group(1)]
        assert 'class = "unclassified"\nbaseline = true\n' in b, m.group(1)
        rep = f'class = "{cls}"\n'
        if fx:
            rep += 'fixtures = [' + ', '.join(f'"{f}"' for f in fx) + ']\n'
        rep += 'note = "' + note.replace('"', '\\"') + '"\n'
        b = b.replace('class = "unclassified"\nbaseline = true\n', rep); done += 1
    out.append(b)
t = ''.join(out)
if not t.endswith('\n\n'):
    t = t.rstrip('\n') + '\n\n'
t += add
old = """# each sentence it reworded its real class; 27 after the -01 rewrite of the
# message sections classified every sentence in them). Classify them — fixture,"""
new = """# each sentence it reworded its real class; 27 after the -01 rewrite of the
# message sections classified every sentence in them; 6 after the -01 rewrite
# of Versioning and Conformance did the same). Classify them — fixture,"""
assert old in t
t = t.replace(old, new)
open(p, 'w').write(t)
print('removed', removed, 'classified', done)
PYEOF
```

It must print `removed 15 classified 7`.

<!-- BEGIN 4.4 -->
```toml
[[sentence]]
id = "981d3850511d"
section = "sec-10-1"
class = "fixture"
fixtures = ["invalid/notice-version-1.json", "invalid/request-version-absent.json"]
note = "Reworded for draft-rapp-ammp-01 (step 09) from \"MUST implement the version check by reading\"; the requirement is unchanged."
text = "A consumer MUST check it before any schema validation, comparing majors as non-negative decimal integers."

[[sentence]]
id = "b4eed1d1ac42"
section = "sec-10-1"
class = "operational"
note = "Which Result a Runtime writes for a version-refused request is behaviour no document shows; invalid/request-version-absent.json pins only that the request is refused. Reworded for draft-rapp-ammp-01 (step 09): \"the version-absent request fixture\" became \"a request that carries no contract_version\"."
text = "A Runtime that refuses a Submit Request by version MAY carry the refusal on the ordinary rejection path, a top-level rejected Result with reason_code \"unsupported_contract_version\" (), and MUST do so for a request that carries no contract_version."

[[sentence]]
id = "dd44923cea45"
section = "sec-10-3"
class = "fixture"
fixtures = ["valid/request-minimal.json", "valid/request-attachments.json", "invalid/request-extra-field.json", "invalid/request-attachment-content-ref.json"]
note = "Reworded for draft-rapp-ammp-01 (step 09): \"MUST NOT emit an outbound content_ref\" is implied, because the closed schema has no such member."
text = "MUST produce Submit Request documents valid against the submit-request schema ()."

[[sentence]]
id = "0c898320edc6"
section = "sec-10-3"
class = "fixture"
fixtures = ["valid/notice-unknown-member.json", "valid/notice-provenance-unrecognized-value.json", "valid/message-unknown-member.json", "valid/result-unknown-member.json", "invalid/notice-attachment-ref-index-mismatch.json", "invalid/notice-version-1.json"]
note = "Reworded for draft-rapp-ammp-01 (step 09): the explanation of the two drop checks is in the drop rule and the Conformance Suite appendix."
text = "MUST accept every valid notice-*, message-*, and result-* fixture, including those carrying unrecognized members or unrecognized advisory values, and MUST drop every invalid notice-* fixture under the rule of , except invalid/notice-version-1.json, which it MUST refuse by version instead ()."

[[sentence]]
id = "f31f9fcdce6a"
section = "sec-10-3"
class = "operational"
note = "Validating one's own output, and the obligations no validator can observe (the Conformance Suite appendix lists them), are checked by running the implementation, not by the fixtures. Merged for draft-rapp-ammp-01 (step 09) from the four producing-side and behavioral bullets of the two classes."
text = "An implementation claiming either class MUST validate the documents it emits against their schemas, and MUST meet the obligations of Sections through that no document validator can observe, which lists."
```
<!-- END 4.4 -->

### 4.5 `IMPLEMENTING.md`

No heading changes. No uppercase BCP 14 keyword anywhere (the A9 grep
includes `NOT`). Two sections get text in place of "Nothing here yet.":

- **10.1 Operational checks**: block 4.5a. It says how to make the
  read-only inbound tree the draft's prescribed check needs (a read-only
  mount, not bits), how to run the check, and that the other items on
  `app-h`'s list are checked the same way against a real filesystem.
- **10.2 Schema patterns on other regular-expression engines**: block
  4.5b. It takes the advice cut from `app-h` (which engines cannot compile
  `(?!`, and that an implementer on one removes the lookahead rather than
  adding a check outside the pattern) and the keyword subset that
  `fixtures/validate.py` implements.

```sh
python3 - <<'PYEOF'
import re
plan = open('revision/steps/09-versioning-security-rewrite.md').read()
def blk(n):
    return re.search(r'<!-- BEGIN %s -->\n```markdown\n(.*?)```\n<!-- END %s -->' % (n, n),
                     plan, re.S).group(1).rstrip('\n')
p = 'IMPLEMENTING.md'
t = open(p).read()
a = '"Conformance Suite", the list of what a green run does not prove.\n\nNothing here yet.'
b = '*Serves:* core draft, appendix "Conformance Suite".\n\nNothing here yet.'
assert t.count(a) == 1 and t.count(b) == 1
t = t.replace(a, a.replace('Nothing here yet.', blk('4.5a')))
t = t.replace(b, b.replace('Nothing here yet.', blk('4.5b')))
open(p, 'w').write(t)
PYEOF
```

<!-- BEGIN 4.5a -->
```markdown
The draft prescribes one operational check by name: a Connector run against
an inbound tree it cannot write. Cleared permission bits do not make such a
tree, because an Agent that owns the files can set the bits again; the tree
has to be mounted read-only. On Linux, one way is a bind mount of the
Namespace's `inbound/` directory onto itself, remounted read-only
(`mount --bind` followed by `mount -o remount,bind,ro`); in a container, a
volume mounted read-only does the same. With the tree mounted so, start the
Connector, let it relay every pending Notice and resolve their bodies, and
have it submit a request. Any write it attempts under `inbound/` fails with
`EROFS`; the check passes when everything it does still works.

The other items on the draft's list of what a green run does not prove are
checked the same way, against a real filesystem rather than a document. For
example, plant a symbolic link, a FIFO or a second hard link at a name the
Runtime is about to write or read, and confirm that the Runtime refuses it,
does not stall, and changes nothing outside the Namespace (sections 2.1 to
2.3).
```
<!-- END 4.5a -->

<!-- BEGIN 4.5b -->
```markdown
Every pattern in the schemas that ends in `$` is written `(?!\n)$`. In
Python's `re`, in Java and in .NET, a bare `$` also matches before a single
trailing newline, unlike the ECMA-262 dialect that JSON Schema specifies, and
these patterns exist to keep control characters out of the values they
check. The lookahead closes that gap in the schemas themselves, so it does
not depend on any one validator.

Engines without lookahead, such as RE2 (Go's `regexp`), Rust's `regex` crate
and POSIX ERE, cannot compile `(?!`, so the schemas that carry the guard
(every schema except result and binding-record) fail to load on them. Those
engines already treat `$` as the end of the string and never had the gap. On
one of them, remove the `(?!\n)` from each pattern rather than adding a check
outside the pattern, which would be unnecessary. The failure is a compile
error, never a silent acceptance.

`fixtures/validate.py` implements only the keywords these schemas use:
`type`, `const`, `enum`, `minLength`, `pattern`, `minItems`, `minimum`,
`items`, `required`, `properties`, `additionalProperties`, `allOf`, and a
single `if`/`then` pair. All of them are standard JSON Schema 2020-12, so a
full validator gives the same results.
```
<!-- END 4.5b -->

### 4.6 Counts in repository documents

- `CLAUDE.md`, "Two workflows ...": "marked `baseline = true` and
  unclassified; 27 remain." becomes "... 6 remain."
- `CLAUDE.md`, "Known-wrong, unfixed": "has a 27-sentence unclassified
  baseline" becomes "has a 6-sentence unclassified baseline".
- `WORKFLOWS.md`, "The checks, and what each proves": "27 of the 101 now in
  the core's scope" becomes "6 of the 91 now in the core's scope".
- `draft/README.md`, the coverage paragraph: "27 of the 101 now" becomes
  "6 of the 91 now".
- `draft/coverage.toml` header: 4.4.

Leave "27 draft-only sentences" in CLAUDE.md's "Cleared 2026-09-24"
paragraph alone: it is a different count.

### 4.7 The NOT-CHECKED list: `fixtures/validate.py` docstring and CLAUDE.md

Step 07 left these to this step (its plan, finding 12 and section 9). The
module docstring of `fixtures/validate.py` still states the write-side
rule as the three conjunctive legs with their open flags, the read-side
rule as an `fstat` recipe, single-instance operation as "an OS-level lock",
and the compose-time rule unscoped, with a MUST. CLAUDE.md calls that
docstring "the authoritative list", so it should not contradict the draft.
Only the docstring changes, by this script; the module's code does not
(A13).

```sh
python3 - <<'PYEOF'
p = 'fixtures/validate.py'
t = open(p).read()
old = '''  - write-side path discipline (v3.0.0, contract.md §2), the three
    conjunctive requirements: (a) full parent-chain resolution through
    pinned directory descriptors from the namespace root, (b) each
    directory component opened `O_NOFOLLOW|O_DIRECTORY` at the moment it is
    added to that pinned chain, and (c) the final `.tmp` component created
    `O_EXCL` and never followed, failing closed on `EEXIST`/`ELOOP` — a
    filesystem invariant no document validator can see, and one where all
    three legs must hold together (any one alone is a known-insufficient
    partial mitigation, per contract.md §2).
  - read-side open discipline (v3.0.0, contract.md §2): per-component
    no-symlink-follow opens, non-blocking opens, fstat-based regular-file
    verification on the open descriptor, and bounded reads/caps on every
    agent-influenced path — a filesystem invariant no document validator can
    see.
  - single writer, single drainer per namespace (v3.0.0, contract.md §2) — an
    operational/deployment invariant (e.g. an OS-level lock held for the
    process lifetime) no document validator can see.
  - compose-time header-boundary stripping (v3.0.0, contract.md §3): even
    where the schema's control-character patterns below are somehow
    bypassed upstream, the runtime MUST still reject or strip CR/LF/NUL
    before composing the outbound message — a runtime-side belt-and-braces
    obligation, not something this document-level gate re-checks.
'''
new = '''  - write-side path discipline (the draft's "Volume Layout", "Obligations"):
    every runtime write, rename, directory creation or archive move in a
    namespace reaches the object the runtime resolved from the namespace
    root, following no symbolic link at any path component, and every file
    it creates is new — a filesystem invariant no document validator can
    see. IMPLEMENTING.md section 2.1 describes one way to meet it.
  - read-side open discipline (the same section): no symbolic link followed
    at any path component, no blocking on a special file, only a regular
    file read, judged on the object opened, and bounded reads/caps on every
    agent-influenced path — a filesystem invariant no document validator can
    see (IMPLEMENTING.md sections 2.3 and 2.4).
  - single writer, single drainer per namespace (the same section) — an
    operational/deployment invariant no document validator can see
    (IMPLEMENTING.md section 4).
  - compose-time header protection (the draft's "Outbound: Submit Request"):
    even where the schema's control-character patterns below are bypassed
    upstream, the runtime rejects or strips CR/LF/NUL in each agent-authored
    string it composes into a header field, and places body_text after the
    header section it terminated — a runtime-side obligation, not something
    this document-level gate re-checks.
'''
assert t.count(old) == 1
open(p, 'w').write(t.replace(old, new))
PYEOF
```

In `CLAUDE.md`, "What a green gate does NOT prove", replace "the three
conjunctive legs of write-side path discipline;" with "write-side path
discipline;" (rewrap the paragraph if needed; nothing else in it changes).

### 4.8 `revision/ledger.md`

Append the 43 rows of section 5 to the table, after row 08-73, unchanged.

### 4.9 Keyword-free text cut, and where it still is

| Cut | Still stated in |
|---|---|
| "Checking the version first is what makes fail-closed implementable at all ..." (`sec-10-1`) | `sec-11-11` first paragraph |
| "This ordering rule is about inbound artifacts ... hence the asymmetry" (most of it) | `sec-10-1` second paragraph (the MAY/MUST and "an inbound refusal stays on the Connector's side") |
| "A version signal, not member rejection, is the boundary" paragraph | `sec-10-1`, "When the wire major changes" (the rule); `sec-11-11` (the cost) |
| The strictness rationale and the "additionalProperties: false is absent from ..." note in the open-direction bullet | `sec-11-11`; the schemas (Appendices B to D) |
| "Closure does real security work there: ... legible, per-request rejected Result" | `sec-10-1` Submit Request bullet (legible `rejected`, never a silent loss); `sec-11-11` (bars an outbound `content_ref`) |
| "The signed Peer Statement and Control Notice are closed because they are signed bytes ..." | The companion, `sec-peer-stmt` ("Unlike the Runtime-authored notices ...") |
| "Without this, a Runtime adding a new sender_standing or provenance value would silently lose every Notice ..." and "the enum constraint is absent from these two members" | `sec-11-11` (a new value silently selecting a default path); the schemas |
| "Changing the major for such a change would make every counterpart ... refuse all traffic, ... the failure the major exists to prevent" | `sec-10-1`, "When the wire major changes" (shortened) |
| "The rest of this table reflects what implementations emit today; ... tightening any of it to required would be a future major bump" (`sec-10-2`) | "The table below summarizes the schemas ..., which are normative"; `sec-10-1` (a change that breaks a fixture) |
| "Emission of contract_version on the artifacts that require it is mandatory. An implementation not yet emitting it has an implementation conformance gap ..." | `sec-10-2` first sentence (REQUIRED) |
| "That is what makes independent implementation practical: neither side needs the other ..." (`sec-10-3`) | `sec-10-3` first sentence ("no counterpart present"); `app-h` ("the fixtures are the other side") |
| "sec-7-1's drop rule is two independent conditions, not a closure over schema validation ... eleven of the twelve ..." | `sec-7-1` (the two checks, `ef19fea39334`); `app-h` (exactly one fixture is caught only by the post-check) |
| "Accepting the clean-Descriptor fixture ... a Connector that never dereferences content_ref satisfies it" | `sec-10-3` ("Accepting a Notice means relaying it, not fetching its bytes"); `sec-7-2` (`e2c7b22bb259`) |
| "since a same-uid Agent can change a mode it owns" (read-only check) | `sec-11-12`, now cited from the check; `IMPLEMENTING.md` 10.1 |
| `sec-11-2`'s three bullets, the audit-log `O_EXCL`/non-blocking/`fstat`/FIFO paragraph, and the read-side recipe | `sec-11-2` (the threats, kept in general terms); `sec-4-1` (the properties); `IMPLEMENTING.md` 2.1, 2.2, 2.3 |
| "The caps ... the too_large Result value presumes one" | `sec-11-2` keeps "not optional hardening"; `IMPLEMENTING.md` 2.4 (`too_large`) |
| `sec-11-3`: "never re-reading an Agent-writable path after a decision ..." and "an Agent-side obligation carrying a Runtime-side safety property, which the invariant forbids" | `sec-4-1` (ingest by copy); `sec-3-1` last paragraph; `sec-11-3` (short form) |
| `sec-11-4`: "The exclusion mechanism lives outside this protocol, and an implementation that does not provide one is not conformant, because behavior under violation is unspecified" | `sec-4-1` (`147b9121c88b`); `IMPLEMENTING.md` 4 |
| `sec-11-5`: "Structural isolation is what actually enforces this" | `sec-11-5` ("the mount, not the member, stops it"); `sec-3-3` |
| `sec-11-6`: the list of untrusted strings; "metadata about a file the Agent may never receive the bytes of" | `sec-7-1` ("Every sender-originated string ... is untrusted content"); `sec-11-6` (short form) |
| `sec-11-7`: "The profile is deliberately narrower than RFC 5322 for that reason" | `sec-5-1` ("deliberately narrower than [RFC5322]") |
| `sec-11-10`: "which is a deliberate property, not an ambiguity to be resolved by a new signal" | `sec-11-10` ("by design"); `app-i` |
| `sec-11-11` second and third paragraphs, and `sec-11-12` second paragraph | `sec-11-11` (merged) |
| `sec-11-14`'s fourteen-item list | `app-h`, "What a green run does not prove" (every item is there) |
| `sec-11-15`: "so a Runtime's out-of-band agreement with a Connector survives that Connector's repository being renamed" | `sec-4-1` ("Outbound extension space", `37c6951faa41`) |
| `app-h` fixture table | The filename prefixes (`app-h`); the fixtures on disk |
| `app-h` keyword subset; RE2, Rust `regex`, POSIX ERE; "strip the lookahead" | `IMPLEMENTING.md` 10.2 |

## 5. Proposed ledger

Rows keyed by the sentence ids of `draft/tools/normative.py` (12 hex
digits), as they stand on `rev-01` today (some were reworded by earlier
steps). "Duplicate" in the last column means the requirement is stated, with
its keyword, in the section named in the fifth column, and nothing moves to
the guide.

| Id | Section (anchor) | -00 sentence (start) | Outcome | New text, or where the property is stated | Mechanism now lives |
|---|---|---|---|---|---|
| 09-1 | `sec-10-1` | "A consumer that reads a higher major than it speaks MUST fail closed — refuse to process the artifact — and MUST NOT silently mis-parse it." (`6f905975cfe8`) | keep | Unchanged (now after the ordering sentence; classified `fixture`) | — |
| 09-2 | `sec-10-1` | "A consumer MUST implement the version check by reading contract_version before any schema validation, comparing majors as non-negative decimal integers." (`db837b04d5bf`) | keep | "A consumer MUST check it before any schema validation, comparing majors as non-negative decimal integers." (`981d3850511d`); "implement ... by reading" added nothing | — |
| 09-3 | `sec-10-1` | "It does not reach the outbound direction: a Runtime version-refusing a Submit Request MAY carry that refusal on the ordinary request-rejection path … and, per the conformance classes below, MUST do so for the version-absent request fixture." (`f28d9bc5a4ab`) | keep | "A Runtime that refuses a Submit Request by version MAY carry the refusal on the ordinary rejection path, a top-level rejected Result with reason_code "unsupported_contract_version" (), and MUST do so for a request that carries no contract_version." (`b4eed1d1ac42`). `invalid/request-version-absent.json` is such a request; the conformance classes never named it with a Result, so the MUST is now stated for the case the fixture stands for. Editor: plan 8.2 | — |
| 09-4 | `sec-10-1` | "That is still a distinct, legible outcome …: reason_code is exactly this protocol's mechanism …, and a consumer MUST already tolerate a reason_code it does not otherwise interpret." (`f6cbedb9ad19`) | demote | Duplicate: `sec-6-1` `abf2672974fd` ("a consumer MUST treat a code it does not recognize as opaque, never as an error") | — (duplicate) |
| 09-5 | `sec-10-1` | "A consumer MUST ignore members it does not recognize, at every level of the document, and MUST NOT reject, drop, or fail the artifact on their account." (`3c4216a3c86e`) | keep | Unchanged (the brief's Keep; classified `fixture`). The lead-in no longer names the Peer Notice: "Runtime-authored documents are open, the Binding Record excepted" covers it, and the companion states it (`7c2e44006304`) | — |
| 09-6 | `sec-10-1` | "Emitting an unknown member is still a producer non-conformance: a Runtime MUST NOT emit members this document does not define." (`436ef98bd322`) | keep | Unchanged | — |
| 09-7 | `sec-10-1` | "A Runtime MUST reject a request carrying unrecognized members." (`685a7be1d43a`) | demote | Duplicate: `sec-5` `3ce0fb822ea2` ("a Runtime MUST reject a request carrying a member the schema does not define"); `sec-10-1` keeps "The Submit Request is closed at every level" keyword-free, and the reason is in `sec-11-11` | — (duplicate) |
| 09-8 | `sec-10-1` | "A consumer MUST tolerate a value it does not recognize, treating it as opaque or as the member being absent, … without a new wire major." (`f85e8efed467`) | keep | Unchanged (the brief's Keep) | — |
| 09-9 | `sec-10-2` | "contract_version is REQUIRED on the Submit Request, the Deliver Notice, the Inbound Message and the Result." (`ef6332307067`) | keep | Unchanged | — |
| 09-10 | `sec-10-2` | "It is OPTIONAL on the Binding Record ()." (`bccfc4f93264`) | keep | Unchanged | — |
| 09-11 | `sec-10-2` (table) | "(the artifact itself is OPTIONAL — ); if present: contract_version, notice_id, body_text" (`71e1e29504dc`) | keep | Unchanged (classified `fixture`). The sentence before the table now says the schemas are normative and the table summarizes them | — |
| 09-12 | `sec-10-2` (table) | "(the file itself is OPTIONAL — ); if present: agent_id, address, provisioned_ts" (`e5c1d60f40fa`) | keep | As 09-11 | — |
| 09-13 | `sec-10-2` | "inbound/notices/processed/ is an OPTIONAL directory convention (), not a protocol artifact: it carries no schema, and no fixture exists or is needed for it." (`e93a0b375208`) | demote | Duplicate: `sec-4-1` `bc8f8ab528a9` ("inbound/notices/processed/ is an OPTIONAL archive …; nothing on either side may depend on it"); that it has no schema is plain from Appendices A to E | — (duplicate) |
| 09-14 | `sec-10-3` | "An implementation MAY claim both." (`d03d5231fffd`) | keep | Unchanged (classified `informative`) | — |
| 09-15 | `sec-10-3` | "MUST produce Deliver Notice documents valid against the deliver-notice schema () and Result documents … and MAY produce a Binding Record valid against the binding-record schema ()." (`d9dd5972956a`) | keep | Unchanged (classified `fixture`) | — |
| 09-16 | `sec-10-3` | "MUST consume Submit Request documents: it MUST accept every valid request-* fixture and MUST reject every invalid request-* fixture." (`05bab06db4ea`) | keep | Unchanged (classified `fixture`) | — |
| 09-17 | `sec-10-3` | "MUST demonstrate its producing side by confirming that its own emitted Notices, Results, and Inbound Messages satisfy the same schemas … — including the three fixtures carrying unrecognized members." (`6aee3e29744b`) | keep | Merged into "An implementation claiming either class MUST validate the documents it emits against their schemas, and MUST meet the obligations of Sections through that no document validator can observe, which lists." (`f31f9fcdce6a`). "Including the three fixtures carrying unrecognized members" asked nothing of a producer, which may not emit such members (`436ef98bd322`) | — |
| 09-18 | `sec-10-3` | "A Runtime MUST NOT itself emit unrecognized members, but its parser, exercised by those fixtures, is what a Connector conformance run depends on it never having to special-case." (`8744fcb46179`) | demote | Duplicate: `sec-10-1` `436ef98bd322`; the parser half asked nothing of a Runtime, which does not parse the documents those fixtures are | — (duplicate) |
| 09-19 | `sec-10-3` | "It MUST also confirm that any Binding Record it writes satisfies the valid identity-* shape." (`d2ed3dfa8978`) | keep | Merged into `f31f9fcdce6a` | — |
| 09-20 | `sec-10-3` | "MUST uphold the filesystem and policy obligations of Sections through that no document validator can observe. … chief among them." (`98b723a602db`) | keep | Merged into `f31f9fcdce6a`; the examples are cut (Appendix G lists the obligations). The range is now Sections 4 to 9, for both classes, so that the Binding Record obligations of `sec-9-1` stay in the claim when 09-24 leaves. Editor: plan 8.3 | — |
| 09-21 | `sec-10-3` | "MUST produce Submit Request documents valid against the submit-request schema (), and MUST NOT emit an outbound content_ref ()." (`9cb9945556a1`) | keep | "MUST produce Submit Request documents valid against the submit-request schema ()." (`dd44923cea45`); a valid request cannot carry `content_ref`, because the schema is closed at every level (`invalid/request-attachment-content-ref.json`) | — |
| 09-22 | `sec-10-3` | "MUST consume Deliver Notice, Inbound Message, and Result documents: it MUST accept every valid notice-*, message-*, and result-* fixture — … — and MUST reject, meaning drop rather than surface, every invalid notice-* fixture except the version-refusal one, which it MUST instead refuse via the distinct version-refusal path (): never folded into the drop path, and never surfaced to the Agent either." (`48fdec845fb9`) | keep | "MUST accept every valid notice-*, message-*, and result-* fixture, including those carrying unrecognized members or unrecognized advisory values, and MUST drop every invalid notice-* fixture under the rule of , except invalid/notice-version-1.json, which it MUST refuse by version instead ()." (`0c898320edc6`). "Drop" is `sec-7-1`'s (not surfaced); a refused document is not processed (`6f905975cfe8`), and `sec-10-1` keeps the refusal distinct from the drop path | — |
| 09-23 | `sec-10-3` | "MUST return "not resolved" for a body whose Inbound Message is absent, and MUST NOT attempt any fallback fetch ()." (`b9b51804f8b4`) | demote | Duplicate: `sec-7-3` `887ea296051e` ("MUST resolve a notice identifier to a body from this artifact only, and MUST NOT fetch the body from the provider"); "a read returns "not resolved"" stays in `sec-7-3`, keyword-free as it already was there | — (duplicate) |
| 09-24 | `sec-10-3` | "MUST tolerate a Binding Record that is absent, and MUST NOT crash or otherwise misbehave on one that is hostile or malformed ()." (`bee2b3ffb909`) | demote | Duplicate: `sec-9-1` `ccdda575029e` and `6244989acdd0`; in the claim through `f31f9fcdce6a` (Sections 4 to 9) | — (duplicate) |
| 09-25 | `sec-10-3` | "MUST NOT require write access anywhere under inbound/, demonstrated by the operational check below rather than by a fixture ()." (`4fb9ae48a08a`) | demote | Duplicate: `sec-4-1` `bc8f8ab528a9`; the prescribed check stays in `sec-10-3`, and a claim without it "is not conformance" | — (duplicate); making a read-only tree: `IMPLEMENTING.md` section 10.1 |
| 09-26 | `sec-10-3` | "MUST demonstrate its producing side by confirming that its own emitted requests satisfy the same schema …, and MUST uphold the write-ordering, atomicity, and read-discipline obligations of , which the fixtures cannot check." (`36b8f36a7885`) | keep | Merged into `f31f9fcdce6a` | — |
| 09-27 | `sec-11-1` | "An identifier drawn from a file's contents MUST NOT name a write path ()." (`84125c83cb43`) | demote | Duplicate: `sec-4-1` `42b1da6c7f8b`; `sec-11-1` keeps the threat | — (duplicate) |
| 09-28 | `sec-11-3` | "With it, that Connector obligation is pure well-formedness: a Runtime MAY treat an observed post-publish change as malformed, but nothing depends on the Connector honoring it." (`44aec8f35484`) | demote | Duplicate: `sec-4-2` `400f609245e8`; the well-formedness argument is in `sec-3-1` and, short, in `sec-11-3` | — (duplicate) |
| 09-29 | `sec-11-5` | "A compromised Agent can write any agent_id it likes into a request; the member exists only as a cross-check, and a Runtime MUST reject a mismatch rather than believe it." (`914fe43097d0`) | demote | Duplicate: `sec-4-1` `1984d7dfd72d` | — (duplicate) |
| 09-30 | `sec-11-6` | "It MUST NOT be used for a trust decision or shown to a human or an Agent as verified identity." (`33c1d30abcd8`) | demote | Duplicate: `sec-7-1` `30244afa984b`; the example stays in `sec-11-6` | — (duplicate) |
| 09-31 | `sec-11-7` | "Two obligations make the boundary mechanical rather than best-effort: the Runtime MUST evaluate policy over exactly the recipient set it will transmit to, and it MUST NOT transmit to any address not present in those members." (`b74967a3e03f`) | demote | Duplicate: `sec-5-1` `e9ec434f3f0d`; `sec-11-7` keeps why each half matters | — (duplicate) |
| 09-32 | `sec-11-7` | "The schema patterns are the first line of defense, but a Runtime MUST also reject or strip those characters at composition time, because a document can reach composition by a path where schema validation was bypassed upstream." (`f59dbd8f7782`) | demote | Duplicate: `sec-5-1` `09738eef8e5d` (scoped to header fields since step 08); `sec-11-7` keeps the scoped threat sentence, the bypass reason and the overlooked header fields | — (duplicate); `IMPLEMENTING.md` section 8 |
| 09-33 | `sec-11-8` | "A Runtime MUST NOT treat a digest match as evidence about the content's safety, and MUST apply its own policy — sniffing the bytes, applying type and size rules — to the staged copy regardless." (`387752d33fd2`) | keep | Unchanged; stated only here, which the `sec-11` opening now says. Editor: plan 8.4 | — |
| 09-34 | `sec-11-10` | "A Runtime MUST NOT place non-clean bytes in an Agent's Namespace; content_ref is the grant, and it exists only where bytes were published." (`4f2ae0265403`) | demote | Duplicate: `sec-4-1` `3f9ea9bb8815` | — (duplicate) |
| 09-35 | `sec-11-11` | "A Runtime therefore MUST keep rejecting unrecognized members inbound from an Agent, and its rejection is legible — a rejected Result — rather than silent." (`4cdf6bba9d87`) | demote | Duplicate: `sec-5` `3ce0fb822ea2`; `sec-11-11` keeps the reason | — (duplicate) |
| 09-36 | `sec-11-12` | "Correspondingly, a Connector MUST NOT require write access under inbound/, and consumption tracking is Connector-private state kept elsewhere ()." (`8f413ff36f57`) | demote | Duplicate: `sec-4-1` `bc8f8ab528a9` | — (duplicate) |
| 09-37 | `sec-11-13` | "No signal in this protocol tells a Runtime that a Connector has read one, so Runtime-side retention SHOULD be age-based and generous." (`c69e97ae6c26`) | demote | Duplicate: `sec-4-2` `2ddec27c764a` | — (duplicate) |
| 09-38 | `sec-11-13` | "A Connector exercising its deletion rights in processed/ or results/ removes state from which a simple implementation derives the next req_id, and MUST NOT thereby reuse a req_id ()." (`3169c3737445`) | demote | Duplicate: `sec-4-2` `58fbe7b929f3` and `sec-5-1` `cb720990a0c6`; `sec-11-13` keeps a keyword-free pointer ("the non-reuse of req_id survives deletion"), so step 08's changes entry stays true | — (duplicate); `IMPLEMENTING.md` section 5.1 |
| 09-39 | `sec-11-13` | "Symmetrically, a Runtime MUST NOT treat processed/ as durable state — for deduplication, for instance — because the Connector may delete there." (`4d9470ef070c`) | demote | Duplicate: `sec-4-2` `c2282e23cebd` | — (duplicate) |
| 09-40 | `sec-11-15` | "An outcome is a statement by the receiving side about what it did with a Notice; a party MUST NOT treat an outcome as proof of delivery or of non-delivery, and the Runtime's own delivery record is authoritative over it." (`481dea73f888`) | demote | Duplicate: `sec-4-1` `7dc2767b2a51`; `sec-11-15` keeps "the Runtime's own delivery record is authoritative over it", which the companion cites | — (duplicate) |
| 09-41 | `sec-11-15` | "A Runtime that reads outcomes may let them change what a sender is told or what an operator sees; it MUST NOT let them change what its own record says happened." (`4d3b08b9491e`) | keep | Unchanged; stated only here. Editor: plan 8.4 | — |
| 09-42 | `sec-11-16` | "A Runtime MUST NOT hand mail addressed to such a name to a mail system outside the deployment, …" (`a29a62f8a8ee`) | keep | Unchanged | — |
| 09-43 | `sec-11-16` | "A deployment's own mail system that is authoritative for such a name may carry it, and then MUST NOT relay it onward." (`e5e56ee6d643`) | keep | Unchanged | — |

Totals: 23 `keep` (15 unchanged, 8 reworded or merged into 5 new
sentences), 20 `demote` (all duplicates), 0 `restate`, 0 `move`, 0 `add`.

Rows where the plan is least sure, for the editor:

- **09-3** (version-refused request): see 8.2.
- **09-20** (the range of the merged sentence): see 8.3.
- **09-33, 09-41** (requirements stated only in Security Considerations):
  see 8.4.
- **09-23** ("not resolved"): the Connector's answer to its own Agent is
  not on the wire, so the keyword-free sentence in `sec-7-3` is enough by
  the interop test; the verifier should confirm that `887ea296051e` carries
  everything a counterpart relies on.

## 6. Acceptance

| # | Criterion | Check |
|---|---|---|
| A1 (brief, as step 07) | A ledger row for every normative sentence in the sections | The script in section 7, step 6, prints `rows: 43`, `ids at base: 43 , without a row: 0`, `removed without a row: []`, `added without a row: []` |
| A2 (brief, as step 07) | For every `demote`, the property is still stated in the draft (and any mechanism is in `IMPLEMENTING.md`) | Every `demote` row is a duplicate; section 7, step 7 prints each kept sentence it names with its section, none `MISSING`. The `sec-11-2` mechanism is in `IMPLEMENTING.md` 2.1 to 2.3 (unchanged since step 07: `git diff rev-01 -- IMPLEMENTING.md` touches only 10.1 and 10.2) |
| A3 (brief, as step 07) | Each section at most half its -00 length | `secwords` (section 7, step 2): -00 gives 2656 and 3674; `dist/draft-rapp-ammp-01.txt` gives at most 1328 for `sec-10` (expected 1157) and at most 1837 for `sec-11` (expected 1714) |
| A4 (brief) | The conformance suite appendix is cut to what a conformance claim needs | By reading: `app-h` keeps the suite and roster sentence, running it, the prefix map, the dialect and two post-checks, the both-checks sentence, the anchoring note and its cost, and what a green run does and does not prove; the fixture table, the keyword subset and the per-engine advice are gone. `secwords` from `Appendix G.  Conformance Suite` to `Appendix H.` is at most 909 (half of -00's 1819; expected 562) |
| A5 (brief, Keep) | `3c4216a3c86e` and `f85e8efed467` stay normative in "Versioning" | Section 7, step 7 prints both with `sec-10-1` |
| A6 (brief, Header-field scope) | `app-h`'s compose-time item matches `sec-5-1` | `awk '/<section anchor="app-h">/,/<section anchor="app-i">/' draft/draft-amap.xml \| grep -c 'composed into a header'` is 1, and the same range has no `before composing the outbound message` |
| A7 | The gate passes with nothing loosened | `python3 fixtures/validate.py && make -C draft` exits 0 with the two fixture lines unchanged; core `check_coverage (draft/draft-amap.xml): 91 normative sentences in scope: 24 fixture, 3 informative, 58 operational, 6 unclassified`; companion line unchanged (`160 ... 0 unclassified`); both `check_render: OK`, the companion's with "section numbers for the core match it" |
| A8 | No unclassified entry added | `git diff rev-01 -- draft/coverage.toml \| grep -c '^+class = "unclassified"'` is 0 and `... \| grep -c '^+baseline'` is 0 |
| A9 | `IMPLEMENTING.md` stays non-normative and its citations resolve | `grep -nwE 'MUST\|SHOULD\|SHALL\|REQUIRED\|RECOMMENDED\|MAY\|OPTIONAL\|NOT' IMPLEMENTING.md` prints nothing; the Serves check (section 7, step 8) prints `21 Serves lines, 33 names, 0 missing []`; the heading diff against `rev-01` is empty; `grep -c 'Nothing here yet' IMPLEMENTING.md` is 6 |
| A10 | `dist/` is generated | After `make -C draft`, `git status --short` shows no unexpected change; `cmp draft/draft-amap.xml dist/draft-rapp-ammp-01.xml` succeeds; `make -C draft reproducible` reports identical for both drafts |
| A11 | The companion is untouched and its citations hold | `git diff rev-01 -- draft/peer dist/draft-rapp-ammp-peer-00.txt dist/draft-rapp-ammp-peer-00.xml` is empty; `grep -c '<section' draft/draft-amap.xml` is 68; by reading, each companion citation in finding 5 still finds its content |
| A12 | No mechanism left in the rewritten sections | `awk '/<section anchor="sec-10">/{p=1} /<section anchor="sec-12">/{p=0} p' draft/draft-amap.xml \| grep -c 'O_NOFOLLOW\|O_EXCL\|fstat\|openat\|O_NONBLOCK\|flock\|OS-level lock'` is 0, and the same grep plus `RE2` over `app-h` is 0 |
| A13 | `fixtures/validate.py`: docstring only | The script in section 7, step 9 prints `code unchanged: True`; `grep -c 'conjunctive' fixtures/validate.py` is 0; the fixture gate's two lines are unchanged |
| A14 | The changes entry is there, with no keyword | `awk '/<section anchor="app-history"/,/<\/section>/' draft/draft-amap.xml \| grep -c 'say each'` is 1; `normdiff` lists nothing in `app-history` |
| A15 | normdiff matches the ledger | `python3 draft/tools/normdiff.py rev-01` reports for the core `3 added, 26 removed, 2 changed` (pairing is heuristic; added + changed = 5 and removed + changed = 28 is what must hold), all in `sec-10-*` and `sec-11-*`; for the companion, no change |
| A16 | Counts in documents follow the gate | `grep -c '6 of the 91' WORKFLOWS.md draft/README.md` gives 1 for each; `grep -c '6 remain\|6-sentence' CLAUDE.md` is 2; no line in those files gives 27 as the current unclassified count (`grep -n '27 of the\|27 remain\|27-sentence'` prints nothing); `grep -c 'three conjunctive' CLAUDE.md` is 0 |
| A17 | Nothing cites these sections for something they no longer say | By reading: every xref from outside into `sec-10*`, `sec-11*` and `app-h` (`grep -n 'target="sec-1[01]\(-[0-9]*\)\?"\|target="app-h"' draft/draft-amap.xml`) names content the new text states (finding 7) |
| A18 | Names other files cite are unchanged | Each of "Versioning and Conformance", "Versioning", "Required versus optional", "Conformance", "Security Considerations", "Symlinks, descriptors, and open discipline", "Time-of-check to time-of-use, and ingest by copy", "Concurrency", "Recipient policy and header injection", "Inbound integrity and the writability of the inbound tree", "Retention, deletion, and lost verdicts" and "Conformance Suite" occurs in `draft/draft-amap.xml` |
| A19 | Writing rules and posture | `check_render` passes (no host path or identifier); no reviewer or other product named; `git diff rev-01 -- IMPLEMENTING.md CLAUDE.md fixtures/validate.py \| grep -nE '^\+.*(/home/\|Users/\|@gmail\.com)'` prints nothing; no lowercase "must" or "should" added to `sec-10`, `sec-11` or `app-h` (`git diff rev-01 -- draft/draft-amap.xml \| grep -nE '^\+.*\b(must\|should)\b'` prints nothing) |
| A20 | Scope | `git diff rev-01 --stat` lists only `draft/draft-amap.xml`, `dist/draft-rapp-ammp-01.xml`, `dist/draft-rapp-ammp-01.txt`, `draft/coverage.toml`, `IMPLEMENTING.md`, `CLAUDE.md`, `WORKFLOWS.md`, `draft/README.md`, `fixtures/validate.py`, `revision/ledger.md`, this plan, and the orchestrator's `revision/PLAN.md` and `revision/COUNT.jsonl` |
| A21 | Word count reported | `wc -w dist/draft-rapp-ammp-01.txt dist/draft-rapp-ammp-peer-00.txt` gives 19115 (was 22530) and 19171 |

## 7. Verification

```sh
cd <repository root>
git diff rev-01 --stat                                       # A20

# 1. the gate (A7, A10)
python3 fixtures/validate.py
make -C draft
make -C draft reproducible
git status --short
cmp draft/draft-amap.xml dist/draft-rapp-ammp-01.xml

# 2. length (A3, A4, A21)
secwords() {
  T=$1
  a=$(grep -n "^$2" "$T" | head -1 | cut -d: -f1)
  b=$(grep -n "^$3" "$T" | head -1 | cut -d: -f1)
  awk -v a="$a" -v b="$b" 'NR>=a && NR<b' "$T" \
   | grep -v '^Rapp & Adams .*\[Page [0-9]*\]$' | grep -v '^Internet-Draft  ' \
   | grep -v '^ *+[=+-]*+ *$' | tr '|' ' ' | wc -w
}
git show main:dist/draft-rapp-ammp-00.txt > <scratch>/ammp-00.txt
O=<scratch>/ammp-00.txt; N=dist/draft-rapp-ammp-01.txt
secwords $O '13\.  Versioning and Conformance' '14\.  Security Considerations'   # 2656
secwords $N '10\.  Versioning and Conformance' '11\.  Security Considerations'   # <= 1328 (1157)
secwords $O '14\.  Security Considerations' '15\.  IANA Considerations'          # 3674
secwords $N '11\.  Security Considerations' '12\.  IANA Considerations'          # <= 1837 (1714)
secwords $O 'Appendix J\.  Conformance Suite' 'Appendix K\.'                    # 1819
secwords $N 'Appendix G\.  Conformance Suite' 'Appendix H\.'                    # <= 909 (562)
wc -w dist/draft-rapp-ammp-01.txt dist/draft-rapp-ammp-peer-00.txt              # 19115, 19171

# 3. normative diff (A14, A15)
python3 draft/tools/normdiff.py rev-01

# 4. companion and structure (A11)
git diff rev-01 -- draft/peer dist/draft-rapp-ammp-peer-00.txt dist/draft-rapp-ammp-peer-00.xml
grep -c '<section' draft/draft-amap.xml                      # 68

# 5. coverage (A8)
git diff rev-01 -- draft/coverage.toml | grep -c '^+class = "unclassified"'   # 0
git diff rev-01 -- draft/coverage.toml | grep -c '^+baseline'                 # 0

# 6. ledger completeness (A1)
python3 - <<'PYEOF'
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
rows = [l for l in open('revision/ledger.md') if l.startswith('| 09-')]
ids = set(re.findall(r'`([0-9a-f]{12})`', ''.join(rows)))
s = [normative.sentence_id(x) for a, x in o if a.startswith('sec-10') or a.startswith('sec-11')]
print('rows:', len(rows))
print('ids at base:', len(s), ', without a row:', len([i for i in s if i not in ids]))
print('removed without a row:', sorted((oi - ni) - ids))
print('added without a row:', sorted((ni - oi) - ids))
print(Counter(r.split('|')[4].strip() for r in rows))
PYEOF

# 7. the sentences demote rows point to, and the Keep sentences, still exist (A2, A5)
python3 - <<'PYEOF'
import sys
sys.path.insert(0, 'draft/tools')
import normative
ids = {normative.sentence_id(s): a for a, s in normative.extract(open('draft/draft-amap.xml').read())}
for i in ['3c4216a3c86e', 'f85e8efed467', '436ef98bd322', 'abf2672974fd', '3ce0fb822ea2',
          'bc8f8ab528a9', '887ea296051e', 'ccdda575029e', '6244989acdd0', '42b1da6c7f8b',
          '400f609245e8', '1984d7dfd72d', '30244afa984b', 'e9ec434f3f0d', '09738eef8e5d',
          '3f9ea9bb8815', '2ddec27c764a', '58fbe7b929f3', 'cb720990a0c6', 'c2282e23cebd',
          '7dc2767b2a51', 'f31f9fcdce6a']:
    print(i, ids.get(i, 'MISSING'))
PYEOF

# 8. the guide (A9)
grep -nwE 'MUST|SHOULD|SHALL|REQUIRED|RECOMMENDED|MAY|OPTIONAL|NOT' IMPLEMENTING.md   # nothing
grep -c 'Nothing here yet' IMPLEMENTING.md                                            # 6
diff <(git show rev-01:IMPLEMENTING.md | grep -E '^#{1,3} ') <(grep -E '^#{1,3} ' IMPLEMENTING.md)   # empty
python3 - <<'PYEOF'
import re, html
x = open('draft/draft-amap.xml').read()
t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x)))
g = open('IMPLEMENTING.md').read()
paras = [re.sub(r'\s+', ' ', p) for p in g.split('\n\n') if p.startswith('*Serves:*')]
names = sorted({n for p in paras for n in re.findall(r'"([^"]+)"', p)})
bad = [n for n in names if n not in t]
print(len(paras), 'Serves lines,', len(names), 'names,', len(bad), 'missing', bad)
PYEOF
# expected: 21 Serves lines, 33 names, 0 missing []

# 9. validate.py: docstring only (A13)
python3 - <<'PYEOF'
import ast, subprocess
def strip(src):
    m = ast.parse(src)
    if m.body and isinstance(m.body[0], ast.Expr) and isinstance(m.body[0].value, ast.Constant):
        m.body = m.body[1:]
    return ast.dump(m)
old = subprocess.run(['git', 'show', 'rev-01:fixtures/validate.py'], capture_output=True, text=True, check=True).stdout
print('code unchanged:', strip(old) == strip(open('fixtures/validate.py').read()))
PYEOF
grep -c 'conjunctive' fixtures/validate.py                                          # 0

# 10. mechanism, header scope, names (A6, A12, A18)
awk '/<section anchor="sec-10">/{p=1} /<section anchor="sec-12">/{p=0} p' draft/draft-amap.xml \
  | grep -c 'O_NOFOLLOW\|O_EXCL\|fstat\|openat\|O_NONBLOCK\|flock\|OS-level lock'     # 0
awk '/<section anchor="app-h">/,/<section anchor="app-i">/' draft/draft-amap.xml \
  | grep -c 'O_NOFOLLOW\|O_EXCL\|fstat\|RE2'                                         # 0
awk '/<section anchor="app-h">/,/<section anchor="app-i">/' draft/draft-amap.xml | grep -c 'composed into a header'   # 1
for n in 'Versioning and Conformance' 'Required versus optional' 'Symlinks, descriptors, and open discipline' \
  'Time-of-check to time-of-use, and ingest by copy' 'Recipient policy and header injection' \
  'Inbound integrity and the writability of the inbound tree' 'Retention, deletion, and lost verdicts' \
  'Conformance Suite'; do printf '%s: ' "$n"; grep -cF "$n" draft/draft-amap.xml; done

# 11. changes entry and counts (A14, A16, A19)
awk '/<section anchor="app-history"/,/<\/section>/' draft/draft-amap.xml | grep -c 'say each'   # 1
grep -n '27 of the\|27 remain\|27-sentence\|three conjunctive' CLAUDE.md WORKFLOWS.md draft/README.md   # nothing
grep -n '6 of the 91\|6 remain\|6-sentence' CLAUDE.md WORKFLOWS.md draft/README.md
git diff rev-01 -- draft/draft-amap.xml | grep -nE '^\+.*\b(must|should)\b'          # nothing

# 12. read the rendering (A4, A17)
sed -n '/^10\.  Versioning and Conformance/,/^12\.  IANA Considerations/p' dist/draft-rapp-ammp-01.txt
sed -n '/^Appendix G\.  Conformance Suite/,/^Appendix H\./p' dist/draft-rapp-ammp-01.txt
grep -n 'target="sec-1[01]\(-[0-9]*\)\?"\|target="app-h"' draft/draft-amap.xml
```

The verifier should also, by reading:

- Put the DESIGN section 3 question to every `demote` row: would an
  implementation built without the old sentence, and with the new text,
  the earlier sections and the schemas, fail to interoperate or be unsafe
  against the other side? For each duplicate, check that the kept sentence
  really says what the removed one did (step 7 prints where it is).
- Read the merged conformance sentence (`f31f9fcdce6a`) against the four
  bullets it replaces, and the new Connector consume bullet
  (`0c898320edc6`) against `sec-7-1`'s drop rule and `sec-10-1`'s refusal.
- Read each `sec-11` subsection against the section it now points to, and
  confirm none contradicts it; in particular `sec-11-7` against `sec-5-1`'s
  header-field scope, and `sec-11-13` against `sec-4-2`.
- Read the companion's citations of `sec-10`, `sec-10-1`, `sec-10-2`,
  `sec-11-15` and `app-h` (finding 5) against the new text.

## 8. Deviations

### 8.1 The `sec-10-2` table stays

The brief: Versioning and Conformance "states the version rule and the
conformance classes without restating obligations from earlier sections".
The table restates the schemas' required and optional members. After step
08, Sections 5 to 9 no longer list them, so the table repeats Appendices A
to E rather than earlier sections. Two reasons to keep it in this step:

- The companion extends it: "This document's artifacts, as rows of the
  table in [AMMP] Section 10.2", followed by its own table, whose cells
  carry four moved normative sentences (ledger rows 02-2, 02-3, 03-3,
  03-4). Cutting the core's table would leave that sentence pointing at
  nothing, and the companion is outside this step.
- WORKFLOWS records that a table row was once lost because it carries no
  keyword. Saying above the table that the schemas are normative and the
  table summarizes them removes the risk that the two disagree with
  nothing to settle it.

The alternative is to cut the table (about 150 words) and the two OPTIONAL
table sentences (`71e1e29504dc`, `e5c1d60f40fa`, both duplicates of
`d9dd5972956a` and `6244989acdd0`), and to change the companion's lead-in
to list its artifacts on their own. That fits step 10, which edits both
drafts.

### 8.2 The version-refused Submit Request (row 09-3)

The -00 says: a Runtime "MAY carry that refusal on the ordinary
request-rejection path ... and, per the conformance classes below, MUST do
so for the version-absent request fixture". The conformance classes said
only that a Runtime rejects every invalid `request-*` fixture, not that it
answers with a `rejected` Result or a `reason_code`. The plan keeps the MAY
and the MUST, and states the MUST for what the fixture stands for, "a
request that carries no `contract_version`". `sec-6-1` already says the
Runtime writes exactly one Result for each request it consumes.

Alternatives: keep the reference to "the version-absent request fixture"
(`invalid/request-version-absent.json`), at the cost of a requirement that
names a test file; or make the MUST general ("MUST answer a Submit Request
it refuses by version with a top-level `rejected` Result"), which is
stronger than the -00 for a lower or higher major and is a Stage 2 question.

### 8.3 One conformance sentence for both classes (rows 09-17, 09-19, 09-20, 09-26)

The -00 had, for the Runtime, "demonstrate its producing side", "confirm
any Binding Record", and "uphold the filesystem and policy obligations of
Sections 4 through 8"; for the Connector, "demonstrate its producing side"
and "uphold the write-ordering, atomicity, and read-discipline obligations
of Section 4.1". The plan says once, for either class: validate what you
emit, and meet the obligations of Sections 4 to 9 that no validator can
observe. Two things widen:

- **Sections 4 to 9 rather than 4 to 8**, because the Connector bullet on a
  hostile Binding Record (09-24) is a duplicate of `sec-9-1`, and without
  Section 9 in the range a claim would no longer cover it.
- **The Connector** is now held, by the claim, to every non-observable
  obligation in those sections (the presentation obligations of
  `sec-7-1`, for example), not only to Volume Layout's. Each is already a
  requirement of the document on the Connector; the -00's `app-h` already
  listed the Section 7 and 8 obligations as outside the fixture gate.

No sentence of Sections 4 to 9 is added or changed. The alternative is two
sentences, one per class, with the -00 ranges.

### 8.4 Requirements stated only in Security Considerations (rows 09-33, 09-41)

`sec-11-16` was already the one exception the -00 named. Two more MUSTs
appear nowhere else:

- `sec-11-8`: a Runtime MUST NOT treat an outbound digest match as evidence
  about safety, and MUST apply its own policy to the staged copy;
- `sec-11-15`: a Runtime that reads outcomes MUST NOT let them change what
  its own record says happened. `sec-4-1`'s `7dc2767b2a51` says the record
  is "authoritative over" an outcome, which comes close, but not that an
  outcome may never rewrite it.

The plan keeps both where they are and has the opening of `sec-11` name
the three subsections that carry a requirement of their own. Moving them to
`sec-5-1` and `sec-4-1` would put them in coverage scope and lengthen two
sections step 08 and step 07 measured to the word; demoting 09-41 as a
duplicate of `7dc2767b2a51` is the other alternative.

### 8.5 Edits outside the draft's sections 10 and 11

- `app-h`: the brief's.
- `fixtures/validate.py`'s docstring and CLAUDE.md's paraphrase (4.7): step
  07 handed both to this step. The code does not change (A13). Other
  comments in `validate.py` and `fixtures/peer-signed/` that cite
  `spec/contract.md` stay; CLAUDE.md lists them as known-open.
- `IMPLEMENTING.md` 10.1 and 10.2: the guide's reserved homes for this
  step's mechanism.
- Counts in CLAUDE.md, WORKFLOWS.md, `draft/README.md` and the
  `coverage.toml` header: the "Documentation moves with the text"
  convention.

### 8.6 Seven unchanged baseline sentences are classified

As in step 08 (its 8.5): the brief does not ask for it, but the step reads
every sentence in these sections, and working the baseline down is real
progress. The alternative leaves them `unclassified`, and the count is 13,
not 6; 4.6's numbers change to match.

### 8.7 Not added: coverage of a conformance claim

`fixtures/validate.py`'s docstring says a green run does not prove that a
producer submitted every document class it emits ("name the document
classes you emit, and show that one of each reached the validator"). That
is something a conformance claim needs, and the draft does not say it.
Adding it would be new content, so the plan leaves it out; the editor may
want one sentence in `app-h` in step 10.

## 9. Out of scope

- The companion, including its `sec-10-2` table rows and its `app-h`
  fixture table (8.1).
- `sec-12` and the references (step 10, #30), and an informative reference
  to `IMPLEMENTING.md` (step 10).
- `draft/fixtures.toml` pins text (finding 7: still true).
- `schemas/`, the fixture files, and the schema description of `req_id`
  (step 11).
- The 6 unclassified baseline sentences in `sec-4-1` and `sec-4-2`.
- `IMPLEMENTING.md` sections 6, 9.2 and 9.3.
- The site (`site/`), which describes the posted -00.
- Consolidating the changes entries (step 10).
