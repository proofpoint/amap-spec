# Step 04: Cut Historical Background to "Changes since -00" (plan)

The step can be planned as briefed. Nothing here changes a decision in
`revision/DESIGN.md` section 2. The operator should know about three things:

- **"No normative sentence changes" is read as "no requirement changes".** The
  appendix is informative and outside coverage scope, but five of its history
  sentences carry RFC 2119 capitals (they quote or describe rules from earlier
  contract versions). `normdiff.py` will report all five as removed from the
  core. The ledger gets five `demote` rows (04-1 to 04-5). Each row names the
  live rule in the draft and where the history now lives. No requirement in
  either draft changes. See Deviation 8.1.
- **The companion gets a short "Changes" appendix** (about 100 words). It is a
  new -00, but its content is not new: it says the text came from
  draft-rapp-ammp-00 with no change to its requirements. See 4.3.
- **The house style changes.** Until now the rule was "leave a wrong bullet
  standing and attach a Correction". It now applies only to the frozen history
  before the -00. For the changes lists, the rule becomes: entries may be
  rewritten until a revision is posted; once a revision is posted its text is
  fixed on the Datatracker, and a correction goes in as a new entry in the next
  revision's list. CLAUDE.md, WORKFLOWS.md, CONTRIBUTING.md, README.md and
  `draft/README.md` are updated to say so (4.4). A recommended PLAN.md
  convention for later steps is in Deviation 8.3. It is the operator's to add.

## 1. Outcome

The core's appendix `app-history` is titled "Changes since draft-rapp-ammp-00".
It is still `removeInRFC="true"` and still marked *(Informative.)*. It has one
lead paragraph and a one-bullet list, about 170 rendered words. The lead
paragraph says where the earlier history is: the posted -00's Historical
Background appendix, the frozen `spec/contract.md` and the repository's git
history. The bullet says the peer-origin profile, the Peer Directory and the
Fleet Roster moved to the companion. Its seven subsections are gone, and so
are their anchors (`sec-hist-00`, `sec-hist-versioning` and five more).

The one cross-reference that said the appendix "records the history"
(`sec-10-1`) now says the appendix says where the history is recorded.

The companion gains a final appendix, `app-history`, titled "Changes" (about
100 words, `removeInRFC="true"`). It says where its text came from.

The six repository documents no longer describe the appendix as the version
history. They state the new house style.

The core rendering shrinks by about 4,000 words (29,589 to about 25,600).
`normdiff.py rev-01` reports 5 removed sentences in the core, all in the
appendix, and nothing else in either draft. The gate is green.

## 2. Findings

All checks were run on branch `step-04-history-changes` (= `rev-01`, tree clean).

1. **Where the appendix is.** `draft/draft-amap.xml` lines 3808–4265:
   `<section anchor="app-history" removeInRFC="true">` with the subsections
   `sec-hist-00`, `sec-hist-versioning`,
   `sec-draft-the-protocol-is-amap-the-outbound-extension-space-the-peer-origin-profiles-schema`,
   `sec-direction-aware-tolerance-and-six-closed-safety-holes`,
   `sec-inbound-byte-access-in-force`, `sec-deletion-rights-read-only-inbound`,
   `sec-the-body-spool-and-three-optional-result-members`,
   `sec-attachments-and-contractversion-required` and
   `sec-fixture-identifier-normalization`. It is the last child of `<back>`
   (line 4266 is `  </back>`). In `dist/draft-rapp-ammp-01.txt` it is Appendix I.
   It runs about 3,955 words, counted from its heading to "Authors' Addresses".
2. **Who points into it** (a script over every `xref`/`eref target`, inside
   and outside the appendix):
   - From outside: `app-history` only. Line 329 (Conventions: the list of
     informative parts) still holds after the change. Line 1839 (`sec-10-1`,
     "Why the wire version is "2"") says it "records the history", which will no
     longer be true, so that line is changed (4.2).
   - Nothing outside the appendix targets `sec-hist-00`, `sec-hist-versioning`
     or any other subsection anchor. The companion cites core anchors
     (`relative="#…"`), and none of them is in the appendix. Deleting the
     subsections renumbers nothing the companion cites: `app-history` is the
     last appendix, and its letter (I) does not move.
   - Only three targets are cited by the appendix and nowhere else:
     `sec-hist-00`, `sec-hist-versioning` (both deleted) and `sec-why-ietf`
     (a section; it may go uncited). No `<reference>` loses its last citation,
     so the references section needs no change.
   - The companion has no history or changes appendix today. Its last appendix
     is `app-h`, and `</back>` follows it.
