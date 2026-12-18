# Step 05: Create IMPLEMENTING.md and point CONFORMANCE.md at it (plan)

The step can be planned as briefed. Nothing here changes a decision in
`revision/DESIGN.md` section 2. One item needs the operator's attention but does
not block the step: the guide is **not mounted** into implementation sandboxes, so
`CONFORMANCE.md` can only tell a sandboxed agent where it is in the repository
(Deviation 8.1, with the options).

## 1. Outcome

A new file, `IMPLEMENTING.md`, sits at the repository root. It is the public,
non-normative implementation guide of D7. It says plainly that the two drafts, with
`schemas/` and `fixtures/`, are the authority. It has ten numbered sections whose
numbers stay fixed, so that the `demote` rows of steps 07 to 09 can cite them
("`IMPLEMENTING.md` section 2.1"). Each section names the draft sections it serves.
All sections but section 1 are empty placeholders. Section 7 is the placeholder for
the Stage 2 operational guidance (#45).

`CONFORMANCE.md` lists the companion rendering in its mount listing. It says where
the guide is, that the guide is not normative, and that it is not mounted. README,
CLAUDE.md, WORKFLOWS.md, `draft/README.md` and CONTRIBUTING.md each mention the
guide where they list the repository's files or owners.

No draft text, schema, fixture or `dist/` file changes. The step has no ledger
rows.

## 2. Findings

All commands were run from the repository root on `step-05-implementing-guide`
(created from `rev-01` with steps 01 to 04 merged), with a clean tree.

1. **Baseline gate.** `python3 fixtures/validate.py` gives `121 fixtures checked, 0
   unexpected.` and `114 signed peer cases and 10 MIME cases checked, RFC 8032
   vectors ok, 0 unexpected.` `make -C draft` passes, and the companion's coverage
   line is `160 normative sentences in scope: 64 fixture, 6 informative, 90
   operational, 0 unclassified`. `python3 draft/tools/normdiff.py rev-01` reports
   `No normative sentence was added, removed or changed.` for both drafts.
   `python3 site/build_site.py --check` gives `site: 15 pages, docs/ matches
   site/`. `wc -w dist/*.txt` gives 25593 (core) and 19171 (companion).
   `xml2rfc --version` gives 3.34.1.
2. **CONFORMANCE.md already names the -01.** Step 01 changed its three mentions of
   the rendering to `dist/draft-rapp-ammp-01.txt`, and step 02 added a paragraph
   that names `dist/draft-rapp-ammp-peer-00.txt`. Three things are still needed:
   - The mount listing (the code block at the top) has no line for the companion
     rendering.
   - Nothing mentions the guide.
   - The paragraph that starts "**Read the spec before changing behaviour**" says
     the core rendering, with `schemas/` and `fixtures/`, "is the only authority
     here, for the peer lane as well as the mail lane". Since step 02 the peer lane
     is in the companion, so that sentence now leaves the companion out.
3. **The guide is not reachable from a sandbox.** `feature.json` mounts exactly
   five sources: `dist`, `spec`, `schemas`, `fixtures` and `CONFORMANCE.md`.
   `install-sandy-feature.sh` refuses to install unless those five exist (`for m in
   dist spec schemas fixtures CONFORMANCE.md`), and it prints them in its plan
   line. `SANDY-FEATURE.md` documents "Five named mounts". The install script's
   last lines note that a single-file mount (CONFORMANCE.md) is not live, which is
   explained in SANDY-FEATURE.md. So `~/.amap-spec/IMPLEMENTING.md` would not
   exist in a sandbox. A mount for the guide would change how every `amap-*`
   sandbox on the host launches. That is not an editorial change, so this plan
   does not make it (Deviation 8.1).
4. **What the core draft contains today, as homes for later demotions.** I read
   Volume Layout (`sec-4`, `sec-4-1`, `sec-4-2`), Submit Request field semantics
   (`sec-5-1`), Security Considerations `sec-11-1` to `sec-11-4` and `sec-11-13`,
   Conformance (`sec-10-3`), and the Conformance Suite appendix (`app-h`). The
   mechanism-heavy passages, each introduced by a bold lead-in:
   - `sec-4-1`: "Write-side path discipline" (legs (a) to (c): `openat`,
     `O_NOFOLLOW|O_DIRECTORY`, `O_EXCL`, and the audit-log branch with
     `O_NOFOLLOW|O_APPEND|O_NONBLOCK`, `fstat`, link count); "Read-side
     discipline" (no-follow, non-blocking, `fstat`/`S_ISREG`, link count, size and
     count caps); "Filename identifiers are the authority for paths";
     "Runtime-private Staging lives outside the mounted Volume"; "Ingest by copy";
     "Commit sentinel" (verify ordinals, re-verify size and digest); "Single
     writer, single drainer" ("such as an OS-level lock held for the process
     lifetime"); "Tree rules" (128 bits of entropy or a writer-specific prefix);
     "Consumption tracking is Connector-private"; "Inbound is Runtime-owned, and
     read-only is a valid posture"; "All writes are atomic" (`.tmp` sibling,
     `os.replace`).
   - `sec-5-1`: the `req_id` formula `max(pending, processed, results) + 1`;
     "Recipient syntax and header-injection discipline" (strip or reject CR, LF and
     NUL before composition).
   - `sec-4-2` (Deletion rights table) and `sec-11-13`: age-based, generous
     retention of Results; `req_id` monotonicity by other durable means; the
     Runtime not treating `processed/` as durable state; audit-log rotation.
   - `sec-11-2`, `sec-11-3`, `sec-11-4`: the same mechanisms again, as rationale.
   - `app-h`: the list of what a green run does not prove, the read-only-inbound
     operational check, and the note on regular-expression engines without
     lookahead ("an implementer on one of them should strip the lookahead").
   The brief's six headings (path handling, ingest and staging, single-instance
   operation, identifier derivation, retention, operational failure) cover most of
   this. Three groups have no home under them: outbound composition (`sec-5-1`,
   step 08), Connector-side practice (`sec-4-1`, `sec-7-3`, steps 07 and 08), and
   the operational checks and regex note (`sec-10-3`, `app-h`, step 09). I added
   sections for them (Deviation 8.2).
