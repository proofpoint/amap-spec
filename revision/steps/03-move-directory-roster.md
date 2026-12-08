# Step 03: Move the Peer Directory and Fleet Roster to the companion (plan)

The step can be planned as briefed. Nothing here changes a decision in
`revision/DESIGN.md` section 2. The operator should know about three things:

- **Two sentences are split, not moved verbatim** (Deviation 8.1, ledger rows
  03-6 and 03-7). `715f9f1eca20` and `696dd4a58b5a` in `sec-10-2` name core
  artifacts and companion artifacts in one sentence, so neither can move
  whole. Each becomes one sentence in the core and one in the companion, with
  the requirement unchanged. Both rows are `keep`. This is the hand-over from
  step 02 (its Deviation 8.1).
- **The Peer Directory's 12 baseline sentences get real classes** (Deviation
  8.2). The companion's `coverage.toml` may not carry a baseline (a rule step
  02 added to `check_coverage.py`). Loosening that rule is forbidden, so the 12
  arrive classified: 11 operational, 1 fixture. A classification is not a
  normative change and needs no ledger row, but the classes are listed in 4.4
  for the verifier to read.
- **`site/` is left alone** (Finding 14). The site describes the posted -00,
  in which the profile, the directory and the roster are sections of the one
  Internet-Draft. That is still true of the -00, and the site names only what
  is public. Updating it is for when the -01 and the companion are posted.

## 1. Outcome

The companion `draft/peer/draft-ammp-peer.xml` holds, verbatim:

- the section "The Peer Directory" (`sec-directory`), including its
  illustrative example `ex-directory`;
- the section "The Fleet Roster" (`sec-roster`);
- the appendices "Peer-Directory Schema" (`app-directory`) and "Fleet-Roster
  Schema" (`app-roster`);
- the `directory` and `roster` rows of the required-versus-optional table, in
  its `sec-peer-conformance` table;
- the 14 `directory-*` and `roster-*` fixture rows of the Conformance Suite, in
  its `app-h` table.

They replace the step-01 shells of the same anchors. `draft/examples/directory.json`
is at `draft/peer/examples/directory.json`, byte for byte.

The two mixed sentences in `sec-10-2` are split: the core states
`contract_version` for its own five artifacts, the companion for its five
(Peer Notice, Fleet Roster, Peer Directory, Peer Statement, Control Notice).

The core has no `sec-directory`, `sec-roster`, `app-directory`, `app-roster`,
`schema-directory`, `schema-roster` or `ex-directory` anchor, and no xref to
one. Remaining mentions cite the companion informatively as `<xref
target="AMMP-PEER"/>`. The coverage entries move with their sentences. The
roster partition in `drafts.py` gives `directory` and `roster` to the
companion. The companion's cited section numbers for the core follow the
renumbering, which `check_render --core` enforces. `make -C draft` gates both
drafts.

## 2. Findings

All commands were run from the repository root on
`step-03-move-directory-roster`, which equals `rev-01` (step 02 merged), with
a clean tree.

1. **Baseline.** The gate is green. `check_coverage`: the core has 162 in
   scope (10 fixture, 1 informative, 38 operational, 113 unclassified), the
   companion 133 (59 fixture, 5 informative, 69 operational, 0 unclassified).
   `wc -w`: `dist/draft-rapp-ammp-01.txt` 32357, `dist/draft-rapp-ammp-peer-00.txt`
   16597. Each draft gets exactly the two expected xml2rfc warnings
   (`consensus="true"` and the document date).
