# Step 06: Framing: a trust boundary, not a queue (plan)

The step can be planned as briefed. Nothing here changes a decision in
`revision/DESIGN.md` section 2. This is an `operator` step, and three things in
it are the editor's judgment. The plan proposes each one and says so:

- **Where the passage goes.** The proposal is a new closing paragraph in
  `sec-3-3` ("Why a filesystem namespace"). The alternatives are in Deviation
  8.1.
- **The exact wording** of the paragraph (4.1) and of the changes entry (4.2).
- **The scale statement.** It is new to the draft, though it adds no
  requirement. It says the design serves one Namespace per Agent at about the
  rate a person sends and receives mail. The wording comes from issue #44. The
  editor should confirm it is a claim the authors want to make in the draft.

The step changes no normative sentence and adds no ledger rows.

## 1. Outcome

`sec-3-3` ends with one new paragraph, led by **A trust boundary, not a
queue.** (about 160 rendered words). The paragraph says four things:

- the Volume is where a trusted party meets a hostile writer;
- the filesystem is used for two things it enforces (confinement by the mount,
  and visibility by atomic rename), not as a transport or a queue;
- the scale the design serves, and that a deployment grows by adding Agents;
- why ingest is by copy rather than by move or hard link.

The paragraph contains no RFC 2119 keyword. The core's `app-history` ("Changes
since draft-rapp-ammp-00") gains a second bullet saying so (about 30 words).
Together they add 205 words to `dist/draft-rapp-ammp-01.txt`, which goes from
25593 to 25798 words. The companion does not change. `normdiff.py` reports no
normative change in either draft. The gate is green.

*Superseded by the operator answers at the end of this plan:* the framing now
opens `sec-3-3` with no bold lead, the Introduction gains two sentences, the
ingest argument sits in `sec-3-3`'s third consequence, and the core goes from
25593 to 25848 words (budget 275). Section 6 and 7 carry the current checks.

Later steps can then cut repeated rationale and point to this paragraph
instead. The passages are listed in 4.3.

## 2. Findings

All checks were run from the repository root on
`step-06-trust-boundary-framing` (= `rev-01` with steps 01 to 05), with a clean
tree.

1. **Baseline.** `make -C draft` passes. Core coverage is `137 normative
   sentences in scope: 8 fixture, 0 informative, 28 operational, 101
   unclassified`, and the companion's is `160 ... 0 unclassified`. The fixture
   gate gives `121 fixtures checked, 0 unexpected.` and `114 signed peer cases
   and 10 MIME cases checked, RFC 8032 vectors ok, 0 unexpected.`
   `python3 draft/tools/normdiff.py rev-01` reports no change in either draft.
   `wc -w dist/*.txt` gives 25593 (core) and 19171 (companion).
   `xml2rfc --version` gives 3.34.1.
2. **Issue #44** (read with `gh issue view 44 -R proofpoint/amap-spec`). It
   asks for a short paragraph "in the Introduction or near the top of
   Architecture and Trust Model". The paragraph should state the scale, that the
   filesystem is used for its permission and atomicity properties and not as a
   queue, and why ingest is by copy rather than move or hardlink. It should let
   later sections drop repeated rationale.
3. **What the draft already says, and where.**
   - `sec-why-a-filesystem-namespace-rather-than-an-api-rpc-or-queue` (in the
     Introduction) argues that a file grants no capability where an API or
     queue does. It then says `sec-3-3` "develops this point".
   - `sec-3-3` gives three consequences of the medium. The first says writing
     a file carries no capability ("Compare an API or queue"). The second says
     isolation is structural. The third, "The medium's costs are real", lists
     symlinks, hard links and races, and points to `sec-4-1` and `sec-11`.
   - Nothing in the draft states the scale.
   - Nothing says why the Runtime copies rather than moves or links.
     `sec-4-1` ("Ingest by copy") and `sec-11-3` say only that it copies, and
     that verify-then-use on a live path is a race. `sec-4-1`'s read-side rule
     says a Runtime SHOULD refuse a file whose link count exceeds 1.
   - The hostile writer is defined once, as "a fully compromised Agent", in the
     second paragraph of `sec-11`. The new paragraph cites that paragraph rather
     than defining the threat again.
