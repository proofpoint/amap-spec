# Step 01: Build and gate two drafts (plan)

The step can be planned as briefed. Nothing here changes a decision in
`revision/DESIGN.md` section 2. Three items the operator should know about are
listed under **Deviations** (8.1 to 8.3). None of them blocks the step.

## 1. Outcome

`make -C draft` builds and gates two drafts. The first is the core,
`draft/draft-amap.xml`, now with docName `draft-rapp-ammp-01` and rendered to
`dist/draft-rapp-ammp-01.{xml,txt}`. The second is a companion skeleton,
`draft/peer/draft-ammp-peer.xml`, with docName `draft-rapp-ammp-peer-00` and
rendered to `dist/draft-rapp-ammp-peer-00.{xml,txt}`. The -00 renderings leave
`dist/`.

The gate tools take a draft as a parameter. Each draft's `coverage.toml`,
`fixtures.toml` and `examples/` are found beside its XML. A schema must have a
block in at least one of the drafts, not in each one.

`normdiff.py` reports both drafts, and it reports a draft that is missing at the
base as having no sentences there. Breaking the companion fails `make -C draft`.

No normative sentence changes in either draft, so this step adds no ledger rows.
CI runs unchanged.

## 2. Findings

What I checked and how. All commands were run from the repository root on branch
`step-01-two-draft-build`, with a clean tree, at `rev-01` = `origin/main` + nothing
(`git diff origin/main rev-01` is empty).

1. **Baseline gate.** `python3 draft/tools/check_coverage.py` reports `295
   normative sentences in scope: 69 fixture, 6 informative, 107 operational, 113
   unclassified`, OK. `sync_sources.py` reports `25 json blocks mapped to files, 0
   differ, 0 unmapped, 0 expected but absent`. `normdiff.py origin/main` reports
   `No normative sentence was added, removed or changed.`. `python3
   site/build_site.py --check` reports `site: 15 pages, docs/ matches site/`.
   `wc -w dist/draft-rapp-ammp-00.txt` is 47718.
2. **Where the core path and the -00 name are hardcoded** (read the sources):
   - `draft/Makefile`: `NAME := draft-rapp-ammp-00`, `SRC`, `OUT`, and the `cmp`
     message in `check`. `reproducible` renders only `$(SRC)`.
   - `sync_sources.py`: it defaults XML to `draft/draft-amap.xml`. `source_map()`
     reads `draft/fixtures.toml` and `draft/examples/` from fixed paths. The
     `missing` check requires **every** `schemas/*.schema.json` to have a
     `schema-<name>` block **in the one XML it was given**. Run unchanged on the
     companion, it would report all ten schemas `NOT IN DRAFT` and fail. After
     step 02 the core would fail in the same way for the peer schemas. The check
     has to become a union across the drafts.
   - `check_render.py`: `check_docname()` pins `'draft-rapp-ammp-00'`.
     `check_roster()` **requires** the "N fixtures — V valid and I invalid"
     sentence, which only the core has (Conformance Suite appendix, `app-h`), so
     it would fail on the companion. `EXAMPLES_DIR` is fixed at `draft/examples`.
     The stale-map check in `check_examples()` would fail on the core once
     `directory.json` moves to `draft/peer/examples/` in step 03. `main()`
     accepts exactly one argument.
   - `check_coverage.py`: `SRC` and `COVERAGE` are fixed module constants, and
     it takes no path argument.
   - `normdiff.py`: the head is read from `draft/draft-amap.xml`. The base comes
     from `CANDIDATES`, which falls back to old `dist/` names for refs that
     predate the canonical XML, and it calls `sys.exit` if none exists.
   - `normative.py`: no path, nothing to change. `in_coverage_scope()` puts
     `sec-3`..`sec-10`, `sec-directory`, `sec-roster` and `sec-peer*` in scope.
     The same function serves the companion, because the text moving there keeps
     those anchors.
   - `preflight.sh`: no draft path. No change needed.
