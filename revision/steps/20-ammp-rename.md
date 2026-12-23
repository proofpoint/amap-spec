# Step 20: Rename the `AMAP-Peer-*` header fields; Permanent registration (#26, #29) (plan)

The step can be planned as briefed. It changes no decision in
`revision/DESIGN.md` section 2: D14 fixes the names (`AMMP-Peer-*`) and the
registry (Permanent). `contract_version` stays `"2"` (step 21 resets it). The
step is `auto`.

**Four choices the brief leaves open; this plan decides them as recommended
below. Since the step is `auto`, the operator only needs to act to overrule
one of them:**

- **Q1, pin the old names with two signed cases (recommended: yes).** The
  Stage 3 conventions ask for an `invalid/`-style fixture that the old shape
  fails, and for no compatibility path. Two new signed cases,
  `mail-old-statement-field` and `mail-old-control-field`, carry a correctly
  signed statement and Control Notice under `AMAP-Peer-Statement` and
  `AMAP-Peer-Control`, and expect ordinary mail (`no_statement`). A receiver
  that still accepted the old names would fail them. The cost is that these
  two case files contain `AMAP-Peer-`, so the brief's acceptance grep gets one
  named exception (Deviation 1). Signed cases become 135 → 137. *Other
  option:* no new cases. Then the acceptance grep holds with no exception, but
  nothing would catch a receiver that accepts both names.
- **Q2, the site's "the header fields keep their names" (recommended: drop
  the clause).** `site/src/index.html`, `glossary.html` and `faq.html` say the
  peer header fields kept their names at the AMAP → AMMP rename. That is no
  longer true on `rev-01`, and the glossary names `AMAP-Peer-*`, which the
  acceptance grep forbids. The plan drops the clause and leaves the rest of
  each sentence (the repositories keep their `amap-` names) as it is. It does
  not describe the -01 changes on the site, which still describes the posted
  -00 (as in steps 17 to 19).
- **Q3, a core changes line for the `$id`s (recommended: yes, one
  sentence).** It is added to the core's "Definitions and examples" entry. It
  brings the core changes appendix from 753 to 762 words, under the 800 cap.
- **Q4, `CONFORMANCE.md`'s "a component of the **amap** fleet" (recommended:
  "**AMMP** fleet").** In that sentence, `amap` is the protocol's name in the
  present tense, not a repository name.

The whole plan was prototyped on a scratch worktree of this branch, which was
removed afterwards. With every change in section 4 applied:
`fixtures/validate.py` reported **133 fixtures checked, 0 unexpected** and
**137 signed peer cases and 10 MIME cases checked, RFC 8032 vectors ok, 0
unexpected**. `make -C draft` passed. `normdiff HEAD` showed no change in the
core and 2 changed sentences in the companion (section 5). The browser
validator reported `AGREE` (133), and `python3 site/build_site.py --check`
printed `docs/ matches site/`.

---

## 1. Outcome

The companion's two header fields are `AMMP-Peer-Statement` and
`AMMP-Peer-Control` everywhere: in the prose, tables, terminology, schema
descriptions, the signed cases and MIME cases, and the code that makes and
checks them. The companion's IANA Considerations ask for both in the
"Permanent Message Header Field Names" registry, with status `standard` and
change controller IETF, in the same form as the core's `AMMP-Mediated-By`
entry. Every schema's `$id` begins `https://ammp-spec/schemas/`. The example
Runtime address is `runtime@<domain>` in the companion's prose and
`runtime@...` in its examples, the fixtures and the signed cases. The
remaining present-tense uses of "AMAP" in `CONFORMANCE.md` and
`draft/README.md` say AMMP. The site's JavaScript globals are `AMMP_SCHEMAS`,
`AMMP_EXAMPLES` and `AMMPValidator`. Two new signed cases show that the old
field names are not accepted. Each draft's changes appendix records the
change. CLAUDE.md's edits are listed for the orchestrator (section 3).

## 2. Findings

What was checked, and how.

1. **Branch state.** `step-20-ammp-rename` is at `rev-01` (step 19 merged,
   `6f80738`). The gate before the step reports 133 fixtures (0 unexpected)
   and 135 signed peer cases plus 10 MIME cases (0 unexpected).
   `python3 fixtures/peer-signed/make_cases.py` reproduces the committed cases
   byte for byte (`wrote 135 cases and 10 MIME cases`, `git status` clean).
