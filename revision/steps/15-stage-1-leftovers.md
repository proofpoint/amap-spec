# Step 15: Stage 1 leftovers (plan)

The step can be planned as briefed. Nothing in it changes a decision in
`revision/DESIGN.md` section 2, and nothing in it changes the wire. The core
draft (`draft/draft-amap.xml`) is not touched at all, so the core's changes
appendix stays at 599 words and needs no new entry.

The step is `auto`. Two judgments in it are recorded in "Questions for the
editor" (section 10), each with the answer this plan takes. Neither needs to
block the merge: both follow a precedent that an `auto` step already set.

## 1. Outcome

When the step is done:

- **The companion's correlation table** (`tab-peer-corr`, in "Correlation and
  Replies") says, in its `message.in_reply_to` row, that the member is present
  if and only if the placing Runtime resolved it, the rule the section states
  three paragraphs later (`0d5bd377d0d4`). It no longer says "REQUIRED on a
  reply". The sentence is re-keyed in `draft/peer/coverage.toml` and has ledger
  row 15-1. The companion's "Changes" appendix records it in the "Corrections"
  bullet, beside step 11's matching fix of the conformance table.
- **`WORKFLOWS.md`**'s `check_render.py` item reads as one list again.
- **`draft/coverage.toml` has no unclassified sentence.** Each of the six
  baseline sentences (all in Volume Layout) has a real class, `operational`,
  with a note naming what makes it so and an operational check. The text of
  every one supports a class, so none is left unclassified.
- The baseline count in `CLAUDE.md`, `WORKFLOWS.md`, `draft/README.md` and the
  header of `draft/coverage.toml` follows `check_coverage.py`: none remains.
  CLAUDE.md's known-open bullet about the 6-sentence baseline is removed.

## 2. Findings

All checked on branch `step-15-stage-1-leftovers` (= `rev-01` at "step 14").
Toolchain: xml2rfc 3.34.1, Python 3.13.5.

1. **The gate is green at the base.** `python3 fixtures/validate.py`: "121
   fixtures checked, 0 unexpected", "114 signed peer cases and 10 MIME cases
   checked, RFC 8032 vectors ok, 0 unexpected". `make -C draft`: green.
   `check_coverage.py` reports, for the core, "92 normative sentences in
   scope: 24 fixture, 3 informative, 59 operational, 6 unclassified", and for
   the companion "159 ...: 63 fixture, 6 informative, 90 operational, 0
   unclassified". `python3 site/build_site.py --check`: "docs/ matches site/".

2. **The core has 92 sentences in scope, not 91.** `WORKFLOWS.md` and
   `draft/README.md` say "6 of the 91"; step 14 added `b24681b49141`. The
   rewrites in section 4 drop the in-scope total from both files, so they do
   not go stale again.

3. **The companion's table row.** `draft/peer/draft-ammp-peer.xml` line 546,
   inside `<table anchor="tab-peer-corr">` in `<section anchor="sec-peer-corr">`:
   `<td align="left">REQUIRED on a reply, and equal to the id being answered. A new task omits it.</td>`.
   The string occurs once in the file and nowhere else in `draft/`, `schemas/`,
   `IMPLEMENTING.md`, `CONFORMANCE.md`, `README.md` or `site/`.
   `normative.extract` yields one normative sentence from it, "REQUIRED on a
   reply, and equal to the id being answered." (`d2996014c24d`, class
   `operational` in `draft/peer/coverage.toml`, note "Required by prose only, on
   a reply; valid/peer-result.json shows the shape."). "A new task omits it."
   carries no keyword.
   - I applied the replacement of section 4.1 in memory and ran
     `normative.extract` on both versions: exactly one sentence changes,
     `d2996014c24d` out and `a0126050ff83` in, "MUST be present if and only if
     the placing Runtime resolved it from its own ledger to a peer message id
     that it issued or placed, and is then equal to the id being answered."
     `SPLIT` still separates "A new task omits it." (it starts with a capital
     after a full stop).
   - The wording follows step 11's fix of the conformance table (row 11-1,
     `660b7cd28a20`), which says "MUST be present if and only if the placing
     Runtime resolved it from its own ledger to a peer message id that it
     issued or placed". The neighbouring `message_id` row already opens with
     "MUST equal ...", so a keyword-led cell is the table's style.
   - `valid/peer-result.json` is the only valid `peer-*` fixture carrying
     `in_reply_to`.

