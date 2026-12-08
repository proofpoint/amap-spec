# Step 02: Move the peer-origin profile to the companion (plan)

The step can be planned as briefed. Nothing here changes a decision in
`revision/DESIGN.md` section 2. The operator should know about four things,
covered under **Deviations** (8.1 to 8.5) and **Findings** 12 and 13:

- Two mixed sentences in Versioning stay in the core until step 03 (8.1).
- Three checks are added to the gate. Each one strengthens it (8.2 to 8.4).
- The companion's Security Considerations is put in coverage scope, and its
  IANA section is not (8.5). The core's own Security Considerations, with 18
  normative sentences, has always been out of scope. That gap is older than this
  step and is left alone here (Finding 12).
- The peer schemas' descriptions still cite these sections as `AMMP, section
  "..."`. This step does not touch schemas. The mismatch is recorded as
  known-open (Finding 13).

## 1. Outcome

The companion `draft/peer/draft-ammp-peer.xml` (`draft-rapp-ammp-peer-00`) now
holds, verbatim, everything specific to the peer-origin profile:

- the section "The Peer-Origin Profile (Optional)" (`sec-peer` and its 17
  subsections);
- the appendix "Peer-Origin Profile Schemas" (`app-f`);
- the peer subsection of Security Considerations;
- the IANA registration of `AMAP-Peer-Statement` and `AMAP-Peer-Control`;
- the peer rows of the required-versus-optional table and the peer-origin
  conformance sub-classes;
- the peer golden example, and the peer parts of the Conformance Suite (its 48
  fixture rows, the signed cases, and the peer operational obligations);
- the four peer-only terms.

The only text that is not verbatim is short glue with no RFC 2119 keyword.
Cross-references are re-pointed so that they mean what they meant before.

The core keeps the tree rules and `outbound/ext/<name>/` in Volume Layout. Its
existing sentence "a profile, such as the peer-origin profile ..., MAY define
others" now cites the companion informatively. The core has no `sec-peer*`
anchor and no reference to anything that moved.

The coverage entries and `fixtures.toml` entries move with their sentences and
blocks. Each draft cites exactly the references it uses. `make -C draft` gates
both drafts. Three checks are new: each draft's fixture roster is counted by
prefix; the companion's section numbers for the core are checked against the
core; and the companion's coverage file may not carry a baseline.

## 2. Findings

All commands were run from the repository root on `step-02-move-peer-profile`.
That branch equals `rev-01` (both at the step-01 merge), and the tree is clean.

1. **Baseline.** `check_coverage.py` reports 295 in scope for the core (69
   fixture, 6 informative, 107 operational, 113 unclassified) and 0 for the
   companion. `wc -w dist/*.txt` gives 47718 for the core and 1027 for the
   companion. xml2rfc 3.34.1 gives each draft exactly two warnings,
   `consensus="true"` and the document date. Both are expected (step 01, 8.2).
2. **What moves, by normative sentence** (`normative.extract`, as the gate
   reads it). `sec-peer*` holds 126 sentence instances with 124 distinct ids:
   `4a0522194695` is the table cell "SHOULD", which appears three times in
   `sec-peer-outcomes`. Outside `sec-peer*` there are:
   - `sec-10-2`: two table-row sentences, `d96fd6ce61e0` (peer-notice row, "...
     `in_reply_to` is REQUIRED on a reply") and `c2d64bfbdd73` (peer-control
     row, "`policy_code` (REQUIRED with cause `policy`)");
   - `sec-10-3`: the seven sub-class bullets `698bcd993c91`, `65f0fe37761a`,
     `3d6100731ce6`, `1e366d94a5cf`, `4591b7b29b22`, `e4d9511f1ed2` and
     `7c2e44006304`;
   - `app-h` (outside coverage scope): `bfeab25f5f62`, `dcda60002507` and
     `709e787f64dc`, in the signed-cases paragraph and its list.

   `sec-11-17`, `sec-iana-headers`, `app-f` and `fx-peer-kind-deliver` hold
   **no** normative sentence. In total 136 distinct ids leave the core; 133 of
   them are in coverage scope.
3. **Coverage, and the step-01 verifier's note 2.** None of the 133 in-scope
   moved sentences is a baseline entry. They are 59 fixture, 5 informative and
   69 operational, and each has a note or fixtures (Python over
   `draft/coverage.toml`). Every `sec-peer*` entry was classified when the
   profile entered the draft. So the honest representation needs no baseline
   in the companion. Its entries move with the same id and the same class,
   fixtures, note and text. After the move:
   - core: 162 in scope (10 fixture, 1 informative, 38 operational, 113
     unclassified);
   - companion: 133 (59 fixture, 5 informative, 69 operational, 0
     unclassified).

   The comment "no baseline" in `draft/peer/coverage.toml` becomes a rule in
   `check_coverage.py` (8.4).
4. **Coverage scope, and the step-01 verifier's note 1.**
   `normative.in_coverage_scope()` puts in scope `sec-3`..`sec-10`,
   `sec-directory`, `sec-roster` and every anchor starting `sec-peer`. A
   sentence belongs to its **innermost** section anchor
   (`normative.extract`), so renaming a parent does not change the scope of a
   child subsection. `sec-11-17` has zero normative sentences today, so
   nothing that was gated becomes ungated in the move. The companion's
   Security Considerations takes the anchor `sec-peer-security`, which keeps
   any future keyword there gated (8.5). The 7 sub-class bullets and 2 table
   rows go into a new companion section `sec-peer-conformance`, which is in
   scope. The three `app-h` sentences were out of scope in the core and stay
   out of scope in the companion appendix `app-h`.
5. **An empty `<xref/>` contributes nothing to a sentence.**
   `normative._text` reads `xref.text`, which is empty for a self-closing xref.
   I tested `A MUST (<xref target="sec-10-1"/>).` against `A MUST (<xref
   target="AMMP" section="12.1" relative="#sec-10-1"/>).`: both give the
   sentence `A MUST ().` and the same id. Every xref in the moved text is empty
   (I grepped for `<xref [^>]*>[^<]` in the moved ranges and found none). So
   re-pointing an xref keeps a sentence verbatim, in the draft's sense.
6. **xml2rfc behaviour, tested on a scratch document:**
   - `<xref target="AMMP" section="12.1" relative="#sec-10-1"/>` renders "Section
     12.1 of [AMMP]". In HTML it links
     `.../doc/html/draft-rapp-ammp-01#sec-10-1`, and xml2rfc HTML does emit
     `id="<anchor>"` for a section, so the link survives renumbering.
   - `section="C"` renders "Appendix C of [AMMP]". **Dead end:**
     `section="Appendix C"` renders "Part Appendix C of [AMMP]". Use the bare
     letter.
   - An xref to an unknown anchor is a **fatal** error ("IDREF attribute target
     references an unknown ID"), so the build itself catches a dangling
     reference in either draft.
   - An unreferenced `<reference>` gives a non-fatal warning, "Unused reference:
     There seems to be no reference to [X]".
7. **Section numbering.** In `--prep` output xml2rfc numbers `<middle>`
   sections 1..n, nested `a.b`; `<references>` continue the middle sequence (the
   core's References is 16 today); appendices take A, B, ... and nest as `A.1`
   (`pn="section-appendix.a"`). I wrote that rule in Python. Compared with
   `xml2rfc --prep`'s `pn` for all 107 numbered anchors of the current core, it
   agrees on every one, apart from the appendix letter's case. After this step
   the core numbers the anchors the companion cites as follows (computed on a
   simulated post-move core): `sec-non-goals` 1.5, `terminology` 2.1, `sec-3-1`
   3.1, `sec-3-2` 3.2, `sec-4` 4, `sec-4-1` 4.1, `sec-4-2` 4.2, `sec-5` 5,
   `sec-5-1` 5.1, `sec-6-1` 6.1, `sec-7` 7, `sec-7-1` 7.1, `sec-7-2` 7.2,
   `sec-8` 8, `sec-9` 9, `sec-10` 12, `sec-10-1` 12.1, `sec-10-2` 12.2,
   `sec-11-15` 13.15, `app-c` C, `app-d` D, `app-h` I. Step 03 changes several
   of these (Versioning becomes 10). That is why the check in 4.6 exists.
8. **Core anchors cited by the moved text** (script over the moved line
   ranges):
   - `sec-peer`: `app-d`, `app-h`, `sec-10-1`, `sec-11-15`, `sec-3-1`,
     `sec-3-2`, `sec-4`, `sec-4-1`, `sec-4-2`, `sec-5`, `sec-5-1`, `sec-6-1`,
     `sec-7`, `sec-7-1`, `sec-7-2`, `sec-8`, `sec-9`, `sec-non-goals`;
   - `app-f`: `app-c`, `app-h`, `sec-10-1`, `sec-7-1`;
   - sub-classes: `app-h`, `sec-10-1`;
   - `app-h` signed cases: `sec-10-3`;
   - terminology: none outside the profile.

   Two of these get a local home in the companion. `app-h` becomes the
   companion's own Conformance Suite appendix, which holds the vectors, the
   cases and the peer fixture rows that those xrefs mean. `sec-10-3` becomes
   `sec-peer-conformance`, which holds the sub-classes. No moved text cites
   `sec-directory` or `sec-roster`.
9. **References.** These are cited only from the moved text: `FIPS180-4`,
   `RFC3339`, `RFC4648` and `RFC8032` (normative) and `RFC3864`
   (informative). They leave the core. The companion needs, as cited in the
   moved text: `FIPS180-4`, `RFC2046`, `RFC2183`, `RFC3339`, `RFC4648`,
   `RFC5322`, `RFC8032`, `RFC8259`, `JSON-SCHEMA-2020-12` (normative, as in the
   core) and `RFC3864` (informative, as in the core). All of them are inline
   `<reference>` elements in the core, to be copied byte for byte.
10. **Core text that cites a moved anchor but stays in the core** (grep for
    `target="sec-peer`, `app-f`, `fx-peer`, `sec-iana-headers` outside the
    moved ranges): Non-goals (line ~212), the open questions in
    `sec-why-ietf` (~286), the Origin Class term (~432), the Volume Layout
    tree rule (~947), `sec-7-1` (~1452 `app-f`, ~1482), the `sec-10-1` closed
    bullet (~3256), `sec-11-6` (~3720), the `app-h` prefix-mapping paragraph
    (~6519 `app-f`), and the Historical Background appendix (~6769 to ~6971,
    about 11 xrefs). Each becomes a bare `<xref target="AMMP-PEER"/>`. By
    Finding 5, no normative sentence changes. The tree-rule sentence
    `19764099b262` keeps its id.
11. **Fixture roster.** By prefix on disk, the peer fixtures are `control` 4
    valid / 5 invalid, `peer` 6 / 10 and `statement` 4 / 19, which is **48
    fixtures, 14 valid and 34 invalid**. The core keeps 73: 28 valid and 45
    invalid. That includes `directory` (4 / 3) and `roster` (3 / 4), which step
    03 moves. The core's `app-h` table has 121 rows, and every peer fixture has
    a row. `check_render.check_roster` matches `(\d+)\s+fixtures\D*(\d+)\s+valid
    and (\d+)\s+invalid` against the counts of **all** fixtures on disk, so a
    split roster needs it to count by prefix (4.6).
12. **The core's Security Considerations is not gated (pre-existing).** `sec-11`
    holds 18 normative sentences, outside `in_coverage_scope`. The anchor rule
    makes that so for the core and the companion alike. This step does not
    change it: widening scope would put 18 unclassified sentences in the core,
    and the rule forbids adding them as baseline. It belongs with step 09,
    which rewrites that section. I report it so the operator can decide.
13. **The schema descriptions disagree with where the sections now live (to
    report, not to patch).** `schemas/peer-notice.schema.json` cites `AMMP,
    section "The Peer-Origin Profile (Optional)"`. `peer-statement` and
    `peer-control` cite `AMMP, section "Peer Traffic Between Hosts"` and
    `"Control Notices"`, and further peer sections by name. After this step
    those sections are in the companion. CLAUDE.md says such a disagreement is
    a finding to report. Fixing it changes four schema descriptions (not their
    validation) and their synced blocks. That is a schema change, outside a
    verbatim move. This step adds it to CLAUDE.md's known-open list. The
    operator schedules the fix, for example with step 03, which touches
    `directory.schema.json` and `roster.schema.json` in the same way.
14. **The tooling, as read:**
    - `sync_sources.py` already takes both drafts and requires each schema in
      at least one draft, so the `schema-peer-*` blocks may simply move.
    - Its per-draft maps read each draft's own `fixtures.toml`. So
      `fx-peer-kind-deliver` and `fx-peer-exposure-true` must move to
      `draft/peer/fixtures.toml`, or the core reports UNMAPPED/NOT IN DRAFT.
    - `check_coverage.py` does not compare an entry's `section` field.
    - `normdiff.py` reports each draft on its own and needs no change.
15. **Verbatim checker.** I wrote `revision/steps/02-move-check.py` with this
    plan. It checks normative ids, coverage entries, `fixtures.toml` entries,
    every block of text, and the meaning of every xref in moved blocks. Run on
    the unchanged tree, it reports 0 moved and OK. On a scratch simulation (the
    core's `sec-peer` cut and pasted into the companion, with no coverage
    move, and one xref deliberately re-pointed to the wrong appendix), it
    reported:
    - 124 sentences left the core and 124 arrived, and 215 blocks moved
      verbatim;
    - FAIL for every coverage entry that had not moved, and for
      `fx-peer-exposure-true` in `fixtures.toml`;
    - exactly one "xrefs changed meaning" FAIL, for the bad xref.

    **Dead end:** do not judge "verbatim" by diffing XML. The xref rewrites and
    re-indentation make that diff noisy. Use the checker, which reads text the
    way the gate does.
16. `rsync` is absent, so use `tar` for scratch copies (step 01, Finding 9).

## 3. Files

| File | Change | Purpose |
|---|---|---|
| `draft/draft-amap.xml` | edit | remove what moved; re-point xrefs; references; the glue in 4.1 |
| `draft/peer/draft-ammp-peer.xml` | edit | receive the moved text (4.2) |
| `draft/coverage.toml` | edit | remove the 133 moved entries |
| `draft/peer/coverage.toml` | edit | add the 133 entries; header says the no-baseline rule is enforced |
| `draft/fixtures.toml` | edit | remove `fx-peer-kind-deliver` and `fx-peer-exposure-true` |
| `draft/peer/fixtures.toml` | edit | add those two entries unchanged; drop "No entries yet." |
| `draft/tools/drafts.py` | edit | `ROSTER_PREFIXES` |
| `draft/tools/check_render.py` | edit | per-draft roster by prefix; `--core` cross-reference check |
| `draft/tools/check_coverage.py` | edit | only the core may carry baseline entries |
| `draft/tools/normative.py` | edit, docstring only | name `sec-peer-security` as in scope |
| `draft/Makefile` | edit | the companion's `check_render` call gains `--roster --core $(CORE_SRC)` |
| `dist/draft-rapp-ammp-01.{xml,txt}`, `dist/draft-rapp-ammp-peer-00.{xml,txt}` | regenerated | `make -C draft` |
| `revision/steps/02-move-check.py` | **new** (written with this plan; commit it) | the verbatim proof the ledger rows cite |
| `revision/ledger.md` | edit | rows 02-1 to 02-13 (section 5) |
| `CLAUDE.md`, `WORKFLOWS.md`, `draft/README.md`, `README.md`, `CONFORMANCE.md` | edit | say where the profile now lives; counts; the new checks (4.9) |

Nothing under `schemas/`, `fixtures/`, `spec/`, `site/`, `docs/`, `.github/`,
`.claude/`, or in `revision/PLAN.md`, `revision/DESIGN.md` or
`revision/COUNT.jsonl` changes. The orchestrator writes COUNT.

## 4. Text changes

Line numbers are approximate (from `rev-01`). Find each place by its anchor.
**Moved text is cut and pasted, never retyped.** Within moved text, the only
edits allowed are the xref rewrites in 4.3 and indentation.

### 4.1 Core: `draft/draft-amap.xml`

**Cut** (each goes to the companion, 4.2):

| What | Anchor / location |
|---|---|
| The whole profile section | `<section anchor="sec-peer">` … its `</section>` (~1934–3178) |
| Peer Security Considerations | `<section anchor="sec-11-17">` (~3963–4015), whole |
| IANA header registrations | `<section anchor="sec-iana-headers">` (~4019–4051), whole, including `tab-iana-headers` |
| Peer schemas appendix | `<section anchor="app-f">` (~4693–5331), whole |
| Peer golden example | `<section anchor="fx-peer-kind-deliver">` inside `app-g` (~5707–5727) |
| Peer table rows | in `sec-10-2`'s table, the three `<tr>` for **peer-notice**, **peer-statement**, **peer-control** (~3374–3398) |
| Sub-classes | in `sec-10-3`: the `<t>` starting "**Peer-origin sub-classes.**", the `<t>` "An implementation claiming **Runtime + peer-origin** …" with its `<ul>`, and the `<t>` "An implementation claiming **Connector + peer-origin** …" with its `<ul>` (~3517–3569) |
| Peer fixture rows | in `app-h`'s table, the 48 `<tr>` whose fixture is `valid/` or `invalid/` + `control-`, `peer-` or `statement-` |
| Signed cases | in `app-h`: the `<t>` "**Signed cases for the peer-origin profile.** …", its `<ul>` (3 items), and the following `<t>` "`check_cases.py` models only the state …" (~6478–6514) |
| Peer operational obligations | in `app-h`'s "What a green run does NOT prove" list, the last `<li>` "The peer-origin profile's operational obligations …" (~6642–6660) |
| Peer terms | in `terminology`: the `<li>`s for **Admitting Component**, **Control Notice**, **Peer Notice**, **Peer Statement** (each with the blank line after it) |
| Deletion row | in `sec-4-2`'s table, the `<tr>` for "`peer/` notices, messages and their `.attachments/` Sidecar directories (peer-origin profile)". It is not moved: `sec-peer-presentation`, "Deletion rights", already states it ("applies to `peer/` artifacts exactly as to inbound ones: written by the Runtime, and deleted by the Runtime only"). It has no keyword. |
| References | the `<reference>` elements `FIPS180-4`, `RFC3339`, `RFC4648`, `RFC8032` (normative) and `RFC3864` (informative). Copy them to the companion (4.2) first. |

**Re-point** each remaining xref to a moved anchor (Finding 10) as
`<xref target="AMMP-PEER"/>`. Change nothing else in those elements. To find
them all: after the cuts, any `target="sec-peer…"`, `"app-f"`, `"sec-11-17"`,
`"sec-iana-headers"`, `"tab-iana-headers"` or `"fx-peer…"` left in the core.
xml2rfc fails on any you miss (Finding 6).

**Add** an informative reference, in `sec-informative-references`:

```xml
<reference anchor="AMMP-PEER" target="https://datatracker.ietf.org/doc/draft-rapp-ammp-peer/">
  <front>
    <title>The Peer-Origin Profile for the Agent Mediated Messaging Protocol (AMMP)</title>
    <author initials="D." surname="Rapp" fullname="Daniel Rapp">
      <organization>Proofpoint, Inc.</organization>
    </author>
    <author initials="T." surname="Adams" fullname="J. Trent Adams">
      <organization>Proofpoint, Inc.</organization>
    </author>
    <date year="2026" month="October" day="21"/>
  </front>
  <seriesInfo name="Internet-Draft" value="draft-rapp-ammp-peer-00"/>
</reference>
```

This is the same form as the companion's `AMMP` reference. The authors and date
are as they stand (step 01, 8.1 and 8.2). The core cites the companion
informatively only (D2).

**Rewrite** the following non-normative text. None of it may carry an RFC 2119
keyword in capitals. The wording may be polished; the meaning may not change.

1. **Abstract**, second `<t>`, last sentence. Replace "An optional profile gives
   agent-to-agent traffic within one principal its own tree, and specifies how
   a Runtime signs and verifies that traffic when it travels between hosts as
   mail." with "An optional profile, specified in a companion document, gives
   agent-to-agent traffic within one principal its own tree." (An abstract
   carries no xref.)
2. **`sec-10-3`**: where the sub-classes were, one `<t>`: "The peer-origin
   profile <xref target="AMMP-PEER"/> defines two further sub-classes."
3. **`sec-12`** (IANA): its first child becomes `<t>This document requests no
   IANA action. The header fields that the peer-origin profile carries between
   hosts are registered by <xref target="AMMP-PEER"/>.</t>`. In
   `sec-iana-open`, the one `<t>` loses its Control Notice clause: "...the
   values of `contract_version` (<xref target="sec-10-1"/>), whose fail-closed
   semantics make an unambiguous assignment important; and the open
   `reason_code` vocabulary of the Result (<xref target="sec-6-1"/>)." The
   clause goes to the companion (4.2).
4. **`app-g`** intro: "covering the core artifact types and three rejections"
   becomes "… and two rejections".
5. **`app-h`** roster `<t>`: "The suite contains **121 fixtures — 42 valid and
   79 invalid**." becomes `<t>This document's part of the suite contains
   <strong>73 fixtures — 28 valid and 45 invalid</strong>; the fixtures of the
   peer-origin profile <xref target="AMMP-PEER"/> make up the rest of the
   121.</t>`. Keep the `N fixtures — V valid and I invalid` form: the roster
   regex reads it.

**Leave as they are** (for step 03 or step 10; listed so that the verifier does
not count them as misses):

- the Volume Layout figure's `peer/` and `directory.json` lines;
- the terms **Agent**, **Lane** and **Tree**, which mention the profile with no
  xref;
- "Document structure" in `sec-why-ietf`, an open question this step answers.
  Step 10 reconciles the open questions;
- `sec-10-1`'s "Peer Notice" in the open-envelope bullet, and its last bullet
  (re-pointed only);
- `sec-10-2`'s two mixed sentences, `715f9f1eca20` ("`contract_version` is
  REQUIRED on … the Peer Notice and the Fleet Roster") and `696dd4a58b5a` ("It
  is OPTIONAL on the Binding Record and the Peer Directory, and the signed Peer
  Statement and Control Notice carry their own version member") (Deviation
  8.1);
- the `app-h` prefix-mapping paragraph (re-pointed only), the "peer-notice
  documents" mention in the post-check list, and "and its `peer-*`
  counterpart";
- the Historical Background appendix (re-pointed only; step 04 rewrites it);
- everything in `sec-directory`, `sec-roster`, `app-directory` and
  `app-roster` (step 03).

### 4.2 Companion: `draft/peer/draft-ammp-peer.xml`

Front matter, the Introduction and the abstract are unchanged. In this order:

**`<middle>`**

1. `sec-intro`: unchanged.
2. `sec-conventions`: keep the BCP 14 `<t>`. After it add `<t>This document uses
   the terms defined in <xref target="AMMP" section="2.1"
   relative="#terminology"/>, and the following.</t>` Then a `<ul
   spacing="normal">` holding the four `<li>` cut from the core's terminology,
   verbatim and in the same order. Their xrefs are all to `sec-peer*`, so they
   stay local.
3. `sec-directory`, `sec-roster`: unchanged shells (step 03).
4. Replace the `sec-peer` shell (the whole `<section anchor="sec-peer">…</section>`)
   with the core's `sec-peer`, verbatim, with xrefs rewritten per 4.3.
5. **New** `<section anchor="sec-peer-conformance">`, `<name>Conformance</name>`.
   It holds:
   - glue `<t>`: "This section adds the profile's artifacts to the versioning
     rules and the conformance classes of <xref target="AMMP" section="12"
     relative="#sec-10"/>."
   - glue `<t>`: "The profile's artifacts, as rows of the table in <xref
     target="AMMP" section="12.2" relative="#sec-10-2"/>:"
   - a `<table>` whose `<thead>` is copied byte for byte from the core's
     `sec-10-2` table (Artifact / Required / Optional (specified; may be
     absent)), and whose `<tbody>` holds the three cut rows in their core
     order;
   - the cut sub-classes `<t>`, `<t>` + `<ul>`, `<t>` + `<ul>`, verbatim, xrefs
     per 4.3.
6. Replace the `sec-security` shell with `<section anchor="sec-peer-security">`,
   `<name>Security Considerations</name>`, whose body is the eight `<t>` of the
   core's `sec-11-17`, verbatim. Do not keep the `sec-11-17` section wrapper or
   its name. Its first `<t>`, "The profile adds a tree …", reads correctly as
   the opening of the section.
7. `sec-iana`: replace the placeholder `<t>` with the core's `sec-iana-headers`
   section, verbatim (anchor kept). Its "of this document" xrefs
   (`sec-peer-carriage`, `sec-peer-control`) are now local and correct. After
   it add `<section anchor="sec-iana-open">`, `<name>Possible Future
   Registries</name>`, with one glue `<t>`: "This document creates no
   registry. The closed outcome and cause vocabularies of the Control Notice
   (<xref target="sec-peer-control"/>) are candidates for one, and the authors
   would welcome the community's view on whether IANA should govern them."

**`<back>`**

8. References. Restructure to match the core: an outer `<references
   anchor="sec-combined-references">` with `<name>References</name>`, holding
   the existing `sec-normative-references` and a new
   `sec-informative-references` (`<name>Informative References</name>`).
   - Normative keeps `AMMP`, `RFC2119` and `RFC8174`, and gains `FIPS180-4`,
     `RFC2046`, `RFC2183`, `RFC3339`, `RFC4648`, `RFC5322`, `RFC8032`,
     `RFC8259` and `JSON-SCHEMA-2020-12`, each copied byte for byte from the
     core.
   - Informative gets `RFC3864`, copied byte for byte.
9. Replace the `app-f` shell with the core's `app-f`, verbatim (it includes the
   three `schema-peer-*` figures, whose JSON is unchanged), xrefs per 4.3.
10. `app-directory`, `app-roster`: unchanged shells (step 03).
11. **New** `<section anchor="app-g">`, `<name>Golden Examples</name>`: a glue
    `<t><em>(Normative.)</em> The document below is reproduced byte-verbatim
    from the conformance suite (<xref target="app-h"/>).</t>`, then the cut
    `fx-peer-kind-deliver` section, verbatim. Its xref is to `sec-peer-tree`,
    which is local.
12. **New** `<section anchor="app-h">`, `<name>Conformance Suite</name>`:
    - glue `<t>`: "The profile's fixtures are part of the conformance suite of
      <xref target="AMMP" section="I" relative="#app-h"/>, and the same
      validator checks them."
    - glue `<t>`: "The profile's part of the suite contains <strong>48 fixtures —
      14 valid and 34 invalid</strong>."
    - a `<table>` with the core `app-h` table's `<thead>` (fixture / schema),
      byte for byte, and the 48 cut rows in their core order;
    - the cut signed-cases `<t>`, its `<ul>` and the `check_cases.py` `<t>`,
      verbatim, xrefs per 4.3 (its `sec-10-3` becomes
      `sec-peer-conformance`);
    - glue `<t>`: "<strong>What a green run does NOT prove</strong>, in addition
      to the list in <xref target="AMMP" section="I" relative="#app-h"/>:".
      The capital "NOT" is not a keyword match on its own (`normative.KEYWORDS`
      matches `MUST NOT`, `SHALL NOT` and `SHOULD NOT`, not a bare `NOT`).
      Check that the checker's glue list shows it as keyword-free; if not, use
      "not".
    - `<ul spacing="normal">` with the cut operational-obligations `<li>`,
      verbatim.

Remove every placeholder `<t>` "This section will carry the text …" except
those in `sec-directory`, `sec-roster`, `app-directory` and `app-roster`.

### 4.3 Cross-references inside moved text

For each `<xref target="T"/>` in moved text:

| T | becomes |
|---|---|
| a `sec-peer*`, `app-f`, `schema-peer-*`, `tab-peer-*`, `fx-peer*` or `sec-iana-headers` anchor | unchanged (it is local now) |
| `app-h` | unchanged (the companion's own `app-h`, which holds what these xrefs mean: Finding 8) |
| `sec-10-3` | `<xref target="sec-peer-conformance"/>` |
| any other core anchor (Finding 8) | `<xref target="AMMP" section="N" relative="#T"/>`, where N is T's number in the core **after** this step (Finding 7's table). For an appendix, N is the bare letter (`C`, not `Appendix C`). |
| an RFC or other bibliography anchor | unchanged |

Every rewritten xref stays self-closing, which keeps every sentence's id
(Finding 5). The check in 4.6 confirms each N. `02-move-check.py` confirms each
xref still means what it meant.

### 4.4 Coverage and fixtures data

- `draft/coverage.toml`: cut the 133 `[[sentence]]` entries for the moved
  in-scope ids. That is every entry whose `section` starts with `sec-peer`,
  plus `d96fd6ce61e0`, `c2d64bfbdd73`, `698bcd993c91`, `65f0fe37761a`,
  `3d6100731ce6`, `1e366d94a5cf`, `4591b7b29b22`, `e4d9511f1ed2` and
  `7c2e44006304`. Update its header comment: "(Architecture through
  Versioning and Conformance, including the Peer Directory and the Fleet
  Roster)"; the peer-origin profile's sentences are classified in
  `draft/peer/coverage.toml`.
- `draft/peer/coverage.toml`: paste those entries, keeping each `id`, `class`,
  `fixtures`, `note` and `text` byte for byte. Set `section` to the new
  anchor, which is `sec-peer-conformance` for the nine non-`sec-peer` ones;
  the others keep theirs. Header: the no-baseline rule is now enforced by
  `check_coverage.py`.
- `draft/fixtures.toml` → `draft/peer/fixtures.toml`: move the
  `fx-peer-kind-deliver` and `fx-peer-exposure-true` `[[fixture]]` tables
  unchanged. Delete the companion's "No entries yet." line.

### 4.5 `draft/tools/drafts.py`

Add the roster partition, with a comment saying that each fixture prefix
belongs to exactly one draft's roster, and that step 03 moves `directory` and
`roster` to the companion:

```python
ROSTER_PREFIXES = {
    CORE: ("directory", "identity", "message", "notice", "request", "result", "roster"),
    PEER: ("control", "peer", "statement"),
}
def roster_prefixes(xml) -> tuple[str, ...]:
    return ROSTER_PREFIXES.get(Path(xml).resolve(), ())
```

### 4.6 `draft/tools/check_render.py`

- **Roster by prefix.** `check_roster(xml_text, xml_path)` counts only the
  fixtures in `fixtures/valid/` and `fixtures/invalid/` whose prefix (the
  filename up to the first `-`) is in `drafts.roster_prefixes(xml_path)`. It
  compares the counts with the roster sentence as before. It also fails on any
  fixture whose prefix is in **no** draft's `ROSTER_PREFIXES` ("fixture X is
  in no draft's roster"), and on a prefix listed for two drafts. The regex is
  unchanged.
- **New check 8, `--core PATH`.** It is the companion's citations of the core.
  `section_numbers(xml_text) -> dict[str, str]` implements Finding 7's rule:
  - in `<middle>`, `section` children not `numbered="false"` are numbered
    1..n, recursively `a.b`;
  - in `<back>`, `references` continue the count with the same recursion, and
    `section`s take `A`, `B`, ... recursively `A.1`.

  For each `xref` with `target="AMMP"`:
  - with `section`: `relative` must be `#<anchor>`, the anchor must be in the
    core's map, and `section` must equal its number;
  - with `relative` but no `section`: fail;
  - bare: allowed.

  Also, the companion's `<reference anchor="AMMP">` must carry `<seriesInfo
  name="Internet-Draft" value="V"/>`, where V is the core's `docName`. Errors
  read, for example, "xref to AMMP#sec-10-1 says section 13.1; the core numbers
  it 12.1".
- Update the docstring (checks 2 and 8; parameters) and the OK line.

### 4.7 `draft/tools/check_coverage.py` and `normative.py`

- `check_coverage.py`: an entry with `baseline = true`, or with class
  `unclassified`, in any coverage file other than the core's (`src.resolve()
  != drafts.CORE`) is an error: "<id>: only the core's coverage.toml carries
  the migration baseline". Say so in the docstring.
- `normative.py`, docstring of `in_coverage_scope` only: add that the
  companion's Security Considerations is anchored `sec-peer-security` and is
  therefore in scope. The function's code does not change.

### 4.8 `draft/Makefile`

In `check`: `check_render.py $(PEER_SRC) --docname $(PEER_NAME) --roster --core
$(CORE_SRC)`. Update the gate comment ("roster counts (each draft, by prefix);
the companion's section numbers for the core"). Nothing else changes.

### 4.9 Documentation (only what the move makes false)

- **CLAUDE.md**
  - Lines ~11–12: the Internet-Drafts (`draft/draft-amap.xml`, the core, and
    `draft/peer/draft-ammp-peer.xml`, the companion carrying the peer-origin
    profile).
  - Version table: the "Working source (rev-01)" row says the companion now
    carries the peer-origin profile. The "Canonical prose" row names both
    sources.
  - Lines ~77–80: `spec/peer-origin.md`'s prose is now the **companion's**
    section "The Peer-Origin Profile (Optional)".
  - Line ~89: `check_render.py` adds "per-draft roster counts, and the
    companion's section numbers for the core".
  - Lines ~90–94: the profile's sentences are classified in
    `draft/peer/coverage.toml`, which may not carry a baseline.
  - The paragraph "**The peer-origin profile is part of the draft.**" (~104–112)
    becomes "...is in the companion draft." It covers: prose in the companion's
    "The Peer-Origin Profile (Optional)"; sub-classes in its "Conformance";
    schemas in its "Peer-Origin Profile Schemas"; its part of the suite in its
    "Conformance Suite" appendix; and the core keeping the tree rules and
    `outbound/ext/<name>/`, citing the companion informatively. Keep the
    sentence about schema descriptions.
  - Line ~236: "the companion's "The Peer Tree" section carries the same block".
  - "Known-wrong, unfixed": add a known-open bullet for Finding 13, and adjust
    "Nothing is currently known-wrong" only if the bullet is put under
    known-wrong. It belongs under known-open: deliberate and tracked.
- **WORKFLOWS.md**:
  - line ~20: the profile's prose lives in the companion draft;
  - lines ~94–97: "needs a class in its draft's `coverage.toml`";
  - table row ~186: "the companion draft's "The Peer-Origin Profile
    (Optional)"";
  - line ~209: "113 of the 162 now in the core's scope are still unclassified;
    the companion has no baseline";
  - the `check_render.py` bullet gains the two new checks.
- **draft/README.md**:
  - §1 (~26): the profile is now in the companion;
  - §3 (~92–101): the per-draft roster, the cross-reference check, "113 of the
    162", and the companion's no-baseline rule being enforced.
- **README.md** line ~136: drop "and the optional peer-origin profile" from
  the core's description. `draft/peer/` already says "the peer-origin
  profile".
- **CONFORMANCE.md** lines ~23–24: "the companion draft's "The Peer-Origin
  Profile (Optional)" section (`dist/draft-rapp-ammp-peer-00.txt`) is
  canonical". Nothing else; step 05 owns the rest.

## 5. Proposed ledger

The rows go into `revision/ledger.md`. Every one is `move`, as D2 requires: the
companion's -00 takes the text verbatim, and whether each sentence passes the
interop test (DESIGN.md section 3) is a question for the companion's own
revision, not for this step. The "-00 sentence" column quotes the start of each
sentence; the ids are `normative.sentence_id`.

| Id | Section (anchor) | -00 sentence (start) | Outcome | New text, or where the property is stated | Mechanism now lives |
|---|---|---|---|---|---|
| 02-1 | `sec-peer` and its 17 subsections | all 126 normative sentence instances (124 distinct ids) of "The Peer-Origin Profile (Optional)" | move | Companion, same anchors (`sec-peer` …). Verbatim per `revision/steps/02-move-check.py` (quote its summary lines in the row) | — |
| 02-2 | `sec-10-2` (peer-notice row) | "message.{in_reply_to, …}; in_reply_to is REQUIRED on a reply" (`d96fd6ce61e0`) | move | Companion `sec-peer-conformance`, table row | — |
| 02-3 | `sec-10-2` (peer-control row) | "policy_code (REQUIRED with cause policy)" (`c2d64bfbdd73`) | move | Companion `sec-peer-conformance`, table row | — |
| 02-4 | `sec-10-3` | "MUST produce Peer Notices valid against the peer-notice schema" (`698bcd993c91`) | move | Companion `sec-peer-conformance` | — |
| 02-5 | `sec-10-3` | "MUST refuse to emit into peer/ any document that would fail that schema" (`65f0fe37761a`) | move | Companion `sec-peer-conformance` | — |
| 02-6 | `sec-10-3` | "MUST uphold the operational obligations of the profile" (`3d6100731ce6`) | move | Companion `sec-peer-conformance` | — |
| 02-7 | `sec-10-3` | "if it verifies peer traffic from other hosts, MUST reach every step's expected outcome" (`1e366d94a5cf`) | move | Companion `sec-peer-conformance` | — |
| 02-8 | `sec-10-3` | "MUST accept every valid peer-* fixture and MUST reject every invalid peer-* fixture" (`4591b7b29b22`) | move | Companion `sec-peer-conformance` | — |
| 02-9 | `sec-10-3` | "MUST derive the origin class from the tree alone" (`e4d9511f1ed2`) | move | Companion `sec-peer-conformance` | — |
| 02-10 | `sec-10-3` | "MUST tolerate unknown members on a Peer Notice" (`7c2e44006304`) | move | Companion `sec-peer-conformance` | — |
| 02-11 | `app-h` | "The validator then runs fixtures/peer-signed/check_cases.py, which checks three further sets" (`bfeab25f5f62`) | move | Companion `app-h` (outside coverage scope, as in the core) | — |
| 02-12 | `app-h` | "cases/: 114 sequences of candidates and events" (`dcda60002507`) | move | Companion `app-h` | — |
| 02-13 | `app-h` | "Single-step cases break exactly one rule" (`709e787f64dc`) | move | Companion `app-h` | — |

Not in the ledger, because no normative sentence changes:

- the re-pointed core sentences, such as `19764099b262`, the tree rule, whose
  id is unchanged (Finding 5);
- the keyword-free glue and rewrites;
- `sec-11-17`, `sec-iana-headers`, `app-f` and `fx-peer-kind-deliver`, which
  hold no normative sentence. `02-move-check.py` still proves their text
  arrived.

Unsure, for the editor: none of the outcomes. One related item is not this
step's to decide. Rows 02-6 and 02-9 (`3d6100731ce6` and `e4d9511f1ed2`)
restate obligations that `sec-peer-origin`, `sec-peer-addr` and others already
state. That is a candidate for the companion's own interop pass, not for
Stage 1.

## 6. Acceptance

| # | Criterion | Check |
|---|---|---|
| B1 | Every normative sentence removed from the core appears verbatim in the companion (ledger rows `move`, checked by script) | `python3 revision/steps/02-move-check.py rev-01` exits 0 and prints "136 left the core, 136 arrived in the companion, 0 new in the core; 133 of the moved are in coverage scope", "coverage entries moved: 133; fixtures.toml entries moved: 2". The two residual lists (core rewrites, companion glue) match 4.1's rewrites and re-pointing and 4.2's glue, and carry no keyword. `python3 draft/tools/normdiff.py rev-01` shows, for the core, only removals (136) and no additions or changes, and for the companion 136 additions. |
| B2 | The core contains no `sec-peer*` anchor and no reference to a section that has moved | `grep -nE 'anchor="(sec-peer\|app-f"\|sec-11-17\|sec-iana-headers\|tab-iana-headers\|fx-peer\|schema-peer)' draft/draft-amap.xml` and `grep -nE 'target="(sec-peer\|app-f"\|sec-11-17\|sec-iana-headers\|fx-peer)' draft/draft-amap.xml` both return nothing. `make -C draft` builds the core, and xml2rfc fails on any dangling xref (Finding 6). The xref script in section 7 reports no dangling target in either draft. |
| B3 | The gate passes for both drafts | `python3 fixtures/validate.py && make -C draft` exits 0: `121 fixtures checked, 0 unexpected`; peer-signed `0 unexpected`; two `check_render: OK`; `check_coverage (draft/draft-amap.xml): 162 normative sentences in scope: 10 fixture, 1 informative, 38 operational, 113 unclassified`; `check_coverage (draft/peer/draft-ammp-peer.xml): 133 … 59 fixture, 5 informative, 69 operational, 0 unclassified`. `make -C draft reproducible` passes. |
| A1 | dist/ matches the build | after `make -C draft`, `git status --porcelain -- dist/` shows only the four files as modified (none untracked or deleted), and the `cmp` of each source with its dist copy succeeds |
| A2 | The companion's coverage is all classified, enforced | Break test (b) in section 7 fails the gate |
| A3 | The section numbers the companion gives for the core are right, enforced | Break tests (a) and (e) fail; `check_render` on the companion passes. A one-off cross-check against xml2rfc: render the core with `xml2rfc --v3 --no-network --prep` into the scratch directory, and confirm every `relative="#X"`/`section="N"` pair in the companion matches X's `pn` (section 7 script) |
| A4 | The rosters are per draft and cover every fixture | The core's `app-h` sentence reads 73 / 28 / 45 and the companion's 48 / 14 / 34; `check_render` passes both. Break test (c) fails. The table script in section 7 shows each draft's table rows equal the on-disk fixtures for its prefixes |
| A5 | References are exact | xml2rfc prints no "Unused reference" warning for either draft (`make -C draft 2>&1 \| grep -c 'Unused reference'` is 0), and the section 7 script finds no cited anchor missing |
| A6 | The step stays in scope, and posture holds | `git diff rev-01 --stat` touches only the files in section 3. `git diff rev-01 --stat -- schemas fixtures spec site docs .github .claude` is empty. `python3 site/build_site.py --check` passes. In the companion the front matter (from `<rfc` through `</abstract>` and the two `<note>`s) is unchanged: `git diff rev-01 -- draft/peer/draft-ammp-peer.xml` shows no hunk before `<middle>`. `check_render` passes (no host paths). xml2rfc warnings are only the two expected ones per draft. |
| A7 | The ledger records the step | `revision/ledger.md` has rows 02-1 to 02-13, all `move`, and row 02-1 quotes `02-move-check.py`'s summary |
| A8 | The docs no longer place the profile in the core | `grep -n 'Peer-Origin Profile (Optional)' CLAUDE.md WORKFLOWS.md draft/README.md CONFORMANCE.md`: every hit says companion. `grep -n '294\|295' WORKFLOWS.md draft/README.md` returns nothing |
| A9 | CI needs no workflow change | `git diff rev-01 -- .github` is empty. Every `gates.yml` command passes locally (step 01, Finding 6) |

## 7. Verification

```sh
cd <repo root>
python3 fixtures/validate.py && make -C draft 2>&1 | tee /tmp/build.log    # B3
grep -c 'Unused reference' /tmp/build.log                                  # A5: 0
make -C draft reproducible                                                 # B3
git status --porcelain -uall -- dist/ draft/ revision/                     # A1, A6
python3 revision/steps/02-move-check.py rev-01                             # B1
python3 draft/tools/normdiff.py rev-01                                     # B1
grep -nE 'anchor="(sec-peer|app-f"|sec-11-17|sec-iana-headers|tab-iana-headers|fx-peer|schema-peer)' draft/draft-amap.xml   # B2: nothing
grep -nE 'target="(sec-peer|app-f"|sec-11-17|sec-iana-headers|fx-peer)' draft/draft-amap.xml                                # B2: nothing
git diff rev-01 --stat; git diff rev-01 --stat -- schemas fixtures spec site docs .github .claude   # A6
python3 site/build_site.py --check                                         # A6
wc -w dist/*.txt

# B2, A5: dangling xrefs and unused or missing references, both drafts
python3 - <<'EOF'
import re
for f in ("draft/draft-amap.xml", "draft/peer/draft-ammp-peer.xml"):
    x = open(f, encoding="utf-8").read()
    anchors = set(re.findall(r'anchor="([^"]+)"', x))
    targets = set(re.findall(r'<xref target="([^"]+)"', x))
    refs = set(re.findall(r'<reference anchor="([^"]+)"', x))
    print(f, "dangling:", sorted(targets - anchors), "unused refs:", sorted(refs - targets))
EOF

# A4: each draft's table rows equal the on-disk fixtures for its prefixes
python3 - <<'EOF'
import re, sys
from pathlib import Path
sys.path.insert(0, "draft/tools"); import drafts
disk = {f"{d}/{p.name}" for d in ("valid", "invalid") for p in Path("fixtures", d).glob("*.json")}
for xml in drafts.DRAFTS:
    x = xml.read_text(encoding="utf-8")
    rows = set(re.findall(r"<tt>((?:in)?valid/[^<]+\.json)</tt></td>\s*<td[^>]*>\s*<tt>[^<]+\.schema\.json</tt>", x))
    want = {f for f in disk if f.split("/")[1].split("-")[0] in drafts.roster_prefixes(xml)}
    print(drafts.rel(xml), len(rows), "rows; missing:", sorted(want - rows), "extra:", sorted(rows - want))
EOF

# A3: one-off cross-check of the companion's section numbers against xml2rfc
S=$(mktemp -d)
xml2rfc --v3 --no-network --prep draft/draft-amap.xml -o $S/core.prepped.xml
python3 - "$S/core.prepped.xml" <<'EOF'
import re, sys
prep = open(sys.argv[1], encoding="utf-8").read()
pn = {}
for m in re.finditer(r"<(?:section|references) ([^>]*)>", prep):
    a = re.search(r'anchor="([^"]+)"', m.group(1)); p = re.search(r'pn="section-([^"]+)"', m.group(1))
    if a and p:
        v = p.group(1)
        pn[a.group(1)] = v.split("appendix.", 1)[1].upper() if v.startswith("appendix.") else v
peer = open("draft/peer/draft-ammp-peer.xml", encoding="utf-8").read()
bad = [(s, r) for s, r in re.findall(r'<xref target="AMMP" section="([^"]+)" relative="#([^"]+)"/>', peer) if pn.get(r) != s]
print("cross-draft xrefs checked; mismatches:", bad)
EOF

# Break tests, each in a fresh scratch copy (tar; no rsync). Expect a non-zero exit from make -C $S/copy/draft check.
mkdir $S/pristine; tar --exclude=.git -cf - . | tar -xf - -C $S/pristine
# (a) change one section="N" in the companion's xrefs to AMMP          -> check_render FAIL (check 8)
# (b) add to draft/peer/coverage.toml an entry with class "unclassified" and baseline = true, for a real companion id
#     (or copy a core baseline entry)                                 -> check_coverage FAIL (only the core carries a baseline)
# (c) copy any valid fixture to fixtures/valid/zzz-x.json, then run check_render directly (validate.py would also
#     stop on the unknown prefix, so `make` alone does not show which check fired):
#     (cd $S/copy && python3 draft/tools/check_render.py draft/draft-amap.xml --docname draft-rapp-ammp-01 --roster)
#                                                                     -> FAIL "zzz-x.json is in no draft's roster"
# (d) change "48 fixtures" to "47 fixtures" in the companion          -> check_render FAIL (roster)
# (e) change one relative="#sec-4-1" to relative="#sec-nowhere"       -> check_render FAIL (check 8)
# Restore from $S/pristine between cases:  rm -rf $S/copy && cp -a $S/pristine $S/copy
rm -rf $S
```

The verifier must not modify tracked files. Every break test runs in `$S`.

## 8. Deviations

- **8.1 Two mixed sentences stay in the core until step 03.** `715f9f1eca20`
  and `696dd4a58b5a` in `sec-10-2` name peer-origin artifacts (Peer Notice,
  Peer Statement, Control Notice) and the Peer Directory and Fleet Roster
  together. Neither can move verbatim. Splitting either now would reword it
  here and again in step 03. It would also add `keep`/`add` rows to a step the
  brief defines as a pure move. Their peer content is in the companion already:
  the moved peer-notice row lists `contract_version` as required, and the
  `peer-*` schemas say the same. Step 03 splits both sentences once, when every
  artifact they name has moved. Its planner should treat this as a hand-over.
- **8.2 Roster counts per draft, by prefix (`check_render`).** The brief moves
  "the peer parts … of the conformance suite". The 48 rows are those parts.
  Keeping the core's count at 121 while its table lists 73 would make the gated
  sentence disagree with its own table. Counting by prefix, plus a check that
  every fixture belongs to exactly one draft, keeps both counts gated. It
  strengthens the gate.
- **8.3 A check of the companion's section numbers for the core
  (`check_render --core`).** Cross-document xrefs need explicit numbers, and
  steps 03 and 07 to 10 renumber the core. Without a check, every one of those
  steps could leave the companion citing the wrong section, and no gate would
  see it. The `relative` attribute names the target anchor, which makes the
  check exact. It strengthens the gate.
- **8.4 The companion's no-baseline rule is enforced (`check_coverage`).** This
  answers the step-01 verifier's note 2. Today the companion's coverage file
  says "no baseline" only in a comment. None of the moved entries is baseline
  (Finding 3), so the rule costs nothing now and stops the baseline from
  growing into the companion. It strengthens the gate.
- **8.5 The companion's Security Considerations is in coverage scope; its IANA
  section is not.** This answers the step-01 verifier's note 1. The security
  text is anchored `sec-peer-security`, so the existing `sec-peer*` rule gates
  it with no change to the scope function. Nothing in it is normative today
  (Finding 2). IANA keeps `sec-iana` with the verbatim inner
  `sec-iana-headers` (out of scope): IANA requests are not implementation
  obligations, and none of the text carries a keyword. This differs from the
  core, whose Security Considerations is out of scope (Finding 12). Widening
  the core's scope is not this step's to do.
- **8.6 Glue text.** The companion gains about ten short keyword-free
  sentences: the terminology lead, the conformance leads, the IANA future
  registries sentence, and the appendix leads. The core gains or changes about
  five (4.1, items 1 to 5). Moved text stays verbatim. The glue is the least
  that makes each draft read as a whole, and `02-move-check.py` lists all of it
  for review.

## 9. Out of scope

- Step 03: the Peer Directory, the Fleet Roster, their appendices,
  `directory.json`, the `directory` and `roster` prefixes in
  `ROSTER_PREFIXES`, the two mixed sentences (8.1), and re-pointing the
  companion's cited section numbers. Check 8 will force that.
- The schema-description mismatch (Finding 13). It is a schema change for the
  operator to schedule.
- Widening coverage scope to the core's Security Considerations (Finding 12,
  step 09).
- Editorial cleanup of verbatim text that now reads oddly in its new home:
  "This section is an optional profile" in `sec-peer`; "the corresponding class
  above" in the sub-classes; the core's remaining mentions of the Peer Notice,
  Lane and Tree; and the open question "Document structure" (step 10).
- Recording the move in "Changes since -00" (step 04 or step 10, whichever
  writes that list last).
- The companion's own interop pass over the moved sentences (after Stage 1).
- `CONFORMANCE.md`'s mount listing and the `IMPLEMENTING.md` pointer (step
  05).

## Orchestrator additions

- The orchestrator asked that every sentence defining the contract or the
  canonical prose as the core draft alone be updated to include the companion
  (`draft/peer/draft-ammp-peer.xml`). Files touched for it: `CLAUDE.md`,
  `WORKFLOWS.md`, `draft/README.md` and `CONTRIBUTING.md` (approved scope).
- The orchestrator asked that `WORKFLOWS.md`'s "Who owns what" rows for
  inline fixtures and coverage name both drafts' `fixtures.toml` and
  `coverage.toml`, and that the pronoun agreement in `draft/README.md`
  section 1 be fixed; and that the rules-first step 5 and editor-first step 4
  say "its draft's `coverage.toml`". Files touched for it: `WORKFLOWS.md`,
  `draft/README.md`.