2. **Where the old strings are.** A full search
   (`grep -rnI 'AMAP-Peer-\|amap-peer-\|amap\.router\|amap-spec/schemas\|AMAP_\|AMAPValidator'`)
   finds them, outside `spec/`, `revision/`, `docs/` and `dist/`, in:
   - `draft/peer/draft-ammp-peer.xml`: 20 prose and table occurrences of the
     field names (lines 110, 700, 792, 849, 851, 971, 981 (two), 1309, 1331,
     1601, 1609, 1751, 1757, 2145, 2380), two `<tt>amap.router@&lt;domain&gt;</tt>`
     (607, 1231), and synced JSON blocks (126, 1447, the five companion schema
     `$id`s, and two schema descriptions);
   - `draft/draft-amap.xml`: only the five synced core schema `$id`s;
   - `draft/peer/coverage.toml` line 249 (the `text` of entry `198747554148`);
   - `draft/peer/examples/directory.json`;
   - all ten `schemas/*.json` (`$id`), plus the descriptions of
     `peer-statement` and `peer-control`;
   - 14 `fixtures/valid/` and 16 `fixtures/invalid/` files (`amap.router@`
     only);
   - `fixtures/peer-signed/make_cases.py` (34 lines, including the
     **lower-case** `"amap-peer-statement"` of `peer-folded-header`),
     `check_cases.py` (lines 58, 593 and 594, with lower-case constants),
     `receiver.json` and `receiver-host-a.json`, and the generated `cases/`
     and `mime/`;
   - `site/assets/validator.js`, `site/tools/gen_validator_schemas.mjs` and
     `site/tools/test_validator.mjs` (the globals), the generated
     `site/assets/validator-schemas.js`, `site/src/validator.html` (line 23)
     and `site/src/glossary.html` (line 8), and `site/README.md` (line 45);
   - `CLAUDE.md` line 60 and `draft/README.md` line 203.

   None in the core's prose, `IMPLEMENTING.md`, `README.md`, `CONTRIBUTING.md`,
   `WORKFLOWS.md`, `CONSUMERS.md`, `.claude/` or `.github/`.
3. **`~/.amap-spec/schemas` is not a `$id`.** `CONFORMANCE.md` line 60 and
   `SANDY-FEATURE.md` line 66 contain `amap-spec/schemas` as part of the mount
   path `~/.amap-spec/schemas`. The brief keeps that path, so the acceptance
   grep excludes `.amap-spec/schemas` (Deviation 2). Repository URLs
   (`github.com/proofpoint/amap-spec/...`) do not match the pattern and are
   kept.
4. **Normative sentences affected.** Running `normative.extract` over both
   drafts, only **one** RFC 2119 sentence contains any of the old strings:
   `sec-peer-corr` `198747554148` ("… the Runtime's own address
   (`amap.router@<domain>` or equivalent) …"). It is in coverage scope and
   classed `operational`. With `runtime@<domain>` its id is **`89c511beddfc`**,
   computed both with `normative.sentence_id` and with
   `check_coverage.py draft/peer/draft-ammp-peer.xml --emit` in the prototype.
   No sentence that names a header field carries a keyword. The `app-h` count
   sentence ("`cases/`: 135 sequences … MUST reach", `5cc15af9bc3d`, outside
   coverage scope) becomes **`4e13c5117210`** at 137.
5. **The signed cases.** A field's name is not signed, so renaming the fields
   changes no signature. The Runtime address is signed where it is a payload
   value: Control Notice `from`/`to` and `sender_exposure.asserted_by`.
   Ed25519 is deterministic, so regenerating is reproducible. In the prototype,
   after mapping the old strings to the new ones, 138 of the 155 existing case
   and MIME files were identical and 17 differed only in base64url runs (the
   re-signed JWS). No case id moved, because `nid()` hashes a counter and the
   new cases are appended at the end of `build()`. `oversize-counted-raw`'s
   asserts still hold: the new field name has the same length as the old one.
6. **`check_cases.py` decides by field name**, case-insensitively, through the
   constants `STATEMENT` and `CONTROL` (line 58) and the MIME admission map
   `wanted` (lines 593 and 594). If either stays on the old name, every peer
   case fails: in a mutation test with the old constants against the
   regenerated cases, every statement case reported `mail, no_statement`. A
   message whose only field has the old name reaches `_authenticate` with no
   matching field and gets `mail, no_statement`. For a Control Notice,
   `receive` does not see `ammp-peer-control`, so the message goes down the
   statement path and gets the same result. That is the companion's check 1
   ("with none, the message is not a peer candidate, and is ordinary mail").
   The two new cases pin it.
7. **The receivers** (`receiver.json`, `receiver-host-a.json`) are
   hand-written, not generated. `check_cases.py` compares a Control Notice's
   `from` and `sender_exposure.asserted_by` with the configured
   `peers[].runtime` (lines 390, 501 and 503), so the receivers and
   `make_cases.py` must change together.
8. **IANA.** The core's `sec-12` (step 18) reads: "IANA is requested to
   register the following header field in the "Permanent Message Header Field
   Names" registry, following the procedure of `<xref target="RFC3864"/>`:".
   It has a four-column table (Header Field Name, Protocol, Status, Reference)
   with Status `standard`, then "Change controller: IETF.". The companion's
   `sec-iana-headers` has the same table and controller, with Provisional and
   `provisional`. Only the registry name and the two status cells change. RFC
   3864 is already a normative reference in the companion. The companion is
   `category="std"`, so `standard` fits. RFC 3864's registry names and status
   values are taken from step 18's text and the brief, not re-read (no
   network).
9. **The core's IANA text needs no change.** It says the peer-origin
   profile's fields "are registered by `AMMP-PEER`" and names neither field
   nor registry.
10. **`$id` is used by no tool.** `fixtures/validate.py`, `check_cases.py`,
    `draft/tools/*`, `site/build_site.py` and the site's JavaScript do not read
    `$id` (searched). `make -C draft sync` copies the new `$id`s into both
    drafts' schema blocks, and the site generator copies them into
    `validator-schemas.js` and `docs/schemas/`.