3. **The keyword-bearing sentences in the appendix.** `normative.extract()`
   finds 5 in the core appendix (ids `745e718f6cb7`, `435905c9f293`,
   `8ed8b7eea1c9`, `d4a5c6c098b7`, `105b277a4d04`). All five are outside
   coverage scope (`in_coverage_scope()` is false for `app-history` and every
   `sec-hist*`/`sec-draft*`/`sec-del*`/`sec-att*` anchor). No `coverage.toml`
   entry names them (`grep hist draft/coverage.toml` is empty). So
   `check_coverage.py` is unaffected, and `normdiff.py` will list all five as
   removed. Where each one's live rule and history now are is recorded in the
   ledger rows (section 5). I checked each:
   - `745e718f6cb7` (the prior presentation rule): the live rule is in the
     companion, `sec-peer-presentation`. The sentence exists only in the -00's
     appendix, not in `spec/peer-origin.md`.
   - `435905c9f293` (the two signed schemas, added at 3.1.0): live in the
     companion, `sec-peer-stmt`, `sec-peer-control` and `app-f`. The sentence
     exists only in the -00.
   - `8ed8b7eea1c9` (`outbound/ext/<name>/`): live in the core, `sec-4-1`
     (line 943). The history is in `spec/contract.md` §7 (the 3.1.0 entry).
   - `d4a5c6c098b7` (the `reason_code` rules): live in the core, `sec-6-1`
     (line 1266ff.). The history is in `spec/contract.md` §7 (line 858, the
     2.3.0 entry).
   - `105b277a4d04` (`contract_version` REQUIRED): live in the core, `sec-10-2`.
     The history is in `spec/contract.md` §7 (line 814).
4. **Where the history lives after the cut.** `spec/contract.md` §7 (lines
   763–1186) holds the entries for v2.1.0 to v3.1.0. Two parts of the appendix
   are in no frozen file: the -00 entry (`sec-hist-00`) and "How the versioning
   rules came about" (`sec-hist-versioning`, moved into the appendix from the
   protocol sections at the -00). Both are in the posted -00 on the
   Datatracker, and in git: `dist/draft-rapp-ammp-00.{xml,txt}` were removed
   in step 01 but remain in history. D4 says "the frozen `spec/contract.md`
   and git", so this is consistent with it. The new lead paragraph names the
   -00's appendix as well, because a reader of the draft cannot see git.
