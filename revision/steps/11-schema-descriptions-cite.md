# Step 11: Schema descriptions cite the right draft, and a gate keeps them right (plan)

The step can be planned as briefed. Nothing in it changes a decision in
`revision/DESIGN.md` section 2. The companion prose edit it makes falls under
the operator's answer to D2 in step 10 ("later reviewed edits to the companion
are allowed, and each is listed in the companion's Changes appendix"). The step
is `auto`, so two judgment calls are recorded here for the verifier. Each has
the answer the plan takes:

1. **The ledger outcome of the one companion sentence (row 11-1) is `keep`.**
   The rule the profile imposes is `0d5bd377d0d4` in "Correlation and Replies",
   and it does not change. The conformance table's summary of that rule was
   looser, and now states it. The alternative is `restate`. Section 8.3 gives
   the reasoning.
2. **The new gate checks more than the brief names** (section 8.1). Besides
   `AMMP, section "X"` and `AMMP-PEER, section "X"`, it resolves a bare
   `section "X"` in the draft that prints the schema. It refuses a section name
   that matches more than one section of its draft, a draft name it does not
   know, and a schema whose description does not begin by citing the draft that
   prints it. Each of these was needed to make the five peer-lane descriptions
   right (finding 2), and none of them fails on the corrected tree.

## 1. Outcome

When the step is done:

- **Every section citation in a schema `description` resolves.** The five
  peer-lane schemas (`peer-notice`, `peer-statement`, `peer-control`,
  `directory`, `roster`) begin by citing `AMMP-PEER, section "..."`. Where one
  of them cites a core section, it says `AMMP, section "..."`. The five core
  schemas already cite the core's section names as they stand after step 10,
  and they keep doing so.
- **`draft/tools/check_render.py` has a check 9.** For each schema a draft
  prints, it fails when a cited section name is in no section of the draft it
  names, or matches more than one. It also fails on an unknown draft name, and
  on a schema whose first citation does not name the draft that prints it.
  `drafts.py` carries the name each draft goes by.
- The `submit-request` `req_id` description says the value is never reused for
  the life of the Namespace's `outbound/` tree. The `peer-notice`
  `message.in_reply_to` description states the "if and only if resolved" rule
  of "Correlation and Replies", and no longer says "REQUIRED on a result by
  prose".
- The companion's conformance table (`sec-peer-conformance`, peer-notice row)
  states that rule too. The sentence is re-keyed in `draft/peer/coverage.toml`
  as `operational`, and has ledger row 11-1.
- The 23 fixtures carrying `"ts": "t"` (1 valid, 12 invalid `notice-*`, 10
  invalid `peer-*`) carry an RFC 3339 date-time. Every fixture keeps its
  validation result, and every invalid one fails with the same errors as
  before.
- The synced blocks, `dist/`, `docs/schemas/`, the changes appendices,
  CLAUDE.md, `draft/README.md` and `WORKFLOWS.md` agree with the above.

## 2. Findings

What I checked, and how. All of it is on the branch `step-11-schema-descriptions-cite`
at "PLAN: step 11 brief follows step 10", which is `rev-01` plus the brief.

1. **The gate is green at the base.** `python3 fixtures/validate.py`: "121
   fixtures checked, 0 unexpected", then "114 signed peer cases and 10 MIME
   cases checked, RFC 8032 vectors ok, 0 unexpected". `make -C draft`: green.
   The companion has 159 sentences in scope (64 fixture, 6 informative, 89
   operational, 0 unclassified), and the core has 91. `normdiff.py rev-01`
   reports nothing for either draft.

2. **Every section citation in the ten schemas** was extracted by walking
   every `description` member, top-level or nested, and matching
   `section "X"`, `sections "X" and "Y"`, with an optional `NAME, ` before
   them. That gives 42 occurrences naming 43 sections. Section names were read
   from every `<section>`'s `<name>` in both drafts, appendices included.
   (Prototype: a scratch copy of the check described in 4.1, run read-only
   against the tree.) Results:
   - **Core schemas** (`binding-record`, `deliver-notice` with its two nested
     descriptions, `inbound-message`, `result`, `submit-request`): every
     citation resolves in the core. Their lead citations are `AMMP, section
     "Binding Record"`, `"Inbound: Deliver Notice and Inbound Message"`,
     `"The Inbound Message (body spool)"`, `"Outbound: Result"` and
     `"Outbound: Submit Request"`. Their bare citations are `"Versioning"`
     (`sec-10-1`) and, for `req_id`, `"Obligations"` (`sec-4-1`), which still
     carries "Filename identifiers are the authority for paths". No change is
     needed except the `req_id` wording.
   - **Peer-lane schemas**: 14 failures. Each of the five lead citations says
     `AMMP` for a companion section ("The Peer-Origin Profile (Optional)",
     "Peer Traffic Between Hosts", "Control Notices", "The Peer Directory",
     "The Fleet Roster"). Read as companion citations, four bare ones name
     sections that are only in the core: `peer-notice` cites "Versioning" and
     "Field semantics and obligations", and `directory` cites "Outbound:
     Result" and "Versioning". Every other bare citation in `peer-notice`,
     `peer-statement` and `peer-control` names a companion section and
     resolves there: "The Peer Tree", "Carriage, and the Candidate the
     Verifier Sees", "Verification", "Outcomes", "The Statement",
     "Correlation and Replies", "Correlation and Edges Between Hosts",
     "Addressing", "Sender Exposure", "Optional: Sender Age, and Deployment
     Admission Policy", "Control Notices".
   - So the brief's literal check (prefixed citations only) would pass after
     the five lead citations are fixed, while `peer-notice` and `directory`
     would still cite "Versioning" with no draft name. Their reader would look
     for it in the companion, which has no such section. That is why the plan
     resolves bare citations too (8.1).
   - **"Field semantics and obligations" names four sections of the core**
     (`sec-5-1`, `sec-6-1`, `sec-7-1`, `sec-9-1`). `peer-notice` cites it for
     the drop rule, which is in `sec-7-1` (`<strong>The drop rule.</strong>`).
     The companion's own text cites `sec-7-1` by number for the same rule. A
     name-based citation cannot say which of the four sections is meant, so the
     plan cites the parent, `AMMP, section "Inbound: Deliver Notice and Inbound
     Message"`, and the gate refuses a name that matches more than one section.
     No other cited name is ambiguous. Within each draft the only duplicated
     section name is that one, in the core.
   - With the edits of section 4.3 applied in memory, the prototype reports no
     failures. Expected counts after the step: 13 names cited by the core's
     five schemas and 31 by the companion's five. The companion's 31 are the
     30 cited today plus the new one in `peer-notice` `in_reply_to`.