11. **Sync.** After the sources change, `make -C draft sync` rewrote 7 blocks
    in the companion and the 5 schema blocks in the core. That includes the
    RFC 8792-folded `peer-control` description, where `AMAP-\` was split
    across a fold, which a line-based `sed` cannot fix by hand. Edit only
    prose in the XML and let sync rewrite the JSON blocks.
12. **The site.** `node site/tools/gen_validator_schemas.mjs` (`wrote
    assets/validator-schemas.js: 10 schemas, 5 examples`), then
    `node site/tools/test_validator.mjs` (`133 fixtures checked, 0
    unexpected`, `AGREE`), then `python3 site/build_site.py` (15 pages), then
    `--check` passed. `docs/assets/validator.js` is a copy of
    `site/assets/validator.js`, so the globals change in `docs/` only through
    the build.
13. **Word counts (prototype).** Core 20,569 → 20,578 words (cap 24,000), with
    its changes appendix at 762 (cap 800). Companion 20,183 → 20,249.
14. **Counts that move.** Signed cases 135 → 137 (companion `app-h`;
    `CONTRIBUTING.md` line 37; CLAUDE.md lines 64 and 157, which are the
    orchestrator's). Fixtures stay at 133 (47 valid, 86 invalid). The companion
    roster sentence ("65 fixtures") and README's 133 are unchanged.
15. **Dead ends.**
    - Do not hand-edit `fixtures/peer-signed/cases/` or `mime/`. Regenerate
      with `make_cases.py`, which also deletes stale files.
    - A case-sensitive replacement of `AMAP-Peer-` misses the lower-case
      `amap-peer-` in `check_cases.py` (line 58) and in `make_cases.py`
      (`peer-folded-header`). Replace both spellings.
    - Do not `sed` `amap-spec` broadly. The repository name (`amap-spec`, the
      GitHub URLs, `fixtures/validate.py`'s docstring, the site tools'
      comments) and the `~/.amap-spec` mount path stay. Replace only
      `https://amap-spec/schemas/`.
    - `grep -r … .` prints paths without a leading `./` here, so filter with
      `--exclude-dir`, not with `grep -v '^./spec'`.
    - The core XML line before the changes insertion reads
      `<xref format="counter" target="sec-7"/>`, not `<xref target="sec-7"/>`.
      Anchor the edit on the line `hand-written examples, so the suite checks
      every example.</t>`.

## 3. Files

| File | Purpose |
|---|---|
| `draft/peer/draft-ammp-peer.xml` | Field names, example address, IANA registry and status, `app-h` count, Changes entry (sections 4.1 to 4.5) |
| `draft/peer/coverage.toml` | Re-key `198747554148` → `89c511beddfc`, and update its `text` (section 4.6) |
| `draft/peer/examples/directory.json` | `"router": "runtime@fleet.example"` |
| `draft/draft-amap.xml` | One sentence in the changes appendix (section 4.7); the schema blocks by sync |
| `schemas/*.json` (all 10) | `$id` → `https://ammp-spec/schemas/<name>.schema.json`; field names in the `peer-statement` and `peer-control` descriptions |
| `fixtures/valid/*.json` (14), `fixtures/invalid/*.json` (16) | `amap.router@` → `runtime@` |
| `fixtures/peer-signed/make_cases.py` | Field names (both spellings), `runtime@`, two new cases (section 4.8) |
| `fixtures/peer-signed/check_cases.py` | Lines 58, 593, 594: the field names (both spellings) |
| `fixtures/peer-signed/receiver.json`, `receiver-host-a.json` | `amap.router@` → `runtime@` |
| `fixtures/peer-signed/cases/*.json`, `mime/*` | Regenerated by `make_cases.py`, never edited by hand (2 new files) |
| `dist/draft-rapp-ammp-01.{xml,txt}`, `dist/draft-rapp-ammp-peer-00.{xml,txt}` | Regenerated by `make -C draft` |
| `site/assets/validator.js`, `site/tools/gen_validator_schemas.mjs`, `site/tools/test_validator.mjs` | The JavaScript globals (section 4.9) |
| `site/assets/validator-schemas.js` | Regenerated by `gen_validator_schemas.mjs` |
| `site/src/validator.html`, `glossary.html`, `index.html`, `faq.html`, `site/README.md` | Section 4.10 |
| `docs/*` | Regenerated by `python3 site/build_site.py` |
| `CONFORMANCE.md` | Lines 3, 8 and 51 (section 4.11) |
| `draft/README.md` | Lines 1, 19 and 201 to 204 (section 4.11) |
| `CONTRIBUTING.md` | Line 37: `# 135 signed peer cases` → `# 137 signed peer cases` |
| `revision/ledger.md` | Rows 20-1 and 20-2 (section 5) |

Not touched: `spec/` (frozen; it keeps the old names as history);
`IMPLEMENTING.md`, `README.md` and `WORKFLOWS.md` (nothing to change);
`SANDY-FEATURE.md` (only the mount path); `fixtures/validate.py`;
`draft/coverage.toml`; `.claude/`; `.github/`; `CLAUDE.md`, which is the
orchestrator's (below). The repository name, `draft/draft-amap.xml`, the
`amap-*` names and `~/.amap-spec` are not renamed (brief). The wire member
`router` of the directory and roster schemas is a field name, not the
protocol's name, and stays.