2. **What moves, by normative sentence** (`normative.extract`, as the gate
   reads it):
   - `sec-directory`: 12 sentences, **all baseline unclassified**:
     `30f9a4fbbb8b`, `9891538cdb74`, `970b3e64054d`, `1ae2082be5f2`,
     `cdbff6a90edf`, `f5695450b190`, `6586e6a85b8d`, `311b00bcd4e6`,
     `db3868253045`, `70fc4b1be132`, `342a52ea101a`, `6f51357d02c7`.
   - `sec-roster`: 11 sentences, all classified (10 operational, 1
     informative): `1afbcbd0ec0d`, `bd1aa7a6ef01`, `8104c31b264b`,
     `cceb08df0ebd`, `e08006a70ca1`, `dd0bd74c212f`, `8adf69be791d`,
     `81510efad097`, `7267ff5ab634`, `cbdca96264c7`, `6e9aa8a5b268`.
   - `sec-10-2` table rows: `c71c1487ada2` (directory row, "(the artifact
     itself is OPTIONAL — ); if present: router, …") and `3d204103674f` (roster
     row), both class fixture.
   - `app-directory`: `5b015b4f17c3` ("… which a Runtime MAY publish at
     <agent-id>/directory.json"), outside coverage scope, as it will be in the
     companion.
   - `app-roster`: none.

   That is 26 sentences moved verbatim, 25 of them in coverage scope. Plus the
   two split sentences, `715f9f1eca20` and `696dd4a58b5a` (fixture class, in
   scope).
3. **The companion refuses baseline entries.** `check_coverage.py` fails on a
   `baseline = true` or `unclassified` entry in any coverage file but the
   core's ("only the core's coverage.toml carries the migration baseline").
   So the 12 directory entries cannot move as they are. The honest fix is
   their real class (4.4). Any change to the rule would loosen a gate.
4. **Core text outside the moved sections that cites what moves** (grep for
   `sec-directory`, `sec-roster`, `app-directory`, `app-roster`):
   - `sec-2` (~line 320): "The schemas in `app-a` through `app-roster` are
     written in the JSON Schema 2020-12 dialect". After the move the core's
     schemas are appendices A to E, so the target becomes `app-e`.
   - `sec-4-2` deletion table, the `directory.json` row (~1043), no keyword:
     re-point.
   - `sec-9-1` (~1708), sentence `60a192b79002` ("contract_version is OPTIONAL
     here, as it is on the Peer Directory (…)"): re-point only. By step 02's
     Finding 5, an empty `<xref/>` adds nothing to the text, so the id stays.
   - `sec-10-2`: the two rows (move) and the two split sentences.
   - `app-h`: the prefix-mapping paragraph (~4055–4061) and the 14 fixture
     rows.
   - Historical Background (~4449, ~4500–4502): re-point. Step 04 rewrites it.
5. **No conformance text names the directory or the roster.** `sec-10-3`'s
   classes mention neither the `directory-*` nor the `roster-*` fixtures, and
   neither obligation is in `app-h`'s "What a green run does NOT prove" list.
   Nothing in conformance moves beyond the two table rows.
6. **The split loses nothing.** I checked the companion after step 02. In
   `sec-peer-conformance`, the peer-notice row lists `contract_version` under
   Required, and the peer-statement and peer-control rows list `v`. The roster
   row lists `contract_version` under Required, and the directory row lists it
   under Optional. But the Required column carries no RFC 2119 keyword. So
   dropping the companion half would leave no keyword sentence saying
   `contract_version` is REQUIRED on the Peer Notice. That would be a
   demotion. The plan therefore gives the companion its half as a sentence
   (8.1).
7. **Section numbers after the move.** I simulated the cut (removing
   `sec-directory`, `sec-roster`, `app-directory` and `app-roster` from the
   core) and ran `check_render.section_numbers` on the result. These change
   for the anchors the companion cites: `sec-10` 12 → **10**, `sec-10-1` 12.1 →
   **10.1** (4 xrefs), `sec-10-2` 12.2 → **10.2**, `sec-11-15` 13.15 →
   **11.15**, `app-h` I → **G** (2 xrefs). These do not change: `sec-non-goals`
   1.5, `terminology` 2.1, `sec-3-1`, `sec-3-2`, `sec-4` to `sec-9` and their
   subsections, `app-c` C, `app-d` D. The core's appendices become A–E, then
   `app-g` F, `app-h` G, `app-i` H, `app-history` I.
8. **Core anchors the moved text cites** (script over the four sections):
   - `sec-directory`: `sec-4`, `sec-5`, `sec-6`, `sec-7`, `sec-9`;
   - `sec-roster`: `sec-4`, `sec-6`, `sec-10-1`, plus `sec-directory`,
     `app-roster` and `app-h`, which are local in the companion;
   - `app-directory`: `sec-10-1`, plus `sec-directory` and
     `JSON-SCHEMA-2020-12`, which are local in the companion;
   - `app-roster`: `sec-10-1`, plus `sec-roster`, which is local.

   `sec-roster`'s `app-h` ("the `roster-*` fixtures (…)") stays local. The
   companion's `app-h` holds those rows after this step.
9. **References.** The moved text cites one bibliography entry,
   `JSON-SCHEMA-2020-12`. The companion already has it, and the core keeps
   using it elsewhere. No reference leaves either draft. The full simulation
   (Finding 13) built both drafts with no "Unused reference" warning.
10. **Tooling, as read:**
    - `sync_sources.source_map` maps `ex-<stem>` from each draft's own
      `examples/` (`drafts.examples_dir`), so `ex-directory` resolves in the
      companion once the file is at `draft/peer/examples/directory.json`.
    - `check_render.check_examples` validates each draft's examples and calls
      an `EXAMPLE_SCHEMAS` entry stale only if **no** draft holds the file.
      The `directory.json` entry stays, unchanged.
    - `check_render.check_roster` counts by `drafts.ROSTER_PREFIXES` and reads
      the first `N fixtures — V valid and I invalid` match in the draft.
    - `check_coverage.py` does not compare an entry's `section` field.
    - `draft/fixtures.toml` lists no `directory` or `roster` fixture, so
      nothing moves between the `fixtures.toml` files.
    - The Makefile needs no change in its rules. Only its line-5 comment names
      the companion's content.
11. **Fixture roster.** By prefix on disk: `directory` 4 valid / 3 invalid and
    `roster` 3 / 4, so 14 fixtures, 7 valid and 7 invalid. After the move the
    core counts **59 fixtures — 21 valid and 38 invalid**, the companion **62
    fixtures — 21 valid and 41 invalid**. Together: 121, 42 and 79.
12. **Row order in the -00.** The -00 required/optional table ran directory,
    peer-notice, peer-statement, peer-control, roster. The -00 suite table ran
    `valid/directory-*` … `valid/peer-*` … `valid/roster-*`,
    `valid/control-*`, `valid/statement-*`, then the same pattern for
    `invalid/`. The companion's tables keep that relative order (4.2).
13. **A full simulation, on a scratch copy of the tree.** I applied the cuts,
    pastes, xref rewrites, split, roster sentences, coverage moves (with
    placeholder notes) and `ROSTER_PREFIXES`, and moved the example. Then I
    ran the tools directly:
    - `sync_sources.py`: core 17 blocks, companion 8, 0 differ, 10 of 10
      schemas;
    - both `check_render` runs: OK, including `--core`;
    - `check_coverage`: core **137** (8 fixture, 0 informative, 28
      operational, **101** unclassified), companion **160** (64 fixture, 6
      informative, 90 operational, 0 unclassified);
    - `xml2rfc`: only the two expected warnings per draft; core about 29,600
      words, companion about 19,000;
    - normdiff's pairing logic, against the base: core 27 removed, 1 changed,
      1 added (the split pairs one old sentence with its new text and lists
      the other as removed and added); companion 28 added.
14. **`site/`.** `site/README.md:54` says "The peer-origin profile is a section
    of the Internet-Draft". `site/src/implementers.html` and `glossary.html`
    cite "§ The Peer-Origin Profile (Optional)" and "§ Peer Directory" as
    sections of `draft-rapp-ammp-00`, and `glossary.html` names the -00
    explicitly. All of that is true of the posted -00. The companion is not
    posted, and the site "names only what is public" (CLAUDE.md). Changing the
    site now would describe a document that does not exist publicly. Leave
    `site/` and `docs/` alone. Revisit when the operator posts the -01 and the
    companion. `python3 site/build_site.py --check` must still pass (it reads
    nothing this step changes).
15. **Verbatim checker.** `revision/steps/03-move-check.py` is written with this
    plan (commit it). It loads `02-move-check.py` from beside it with
    `importlib` and reuses its helpers (`read_base`, `read_head`, `ids`,
    `blocks`, `entries`). It does not copy them, and `02-move-check.py` is not
    changed. Its own `main` adds what step 03 needs:
    - the split, with exact texts (`SPLITS`);
    - baseline entries that gain a class in the move;
    - the moved example;
    - no local-equivalent anchor (02's `sec-10-3` → `sec-peer-conformance` is
      switched off).

    Results:
    - On the unchanged tree it fails, as it should (15 FAILs: nothing moved,
      no split).
    - On the simulation it printed: "26 left the core, 26 arrived in the
      companion, 0 new in the core; 25 of the moved are in coverage scope";
      "split: 2 core sentences replaced by 2 in the core and 2 in the
      companion"; "coverage entries moved: 25 (12 classified in the move);
      fixtures.toml entries moved: 0; examples moved: 1"; "move-check: OK".
    - Break tests on the simulation, all caught: a MUST changed to SHOULD in a
      moved roster sentence; a coverage note changed; one `relative="#sec-6"`
      re-pointed to `#sec-7`.

    **Dead end:** running `02-move-check.py` unchanged for this step fails on
    the split ("core gained a normative sentence", "left the core but did not
    arrive", and the keyword-bearing rewritten block) and on every baseline
    entry. Use `03-move-check.py`.
16. **Ids of the split sentences**, computed with `normative.sentence_id` and
    confirmed on the simulation by `normative.extract`:
    - core: `ef6332307067` "contract_version is REQUIRED on the Submit
      Request, the Deliver Notice, the Inbound Message and the Result." and
      `bccfc4f93264` "It is OPTIONAL on the Binding Record ().";
    - companion: `886a1cb31145` "contract_version is REQUIRED on the Peer
      Notice and the Fleet Roster." and `07d4bc058dc6` "It is OPTIONAL on the
      Peer Directory, and the signed Peer Statement and Control Notice carry
      their own version member, v, instead."

    The XML must produce exactly these texts. Line breaks inside a `<t>` are
    whitespace and do not matter. `<tt>` keeps its text.
17. **The core terms whose definitions moved (orchestrator item 2).** This
    step's move makes none of their remaining uses wrong. The split removes
    the uses in `sec-10-2`, and the moved sections contain no use of "Peer
    Notice", "Peer Statement" or "Control Notice". Uses left for step 10:
    `sec-why-ietf` (~273), `sec-7-1` (~1448), `sec-10-1` (~1946, ~1975),
    `sec-11-6` (~2364), and `sec-hist-00` (~4322, step 04). Also left: "Peer
    Directory" in the Lane term (~393, no xref) and in `sec-9-1`'s
    `60a192b79002` (re-pointed). Both stay true, and step 08 and step 10
    reword those sections.
18. **Schema descriptions (orchestrator item 3).** `directory.schema.json`
    cites `AMMP, section "The Peer Directory"` and `roster.schema.json` cites
    `AMMP, section "The Fleet Roster"`. Both sections move to the companion.
    As in step 02, no schema changes in a move. The CLAUDE.md known-open
    bullet is extended (4.7).
19. `rsync` is absent. Use `tar` for scratch copies (step 01, Finding 9).

## 3. Files

| File | Change | Purpose |
|---|---|---|
| `draft/draft-amap.xml` | edit | cut what moves; split two sentences; re-point xrefs; roster and mapping glue (4.1) |
| `draft/peer/draft-ammp-peer.xml` | edit | receive the moved text; the companion half of the split; renumbered core citations; glue (4.2) |
| `draft/examples/directory.json` → `draft/peer/examples/directory.json` | `git mv`, bytes unchanged | the example belongs to the draft that shows it |
| `draft/coverage.toml` | edit | remove 27 entries (25 moved, 2 split); add the 2 core split entries; header |
| `draft/peer/coverage.toml` | edit | add the 25 moved entries (12 newly classified) and the 2 companion split entries; header |
| `draft/tools/drafts.py` | edit | `ROSTER_PREFIXES`: `directory` and `roster` to the companion; comment |
| `draft/tools/normative.py`, `draft/tools/check_coverage.py` | docstring only | say the directory and roster are in the companion; no code change |
| `draft/Makefile` | comment only (line 5) | the companion's content |
| `dist/draft-rapp-ammp-01.{xml,txt}`, `dist/draft-rapp-ammp-peer-00.{xml,txt}` | regenerated | `make -C draft` |
| `revision/steps/03-move-check.py` | **new** (written with this plan; commit it) | the verbatim proof the ledger rows cite |
| `revision/ledger.md` | edit | rows 03-1 to 03-7 (section 5) |
| `CLAUDE.md`, `WORKFLOWS.md`, `draft/README.md`, `README.md`, `CONFORMANCE.md`, `CONTRIBUTING.md` | edit | where the directory and roster live; the baseline count (4.7) |

Nothing under `schemas/`, `fixtures/`, `spec/`, `site/`, `docs/`, `.github/`
or `.claude/` changes, and neither does `revision/PLAN.md`,
`revision/DESIGN.md`, `revision/COUNT.jsonl` or `revision/steps/02-*`. The
orchestrator writes COUNT.

## 4. Text changes

Line numbers are approximate (from `rev-01`). Find each place by its anchor.
**Moved text is cut and pasted, never retyped.** Within moved text, the only
edits allowed are the xref rewrites in 4.3, indentation, and the figure name
in 4.2 item 2.

### 4.1 Core: `draft/draft-amap.xml`

**Cut** (each goes to the companion, 4.2):

| What | Anchor / location |
|---|---|
| The Peer Directory | `<section anchor="sec-directory">` … `</section>` (~1722–1825), whole, including figure `ex-directory` |
| The Fleet Roster | `<section anchor="sec-roster">` … `</section>` (~1826–1899), whole |
| Directory schema appendix | `<section anchor="app-directory">` (~3215–3299), whole |
| Roster schema appendix | `<section anchor="app-roster">` (~3300–3399), whole |
| Table rows | in `sec-10-2`'s table, the `<tr>` for **directory** and the `<tr>` for **roster** (~2086–2100) |
| Fixture rows | in `app-h`'s table, the 14 `<tr>` whose fixture is `valid/` or `invalid/` + `directory-` or `roster-` |

**Split** the first `<t>` of `sec-10-2` (~2028). It now reads:

```xml
        <t><tt>contract_version</tt> is REQUIRED on the Submit Request, the Deliver
Notice, the Inbound Message, the Result, the Peer Notice and the Fleet Roster.
It is OPTIONAL on the
Binding Record (<xref target="sec-9-1"/>) and the Peer Directory, and the signed
Peer Statement and Control Notice carry their own version member, <tt>v</tt>,
instead. The rest of this table reflects what
```

It becomes:

```xml
        <t><tt>contract_version</tt> is REQUIRED on the Submit Request, the Deliver
Notice, the Inbound Message and the Result.
It is OPTIONAL on the
Binding Record (<xref target="sec-9-1"/>). The rest of this table reflects what
```

The rest of the `<t>` is unchanged. The two sentences must extract as
Finding 16's core texts.

**Re-point** each remaining xref to a moved anchor as `<xref
target="AMMP-PEER"/>`, changing nothing else in the element. After the cuts,
`grep -n 'target="\(sec-directory\|sec-roster\|app-directory\|app-roster\)"'`
lists them: the `sec-4-2` `directory.json` row, `sec-9-1` (~1708), and the
Historical Background (~4449 twice, ~4502 twice). Exceptions:

- **`sec-2`** (~320): `<xref target="app-roster"/>` becomes `<xref
  target="app-e"/>`. The sentence then reads "The schemas in Appendix A
  through Appendix E are written in …", which is what the core holds.
- **`app-h` prefix mapping** (~4055–4061): rewrite the `<t>` (no keyword):

  ```xml
      <t><strong>How a fixture is mapped to a schema.</strong> By filename prefix — <tt>request-</tt> to
the submit-request schema, <tt>notice-</tt> to deliver-notice, <tt>result-</tt> to
result, <tt>message-</tt> to inbound-message, <tt>identity-</tt> to binding-record, and,
for the artifacts of <xref target="AMMP-PEER"/>, <tt>peer-</tt> to peer-notice,
<tt>statement-</tt> to peer-statement, <tt>control-</tt> to peer-control,
<tt>directory-</tt> to peer-directory and <tt>roster-</tt> to roster.</t>
  ```

**Rewrite** the `app-h` roster `<t>` (~3597). Keep the `N fixtures — V valid
and I invalid` form, because the roster regex reads it:

```xml
      <t>This document's part of the suite contains
<strong>59 fixtures — 21 valid and 38 invalid</strong>; the fixtures of the
companion document <xref target="AMMP-PEER"/> make up the rest of the 121.</t>
```

**Leave as they are** (listed so that the verifier does not count them as
misses):

- the Volume Layout figure's `directory.json` line, and the `sec-4-2`
  `directory.json` row (re-pointed only). Who may delete what at the Namespace
  root is a Volume Layout question, and step 07 decides whether the row stays;
- the Lane term's "The Peer Directory states, per peer, which lanes are open"
  (no xref);
- `sec-9-1`'s `60a192b79002` (re-pointed only; step 08);
- the Peer Notice, Peer Statement and Control Notice uses in Finding 17
  (step 10);
- the Historical Background (re-pointed only; step 04);
- the Abstract and Introduction, which do not mention the directory or the
  roster.

### 4.2 Companion: `draft/peer/draft-ammp-peer.xml`

Front matter, the abstract (which already names the Peer Directory and the
Fleet Roster), `sec-intro` and `sec-conventions` are unchanged.

1. Replace the `sec-directory` shell (the whole `<section
   anchor="sec-directory">…</section>`, ~100–104) with the core's
   `sec-directory`, verbatim, xrefs per 4.3.
2. In it, the figure `ex-directory`'s `<name>` becomes
   `draft/peer/examples/directory.json (illustrative — not a fixture)`. Leave
   the JSON block alone: `make -C draft` (sync) confirms it equals the moved
   file. `<name>` is outside every normative block (`normative.SKIP`).
3. Replace the `sec-roster` shell (~105–109) with the core's `sec-roster`,
   verbatim, xrefs per 4.3.
4. `sec-peer-conformance`:
   - First glue `<t>`: "This section adds the profile's artifacts to …"
     becomes "This section adds this document's artifacts to the versioning
     rules and the conformance classes of `<xref target="AMMP" section="10"
     relative="#sec-10"/>`."
   - **New** `<t>` after it, the companion half of the split (Finding 16's
     companion texts):

     ```xml
      <t><tt>contract_version</tt> is REQUIRED on the Peer Notice and the Fleet Roster.
It is OPTIONAL on the Peer Directory, and the signed Peer Statement and Control
Notice carry their own version member, <tt>v</tt>, instead.</t>
     ```
   - Second glue `<t>`: "The profile's artifacts, as rows of the table in"
     becomes "This document's artifacts, as rows of the table in", and its
     xref becomes `section="10.2"`.
   - In the table body, paste the cut **directory** row before the
     peer-notice row and the cut **roster** row after the peer-control row.
     This is the -00 order (Finding 12).
   - The sub-class paragraphs are unchanged, except that their `sec-10-1`
     xref becomes `section="10.1"` (4.3).
5. Every `<xref target="AMMP" section="N" relative="#A"/>` already in the
   companion is renumbered to Finding 7's values: `#sec-10` → `10`;
   `#sec-10-1` → `10.1`; `#sec-10-2` → `10.2`; `#sec-11-15` → `11.15`;
   `#app-h` → `G`. Change only the `section` value. `check_render --core`
   fails on any you miss.
6. Replace the `app-directory` shell (~2332–2336) with the core's
   `app-directory`, verbatim, xrefs per 4.3. Replace the `app-roster` shell
   (~2337–2341) with the core's `app-roster`, the same way. Both keep their
   `schema-*` figures; the JSON is unchanged.
7. `app-h`:
   - glue `<t>` "The profile's fixtures are part of the conformance suite of
     …" becomes "This document's fixtures are part of the conformance suite
     of `<xref target="AMMP" section="G" relative="#app-h"/>`, and the same
     validator checks them."
   - roster `<t>` becomes `<t>This document's part of the suite contains
     <strong>62 fixtures — 21 valid and 41 invalid</strong>.</t>`
   - paste the 14 cut fixture rows into the table in the -00 relative order
     (Finding 12): `valid/directory-*` (4) before the first `valid/peer-*`;
     `valid/roster-*` (3) after the last `valid/peer-*` and before the first
     `valid/control-*`; `invalid/directory-*` (3) before the first
     `invalid/peer-*`; `invalid/roster-*` (4) after the last `invalid/peer-*`
     and before the first `invalid/control-*`. If the companion's table holds
     `invalid/notice-kind-peer.json` ahead of the peer rows (it does today),
     leave it where it is.
   - The signed-cases text and the green-run list are unchanged. The `app-h`
     green-run glue's xref becomes `section="G"`.

Remove no other text. After this step the companion has no placeholder `<t>`
"This section will carry the text …".

### 4.3 Cross-references inside moved text

For each `<xref target="T"/>` in moved text:

| T | becomes |
|---|---|
| `sec-directory`, `sec-roster`, `app-directory`, `app-roster`, `app-h`, `schema-*`, `ex-directory` | unchanged (local in the companion) |
| `sec-4`, `sec-5`, `sec-6`, `sec-7`, `sec-9` | `<xref target="AMMP" section="4" relative="#sec-4"/>` and so on: the number is unchanged by this step (Finding 7) |
| `sec-10-1` | `<xref target="AMMP" section="10.1" relative="#sec-10-1"/>` |
| `JSON-SCHEMA-2020-12` | unchanged (the companion has the reference) |

Every rewritten xref stays self-closing, so every sentence keeps its id.
`03-move-check.py` confirms that each xref still means what it meant.

### 4.4 Coverage data

**`draft/coverage.toml`:**

- Cut the 25 `[[sentence]]` entries of Finding 2 (12 `sec-directory`, 11
  `sec-roster`, and `c71c1487ada2` and `3d204103674f`). Delete the entries for
  `715f9f1eca20` and `696dd4a58b5a`.
- Add (in `sec-10-2` order, where the old ones were):

  ```toml
  [[sentence]]
  id = "ef6332307067"
  section = "sec-10-2"
  class = "fixture"
  fixtures = ["invalid/request-version-absent.json", "invalid/notice-version-1.json"]
  note = "Split in the -01 revision (step 03) from 715f9f1eca20, which also named the Peer Notice and the Fleet Roster; that half is in draft/peer/coverage.toml."
  text = "contract_version is REQUIRED on the Submit Request, the Deliver Notice, the Inbound Message and the Result."

  [[sentence]]
  id = "bccfc4f93264"
  section = "sec-10-2"
  class = "fixture"
  fixtures = ["valid/identity-basic.json"]
  note = "Split in the -01 revision (step 03) from 696dd4a58b5a, which also named the Peer Directory, the Peer Statement and the Control Notice; that half is in draft/peer/coverage.toml."
  text = "It is OPTIONAL on the Binding Record ()."
  ```
- Header: replace "(Architecture through Versioning and Conformance,
  including the Peer Directory and the Fleet Roster). The peer-origin
  profile's sentences are classified in draft/peer/coverage.toml." with
  "(Architecture through Versioning and Conformance). The sentences of the
  Peer Directory, the Fleet Roster and the peer-origin profile are classified
  in draft/peer/coverage.toml." After "(115 remain at draft-rapp-ammp-00, …)"
  add a sentence: "101 remain after the -01 revision moved the Peer
  Directory's 12 to the companion, classified."

**`draft/peer/coverage.toml`:**

- Paste the 13 classified entries (11 roster, 2 rows), keeping `id`,
  `class`, `fixtures`, `note` and `text` byte for byte. Set `section` to the
  new anchor: `sec-roster` stays; the two rows become `sec-peer-conformance`.
- Paste the 12 directory entries with `section = "sec-directory"`, the same
  `id` and `text`, **no** `baseline` line, and these classes:

  | id | class | note (or fixtures) |
  |---|---|---|
  | `30f9a4fbbb8b` (MAY publish at the root) | operational | "Publishing is optional; whether and where a directory is written is runtime behaviour, not a document property." |
  | `9891538cdb74` (presence not a prediction) | operational | "Consumer behaviour: how a connector interprets an address's presence or absence is invisible to a document validator." |
  | `970b3e64054d` (never read back) | operational | "The direction rule: runtime behaviour no document validator can see." |
  | `1ae2082be5f2` (not who may address it, not its own address) | operational | "Whose edges a list carries is not visible in a document: an address is a string either way, and the open envelope tolerates an extra member." |
  | `cdbff6a90edf` (router in neither list) | operational | "Not expressible in JSON Schema, and validate.py has no post-check for it; the bare addr-spec shape in the next sentence is pinned by invalid/directory-display-name-address.json." |
  | `f5695450b190` (absent and empty) | fixture | `fixtures = ["invalid/directory-missing-mail-to.json", "valid/directory-delegation-only.json"]`; note "Both lists are required by the schema, so absent fails and empty passes; how a consumer reads the difference is operational." |
  | `6586e6a85b8d` (adopt before publishing) | operational | "Write ordering against adoption is runtime state, not a document property." |
  | `311b00bcd4e6` (ensure readable, read-only) | operational | "Readability and a read-only exposure are filesystem and deployment properties, checked operationally." |
  | `db3868253045` (unreadable means do not publish) | operational | "Whether a runtime publishes into a location the agent cannot read is filesystem behaviour no document validator can see." |
  | `70fc4b1be132` (conveyed to the Agent) | operational | "What an agent is told is presentation behaviour of the connector, checked operationally." |
  | `342a52ea101a` (MAY be absent; tolerate) | operational | "An absent file is not a document; a consumer's tolerance of absence is checked operationally, as for the Binding Record." |
  | `6f51357d02c7` (log the failure) | operational | "Logging a failed write is runtime behaviour." |

  These are proposals in the style of the roster's existing notes. The
  implementer may sharpen a note, but must not change a class without saying
  why in the PR.
- Add the two companion split entries:

  ```toml
  [[sentence]]
  id = "886a1cb31145"
  section = "sec-peer-conformance"
  class = "fixture"
  fixtures = ["invalid/roster-version-1.json"]
  note = "Split in the -01 revision (step 03) from the core's 715f9f1eca20; the core keeps the Submit Request, Deliver Notice, Inbound Message and Result."
  text = "contract_version is REQUIRED on the Peer Notice and the Fleet Roster."

  [[sentence]]
  id = "07d4bc058dc6"
  section = "sec-peer-conformance"
  class = "fixture"
  fixtures = ["valid/directory-minimal.json", "valid/statement-minimal.json"]
  note = "Split in the -01 revision (step 03) from the core's 696dd4a58b5a; the core keeps the Binding Record."
  text = "It is OPTIONAL on the Peer Directory, and the signed Peer Statement and Control Notice carry their own version member, v, instead."
  ```

  These fixture lists are the old entries' lists, divided between the two
  drafts.
- Header: unchanged. It already names `sec-directory` and `sec-roster`.

Expected `check_coverage` after: core **137** (8 fixture, 0 informative, 28
operational, 101 unclassified); companion **160** (64 fixture, 6
informative, 90 operational, 0 unclassified).

### 4.5 `draft/tools/drafts.py`

```python
ROSTER_PREFIXES = {
    CORE: ("identity", "message", "notice", "request", "result"),
    PEER: ("control", "directory", "peer", "roster", "statement"),
}
```

In the comment above it, replace "Step 03 of the -01 revision moves
"directory" and "roster" to the companion." with "The companion owns the
fixtures of the peer-origin profile, the Peer Directory and the Fleet
Roster."

### 4.6 Docstrings and the Makefile comment

- `normative.py`, `in_coverage_scope` docstring: "3-10 (the core), and the
  peer directory, the fleet roster and the peer-origin profile (the
  companion)". The code does not change; `sec-directory` and `sec-roster` stay
  in scope wherever they live.
- `check_coverage.py` module docstring, line ~11: "plus, in the companion, the
  Peer Directory, the Fleet Roster and the peer-origin profile".
- `draft/Makefile` line 5: "(the peer-origin profile, the Peer Directory and
  the Fleet Roster)".

### 4.7 Documentation (only what the move makes false)

- **CLAUDE.md**
  - Lines ~10–12: "the companion carrying the peer-origin profile, the Peer
    Directory and the Fleet Roster".
  - Version table, "Working source (rev-01)" row: "now carrying the
    peer-origin profile, the Peer Directory and the Fleet Roster".
  - Gates list, `check_coverage.py` bullet (~93–97): the core's sentences
    "(Architecture through Versioning and Conformance)" are classified in
    `draft/coverage.toml`. Those of the Peer Directory, the Fleet Roster and
    the peer-origin profile (anchors `sec-directory`, `sec-roster`,
    `sec-peer*`) are classified in `draft/peer/coverage.toml`, which may not
    carry a baseline.
  - After the paragraph "**The peer-origin profile is in the companion
    draft.**" add one paragraph: "**The Peer Directory and the Fleet Roster
    are in the companion too**: its sections "The Peer Directory" and "The
    Fleet Roster", its appendices "Peer-Directory Schema" and "Fleet-Roster
    Schema", its example `draft/peer/examples/directory.json`, and the
    `directory-*` and `roster-*` fixtures in its part of the suite."
  - Line ~291: "113 remain" → "101 remain".
  - Known-open, the baseline bullet: "113-sentence" → "101-sentence".
  - Known-open, the schema-descriptions bullet: extend it with
    "`directory` and `roster` cite `AMMP, section "The Peer Directory"` and
    `"The Fleet Roster"`, which moved in step 03." Retitle it to fit, for
    example "**Five schemas' descriptions cite the core for sections that are
    now in the companion.**"
- **WORKFLOWS.md**
  - Lines ~20–24: the companion carries the peer-origin profile, the Peer
    Directory and the Fleet Roster.
  - "Who owns what", the peer-lane row (~189): "the companion draft's "The
    Peer-Origin Profile (Optional)", "The Peer Directory" and "The Fleet
    Roster"".
  - Line ~214: "113 of the 162" → "101 of the 137".
- **draft/README.md**
  - Layout block (~10–11): "the companion draft (the peer-origin profile, the
    Peer Directory and the Fleet Roster): draft-ammp-peer.xml, its own
    coverage.toml, fixtures.toml and examples/".
  - §1 (~20): "the canonical prose of the peer-origin profile, the Peer
    Directory and the Fleet Roster".
  - §3 (~101–106): "101 of the 137", and the companion's `peer/coverage.toml`
    "holds the sentences of the Peer Directory, the Fleet Roster and the
    peer-origin profile".