3. **Where the schemas are printed.** `draft/draft-amap.xml` has blocks
   captioned `schemas/submit-request`, `result`, `deliver-notice`,
   `inbound-message` and `binding-record`. `draft/peer/draft-ammp-peer.xml` has
   `schemas/peer-notice`, `peer-statement`, `peer-control`, `directory` and
   `roster`. No schema is printed in both. The caption (`<name>` inside the
   `<figure>`) is how check 1 already finds the file, and check 9 uses it to
   find the draft that prints a schema.

4. **The draft names.** The core cites the companion as
   `<reference anchor="AMMP-PEER">`, and the companion cites the core as
   `<reference anchor="AMMP">`. `drafts.py` already keys per-draft data on the
   resolved XML path (`ROSTER_PREFIXES`), and check 2 uses it, so a
   `CITATION_NAMES` map beside it follows the existing pattern and needs no
   Makefile change. The Makefile runs `check_render.py` on the two sources
   only.

5. **Timestamps.** A scan of every `ts` and `provisioned_ts` member in
   `fixtures/valid/` and `fixtures/invalid/` checked the RFC 3339 pattern and
   calendar validity (`datetime.fromisoformat`). Exactly 23 fail, all with the
   value `"t"`: `valid/notice-unknown-member.json`; 12 invalid `notice-*`
   (`attachment-bad-disposition`, `attachment-content-ref-trailing-newline`,
   `attachment-missing-disposition`, `attachment-ref-not-clean`,
   `attachment-sha-not-clean`, `attachment-traversal-ref`, `kind-peer`,
   `missing-preview`, `notice-id-trailing-newline`, `traversal-noticeid`,
   `version-1`, `wrong-kind`); 10 invalid `peer-*`
   (`attachment-ref-index-mismatch`, `exposure-missing-asserted-by`,
   `exposure-true-missing-last-ts`, `from-crlf`, `from-display-name`,
   `in-reply-to-encoded`, `kind-deliver`, `mailbox-inbox`,
   `message-id-encoded`, `notice-id-trailing-newline`). Each carries the text
   `"ts": "t"` exactly once. All `provisioned_ts` values are already date-times.
   - The schemas give `ts` only `minLength: 1`, so `"t"` never produced an error.
     Replacing it cannot change any fixture's error list. Section 7 compares
     the error lists before and after anyway.
   - **Not in scope, and must not change:** `invalid/statement-exposure-date-free-text.json`
     (`sender_exposure.window_start: "yesterday"`) and
     `invalid/statement-sender-since-date-only.json` (`sender_since:
     "2026-09-30"`). Their bad timestamps are the reason they fail, and neither
     is a `ts` or `provisioned_ts`. The signed cases under
     `fixtures/peer-signed/cases/` carry statements as base64 inside signed
     header fields. Some deliberately carry a `ts` that is not an instant, for
     example `mail-statement-ts-not-a-date.json`. They are not documents with a
     `ts` member, and editing them would break their signatures. Leave them
     alone.
   - `fixtures/peer-signed/check_cases.py` reads no `notice-*` or `peer-*`
     fixture. Nothing else reads a fixture's `ts`.
   - `invalid/peer-kind-deliver.json` is printed in the companion's Golden
     Examples (`fx-peer-kind-deliver-src`), so its block is resynced. No core
     block prints an affected fixture: `notice-unknown-member` left the draft
     in step 10.