5. **The section names the guide cites exist.** I stripped the tags from
   `draft/draft-amap.xml`, decoded entities, collapsed whitespace, and checked
   that every name and lead-in quoted in section 4.1 below occurs in the result.
   All 31 distinct names do, including "Volume Layout", "Obligations", "Deletion rights", every
   lead-in listed in finding 4, and the Security Considerations subsection names.
   The check is in Acceptance A5, for the verifier to rerun.
6. **No gate reads the root Markdown files.** `grep` over `draft/tools/*.py`,
   `preflight.sh` and the Makefile finds no reference to `*.md` at the root;
   `check_render.py`'s `FORBIDDEN_SUBSTRINGS = ("/home/", "Users/",
   "@gmail.com")` applies to the drafts only. `site/build_site.py` reads no root
   Markdown file. So the new file is checked by Acceptance A3 and A4 below, not by
   `make -C draft`.
7. **The site links to `main`.** `site/src/implementers.html` and
   `get-involved.html` link to `CONTRIBUTING.md` and `WORKFLOWS.md` on
   `blob/main`. `IMPLEMENTING.md` reaches `main` only when the operator promotes
   `rev-01`, so a site link added now would point at a missing page. The site is
   out of scope (section 9).
8. **The drafts' own changes lists.** "Changes since draft-rapp-ammp-00"
   (`app-history`) lists changes to the draft. This step changes no draft text, so
   it adds no entry.
9. **Dead end: do not seed the guide with text copied from the draft.** Copying
   the draft's mechanism into the guide now would say each idea in two places, and
   one of them would carry uppercase BCP 14 keywords in a non-normative file.
   Steps 07 to 09 move each piece when they demote it, with a ledger row. Until
   then the sections stay empty.

## 3. Files

| File | Change | Purpose |
|---|---|---|
| `IMPLEMENTING.md` | **new** | the non-normative guide, with its fixed sections (4.1) |
| `CONFORMANCE.md` | edit | companion line in the listing; guide pointer; the authority sentence names both drafts (4.2) |
| `README.md` | edit | Layout block line; one sentence in "How conformance works" (4.3) |
| `CLAUDE.md` | edit | "What lives here" names the guide; one sentence in "The -01 revision loop" (4.4) |
| `WORKFLOWS.md` | edit | one row in "Who owns what" (4.5) |
| `draft/README.md` | edit | one sentence in "1. What this is" (4.6) |
| `CONTRIBUTING.md` | edit | one sentence after the first paragraph (4.7) |

Nothing changes under `draft/` other than `draft/README.md`, and nothing in
`dist/`, `schemas/`, `fixtures/`, `spec/`, `site/`, `docs/`, `.github/`,
`.claude/`, `feature.json`, `install-sandy-feature.sh`, `SANDY-FEATURE.md`,
`revision/PLAN.md`, `revision/DESIGN.md` or `revision/ledger.md`.
`revision/COUNT.jsonl` is the orchestrator's, not the implementer's.

## 4. Text changes

### 4.1 `IMPLEMENTING.md` (new)

Write this file exactly as below. The fenced block is the whole file. Do not add
draft text to the empty sections. Do not use any BCP 14 keyword in uppercase
anywhere in the file (MUST, SHOULD, SHALL, REQUIRED, RECOMMENDED, MAY, OPTIONAL, or
NOT used as a keyword). Use straight ASCII double quotes around quoted section
names, because Acceptance A5 parses them.

````markdown
# Implementing AMMP

This guide describes ways to build a Runtime or a Connector that meets the
requirements of the AMMP Internet-Drafts. It is not normative.

## 1. About this guide

**The drafts are the authority.** AMMP is specified by two Internet-Drafts,
together with the JSON Schemas in `schemas/` and the fixtures in `fixtures/`:

- the core draft, draft-rapp-ammp, rendered in this repository as
  `dist/draft-rapp-ammp-01.txt`;
- the companion draft, draft-rapp-ammp-peer, which carries the peer-origin
  profile, the Peer Directory and the Fleet Roster, rendered as
  `dist/draft-rapp-ammp-peer-00.txt`.

Nothing in this guide is a requirement. An implementation that meets the
drafts by other means conforms. An implementation that follows this guide and
misses a requirement of the drafts does not. Where this guide and a draft
disagree, the draft is right and the guide is wrong; please report the
disagreement as `CONTRIBUTING.md` describes under "Reporting a problem in the
specification".

**What belongs here.** The drafts state what a second, independent
implementation needs in order to interoperate, or to be safe against the
other side of the boundary. How an implementation meets that inside itself,
such as which system calls it makes, how it takes a private copy of a request,
or how it keeps to a single instance, is its own choice. This guide collects
such mechanism where it is worth writing down.

**How to read it.** This guide uses no requirement keywords. Each section
names the draft sections it serves, by name, because section numbers change
between revisions of a draft. The section numbers of this guide do not change:
a new section is added at the end, so a reference such as "`IMPLEMENTING.md`
section 2.1" stays valid. A section that says "Nothing here yet" has no
guidance written for it so far.

## 2. Path handling

How a Runtime opens, creates and renames paths in a Namespace that the Agent
can also write.

### 2.1 Writing into a Namespace

*Serves:* core draft, "Volume Layout", "Obligations": "Write-side path
discipline" and "Filename identifiers are the authority for paths"; "Security
Considerations": "Path authority and traversal" and "Symlinks, descriptors,
and open discipline".

Nothing here yet.

### 2.2 Appending to the audit log

*Serves:* core draft, "Volume Layout", "Obligations": "Write-side path
discipline"; "Security Considerations": "Symlinks, descriptors, and open
discipline".

Nothing here yet.

### 2.3 Reading what the Agent can influence

*Serves:* core draft, "Volume Layout", "Obligations": "Read-side discipline";
"Security Considerations": "Symlinks, descriptors, and open discipline".

Nothing here yet.

### 2.4 Size and count caps

*Serves:* core draft, "Volume Layout", "Obligations": "Read-side discipline";
"Outbound: Result", "Field semantics and obligations".

Nothing here yet.

## 3. Ingest and staging

How a Runtime takes an Agent-authored request out of the Agent's reach before
it decides anything about it.

### 3.1 Where Staging lives

*Serves:* core draft, "Volume Layout", "Obligations": "Runtime-private Staging
lives outside the mounted Volume".

Nothing here yet.

### 3.2 Taking the private copy

*Serves:* core draft, "Volume Layout", "Obligations": "Ingest by copy";
"Security Considerations": "Time-of-check to time-of-use, and ingest by copy".

Nothing here yet.

### 3.3 Verifying a published request

*Serves:* core draft, "Volume Layout", "Obligations": "Commit sentinel".

Nothing here yet.

## 4. Single-instance operation

*Serves:* core draft, "Volume Layout", "Obligations": "Single writer, single
drainer"; "Security Considerations": "Concurrency".

Nothing here yet.

## 5. Identifier derivation

### 5.1 Choosing the next req_id

*Serves:* core draft, "Outbound: Submit Request", "Field semantics and
obligations"; "Volume Layout", "Deletion rights"; "Security Considerations":
"Retention, deletion, and lost verdicts".

Nothing here yet.

### 5.2 Minting notice_id when a tree has several writers

*Serves:* core draft, "Volume Layout", "Obligations": "Tree rules".

Nothing here yet.

## 6. Retention

### 6.1 Results

*Serves:* core draft, "Volume Layout", "Deletion rights"; "Security
Considerations": "Retention, deletion, and lost verdicts".

Nothing here yet.

### 6.2 Inbound artifacts

*Serves:* core draft, "Volume Layout", "Deletion rights".

Nothing here yet.

### 6.3 The Runtime's own records

*Serves:* core draft, "Volume Layout", "Deletion rights"; "Security
Considerations": "Retention, deletion, and lost verdicts".

Nothing here yet.

## 7. Operational failure

How a Runtime or a Connector behaves when the system under it fails: a full
disk or an exhausted quota, stale `.tmp` entries that an interrupted writer
left behind, and a Runtime that stops partway through a drain.

*Serves:* core draft, "Volume Layout", "Obligations": "All writes are atomic"
and "Commit sentinel".

Nothing here yet.

## 8. Composing outbound mail

*Serves:* core draft, "Outbound: Submit Request", "Field semantics and
obligations": "Recipient syntax and header-injection discipline"; "Security
Considerations": "Recipient policy and header injection".

Nothing here yet.

## 9. Connector practice

### 9.1 Recording which Notices were relayed

*Serves:* core draft, "Volume Layout", "Obligations": "Consumption tracking is
Connector-private".

Nothing here yet.

### 9.2 Running against a read-only inbound tree

*Serves:* core draft, "Volume Layout", "Obligations": "Inbound is
Runtime-owned, and read-only is a valid posture"; "Security Considerations":
"Inbound integrity and the writability of the inbound tree"; "Versioning and
Conformance", "Conformance".

Nothing here yet.

### 9.3 Resolving a message body

*Serves:* core draft, "Volume Layout", "Obligations": "Read-side discipline";
"Inbound: Deliver Notice and Inbound Message", "The Inbound Message (body
spool)".

Nothing here yet.

## 10. Checking what the fixtures cannot

### 10.1 Operational checks

*Serves:* core draft, "Versioning and Conformance", "Conformance"; appendix
"Conformance Suite", the list of what a green run does not prove.

Nothing here yet.

### 10.2 Schema patterns on other regular-expression engines

*Serves:* core draft, appendix "Conformance Suite".

Nothing here yet.
````

Notes for the implementer:
- The `*Serves:*` lines wrap over several lines in the file. That is fine.
  Acceptance A5 joins each paragraph before it parses it.
- The 5.1 and 5.2 headings say `req_id` and `notice_id` without backticks, so
  that the anchors GitHub generates from them stay simple. Leave them that way.

### 4.2 `CONFORMANCE.md`

Three edits. Everything else in the file stays as it is: it is appended to every
sandboxed agent's system prompt, so keep it short.

1. **Mount listing** (the first fenced block). After the two lines for
   `dist/draft-rapp-ammp-01.txt`, insert one line, aligned with the others:

   ```
     dist/draft-rapp-ammp-peer-00.txt  the companion draft: the peer-origin profile,
                          the Peer Directory and the Fleet Roster. Normative too.
   ```

   Match the existing column layout as closely as the longer filename allows. The
   wording to keep is "the companion draft", the three section names, and
   "Normative too."

2. **The authority sentence.** In the paragraph that starts "**Read the spec
   before changing behaviour that the spec governs.**", replace

   > The draft at `~/.amap-spec/dist/draft-rapp-ammp-01.txt`, with `schemas/` and
   > `fixtures/`, is the only authority here, for the peer lane as well as the
   > mail lane.

   with

   > The drafts in `~/.amap-spec/dist/` (the core, `draft-rapp-ammp-01.txt`, and,
   > for the peer lane, the companion, `draft-rapp-ammp-peer-00.txt`), with
   > `schemas/` and `fixtures/`, are the only authority here.

3. **The guide pointer.** Add a new paragraph directly after the paragraph that
   ends "Do not conform to it, or cite it, as current. Where it and the draft
   differ, the draft is right." and its peer-lane continuation (that is, after the
   paragraph ending "and `spec/peer-origin.md` is frozen."), and before "These
   are **live bind mounts**":

   > **Implementation guidance is not part of the spec.** `IMPLEMENTING.md`, at the
   > root of the amap-spec repository, describes ways to meet the drafts'
   > requirements (path handling, ingest and staging, single-instance operation,
   > and similar mechanism). It is not normative, and it is not mounted here.
   > Never cite it as a requirement: where it and a draft differ, the draft is
   > right.

Do not change "A missing mount is not permission to proceed": the guide is not a
mount, so its absence from the sandbox is expected.

### 4.3 `README.md`

1. **Layout block** (under `## Layout`). After the `dist/` line pair and before
   `spec/contract.md`, insert:

   ```
   IMPLEMENTING.md       non-normative implementation guidance; the drafts are
                         the authority
   ```

   Keep the column alignment of the block (descriptions start in column 23).