4. **Accuracy of the copy argument.** A rename or a hard link changes which
   names refer to an inode. It does not take away a write descriptor the Agent
   already holds, and it does not remove another link the Agent made earlier.
   The draft's link-count SHOULD exists because of that second case. So the
   Runtime can be sure of holding the checked bytes only if it holds a copy.
   The paragraph must not say the Runtime never moves an Agent's file:
   `sec-4-2` makes consumption "the move to `processed/`", and that move comes
   after ingest. The proposed wording says that the Runtime *acts* on a private
   copy, which is consistent with `sec-4-2`.
5. **"Permission" versus "mount".** The issue speaks of permission properties.
   The draft says (`sec-4-1`, `sec-11-12`) that permission bits do not bind a
   same-uid Agent, and that the mount is what actually confines it.
   - "the mount decides who can write where" would claim too much: inside its
     Namespace the Agent can write paths that belong to the Runtime, such as
     `outbound/results/`. Forging those harms only the Agent itself.
   - So the paragraph says the mount "confines each Agent to its own
     Namespace". That is the property `sec-3-3`'s "Isolation is structural"
     and `sec-4-1` rely on.
6. **The coverage and normdiff tools** (`draft/tools/normative.py`).
   - A sentence counts as normative if it contains an RFC 2119 keyword in
     capitals: MUST, SHALL, SHOULD, RECOMMENDED, REQUIRED, MAY or OPTIONAL,
     with or without NOT.
   - `normdiff` reads `<middle>` and `<back>`, so the changes appendix is read
     too.
   - `sec-3-3` is in coverage scope (sections 3 to 10).
   - So neither the paragraph nor the changes entry may contain a capitalised
     keyword, not even when quoting one, or `check_coverage.py` fails. The
     proposed text contains none.
7. **Trial run, in scratch only.** The text in 4.1 and 4.2 was applied to a
   copy of the draft in a `git archive HEAD` copy of the repository, and
   `make -C draft` was run there.
   - Every gate passed: sync 0 differ, both `check_render: OK` (including
     "section numbers for the core match it"), both `check_coverage: OK`, and
     the fixture gate unchanged.
   - `normative.extract` returns the same 156 sentences before and after.
   - The core rendering is 25798 words, 205 more. Of these, about 160 are the
     paragraph and about 30 the entry. The page count does not change (80
     `[Page` footers before and after).
   - The first wording tried was 260 words, over the brief's limit. Do not
     lengthen the text in 4.1 and 4.2 without re-measuring.
8. **No renumbering.** Adding a paragraph inside `sec-3-3` and a list item
   inside `app-history` creates no section, so no section number or appendix
   letter moves. The companion cites core sections by number, and
   `check_render` confirms those numbers still match. A new subsection after
   `sec-3-3` would renumber 3.4 and 3.5. The companion cites neither, but the
   paragraph form avoids the question.
9. **No other document needs a change.**
   - No file name, version or fixture count changes.
   - No repository document states the core's word count (grep for `25593`
     finds only earlier step plans).
   - The site (`site/src/faq.html`, "Why a filesystem, not an API?") does not
     cite the draft's section, so it is out of scope.
   - `revision/COUNT.jsonl` is written by the orchestrator, not the
     implementer.

## 3. Files

| File | Change |
|---|---|
| `draft/draft-amap.xml` | One paragraph added at the end of `sec-3-3`; one bullet added to `app-history`. Nothing else. |
| `dist/draft-rapp-ammp-01.xml`, `dist/draft-rapp-ammp-01.txt` | Regenerated by `make -C draft`, never edited. |

No change to `draft/coverage.toml`, `draft/fixtures.toml`, `revision/ledger.md`,
the companion, `schemas/`, `fixtures/`, `IMPLEMENTING.md` or any repository
document.

## 4. Text changes

### 4.1 `<section anchor="sec-3-3">` ("Why a filesystem namespace"): add a closing paragraph

Find the last `<t>` of `sec-3-3`, the one beginning `<t><strong>The medium's
costs are real and are paid explicitly.</strong>` and ending
`and <xref target="sec-11"/> revisits each as a
threat.</t>`. Insert the following new `<t>` immediately after it, before
`</section>` and the next `<section anchor="sec-3-4">`. Indent it like its
siblings (8 spaces before `<t>`), and wrap lines as you like: line breaks do
not change the rendering.