3. **xml2rfc 3.34.1 on a companion skeleton.** I built a test skeleton in the
   scratchpad: front matter copied from the core, a section and an appendix with
   only a `<name>`, an inline `<reference>` to the core with `<seriesInfo
   name="Internet-Draft" value="draft-rapp-ammp-01"/>`, and RFC 2119 and 8174
   copied from the core. `xml2rfc --v3 --no-network --text` rendered it with exit
   0. The only warnings were the two the core already gets: `Setting
   consensus="true" for IETF STD document`, and `The document date ... is more
   than 3 days away from today's date`. Neither is fatal. Empty sections render
   as headings. `normative.extract()` on that skeleton returned only the sentence
   I had injected into `sec-peer`, so the BCP 14 boilerplate is excluded as
   expected.
4. **The core's docName change touches nothing normative.** I changed only line 11
   (`docName`) and line 20 (`seriesInfo value`) in a scratch copy and rendered
   it. `diff dist/draft-rapp-ammp-00.txt <scratch>.txt` differs at exactly one
   line, line 12: `draft-rapp-ammp-00` → `draft-rapp-ammp-01`. `normative.extract`
   gives 325 sentences, identical before and after.
   **Dead end:** a global replace of `draft-rapp-ammp-00` is wrong. The string
   also occurs at lines 6765, 6904, 6919 and 7028 in the Historical Background
   appendix, where it names the -00 as history and must stay.
5. **normdiff against a base without the companion.** `git show
   origin/main:draft/peer/draft-ammp-peer.xml` exits 128. Today that would end
   in `sys.exit` if it went through `at_ref`. The companion must be handled as
   "absent at base: no sentences there".
6. **CI** (`.github/workflows/gates.yml`) runs `python3 fixtures/validate.py`,
   `make -C draft`, `git diff --exit-code -- dist/`, `make -C draft
   reproducible`, and `python3 draft/tools/normdiff.py "origin/<base_ref>"`. All
   five keep working if the Makefile targets keep their names and `normdiff.py`
   keeps "one positional BASE, default origin/main". So no workflow change is
   needed.
   **Caveat:** `git diff --exit-code -- dist/` does not see *untracked* files. A
   new rendering that is never committed would pass CI. The verifier must check
   `git status` for `dist/` (Acceptance A3).
7. **Who else names the -00 rendering** (`grep -rn ammp-00`, outside `.git`,
   `docs/`, `dist/`):
   - Must change in this step, because they name the file in `dist/`:
     `CONFORMANCE.md` lines 8, 41 and 70; `README.md` lines 17, 138 and 145;
     `CLAUDE.md` lines 57 and 86; `draft/README.md`; `WORKFLOWS.md` line 196;
     `SANDY-FEATURE.md` line 80.
   - Must stay, because they name the posted -00 as a fact or as history:
     `CLAUDE.md` lines 42 and 344; `CONSUMERS.md` line 35; `draft/coverage.toml`
     comments and notes; `site/src/*.html` (public pages about the posted -00,
     where -01 is not posted); the Historical Background appendix.
   - `site/build_site.py` reads nothing from `dist/` (I read its file I/O), so
     the site needs no rebuild.
   - `feature.json` mounts `dist` as a directory, not a filename, so it needs no
     change.
8. **`.gitignore`** ignores `dist/*.html` and `dist/*.pdf` by glob, so it already
   covers the new names. No change needed.
9. **No `rsync`** on this machine. Use `tar` to make the scratch copies for the
   break tests (section 7).
10. `fixtures.toml`'s `[policy]` table (`max_inline`, `min_inline`) is read by no
    tool (`grep` over `draft/tools` and `fixtures/*.py`). The companion's
    `fixtures.toml` does not need it.

## 3. Files