- **README.md** line ~137: "the companion draft (the peer-origin profile, the
  Peer Directory and the Fleet Roster)".
- **CONFORMANCE.md** lines ~23–25: "the companion draft's sections "The
  Peer-Origin Profile (Optional)", "The Peer Directory" and "The Fleet
  Roster" (`dist/draft-rapp-ammp-peer-00.txt`) are canonical". Nothing else;
  step 05 owns the rest.
- **CONTRIBUTING.md** line ~4: no change needed ("its companion" names no
  content). Listed so that the verifier knows it was checked.

## 5. Proposed ledger

These rows go into `revision/ledger.md`. The "-00 sentence" column quotes the
start of each sentence; ids are `normative.sentence_id`. Quote
`03-move-check.py`'s summary lines in row 03-1, as row 02-1 does.

| Id | Section (anchor) | -00 sentence (start) | Outcome | New text, or where the property is stated | Mechanism now lives |
|---|---|---|---|---|---|
| 03-1 | `sec-directory` | all 12 normative sentences of "The Peer Directory" ("A Runtime MAY publish, at the Agent's Namespace root" … "The Runtime MUST log the failure.") | move | Companion `sec-directory`, same anchor. Verbatim per `python3 revision/steps/03-move-check.py rev-01`: "<the normative-sentences line>"; "<the split line>"; "<the coverage line>"; "move-check: OK" (the 26 moved are rows 03-1 to 03-5; the split is rows 03-6 and 03-7). The 12 were baseline in the core and arrive classified (4.4): a classification, not a normative change | — |
| 03-2 | `sec-roster` | all 11 normative sentences of "The Fleet Roster" ("A Runtime MAY publish a fleet roster" … "MUST convey that membership is neither authorisation …") | move | Companion `sec-roster`, same anchor; coverage entries unchanged | — |
| 03-3 | `sec-10-2` (directory row) | "(the artifact itself is OPTIONAL — ); if present: router, written_at, delegate_to, mail_to" (`c71c1487ada2`) | move | Companion `sec-peer-conformance`, table row | — |
| 03-4 | `sec-10-2` (roster row) | "(the artifact itself is OPTIONAL — ); if present: contract_version, router, written_at, members[] …" (`3d204103674f`) | move | Companion `sec-peer-conformance`, table row | — |
| 03-5 | `app-directory` | "(Normative.) JSON Schema 2020-12 ; governs the optional peer directory … which a Runtime MAY publish at <agent-id>/directory.json" (`5b015b4f17c3`) | move | Companion `app-directory` (outside coverage scope, as in the core) | — |
| 03-6 | `sec-10-2` | "contract_version is REQUIRED on the Submit Request, the Deliver Notice, the Inbound Message, the Result, the Peer Notice and the Fleet Roster." (`715f9f1eca20`) | keep | Split, requirement unchanged. Core `sec-10-2`: "contract_version is REQUIRED on the Submit Request, the Deliver Notice, the Inbound Message and the Result." (`ef6332307067`). Companion `sec-peer-conformance`: "contract_version is REQUIRED on the Peer Notice and the Fleet Roster." (`886a1cb31145`) | — |
| 03-7 | `sec-10-2` | "It is OPTIONAL on the Binding Record () and the Peer Directory, and the signed Peer Statement and Control Notice carry their own version member, v, instead." (`696dd4a58b5a`) | keep | Split, requirement unchanged. Core `sec-10-2`: "It is OPTIONAL on the Binding Record ()." (`bccfc4f93264`). Companion `sec-peer-conformance`: "It is OPTIONAL on the Peer Directory, and the signed Peer Statement and Control Notice carry their own version member, v, instead." (`07d4bc058dc6`) | — |