```xml
        <t><strong>A trust boundary, not a queue.</strong> The Volume is where a
trusted party meets a hostile writer (<xref target="sec-11"/>). The filesystem
is used for two things it enforces: the mount confines each Agent to its own
Namespace, and an atomic rename decides when a document becomes visible. It is
not a transport or a message queue, and throughput is not a goal. The design
serves one Namespace per Agent, at about the rate at which a person sends and
receives mail; a deployment grows by adding Agents, not by deepening a
Namespace or adding readers to it. Ingest shows the difference. The Agent can
still write to a file it created after the Runtime has checked it, through a
descriptor it kept open or a second link it made beforehand. Moving or
hard-linking the file changes its name, not the Agent's access to its bytes, so
the Runtime acts only on a private copy (<xref target="sec-4-1"/>). At this
scale one drainer per Namespace is enough, and a copy costs little.</t>
```

Leave the lead paragraph of `sec-3-3` ("... with three consequences.") as it
is. The new paragraph is not a fourth consequence. It sums up what the three
add up to. If the editor prefers, "with three consequences" can be changed in
review. That is an editorial call, not part of this plan.

Nothing in the paragraph is a capitalised RFC 2119 keyword. Keep it that way:
"must", "may" and "should" do not appear in it at all, in any case.

### 4.2 `<section anchor="app-history">` ("Changes since draft-rapp-ammp-00"): add a bullet

In the `<ul spacing="normal">`, after the existing `<li>` that begins
`<t><strong>The peer lane is a companion document.</strong>` and ends
`implementation that does not support the profile is unaffected.</t>` /
`</li>`, add:

```xml
        <li>
          <t><strong>The Volume is framed as a trust boundary.</strong>
<xref target="sec-3-3"/> now says that the Volume is not a queue, what scale
the design serves, and why ingest is by copy. No requirement changes.</t>
        </li>
```