| File | Change | Purpose |
|---|---|---|
| `draft/draft-amap.xml` | edit two attribute values | docName and seriesInfo become `draft-rapp-ammp-01` |
| `draft/peer/draft-ammp-peer.xml` | **new** | companion skeleton, `draft-rapp-ammp-peer-00` |
| `draft/peer/coverage.toml` | **new** | header comment only; no `[[sentence]]` entries |
| `draft/peer/fixtures.toml` | **new** | header comment only; no `[[fixture]]` entries |
| `draft/tools/drafts.py` | **new** | the one list of drafts, and where each draft's sibling files are |
| `draft/tools/sync_sources.py` | edit | takes one or more XML paths; per-draft maps; schema check across drafts |
| `draft/tools/check_render.py` | edit | takes XML, `--docname`, optional `--roster`; per-draft examples |
| `draft/tools/check_coverage.py` | edit | takes XML; uses the sibling `coverage.toml` |
| `draft/tools/normdiff.py` | edit | reports every draft; a draft absent at BASE has no sentences there |
| `draft/Makefile` | edit | builds, checks and reproduces both drafts; guards against stale renderings in `dist/` |
| `dist/draft-rapp-ammp-00.xml`, `.txt` | **delete** (`git rm`) | the -00 is on the Datatracker and in git |
| `dist/draft-rapp-ammp-01.xml`, `.txt` | **new, generated** | by `make -C draft` |
| `dist/draft-rapp-ammp-peer-00.xml`, `.txt` | **new, generated** | by `make -C draft` |
| `draft/README.md` | edit | layout, build outputs, the two drafts |
| `README.md` | edit | rendering names; the -01 is in progress; the companion |
| `CLAUDE.md` | edit | version table and the gate list name both renderings |
| `CONFORMANCE.md` | edit | the three `dist/draft-rapp-ammp-00.txt` → `-01.txt` |
| `WORKFLOWS.md` | edit | the dist-copy bullet names both drafts |
| `SANDY-FEATURE.md` | edit | line 80, rendering name |

Nothing under `schemas/`, `fixtures/`, `spec/`, `site/`, `docs/`, `.github/`,
`.claude/`, or in `revision/PLAN.md` / `revision/COUNT.jsonl` changes.
`revision/ledger.md` gains no rows.

## 4. Text changes

### 4.1 Core: `draft/draft-amap.xml`

Change exactly two attribute values, and nothing else:

- line 11, `<rfc ... docName="draft-rapp-ammp-00"` → `docName="draft-rapp-ammp-01"`
- line 20, `<seriesInfo name="Internet-Draft" value="draft-rapp-ammp-00"/>` →
  `value="draft-rapp-ammp-01"`

Leave the `<date>` (2026-10-21) unchanged (Deviation 8.2). Leave every other
occurrence of `draft-rapp-ammp-00` alone (Finding 4).

### 4.2 Companion: `draft/peer/draft-ammp-peer.xml` (new)

Copy these from the core **byte for byte**:

- the XML declaration and the `<!DOCTYPE rfc [...]>` entity block (core lines
  1–7);
- the `<rfc>` attributes: `xmlns:xi`, `ipr="trust200902"`, `category="std"`,
  `submissionType="IETF"`, `tocInclude="true"`, `sortRefs="true"`,
  `symRefs="true"`, `version="3"`. The only one that differs is
  `docName="draft-rapp-ammp-peer-00"`;
- both `<author>` elements (D. Rapp, T. Adams), each with its organization and
  email;
- `<date year="2026" month="October" day="21"/>`;
- the two `<note>`s ("About This Draft"; "Discussion Venues" with
  `removeInRFC="true"`).

The new content follows. Wording may be lightly edited, but these conditions
hold. There is no RFC 2119 keyword in capitals anywhere except the BCP 14
boilerplate. There are no host paths. No product other than AMMP is named.

- `<title abbrev="AMMP Peer-Origin Profile">The Peer-Origin Profile for the Agent
  Mediated Messaging Protocol (AMMP)</title>`
- `<seriesInfo name="Internet-Draft" value="draft-rapp-ammp-peer-00"/>`
- `<abstract>`: one paragraph. "This document specifies an optional profile of
  the Agent Mediated Messaging Protocol (AMMP). The profile gives agent-to-agent
  traffic within one principal its own tree. It also specifies the Peer
  Directory and the Fleet Roster, and how a runtime signs and verifies that
  traffic when it travels between hosts as mail. It extends the core AMMP
  specification and changes nothing in it for an implementation that does not
  support the profile."