5. **A scratch build of the planned change.** I copied the repository (`tar`,
   without `.git` and `docs/`) to the scratchpad. I applied 4.1, 4.2 and 4.3
   with the wording below (4.1's bullet then said "moved without change to";
   the final wording below differs by a few words) and ran `make -C draft`.
   Results:
   - xml2rfc 3.34.1: no new warnings. The only two are the existing
     `consensus="true"` notice and the document-date notice.
   - `check_render` OK for both drafts. The roster regex
     (`(\d+)\s+fixtures\D*(\d+)\s+valid and (\d+)\s+invalid`) takes the first
     match, which is in `app-h`. It never depended on the appendix, but the new
     text must not state fixture counts, so that it stays out of the regex's
     reach.
   - `check_coverage`: core `137 … 101 unclassified`, companion `160 … 0
     unclassified`, both OK. This is unchanged from today.
   - `fixtures/validate.py`: 121 / 0 unexpected; 114 + 10 / 0 unexpected.
   - The core appendix rendered at **166 words** (heading to "Authors'
     Addresses", page headers and footers removed). The companion appendix
     rendered at **100 words**. The core rendering came to 25,590 words.
   - A normative extract diff, original against scratch: core 5 removed (the
     five above), 0 added. Companion: nothing.
   - `check_render`'s forbidden substrings are `/home/`, `Users/` and
     `@gmail.com`, so a repository-relative `spec/contract.md` in the text is
     allowed.
6. **The companion's check 8** (`check_render.py --core`) requires every
   `<xref target="AMMP" relative="#…">` to carry the core's section number. A
   bare `<xref target="AMMP"/>` is allowed. The companion appendix uses only
   bare xrefs and names the core appendix by its title. **Dead end:** do not
   write `section="I"` or `relative="#app-history"`. The core's appendix
   letters move when steps 07–10 restructure, and a pinned letter in removable
   text is churn for no reader.
7. **Doc sweep** (`grep -n -i 'historical\|house style\|correction\|version
   history\|change log\|changelog'` over the six named files plus
   `CONSUMERS.md`, `SECURITY.md`, `SANDY-FEATURE.md`):
   - Made false by this step: CLAUDE.md lines 66–69 and 315–319; WORKFLOWS.md
     lines 61, 92 and 141–147; README.md lines 203–204; `draft/README.md`
     lines 35–36; CONTRIBUTING.md lines 71–75.
   - Still true, leave: CLAUDE.md line 206 ("§7 keeps the v2.1.0 bullet
     standing" means the frozen `spec/contract.md` §7, which still does) and
     line 399 (CLAUDE.md's own correction, "per §7's house style"); WORKFLOWS.md
     line 173 ("Writing a changelog is not telling anyone"); CONSUMERS.md line
     53.
   - CONFORMANCE.md: no sentence mentions the history or the appendix (its two
     "FROZEN history" lines are about `spec/`). No change.
   - `site/src/changelog.html` line 20 says the history "is the 'Historical
     Background' appendix of the draft". The site describes the posted -00, in
     which that is true. Steps 01 and 03 made the same call for `site/`. Leave
     it, and update it when the -01 is posted (section 9).
   - `spec/contract.md`'s header calls the history "the draft's Change Log".
     The file is frozen, so leave it.
   - `.claude/`, `schemas/`, `fixtures/*.py`, `draft/tools/`, both
     `coverage.toml` and both `fixtures.toml` do not mention the appendix.
8. **No tool needs to change.** No gate script reads the appendix. `normdiff.py`
   compares sentence ids, and with nothing added there is nothing to pair as
   "changed", so the five show up as "removed".

## 3. Files

| File | Change | Purpose |
|---|---|---|
| `draft/draft-amap.xml` | edit | replace `app-history` (4.1); one sentence in `sec-10-1` (4.2) |
| `draft/peer/draft-ammp-peer.xml` | edit | new final appendix `app-history`, "Changes" (4.3) |
| `dist/draft-rapp-ammp-01.{xml,txt}`, `dist/draft-rapp-ammp-peer-00.{xml,txt}` | regenerated | by `make -C draft`, never by hand |
| `revision/ledger.md` | append rows 04-1 to 04-5 | section 5 |
| `CLAUDE.md` | edit | 4.4 (a), (b) |
| `WORKFLOWS.md` | edit | 4.4 (c), (d), (e) |
| `README.md` | edit | 4.4 (f) |
| `draft/README.md` | edit | 4.4 (g) |
| `CONTRIBUTING.md` | edit | 4.4 (h) |

No change to `schemas/`, `fixtures/`, `spec/`, `site/`, `docs/`, `.github/`,
`.claude/`, `draft/tools/`, either `coverage.toml` or `fixtures.toml`,
`CONFORMANCE.md`, `revision/PLAN.md`, `revision/DESIGN.md`. The orchestrator
writes `revision/COUNT.jsonl`.

## 4. Text changes

### 4.1 Core: replace `<section anchor="app-history" removeInRFC="true">`

Replace the whole element, from its opening tag (line 3808) to its closing
`</section>` (line 4265, immediately before `  </back>`), with exactly this
(four-space indent for the section, as now):

```xml
    <section anchor="app-history" removeInRFC="true">
      <name>Changes since draft-rapp-ammp-00</name>
      <t><em>(Informative.)</em></t>
      <t>AMMP was specified and implemented before it was brought to the IETF.
Its contract was versioned on its own scale, from 1.0.0 to 3.1.0, separately
from the wire version (<xref target="sec-10-1"/>), and draft-rapp-ammp-00
corresponds to contract 3.1.0. That history, with the reasons it gives for
several rules in this document, is recorded in the Historical Background
appendix of draft-rapp-ammp-00, in the frozen contract text
(<tt>spec/contract.md</tt>) and in the version control history of the
repository at <eref target="https://github.com/proofpoint/amap-spec"/>. This
appendix lists only what has changed since draft-rapp-ammp-00.</t>
      <ul spacing="normal">
        <li>
          <t><strong>The peer lane is a companion document.</strong> The
peer-origin profile, the Peer Directory and the Fleet Roster, with their
schemas, conformance requirements, conformance cases, security
considerations and the registration of the two header fields the profile
defines, moved to <xref target="AMMP-PEER"/> without change to their
requirements. This document keeps the Volume rules a profile builds on. An
implementation that does not support the profile is unaffected.</t>
        </li>
      </ul>
    </section>
```

Constraints the implementer must keep if the wording is adjusted:
- **No RFC 2119 keyword in capitals** anywhere in the new text, so that
  `normdiff.py` shows only removals.
- **No fixture counts** (finding 5).
- **No core section or appendix numbers in prose.** Use `<xref>`.
- **Keep the anchor `app-history`**, so line 329 and line 1839 still resolve.
- **Under 300 rendered words** (Acceptance A1). The draft above is about 170,
  which leaves room for the entries later steps add.

Do not move any of the deleted history anywhere else in the repository. It is
already in `spec/contract.md` §7, in the posted -00 and in git.

### 4.2 Core: `<section anchor="sec-10-1">`, "Why the wire version is "2""

Lines 1839–1840. Replace

```
current implementations emit and check. <xref target="app-history"/> records the
history. The authors would be glad of the community's view on whether a reset is
```

with

```
current implementations emit and check. <xref target="app-history"/> says where
the history is recorded. The authors would be glad of the community's view on whether a reset is
```

(Rewrap if preferred.) The sentence has no keyword, so this is not a
normative change and needs no coverage entry. Nothing else in `sec-10-1`
changes. Step 09 rewrites this section.

### 4.3 Companion: new final appendix

Insert immediately before `  </back>` (after the closing `</section>` of
`<section anchor="app-h">`):

```xml
    <section anchor="app-history" removeInRFC="true">
      <name>Changes</name>
      <t><em>(Informative.)</em></t>
      <t>This is the first revision of this document, but not of its content.
The peer-origin profile, the Peer Directory and the Fleet Roster, with their
schemas, conformance requirements and conformance cases, were part of
draft-rapp-ammp-00, the revision of <xref target="AMMP"/> before this one.
They are carried here without change to their requirements; what changed is
that they cite the core document instead of being part of it. Their history
before draft-rapp-ammp-00 is recorded where the core's is (see the appendix
"Changes since draft-rapp-ammp-00" of <xref target="AMMP"/>).</t>
    </section>
```

Why the companion needs one. A reviewer who reads draft-rapp-ammp-peer-00
cold cannot tell that it is the -00's text, already reviewed once, and not
new material. A Datatracker -00 carries no "replaces" relation for this. It is
also where the companion's later revisions will list their changes. It is
removed before publication, like the core's. The companion's front matter is
unchanged.

### 4.4 Doc sweep

Each item gives the current text to find and what replaces it. Keep the
surrounding text as it is.

**(a) CLAUDE.md, "Version state", the paragraph after the table** (lines
66–71). Replace

> separate from the wire major, and that history is now the draft's "Historical Background"
> appendix. Revisions are draft revisions

with

> separate from the wire major. That history is in the frozen
> `spec/contract.md` §7, in the posted -00's "Historical Background" appendix,
> and in git; the working draft's last appendix, "Changes since
> draft-rapp-ammp-00", lists only what the -01 changes. Revisions are draft revisions

**(b) CLAUDE.md, "How a change propagates to implementers", item 4** (lines
315–319). Replace the whole item with:

> 4. Add an entry to its draft's changes appendix ("Changes since
>    draft-rapp-ammp-00" in the core, "Changes" in the companion). Both are
>    marked for removal before RFC publication. The history before the -00 is in
>    the frozen `spec/contract.md` §7 and in git, and each posted revision is on
>    the Datatracker. That history's house style, a wrong bullet left standing
>    with a **Correction** attached (see the v2.1.0 bullet in §7), is never
>    edited. In the changes lists, an entry may be rewritten until its revision
>    is posted. Once posted, the revision's text is fixed, and a correction to
>    it is a new entry in the next revision's list, saying what was wrong.

**(c) WORKFLOWS.md, A, item 6** (line 61). Replace
`6. **Record it in the draft's Historical Background appendix.**` with

> 6. **Add an entry to its draft's changes appendix** ("Changes since
>    draft-rapp-ammp-00" in the core, "Changes" in the companion).

**(d) WORKFLOWS.md, B, item 5** (lines 91–93). Replace
`Note it in the Historical Background appendix so both sides upgrade` with
`Note it in its draft's changes appendix so both sides upgrade` (rewrap).

**(e) WORKFLOWS.md, "Mechanics", the paragraph "Record a correction rather
than rewriting history"** (lines 141–147). Replace the paragraph with:

> **Record a correction rather than rewriting history.** What was posted is a
> fact. Each draft's changes appendix lists what changed since its last posted
> revision. Its entries describe work in progress, so they may be rewritten
> until the revision is posted. Once posted, the revision is fixed on the
> Datatracker, and a correction to it is a new entry in the next revision's
> list, saying what was wrong. The history before the -00 (the frozen
> `spec/contract.md` §7, and the posted -00's Historical Background appendix)
> keeps its own house style, a wrong bullet left standing with a
> **Correction** attached, and is never edited. This applies to commit
> messages too: a follow-up commit that says "the previous commit's reasoning
> was wrong, here is why" beats an amend.

**(f) README.md** (lines 203–204). Replace

> The version history is the draft's Historical Background appendix; the
> history before 2026-09-24 is in the frozen `spec/contract.md`, section 7.

with

> Each draft lists what changed since its last posted revision in its final
> appendix. The history before the IETF is in the frozen `spec/contract.md`,
> section 7, and in the Historical Background appendix of the posted
> draft-rapp-ammp-00.

**(g) draft/README.md** (lines 35–36). Replace

> The version history is the
> "Historical Background" appendix, which is removed before RFC publication.

with

> The core's last appendix, "Changes since draft-rapp-ammp-00", and the
> companion's, "Changes", list what changed since the last posted revision;
> both are removed before RFC publication. The history before the -00 is in the
> posted -00's "Historical Background" appendix, in the frozen
> `spec/contract.md` §7, and in git.

**(h) CONTRIBUTING.md** (lines 71–75). Replace the paragraph with:

> **Posted text is recorded, not rewritten.** Each draft's changes appendix
> says what changed since its last posted revision. A correction to a posted
> revision is a new entry there that names what was wrong, never a quiet edit.
> The history before the -00, in the frozen `spec/contract.md` §7, leaves a
> wrong bullet standing and attaches a *Correction*, because what shipped is
> a fact. Please follow it rather than editing history into agreement with the
> present.

## 5. Proposed ledger

The step's own sections are the appendix (`app-history` and its subsections)
and the one non-keyword sentence in `sec-10-1`. The appendix holds 5
keyword-bearing sentences. None is a requirement: each is history, informative
by the appendix's own marker and outside coverage scope. None fits `keep`,
`restate` or `move`. `demote` is the nearest outcome: the sentence leaves the
draft's text. I am not certain this is the best label (Deviation 8.1); the
verifier and editor may prefer another. Append these rows to
`revision/ledger.md`:

| Id | Section (anchor) | -00 sentence (start) | Outcome | New text, or where the property is stated | Mechanism now lives |
|---|---|---|---|---|---|
| 04-1 | `sec-hist-versioning` | "A prior revision of the profile said only that a Connector "MAY present peer bodies …"" (`745e718f6cb7`) | demote | History, not a requirement. The live rule is in the companion, `sec-peer-presentation` | History: the Historical Background appendix of draft-rapp-ammp-00 (Datatracker; git) |
| 04-2 | `sec-draft-the-protocol-is-amap-…` (3.1.0 entry) | "Two new schemas (): the statement a sending Runtime signs with Ed25519 …" (`435905c9f293`) | demote | History. The live rules are in the companion, `sec-peer-stmt`, `sec-peer-control`, `app-f` and `app-h` | History: draft-rapp-ammp-00's appendix (Datatracker; git) |
| 04-3 | `sec-draft-the-protocol-is-amap-…` (3.1.0 entry) | "Outbound extension space. outbound/ext/<name>/ is defined as a Connector-owned side channel a Runtime MAY read …" (`8ed8b7eea1c9`) | demote | History. The live rule is in the core, `sec-4-1` ("Outbound extension space") | History: `spec/contract.md` §7 (v3.1.0 entry); draft-rapp-ammp-00's appendix |
| 04-4 | `sec-deletion-rights-read-only-inbound` (2.3.0 entry) | "It also pinned three previously implicit reason_code rules: … a keyworded SHOULD …" (`d4a5c6c098b7`) | demote | History. The live rule is in the core, `sec-6-1` (`reason_code`) | History: `spec/contract.md` §7 (v2.3.0 entry); draft-rapp-ammp-00's appendix |
| 04-5 | `sec-attachments-and-contractversion-required` (2.0.0 entry) | "It added attachment support in both directions … and made contract_version REQUIRED …" (`105b277a4d04`) | demote | History. The live rule is in the core, `sec-10-2` (`contract_version` is REQUIRED) | History: `spec/contract.md` §7; draft-rapp-ammp-00's appendix |

The implementer should confirm the ids with the command in 7 (step 3). If
`normdiff.py rev-01` lists any other sentence, stop. The plan is wrong, and
that sentence needs its own row and a look.

## 6. Acceptance

| # | Criterion | Check |
|---|---|---|
| A1 | (brief) The appendix is under 300 words | Render, then count from the appendix heading to "Authors' Addresses", page headers and footers removed: `awk '/^Appendix [A-Z]\.  Changes since draft-rapp-ammp-00/{f=1} /^Authors. Addresses/{f=0} f' dist/draft-rapp-ammp-01.txt \| grep -v '^Rapp & Adams\|^Internet-Draft  ' \| wc -w` < 300 (expect ≈170) |
| A2 | (brief) No normative sentence changes | `python3 draft/tools/normdiff.py rev-01`: core "0 added, 5 removed, 0 changed", the five ids of section 5, all with appendix anchors; companion "No normative sentence was added, removed or changed." Every removed sentence has a ledger row (04-1 to 04-5). No sentence in any `sec-3`…`sec-11` or `sec-peer*`/`sec-directory`/`sec-roster` anchor is in the diff |
| A3 | (brief) "Historical Background" references in the draft resolve | `grep -n 'sec-hist\|sec-draft-the-protocol\|sec-direction-aware\|sec-inbound-byte\|sec-deletion-rights-read\|sec-the-body-spool\|sec-attachments-and\|sec-fixture-identifier' draft/draft-amap.xml draft/peer/draft-ammp-peer.xml` is empty; xml2rfc renders both drafts (a dangling xref is an error); `grep -n 'Historical Background' draft/draft-amap.xml draft/peer/draft-ammp-peer.xml` shows only the core lead paragraph's mention of the -00's appendix |
| A4 | (brief) CLAUDE.md and WORKFLOWS.md updated | `grep -n -i 'historical background' CLAUDE.md WORKFLOWS.md README.md draft/README.md CONTRIBUTING.md CONFORMANCE.md`: every hit names the *posted -00's* appendix, never the working draft's. Read 4.4 (a)–(h) in the diff |
| A5 | The appendix is still removable and informative | `grep -n -A2 'anchor="app-history"' draft/draft-amap.xml draft/peer/draft-ammp-peer.xml` shows `removeInRFC="true"` and `(Informative.)` in both |
| A6 | `sec-10-1` no longer claims the appendix records the history | `grep -n 'records the' draft/draft-amap.xml` has no hit next to `app-history`; the sentence reads "says where the history is recorded" |
| A7 | The companion has its Changes appendix, citing the core without section numbers | `grep -n -A10 'anchor="app-history"' draft/peer/draft-ammp-peer.xml`; `check_render.py --core` passes (it is in `make -C draft`) |
| A8 | The gate passes, nothing loosened | `python3 fixtures/validate.py && make -C draft`; `make -C draft reproducible`; `git status --porcelain dist/` is empty after the build and the commit; `git diff rev-01 --stat -- schemas fixtures draft/tools draft/coverage.toml draft/peer/coverage.toml draft/fixtures.toml draft/peer/fixtures.toml spec .github .claude site docs` is empty |
| A9 | Coverage counts unchanged | `check_coverage` prints core `137 … 101 unclassified` and companion `160 … 0 unclassified` |
| A10 | Shipped text has no host path or personal identifier, and names no other product | `check_render` (in `make -C draft`); read the new appendix text |
| A11 | The core shrank as expected | `wc -w dist/draft-rapp-ammp-01.txt` ≈ 25,600 (was 29,589). Record it in the step's COUNT line |

## 7. Verification

```sh
cd <repo root>
git diff --stat rev-01
python3 fixtures/validate.py && make -C draft
make -C draft reproducible
git status --porcelain dist/
python3 draft/tools/normdiff.py rev-01
# the five removed ids, to compare with the ledger
python3 - <<'E'
import sys; sys.path.insert(0,'draft/tools'); import normative as n, subprocess
old=subprocess.run(['git','show','rev-01:draft/draft-amap.xml'],capture_output=True,text=True).stdout
a={n.sentence_id(s):x for x,s in n.extract(old)}; b={n.sentence_id(s) for x,s in n.extract(open('draft/draft-amap.xml').read())}
print(sorted((a[i],i) for i in a if i not in b))
E
awk '/^Appendix [A-Z]\.  Changes since draft-rapp-ammp-00/{f=1} /^Authors. Addresses/{f=0} f' dist/draft-rapp-ammp-01.txt | grep -v '^Rapp & Adams\|^Internet-Draft  ' | wc -w
awk '/^Appendix [A-Z]\.  Changes$/{f=1} /^Authors. Addresses|^Author.s Address/{f=0} f' dist/draft-rapp-ammp-peer-00.txt | grep -v '^Rapp & Adams\|^Internet-Draft  ' | wc -w
wc -w dist/draft-rapp-ammp-01.txt dist/draft-rapp-ammp-peer-00.txt
grep -n 'sec-hist\|sec-draft-the-protocol\|sec-direction-aware\|sec-inbound-byte\|sec-deletion-rights-read\|sec-the-body-spool\|sec-attachments-and\|sec-fixture-identifier' draft/draft-amap.xml draft/peer/draft-ammp-peer.xml
grep -n -i 'historical background\|house style' CLAUDE.md WORKFLOWS.md README.md draft/README.md CONTRIBUTING.md CONFORMANCE.md
git diff rev-01 --stat -- schemas fixtures draft/tools draft/coverage.toml draft/peer/coverage.toml draft/fixtures.toml draft/peer/fixtures.toml spec .github .claude site docs
python3 site/build_site.py --check
```

The verifier also reads the rendered appendices in both `.txt` files, and
reads 4.4 against the diff of the six documents.

## 8. Deviations

**8.1 Five keyword sentences leave the core, recorded as `demote`.** The brief
says "No normative sentence changes". No requirement changes. But `normdiff.py`
counts any sentence with RFC 2119 capitals, and the appendix has five
(finding 3). The convention "every changed normative sentence has a ledger row"
applies, as it did for step 02's `app-h` rows. `demote` is the nearest of the
outcomes in DESIGN section 3. It does not fit exactly, because these sentences
were never requirements. The rows name the live rule and where the history
lives instead of a mechanism. Adding a new outcome (for example `drop`, for
history) would change DESIGN section 3, which is not mine to change. If the
operator prefers one, the five rows are the only ones affected.

**8.2 The history is cut, not moved.** Nothing from the appendix is copied into
another repository file. `spec/contract.md` is frozen and cannot take the -00
entry or the versioning reasoning. Those two parts live in the posted -00 and
in git, which D4 allows ("and in git"). The new lead paragraph names the -00's
appendix, so a reader can still find them.

**8.3 Recommended, not done: a PLAN.md convention for later steps.** For the
changes list to stay complete, each later step that changes the draft (06–10)
should add or extend an entry in `app-history`. Step 10's editorial pass should
check the list against the -00 → -01 diff, and keep the 300-word guide in view.
Only the operator edits PLAN.md, so this is offered, not applied. Without it,
step 10 has to write the entries at the end.

**8.4 The companion's appendix is added although the brief does not name it.**
The orchestrator asked for a decision. It costs about 100 words in the
companion and none in the core, and it carries no keyword.

## 9. Out of scope

- `site/src/changelog.html` and the other site pages: they describe the posted
  -00, where the appendix exists. Update them when the -01 is posted.
- `spec/contract.md` (its header's "Change Log" wording): frozen.
- `sec-10-1`'s remaining rationale ("Why the wire version is "2"") and the
  rest of Versioning and Conformance: step 09.
- Entries for steps 05–10 in the changes list: each step's own, or step 10
  (8.3).
- `sec-why-ietf` (open questions), which loses its only incoming xref: step 10
  checks the open-questions section against what moved.
- The draft date and posting: the editor's, on the owner's decision.