**CLAUDE.md edits for the orchestrator** (with the operator's approval). The
implementer does not make them.

Each edit replaces the quoted old text, which occurs once in CLAUDE.md, with
the new text.

- **C1, line 60** (the version table, "Document" row).
  Old: `` the repository, `draft/draft-amap.xml`, the `amap-*` names and the `AMAP-Peer-*` header fields are not renamed yet ``
  New: `` the repository, `draft/draft-amap.xml` and the `amap-*` names are not renamed yet ``
- **C2, line 64** ("Actual gate result").
  Old: `**135 signed peer cases and 10 MIME cases`
  New: `**137 signed peer cases and 10 MIME cases`
- **C3, line 157** ("Running the gate").
  Old: `` `135 signed peer ``
  New: `` `137 signed peer ``
- **C4, line 269** (the peer profile's `message.id` bullet).
  Old: `decoded before it enters any AMAP document.`
  New: `decoded before it enters any AMMP document.`
- **C5, new paragraph** after the paragraph that begins "Cleared on `rev-01`
  (step 17):".
  New: `` Cleared on `rev-01` (step 20): the companion's header fields are `AMMP-Peer-Statement` and `AMMP-Peer-Control`, requested in the Permanent registry (#26, #29); each schema's `$id` begins `https://ammp-spec/schemas/`; and the example Runtime address is `runtime@<domain>`. ``

CLAUDE.md is left unchanged in three places that record history: line 30
("approved taking AMAP to the IETF", the dated counsel approval), line 372
("then named AMAP", the history of the schema descriptions), and lines 391 to
401 (the 2026-09-17 rename record). C5 is optional; it follows step 17's
precedent.

## 4. Text changes

### 4.1 Companion: the field names

In `draft/peer/draft-ammp-peer.xml`, replace every `AMAP-Peer-Statement` with
`AMMP-Peer-Statement` and every `AMAP-Peer-Control` with `AMMP-Peer-Control`.
That covers:

- terminology, "Peer Statement" (line 110);
- `<section anchor="sec-peer-carriage">`: the figure
  `AMMP-Peer-Statement: <header>.<payload>.<signature>` and "Field bodies"
  (line 792);
- `<section anchor="sec-peer-verify">`, check 1 (lines 849 and 851);
- `<section anchor="sec-peer-outcomes">`, the rows "mail, no statement" and
  "drop: both fields" (lines 971 and 981);
- `<section anchor="sec-peer-control">`, "Form" and "Receiving one" (lines
  1309 and 1331);
- `<section anchor="sec-peer-conformance">`, the artifact table (lines 1601
  and 1609);
- `<section anchor="sec-iana-headers">`, the table (lines 1751 and 1757);
- `<section anchor="app-f">`, the text before the peer-statement and
  peer-control schemas (lines 2145 and 2380).

No other words change. The schema blocks are rewritten by sync (4.12).

### 4.2 Companion: the example Runtime address

- `<section anchor="sec-peer-corr">`, "Delivery failure notices": replace
  `(<tt>amap.router@&lt;domain&gt;</tt> or equivalent)` with
  `(<tt>runtime@&lt;domain&gt;</tt> or equivalent)`. This is ledger row 20-1.
- `<section anchor="sec-peer-keys">`, "Configuration": the same replacement
  ("its Runtime address (`runtime@<domain>` or equivalent)").
- The directory example (line 126) and the `peer-exposure-true` block (line
  1447) are rewritten by sync from `draft/peer/examples/directory.json` and
  the fixture.

### 4.3 Companion: IANA

In `<section anchor="sec-iana-headers">`, the opening sentence becomes:

```xml
        <t>The peer-origin profile (<xref target="sec-peer"/>) defines two header
fields carried in mail between Runtimes. IANA is requested to register them in
the "Permanent Message Header Field Names" registry, following the procedure of
<xref target="RFC3864"/>:</t>
```

Both `<td align="left">provisional</td>` cells become
`<td align="left">standard</td>`. The table name ("Header field
registrations"), the Reference cells, "Change controller: IETF." and
`sec-iana-open` are unchanged. The result matches the core's `sec-12` in
registry, status and controller (finding 8).

### 4.4 Companion: `app-h` count

`<section anchor="app-h">`: "`<tt>cases/</tt>: 135 sequences`" →
"`<tt>cases/</tt>: 137 sequences`". This is ledger row 20-2. The `mime/` count
(10) is unchanged.

### 4.5 Companion: Changes entry

In `<section anchor="app-history">`, insert a new `<li>` immediately before
the "Schema descriptions." item:

```xml
        <li>
          <t><strong>Header field names.</strong> The two header fields are
<tt>AMMP-Peer-Statement</tt> and <tt>AMMP-Peer-Control</tt>, after the
protocol's name; draft-rapp-ammp-00 named them <tt>AMAP-Peer-Statement</tt>
and <tt>AMAP-Peer-Control</tt>. A field under an old name is not one of this
profile's fields, so a message carrying only that is ordinary mail. IANA is
asked to register both in the Permanent registry, where draft-rapp-ammp-00
asked for the Provisional one (<xref target="sec-iana-headers"/>).</t>
        </li>
```

The example address is not recorded: it is illustrative, and the requirement
around it is unchanged.

### 4.6 `draft/peer/coverage.toml`

In the entry `id = "198747554148"` (section `sec-peer-corr`): set
`id = "89c511beddfc"` and replace `amap.router@<domain>` with `runtime@<domain>`
in its `text`. Class (`operational`) and note unchanged. Confirm the id with
`python3 draft/tools/check_coverage.py draft/peer/draft-ammp-peer.xml --emit`.
That command prints a stub for every unclassified sentence; there should be
exactly this one before the re-key, and none after.

### 4.7 Core: changes appendix

In `draft/draft-amap.xml`, `<section anchor="app-history">`, the
"Definitions and examples." item, replace its last line

```xml
hand-written examples, so the suite checks every example.</t>
```

with

```xml
hand-written examples, so the suite checks every example. Each schema's
<tt>$id</tt> begins <tt>https://ammp-spec/schemas/</tt>, after the protocol's
name.</t>
```

Nothing else in the core changes by hand. Its five schema blocks change
through sync. No normative sentence changes.

### 4.8 `fixtures/peer-signed/`

- `make_cases.py`: replace `AMAP-Peer-` → `AMMP-Peer-`, `amap-peer-` →
  `ammp-peer-` and `amap.router@` → `runtime@`, everywhere (including the
  module docstring). Then append, at the very end of `build()` (after the
  `control-jws-alg-eddsa` case, still inside the function, where `RA`,
  `cstmt` and `ccand` are in scope):

  ```python
      # The field names before draft-rapp-ammp-peer-00. Built from parts, so that
      # the old names occur only in these two cases.
      old = "AMAP" + "-Peer-"
      st = stmt()
      one("mail-old-statement-field", "A correctly signed statement carried in " + old + "Statement, the "
          "field's name before this document: no AMMP-Peer-Statement field, so ordinary mail. The old "
          "name is not accepted.", cand(st, name=old + "Statement"), pre("mail", "no_statement"))
      c = cstmt()
      one("mail-old-control-field", "A correctly signed Control Notice carried in " + old + "Control, the "
          "field's name before this document: neither field of this profile is present, so ordinary "
          "mail. The old name is not accepted.", ccand(c, name=old + "Control"),
          pre("mail", "no_statement"), receiver=RA)
  ```

- `check_cases.py`: line 58 →
  `STATEMENT, CONTROL, MSGID = "ammp-peer-statement", "ammp-peer-control", "message-id"`;
  lines 593 and 594 → `"ammp-peer-statement": "AMMP-Peer-Statement"`,
  `"ammp-peer-control": "AMMP-Peer-Control"`. Nothing else.
- `receiver.json`, `receiver-host-a.json`: `amap.router@` → `runtime@`.
- Run `python3 fixtures/peer-signed/make_cases.py`. It should print `wrote 137
  cases and 10 MIME cases`.

### 4.9 Site JavaScript

In `site/assets/validator.js` (lines 362, 384, 411 and 417),
`site/tools/gen_validator_schemas.mjs` (lines 36 and 37) and
`site/tools/test_validator.mjs` (line 20), rename `AMAP_SCHEMAS` to
`AMMP_SCHEMAS`, `AMAP_EXAMPLES` to `AMMP_EXAMPLES` and `AMAPValidator` to
`AMMPValidator`. The comments that name the `amap-spec` repository stay.
Regenerate with `node site/tools/gen_validator_schemas.mjs`.

### 4.10 Site prose (Q2)

- `site/src/validator.html` line 23: "the AMAP-Peer-Statement header" → "the
  AMMP-Peer-Statement header".
- `site/src/glossary.html` line 8: "The repositories keep their
  `<code>amap-</code>` names, and the `<code>AMAP-Peer-Statement</code>` and
  `<code>AMAP-Peer-Control</code>` header fields keep theirs." → "The
  repositories keep their `<code>amap-</code>` names."
- `site/src/index.html` line 101: "The repositories keep their
  `<code>amap-</code>` names, and the two header fields the peer-origin profile
  defines keep theirs." → "The repositories keep their `<code>amap-</code>`
  names."
- `site/src/faq.html` line 71: "no document carries the protocol's name, the
  repositories keep their `<code>amap-</code>` names, and the two header fields
  the peer-origin profile defines keep theirs." → "no document carries the
  protocol's name, and the repositories keep their `<code>amap-</code>`
  names."
- `site/README.md` lines 44 and 45, the content rule: "The repositories keep
  their `amap-` names and the `AMAP-Peer-*` header fields keep theirs; never
  rename those in prose." → "The repositories keep their `amap-` names; never
  rename those in prose. The header fields are `AMMP-Peer-Statement` and
  `AMMP-Peer-Control`."

Then `python3 site/build_site.py`.

### 4.11 Out-of-date "AMAP" prose

- `CONFORMANCE.md` line 3: "a component of the **amap** fleet" → "a component
  of the **AMMP** fleet" (Q4). Line 8: "the AMAP Internet-Draft, rendered." →
  "the AMMP Internet-Draft, rendered." (same length, so the block's alignment
  holds). Line 51: `what amap "usually" does` → `what AMMP "usually" does`.
  The title ("amap-spec conformance"), the repository name and every
  `~/.amap-spec` path stay.
- `draft/README.md` line 1: "the canonical source of AMAP's prose" → "the
  canonical source of AMMP's prose". Line 19: "the canonical normative prose of
  AMAP (since 2026-09-24)" → "… of AMMP (since 2026-09-24)". Lines 202 to 204:
  "The repository, the source file `draft-amap.xml`, and the `AMAP-Peer-*`
  header fields keep their names for now." → "The repository and the source
  file `draft-amap.xml` keep their names for now; the header fields of the
  peer-origin profile are `AMMP-Peer-*` from draft-rapp-ammp-peer-00." Line
  158 ("plus taking AMAP to the IETF", the dated counsel approval) and line
  199 ("renamed from AMAP, … on 2026-10-18", the rename record) stay.

### 4.12 Order of work

1. Sources: 4.1 to 4.4 and 4.6 to 4.8; `schemas/`; `fixtures/valid`,
   `fixtures/invalid`; `draft/peer/examples/directory.json`.
2. `python3 fixtures/peer-signed/make_cases.py`, then
   `python3 fixtures/validate.py`.
3. `make -C draft sync`, then `make -C draft`.
4. 4.5 (and 4.7, if not done in step 1), then `make -C draft` again.
5. 4.9 and 4.10: `node site/tools/gen_validator_schemas.mjs`,
   `node site/tools/test_validator.mjs`, `python3 site/build_site.py`.
6. 4.11, `CONTRIBUTING.md`, `revision/ledger.md`.

## 5. Proposed ledger

Rows for `revision/ledger.md`, appended after 19-5. Both are in the companion.
The interop test: neither row changes what either side must do. Row 20-1
replaces an example inside a sentence ("or equivalent"); no implementation
depended on the local part `amap.router`. Row 20-2 is a count.

| Id | Section (anchor) | -00 sentence (start) | Outcome | New text, or where the property is stated | Mechanism now lives |
|---|---|---|---|---|---|
| 20-1 | companion `sec-peer-corr` | "A Runtime that reports a terminal delivery failure to the sending Agent SHOULD do so as a deliver Notice … (amap.router@<domain> or equivalent) …" (`198747554148`) | keep | "… with message.from set to the Runtime's own address (runtime@<domain> or equivalent), in_reply_to set to the peer message id, and a body authored by the Runtime alone." (`89c511beddfc`). The example address no longer carries the protocol's old name; requirement unchanged. Re-keyed in `draft/peer/coverage.toml`, `operational` as before | — |
| 20-2 | companion `app-h` | "cases/: 135 sequences of candidates and events …" (`5cc15af9bc3d`, row 19-5) | keep | "cases/: 137 sequences of candidates and events …" (`4e13c5117210`). The count follows the two new cases (`mail-old-statement-field`, `mail-old-control-field`), which pin that the old field names are not accepted; the requirement (every step's outcome MUST be reached) is unchanged. Outside coverage scope | — |

The rename itself changes no normative sentence: no keyworded sentence names
either field (finding 4). The wire change is that the names are different,
and the two new cases pin it. It is recorded in the companion's Changes entry
(4.5).

## 6. Acceptance

| # | Criterion | Check |
|---|---|---|
| A1 | (brief) No `AMAP-Peer-`, `amap-spec/schemas` or `amap.router` remains outside the frozen `spec/` files, `revision/` and the changes entries. | Section 7, step 3. It prints only: the companion Changes entry (in `draft/peer/draft-ammp-peer.xml` and its two `dist/` renderings), the two cases `fixtures/peer-signed/cases/mail-old-{statement,control}-field.json` (Deviation 1), and `CLAUDE.md` line 60 until the orchestrator applies C1. `~/.amap-spec/schemas` is excluded (Deviation 2). |
| A2 | (brief) The gate passes. | `python3 fixtures/validate.py && make -C draft` exits 0. The fixture line reads "133 fixtures checked, 0 unexpected." and the signed line reads "137 signed peer cases and 10 MIME cases checked, RFC 8032 vectors ok, 0 unexpected." `git status --porcelain dist/` is empty after `make -C draft`, and `make -C draft reproducible` passes. |
| A3 | (brief) The IANA request is in the Permanent registry, status `standard`, change controller IETF, consistent with the core's. | `grep -c 'Permanent Message Header Field Names' draft/peer/draft-ammp-peer.xml` gives 1 and `grep -ci 'provisional' draft/peer/draft-ammp-peer.xml` gives 1 (the Changes entry only). The `sec-iana-headers` table has `standard` twice and is followed by "Change controller: IETF.". Its columns, status and controller match `sec-12` of the core. |
| A4 | (brief) The fields are `AMMP-Peer-*` in the prose, tables, IANA text, schema descriptions, `fixtures/peer-signed/` and the MIME cases. | `grep -c 'AMMP-Peer-Statement' draft/peer/draft-ammp-peer.xml` gives 11 (prototype; lines, not occurrences). `grep -l 'AMMP-Peer-' schemas/peer-statement.schema.json schemas/peer-control.schema.json` lists both. `grep -rl 'AMMP-Peer-Statement' fixtures/peer-signed/mime/*.eml \| wc -l` gives 10. |
| A5 | (brief) Schema `$id`s are `https://ammp-spec/schemas/<name>.schema.json` in `schemas/`, the drafts' copies and the site's. | Section 7, step 4. |
| A6 | (brief) The example Runtime address is `runtime@<domain>` in the companion's text and `runtime@...` in its examples, the fixtures and `fixtures/peer-signed/` (regenerated). | `grep -c 'runtime@&lt;domain&gt;' draft/peer/draft-ammp-peer.xml` gives 2. `grep -rl 'runtime@' fixtures/valid fixtures/invalid draft/peer/examples \| wc -l` gives 31 (30 fixtures and the example). `grep -c '"runtime": "runtime@' fixtures/peer-signed/receiver*.json` gives 2 for `receiver-host-a.json` and 3 for `receiver.json`. |
| A7 | (brief) Present-tense "AMAP" prose in `CONFORMANCE.md`, `draft/README.md` (and CLAUDE.md, via the orchestrator) says AMMP. Rename and counsel records keep the old name. | `grep -n 'AMAP' CONFORMANCE.md draft/README.md` prints only `draft/README.md` line 158 (counsel approval) and line 199 (rename record). `grep -n '\*\*amap\*\*\|what amap' CONFORMANCE.md` prints nothing. C1 to C4 are listed in section 3. |
| A8 | (brief) The site's JavaScript names are renamed. | `grep -rn 'AMAP_\|AMAPValidator' site docs` prints nothing. `node site/tools/test_validator.mjs` ends `AGREE` with 133 fixtures. |
| A9 | (brief) The repository name, `draft/draft-amap.xml`, the `amap-*` names and `~/.amap-spec` are not renamed. | `git diff --name-status rev-01` shows no rename (`R`) and no deletion of `draft/draft-amap.xml`. `grep -c '~/.amap-spec' CONFORMANCE.md` is unchanged from `rev-01` (`git show rev-01:CONFORMANCE.md \| grep -c '~/.amap-spec'`). |
| A10 | (own) The old names are refused, not merely absent. | Section 7, step 5. Both new cases expect `mail, no_statement`. The mutation (old constants in `check_cases.py`) makes the gate fail. |
| A11 | (own) Regeneration changed nothing but names, addresses and signatures. | Section 7, step 6 prints `other []`. |
| A12 | (own) Ledger and coverage. | Rows 20-1 and 20-2 in `revision/ledger.md`. `make -C draft normdiff BASE=rev-01` shows no change in the core and exactly the two changed companion sentences, with the ids of section 5. `check_coverage` for the companion reports 0 unclassified. |
| A13 | (own) Lengths. | Core `wc -w dist/draft-rapp-ammp-01.txt` ≤ 24,000. The core changes appendix is ≤ 800 words (section 7, step 7; 762 in the prototype). |
| A14 | (own) `docs/` is what `site/` builds. | `python3 site/build_site.py --check` prints "docs/ matches site/". |
| A15 | (own) Counts follow the gate. | `CONTRIBUTING.md` line 37 says 137. `app-h` says 137 sequences. C2 and C3 are listed for the orchestrator. |
| A16 | (own) Scope. | `git diff --name-only rev-01` lists only the files of section 3 (with the case, MIME and `docs/` files). Nothing under `spec/`, `.claude/`, `.github/` or `IMPLEMENTING.md`, and not `CLAUDE.md`. |

## 7. Verification

From the repository root, on the step branch.

```sh
# 1. the gate (A2, A15)
python3 fixtures/validate.py | tail -2
make -C draft && git status --porcelain dist/ && make -C draft reproducible

# 2. normative diff and coverage (A12)
make -C draft normdiff BASE=rev-01
python3 draft/tools/check_coverage.py draft/peer/draft-ammp-peer.xml

# 3. old strings (A1). Expected hits: the companion Changes entry (source and
#    dist), the two mail-old-* cases, CLAUDE.md:60 (until C1).
grep -rnI 'AMAP-Peer-\|amap-peer-\|amap-spec/schemas\|amap\.router' \
  --exclude-dir=.git --exclude-dir=spec --exclude-dir=revision . \
  | grep -v '\.amap-spec/schemas'
grep -n 'AMAP-Peer-' draft/peer/draft-ammp-peer.xml   # only inside <section anchor="app-history">

# 4. $id (A5): every schema, both drafts' blocks, the site's copies
for f in schemas/*.schema.json; do
  n=$(basename "$f"); python3 -c "import json,sys;d=json.load(open('$f'));sys.exit(d['\$id']!='https://ammp-spec/schemas/$n')" || echo "BAD $f"
done
grep -c '"\$id": "https://ammp-spec/schemas/' draft/draft-amap.xml draft/peer/draft-ammp-peer.xml   # 5 and 5
grep -o 'https://ammp-spec/schemas/[a-z-]*\.schema\.json' site/assets/validator-schemas.js | sort -u | wc -l   # 10
grep -l 'https://ammp-spec/schemas/' docs/schemas/*.json | wc -l   # 10

# 5. the old names are refused (A10)
python3 -c "import json;[print(n, json.load(open(f'fixtures/peer-signed/cases/{n}.json'))['steps'][0]['expect']) for n in ('mail-old-statement-field','mail-old-control-field')]"
# mutation, on the committed tree only: restore with git afterwards
sed -i 's/ammp-peer-/amap-peer-/g; s/AMMP-Peer-/AMAP-Peer-/g' fixtures/peer-signed/check_cases.py
python3 fixtures/peer-signed/check_cases.py | tail -1          # must report unexpected > 0
git checkout -- fixtures/peer-signed/check_cases.py && git status --porcelain fixtures/peer-signed

# 6. regeneration is faithful and reproducible (A11)
python3 fixtures/peer-signed/make_cases.py && git status --porcelain fixtures/peer-signed   # no change
python3 - <<'EOF'
import subprocess, pathlib, re
m = lambda b: re.sub(rb"[A-Za-z0-9_-]{40,}[A-Za-z0-9_.\-]*", b"X", b)
other = []
for d in ("fixtures/peer-signed/cases", "fixtures/peer-signed/mime"):
    for f in sorted(pathlib.Path(d).iterdir()):
        r = subprocess.run(["git", "show", f"rev-01:{f}"], capture_output=True)
        if r.returncode:
            continue
        old = (r.stdout.replace(b"AMAP-Peer-", b"AMMP-Peer-").replace(b"amap-peer-", b"ammp-peer-")
               .replace(b"amap.router@", b"runtime@"))
        if m(old) != m(f.read_bytes()):
            other.append(str(f))
print("other", other)
EOF

# 7. lengths (A13)
wc -w dist/draft-rapp-ammp-01.txt dist/draft-rapp-ammp-peer-00.txt
sed -n '/^Appendix I\.  Changes since draft-rapp-ammp-00/,$p' dist/draft-rapp-ammp-01.txt \
  | sed '/^Author.s Address/,$d' | grep -v '^Rapp  \|Internet-Draft  ' | wc -w   # <= 800

# 8. IANA (A3)
grep -n 'Message Header Field Names\|provisional\|standard</td>\|Change controller' \
  draft/peer/draft-ammp-peer.xml draft/draft-amap.xml

# 9. site (A8, A14)
grep -rn 'AMAP_\|AMAPValidator' site docs
node site/tools/test_validator.mjs | tail -2
python3 site/build_site.py --check

# 10. prose (A7) and scope (A9, A16)
grep -n 'AMAP' CONFORMANCE.md draft/README.md            # draft/README.md:158 and :199 only
grep -n '\*\*amap\*\*\|what amap' CONFORMANCE.md      # nothing
git diff --name-status rev-01 | grep -v '^M\|^A' ; git diff --name-only rev-01 | grep '^spec/\|^\.claude/\|^\.github/\|^IMPLEMENTING.md\|^CLAUDE.md'
```

## 8. Deviations

1. **The acceptance grep has one named exception: the two new signed cases**
   (Q1). The brief says no `AMAP-Peer-` remains outside `spec/`, `revision/`
   and the changes entries. The Stage 3 conventions also ask that each change
   be pinned by a fixture that the old shape fails, and that the old
   `AMAP-Peer-*` names not be accepted alongside the new ones.
   `mail-old-statement-field.json` and `mail-old-control-field.json` must
   carry the old names to test that. `make_cases.py` builds the name from
   parts, with a comment saying why, so the generator stays free of the
   literal. If the operator prefers the brief's grep with no exception, drop
   the two cases: signed cases stay at 135, row 20-2 and the `app-h`,
   `CONTRIBUTING.md` and C2/C3 count edits go, and A10 goes.
2. **`~/.amap-spec/schemas` is excluded from the grep.** It contains the
   string `amap-spec/schemas`, but it is the mount path, which the brief keeps
   (`CONFORMANCE.md` line 60, `SANDY-FEATURE.md` line 66). The pattern the
   brief targets is the `$id` prefix `https://amap-spec/schemas/`.
3. **Site prose beyond the brief's list** (Q2). The brief names the site's
   JavaScript, but `glossary.html` and `validator.html` name the old fields.
   `index.html` and `faq.html` say the fields kept their names, which is no
   longer true on `rev-01`. The edits are limited to dropping or correcting
   those clauses; the site still describes the posted -00 otherwise.
4. **`CONTRIBUTING.md`** is outside the brief's list but carries the
   signed-case count (Stage 1 convention: a step that changes a count updates
   the documents that state it).

## 9. Out of scope

- The wire version reset to `"1"` and the fixtures that refuse `"2"`: step 21.
- Renaming the repository, `draft/draft-amap.xml`, the `amap-*` repositories,
  the `~/.amap-spec` mount path, the directory and roster member `router`, and
  the comments in `fixtures/validate.py` and `fixtures/peer-signed/` that cite
  `spec/` section numbers.
- Describing the -01 changes on the site (it still describes the posted -00).
- `spec/contract.md` and `spec/peer-origin.md`, which keep the old names as
  frozen history.
- CLAUDE.md itself: its edits (C1 to C5) are the orchestrator's.

## Operator answers (2026-12-22)

- The planner's recommendations for decisions 1 to 4 stand (the step is `auto`;
  the operator did not overrule any).
- **`CLAUDE.md`:** the operator approved edits C1 to C5 for this step. The
  orchestrator made them before implementation; the implementer does not edit
  `CLAUDE.md`. C2 and C3 (137 signed peer cases) become true once the two new
  cases exist.