- `<middle>`, in this order. The anchors are load-bearing: steps 02 and 03
  replace each shell with the -00 section that has the same anchor, and
  `normative.in_coverage_scope()` already covers `sec-directory`, `sec-roster`
  and `sec-peer*`.
  1. `<section anchor="sec-intro">` "Introduction": one or two paragraphs
     saying that this document extends AMMP `<xref target="AMMP"/>`, uses its
     terms, Volume layout, document shapes and conformance classes, and
     defines a profile that an implementation may choose to support.
  2. `<section anchor="sec-conventions">` "Conventions and Terminology": the
     BCP 14 paragraph copied verbatim from the core's `sec-2` first `<t>`, with
     its `<xref target="RFC2119"/> <xref target="RFC8174"/>`.
  3. `<section anchor="sec-directory">` "The Peer Directory"
  4. `<section anchor="sec-roster">` "The Fleet Roster"
  5. `<section anchor="sec-peer">` "The Peer-Origin Profile (Optional)"
  6. `<section anchor="sec-security">` "Security Considerations"
  7. `<section anchor="sec-iana">` "IANA Considerations"

  Shells 3–7 each hold one non-normative placeholder `<t>`, for example: "This
  section will carry the text of the section of the same name in
  <xref target="AMMP"/>." The sentence has no keyword in capitals.
- `<back>`:
  - `<references anchor="sec-normative-references">` "Normative References",
    containing:
    - `<reference anchor="AMMP" target="https://datatracker.ietf.org/doc/draft-rapp-ammp/">`
      with `<front>`: the title "The Agent Mediated Messaging Protocol (AMMP)",
      both authors (initials, surname, fullname, organization; no email
      needed), and `<date year="2026" month="October" day="21"/>`. After the
      `<front>`: `<seriesInfo name="Internet-Draft" value="draft-rapp-ammp-01"/>`.
    - the core's `RFC2119` and `RFC8174` `<reference>` elements, copied
      verbatim from the core's normative references (core lines ~4069–4088).

    Add no empty informative-references section.
  - appendix shells, each with one placeholder `<t>` as above:
    `<section anchor="app-f">` "Peer-Origin Profile Schemas",
    `<section anchor="app-directory">` "Peer-Directory Schema",
    `<section anchor="app-roster">` "Fleet-Roster Schema".

The skeleton contains **no** JSON `<sourcecode>` block, and **no** `xi:include`
or external entity.

### 4.3 `draft/peer/coverage.toml` and `draft/peer/fixtures.toml` (new)

Each is a header comment only. Model them on the core files' headers, adapted:

- `coverage.toml`: it classifies the normative sentences in the companion's
  protocol sections (`sec-directory`, `sec-roster`, `sec-peer*`, as
  `normative.in_coverage_scope` defines them). It is enforced by
  `check_coverage.py draft/peer/draft-ammp-peer.xml`. It has no baseline:
  every entry is classified. Sentences moving from the core bring their entries
  with them, keyed by the same id.
- `fixtures.toml`: the same format and rules as `draft/fixtures.toml`, read by
  `sync_sources.py` for the companion. It has no entries yet.

### 4.4 `draft/tools/drafts.py` (new)

A small stdlib module, the single place the drafts are listed:

```python
REPO = Path(__file__).resolve().parent.parent.parent
CORE = REPO / "draft" / "draft-amap.xml"
PEER = REPO / "draft" / "peer" / "draft-ammp-peer.xml"
DRAFTS = (CORE, PEER)
def coverage_toml(xml): return Path(xml).resolve().parent / "coverage.toml"
def fixtures_toml(xml): return Path(xml).resolve().parent / "fixtures.toml"
def examples_dir(xml):  return Path(xml).resolve().parent / "examples"
def rel(xml):           return Path(xml).resolve().relative_to(REPO).as_posix()
```

The docstring says this. Every file beside a draft's XML (coverage, fixtures,
examples) belongs to that draft. The docName is the Makefile's, which passes it
to `check_render.py`.

### 4.5 `draft/tools/sync_sources.py`

- CLI: `sync_sources.py [XML ...] [--write] [--repo=DIR]`. With no XML it uses
  every existing file in `drafts.DRAFTS`.
- `source_map(repo, xml)`: schemas from `repo/schemas` (shared); fixtures from
  `drafts.fixtures_toml(xml)` if the file exists (otherwise none); examples from
  `drafts.examples_dir(xml)` if it exists.