Not in the ledger, because no normative sentence changes:

- `60a192b79002` in `sec-9-1` (re-pointed; same id);
- the keyword-free glue and rewrites (4.1, 4.2);
- the coverage classes of the 12 directory sentences.

**Unsure, for the editor.**

- **Is a split `keep`?** DESIGN.md section 3 has no outcome for one sentence
  that becomes two in two documents. `move` requires verbatim text. Each half
  states the same requirement for the same artifacts, so `keep` ("wording may
  change, meaning does not") is the honest label, with both new sentences
  named.
- **The alternative, dropping the companion half.** The table rows and
  schemas already carry it, but with no keyword (Finding 6). That would be a
  `demote`, which a move step should not make. The plan does not take it.
- **Not this step's to decide.** Whether each moved sentence passes the
  interop test is for the companion's own revision. Two candidates the
  companion's revision could look at: the Directory's
  `70fc4b1be132` and the Roster's `6e9aa8a5b268`, which oblige a Connector or
  deployment to convey prose to the Agent.

## 6. Acceptance

| # | Criterion | Check |
|---|---|---|
| B1 | Every normative sentence removed from the core appears verbatim in the companion (ledger rows `move`, checked by script), except the two split sentences, whose replacement texts are checked exactly | `python3 revision/steps/03-move-check.py rev-01` exits 0. It prints "26 left the core, 26 arrived in the companion, 0 new in the core; 25 of the moved are in coverage scope", "split: 2 core sentences replaced by 2 in the core and 2 in the companion", and "coverage entries moved: 25 (12 classified in the move); fixtures.toml entries moved: 0; examples moved: 1". Its residual lists hold only 4.1's split block, roster rewrite and prefix-mapping rewrite, and 4.2's glue and companion split block. `python3 draft/tools/normdiff.py rev-01`, core: only the 26 moved and 2 split sentences gone, and only `ef6332307067` and `bccfc4f93264` new (shown as added or changed). Companion: exactly 28 added (the 26 plus `886a1cb31145` and `07d4bc058dc6`) |
| B2 | The core contains no moved anchor and no reference to a section that has moved | `grep -nE 'anchor="(sec-directory\|sec-roster\|app-directory\|app-roster\|schema-directory\|schema-roster\|ex-directory)"' draft/draft-amap.xml` and `grep -nE 'target="(sec-directory\|sec-roster\|app-directory\|app-roster\|schema-directory\|schema-roster\|ex-directory)"' draft/draft-amap.xml` both return nothing. xml2rfc fails on a dangling xref (step 02, Finding 6). The xref script in section 7 reports nothing dangling in either draft |
| B3 | The gate passes for both drafts | `python3 fixtures/validate.py && make -C draft` exits 0: `121 fixtures checked, 0 unexpected`; peer-signed `0 unexpected`; two `check_render: OK`; `check_coverage (draft/draft-amap.xml): 137 … 8 fixture, 0 informative, 28 operational, 101 unclassified`; `check_coverage (draft/peer/draft-ammp-peer.xml): 160 … 64 fixture, 6 informative, 90 operational, 0 unclassified`. `make -C draft reproducible` passes |
| B4 | `draft/examples/directory.json` moves to `draft/peer/examples/` | `test ! -e draft/examples/directory.json && git diff rev-01 -M --stat -- draft/examples draft/peer/examples` shows a 100% rename; `git show rev-01:draft/examples/directory.json \| cmp - draft/peer/examples/directory.json`. `03-move-check.py` reports "examples moved: 1" |
| A1 | dist/ matches the build | after `make -C draft`, `git status --porcelain -- dist/` shows only the four files as modified, and none untracked |
| A2 | The rosters are per draft and cover every fixture | The core's `app-h` sentence reads 59 / 21 / 38, the companion's 62 / 21 / 41, and `check_render` passes both. The table script in section 7 shows that each draft's table rows equal the on-disk fixtures for its prefixes, with no missing and no extra rows |
| A3 | The companion's section numbers for the core are right | `check_render --core` passes (inside `make`). The one-off xml2rfc `--prep` cross-check in section 7 reports no mismatches. Break test (a) fails the gate |
| A4 | References are exact | `make -C draft 2>&1 \| grep -c 'Unused reference'` prints 0. The section 7 script reports no unused reference and no missing anchor |
| A5 | The coverage files are honest | The companion has no baseline (B3, enforced). The 12 directory entries carry the classes in 4.4. The 4 split entries exist with the fixture lists in 4.4. Break test (b) fails the gate |
| A6 | The step stays in scope, and posture holds | `git diff rev-01 --stat` touches only the files in section 3. `git diff rev-01 --stat -- schemas fixtures spec site docs .github .claude revision/PLAN.md revision/DESIGN.md revision/steps/02-move-check.py` is empty. `python3 site/build_site.py --check` passes. `git diff rev-01 -- draft/peer/draft-ammp-peer.xml` has no hunk before `<middle>`. Each draft gets only the two expected xml2rfc warnings |
| A7 | The ledger records the step | `revision/ledger.md` has rows 03-1 to 03-7 (03-1 to 03-5 `move`, 03-6 and 03-7 `keep`), and row 03-1 quotes the summary lines of `03-move-check.py` |
| A8 | The docs say where the directory and roster live, and the counts | `grep -n '113\|162' CLAUDE.md WORKFLOWS.md draft/README.md draft/coverage.toml` finds no current-count claim; the historical "115 remain at draft-rapp-ammp-00" may stay. `grep -n 'Peer Directory\|Fleet Roster' CLAUDE.md WORKFLOWS.md draft/README.md README.md CONFORMANCE.md` places both in the companion wherever their location is stated |
| A9 | CI needs no workflow change | `git diff rev-01 -- .github` is empty. `gates.yml` runs `make -C draft` |
| A10 | The companion has no placeholder left | `grep -c 'This section will carry the text' draft/peer/draft-ammp-peer.xml` prints 0 |

## 7. Verification

```sh
cd <repo root>
S=$(mktemp -d)
python3 fixtures/validate.py && make -C draft 2>&1 | tee $S/build.log       # B3
grep -c 'Unused reference' $S/build.log                                     # A4: 0
make -C draft reproducible                                                  # B3
git status --porcelain -uall -- dist/ draft/ revision/                      # A1, A6
python3 revision/steps/03-move-check.py rev-01                              # B1, B4
python3 draft/tools/normdiff.py rev-01                                      # B1
grep -nE 'anchor="(sec-directory|sec-roster|app-directory|app-roster|schema-directory|schema-roster|ex-directory)"' draft/draft-amap.xml   # B2: nothing
grep -nE 'target="(sec-directory|sec-roster|app-directory|app-roster|schema-directory|schema-roster|ex-directory)"' draft/draft-amap.xml   # B2: nothing
test ! -e draft/examples/directory.json && git show rev-01:draft/examples/directory.json | cmp - draft/peer/examples/directory.json && echo B4 ok
grep -c 'This section will carry the text' draft/peer/draft-ammp-peer.xml  # A10: 0
git diff rev-01 --stat
git diff rev-01 --stat -- schemas fixtures spec site docs .github .claude revision/PLAN.md revision/DESIGN.md revision/steps/02-move-check.py   # A6: empty
python3 site/build_site.py --check                                          # A6
wc -w dist/*.txt

# B2, A4: dangling xrefs and unused references, both drafts
python3 - <<'EOF'
import re
for f in ("draft/draft-amap.xml", "draft/peer/draft-ammp-peer.xml"):
    x = open(f, encoding="utf-8").read()
    anchors = set(re.findall(r'anchor="([^"]+)"', x))
    targets = set(re.findall(r'<xref target="([^"]+)"', x))
    refs = set(re.findall(r'<reference anchor="([^"]+)"', x))
    print(f, "dangling:", sorted(targets - anchors), "unused refs:", sorted(refs - targets))
EOF

# A2: each draft's table rows equal the on-disk fixtures for its prefixes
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
pairs = re.findall(r'<xref target="AMMP" section="([^"]+)" relative="#([^"]+)"/>', peer)
print(len(pairs), "cross-draft xrefs; mismatches:", [(s, r) for s, r in pairs if pn.get(r) != s])
EOF

# A5: the directory entries are classified as planned, and the split entries exist
python3 - <<'EOF'
import tomllib
p = {e["id"]: e for e in tomllib.load(open("draft/peer/coverage.toml", "rb"))["sentence"]}
c = {e["id"]: e for e in tomllib.load(open("draft/coverage.toml", "rb"))["sentence"]}
d = ["30f9a4fbbb8b","9891538cdb74","970b3e64054d","1ae2082be5f2","cdbff6a90edf","f5695450b190",
     "6586e6a85b8d","311b00bcd4e6","db3868253045","70fc4b1be132","342a52ea101a","6f51357d02c7"]
print({i: (p[i]["class"], p[i]["section"]) for i in d})
print("split core:", [i in c for i in ("ef6332307067","bccfc4f93264")],
      "split peer:", [i in p for i in ("886a1cb31145","07d4bc058dc6")],
      "old gone:", [i not in c and i not in p for i in ("715f9f1eca20","696dd4a58b5a")])
EOF

# Break tests, each in a fresh scratch copy (tar; no rsync). Expect make -C $S/copy/draft check to fail.
mkdir $S/pristine; tar --exclude=.git -cf - . | tar -xf - -C $S/pristine
# (a) in the companion, change section="10.1" on one xref to "12.1"          -> check_render FAIL (check 8)
# (b) in draft/peer/coverage.toml, give one directory entry class "unclassified"
#     and baseline = true                                                    -> check_coverage FAIL
# (c) in the companion, change "62 fixtures" to "61 fixtures"               -> check_render FAIL (roster)
# (d) in drafts.py, put "roster" back in the CORE tuple too                  -> check_render FAIL (prefix in two drafts)
# (e) move draft/peer/examples/directory.json back to draft/examples/        -> sync_sources FAIL (UNMAPPED ex-directory in the companion)
# Restore between cases:  rm -rf $S/copy && cp -a $S/pristine $S/copy
rm -rf $S
```

The verifier must not modify tracked files. Every break test runs in `$S`.

## 8. Deviations

- **8.1 Two sentences are split rather than moved verbatim.** The brief says
  "As step 02", where every removed sentence arrives verbatim. Step 02 left
  `715f9f1eca20` and `696dd4a58b5a` in the core because they name artifacts of
  both drafts (its Deviation 8.1). Now every companion artifact they name has
  moved:
  - The core cannot keep them whole. They would state requirements on
    artifacts it no longer defines.
  - The companion cannot take them whole. They would state requirements on
    the core's Submit Request and Binding Record.

  Each becomes one sentence per draft, made by deleting the other draft's
  artifacts from the list. No requirement is added, removed or weakened. The
  ledger records both as `keep`, and `03-move-check.py` checks the four
  replacement texts exactly. The edit is as small as it can be: no word
  changes except the list conjunction ("and the Result", "the Binding Record
  ()").
- **8.2 The 12 Peer Directory sentences are classified in the move.** A move
  would normally carry coverage entries unchanged, as step 02 did. These 12
  are baseline entries, and since step 02 the companion refuses baseline
  entries. Weakening that check is forbidden (PLAN.md conventions). So they
  get their real classes, which is the backlog CLAUDE.md asks to be worked
  down anyway. The core's baseline falls from 113 to 101 because the
  sentences leave, not because anything was hidden. `03-move-check.py`
  requires each to carry a real class, a note or fixtures, and an unchanged
  text.
- **8.3 Glue wording in the companion.** "The profile's artifacts" and "the
  profile's fixtures" become "this document's", because the Directory and the
  Roster are not part of the peer-origin profile (they are sibling sections in
  the companion). It is keyword-free, and the checker lists it.
- **8.4 A new checker, not an edited one.** Orchestrator item 4 asked to reuse
  or generalize `02-move-check.py`. `03-move-check.py` imports its helpers
  rather than copying them, and leaves it unchanged. Row 02-1 cites that
  script and its output, so changing it would change the evidence of a merged
  step. I confirmed the original still reproduces row 02-1 exactly, run on
  `git archive` exports of the step-02 head and its base.

## 9. Out of scope

- Moving the `directory.json` line of the Volume Layout figure and its
  `sec-4-2` deletion row (step 07).
- The Lane term's mention of the Peer Directory, `sec-9-1`'s "as it is on the
  Peer Directory", and the other Peer Notice, Peer Statement and Control
  Notice uses in Finding 17 (steps 08 and 10).
- The five schema descriptions that cite the core for companion sections
  (Finding 18): a schema change for the operator to schedule.
- `site/` (Finding 14): it describes the posted -00.
- The Historical Background's prose (step 04). Recording the move in "Changes
  since -00" (step 04 or step 10, whichever writes that list last).
- The companion's Introduction, which still speaks only of "a profile"
  (step 10). The abstract already names the Directory and the Roster.
- The Fleet Roster sentence of #31 (step 10).
- The companion's own interop pass over the moved sentences (after Stage 1).