2. **"How conformance works".** At the end of the paragraph that starts "Some
   obligations are behavioral rather than wire-shaped" (it ends "`fixtures/validate.py`'s
   docstring lists what a green run does *not* prove."), append:

   > [IMPLEMENTING.md](IMPLEMENTING.md) collects non-normative ways to meet such
   > obligations; it is guidance, and the drafts are the authority.

### 4.4 `CLAUDE.md`

1. **"What lives here".** In the first section, the sentence lists "`schemas/`,
   `fixtures/`, the `dist/` renderings, the frozen `spec/contract.md` and
   `spec/peer-origin.md`, and the explainer website". Insert "the non-normative
   implementation guide `IMPLEMENTING.md`," after "the `dist/` renderings,", so
   it reads "... the `dist/` renderings, the non-normative implementation guide
   `IMPLEMENTING.md`, the frozen `spec/contract.md` and ...".

2. **"The -01 revision loop".** Append to the end of that section's paragraph
   (after "goes through an ordinary reviewed PR."):

   > Mechanism a step demotes from the draft goes to `IMPLEMENTING.md`
   > (non-normative, public): its section numbers are fixed so ledger rows can
   > cite them, a new section goes at the end, and it carries no uppercase BCP 14
   > keyword.

Change nothing else in CLAUDE.md; the version table is unaffected.