- For each draft: unmapped blocks, differing blocks, and listed fixtures with
  no block **in that draft** are errors, reported with the draft's relative path.
  `--write` rewrites that draft.
- Across the drafts given: each `schema-<name>` must have a block in **at least
  one** of them, or the run reports `NOT IN ANY DRAFT: schema-<name>`. A schema
  may appear in more than one draft. Each copy must match.
- Keep the fold and render functions byte-identical. They are not part of this
  step.
- The output is one summary line per draft, plus the schema line. The exit code
  rules are as before.
- Update the docstring to match.

### 4.6 `draft/tools/check_render.py`

- CLI with `argparse`: `check_render.py XML --docname NAME [--roster]`.
- `check_docname(root, expected)` compares against `--docname`. It no longer
  holds a literal name.
- `check_roster` runs only with `--roster`, which the Makefile passes for the
  core only. Its behaviour when it runs is unchanged.
- `check_examples(xml)`: validate the `*.json` files in
  `drafts.examples_dir(xml)` against `EXAMPLE_SCHEMAS`, which is unchanged. The
  stale-entry check reports a map name only if **no** existing draft's examples
  directory holds that file. That way `directory.json` can move to
  `draft/peer/examples/` in step 03.
- Checks 1, 4, 5 and 6 are unchanged. Update the docstring: remove the `(D9)`
  remark and the `-00` file name, and describe the parameters.

### 4.7 `draft/tools/check_coverage.py`

- CLI: `check_coverage.py [XML] [--emit]`. XML defaults to `drafts.CORE`.
  Coverage is `drafts.coverage_toml(xml)`.
- The summary line names the draft:
  `check_coverage (draft/peer/draft-ammp-peer.xml): N normative sentences in
  scope: ...`. The FAILED hint names the right `coverage.toml` and the `--emit`
  command with the XML argument.
- The rules (classes, stale, baseline-only unclassified) are unchanged.

### 4.8 `draft/tools/normdiff.py`

- CLI: `normdiff.py [BASE] [--draft XML]...`. BASE is unchanged (one positional,
  default `origin/main`), so CI's call still works. With no `--draft`, it reports
  every draft in `drafts.DRAFTS` that exists in the working tree.
- For each draft, the head is that file in the working tree. The base is
  `git show BASE:<rel path>`. **For the core only**, keep the existing
  `CANDIDATES` fallback chain for refs that predate the canonical XML.