6. **The companion's two `in_reply_to` summaries.** The conformance table cell
   (`sec-peer-conformance`, peer-notice row) reads "`in_reply_to` is REQUIRED
   on a reply (`sec-peer-corr`)". Its sentence id is `d96fd6ce61e0`, class
   `fixture` in `draft/peer/coverage.toml`, moved from the core by row 02-2.
   With the new text in section 4.4, `normative.extract` on the edited source
   loses `d96fd6ce61e0` and gains `660b7cd28a20`, and no other sentence
   changes. I checked this in memory against the real file: the cell's old
   string occurs exactly once.
   - The rule it summarizes, `0d5bd377d0d4` in `sec-peer-corr` ("A Peer Notice
     MUST carry in_reply_to if and only if the placing Runtime resolved it
     ..."), is `operational`, and its note points to the NOT-CHECKED docstring
     of `validate.py`. The re-keyed table sentence gets the same class: no
     document validator can see whether a Runtime resolved the key.
   - `sec-peer-corr`'s own table (`tab-peer-corr`) has a row with similar
     wording: "REQUIRED on a reply, and equal to the id being answered. A new
     task omits it." (`d2996014c24d`). The brief allows one companion prose
     edit, so this row is left alone. It is not inconsistent in place, because
     the if-and-only-if sentence follows it in the same section, and an
     unresolved reply key is refused, never placed. Out of scope (section 9).

7. **The site copies the schemas.** `site/build_site.py` copies `schemas/`
   verbatim into `docs/schemas/`. `python3 site/build_site.py --check` passes at
   the base, and it would fail once a description changes, so the step
   regenerates `docs/` with `python3 site/build_site.py` (never by hand). It is
   not part of CI. `site/assets/validator-schemas.js` embeds the schemas too,
   but it is generated by `site/tools/gen_validator_schemas.mjs` (node), not by
   `build_site.py`. It has been stale since the AMAP-to-AMMP rename: its
   descriptions still say "AMAP". A node comparison found its validation
   keywords identical to `schemas/` for all ten schemas. Only descriptions
   differ. Out of scope (section 9). Do not regenerate it here.

8. **Changes appendices.** The core's "Changes since draft-rapp-ammp-00"
   renders at 567 words, against the 600-word limit from step 10's acceptance,
   measured as step 10 section 7 measures it. That leaves room for the two
   short clauses in section 4.6. The companion's "Changes" is 227 words, with
   no limit. Neither entry may carry an uppercase BCP 14 keyword: `normative.py`
   reads `app-history`, so normdiff would report one as a new sentence, even in
   quotation marks. Its boilerplate filter matches only `"REQUIRED"` standing
   alone.

9. **Tools read, not run from memory.** `check_render.py` (checks 1 to 8,
   `section_numbers`, `check_core_citations`), `drafts.py`, `sync_sources.py`
   (header and fold), `normative.py` (`extract`, `SPLIT`, `sentence_id`,
   `in_coverage_scope`), `check_coverage.py` (stale-entry and class rules),
   `normdiff.py`, `fixtures/validate.py` (`check_document`, `main`), the
   Makefile, `.github/workflows/gates.yml`, `site/build_site.py`. The
   toolchain is xml2rfc 3.34.1 and Python 3.13.5.

10. **Dead ends to avoid.**
    - Do not rewrite a schema or fixture with `json.dump`: it would reformat
      the file and escape `—` and `§`. Edit the strings in place, with the Edit
      tool or an exact string replace. The fixtures are hand-formatted one or
      two lines per object.
    - Do not test the new check by mutating the working tree and running
      `git checkout` afterwards: that throws away uncommitted work. Section 7
      runs the mutations in a copy of the tree.
    - Do not cite "Field semantics and obligations" anywhere: it is ambiguous,
      and check 9 refuses it.
    - Do not hand-edit a `<sourcecode>` block or `dist/`. Run
      `make -C draft sync`, then `make -C draft`.

## 3. Files

| File | Change |
|---|---|
| `schemas/peer-notice.schema.json` | Top-level description: three citations (4.3). `message.in_reply_to` description rewritten (4.3). |
| `schemas/peer-statement.schema.json` | Top-level description: the lead citation's `AMMP` becomes `AMMP-PEER`. |
| `schemas/peer-control.schema.json` | The same. |
| `schemas/roster.schema.json` | The same. |
| `schemas/directory.schema.json` | Top-level description: the lead citation becomes `AMMP-PEER`. Two bare citations gain `AMMP, `. |
| `schemas/submit-request.schema.json` | `req_id` description (4.3). |
| 23 fixtures under `fixtures/valid/` and `fixtures/invalid/` (finding 5) | `"ts": "t"` becomes a date-time (4.5). |
| `draft/tools/drafts.py` | `CITATION_NAMES` map (4.1). |
| `draft/tools/check_render.py` | Check 9, its docstring entry, the counts line and the OK message (4.1). |
| `draft/Makefile` | The comment on the gates names check 9. No recipe change. |
| `draft/peer/draft-ammp-peer.xml` | The peer-notice row of the `sec-peer-conformance` table (4.4). The Changes appendix (4.6). Blocks resynced by `make -C draft sync`: `peer-notice`, `peer-statement`, `peer-control`, `directory`, `roster`, `invalid/peer-kind-deliver`. |
| `draft/draft-amap.xml` | The changes appendix (4.6). The `submit-request` block resynced. |
| `draft/peer/coverage.toml` | Entry `d96fd6ce61e0` re-keyed to `660b7cd28a20`, class `operational` (4.4). |
| `dist/draft-rapp-ammp-01.{xml,txt}`, `dist/draft-rapp-ammp-peer-00.{xml,txt}` | Regenerated by `make -C draft`. |
| `docs/schemas/*.json` | Regenerated by `python3 site/build_site.py`. |
| `revision/ledger.md` | Row 11-1 (section 5). |
| `CLAUDE.md` | Three known-open bullets removed. The gate list and the schema-description sentence updated (4.7). |
| `draft/README.md`, `WORKFLOWS.md` | Their `check_render.py` paragraphs name check 9 (4.7). |

Nothing else changes: not `IMPLEMENTING.md`, `CONFORMANCE.md`, `README.md`
(no count, version or file name changes), `spec/`, `site/` sources,
`.github/`, `fixtures/validate.py`, `fixtures/peer-signed/`, nor any
`fixtures.toml`.

## 4. Text changes

### 4.1 `draft/tools/drafts.py` and `draft/tools/check_render.py`: check 9

**`drafts.py`**: after `ROSTER_PREFIXES`, add:

```python
# The name each draft goes by when a schema's description cites it, as in
# 'AMMP, section "Versioning"': the anchor the other draft's <reference>
# gives it. check_render.py resolves each cited section name in that draft.
CITATION_NAMES = {CORE: "AMMP", PEER: "AMMP-PEER"}


def citation_name(xml) -> str | None:
    """The name schema descriptions cite the draft by (None if it has none)."""
    return CITATION_NAMES.get(Path(xml).resolve())
```

**`check_render.py`**: add check 9 to the docstring after check 8:

```
  9. Schema descriptions cite sections that exist. For every schema this
     draft prints (a figure captioned schemas/...), every "description"
     member, top-level or nested, is searched for section citations:
     'AMMP, section "X"' cites the core, 'AMMP-PEER, section "X"' the
     companion (drafts.CITATION_NAMES), and a bare 'section "X"' the draft
     that prints the schema; 'sections "X" and "Y"' cites each name. Each
     name must be the <name> of exactly one <section> of the draft cited
     (appendices included): none means a stale citation, more than one
     means a citation a reader cannot follow. A draft name outside
     CITATION_NAMES fails, and so does a schema whose top-level description
     does not begin its citations with the name of the draft that prints
     it. Whether the cited section says what the description claims is a
     matter for a reader; this check proves only that the reader can find
     it. A draft with no citation name gets no check 9.
```

Implement it with this function, or an equivalent one. It reads the schema
files from disk at the path the caption names. Check 1 already proves the
block equals the file.

```python
CITATION = re.compile(
    r'(?:\b([A-Z][A-Z0-9-]*), )?\bsections? '
    r'("[^"]+"(?:(?:, |,? and |,? or )"[^"]+")*)')


def section_names(root: ET.Element) -> dict[str, int]:
    """Section <name> text, whitespace collapsed -> how many sections carry it."""
    out: dict[str, int] = {}
    for s in root.iter():
        if _tag(s) != "section":
            continue
        n = next((c for c in s if _tag(c) == "name"), None)
        if n is not None:
            t = re.sub(r"\s+", " ", "".join(n.itertext())).strip()
            out[t] = out.get(t, 0) + 1
    return out


def _descriptions(node, path="$"):
    if isinstance(node, dict):
        for k, v in node.items():
            if k == "description" and isinstance(v, str):
                yield path, v
            else:
                yield from _descriptions(v, f"{path}.{k}")
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from _descriptions(v, f"{path}[{i}]")


def check_schema_citations(root: ET.Element, xml_path: Path) -> tuple[list[str], int]:
    home = drafts.citation_name(xml_path)
    if home is None:
        return [], 0
    names = {drafts.citation_name(d): section_names(ET.parse(d).getroot())
             for d in drafts.DRAFTS if d.exists()}
    errors, resolved = [], 0
    printed = [(e.text or "").strip() for e in root.iter()
               if _tag(e) == "name" and (e.text or "").strip().startswith("schemas/")]
    for src in printed:
        doc = json.loads((REPO / src).read_text(encoding="utf-8"))
        lead = None
        for path, text in _descriptions(doc):
            for m in CITATION.finditer(text):
                cited = m.group(1)
                if path == "$" and lead is None:
                    lead = cited or ""
                if cited is not None and cited not in names:
                    errors.append(f"{src} {path}: cites unknown draft {cited!r} "
                                  f"(known: {', '.join(sorted(names))})")
                    continue
                target = cited or home
                for name in re.findall(r'"([^"]+)"', m.group(2)):
                    count = names[target].get(name, 0)
                    resolved += 1
                    if count == 0:
                        errors.append(f"{src} {path}: {target} has no section named {name!r}")
                    elif count > 1:
                        errors.append(f"{src} {path}: {target} has {count} sections named "
                                      f"{name!r}; cite one a reader can find")
        if lead != home:
            errors.append(f"{src}: its description's first citation is "
                          f"{(lead or 'none')!r}; a schema printed in {drafts.rel(xml_path)} "
                          f"cites {home!r} first")
    return errors, resolved
```

Wire it into `main()` unconditionally, after `check_examples`:

```python
    cite_errors, n_cited = check_schema_citations(root, xml_path)
    errors += cite_errors
```

Then extend the counts line:
`print(f"check_render ({drafts.rel(xml_path)}): {n_checked} JSON sourcecode blocks inspected, {n_cited} schema-description section citations resolved")`.
Add `"every schema-description section citation resolves; "` to the OK
message. Expected after the step: 13 for the core and 31 for the companion
(finding 2). Before the schema edits, the companion run fails with the 14
problems of finding 2. That is the expected intermediate state, and nothing
else in check_render.py changes.

The implementer may refine names and messages. These may not change: what is
checked; resolving through drafts.py; skipping only a draft with no citation
name; and the four failure kinds (no section, ambiguous name, unknown draft,
wrong lead citation).

**`draft/Makefile`**: in the comment above `check:`, change the
`check_render.py` lines to:

```
#   check_render.py  the same equality re-derived from the XML, plus roster
#                    counts (each draft, by prefix), the companion's section
#                    numbers for the core, the section names the schema
#                    descriptions cite, the docName, and no host paths or
#                    personal identifiers
```

### 4.2 What the schema citations look like afterwards

A peer-lane schema begins with `AMMP-PEER, section "..."`. A core schema
begins with `AMMP, section "..."`. A bare `section "..."` is in the same draft
as the schema's first citation. A citation of the other draft names it.

### 4.3 Schema descriptions (exact strings)

Edit each file in place. Every other byte of the file stays as it is, and the
JSON escapes (`\"`) stay as the file has them. Below, `OLD → NEW` gives the
decoded text of the changed span.

**`schemas/peer-notice.schema.json`**, top-level `description`:
- `AMMP, section "The Peer-Origin Profile (Optional)"` → `AMMP-PEER, section "The Peer-Origin Profile (Optional)"`
- `envelope OPEN at every level per section "Versioning"` → `envelope OPEN at every level per AMMP, section "Versioning"`
- `both are dropped under the drop rule of section "Field semantics and obligations" (the profile's cross-lock, section "The Peer Tree").` → `both are dropped under the drop rule of AMMP, section "Inbound: Deliver Notice and Inbound Message" (the profile's cross-lock, section "The Peer Tree").`

**`schemas/peer-notice.schema.json`**, `properties.message.properties.in_reply_to.description`,
whole value:
- OLD: `present iff the placing runtime resolved it from its own ledger (a peer message id it issued or placed). REQUIRED on a result by prose; a fresh task omits it. Bare peer id, never the Message-ID-encoded form.`
- NEW: `present if and only if the placing runtime resolved it from its own ledger to a peer message id it issued or placed (section "Correlation and Replies"); a fresh task omits it. Bare peer id, never the Message-ID-encoded form.`

**`schemas/peer-statement.schema.json`**, top-level `description`:
- `AMMP, section "Peer Traffic Between Hosts"` → `AMMP-PEER, section "Peer Traffic Between Hosts"`. Its other citations already name companion sections.

**`schemas/peer-control.schema.json`**, top-level `description`:
- `AMMP, section "Control Notices"` → `AMMP-PEER, section "Control Notices"`.

**`schemas/roster.schema.json`**, top-level `description`:
- `AMMP, section "The Fleet Roster"` → `AMMP-PEER, section "The Fleet Roster"`.

**`schemas/directory.schema.json`**, top-level `description`:
- `AMMP, section "The Peer Directory"` → `AMMP-PEER, section "The Peer Directory"`
- `only the result (section "Outbound: Result") reports` → `only the result (AMMP, section "Outbound: Result") reports`
- `per the tolerance rule of section "Versioning"` → `per the tolerance rule of AMMP, section "Versioning"`

**`schemas/submit-request.schema.json`**, `properties.req_id.description`,
whole value:
- OLD: `monotonic per namespace; filename-safe (path authority is the filename, not this field — the filename-authority-for-paths obligation of section "Obligations").`
- NEW: `never reused for the life of the Namespace's outbound/ tree; filename-safe (path authority is the filename, not this field — the filename-authority-for-paths obligation of section "Obligations").`

No other description changes. In particular, `binding-record`,
`deliver-notice`, `inbound-message` and `result` are untouched.

### 4.4 Companion: the `sec-peer-conformance` table, peer-notice row

In `<section anchor="sec-peer-conformance">`, in the table row whose first
cell is `<strong>peer-notice</strong>`, third cell, replace exactly:

```
<tt>in_reply_to</tt> is REQUIRED on a reply (<xref target="sec-peer-corr"/>).
```

with:

```
<tt>in_reply_to</tt> MUST be present if and only if the placing Runtime resolved it from its own ledger to a peer message id that it issued or placed (<xref target="sec-peer-corr"/>).
```

The rest of the cell, including "The body spool and Sidecars are as for
deliver-notice.", stays as it is.

**`draft/peer/coverage.toml`**: replace the `[[sentence]]` entry with
`id = "d96fd6ce61e0"` by:

```toml
[[sentence]]
id = "660b7cd28a20"
section = "sec-peer-conformance"
class = "operational"
note = "The table's summary of 0d5bd377d0d4 (sec-peer-corr): whether the placing Runtime resolved the key is ledger state, in the NOT-CHECKED docstring of fixtures/validate.py. The optional members it lists are shown by valid/peer-minimal.json, valid/peer-result.json and valid/peer-exposure-true.json."
text = "message.{in_reply_to, references, task_id, thread_id, sender_standing, provenance, verdict, sender_exposure, attachments}; in_reply_to MUST be present if and only if the placing Runtime resolved it from its own ledger to a peer message id that it issued or placed ()."
```

If `check_coverage.py` reports a different id for the edited sentence, the
XML edit differs from 4.4. Fix the edit, not the id.

### 4.5 Fixtures: timestamps

In each of the 23 files of finding 5, replace the text `"ts": "t"` (once per
file) with:

- `"ts": "2026-09-03T12:05:00Z"` in `invalid/peer-exposure-true-missing-last-ts.json`.
  This is its window's `window_end`, as in its valid sibling `valid/peer-exposure-true.json`.
- `"ts": "2026-09-03T12:00:00Z"` in `invalid/peer-exposure-missing-asserted-by.json`.
  This is its window's `window_end`.
- `"ts": "2026-07-20T04:00:00Z"` in the other 21. This value is already used by
  valid `notice-*` fixtures.

Change nothing else in any fixture. Then `make -C draft sync` rewrites the
companion's `fx-peer-kind-deliver-src` block.

### 4.6 Changes appendices (`<section anchor="app-history" ...>`)

Neither entry may contain an uppercase BCP 14 keyword (finding 8).

**Core** (`draft/draft-amap.xml`, "Changes since draft-rapp-ammp-00"):
- In the bullet "**Two rules changed scope.**", replace
  `gone, because any value that is never reused interoperates. Rejecting or`
  with
  `gone, because any value that is never reused interoperates; the
  Submit-Request Schema (<xref target="app-a"/>) says the same. Rejecting or`.
- In the bullet "**Definitions and examples.**", replace
  `defines every timestamp as an <xref target="RFC3339"/> date-time. Sections`
  with
  `defines every timestamp as an <xref target="RFC3339"/> date-time, and every
  timestamp in the conformance fixtures is one. Sections`.
- The rendered appendix must stay at or under 600 words (section 7, step 6).
  The two clauses add about 20 words to 567.

**Companion** (`draft/peer/draft-ammp-peer.xml`, "Changes"):
- In the bullet "**Corrections.**", replace
  `Presentation names a verified statement as the other source of
  <tt>message.from</tt>; and two bullets titled "Written whole and atomically"
  are titled for the ordering rule they state.`
  with
  `Presentation names a verified statement as the other source of
  <tt>message.from</tt>; two bullets titled "Written whole and atomically" are
  titled for the ordering rule they state; and the summary of
  <tt>in_reply_to</tt> in <xref target="sec-peer-conformance"/> states the rule
  of <xref target="sec-peer-corr"/>, present if and only if the placing Runtime
  resolved it, where it had asked for the member on every reply.`
- After that bullet, before "**References.**", add:

```xml
        <li>
          <t><strong>Schema descriptions.</strong> The schemas
(<xref target="app-f"/>, <xref target="app-directory"/>,
<xref target="app-roster"/>) cite this document's sections as this
document's, where they had cited <xref target="AMMP"/> for sections that
moved here.</t>
        </li>
```

Keep the source line wrapping as it is around each edit. The exact line breaks
inside a `<t>` do not matter to the rendering.

### 4.7 Repository documents

**`CLAUDE.md`**, section "Known-wrong, unfixed":
- Remove the bullet beginning "**Some fixtures break the timestamp
  definition.**".
- Remove the bullet beginning "**Five schemas' descriptions cite the core for
  sections that are now in the companion.**".
- Remove the bullet beginning "**The `submit-request` schema's `req_id`
  description says "monotonic per namespace".**".
- Leave every other bullet, including the `validate.py` code-comment bullet
  and its parenthesis.

**`CLAUDE.md`**, the gate list under "Version state" ("Gates in `make -C
draft`:"): change the `check_render.py` item to:

```
- `check_render.py`: the same, plus per-draft roster counts, docName, no host
  paths, the companion's section numbers for the core, and that every section
  a schema description cites exists, once, in the draft it names;
```

**`CLAUDE.md`**, the paragraph "**The peer-origin profile is in the companion
draft.**": replace its last sentence ("The schema descriptions cite the
draft's section **names**; they and the draft must agree — a disagreement is a
finding, report it.") with:

```
The schema descriptions cite sections by **name**: `AMMP, section "..."` for
the core, `AMMP-PEER, section "..."` for the companion, and a bare
`section "..."` for the draft that prints the schema. `check_render.py` fails
on a name that is in no section of that draft, or in more than one. Whether
the section says what the description claims is still a reader's check: a
disagreement is a finding, report it.
```

**`draft/README.md`**, the `tools/check_render.py` item under "`make -C draft`
runs these for each draft": after "...against the core's own numbering.", add
the sentence: "For each schema a draft prints, it checks that every section
the schema's description cites is the name of exactly one section of the
draft it cites (`AMMP` or `AMMP-PEER`, or, bare, the draft that prints it)."

**`WORKFLOWS.md`**, the `tools/check_render.py` item: change "...and, for the
companion, that every section number it gives for the core is the number the
core gives that section." to "...for the companion, that every section number
it gives for the core is the number the core gives that section; and that
every section a schema description cites exists, once, in the draft it
names."

## 5. Proposed ledger

One normative sentence changes: the companion's table summary. No core
sentence changes. The schema descriptions are not draft prose, and normdiff
does not read `<sourcecode>`, so they get no rows. The `peer-notice`
`in_reply_to` description loses its "REQUIRED" and gains no keyword.

Append to `revision/ledger.md`:

| Id | Section (anchor) | -00 sentence (start) | Outcome | New text, or where the property is stated | Mechanism now lives |
|---|---|---|---|---|---|
| 11-1 | companion `sec-peer-conformance` (table, peer-notice row) | "message.{in_reply_to, …}; in_reply_to is REQUIRED on a reply ()." (`d96fd6ce61e0`) | keep | "message.{in_reply_to, references, task_id, thread_id, sender_standing, provenance, verdict, sender_exposure, attachments}; in_reply_to MUST be present if and only if the placing Runtime resolved it from its own ledger to a peer message id that it issued or placed ()." (`660b7cd28a20`). The table summarizes `sec-peer-corr` `0d5bd377d0d4`, unchanged; the summary had been looser than that rule. Re-keyed in `draft/peer/coverage.toml` as `operational` (was `fixture`), like `0d5bd377d0d4` | — |

Uncertainty: `keep` assumes the requirement is the one in `sec-peer-corr`, and
that this cell only summarizes it. Read on its own, the old cell asked less (it
did not forbid `in_reply_to` on an unresolved notice), so `restate` is
defensible. Section 8.3 explains the choice.

## 6. Acceptance

| # | Criterion (brief, unless marked "added") | Check |
|---|---|---|
| A1 | Each schema's descriptions cite sections that exist in the draft they name. The five peer-lane schemas cite `AMMP-PEER, section "..."` first, and the five core schemas cite the core's section names. | `make -C draft` (check 9) passes. Section 7 step 3 prints the lead citation per schema: `AMMP-PEER` for the five peer-lane schemas, `AMMP` for the five core ones. |
| A2 | `check_render.py` fails when an `AMMP, section "X"` names no section of the core, or an `AMMP-PEER, section "X"` names no section of the companion. | Section 7 step 4: each mutation in a copy of the tree produces its FAIL line, and the run exits 1. |
| A3 | The new check passes on the tree. | `make -C draft`. The counts line says 13 citations resolved for the core and 31 for the companion. |
| A4 | The `req_id` description says never reused for the life of the Namespace's `outbound/` tree, not "monotonic per namespace". | Section 7 step 5. |
| A5 | The `peer-notice` `message.in_reply_to` description drops "REQUIRED on a result by prose" and states the if-and-only-if-resolved rule. | Section 7 step 5. |
| A6 | The companion's `in_reply_to` summary is brought into line with `sec-peer-corr`. Its sentence has a ledger row and is re-keyed in `draft/peer/coverage.toml` with its real class. | `make -C draft normdiff BASE=rev-01`: the core reports nothing; the companion reports exactly `d96fd6ce61e0` removed and `660b7cd28a20` added. Ledger row 11-1 exists. `grep -c 'd96fd6ce61e0' draft/peer/coverage.toml` is 0, and `660b7cd28a20` is present with `class = "operational"`. `check_coverage.py` on the companion: 159 in scope, 63 fixture, 6 informative, 90 operational. |
| A7 | No schema keyword changes. Description text and the fixtures' `ts` values are the only changes to `schemas/` and `fixtures/`. | Section 7 step 2. |
| A8 | The only prose change to either draft is the companion's `in_reply_to` summary, apart from resynced blocks and the step's changes entries. | Section 7 step 7: the diff outside CDATA touches only the `sec-peer-conformance` cell and the two `app-history` sections. |
| A9 | Every fixture keeps its validation result, and the gate's counts are unchanged. Each invalid fixture still fails for the reason its name gives. | `python3 fixtures/validate.py`: "121 fixtures checked, 0 unexpected" and "114 signed peer cases and 10 MIME cases checked, RFC 8032 vectors ok, 0 unexpected". Section 7 step 2: every changed fixture's error list is identical before and after. |
| A10 | No fixture carries a `ts` or `provisioned_ts` that is not an RFC 3339 date-time. | Section 7 step 1 prints nothing. It covers `fixtures/valid/` and `fixtures/invalid/`, the documents with such members. The signed cases are out of scope (finding 5). |
| A11 | The synced blocks match. | `make -C draft sync` then `git status --short draft/` shows no further change, and `make -C draft` passes (`sync_sources.py` and check 1). |
| A12 | CLAUDE.md's known-open bullets on the five schema descriptions, the `req_id` description and the timestamp fixtures are removed. | Section 7 step 8. |
| A13 (added) | `docs/` agrees with `site/` and `schemas/`. | `python3 site/build_site.py --check`: "docs/ matches site/". |
| A14 (added) | The core's changes appendix is at most 600 words, and neither changes entry adds a normative sentence. | Section 7 step 6 prints ≤ 600. A6's normdiff shows nothing in `app-history`. |
| A15 (added) | The docs describing the gate name check 9: CLAUDE.md, `draft/README.md`, `WORKFLOWS.md`, the Makefile comment and the check_render docstring. | Section 7 step 8. |
| A16 (added) | Whole gate, reproducibility, `dist/` committed and current. No rights statement changes. Nothing outside section 3's files changes. | Section 7 steps 0, 9 and 10. |

## 7. Verification

Run from the repository root.

```sh
# 0. the gate (A3, A9, A11, A16)
python3 fixtures/validate.py && make -C draft && make -C draft reproducible
git status --short dist/            # nothing uncommitted after make (once committed)
make -C draft sync && git status --short draft/ dist/   # no change beyond what is committed

# 1. timestamps (A10): prints nothing
python3 - <<'EOF'
import json, glob, re, datetime
rx = re.compile(r'^\d{4}-\d{2}-\d{2}[Tt]\d{2}:\d{2}:\d{2}(\.\d+)?([Zz]|[+-]\d{2}:\d{2})$')
def ok(v):
    if not rx.match(v): return False
    try: datetime.datetime.fromisoformat(v.upper()); return True
    except ValueError: return False
def walk(o, p, f):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ("ts", "provisioned_ts") and isinstance(v, str) and not ok(v): print(f, p + "/" + k, v)
            walk(v, p + "/" + k, f)
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, f"{p}/{i}", f)
for f in sorted(glob.glob("fixtures/valid/*.json") + glob.glob("fixtures/invalid/*.json")):
    walk(json.load(open(f)), "", f)
EOF

# 2. schemas and fixtures: only descriptions and ts changed; same errors (A7, A9)
python3 - <<'EOF'
import json, subprocess, sys
sys.path.insert(0, "fixtures"); import validate as v
def show(p): return json.loads(subprocess.run(["git", "show", f"rev-01:{p}"], capture_output=True, text=True, check=True).stdout)
def strip(o):
    if isinstance(o, dict): return {k: strip(x) for k, x in o.items() if k != "description"}
    if isinstance(o, list): return [strip(x) for x in o]
    return o
changed = subprocess.run(["git", "diff", "--name-only", "rev-01", "--", "schemas", "fixtures"],
                         capture_output=True, text=True, check=True).stdout.split()
schemas = [p for p in changed if p.startswith("schemas/")]
fixtures = [p for p in changed if p.startswith("fixtures/")]
for p in schemas:
    print("schema", p, "keywords same" if strip(show(p)) == strip(json.load(open(p))) else "KEYWORDS DIFFER")
for p in fixtures:
    old, new = show(p), json.load(open(p))
    o, n = dict(old), dict(new); o.pop("ts", None); n.pop("ts", None)
    name = p.rsplit("/", 1)[1]
    same = v.check_document(name, old) == v.check_document(name, new)
    print("fixture", p, "only ts" if o == n else "OTHER CHANGE", "errors same" if same else "ERRORS DIFFER",
          len(v.check_document(name, new)), "errors")
print(len(schemas), "schemas,", len(fixtures), "fixtures")
EOF
# expected: 6 schemas (peer-notice, peer-statement, peer-control, directory, roster, submit-request),
# all "keywords same"; 23 fixtures, all "only ts" and "errors same";
# valid/notice-unknown-member.json shows 0 errors, every invalid one at least 1

# 3. lead citations (A1)
python3 - <<'EOF'
import json, glob, re
for f in sorted(glob.glob("schemas/*.json")):
    m = re.search(r'(?:\b([A-Z][A-Z0-9-]*), )?\bsections? "', json.load(open(f))["description"])
    print(f, m.group(1) if m else None)
EOF
# expected: AMMP-PEER for directory, peer-control, peer-notice, peer-statement, roster; AMMP for the other five

# 4. the new check fails on wrong citations, in a copy of the tree (A2)
tmp=$(mktemp -d)
tar --exclude=.git -cf - . | tar -C "$tmp" -xf -
( cd "$tmp" && python3 - <<'EOF'
def sub(p, old, new):
    s = open(p, encoding="utf-8").read(); assert old in s, (p, old)
    open(p, "w", encoding="utf-8").write(s.replace(old, new, 1))
# a companion section cited as the core's (the bug this step fixes)
sub("schemas/peer-control.schema.json", 'AMMP-PEER, section \\"Control Notices\\"', 'AMMP, section \\"Control Notices\\"')
# a companion citation naming no section of the companion
sub("schemas/roster.schema.json", 'AMMP-PEER, section \\"The Fleet Roster\\"', 'AMMP-PEER, section \\"The Fleet Rooster\\"')
# a core citation naming no section of the core
sub("schemas/result.schema.json", 'AMMP, section \\"Outbound: Result\\"', 'AMMP, section \\"Outbound: Results\\"')
# an ambiguous name, and an unknown draft name
sub("schemas/submit-request.schema.json", 'section \\"Obligations\\"', 'section \\"Field semantics and obligations\\"')
sub("schemas/binding-record.schema.json", 'AMMP, section \\"Binding Record\\"', 'AMAP, section \\"Binding Record\\"')
EOF
  python3 draft/tools/sync_sources.py --write >/dev/null
  python3 draft/tools/check_render.py draft/draft-amap.xml --docname draft-rapp-ammp-01 --roster; echo "core exit $?"
  python3 draft/tools/check_render.py draft/peer/draft-ammp-peer.xml --docname draft-rapp-ammp-peer-00 --roster --core draft/draft-amap.xml; echo "peer exit $?" )
rm -rf "$tmp"
# expected: both exit 1, and FAIL lines for: peer-control (AMMP has no section named 'Control Notices',
# and its first citation is 'AMMP'); roster (AMMP-PEER has no section named 'The Fleet Rooster');
# result (AMMP has no section named 'Outbound: Results'); submit-request (4 sections named
# 'Field semantics and obligations'); binding-record (unknown draft 'AMAP', and its first
# citation is 'AMAP'). No check 1 failure, because the blocks were resynced.

# 5. the two descriptions (A4, A5)
python3 - <<'EOF'
import json
r = json.load(open("schemas/submit-request.schema.json"))["properties"]["req_id"]["description"]
i = json.load(open("schemas/peer-notice.schema.json"))["properties"]["message"]["properties"]["in_reply_to"]["description"]
print("monotonic" in r, "never reused for the life of the Namespace's outbound/ tree" in r)   # False True
print("REQUIRED" in i, "if and only if the placing runtime resolved it" in i, "Correlation and Replies" in i)  # False True True
EOF

# 6. the core's changes appendix (A14): <= 600
awk '/^Appendix [A-Z]\.  Changes since draft-rapp-ammp-00$/{f=1} /^Authors. Addresses$/{f=0} f' \
  dist/draft-rapp-ammp-01.txt \
  | grep -v -E '^Rapp & Adams .*\[Page [0-9]+\]$|^Internet-Draft .*AMMP' | wc -w

# 7. normative diff and prose diff (A6, A8)
make -C draft normdiff BASE=rev-01
python3 draft/tools/check_coverage.py draft/peer/draft-ammp-peer.xml   # 159: 63 fixture, 6 informative, 90 operational
grep -n '^| 11-' revision/ledger.md                                      # one row, 11-1
python3 - <<'EOF'
import re, subprocess, difflib
for p in ("draft/draft-amap.xml", "draft/peer/draft-ammp-peer.xml"):
    old = subprocess.run(["git", "show", f"rev-01:{p}"], capture_output=True, text=True, check=True).stdout
    new = open(p, encoding="utf-8").read()
    cut = lambda s: re.sub(r"<!\[CDATA\[.*?\]\]>", "<![CDATA[]]>", s, flags=re.S).splitlines()
    for l in difflib.unified_diff(cut(old), cut(new), p, p, n=0, lineterm=""):
        print(l)
EOF
# expected: core: only lines inside <section anchor="app-history">; companion: the peer-notice
# cell of sec-peer-conformance and lines inside <section anchor="app-history">

# 8. documents (A12, A15)
grep -n 'Some fixtures break the timestamp\|Five schemas. descriptions cite\|monotonic per namespace' CLAUDE.md  # nothing
grep -n 'schema description' CLAUDE.md draft/README.md WORKFLOWS.md draft/Makefile draft/tools/check_render.py
python3 site/build_site.py --check                                        # docs/ matches site/

# 9. rights statements (A16): nothing
git diff rev-01 -- draft/draft-amap.xml draft/peer/draft-ammp-peer.xml | grep -E '^[-+].*(ipr=|submissionType=|category=|<author |<date )'

# 10. scope (A16)
git diff --stat rev-01
# expected: only the files of plan section 3 (plus revision/steps/11-*.md and revision/COUNT.jsonl,
# which the orchestrator writes)

# 11. read the rendering
# dist/draft-rapp-ammp-peer-00.txt: the Conformance table (peer-notice row), Appendix A
# (peer-notice, peer-statement, peer-control descriptions), Appendices B and C, Golden
# Examples (the peer-kind-deliver ts), the Changes appendix. dist/draft-rapp-ammp-01.txt:
# Appendix A (req_id), the changes appendix.
```

## 8. Deviations

### 8.1 The check resolves bare citations, and refuses ambiguous names, unknown draft names and a wrong lead

The brief names two failure cases, both for prefixed citations. Most citations
in the schemas are bare (`section "Versioning"`): 33 of the 43 names. A check
limited to prefixed citations would pass with `peer-notice` and `directory`
still citing "Versioning" bare, where a reader takes the draft printing the
schema to be meant, and the companion has no "Versioning" (finding 2). The
brief's goal is "each schema's description cites a section that exists in the
draft it names". A bare citation names the draft that prints it, so the check
resolves bare citations there. The other three rules come from the same goal:

- "Field semantics and obligations" exists four times in the core, so a
  citation of it does not let a reader find the section.
- An unknown draft name, such as the old `AMAP`, would otherwise go unchecked.
- The brief says the peer-lane schemas cite `AMMP-PEER`. The lead rule turns
  that statement into a check.

None of the four rules fails on the corrected tree. If the operator prefers the
brief's narrower check, the implementer drops the bare, ambiguity and lead
rules from `check_schema_citations`. The description edits in 4.3 stay right
either way.

### 8.2 Two citations change beyond the lead citations

`peer-notice` cited the drop rule as `section "Field semantics and
obligations"`. It now cites `AMMP, section "Inbound: Deliver Notice and
Inbound Message"`, the parent of `sec-7-1`, because the name alone is
ambiguous. `peer-notice` and `directory` qualify their core citations with
`AMMP, `. These are description edits, which the brief allows ("schema
`description` text").

### 8.3 Row 11-1 is `keep`

DESIGN section 3 defines `keep` as "wording may change, meaning does not", and
`restate` as "the requirement becomes the property it protects". The table
summarizes requirements stated elsewhere. It presents its rows "as rows of the
table in" the core's `sec-10-2`, which step 09 made a summary of the normative
schemas (row 09-11), and the cell itself points to `(sec-peer-corr)`. The
requirement the profile places on `in_reply_to` is
`0d5bd377d0d4`, and it does not change. The cell now says what that rule says.
Step 10's row 10-2 is the precedent: a sentence reworded to state an existing
rule exactly was `keep`. The cell's class changes from `fixture` to
`operational`, because the old class rested on fixtures showing the optional
members, and none of them can show the resolution rule the keyword carries.

### 8.4 Two short clauses in the core's changes appendix

Neither the `req_id` description nor the fixture timestamps change what the
core requires. The appendix's "Two rules changed scope" and "Definitions and
examples" bullets already describe the rules. A short clause in each records
that the printed schema and the suite now agree with them. Without them, the
reader of Appendix A would see a changed description with no note. If the
operator prefers no core entry, drop both clauses. Nothing else depends on
them.

## 9. Out of scope

- **`tab-peer-corr`'s row for `message.in_reply_to`** ("REQUIRED on a reply,
  and equal to the id being answered", `d2996014c24d`). It has the same wording
  as the summary this step fixes, but the if-and-only-if sentence follows it
  in its own section, so it is not inconsistent there. The brief allows one
  companion prose edit. Proposed for a Stage 2 editorial item.
- **`site/assets/validator-schemas.js`** (and `docs/assets/`, its copy). It is
  generated by `site/tools/gen_validator_schemas.mjs` and still carries the
  pre-rename "AMAP" descriptions. Its validation keywords match `schemas/`
  (finding 7). Regenerating it needs node and is a site change. It would also
  pick up this step's descriptions.
- **Enforcing the RFC 3339 format in the schemas.** The brief excludes it.
  `validate.py` supports no `format` keyword, and `ts` stays `minLength: 1`.
- **The `validate.py` and `peer-signed` code comments** that cite
  `spec/contract.md` sections: a separate known-open item.
- **The `attestation` naming question**: editor-first, not this step.