4. **The six baseline sentences** (`draft/coverage.toml` lines 20 to 59; draft
   text at `draft/draft-amap.xml` lines 776 to 913):

   | id | section | sentence (start) |
   |---|---|---|
   | `1984d7dfd72d` | `sec-4-1` "Attribution by Namespace" | "A Runtime MUST reject a Submit Request whose agent_id, when present, does not match the Namespace ..." |
   | `fdb6c6a09de8` | `sec-4-1` "All writes are atomic" | "Readers MUST ignore *.tmp entries." |
   | `147b9121c88b` | `sec-4-1` "Single writer, single drainer" | "A Runtime MUST NOT run two concurrent drains of one Namespace, and a Connector MUST NOT run two concurrent writers into one." |
   | `3f9ea9bb8815` | `sec-4-1` "Byte-absence is the gate" | "The Runtime MUST NOT place non-clean bytes in an Agent's Namespace. content_ref is the Runtime's access grant ..." |
   | `151ad7e8ac0c` | `sec-4-2` (Deletion rights table, inbound row) | "Where a deployment leaves inbound writable, the Connector MAY move or delete ..., but MUST NOT depend on the ability." |
   | `e16428a415c0` | `sec-4-2` (same row, Basis cell) | "Absent a seam-visible consumption signal (), retention MUST be conservative and age-based." |

   Each obligation is about where a file was found, a directory entry, process
   concurrency, bytes on disk, or deletion over time. None is a property of a
   document, so `fixture` does not fit any of them, and each asks something
   checkable, so `informative` does not fit either. Each is `operational`.
   What supports each class:
   - `1984d7dfd72d`: the Namespace a request was found in is not a member of
     the request. `valid/request-attachments.json` and
     `valid/request-reply.json` carry `agent_id` and are valid whatever
     Namespace they sit in. The neighbouring `1938971e5823` and
     `fb781db6c125` ("Attribution by Namespace") are already `operational`.
   - `fdb6c6a09de8`: the NOT-CHECKED docstring of `fixtures/validate.py` lists
     "write-ordering / commit-sentinel atomicity (sidecars before
     req-<id>.json; `.tmp` + os.replace)". `IMPLEMENTING.md` section 7.1
     covers `.tmp` entries.
   - `147b9121c88b`: the docstring lists "single writer, single drainer per
     namespace ... an operational/deployment invariant no document validator
     can see (IMPLEMENTING.md section 4)".
   - `3f9ea9bb8815`: byte placement is sidecar file existence, in the
     docstring. The descriptor half (no `content_ref` or `sha256` on a
     non-clean Descriptor) is already classified `fixture` under `sec-7-2` as
     `544119e67923`, whose note says "Whether bytes were published only for
     clean Descriptors is filesystem behaviour (byte-absence, Volume Layout)".
     That note is the precedent for `operational` here.
   - `151ad7e8ac0c`: the docstring lists "connector tolerance of a read-only
     `inbound/` tree", with its prescribed check, and `bc8f8ab528a9` (the
     same obligation in `sec-4-1`) is `operational` with that note. The MAY
     in the sentence is a permission and adds nothing to check.
   - `e16428a415c0`: retention is Runtime behaviour over time. The Results row
     of the same table (`2ddec27c764a`, "SHOULD be age-based and generous")
     is `operational`, note "Deletion rights are filesystem behaviour; the
     retention age is deployment policy."
   - None of the six is one of the four sentences that bind "the deployment",
     which the brief leaves out. `151ad7e8ac0c` mentions a deployment, but
     binds the Connector.

5. **`check_coverage.py` rules** (read, not remembered): an `operational`
   entry needs a non-empty `note`; a `fixture` entry needs `fixtures` that
   exist; an `unclassified` entry needs `baseline = true`, and only the core may
   carry one. Nothing requires a baseline entry to exist, so an empty
   baseline passes. Nothing else in the tree counts baseline entries
   (`grep -rn baseline` over `*.py`, `Makefile`, `*.sh`, `*.yml`: only
   `check_coverage.py`, the Makefile comment, and the step-02 and step-03
   move scripts, which are history).

6. **The `WORKFLOWS.md` paragraph.** Step 11's commit changed "paths or
   personal identifiers, and, for the companion, ..." to "paths or personal
   identifiers, for the companion, ...; and that every section ...", which
   left a run-on list. The text is at `WORKFLOWS.md` lines 213 to 219.

