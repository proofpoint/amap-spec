# Step 21: Reset the wire version to `"1"` (#25)

**The step can be planned as briefed. Nothing in it changes a decision in
`revision/DESIGN.md` section 2; it carries out D11.** Two items for the
operator, neither blocking (the plan implements the recommendation):

- **Q1, the site's prose (recommended: leave it, as steps 17 to 20 did).**
  `site/src/changelog.html` (the "Wire version" card, line 9, and "the draft
  keeps it", line 20), `glossary.html` (line 32, "currently `"2"`"),
  `implementers.html` (line 144, "currently `"2"`"), `status.html` (the -00
  card) and `ietf.html` (line 98, the -00's open question) say the wire value
  is `"2"`. The site describes the posted -00 throughout (step 17, deviation
  3; step 20, Q2), and `"2"` is true of the -00. The plan changes only what
  feeds the browser validator: the regenerated schemas and the validator's
  placeholder text (`site/src/validator.html` line 38), which would otherwise
  show a value the validator now rejects. *Other option:* rewrite the four
  present-tense sentences to `"1"` now. Then the site mixes -00 and -01
  facts on one page (the changelog's "Where versions stand" cards name the
  -00 as the current draft). Either way the site needs a refresh when the -01
  is posted; `revision/PLAN.md`'s "At promotion to `main`" does not list one,
  and the operator may want to add it.
- **For the operator to know (no decision asked).** The -00's Versioning
  section kept `"2"` because pre-IETF implementations (contract 1.x) used
  `"1"` for an older shape, and reuse "would give one major two meanings".
  D11 accepts that cost. After this step a document in the contract-1.x shape
  that carries `"1"` passes the version check and is then judged by the
  schemas: a Notice in that shape is dropped as malformed rather than refused
  by version. The plan removes the rationale paragraph as the brief says and
  does not add a sentence about the 1.x shape, which no implementation
  listed in `CONSUMERS.md` still uses.

The whole plan was prototyped in a scratch worktree of this branch (removed
afterwards). With every change in section 4 applied: `fixtures/validate.py`
reported **133 fixtures checked, 0 unexpected** and **137 signed peer cases
and 10 MIME cases checked, RFC 8032 vectors ok, 0 unexpected**; `make -C
draft` exited 0; `normdiff HEAD` showed 1 changed sentence in the core and
none in the companion; the browser validator reported `AGREE` (133); and
`python3 site/build_site.py --check` printed `docs/ matches site/`. The core
changes appendix measured **789 words** (cap 800).

---

## 1. Outcome

`contract_version` is `"1"` everywhere it is a value outside the frozen
`spec/` files: the eight schemas that carry it, every fixture except three,
`draft/peer/examples/directory.json`, the drafts' synced blocks, `dist/`,
the site's validator and `docs/`. The three invalid fixtures that pin a
version refusal carry `"2"` (now a *higher* major) and are renamed
`notice-version-2.json`, `directory-version-2.json` and
`roster-version-2.json`. The core's Versioning section states that this
document defines wire version `"1"` instead of explaining why it is `"2"`;
the -00's open question about the reset is gone; the core's changes appendix
no longer says `contract_version` is still `"2"`, and its "Wire changes"
entry gains a bullet for the reset; the companion's "Changes" gains a short
entry. README, `draft/README.md`, `CONSUMERS.md` and (by the orchestrator)
CLAUDE.md follow. Fixture counts do not change (133: 47 valid, 86 invalid).

## 2. Findings

What I checked, and how.

1. **Where `"2"` is a `contract_version` value.** `grep -rn` over the tree.
   Schemas: `{ "const": "2" }` on one line in `binding-record`,
   `deliver-notice`, `inbound-message`, `peer-notice`, `result`,
   `submit-request`; split over two lines (`"contract_version": {` then
   `"const": "2"` on the next line, 6-space indent) in `directory` and
   `roster`. `peer-statement` and `peer-control` have no `contract_version`
   (they carry `v`, which D12 keeps at 1). No other `"2"` occurs in any
   schema. Fixtures: every file in `fixtures/valid/` and `fixtures/invalid/`
   that carries the member has `"contract_version": "2"` exactly in that
   spelling (one space after the colon), except the three `*-version-1`
   files (which carry `"1"`) and `invalid/request-version-absent.json`
   (none). `fixtures/peer-signed/` has no `contract_version` anywhere
   (`grep -rln` empty), so its cases need no regeneration. The only draft
   example is `draft/peer/examples/directory.json` (`drafts.examples_dir`;
   `check_render.py`'s `EXAMPLE_SCHEMAS` names only it), and
   `check_render.py` validates it against the schema, so it must change or
   the gate fails.
2. **No other `"2"` in fixtures or schemas.** `grep -rn '"2"'` over
   `fixtures/valid`, `fixtures/invalid`, `draft/peer/examples` and `schemas`
   finds only `contract_version` values, so a literal replacement of
   `"contract_version": "2"` is safe.
3. **Invalid fixtures still fail for the same reason.** In the prototype I
   called `validate.check_document(name, doc)` on every `invalid/` fixture
   before and after, with digits masked and the `version-1`/`version-2` names
   normalised: the error lists were identical. Leaving any invalid fixture at
   `"2"` would make it fail on the `const` instead of the rule it pins, so
   *every* fixture must change, not only the valid ones.
4. **`validate.py` has no version logic.** `grep -n version` finds nothing in
   `fixtures/validate.py` or `fixtures/peer-signed/*.py`; the refusal is the
   schema's `const`, so no tool changes.
5. **No tool or listed fixture names the version fixtures.** Neither
   `draft/fixtures.toml` nor `draft/peer/fixtures.toml` lists them;
   `draft/tools/*` does not name them. They are named in:
   `draft/draft-amap.xml` line 1672 (a normative sentence, `sec-10-3`),
   `draft/coverage.toml` (four entries), `draft/peer/coverage.toml` (two
   entries), and the companion's Conformance Suite table
   (`draft/peer/draft-ammp-peer.xml` lines 2976 and 3066). `spec/contract.md`
   names `notice-version-1` and stays (frozen).
6. **Coverage re-key.** Renaming the fixture inside the `sec-10-3` sentence
   changes its id: `check_coverage.py` reported `UNCLASSIFIED` for the new
   sentence and `STALE entry 0c898320edc6`; `--emit` gave the new id
   **`0915eb2d7e40`**. No other normative sentence changes: the two table
   cells that say "pinned to `"2"`" (core `sec-10-2` binding-record row;
   companion `sec-peer-conformance` directory row) carry no BCP 14 keyword
   (`normative.py` reads `td` cells, and "optional" there is lower case), and
   the Versioning paragraph and the open question carry none. `normdiff HEAD`
   confirmed one changed sentence in the core, none in the companion.
7. **The coverage note on `6f905975cfe8`** ("A consumer that reads a higher
   major … MUST fail closed") says "the fixture carries major 1". After the
   step the fixture carries `"2"`, which is now a *higher* major, so it pins
   that sentence more exactly than before; the note is updated.
8. **Word counts.** Today the core changes appendix is 762 words by step
   20's method (section 7, command 6); the prototype brings it to **789**.
   A first draft of the new bullet that also said "which settles an open
   question of the -00" reached 797: do not add that clause. The core is
   20,578 → about 20,516 words; the companion 20,248 → about 20,273.
9. **`make -C draft sync`** rewrites the schema and fixture blocks in both
   drafts (6 in the companion; 12 blocks mapped in the core); never edit those
   blocks by hand.
10. **The site.** `site/tools/gen_validator_schemas.mjs` embeds every schema
    and five fixtures; after it, `node site/tools/test_validator.mjs` printed
    `133 fixtures checked, 0 unexpected` and `AGREE`. `build_site.py` copies
    `schemas/` into `docs/schemas/`, so `docs/` must be rebuilt or `--check`
    fails. `build_site.py --check` is not in CI (`.github/workflows/gates.yml`
    runs `validate.py`, `make -C draft`, the `dist/` diff, `reproducible` and
    normdiff), so the verifier must run it.
11. **README and CLAUDE.md counts.** Both say 133 fixtures, and CLAUDE.md
    "47 valid, 86 invalid" and "137 signed peer cases"; the gate prints the
    same today and after the step. No count changes. (The system context's
    copy of CLAUDE.md showed older numbers, 121 and 114; the file on disk has
    133 and 137, and the CLAUDE.md edits below are written against the file.)
12. **`CONFORMANCE.md`, `IMPLEMENTING.md`, `SECURITY.md`, `CONTRIBUTING.md`,
    `WORKFLOWS.md`** mention no wire value (`grep -n -i 'version\|"2"'`):
    nothing to change. `SECURITY.md` line 16 ("the wire major is
    `contract_version` in every document") stays true.
13. **The Versioning rule still reads correctly with a lower number.** It
    compares majors as integers and refuses absent, lower or higher; "When the
    wire major changes" asks for a *new* major, not a larger one. A -00
    consumer refuses `"1"` (lower), a -01 consumer refuses `"2"` (higher). No
    sentence of `sec-10-1` needs to change beyond the paragraph replaced.

Dead ends to avoid:
- Do not regenerate `fixtures/peer-signed/` (no `contract_version` there).
- Do not edit `dist/` or `docs/` by hand, or the synced JSON blocks.
- Do not touch `spec/` (frozen) or the `revision/steps/*` plans of earlier
  steps, which quote `"2"` as history.
- Do not add the "settles an open question" clause (word cap).

## 3. Files

| File | Purpose |
|---|---|
| `schemas/{binding-record,deliver-notice,inbound-message,peer-notice,result,submit-request}.schema.json` | `{ "const": "2" }` → `{ "const": "1" }` |
| `schemas/{directory,roster}.schema.json` | the `"const": "2"` line under `"contract_version": {` → `"const": "1"` |
| `fixtures/valid/*.json`, `fixtures/invalid/*.json` | `"contract_version": "2"` → `"contract_version": "1"` (every file that has it) |
| `fixtures/invalid/notice-version-1.json` → `notice-version-2.json` | `git mv`; value `"1"` → `"2"`; `"notice_id": "n-version-1"` → `"n-version-2"` |
| `fixtures/invalid/directory-version-1.json` → `directory-version-2.json` | `git mv`; value `"1"` → `"2"` |
| `fixtures/invalid/roster-version-1.json` → `roster-version-2.json` | `git mv`; value `"1"` → `"2"` |
| `draft/peer/examples/directory.json` | `"contract_version": "2"` → `"1"` |
| `draft/draft-amap.xml` | Sections 4.1 to 4.5; the JSON blocks by `make -C draft sync` |
| `draft/peer/draft-ammp-peer.xml` | Sections 4.6 to 4.8; the JSON blocks by sync |
| `draft/coverage.toml` | Fixture renames, one re-key, two notes (section 4.9) |
| `draft/peer/coverage.toml` | Two fixture renames (section 4.9) |
| `dist/draft-rapp-ammp-01.{xml,txt}`, `dist/draft-rapp-ammp-peer-00.{xml,txt}` | Regenerated by `make -C draft` |
| `site/assets/validator-schemas.js` | Regenerated by `node site/tools/gen_validator_schemas.mjs` |
| `site/src/validator.html` | Line 38, the placeholder (section 4.10) |
| `docs/*` | Regenerated by `python3 site/build_site.py` |
| `README.md` | One sentence (section 4.11) |
| `draft/README.md` | Line 36 (section 4.11) |
| `CONSUMERS.md` | One sentence (section 4.11) |
| `revision/ledger.md` | Row 21-1 (section 5) |

Not touched: `spec/` (frozen); `CONFORMANCE.md`, `IMPLEMENTING.md`,
`SECURITY.md`, `CONTRIBUTING.md`, `WORKFLOWS.md` (finding 12);
`fixtures/validate.py` and `fixtures/peer-signed/` (findings 1 and 4);
`draft/tools/*`; `draft/fixtures.toml`, `draft/peer/fixtures.toml`; the
site's prose pages other than `validator.html` (Q1); `.claude/`, `.github/`;
`revision/PLAN.md` and `revision/COUNT.jsonl` (the orchestrator's);
**`CLAUDE.md`, which the orchestrator edits** (below).

### CLAUDE.md edits, for the orchestrator (operator-approved; the implementer does not make them)

Each old text occurs once in CLAUDE.md as it is on disk now.

1. The version table's wire row (line 62).

   Old:
   ```
   | Wire `contract_version` | **`"2"`** — the draft's Versioning section says why it is not reset to `"1"` |
   ```
   New:
   ```
   | Wire `contract_version` | **`"1"`** in the working source, reset for the -01 (#25); the posted -00 and the implementations built on it use `"2"`, so each side refuses the other's documents by version |
   ```

2. The paragraph under the table (lines 72 to 74).

   Old:
   ```
   two axes: a draft revision is not a wire version, and `"2"` is what goes on
   the wire and what a consumer version-checks.
   ```
   New:
   ```
   two axes: a draft revision is not a wire version, and `"1"` is what goes on
   the wire and what a consumer version-checks (the -00 used `"2"`).
   ```

No fixture count changes (133; 47 valid, 86 invalid; 137 signed peer cases),
and CLAUDE.md names none of the three renamed fixtures, so no other CLAUDE.md
edit is needed. The orchestrator should check after the edits that
`grep -n '"2"' CLAUDE.md` shows only the two new mentions of the -00's value.

## 4. Text changes

Make the mechanical changes first (4.0), then the prose, then
`make -C draft sync`, then `make -C draft`.

### 4.0 Schemas, fixtures, example

```
git mv fixtures/invalid/notice-version-1.json    fixtures/invalid/notice-version-2.json
git mv fixtures/invalid/directory-version-1.json fixtures/invalid/directory-version-2.json
git mv fixtures/invalid/roster-version-1.json    fixtures/invalid/roster-version-2.json
sed -i 's/"contract_version": "2"/"contract_version": "1"/' \
  fixtures/valid/*.json fixtures/invalid/*.json draft/peer/examples/directory.json
sed -i 's/"contract_version": "1"/"contract_version": "2"/; s/"n-version-1"/"n-version-2"/' \
  fixtures/invalid/notice-version-2.json fixtures/invalid/directory-version-2.json \
  fixtures/invalid/roster-version-2.json
sed -i 's/"contract_version": { "const": "2" }/"contract_version": { "const": "1" }/; s/^      "const": "2"$/      "const": "1"/' \
  schemas/*.json
```

(The first `sed` does not touch the three version fixtures, which carry
`"1"`; the second sets them to `"2"`. Check the result: each of the three
files has `"contract_version": "2"`, and no other fixture does.)

### 4.1 Core, `<section anchor="sec-why-ietf">`: remove the open question

Delete this list item (lines 318 to 323) entire, leaving the "Registries"
item as the first:

```
          <li>
            <t><strong>The wire version.</strong> The wire version starts at
<tt>"2"</tt> rather than <tt>"1"</tt>, because implementations already emit and
check <tt>"2"</tt> (<xref target="sec-10-1"/>). Whether to reset it is a fair
question.</t>
          </li>
```

### 4.2 Core, `<section anchor="sec-10-1">` (Versioning): replace the rationale

Replace the paragraph that begins `<t><strong>Why the wire version is
<tt>"2"</tt>.</strong>` and ends `be glad of the community's view on whether a
reset is nonetheless worth its cost.</t>` (lines 1557 to 1564) with:

```
        <t><strong>The current wire version.</strong> This document defines wire
version <tt>"1"</tt>, and its schemas pin <tt>contract_version</tt> to it.</t>
```

Nothing else in `sec-10-1` changes.

### 4.3 Core, `<section anchor="sec-10-2">`: the binding-record row

```
<tt>contract_version</tt> (optional — if present, pinned to <tt>"2"</tt>)
```
→
```
<tt>contract_version</tt> (optional — if present, pinned to <tt>"1"</tt>)
```

### 4.4 Core, `<section anchor="sec-10-3">`: the Connector class

In the second bullet of "Connector conformance class",
`<tt>invalid/notice-version-1.json</tt>, which it MUST refuse by version` →
`<tt>invalid/notice-version-2.json</tt>, which it MUST refuse by version`.
Nothing else in the sentence changes (ledger row 21-1).

### 4.5 Core, `<section anchor="app-history">` (Changes since draft-rapp-ammp-00)

a. In the opening paragraph,
```
Only the last entry below alters the wire; <tt>contract_version</tt> is still
<tt>"2"</tt>.</t>
```
→
```
Only the last entry below alters the wire.</t>
```

b. In the "Wire changes" entry, after the third inner `<li>` (the one ending
`Considerations follow.</t>` and its `</li>`), add a fourth inner item:
```
            <li>
              <t>The wire version is now <tt>"1"</tt>
(<xref target="sec-10-1"/>). The -00 and its implementations used
<tt>"2"</tt> for a shape this document replaces, so each side refuses the
other's documents by version.</t>
            </li>
```
No earlier entry is tightened (Stage 3 convention). Total: 789 of 800 words.

### 4.6 Companion, `<section anchor="sec-peer-conformance">`: the directory row

```
<tt>contract_version</tt> (if present, pinned to <tt>"2"</tt>)</td>
```
→ the same with `<tt>"1"</tt>`.

### 4.7 Companion, `<section anchor="app-h">` (Conformance Suite) table

`<tt>invalid/directory-version-1.json</tt>` → `<tt>invalid/directory-version-2.json</tt>`
and `<tt>invalid/roster-version-1.json</tt>` → `<tt>invalid/roster-version-2.json</tt>`.
The rows stay where they are; the table's alphabetical order is unchanged.

### 4.8 Companion, `<section anchor="app-history">` (Changes)

The appendix says the moved content is carried "with their requirements
unchanged except as listed below", so the value change needs an entry. Insert
before the item that begins `<t><strong>Schema descriptions.</strong>`:
```
        <li>
          <t><strong>Wire version.</strong> The Peer Notice, the Peer Directory
and the Fleet Roster carry <tt>contract_version</tt> <tt>"1"</tt>, the wire
version <xref target="AMMP"/> now defines; draft-rapp-ammp-00 used
<tt>"2"</tt>.</t>
        </li>
```

### 4.9 Coverage

`draft/coverage.toml`:
- Replace `invalid/notice-version-1.json` with `invalid/notice-version-2.json`
  everywhere (4 occurrences: entries `6f905975cfe8`, `ef6332307067`,
  `981d3850511d`, and `0c898320edc6`'s `fixtures` and `text`).
- Entry `0c898320edc6`: `id` → `"0915eb2d7e40"`; class, fixtures (renamed)
  unchanged; append to its `note`: ` Re-keyed in step 21: the version fixture
  is now invalid/notice-version-2.json, which carries major 2, higher than
  this document's 1.` (`text` then reads as `check_coverage.py --emit`
  prints it, ending `except invalid/notice-version-2.json, which it MUST
  refuse by version instead ().`)
- Entry `6f905975cfe8`: `note` → `"A notice of a higher major is refused; the
  fixture carries major 2, and this document defines 1."`

`draft/peer/coverage.toml`: `invalid/directory-version-1.json` →
`invalid/directory-version-2.json` (entry `c71c1487ada2`) and
`invalid/roster-version-1.json` → `invalid/roster-version-2.json` (entry
`886a1cb31145`). No id changes.

Then `make -C draft sync` and `make -C draft`.

### 4.10 Site

- `site/src/validator.html` line 38:
  `placeholder='{ "contract_version": "2", … }'` →
  `placeholder='{ "contract_version": "1", … }'`.
- `node site/tools/gen_validator_schemas.mjs`, then
  `node site/tools/test_validator.mjs` (must print `AGREE`).
- `python3 site/build_site.py`, then `python3 site/build_site.py --check`.
- No other site page (Q1).

### 4.11 README, draft/README.md, CONSUMERS.md

- `README.md`, after `draft `draft-rapp-ammp-peer-00`; neither is posted.`
  (line 26) add the sentence: `The -01 resets the wire `contract_version` to
  `"1"`.` The -00 sentence above it (wire `"2"`) stays: it describes the -00.
- `draft/README.md` line 36: `The wire `contract_version` is still `"2"`.` →
  `The -01 resets the wire `contract_version` to `"1"`; the -00 used `"2"`.`
- `CONSUMERS.md`, at the end of the paragraph that begins `The pins above are
  dated.` (after `something to re-check.`), add: `The -01, not yet posted,
  resets the wire `contract_version` to `"1"`: a consumer that speaks `"2"`
  refuses its documents by version, so every class above has to move.`

## 5. Proposed ledger

| Id | Section (anchor) | -00 sentence (start) | Outcome | New text, or where the property is stated | Mechanism now lives |
|---|---|---|---|---|---|
| 21-1 | `sec-10-3` (Connector conformance class) | "MUST accept every valid notice-*, message-*, and result-* fixture, … except invalid/notice-version-1.json, which it MUST refuse by version instead ()." (`0c898320edc6`, the step-09 wording, row 09-22) | keep | "… except invalid/notice-version-2.json, which it MUST refuse by version instead ()." (`0915eb2d7e40`). The fixture is renamed because it now carries `"2"`, a higher major than the `"1"` this document defines (D11); the requirement, refuse that fixture by version and drop every other invalid `notice-*` fixture, is unchanged. Re-keyed in `draft/coverage.toml`, `fixture` as before | — |

No other normative sentence is added, removed or changed in either draft
(finding 6). The wire value itself is in the schemas (`const`), which carry
no prose requirement to ledger.

## 6. Acceptance

| # | Criterion | Check |
|---|---|---|
| A1 | (brief) No `"2"` remains as a `contract_version` value outside the frozen files, except in the three version-refusal fixtures, which must carry it. | Command 2 in section 7 prints exactly the three `fixtures/invalid/*-version-2.json` lines; command 3 prints nothing. |
| A2 | (brief) Every schema pins `"1"`. | Command 3: all eight schemas carrying `contract_version` show `"const": "1"`. |
| A3 | (brief) The three refusal fixtures refuse `"2"` and are renamed. | `ls fixtures/invalid/*-version-*` lists `directory-version-2.json`, `notice-version-2.json`, `request-version-absent.json`, `roster-version-2.json`; `git diff --name-status -M rev-01 -- fixtures/invalid \| grep '^R'` shows the three renames; `validate.py` lists each as `ok … (1 err)`. |
| A4 | (brief) Versioning states that this document defines `"1"`; "Why the wire version is `"2"`" is gone. | `grep -n 'Why the wire version\|The current wire version' draft/draft-amap.xml` finds only the new heading, in `sec-10-1`. |
| A5 | (brief) The changes entry says earlier drafts used `"2"` for a shape this one replaces, and the opening sentence is true. | Command 5: the core appendix contains the new bullet as the last item of "Wire changes" and no longer says "is still "2""; the companion's "Changes" has the "Wire version" entry. |
| A6 | (brief) README, CLAUDE.md, `draft/README.md` and `CONFORMANCE.md` follow. | `grep -n '"2"\|"1"' README.md draft/README.md CONSUMERS.md CLAUDE.md` shows the section 4.11 sentences and the two CLAUDE.md edits; `git diff rev-01 -- CONFORMANCE.md` is empty (nothing in it names the value, finding 12). CLAUDE.md is checked after the orchestrator's edit. |
| A7 | (brief) The fixture counts in README and CLAUDE.md match the gate. | `validate.py` prints `133 fixtures checked, 0 unexpected`; README line 27 and CLAUDE.md say 133, and CLAUDE.md 47 valid / 86 invalid and 137 signed peer cases (`ls fixtures/valid \| wc -l` = 47, `ls fixtures/invalid \| wc -l` = 86). |
| A8 | (brief) The gate passes. | `python3 fixtures/validate.py && make -C draft` exits 0; `git diff --exit-code -- dist/` after the build is empty. |
| A9 | (own) Invalid fixtures fail for the same reasons as before. | Command 4: identical error lists before (on `rev-01`) and after. |
| A10 | (own) The only normative change is row 21-1. | `make -C draft normdiff BASE=rev-01` (or `python3 draft/tools/normdiff.py rev-01`): core 0 added, 0 removed, 1 changed (`sec-10-3`); companion no change. |
| A11 | (own) The -00's open question about the reset is gone. | `grep -n 'Whether to reset it' draft/draft-amap.xml` finds nothing. |
| A12 | (own) Lengths. | Core `wc -w dist/draft-rapp-ammp-01.txt` ≤ 24,000 (about 20,516); the core changes appendix ≤ 800 by command 6 (789 in the prototype). |
| A13 | (own) Browser validator and `docs/`. | `node site/tools/test_validator.mjs` ends `AGREE` with 133; `python3 site/build_site.py --check` prints `docs/ matches site/`. |
| A14 | (own) Frozen files and earlier plans untouched. | `git diff --name-only rev-01 -- spec/ revision/steps/ \| grep -v 21-wire-version-reset` is empty. |

## 7. Verification

```
cd <repo>

# 1. gate (A7, A8)
python3 fixtures/validate.py | tail -3
make -C draft && git diff --exit-code -- dist/ && echo dist-clean

# 2. no "2" as a value outside spec/ (A1); expect exactly the three version fixtures
grep -rnE --exclude-dir=.git --exclude-dir=revision --exclude-dir=spec \
  '"contract_version": *(\{ *"const": *)?"2"' .

# 3. split-line consts and schema pins (A1, A2); expect only "const": "1"
grep -rn -A1 '"contract_version": {$' schemas docs/schemas draft dist | grep const
grep -n '"contract_version"' schemas/*.json

# 4. invalid fixtures fail for the same reasons (A9)
T=$(mktemp -d)
cat > $T/errs.py <<'EOF'
import sys, json, pathlib
root = pathlib.Path(sys.argv[1]); sys.path.insert(0, str(root / "fixtures"))
import validate as v
for f in sorted((root / "fixtures/invalid").glob("*.json")):
    errs = v.check_document(f.name, json.loads(f.read_text()))
    n = f.name.replace("version-1", "version-N").replace("version-2", "version-N")
    print(n, sorted(str(e).replace("1", "X").replace("2", "X") for e in errs))
EOF
git worktree add -q --detach $T/base rev-01
python3 -I $T/errs.py $T/base > $T/before.txt
python3 -I $T/errs.py "$PWD"  > $T/after.txt
diff $T/before.txt $T/after.txt && echo IDENTICAL
git worktree remove --force $T/base

# 5. prose (A4, A5, A11)
grep -n 'Why the wire version\|The current wire version\|Whether to reset it' draft/draft-amap.xml
sed -n '/^Appendix I\.  Changes since draft-rapp-ammp-00/,$p' dist/draft-rapp-ammp-01.txt | grep -n -A4 'alters the wire\|wire version is now'
grep -n -A3 '\*Wire version' dist/draft-rapp-ammp-peer-00.txt

# 6. lengths (A12)
wc -w dist/draft-rapp-ammp-01.txt dist/draft-rapp-ammp-peer-00.txt
sed -n '/^Appendix I\.  Changes since draft-rapp-ammp-00/,$p' dist/draft-rapp-ammp-01.txt \
  | sed '/^Author.s Address/,$d' | grep -v '^Rapp  \|Internet-Draft  ' | wc -w   # <= 800; 789

# 7. normative diff (A10)
python3 draft/tools/normdiff.py rev-01

# 8. renames and docs (A3, A6, A14)
ls fixtures/invalid/*-version-*
git diff --name-status -M rev-01 -- fixtures/invalid | grep '^R'
grep -rn 'version-1' --exclude-dir=.git --exclude-dir=revision --exclude-dir=spec .   # nothing
grep -n '"2"\|"1"' README.md draft/README.md CONSUMERS.md CLAUDE.md
git diff --name-only rev-01 -- spec/ CONFORMANCE.md revision/steps/ | grep -v 21-wire-version-reset

# 9. site (A13)
node site/tools/test_validator.mjs | tail -2
python3 site/build_site.py --check
```

Also read the ledger row against the normdiff output, and the two changes
entries in the rendered text for sense.

## 8. Deviations

1. **The -00's open question on the wire version is removed** (section 4.1).
   The brief does not mention it, but after the step it is false ("The wire
   version starts at `"2"`"). The changes bullet does not say the question is
   settled, for the word cap (finding 8).
2. **The changes bullet says "The -00 and its implementations used `"2"`"**
   rather than the brief's "earlier drafts": the -00 is the only earlier
   draft, and implementations built before it also used `"2"`. Same meaning,
   accurate.
3. **The companion gets a "Changes" entry** (section 4.8). The brief names
   only the core's entry, but the companion says its content is unchanged
   "except as listed below", and three of its documents change value.
4. **`CONSUMERS.md` gets one sentence** (section 4.11). The brief lists
   README, CLAUDE.md, `draft/README.md` and `CONFORMANCE.md`; `CONSUMERS.md`
   is where the consumers who must take the break are listed. `CONFORMANCE.md`
   needs no change (finding 12).
5. **The site's prose is not changed** (Q1); only the validator's schemas,
   its placeholder and `docs/`. Acceptance A1 therefore greps JSON values, not
   prose: `site/src/{changelog,glossary,implementers,status,ietf}.html` and
   their `docs/` copies still say `"2"`, describing the posted -00.
6. **The version fixture's `notice_id`** becomes `"n-version-2"` to match its
   file name. It is not a requirement; the fixture fails on `contract_version`
   alone.

## 9. Out of scope

- The site refresh for the -01 (Q1), when the -01 is posted.
- Any sentence about the contract-1.x documents that also carried `"1"`
  (operator note at the top).
- `revision/PLAN.md`'s status row and `revision/COUNT.jsonl` (the
  orchestrator's), and the promotion of Stage 3 to `main` (the operator's).
- Renaming the repository, `draft/draft-amap.xml` or the `amap-*` names.

## Operator answers (2026-12-23)

- The step is `auto`; the planner's recommendation for Q1 stands (the site's
  prose pages keep describing the posted -00; only the validator and its
  placeholder change).
- **`CLAUDE.md`:** the operator approved this step's edits. The orchestrator
  made edits 1 and 2 (the wire row of the version table, and the paragraph
  under it) before implementation; the implementer does not edit `CLAUDE.md`.