Later steps may rewrite this entry, for example to merge it with their own,
until the revision is posted (WORKFLOWS.md, "Record a correction rather than
rewriting history").

### 4.3 Passages later steps can shorten against this paragraph (no change in this step)

These are recorded for the planners of steps 07 to 10. Each currently gives,
again, reasoning that the new paragraph now states once. A later step that cuts
one keeps the rule, cites `sec-3-3` where a pointer helps, and adds ledger rows
for any normative sentence it touches.

**Step 07 (Volume Layout, `sec-4`, `sec-4-1`, `sec-4-2`).**
- `sec-4-1`, **Ingest by copy.**
  - The closing sentence "Verify-then-use against a live Agent-writable path is
    a race, not a check." repeats `sec-11-3`.
  - The whole following paragraph ("This obligation is what makes the
    Connector's 'MUST NOT delete or rewrite a published request' ... a pure
    well-formedness rule ...") repeats `sec-3-1`'s last paragraph and
    `sec-11-3`'s second paragraph.
  - It carries one normative sentence: "a Runtime MAY treat an observed
    post-publish change as malformed". That sentence also appears in
    `sec-11-3`. One instance should stay, in whichever section step 07 or 09
    chooses, with a ledger row.
  - The private-copy mechanism (how the copy is taken) belongs in
    `IMPLEMENTING.md` section 3.2. The new paragraph says why it must be a copy.
- `sec-4-1`, **Single writer, single drainer.** The rationale and "such as an
  OS-level lock held for the process lifetime" can go to `IMPLEMENTING.md`
  section 4. The rule stays. The scale statement now explains why one drainer
  is enough.
- `sec-4-1`, **Inbound is Runtime-owned, and read-only is a valid posture.**
  The clause "which is the mechanism that actually makes a delivered Notice
  unforgeable, since file permission bits do not bind a same-uid Agent, which
  can change a mode it owns" repeats `sec-11-12`'s first paragraph. One of the
  two can go.
- `sec-4-1`, **Write-side path discipline** (a), (b), (c). The per-leg
  justifications ("A path-based containment check followed by a path-based act
  is a race ...", the planted-symlink paragraph after (c)) rest on the
  hostile-writer premise. That premise is now stated at the top, and the
  justifications are repeated in `sec-11-2`. Step 07 decides the split between
  `sec-11-2` and `IMPLEMENTING.md` section 2.

**Step 08 (`sec-5` to `sec-9`).**
- `sec-5-1`, `req_id`: "... MUST NOT be reused for the life of the
  Namespace's `outbound/` tree; derive it from `max(pending, processed,
  results) + 1`." The formula is mechanism (`IMPLEMENTING.md` section 5.1).
  The uniqueness rule stays. The scale statement is why a directory scan is an
  acceptable way to derive it. The same formula appears in `sec-4-1` (single
  writer) and in the `sec-4-2` table, and `sec-11-13` relies on it.

**Step 09 (`sec-10`, `sec-11`).**
- `sec-11-3` ("Time-of-check to time-of-use, and ingest by copy") can shrink to
  the threat and a pointer to `sec-3-3` and `sec-4-1`. Its first paragraph
  repeats `sec-4-1`. Its second ("This is also what keeps the trust model
  honest ...") repeats `sec-3-1`'s last paragraph and `sec-4-1`.
- `sec-11-4` ("Concurrency") repeats `sec-4-1`'s single-writer paragraph
  almost line for line. Keep the threat ("two concurrent drains can deliver
  the same request twice ...") and cut the rest.
- `sec-11-12`, first paragraph: see the step 07 item above. Keep one of the
  two.
- Keep `sec-11`'s second paragraph (the threat actor). The new paragraph cites
  it, so it is the one place the hostile writer is defined.

**Step 10 (editorial pass, #36).**
- `sec-why-a-filesystem-namespace-rather-than-an-api-rpc-or-queue` (in the
  Introduction) makes the same argument as `sec-3-3`'s first consequence. It
  could become two sentences and the existing pointer to `sec-3-3`.
- `sec-3-1`, last paragraph ("No requirement in this document places a
  Runtime-side ... safety property in a Connector's hands. The Connector's
  obligation not to rewrite a published Submit Request might appear to be one
  ..."). This is the third statement of the immutability argument, after
  `sec-4-1` and `sec-11-3`. Its first sentence belongs to the trust model and
  should stay. The rest could go once steps 07 and 09 have settled where the
  argument lives. `sec-3` is in no step's rewrite scope, which is why it falls
  to step 10.
- `sec-3-3`, "The medium's costs are real ..." now sits beside the new
  paragraph. The two could be merged if the editor wants `sec-3-3` shorter.

## 5. Proposed ledger

None. The step adds two passages without an RFC 2119 keyword and changes no
existing sentence. `normdiff.py rev-01` must report "No normative sentence was
added, removed or changed." for both drafts. `revision/ledger.md` is not
edited.

## 6. Acceptance

| # | Criterion | Check |
|---|---|---|
| A1 (brief) | Near the top (Introduction or Architecture and Trust Model), one short passage states that the Volume is a trust boundary with a hostile writer on one side, not a queue, and the scale it is designed for. | `grep -n 'trust boundary, where a trusted party' draft/draft-amap.xml` gives one line, inside `sec-3-3` (it lies between `<section anchor="sec-3-3">` and `<section anchor="sec-3-4">`), in the section's opening paragraph, which has no bold lead. The Introduction's "Why a filesystem namespace rather than an API, RPC, or queue" contains "trust boundary, not a transport or a message queue" before its closing pointer to `sec-3-3`. Read both: sec-3-3's opening names the hostile writer, "not a transport or a message queue", one writer and one drainer per Namespace (`sec-4-1`), and growth by adding Agents; it states no human-rate scale and does not say "the design". sec-3-3's third consequence ("The medium's costs are real ...") gives copy versus move or hard link. |
| A2 (brief) | Under 275 words added (budget waived from 250 by the operator, second round). | `wc -w dist/draft-rapp-ammp-01.txt` is under 25868 (baseline 25593 + 275). The expected value is 25848. |
| A3 (brief) | Ledger rows for any normative sentence touched. | `python3 draft/tools/normdiff.py rev-01` reports no normative change in either draft, so no rows are needed. `git diff rev-01 -- revision/ledger.md` is empty. |
| A4 | The changes appendix has an entry for this change. | `grep -n 'The Volume is framed as a trust boundary' draft/draft-amap.xml` gives one line, inside `app-history`. |
| A5 | The gate passes with nothing loosened. | `python3 fixtures/validate.py && make -C draft` exits 0. `git diff rev-01 --stat` lists only `draft/draft-amap.xml`, `dist/draft-rapp-ammp-01.xml`, `dist/draft-rapp-ammp-01.txt`, this plan, and the orchestrator's `revision/PLAN.md` and `revision/COUNT.jsonl`. The coverage line for the core is unchanged: `137 normative sentences in scope: 8 fixture, 0 informative, 28 operational, 101 unclassified`. |
| A6 | `dist/` is generated. | After `make -C draft`, `git status --short` shows nothing beyond the committed change, and `cmp draft/draft-amap.xml dist/draft-rapp-ammp-01.xml` succeeds. `make -C draft reproducible` passes. |
| A7 | The companion is untouched. | `git diff rev-01 -- draft/peer dist/draft-rapp-ammp-peer-00.txt dist/draft-rapp-ammp-peer-00.xml` is empty. `wc -w dist/draft-rapp-ammp-peer-00.txt` gives 19171. |
| A8 | The copy argument is consistent with the rest of the draft. | The paragraph does not say the Runtime never moves an Agent's file (`sec-4-2` makes consumption a move to `processed/`). It says the Runtime *acts* only on a private copy. It says the mount confines each Agent to its Namespace, not that the mount or permissions decide every write. |
| A9 | Writing rules. | No reviewer named; no defensive phrasing; plain sentences. No absolute host path or personal identifier (`check_render` passes). No other product named. |
| A10 | No section renumbered. | `check_render` for the companion reports "section numbers for the core match it". `grep -c '<section' draft/draft-amap.xml` is the same before and after. |

## 7. Verification

```sh
cd <repository root>
git diff rev-01 --stat
python3 fixtures/validate.py
make -C draft
make -C draft reproducible
python3 draft/tools/normdiff.py rev-01
git status --short                                   # clean after make
cmp draft/draft-amap.xml dist/draft-rapp-ammp-01.xml
wc -w dist/draft-rapp-ammp-01.txt dist/draft-rapp-ammp-peer-00.txt   # 25848 (< 25868), 19171
grep -n 'trust boundary, where a trusted party' draft/draft-amap.xml
awk '/<section anchor="sec-why-a-filesystem-namespace-rather-than-an-api-rpc-or-queue">/,/<\/section>/' draft/draft-amap.xml | grep -c 'trust boundary, not a transport or a message'   # 1
grep -n 'The Volume is framed as a trust boundary' draft/draft-amap.xml
awk '/<section anchor="sec-3-3">/,/<section anchor="sec-3-4">/' draft/draft-amap.xml | grep -c 'trust boundary, where a trusted party'   # 1
grep -c 'A trust boundary, not a queue' draft/draft-amap.xml   # 0 (bold lead removed)
awk '/<section anchor="app-history"/,/<\/section>/' draft/draft-amap.xml | grep -c 'framed as a trust boundary'                 # 1
git diff rev-01 -- draft/peer revision/ledger.md draft/coverage.toml   # empty
grep -c '<section' draft/draft-amap.xml; git show rev-01:draft/draft-amap.xml | grep -c '<section'   # equal
sed -n '/^3\.3\.  Why a filesystem namespace/,/^3\.4\./p' dist/draft-rapp-ammp-01.txt   # read it
sed -n '/^1\.[0-9]*\.  Why a filesystem namespace rather/,/obligations it puts/p' dist/draft-rapp-ammp-01.txt   # read it
```

The verifier should also read the rendered paragraph against `sec-4-1`
("Ingest by copy", "Read-side discipline"), `sec-4-2` and `sec-11-12`, and
confirm there is no contradiction (A8).

## 8. Deviations

### 8.1 Placement: `sec-3-3`, not the Introduction or the top of `sec-3`

The brief allows the Introduction or Architecture and Trust Model. The plan puts
the paragraph at the end of `sec-3-3` for three reasons:

- `sec-3-3` is where the draft already explains the choice of medium.
- The Introduction's filesystem subsection already points readers to `sec-3-3`.
- The paragraph ends with a pointer to `sec-4-1`, which is where its argument
  is used.

It also renumbers nothing, and it is the passage that steps 07 and 09 will
cite. Two alternatives are open to the editor:

- **(b) A lead paragraph at the top of `sec-3`, before `sec-3-1`.** This is
  "near the top" in the most literal sense. But the copy argument there would
  come before the reader has met the actors (3.1) or the invariant (3.2).
- **(c) Inside the Introduction's
  `sec-why-a-filesystem-namespace-rather-than-an-api-rpc-or-queue`.** A reader
  meets it earliest there. But the Introduction would then make the medium
  argument at the same depth as `sec-3-3`, which deepens a repetition step 10
  should remove (4.3).

Moving the paragraph is a cut and paste. Only the changes entry's
`<xref target="sec-3-3"/>` needs to follow it.

### 8.2 The scale statement is new content

No earlier text in the draft states the scale. The statement is informative and
comes from issue #44, which the author opened. It is listed at the top of this
plan so that the editor confirms it in review.

### 8.3 The paragraph cites `sec-11` for the hostile writer

The issue does not ask for this. It costs two words, and it ties the paragraph
to the one place the threat actor is defined. That lets step 09 keep that
definition and cut restatements of it.

## 9. Out of scope

- Any cut of the passages listed in 4.3. They are for steps 07 to 10. This step
  only adds.
- Changes to `IMPLEMENTING.md`. Step 07 seeds section 3.2 ("Taking the private
  copy") and section 4 when it demotes the mechanism.
- The site's FAQ entry "Why a filesystem, not an API?". It is a separate
  explainer, and step 10 or a later site change can align it.
- Issue #32 (net length). This step adds about 205 words; steps 07 to 10
  remove the repetitions it makes redundant.
- The changes appendix's final wording. Later steps may rewrite the entry
  until the -01 is posted.

## Operator answers (2026-12-08)

The editor reviewed PR #57 and asked for these changes, as a second commit on
the same branch. They are the operator's decisions; take the wording as given.

1. **Placement.** The full paragraph moves to the start of sec-3-3, ahead of
   the "three consequences" sentence. Merge it with the section's current
   opening ("The Runtime mounts each Agent's Namespace into that Agent's
   sandbox, and the Agent's entire protocol surface is that directory.") so
   the section reads: framing first, then "This is a deliberate choice of
   medium, with three consequences.", then the three bold consequence
   paragraphs. "three" stays correct. The Ingest example ("Ingest shows the
   difference. ... so the Runtime acts only on a private copy (sec-4-1).") is
   mechanism and leaves the opening paragraph: fold it into the third
   consequence, "The medium's costs are real and are paid explicitly.",
   which already describes that race.
2. **Introduction.** Append two sentences to the end of the Introduction's
   section "Why a filesystem namespace rather than an API, RPC, or queue",
   before its existing closing pointer to sec-3-3 (keep the pointer last):

   > The Volume is therefore a trust boundary, not a transport or a message
   > queue: it is where a trusted Runtime meets a hostile writer, and
   > throughput is not among its goals. Each Agent has its own Namespace with
   > a single reader on the trusted side, and a deployment grows by adding
   > Agents, not by pushing more traffic through one Namespace.

3. **Scale claim.** Drop "at about the rate at which a person sends and
   receives mail" and "The design serves ...". The sentence becomes:

   > Each Agent has its own Namespace, with a single writer and a single
   > drainer (sec-4-1); a deployment grows by adding Agents, not by pushing
   > more traffic through one Namespace or adding readers to it.

   (sec-4-1 as an xref.) The draft calls itself "this document", never "the
   design".
4. **Wording.** "is used for two things it enforces" becomes "is used chiefly
   for two things it enforces". Delete the final sentence "At this scale one
   drainer per Namespace is enough, and a copy costs little." entirely.
5. **Changes entry.** Reword the "The Volume is framed as a trust boundary."
   entry in app-history to: "<xref target="sec-3-3"/> and the Introduction
   now say that the Volume is a trust boundary and not a queue, that each
   Namespace has one writer and one drainer, and why ingest is by copy. No
   requirement changes."

Acceptance is unchanged: no normative sentence added, removed or changed
(normdiff against rev-01 is empty), the gate passes, and the word count is
reported before and after.

## Operator answers, second round (2026-12-08)

1. **Word budget waived to 275.** A2 now reads: under 275 words added, so
   `wc -w dist/draft-rapp-ammp-01.txt` is under 25868 (baseline 25593 + 275).
   The Introduction sentences are the operator's choice; step 10 carries the
   24,000-word target.
2. **No bold lead on the sec-3-3 opening.** Remove
   `<strong>A trust boundary, not a queue.</strong>` from the start of the
   merged opening paragraph, so it reads as the section's plain introduction
   and the three bold paragraphs read as its consequences. Keep the idea in
   the text: "The Volume is where a trusted party meets a hostile writer"
   becomes "The Volume is a trust boundary, where a trusted party meets a
   hostile writer". A1's check is then: `grep -n 'trust boundary, where a
   trusted party' draft/draft-amap.xml` gives one line, inside sec-3-3, and
   the Introduction's "Why a filesystem namespace rather than an API, RPC, or
   queue" contains "trust boundary, not a transport or a message queue". Where
   this plan's other checks or commands look for 'A trust boundary, not a
   queue', they use these strings instead.