7. **Where baseline counts are stated:** `CLAUDE.md` lines 306 to 312 ("6
   remain") and 369 to 370 (the known-open bullet); `WORKFLOWS.md` lines 220
   to 224; `draft/README.md` lines 110 to 113; the header comment of
   `draft/coverage.toml`, lines 7 to 18. Not in `README.md`, `CONFORMANCE.md`,
   `IMPLEMENTING.md`, `site/` or `docs/`. The `draft/Makefile` comment
   ("or unclassified (core baseline)") describes what the tool accepts,
   which stays true; leave it.

8. **The site** (`site/build_site.py`) reads neither draft, `WORKFLOWS.md` nor
   `coverage.toml`, so `docs/` needs no regeneration.

9. **No xref targets a table anywhere in either draft.** The Changes entry in
   section 4.2 therefore cites "the table of" `sec-peer-corr` rather than
   `xref target="tab-peer-corr"`, so as not to introduce a first table xref
   in a step that cannot look at the rendering's choice of label.

10. **Dead ends to avoid.**
    - Do not touch `draft/draft-amap.xml`. Nothing in this step needs it, and
      its changes appendix is at 599 of 600 words.
    - Do not reorder `draft/coverage.toml`; edit the six entries where they are.
    - Do not use `--emit` to produce the companion entry: it emits
      `class = "unclassified"`, which the companion refuses. Write the entry of
      section 4.3 by hand.
    - Do not hand-edit `dist/`; `make -C draft` regenerates it.
    - Do not reword the `sec-peer-corr` paragraph that holds `0d5bd377d0d4`;
      only the table cell changes.

## 3. Files

| File | Change |
|---|---|
| `draft/peer/draft-ammp-peer.xml` | The `message.in_reply_to` row of `tab-peer-corr` (4.1). The "Corrections" bullet of `app-history` (4.2). |
| `draft/peer/coverage.toml` | Entry `d2996014c24d` re-keyed to `a0126050ff83` (4.3). |
| `draft/coverage.toml` | Header comment (4.4). The six baseline entries classified (4.5). |
| `dist/draft-rapp-ammp-peer-00.{xml,txt}` | Regenerated by `make -C draft`. The core's `dist/` files do not change. |
| `WORKFLOWS.md` | The `check_render.py` item (4.6) and the `check_coverage.py` item (4.7). |
| `draft/README.md` | The `check_coverage.py` item (4.7). |
| `CLAUDE.md` | The coverage paragraph and the known-open bullet (4.7). |
| `revision/ledger.md` | Row 15-1 (section 5). |

Nothing else changes: not `draft/draft-amap.xml`, `schemas/`, `fixtures/`,
`IMPLEMENTING.md`, `CONFORMANCE.md`, `README.md`, `spec/`, `site/`, `docs/`,
`.github/`, `draft/tools/`, `draft/Makefile`, nor any `fixtures.toml`.
`revision/COUNT.jsonl` is the orchestrator's.

## 4. Text changes

### 4.1 Companion: `tab-peer-corr`, the `message.in_reply_to` row

In `<section anchor="sec-peer-corr">`, `<table anchor="tab-peer-corr">`,
replace exactly (one line):

```
              <td align="left">REQUIRED on a reply, and equal to the id being answered. A new task omits it.</td>
```

with:

```
              <td align="left">MUST be present if and only if the placing Runtime resolved it from its own ledger to a peer message id that it issued or placed, and is then equal to the id being answered. A new task omits it.</td>
```

The member cell (`<tt>message.in_reply_to</tt> (Peer Notice)`) and every other
row stay as they are.

### 4.2 Companion: "Changes" (`<section anchor="app-history" removeInRFC="true">`)

In the "**Corrections.**" bullet, replace exactly:

```
titled for the ordering rule they state; and the summary of
<tt>in_reply_to</tt> in <xref target="sec-peer-conformance"/> states the rule
of <xref target="sec-peer-corr"/>, present if and only if the placing Runtime
resolved it, where it had asked for the member on every reply.</t>
```

with:

```
titled for the ordering rule they state; and the summaries of
<tt>in_reply_to</tt> in <xref target="sec-peer-conformance"/> and in the table
of <xref target="sec-peer-corr"/> state that section's rule, present if and
only if the placing Runtime resolved it, where they had asked for the member
on every reply.</t>
```

No uppercase BCP 14 keyword may appear in the entry (`normative.py` reads
`app-history`, and normdiff would report one).

### 4.3 `draft/peer/coverage.toml`

Replace the entry

```toml
[[sentence]]
id = "d2996014c24d"
section = "sec-peer-corr"
class = "operational"
note = "Required by prose only, on a reply; valid/peer-result.json shows the shape."
text = "REQUIRED on a reply, and equal to the id being answered."
```

with

```toml
[[sentence]]
id = "a0126050ff83"
section = "sec-peer-corr"
class = "operational"
note = "The table's summary of 0d5bd377d0d4, which follows it in sec-peer-corr: whether the placing Runtime resolved the key is ledger state, listed in the NOT-CHECKED docstring of fixtures/validate.py. valid/peer-result.json shows a reply carrying it. Reworded in step 15 from d2996014c24d (\"REQUIRED on a reply\")."
text = "MUST be present if and only if the placing Runtime resolved it from its own ledger to a peer message id that it issued or placed, and is then equal to the id being answered."
```

If `check_coverage.py` reports a different id for the edited sentence, the XML
edit differs from 4.1. Fix the edit, not the id.

### 4.4 `draft/coverage.toml`: header comment

Replace lines 7 to 18 exactly:

```
# The entries marked `baseline = true` are the migration baseline: the 128
# sentences present when the draft XML became the canonical source
# (2026-09-24), recorded but not yet reasoned about (115 remain at
# draft-rapp-ammp-00, where every sentence the revision reworded was given its
# real class; 101 remain after the -01 revision moved the Peer Directory's 12
# to the companion, classified; 78 after the -01 rewrite of Volume Layout gave
# each sentence it reworded its real class; 27 after the -01 rewrite of the
# message sections classified every sentence in them; 6 after the -01 rewrite
# of Versioning and Conformance did the same). Classify them — fixture,
# operational or informative — as they are reviewed; that is how this file
# earns its keep. Never add an unclassified entry: a new sentence gets its real
# class when it lands.
```

with:

```
# The migration baseline was the 128 sentences present when the draft XML
# became the canonical source (2026-09-24), recorded unclassified with
# `baseline = true` and not yet reasoned about. 115 remained at
# draft-rapp-ammp-00, where every sentence the revision reworded was given its
# real class; 101 after the -01 revision moved the Peer Directory's 12 to the
# companion, classified; 78 after the -01 rewrite of Volume Layout gave each
# sentence it reworded its real class; 27 after the -01 rewrite of the message
# sections classified every sentence in them; 6 after the -01 rewrite of
# Versioning and Conformance did the same; and none once the last six, in
# Volume Layout, were classified. Never add an unclassified entry: a new
# sentence gets its real class when it lands.
```

### 4.5 `draft/coverage.toml`: the six entries

Edit each entry in place. Keep `id`, `section` and `text` byte for byte. Set
`class = "operational"`, delete the `baseline = true` line, and add the `note`
line after `class` (the field order the file already uses). Notes, exactly:

- `1984d7dfd72d`:
  `note = "Attribution is by the Namespace a request was found in, which is not a member of any document: valid/request-attachments.json and valid/request-reply.json carry agent_id and are valid in any Namespace. Check: place a request whose agent_id names another Agent in a Namespace and confirm a rejected Result there, and nothing sent as the other Agent. Classified in step 15."`
- `fdb6c6a09de8`:
  `note = "Listed in the NOT-CHECKED docstring of fixtures/validate.py: write-ordering and commit-sentinel atomicity (.tmp then rename). A .tmp entry is a directory entry, not a document. Check: leave a complete, valid request under a name ending in .tmp in outbound/, and a notice the same way in inbound/notices/, and confirm that neither is acted on nor surfaced (IMPLEMENTING.md section 7.1). Classified in step 15."`
- `147b9121c88b`:
  `note = "Listed in the NOT-CHECKED docstring of fixtures/validate.py: single writer, single drainer per Namespace, an operational and deployment invariant. Check: start a second Runtime drain, and a second Connector writer, on one Namespace and confirm neither runs alongside the first (IMPLEMENTING.md section 4). Classified in step 15."`
- `3f9ea9bb8815`:
  `note = "Byte placement is sidecar existence, listed in the NOT-CHECKED docstring of fixtures/validate.py. The descriptor half (no content_ref or sha256 on a non-clean Descriptor) is classified fixture under sec-7-2 as 544119e67923. Check: deliver mail with an attachment the Runtime strips or quarantines and confirm that no bytes for its ordinal appear in the Namespace. Classified in step 15."`
- `151ad7e8ac0c`:
  `note = "Listed in the NOT-CHECKED docstring of fixtures/validate.py: connector tolerance of a read-only inbound tree; the prescribed check is in the Conformance section, as for bc8f8ab528a9. The MAY is a permission and adds nothing to check. Classified in step 15."`
- `e16428a415c0`:
  `note = "Runtime retention over time is behaviour no document shows, and the retention age is deployment policy, as for 2ddec27c764a. Check: confirm the Runtime removes inbound artifacts only after a configured age, and on no signal from the Connector. Classified in step 15."`

After the edit, `grep -c 'baseline = true' draft/coverage.toml` is 0 and
`grep -c 'class = "unclassified"' draft/coverage.toml` is 0.

### 4.6 `WORKFLOWS.md`: the `check_render.py` item

Replace exactly:

```
- `tools/check_render.py`: the same equality re-derived from the XML, plus the
  roster counts (each draft counts the fixtures whose prefix it owns, and
  every fixture belongs to exactly one draft), the pinned draft name, no host
  paths or personal identifiers, for the companion, that every section
  number it gives for the core is the number the core gives that section;
  and that every section a schema description cites exists, once, in the
  draft it names.
```

with:

```
- `tools/check_render.py`: the same equality re-derived from the XML, plus the
  roster counts (each draft counts the fixtures whose prefix it owns, and
  every fixture belongs to exactly one draft); the pinned draft name; no host
  paths or personal identifiers; for the companion, that every section
  number it gives for the core is the number the core gives that section;
  and that every section a schema description cites exists, once, in the
  draft it names.
```

### 4.7 The baseline count in the repository documents

**`WORKFLOWS.md`**, replace exactly:

```
  is classified. The 128 sentences present at the switch were recorded as an
  unclassified baseline; 6 of the 91 now in the core's scope are still
  unclassified, and working them down is the backlog. The companion has no
  baseline, and the check refuses one there.
```

with:

```
  is classified. The 128 sentences present at the switch were recorded as an
  unclassified baseline; every one has since been given its real class. The
  companion has no baseline, and the check refuses one there.
```

**`draft/README.md`**, replace exactly:

```
  present at the switch were an unclassified **baseline**; 6 of the 91 now
  in the core's scope are still unclassified. Classify them as you review
  them, and never add a new unclassified entry. `--emit` prints stubs for new
```

with:

```
  present at the switch were an unclassified **baseline**; every one has
  since been classified. Never add a new unclassified entry. `--emit` prints stubs for new
```

(The implementer may rewrap the paragraph; the words are what matter.)

**`CLAUDE.md`**, in "Two workflows, and which direction a change is
travelling", replace exactly:

```
marked `baseline = true` and unclassified; 6 remain. Rewording a baseline
sentence changes its hash, so the reworded sentence gets its real class. Working that list down is real
progress. **Never add an unclassified entry** to silence a new-sentence
failure: give the sentence its real class, which is the point of the gate.
```

with:

```
marked `baseline = true` and unclassified; every one has since been given
its real class, so none remains. **Never add an unclassified entry** to
silence a new-sentence failure: give the sentence its real class, which is
the point of the gate.
```

**`CLAUDE.md`**, in "Known-wrong, unfixed", delete the bullet:

```
- **`draft/coverage.toml` has a 6-sentence unclassified baseline.**
  Classifying each (fixture, operational, informative) is real progress.
```

Leave every other bullet. The "Version state" table carries no baseline count
and does not change.

## 5. Proposed ledger

One normative sentence changes. The six classifications change no sentence
(step 03's row 03-1 is the precedent: "a classification, not a normative
change"), so they get no rows. The WORKFLOWS.md and documentation edits are
not draft text.

Append to `revision/ledger.md`:

| Id | Section (anchor) | -00 sentence (start) | Outcome | New text, or where the property is stated | Mechanism now lives |
|---|---|---|---|---|---|
| 15-1 | companion `sec-peer-corr` (`tab-peer-corr`, `message.in_reply_to` row) | "REQUIRED on a reply, and equal to the id being answered." (`d2996014c24d`) | keep | "MUST be present if and only if the placing Runtime resolved it from its own ledger to a peer message id that it issued or placed, and is then equal to the id being answered." (`a0126050ff83`). The table summarizes `0d5bd377d0d4`, which follows it in the same section, unchanged; the summary had been looser than that rule. As row 11-1 for the conformance table. Re-keyed in `draft/peer/coverage.toml`, `operational` as before | — |

Uncertainty: read alone, the old cell did not forbid `in_reply_to` on a
notice whose key the Runtime did not resolve, so `restate` is defensible.
`keep` follows row 11-1, where the same reasoning was accepted (step 11 plan,
8.3): the requirement is `0d5bd377d0d4`, and it does not change.

## 6. Acceptance

| # | Criterion (brief, unless marked "added") | Check |
|---|---|---|
| A1 | The companion's `tab-peer-corr` `in_reply_to` row is in line with the if-and-only-if rule that follows it. | `grep -c 'REQUIRED on a reply' draft/peer/draft-ammp-peer.xml` is 0; `grep -c 'MUST be present if and only if the placing Runtime resolved it from its own ledger to a peer message id that it issued or placed, and is then equal to the id being answered.' draft/peer/draft-ammp-peer.xml` is 1. |
| A2 | `WORKFLOWS.md`'s gate paragraph is repaired. | `grep -n 'personal identifiers; for the companion' WORKFLOWS.md` finds the line; reading lines 213 to 219 gives one list separated by semicolons. |
| A3 | Each of the 6 baseline sentences gets a real class where its text supports one; any left unclassified says why in its note. | `check_coverage.py` on the core: "92 normative sentences in scope: 24 fixture, 3 informative, 65 operational, 0 unclassified". `grep -c 'baseline = true' draft/coverage.toml` is 0. Each of the six ids has a `note` (section 7 step 3). |
| A4 | The gate passes. | `python3 fixtures/validate.py && make -C draft` (counts as in finding 1); `make -C draft reproducible`. |
| A5 | The baseline count in CLAUDE.md, WORKFLOWS.md and `draft/README.md` follows `check_coverage`. | Section 7 step 4: no "6 remain", "6 of the 91" or "6-sentence" left; each file says the baseline has been classified. |
| A6 | Each changed normative sentence has a ledger row. | `make -C draft normdiff BASE=rev-01`: the core reports no change; the companion reports exactly `d2996014c24d` removed and `a0126050ff83` added. Ledger row 15-1 exists and names both. |
| A7 (added) | The companion's re-keyed entry is classified, and the companion's counts are unchanged. | `check_coverage.py draft/peer/draft-ammp-peer.xml`: "159 ...: 63 fixture, 6 informative, 90 operational, 0 unclassified". `grep -c d2996014c24d draft/peer/coverage.toml` is 0. |
| A8 (added) | Stage 2 rules: no wire change; the core is untouched, so it stays at most 24,000 words and its changes appendix at 599. | `git diff --name-only rev-01 -- schemas fixtures draft/draft-amap.xml dist/draft-rapp-ammp-01.xml dist/draft-rapp-ammp-01.txt` prints nothing. |
| A9 (added) | The companion's Changes entry records the fix and carries no BCP 14 keyword. | normdiff (A6) shows nothing in `app-history`; section 7 step 6 shows the new clause in the rendering. |
| A10 (added) | Only the files of section 3 change; no rights statement changes; no host path or other product named. | Section 7 steps 7 and 8; `check_render.py` (host paths) is part of `make -C draft`. |

## 7. Verification

Run from the repository root.

```sh
# 0. the gate (A4)
python3 fixtures/validate.py && make -C draft && make -C draft reproducible
git status --short dist/            # nothing uncommitted once committed

# 1. the companion row (A1)
grep -c 'REQUIRED on a reply' draft/peer/draft-ammp-peer.xml       # 0
grep -n 'and is then equal to the id being answered. A new task omits it.' draft/peer/draft-ammp-peer.xml   # one line, in tab-peer-corr

# 2. normative diff and ledger (A6, A9)
make -C draft normdiff BASE=rev-01
# expected: core, nothing; companion, d2996014c24d removed, a0126050ff83 added, nothing else
grep -n '^| 15-' revision/ledger.md                                # one row, 15-1

# 3. coverage (A3, A7)
python3 draft/tools/check_coverage.py                              # 92: 24 fixture, 3 informative, 65 operational, 0 unclassified
python3 draft/tools/check_coverage.py draft/peer/draft-ammp-peer.xml  # 159: 63 fixture, 6 informative, 90 operational, 0 unclassified
grep -c 'baseline = true' draft/coverage.toml                      # 0
python3 - <<'EOF'
import tomllib
want = {"1984d7dfd72d", "fdb6c6a09de8", "147b9121c88b", "3f9ea9bb8815", "151ad7e8ac0c", "e16428a415c0"}
d = {e["id"]: e for e in tomllib.load(open("draft/coverage.toml", "rb"))["sentence"]}
for i in sorted(want):
    e = d[i]; print(i, e["class"], "baseline" in e, bool(e.get("note")))   # operational False True
EOF
git diff rev-01 -- draft/coverage.toml | grep '^[-+]text'           # nothing: no text field changed

# 4. documents (A5)
grep -n '6 remain\|6 of the 91\|6-sentence' CLAUDE.md WORKFLOWS.md draft/README.md draft/coverage.toml   # nothing
grep -n 'baseline' CLAUDE.md WORKFLOWS.md draft/README.md

# 5. WORKFLOWS paragraph (A2)
sed -n '/tools\/check_render.py`: the same equality/,/draft it names\./p' WORKFLOWS.md

# 6. the companion rendering
# Read dist/draft-rapp-ammp-peer-00.txt: Table 1 "Correlation members on the peer lane"
# (the in_reply_to row), and the "Changes" appendix's Corrections bullet.

# 7. scope (A8, A10)
git diff --name-only rev-01
# expected: CLAUDE.md, WORKFLOWS.md, draft/README.md, draft/coverage.toml,
# draft/peer/coverage.toml, draft/peer/draft-ammp-peer.xml,
# dist/draft-rapp-ammp-peer-00.xml, dist/draft-rapp-ammp-peer-00.txt,
# revision/ledger.md, plus revision/steps/15-*.md and revision/COUNT.jsonl
git diff --name-only rev-01 -- schemas fixtures draft/draft-amap.xml dist/draft-rapp-ammp-01.xml dist/draft-rapp-ammp-01.txt   # nothing

# 8. rights statements (A10): nothing
git diff rev-01 -- draft/peer/draft-ammp-peer.xml | grep -E '^[-+].*(ipr=|submissionType=|category=|<author |<date )'
```

## 8. Deviations

- **"6 of the 91" becomes no number at all**, rather than "0 of the 92". The
  in-scope total changes with every step that adds a sentence (finding 2 shows
  it was already stale); the baseline count, which is what the brief asks
  these files to follow, is now simply "none".
- **The `draft/coverage.toml` header comment** is reworded (4.4), though the
  brief names only CLAUDE.md, WORKFLOWS.md and `draft/README.md`. It is the
  fourth place that states the count, and it told the reader to "classify
  them".
- **The companion's Changes entry** extends step 11's Corrections clause
  rather than adding a bullet. The companion's appendix has no word limit,
  but one clause covering both summaries says it once.

## 9. Out of scope

- **The four sentences that bind "the deployment"**: the brief leaves them
  out (operator, step 10).
- **Retiring the baseline mechanism** in `draft/tools/check_coverage.py` (the
  `unclassified` class and the `baseline` flag) and the `draft/Makefile`
  comment that names it. With the baseline empty the class is unused, but the
  tool's refusal of a new unclassified entry still depends on it; changing the
  gate is not this step.
- **`site/assets/validator-schemas.js`** (stale descriptions; step 11 plan,
  section 9) and the `validate.py` code comments citing `spec/` sections: other
  known-open items.

## 10. Questions for the editor

Neither blocks the step. Each records a judgment the plan makes, with the
answer it takes, so the editor can reverse it later in an ordinary PR.

1. **Row 15-1 is `keep`, and the cell keeps a keyword.** The alternatives are
   `restate`, or a keyword-free cell that points to the rule below it (a
   `demote` as a duplicate of `0d5bd377d0d4`). Recommendation: `keep` with the
   keyword, as step 11 did for the conformance table (row 11-1), because the
   brief asks for the same treatment and the table's other rows state their
   requirements with keywords.
2. **`3f9ea9bb8815` (byte-absence) is `operational`, not `fixture`.** The
   descriptor half is fixture-pinned, but under `sec-7-2` (`544119e67923`),
   whose own note calls byte-absence filesystem behaviour. Classing this
   sentence `fixture` with the not-clean fixtures would claim a document check
   proves bytes are absent, which it cannot. Recommendation: `operational`, as
   planned.