- If a draft is absent at BASE, print a line saying so ("`draft/peer/...` does not
  exist at BASE: every normative sentence in it is new") and diff against an
  empty list. Do not exit.
- One `## Normative diff: <rel path>: <BASE> (<base path>) → working tree`
  heading per draft. The body format is unchanged. Exit 0 unless git itself
  fails.

### 4.9 `draft/Makefile`

- Variables: `CORE_NAME := draft-rapp-ammp-01`, `CORE_SRC`, `CORE_OUT`;
  `PEER_NAME := draft-rapp-ammp-peer-00`,
  `PEER_SRC := $(REPO)/draft/peer/draft-ammp-peer.xml`, `PEER_OUT`.
- `all: preflight $(CORE_OUT).xml $(CORE_OUT).txt $(PEER_OUT).xml $(PEER_OUT).txt check`.
  Use explicit copy and render rules for each draft, the same as today's rules.
  Keep the long comment on why the `.xml` copy is guarded by `check`.
- `check` depends on both `.xml` copies, and does the following:
  - a `cmp` for each draft, each with its own message naming its source;
  - **a stale-rendering guard:** if any `dist/*.xml` or `dist/*.txt` is not one of
    the four expected files, fail with a message saying that `dist/` holds a
    rendering the build does not produce, to be removed with `git rm`;
  - `sync_sources.py $(CORE_SRC) $(PEER_SRC)`;
  - `check_render.py $(CORE_SRC) --docname $(CORE_NAME) --roster` and
    `check_render.py $(PEER_SRC) --docname $(PEER_NAME)`;
  - `check_coverage.py $(CORE_SRC)` and `check_coverage.py $(PEER_SRC)`;
  - `validate.py`, as now.
- `sync`: `sync_sources.py --write`, which defaults to both drafts.
- `reproducible`: render each source twice and `cmp` the two renderings. Print
  `reproducible: identical (<name>)` for each.
- `formats`, `html`, `pdf`, `clean`: cover both drafts.
- `diff`: stays on the core. A comment says so.
- `normdiff`: unchanged, because its default now covers both drafts.
- Update the header comment: two drafts, two pairs of committed renderings.

### 4.10 Documentation

Keep each change to what the rename and the second draft force. Do not rewrite
the surrounding text.

- **`draft/README.md`**
  - §0 layout: add `peer/` (the companion source with its own `coverage.toml`
    and `fixtures.toml`, and later `examples/`).
  - §1: "The build renders" names both pairs of renderings.
  - §2: "Never edit `dist/draft-rapp-ammp-01.xml`" (and the companion's copy).
    The anchor table applies per draft. A draft's fixtures and examples are the
    ones beside it. A schema block may sit in either draft, but in at least one.
  - §3: the gates run for each draft. The companion has its own coverage file
    with no baseline.
  - §5: the committed renderings by name.
  - §6, the counsel history: unchanged, except one sentence. It notes that the
    companion carries the core's front matter, and that its counsel review is
    deferred (D10).
- **`README.md`**
  - Line 17: keep "Current revision: `draft-rapp-ammp-00`" as the posted
    revision. Add one sentence: the source here is being revised toward
    `draft-rapp-ammp-01`, with a companion `draft-rapp-ammp-peer-00`, and
    neither is posted.
  - Repository listing (around lines 131–142): add `draft/peer/`. `dist/` names
    `draft-rapp-ammp-01.txt` and the companion.
  - Line 145: read it as `dist/draft-rapp-ammp-01.txt`.
- **`CLAUDE.md`**
  - Version table: leave the Document row about the posted -00. Add a row,
    "Working source (rev-01)": `draft-rapp-ammp-01` (core), and
    `draft-rapp-ammp-peer-00` (companion skeleton at
    `draft/peer/draft-ammp-peer.xml`), neither posted.
  - The gate list: the byte comparison covers `dist/draft-rapp-ammp-01.xml` and
    `dist/draft-rapp-ammp-peer-00.xml`; the coverage gate runs for each draft
    against its own `coverage.toml`.
  - Leave lines 42 and 344 alone.
- **`CONFORMANCE.md`**: replace `dist/draft-rapp-ammp-00.txt` with
  `dist/draft-rapp-ammp-01.txt` at lines 8, 41 and 70. Nothing else. Step 05
  adds the companion and the guide.
- **`WORKFLOWS.md`** line 196: "The dist copies: `dist/draft-rapp-ammp-01.xml`
  and `dist/draft-rapp-ammp-peer-00.xml` must equal their sources byte for byte".
- **`SANDY-FEATURE.md`** line 80: `draft-rapp-ammp-00.txt` → `draft-rapp-ammp-01.txt`.

## 5. Proposed ledger

None. This step changes no normative sentence. The core's only XML change is two
front-matter attributes (Finding 4). The companion has no sentence with an RFC
2119 keyword except the BCP 14 boilerplate, which `normative.py` excludes.
`revision/ledger.md` gains no rows, and the verifier confirms that with normdiff
(A4).

## 6. Acceptance

Brief criteria first (B), then my own (A). `$S` is a scratch directory outside the
repository.

| # | Criterion | Check |
|---|---|---|
| B1 | The gate passes | `python3 fixtures/validate.py && make -C draft` exits 0. The output shows `121 fixtures checked, 0 unexpected`, the peer-signed line with `0 unexpected`, two `check_render: OK`, and two `check_coverage` lines: core `295 ... OK`, companion `0 normative sentences in scope ... OK`. |
| B2 | `make -C draft reproducible` passes | exit 0, with `reproducible: identical` printed once for each draft. |
| B3 | `dist/` matches the build | After `make -C draft`: `ls dist/*.xml dist/*.txt` lists exactly `draft-rapp-ammp-01.{txt,xml}` and `draft-rapp-ammp-peer-00.{txt,xml}`. `cmp draft/draft-amap.xml dist/draft-rapp-ammp-01.xml` and `cmp draft/peer/draft-ammp-peer.xml dist/draft-rapp-ammp-peer-00.xml` both succeed. A second `make -C draft` leaves `git status --porcelain -- dist/` unchanged from the first. |
| B4 | `normdiff.py origin/main` reports no normative change in the core | `python3 draft/tools/normdiff.py origin/main` exits 0. The core section says `No normative sentence was added, removed or changed.`. The companion section says the file is absent at `origin/main`, and has no added sentences. |
| B5 | Breaking the companion fails `make -C draft` | In a scratch copy (below): (a) a `<t>A Runtime MUST frobnicate.</t>` inserted in the companion's `sec-peer` makes `make -C $S/copy/draft` exit non-zero with `UNCLASSIFIED (sec-peer)` from the companion's coverage check; (b) a changed companion `docName` fails `check_render`; (c) an edit only to `$S/copy/dist/draft-rapp-ammp-peer-00.xml` fails the `cmp`; (d) an entry in `$S/copy/draft/peer/fixtures.toml` with no block in the companion fails `sync_sources` (`NOT IN DRAFT`). |
| B6 | CI needs no workflow change | `git diff rev-01 --stat -- .github` is empty, and every command in `gates.yml` (Finding 6) runs green locally. The last one is `python3 draft/tools/normdiff.py origin/main`, which exits 0. |
| A1 | The core differs only in docName | `git diff rev-01 -- draft/draft-amap.xml` changes exactly two lines (11 and 20). `diff <(git show rev-01:dist/draft-rapp-ammp-00.txt) dist/draft-rapp-ammp-01.txt` differs only at line 12. |
| A2 | The -00 renderings left `dist/` | `git status --porcelain -- dist/` shows `D` for both `draft-rapp-ammp-00` files and the four new files as added or untracked (to be committed), and nothing else. |
| A3 | New renderings are not left out of the commit | The orchestrator's commit includes all four `dist/` files. Before the commit, `git status --porcelain -uall -- dist/ draft/peer/ draft/tools/drafts.py` lists them all. (CI's `git diff` cannot see untracked files: Finding 6.) |
| A4 | The ledger is untouched | `git diff rev-01 -- revision/ledger.md` is empty, and B4's normdiff shows nothing to record. |
| A5 | The companion front matter equals the core's | A Python check with `xml.etree` shows that `ipr`, `category`, `submissionType` and the `<author>` elements (fullname, initials, surname, organization, email) are equal in both files. `docName` and `seriesInfo` read `draft-rapp-ammp-peer-00`. |
| A6 | The companion cites the core normatively | `grep -n 'draft-rapp-ammp-01' dist/draft-rapp-ammp-peer-00.txt` hits inside "Normative References", and the Introduction contains `[AMMP]`. |
| A7 | The companion has its shells | The companion XML has section anchors `sec-intro`, `sec-conventions`, `sec-directory`, `sec-roster`, `sec-peer`, `sec-security`, `sec-iana`, `app-f`, `app-directory`, `app-roster`, and no JSON `<sourcecode>`. |
| A8 | The schema check is a union | Passing state: the companion has no `schema-*` block and `sync_sources` passes. In the scratch copy, deleting the core's `schema-roster` figure makes `sync_sources` report `NOT IN ANY DRAFT: schema-roster` and fail. |
| A9 | The docs were updated | `grep -n 'ammp-00\.\(txt\|xml\)' README.md CLAUDE.md CONFORMANCE.md draft/README.md WORKFLOWS.md SANDY-FEATURE.md draft/Makefile draft/tools/*.py` returns no hit, except `normdiff.py`'s historical `CANDIDATES` fallback and its docstring. |
| A10 | The step stays inside its scope | `git diff rev-01 --stat` touches only the files in section 3. Nothing under `schemas/ fixtures/ spec/ site/ docs/ .github/ .claude/` changes. `python3 site/build_site.py --check` still passes. |
| A11 | Posture | `grep -rnE '/home/\|/Users/' draft/peer/ draft/tools/drafts.py` returns nothing. `check_render` passes on both drafts (host-path and identifier check). |

## 7. Verification

```sh
cd <repo root>
python3 fixtures/validate.py && make -C draft          # B1
make -C draft reproducible                             # B2
ls dist/; cmp draft/draft-amap.xml dist/draft-rapp-ammp-01.xml && \
  cmp draft/peer/draft-ammp-peer.xml dist/draft-rapp-ammp-peer-00.xml   # B3
git status --porcelain -uall -- dist/ draft/           # A2, A3
python3 draft/tools/normdiff.py origin/main            # B4, B6
python3 draft/tools/normdiff.py HEAD                   # verifier's standard run
git diff rev-01 -- draft/draft-amap.xml                # A1
diff <(git show rev-01:dist/draft-rapp-ammp-00.txt) dist/draft-rapp-ammp-01.txt   # A1
git diff rev-01 --stat; git diff rev-01 --stat -- .github .claude spec schemas fixtures site docs   # A10, B6
python3 site/build_site.py --check                     # A10
wc -w dist/*.txt

# B5 / A8: break tests in a scratch copy (tar, since rsync is absent)
S=$(mktemp -d); mkdir $S/copy
tar --exclude=.git -cf - . | tar -xf - -C $S/copy
cp -a $S/copy $S/pristine          # one fresh copy per test: restore from it
# (a) unclassified normative sentence in the companion
sed -i 's|<section anchor="sec-peer">\(.*\)|&\n<t>A Runtime MUST frobnicate.</t>|' $S/copy/draft/peer/draft-ammp-peer.xml
#     (or insert the <t> by hand just after the sec-peer <name>)
make -C $S/copy/draft; echo "exit=$?"   # expect non-zero, UNCLASSIFIED (sec-peer)
# (b) docName, (c) dist copy edit, (d) fixtures.toml entry, A8 schema removal:
#     restore $S/copy from $S/pristine between cases, make one change, and expect a non-zero exit
rm -rf $S
```

The verifier must not modify tracked files in the repository. All break tests
run in `$S`.

## 8. Deviations

- **8.1 The companion repeats the core's author list (operator awareness).** The
  brief asks for this. CLAUDE.md treats an author list as a rights statement,
  and D10 defers the companion's counsel review. The skeleton copies the core's
  authors as they stand. Nothing is submitted. The operator confirms the list
  before the companion is posted.
- **8.2 The core's date stays 2026-10-21 (operator awareness).** `draft/README.md`
  says the date is pinned literally and bumped by hand as a deliberate signal.
  This step changes no content, so it leaves the date alone. The companion takes
  the same date, and so does its reference to the core. The editor sets both
  dates when the -01 is submitted. xml2rfc's "more than 3 days away" warning is
  not fatal and already fires on the -00.
- **8.3 A guard added to `make check`: no stale renderings in `dist/`.** The brief
  does not ask for it. It makes "the -00 renderings leave `dist/`" enforced
  rather than remembered. Implementation workspaces read `dist/` through a live
  mount (`CONFORMANCE.md`), so an old rendering left there would be read as
  current. The guard strengthens the gate and does not loosen it.
- **8.4 `drafts.py`, a new shared module.** The brief says the tools "take the
  draft as a parameter". Each tool does take an XML path. `drafts.py` only holds
  the defaults and the sibling-file convention, so they are written in one place
  and not four.
- **8.5 `README.md` and `CLAUDE.md` keep the posted -00 as the "current
  revision"** and add the -01 as work in progress. The -01 is not posted, and
  the site and `CONSUMERS.md` speak about what is public. Neither is changed.

## 9. Out of scope

- Moving any text into the companion (steps 02 and 03), and any informative
  citation of the companion from the core (step 02).
- `draft/peer/examples/` (created in step 03, when `directory.json` moves).
- The companion entry and the `IMPLEMENTING.md` pointer in `CONFORMANCE.md`
  (step 05).
- Historical Background (step 04). Its `draft-rapp-ammp-00` mentions stay.
- A cross-draft "moved" view in `normdiff.py`. Step 02 can pair a core removal
  with a companion addition by sentence id, if its planner wants a script for
  its `move` rows.
- A possible CI hardening: failing on untracked files in `dist/` after the
  build. That is a `.github/` change. If wanted, it is a later host action and
  not part of this step.
- The `coverage.toml` baseline, `CONSUMERS.md`, `site/`, and the date bump.