### 4.5 `WORKFLOWS.md`

In "## Who owns what", add a row to the table after the "Which normative sentences
are covered by what" row:

```
| Implementation mechanism: how a Runtime or Connector meets a requirement | `IMPLEMENTING.md`, non-normative | the drafts are the authority; a disagreement is a defect in the guide |
```

### 4.6 `draft/README.md`

In "## 1. What this is", at the end of the first paragraph (which ends "a change
made there is the change (`WORKFLOWS.md`, "Editor-first")."), append:

> Mechanism the drafts leave to the implementer is described, non-normatively, in
> `../IMPLEMENTING.md`; it is not part of the contract.

### 4.7 `CONTRIBUTING.md`

After the first paragraph (which ends "the change belongs in an implementation."),
insert a new paragraph:

> `IMPLEMENTING.md` describes, non-normatively, ways to meet the drafts'
> requirements. It is not part of the contract, and a change to it never changes
> what an implementation must do.

## 5. Proposed ledger

None. The step changes no text in either draft, so no normative sentence is added,
removed, changed or moved (Acceptance A1, A2). `revision/ledger.md` gains no rows.

## 6. Acceptance

From the brief:

- **A1. No draft text changes.**
  `git diff --stat rev-01 -- draft/draft-amap.xml draft/peer/ dist/ schemas/ fixtures/ spec/`
  prints nothing. `python3 draft/tools/normdiff.py rev-01` prints `No normative
  sentence was added, removed or changed.` for both drafts.
- **A2. The gate passes.** `python3 fixtures/validate.py && make -C draft` exits 0,
  with `121 fixtures checked, 0 unexpected.` and `114 signed peer cases and 10
  MIME cases checked, RFC 8032 vectors ok, 0 unexpected.` Afterwards `git status
  --short -- dist/` prints nothing.
- **A3. IMPLEMENTING.md exists and has the sections steps 07 to 09 will cite.**
  `grep -E '^#{1,3} ' IMPLEMENTING.md` prints exactly these 28 headings, in this
  order: `# Implementing AMMP`; `## 1. About this guide`; `## 2. Path handling`;
  `### 2.1 Writing into a Namespace`; `### 2.2 Appending to the audit log`; `###
  2.3 Reading what the Agent can influence`; `### 2.4 Size and count caps`; `## 3.
  Ingest and staging`; `### 3.1 Where Staging lives`; `### 3.2 Taking the private
  copy`; `### 3.3 Verifying a published request`; `## 4. Single-instance
  operation`; `## 5. Identifier derivation`; `### 5.1 Choosing the next req_id`;
  `### 5.2 Minting notice_id when a tree has several writers`; `## 6. Retention`;
  `### 6.1 Results`; `### 6.2 Inbound artifacts`; `### 6.3 The Runtime's own
  records`; `## 7. Operational failure`; `## 8. Composing outbound mail`; `## 9.
  Connector practice`; `### 9.1 Recording which Notices were relayed`; `### 9.2
  Running against a read-only inbound tree`; `### 9.3 Resolving a message body`;
  `## 10. Checking what the fixtures cannot`; `### 10.1 Operational checks`; `###
  10.2 Schema patterns on other regular-expression engines`. (The brief's six:
  path handling 2, ingest and staging 3, single-instance operation 4, identifier
  derivation 5, retention 6, operational failure 7.)
- **A4. CONFORMANCE.md names the -01 rendering and the companion, and points to the
  guide as non-normative.** `grep -c 'dist/draft-rapp-ammp-01.txt'
  CONFORMANCE.md` is at least 3; the mount listing block contains
  `dist/draft-rapp-ammp-peer-00.txt`; `grep -n 'IMPLEMENTING.md' CONFORMANCE.md`
  finds the new paragraph, and that paragraph contains "not normative" and "not
  mounted here". `grep -c 'draft-rapp-ammp-00' CONFORMANCE.md` is 0.

Added by this plan:

- **A5. Every draft section the guide cites exists.** Run:

  ```sh
  python3 - <<'EOF'
  import re, html
  x = open('draft/draft-amap.xml').read()
  t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x)))
  g = open('IMPLEMENTING.md').read()
  paras = [re.sub(r'\s+', ' ', p) for p in g.split('\n\n') if p.startswith('*Serves:*')]
  names = sorted({n for p in paras for n in re.findall(r'"([^"]+)"', p)})
  bad = [n for n in names if n not in t]
  print(len(paras), 'Serves lines,', len(names), 'names,', len(bad), 'missing', bad)
  raise SystemExit(1 if bad or len(paras) != 20 else 0)
  EOF
  ```

  It must exit 0 and report 20 Serves lines, 31 names and 0 missing.
- **A6. The guide is non-normative in form and says the drafts are the authority.**
  `grep -nwE 'MUST|SHOULD|SHALL|REQUIRED|RECOMMENDED|MAY|OPTIONAL|NOT'
  IMPLEMENTING.md` prints nothing. `grep -n 'The drafts are the authority'
  IMPLEMENTING.md` and `grep -n 'Nothing in this guide is a requirement'
  IMPLEMENTING.md` each print one line.
- **A7. Publication posture.** `grep -nE '/home/|Users/|@gmail\.com|~/'
  IMPLEMENTING.md` prints nothing (the same substrings `check_render.py` forbids in
  the drafts, plus home-relative paths). By reading: the guide names no reviewer,
  no person, no implementation, and no product other than AMMP and its drafts.
  `git diff rev-01 -- CONFORMANCE.md README.md CLAUDE.md WORKFLOWS.md draft/README.md CONTRIBUTING.md | grep -nE '^\+.*(/home/|Users/)'`
  prints nothing (this plan file is left out on purpose: it quotes those patterns).
- **A8. Discoverable.** `grep -l 'IMPLEMENTING.md' README.md CLAUDE.md WORKFLOWS.md
  draft/README.md CONTRIBUTING.md CONFORMANCE.md` lists all six files. The README
  link `[IMPLEMENTING.md](IMPLEMENTING.md)` resolves (the file exists at the root).
- **A9. Scope.** `git status --short` and `git diff --stat rev-01` list only the
  seven files in section 3 (one new, six changed). In particular `feature.json`,
  `install-sandy-feature.sh`, `SANDY-FEATURE.md`, `site/`, `docs/` and `revision/`
  are untouched, apart from this plan file and whatever the orchestrator adds to `revision/COUNT.jsonl`.
- **A10. The site is unaffected.** `python3 site/build_site.py --check` prints
  `site: 15 pages, docs/ matches site/`.

## 7. Verification

```sh
cd <repository root>
python3 fixtures/validate.py && make -C draft
git status --short -- dist/
python3 draft/tools/normdiff.py rev-01
git diff --stat rev-01 -- draft/draft-amap.xml draft/peer/ dist/ schemas/ fixtures/ spec/
git status --short; git diff --stat rev-01
grep -E '^#{1,3} ' IMPLEMENTING.md
# A5: the python block in section 6
grep -nwE 'MUST|SHOULD|SHALL|REQUIRED|RECOMMENDED|MAY|OPTIONAL|NOT' IMPLEMENTING.md
grep -n 'The drafts are the authority' IMPLEMENTING.md
grep -n 'Nothing in this guide is a requirement' IMPLEMENTING.md
grep -nE '/home/|Users/|@gmail\.com|~/' IMPLEMENTING.md
grep -n 'IMPLEMENTING.md\|draft-rapp-ammp-peer-00\|draft-rapp-ammp-01' CONFORMANCE.md
grep -c 'draft-rapp-ammp-00' CONFORMANCE.md
grep -l 'IMPLEMENTING.md' README.md CLAUDE.md WORKFLOWS.md draft/README.md CONTRIBUTING.md CONFORMANCE.md
python3 site/build_site.py --check
wc -w dist/*.txt   # unchanged: 25593 and 19171
```

Then read `IMPLEMENTING.md` and the six edited passages whole, checking that each
says what section 4 specifies and that nothing states a requirement.

## 8. Deviations

**8.1 The guide is not mounted into sandboxes (operator's attention).** The brief
says `CONFORMANCE.md` "says where the guide is". In a sandbox the only paths
available are the five `feature.json` mounts (finding 3), so this plan has
CONFORMANCE.md say that the guide is at the root of the amap-spec repository and
is not mounted. The options:
- (a) As planned: no mount. The guide is empty until step 07, and an agent that
  needs mechanism asks for it. No host-wide risk.
- (b) Add a mount `{ "name": "IMPLEMENTING.md", "from": "IMPLEMENTING.md", "mode":
  "ro" }` to `feature.json`, add `IMPLEMENTING.md` to the install script's
  `missing` loop and plan line, and update SANDY-FEATURE.md ("Five named mounts",
  the mount table, the manifest table). Then CONFORMANCE.md would list
  `IMPLEMENTING.md` in its mount listing. A manifest error fails every launch on
  the host. Like `CONFORMANCE.md`, a single-file mount is not live, so a sandbox
  needs a relaunch to see a new version. This is best done once steps 07 to 09
  have filled the guide, as an operator change.
- (c) Mount a directory instead. This would need the guide to move out of the root,
  against D7. Not recommended.

**8.2 Four sections beyond the brief's list.** The brief names six section topics;
the guide has those as sections 2 to 7, in the brief's order. Sections 8 (composing
outbound mail), 9 (Connector practice) and 10 (checking what the fixtures cannot)
are added, because the draft holds mechanism there that steps 08 and 09 are likely
to demote (finding 4). Section 1 (about this guide) holds the purpose the brief
asks for. If a later planner finds no use for a section, it stays as a placeholder.
It is not removed or renumbered.

**8.3 One CONFORMANCE.md sentence corrected beyond the brief.** The sentence that
made the core rendering "the only authority … for the peer lane as well" left the
companion out after step 02 (finding 2). Edit 4.2.2 names both drafts. This is a
documentation fix that follows the move ("Documentation moves with the text"), not
a change of meaning.

**8.4 D7's informative citation of the guide from the draft is deferred.** D7 says
the draft cites the guide informatively. The brief says no draft text changes in
this step, so the citation is left for the first step that demotes into the guide
(section 9).

## 9. Out of scope

- The informative citation of `IMPLEMENTING.md` from the core draft (an `<eref>` or
  an informative reference to the repository file). Step 07 should add it when it
  first demotes mechanism, and record it in "Changes since draft-rapp-ammp-00".
- Any content in the guide's sections. Steps 07 to 09 fill them, each with ledger
  rows. When a step renames or restructures a draft section that a `*Serves:*` line
  cites, that step updates the line, and A5 is the check to rerun.
- Guidance for the companion draft (signed peer traffic, the directory and roster).
  The companion's interop pass comes after Stage 1. Its sections will be added at
  the end of the guide (section 11 onward).
- Section 7's content (#45, Stage 2).
- A sandbox mount for the guide (8.1(b)): an operator change to `feature.json`,
  `install-sandy-feature.sh` and `SANDY-FEATURE.md`.
- The site (`site/`, `docs/`). Its links point at `main`, where the guide does not
  exist until `rev-01` is promoted. Link it from `implementers.html` after that.
- `SECURITY.md` and `CONSUMERS.md`. Neither lists the repository's files.
