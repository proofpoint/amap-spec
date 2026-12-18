# Step 07: Interop rewrite: Volume Layout (plan)

The step can be planned as briefed. Nothing here changes a decision in
`revision/DESIGN.md` section 2. This is an `operator` step: every outcome in
section 5 is a proposal for the editor. Six points need the editor's
judgment in particular, and the plan proposes an answer to each:

1. **The restated path rules** (rows 07-9 to 07-15). The three conjunctive
   legs and the read-side recipe become two property sentences each. The
   SHOULD on link count is kept, worded as "more than one link", because
   hard links are a threat the draft names (`sec-3-3`). Dropping it would
   be the alternative.
2. **`req_id` after deletion** (row 07-35). The `sec-4-2` caveat becomes "MUST
   NOT thereby reuse a `req_id`". `sec-5-1` still says `req_id` is
   monotonic. Step 08 owns `sec-5-1`, and the editor may prefer "keep
   `req_id` monotonic" here. See 8.3.
3. **The 128-bit minting formula** (row 07-25) leaves the core. The
   companion's "The Peer Tree" keeps it, normatively, for `peer/`. See 8.4.
4. **Edits outside Volume Layout** (row 07-42 and section 4.2 to 4.6). The
   `sec-10-3` conformance bullet re-imposes the three legs by name, and
   `sec-11-2`, `sec-11-12`, `sec-11-14` and `app-h` cite `sec-4-1` for text
   that leaves it. The plan fixes those sentences and nothing else in them.
   See 8.1.
5. **Keyword-free text cut from `sec-4`** (section 4.12). Most of it is
   stated elsewhere in the draft. One sentence ("There is exactly one
   inbound Sidecar directory ...") is now implied, not stated. See 8.5.
6. **The body does not cite `IMPLEMENTING.md`.** Only the changes entry
   names it. D7 says the draft cites the guide informatively. The plan
   leaves the reference to step 10 (references, #30). See 8.6.

## 1. Outcome

Volume Layout (`sec-4`, `sec-4-1`, `sec-4-2`) states what each party must
achieve at the Volume, and leaves out how:

- the layout and who writes each path;
- attribution by Namespace;
- the `.tmp` publish rule and the commit sentinel;
- single writer and single drainer;
- filename identifiers as the path authority;
- the write-side and read-side path properties;
- ingest by copy;
- byte-absence;
- the tree rules;
- read-only inbound;
- the `req-` reservation;
- the extension space;
- the deletion table.

The system-call recipes, the single-instance lock, the minting formula and
the `req_id` counter now live in `IMPLEMENTING.md`, in sections 2.1 to 2.4,
3.1 to 3.3, 4, 5.1, 5.2, 7 and 9.1. Repeated rationale is cut. It is still
in `sec-3-3`, `sec-3-1` and `sec-11`.

Measured in the trial run:

- Volume Layout renders at 1474 words, against 2982 at -00 (limit 1491).
- The core rendering goes from 25848 to 24528 words.
- Of the 41 normative sentences in the section, 29 are `keep` (9 of them
  unchanged), 10 `restate` and 2 `demote`. One more sentence, in
  `sec-10-3`, is `restate`.
- Core coverage goes from 137 to 129 sentences in scope, and the
  unclassified baseline from 101 to 78.
- The companion does not change. Its check that the core's section
  numbers match still passes.

## 2. Findings

All commands were run from the repository root on
`step-07-volume-layout-rewrite` (= `rev-01` with steps 01 to 06), with a
clean tree. The trial edits were made only in a `git archive HEAD` copy under
the session scratchpad.

1. **Baseline.** `make -C draft` passes. Core coverage is `137 normative
   sentences in scope: 8 fixture, 0 informative, 28 operational, 101
   unclassified`, and the companion's is `160 ... 64 fixture, 6
   informative, 90 operational, 0 unclassified`. The fixture gate reports
   `121 fixtures checked, 0 unexpected.` and `114 signed peer cases and 10
   MIME cases checked, RFC 8032 vectors ok, 0 unexpected.`
   `wc -w dist/*.txt` gives 25848 (core) and 19171 (companion).
   `xml2rfc --version` gives 3.34.1. `python3 draft/tools/normdiff.py main`
   reports no change to any `sec-4*` sentence, so the current sentences are
   the -00 sentences, and their ids are the -00 ids.
2. **How "length" is measured.** The brief does not define length. The plan
   counts words in the rendered text of section 4. The count runs from
   the line `4.  Volume Layout` up to the line
   `5.  Outbound: Submit Request`, and includes the figure and the table.
   Page headers and footers are left out. So are table rule lines (`+===+`,
   `+---+`) and the `|` cell separators, which `wc -w` would otherwise count
   as words: each table line has five of them.
   The script (Acceptance A3) gives 2982 for the -00 rendering
   (`git show main:dist/draft-rapp-ammp-00.txt`), so the limit is 1491. It
   gives 2950 for `rev-01` today and 1474 for the text in section 4.1.
   - The -00 split: 261 (intro and figure), 2302 (`sec-4-1`), 419 (`sec-4-2`).
   - The proposed split: 181, 1017 and 276.
   - **Do not lengthen the text in 4.1 without re-measuring.** The margin is
     17 words. The first trial was 1990 words; it took four rounds of
     cutting to get under the limit.
3. **The sentence inventory.** `normative.extract` finds 41 normative
   sentence ids in `sec-4`, `sec-4-1` and `sec-4-2`: 1 in `sec-4`, 32 in
   `sec-4-1` and 8 in `sec-4-2`. Their coverage today: 10 operational and
   31 baseline (unclassified). The splitter (`SPLIT` in
   `draft/tools/normative.py`) breaks only where the next sentence starts
   with a capital, `*`, `"`, a backtick, `(` or `[`. A sentence that starts
   with `<tt>notice_id</tt>`, `<tt>content_ref</tt>`, `<tt>&lt;name&gt;</tt>`
   or an `<xref>` therefore joins the one before it. That is why ids
   `412fad9fa81f`, `19764099b262`, `21f090a09837`, `6e0e18a01716` and
   `810e7f6e77ee` each span two or three sentences, and why the new
   `f80abbe1823d`, `d5c40828447a`, `bc8f8ab528a9` and `37c6951faa41` do too.
   The ledger keys rows by these ids.
4. **The companion depends on `sec-4`, `sec-4-1` and `sec-4-2` by number.**
   `check_render.py --core` fails if a cited core anchor is renumbered.
   - The companion cites `AMMP` section 4 for "attribution is the
     Namespace" and for the `inbound/` obligations that apply to `peer/`:
     Runtime-owned; MAY be mounted read-only; a Connector MUST NOT require
     write access; only the Runtime deletes; conservative, age-based
     retention.
   - It cites section 4.1 for:
     - the tree rules and the outbound extension space (line ~303);
     - single writer and single drainer, ingest by copy and read-only
       tolerance (line ~378);
     - "MUST apply the read-side discipline of 4.1" (line ~1368);
     - the stable Connector id and the outcome rule (lines ~1480-1481).
   - It cites section 4.2 for the deletion table (lines ~1493, ~1497).

   The new text keeps every one of these, under the same lead-ins ("Tree
   rules", "Read-side discipline", "Outbound extension space", ...). It adds
   and removes no `<section>`: `grep -c '<section' draft/draft-amap.xml` is
   68 before and after.
5. **Text elsewhere in the core that the rewrite would make wrong.** Every
   `xref` to `sec-4`, `sec-4-1` or `sec-4-2` from outside Volume Layout was
   read: 41 of them. Most still hold, because the property they cite stays.
   These do not:
   - `sec-10-3`, Runtime class, id `810e7f6e77ee` (normative): "write-side
     path discipline (the conjunctive parent-chain-pinning,
     no-follow-while-building, and non-following-final-component rule)".
     Left as is, it would make the demoted legs normative again through
     the conformance class.
   - `sec-11-2`, second paragraph: "`sec-4-1` states the write-side
     discipline as three conjunctive requirements". Fifth paragraph: "The
     read side mirrors all of it (`sec-4-1`): per-component no-follow opens
     ... an `fstat` ...". Neither carries a keyword.
   - `sec-11-12`: "A read-only inbound mount is the mechanism that makes a
     delivered Notice unforgeable (`sec-4-1`)". After the rewrite the
     read-only permission is in `sec-4`, not `sec-4-1`.
   - `sec-11-14`, list item: "Write-side path discipline, in all three of
     its conjunctive legs."
   - `app-h`, three list items: the three legs with their flags; the
     read-side recipe with `fstat`; "such as an OS-level lock held for the
     process lifetime".

   Section 4.2 to 4.6 fixes exactly these and nothing else in those
   sections. Steps 09 and 10 own the full rewrite of `sec-10`, `sec-11`
   and `app-h`.
6. **Other places that cite Volume Layout content.** These still hold, and
   none changes:
   - `sec-5-1`: "derive it from `max(pending, processed, results) + 1`".
     This is step 08's. The new `sec-4` no longer repeats the formula.
     After the rewrite, a grep for mechanism tokens across `sec-4` to
     `sec-10` finds only this line (Acceptance A12).
   - `sec-7-3`: "never on the provider `message.id`, for the reason given
     in `sec-4-1`". The new `sec-4-1` gives the reason in short ("external
     and not character-set-safe") and cites `sec-11-1` for the rest.
   - `sec-10-2`: "`inbound/notices/processed/` is an OPTIONAL directory
     convention (`sec-4-1`)". It is still defined there.
   - Terminology, "Staging". It is defined as "Runtime-private storage
     outside the Volume, unreachable from any Agent's mount". So the new
     ingest rule says "copy the bytes into Staging", and the separate
     lead-in "Runtime-private Staging lives outside the mounted Volume"
     goes.
   - `sec-3-3`: "`sec-4-1` states the path, open, copy, and concurrency
     discipline". It is still true as properties.
   - `sec-11-3`, `sec-11-4` and `sec-11-13`. They restate rules that stay,
     and carry duplicates of 07-23 and 07-35 that step 09 removes.
7. **Step 06 handover.** Step 06's plan, section 4.3, lists what step 07
   can cut. "The new paragraph" there means two places: the opening of
   `sec-3-3`, which has the trust boundary, one writer and one drainer, and
   growth by adding Agents; and `sec-3-3`'s third consequence, which has
   why it is a copy and not a move or a hard link. All four step-07 items
   are done:
   - the ingest rationale is cut, and its one MAY is kept in `sec-4-2`;
   - the single-writer rationale and the lock go to `IMPLEMENTING.md`
     section 4;
   - the read-only clause is cut, and `sec-11-12` keeps it;
   - the per-leg justifications are split: `sec-11-2` keeps the threat,
     and `IMPLEMENTING.md` section 2 gets the mechanism.
8. **The coverage gate after the change** (trial). `check_coverage.py`
   reports 33 stale entries (the removed ids, section 4.8) and 25
   unclassified new sentences. With the stale entries removed and the 25
   entries of section 4.8 added, it prints `check_coverage
   (draft/draft-amap.xml): 129 normative sentences in scope: 8 fixture, 2
   informative, 41 operational, 78 unclassified` and `check_coverage: OK`.
   Of the 33 removed entries, 23 were baseline and 10 operational. Nothing
   new is unclassified.
9. **The rest of the gate, in the trial.**
   - sync: 0 differ.
   - Both `check_render: OK`, including "section numbers for the core match
     it".
   - Fixture gate unchanged.
   - `make -C draft reproducible` reports "identical" for both drafts.
   - `cmp draft/draft-amap.xml dist/draft-rapp-ammp-01.xml` succeeds.
10. **`IMPLEMENTING.md`'s "Serves" lines quote draft lead-ins.** Step 05's
    Acceptance A5 checks that each quoted name occurs in the draft. One name
    disappears with this step: "Runtime-private Staging lives outside the
    mounted Volume". Section 3.1's Serves line is updated to cite
    "Terminology", "Staging" and "Ingest by copy". With that change, the A5
    script reports 20 Serves lines, 32 names, 0 missing. Every other lead-in
    the guide cites is kept word for word.
11. **Counts in repository documents.** "101" (unclassified) and "137" (in
    scope) appear in `CLAUDE.md` (two places), `WORKFLOWS.md`,
    `draft/README.md` and the header comment of `draft/coverage.toml`. The
    convention "Documentation moves with the text" requires updating them
    (section 4.10). README and `CONFORMANCE.md` state neither count, and do
    not describe the demoted mechanism.
12. **Things that still describe the -00 mechanism and are left alone.**
    - The `fixtures/validate.py` NOT-CHECKED docstring describes the three
      legs, citing `spec/contract.md`. That is the frozen spec, which is a
      known-open item in CLAUDE.md. The docstring belongs to step 09, which
      rewrites `app-h`'s list.
    - `CLAUDE.md`'s "What a green gate does NOT prove" paraphrases that
      docstring, so it is accurate as long as the docstring is.
    - `site/src/implementers.html` lists the three legs. The site describes
      `main` (the -00), and steps 05 and 06 left the site out of scope.
13. **Dead ends.**
    - Do not add or remove a `<section>` in `sec-4`. A new `sec-4-3` is
      harmless, but splitting `sec-4-1` renumbers nothing useful and risks
      the companion's citations.
    - Do not write "MUST follow no symbolic link". The trial used it once;
      it reads badly as BCP 14. The text says "MUST NOT follow a symbolic
      link".
    - Do not paraphrase the XML in 4.1. The expected sentence ids in
      sections 4.8 and 5 are those of the text as given. Line breaks and
      indentation do not matter: ids are taken after whitespace is
      collapsed. Words and punctuation do.
    - Do not touch the companion, `schemas/`, `fixtures/` or `spec/`.
    - `wc -w` over the whole section counts table rule characters (see 2).
      Use the script in A3.

## 3. Files

| File | Change |
|---|---|
| `draft/draft-amap.xml` | `sec-4` replaced (4.1); the sentence or pointer fixes in `sec-10-3`, `sec-11-2`, `sec-11-12`, `sec-11-14` and `app-h` (4.2 to 4.6); one bullet in `app-history` (4.7) |
| `dist/draft-rapp-ammp-01.xml`, `dist/draft-rapp-ammp-01.txt` | regenerated by `make -C draft`, never edited |
| `draft/coverage.toml` | 33 stale entries removed, 25 added, header comment updated (4.8) |
| `IMPLEMENTING.md` | text written into sections 2.1 to 2.4, 3.1 to 3.3, 4, 5.1, 5.2, 7 and 9.1; one Serves line changed (4.9) |
| `CLAUDE.md`, `WORKFLOWS.md`, `draft/README.md` | the unclassified and in-scope counts (4.10) |
| `revision/ledger.md` | rows 07-1 to 07-42 appended (section 5) |

Nothing else changes. In particular, these are untouched: `draft/peer/`,
`dist/draft-rapp-ammp-peer-00.*`, `draft/fixtures.toml`, `schemas/`,
`fixtures/`, `spec/`, `site/`, `docs/`, `CONFORMANCE.md`, `README.md`,
`.github/`, `.claude/`, `revision/PLAN.md` and `revision/DESIGN.md`.
`revision/COUNT.jsonl` is the orchestrator's.

## 4. Text changes

### 4.1 `<section anchor="sec-4">` (Volume Layout, with `sec-4-1` and `sec-4-2`): replace

Replace everything from the line `    <section anchor="sec-4">` up to, but not
including, the line `    <section anchor="sec-5">` with the block below,
exactly. The figure's `CDATA` body changes in one place only: the four
comment lines of `ext/<name>/` become two. That figure is `type="text"` and
is not synced, so `make -C draft sync` is not needed. Keep the indentation
as given. The block was rendered and gated in the trial.

```xml
    <section anchor="sec-4">
      <name>Volume Layout</name>
      <t>The Runtime owns the Volume. A Connector has access <strong>only</strong> within its own
<tt>&lt;agent-id&gt;/</tt>, and only to the paths below. The <tt>inbound/</tt> subtree is Runtime-owned and MAY
be mounted read-only.</t>
      <t><tt>&lt;volume-root&gt;</tt> is a deployment's name for the Volume root;
nothing in this protocol derives from it.</t>
      <figure anchor="ex-volume-layout">
        <name>Volume layout (illustrative — not a fixture)</name>
        <sourcecode type="text"><![CDATA[
<volume-root>/
  identity.json           # runtime/provisioner: Binding Record (S9)
  <agent-id>/
    outbound/
      req-<id>.json          # agent -> runtime: Submit Request
      req-<id>.attachments/  # agent -> runtime: Sidecar bytes,
                             #   ordinals 0 1 2 ...
      results/<id>.json      # runtime -> agent: verdict for req <id>
      processed/req-<id>.json  # runtime: consumed requests
      ext/<name>/            # connector-owned side channel;
                             #   <name> is a stable connector id
    inbound/
      notices/notice-<id>.json  # runtime -> agent: delivered event
      notices/<notice-id>.attachments/  # bytes asserted clean,
                                        #   ordinals 0 1 2 ... (S7.2)
      notices/processed/     # OPTIONAL - connector archive,
                             #   writable-inbound deployments only
      messages/notice-<id>.json  # runtime -> agent: full message
      cursor.json            # runtime: inbound poll cursor
    peer/                    # OPTIONAL - peer-origin profile:
                             #   same layout as inbound/
    directory.json           # OPTIONAL - runtime: Peer Directory
    audit/
      log.jsonl              # runtime: append-only action log
]]></sourcecode>
      </figure>
      <section anchor="sec-4-1">
        <name>Obligations</name>
        <t><strong>Attribution by Namespace.</strong> Attribution is <em>the Namespace a file
arrived in</em>. A Runtime MUST reject a Submit Request whose
<tt>agent_id</tt>, when present, does not match the Namespace it was found in, and
MUST NOT use that member to attribute the request. A Runtime MUST know the
<tt>&lt;agent-id&gt;</tt> of every Namespace it serves: from its own configuration
or, where its own layout carries it, from the Namespace's path, and MUST NOT
take it from anything the Agent writes. A Runtime that cannot name the
Namespace in which it found a Submit Request MUST reject that request.</t>
        <t><strong>All writes are atomic.</strong> Every artifact in the tree above is published by
writing a <tt>.tmp</tt> sibling and then renaming it into place. Readers MUST ignore <tt>*.tmp</tt> entries.</t>
        <t><strong>Single writer, single drainer.</strong> A Runtime MUST NOT run two
concurrent drains of one Namespace, and a Connector MUST NOT run two
concurrent writers into one. Behavior under violation is unspecified
(<xref target="sec-11-4"/>).</t>
        <t><strong>Filename identifiers are the authority for paths.</strong> An identifier taken
from a file's <em>contents</em> MUST NOT determine a write path. The Runtime derives identifiers
from the validated filename, on a restricted character set.</t>
        <t><strong>Write-side path discipline.</strong> Every write, rename, directory
creation, or archive move a Runtime makes into or within a Namespace MUST
reach the object the Runtime resolved from the Namespace root, following no
symbolic link at any path component at the moment of the act
(<xref target="sec-11-2"/>). A file the Runtime creates, including each
<tt>.tmp</tt> sibling and each Sidecar blob, MUST be new: if anything already
exists at that name, the write MUST fail. Where the Runtime appends to an
existing file, as it does to <tt>audit/log.jsonl</tt>, it MUST write only to a
regular file and MUST NOT block on a special file found there, and it SHOULD
refuse a file with more than one link.</t>
        <t><strong>Read-side discipline.</strong> When a Runtime opens a path the Agent
can influence — every <tt>req-&lt;id&gt;.json</tt>, every Sidecar ordinal, and,
where <tt>inbound/</tt> is writable, anything it reads back from there — it
MUST NOT follow a symbolic link at any path component, MUST NOT block on a
special file, and MUST read only a regular file, judged on the object it
opened; it SHOULD refuse a file with more than one link. It MUST enforce a
deployment-configured per-file size cap and per-request Sidecar count cap.</t>
        <t>A Connector's one Agent-influenceable read path — resolving a <tt>notice_id</tt> to
<tt>inbound/messages/notice-&lt;id&gt;.json</tt> — MUST be built only from a
pattern-validated <tt>notice_id</tt> and MUST confine
resolution to the Connector's own <tt>inbound/</tt> tree (<xref target="sec-7-3"/>).</t>
        <t><strong>Sidecar ordinal binding.</strong> Sidecar blobs are named by
0-based ordinals equal to the Descriptor's array index, which is the sole
binding authority. A Descriptor's <tt>filename</tt> is
display-only, and MUST NOT be used as a path.</t>
        <t><strong>Commit sentinel.</strong> All Sidecar bytes are written — <tt>.tmp</tt> sibling, then
rename — <strong>before</strong> <tt>req-&lt;id&gt;.json</tt>; the JSON file's presence is the only
publish signal. Before acting on a request, the Runtime MUST verify on its
private copy (below) that every referenced ordinal exists with the declared
size and digest.</t>
        <t><strong>Inbound paths are keyed on the notice identifier.</strong> A Runtime
MUST key each inbound Sidecar directory and each
<tt>inbound/messages/notice-&lt;id&gt;.json</tt> on the notice identifier it
minted, and MUST NOT key either on the provider <tt>message.id</tt>, which is
external and not character-set-safe (<xref target="sec-11-1"/>).</t>
        <t><strong>Ingest by copy.</strong> Before validating, evaluating policy on, or
composing from any Agent-authored artifact — <tt>req-&lt;id&gt;.json</tt> and
every Sidecar ordinal — the Runtime MUST copy the bytes into
Staging and MUST perform every check, including size and <tt>sha256</tt>
verification, and all composition on that copy alone.</t>
        <t><strong>Byte-absence is the gate.</strong> The Runtime MUST NOT place non-clean bytes in
an Agent's Namespace. <tt>content_ref</tt> is the Runtime's access grant, present
only for bytes it has published as clean (<xref target="sec-7-2"/>).</t>
        <t><strong>Tree rules.</strong> Every Runtime-owned inbound-class tree is an <strong>origin
class</strong>: a consumer MUST derive the class of a document from the tree it was
read from, and MUST NOT derive it from any member of the document. <tt>notice_id</tt> uniqueness
is per tree; where a tree has more than one writer, each MUST mint so that a
collision between writers is negligible, and a consumer keying state across
trees MUST include the tree in that key.
<tt>content_ref</tt> resolves only within the <tt>notices/</tt> directory of the tree the
enclosing document was read from. Write authority per tree is distinct and
MUST be structurally enforced; it MUST NOT depend on configuration the writer
itself reads. <tt>inbound/</tt> is the one tree the core protocol defines; a
profile, such as <xref target="AMMP-PEER"/>, MAY define others.</t>
        <t><strong>Inbound is Runtime-owned, and read-only is a valid posture.</strong>
A Connector MUST NOT require write access anywhere under <tt>inbound/</tt>:
it MUST start, relay Notices, and resolve bodies when every write, rename,
and directory creation under <tt>inbound/</tt> fails. <tt>inbound/notices/processed/</tt>
is an OPTIONAL archive a Connector MAY use only where a deployment leaves
inbound writable; nothing on either side may depend on it.</t>
        <t><strong>Consumption tracking is Connector-private.</strong> How a Connector
records which Notices it has relayed is outside this protocol
(<xref target="app-i"/>). A Connector that keeps such state under
<tt>outbound/</tt> MUST NOT use a name beginning <tt>req-</tt>, which is
reserved for Submit Requests and their Sidecars.</t>
        <t><strong>Outbound extension space.</strong> <tt>outbound/ext/&lt;name&gt;/</tt> is a
Connector-owned side channel that a Runtime MAY read by out-of-band
agreement. <strong><tt>&lt;name&gt;</tt> is a stable Connector id: it MUST NOT
change when the Connector's repository, package, or deployment is renamed or
moved, and a Runtime that reads the
directory MUST treat it as opaque, never as a name to parse or to match
against a repository or path.</strong> <tt>&lt;name&gt;</tt> MUST be a single
path segment of 1 to 64 characters drawn from lowercase ASCII letters,
digits, hyphen and underscore, beginning with a letter or digit. This document specifies no
shape for anything under it, and nothing security-relevant may be built on
it. A Connector's per-Notice <strong>outcome</strong> file there states what
the receiving side did with a Notice; a party MUST NOT treat an outcome as
proof of delivery or of non-delivery, and the Runtime's own delivery record
is authoritative over it (<xref target="sec-11-15"/>). There is no inbound
extension space.</t>
      </section>
      <section anchor="sec-4-2">
        <name>Deletion rights</name>
        <t>This table names who may delete each artifact.</t>
        <table>
          <thead>
            <tr>
              <th align="left">Artifact</th>
              <th align="left">Written by</th>
              <th align="left">May be deleted by</th>
              <th align="left">Basis</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td align="left">
                <tt>outbound/req-&lt;id&gt;.json</tt> (pending) and <tt>req-&lt;id&gt;.attachments/</tt></td>
              <td align="left">Connector</td>
              <td align="left">Runtime</td>
              <td align="left">Consumption — the move to <tt>processed/</tt>, or deletion once the Result is written. The Connector MUST NOT delete or rewrite a published request; un-publishing is unspecified. A Runtime MAY treat a request changed after publication as malformed.</td>
            </tr>
            <tr>
              <td align="left">
                <tt>outbound/processed/req-&lt;id&gt;.json</tt></td>
              <td align="left">Runtime</td>
              <td align="left">Runtime at will; Connector after reading the matching Result</td>
              <td align="left">The Runtime's own archive. A Connector that deletes here or in <tt>results/</tt> MUST NOT thereby reuse a <tt>req_id</tt> (<xref target="sec-5-1"/>). A Runtime MUST NOT rely on <tt>processed/</tt> as durable state (for deduplication, say), since the Connector may delete there.</td>
            </tr>
            <tr>
              <td align="left">
                <tt>outbound/results/&lt;id&gt;.json</tt></td>
              <td align="left">Runtime</td>
              <td align="left">Connector, once read; Runtime by retention</td>
              <td align="left">Runtime-side deletion SHOULD be age-based and generous: nothing tells the Runtime that a Result has been read, and one deleted unread is a lost verdict.</td>
            </tr>
            <tr>
              <td align="left">
                <tt>inbound/notices/notice-&lt;id&gt;.json</tt>, <tt>inbound/messages/notice-&lt;id&gt;.json</tt>, and their <tt>.attachments/</tt> Sidecar directories</td>
              <td align="left">Runtime</td>
              <td align="left">Runtime only. Where a deployment leaves inbound writable, the Connector MAY move or delete per the optional <tt>processed/</tt> convention, but MUST NOT depend on the ability.</td>
              <td align="left">Runtime retention policy. Absent a seam-visible consumption signal (<xref target="app-i"/>), retention MUST be conservative and age-based.</td>
            </tr>
            <tr>
              <td align="left">
                <tt>inbound/cursor.json</tt></td>
              <td align="left">Runtime</td>
              <td align="left">Runtime</td>
              <td align="left">Internal state.</td>
            </tr>
            <tr>
              <td align="left">
                <tt>audit/log.jsonl</tt></td>
              <td align="left">Runtime</td>
              <td align="left">Runtime (rotation)</td>
              <td align="left">The Connector MUST NOT delete it.</td>
            </tr>
            <tr>
              <td align="left">
                <tt>identity.json</tt></td>
              <td align="left">Runtime or provisioner</td>
              <td align="left">Runtime or provisioner</td>
              <td align="left">Consumers already tolerate its absence (<xref target="sec-9"/>).</td>
            </tr>
            <tr>
              <td align="left">
                <tt>outbound/ext/&lt;name&gt;/</tt></td>
              <td align="left">Connector</td>
              <td align="left">Connector; Runtime, only what its out-of-band agreement says it consumes</td>
              <td align="left">A Runtime MUST NOT delete the directory itself or anything else under it, and an operator reset is not consumption.</td>
            </tr>
            <tr>
              <td align="left">
                <tt>directory.json</tt></td>
              <td align="left">Runtime</td>
              <td align="left">Runtime</td>
              <td align="left">Advisory (<xref target="AMMP-PEER"/>); it carries no state.</td>
            </tr>
          </tbody>
        </table>
      </section>
    </section>
```

What changed, paragraph by paragraph (the ledger has the sentence-level
detail):

- **`sec-4` intro.** "and mounts each Agent's Namespace into that Agent's
  sandbox" is cut; `sec-3-3` opens with it. "Within that Namespace, write
  access may be narrower still:" is cut, and the sentence keeps its MAY
  (07-1). The Volume-root paragraph is shortened. The paragraph "There is
  exactly one inbound Sidecar directory ..." is cut (8.5).
- **Figure.** The `ext/<name>/` comment is shortened to "connector-owned
  side channel; <name> is a stable connector id". The rules are in the
  "Outbound extension space" paragraph.
- **"Isolation is structural."** Cut. It is `sec-3-3`'s second consequence.
- **"All writes are atomic."** "(`os.replace` or the equivalent)" is cut
  (`IMPLEMENTING.md` 7).
- **"Single writer, single drainer."** The two MUST NOTs and "Behavior under
  violation is unspecified" stay. The rest goes to `sec-11-4` and
  `IMPLEMENTING.md` 4.
- **"Write-side path discipline."** The three legs, the two branches of
  (c), and the justifications become three sentences (07-9 to 07-14).
- **"Read-side discipline."** Becomes two sentences (07-15).
- **"Runtime-private Staging lives outside the mounted Volume."** Cut. It
  is in Terminology.
- **Ingest by copy.** The two MUSTs are merged (07-21, 07-22). The
  rationale paragraph after them is cut. Its MAY moves to the `sec-4-2`
  table (07-23).
- **"Inbound Sidecar directories are keyed ..."** The lead-in becomes
  "Inbound paths are keyed on the notice identifier", and the two MUSTs
  are merged (07-19, 07-20).
- **"Tree rules."** The formula is cut (07-25).
- **"Inbound is Runtime-owned, and read-only is a valid posture."** The
  mount rationale is cut (07-27).
- **"Consumption tracking is Connector-private."** The storage options
  are cut (07-29).
- **"Outbound extension space."** Shortened (07-30 to 07-33).
- **`sec-4-2`.** The table intro loses its second sentence. These Basis
  cells are shortened: pending, processed, results, inbound, `ext`,
  `directory.json`. The `ext` row's "May be deleted by" cell is shortened
  too.

### 4.2 `<section anchor="sec-10-3">`: the Runtime-class bullet (row 07-42)

Old:

```xml
they are obligations of the class regardless — write-side path discipline
(the conjunctive parent-chain-pinning, no-follow-while-building, and
non-following-final-component rule), ingest by copy, read-side open
discipline, and single-writer/single-drainer chief among them.</t>
```

New:

```xml
they are obligations of the class regardless — write-side path discipline,
ingest by copy, read-side discipline, and single-writer/single-drainer chief
among them.</t>
```

### 4.3 `<section anchor="sec-11-2">`: two pointer sentences (no keyword)

Old (second paragraph):

```xml
        <t><xref target="sec-4-1"/> states the write-side discipline as three conjunctive
requirements, and the conjunction is the point: each leg closes a gap the
other two leave open.</t>
```

New:

```xml
        <t>The write-side discipline of <xref target="sec-4-1"/> closes three gaps
together, and the conjunction is the point: closing any two leaves the third
open.</t>
```

Old (start of the fifth paragraph; its last sentence, "The caps are not
optional hardening: ...", stays as it is):

```xml
        <t>The read side mirrors all of it (<xref target="sec-4-1"/>): per-component no-follow
opens or an equivalently pinned walk, a non-blocking open, an <tt>fstat</tt>
through the open descriptor rather than a pre-open <tt>stat</tt> (which is itself
a race), refusal of a multiply-linked file, and enforced size and count
caps.
```

New:

```xml
        <t>The read side mirrors all of it (<xref target="sec-4-1"/>): no symbolic link
followed at any component, no blocking on a special file, a regular-file
check on the object actually opened rather than on an earlier lookup of the
path (which is itself a race), refusal of a multiply-linked file, and
enforced size and count caps.
```

The three bullets and the audit-log paragraph of `sec-11-2` stay. They
describe the threat, and step 09 decides how much mechanism Security
Considerations keeps.

### 4.4 `<section anchor="sec-11-12">`: one xref (no keyword)

In "A read-only inbound mount is the mechanism that makes a delivered Notice
unforgeable (`<xref target="sec-4-1"/>`)", change the target to `sec-4`.

### 4.5 `<section anchor="sec-11-14">`: one list item (no keyword)

`<t>Write-side path discipline, in all three of its conjunctive legs.</t>`
becomes `<t>Write-side path discipline.</t>`

### 4.6 `<section anchor="app-h">`: three list items (no keyword)

Old:

```xml
          <t>Write-side path discipline, all three conjunctive legs: full
parent-chain resolution through pinned directory descriptors from the
Namespace root; each directory component opened <tt>O_NOFOLLOW|O_DIRECTORY</tt>
at the moment it is added to that chain; and the final component created
<tt>O_EXCL</tt> and never followed, failing closed on <tt>EEXIST</tt> and <tt>ELOOP</tt>. Any
one leg alone is a known-insufficient partial mitigation (<xref target="sec-4-1"/>).</t>
```

New:

```xml
          <t>Write-side path discipline — every Runtime write into a Namespace
reaches the object the Runtime resolved, without following a symbolic link at
any path component, and every file it creates is newly created
(<xref target="sec-4-1"/>).</t>
```

Old:

```xml
          <t>Read-side open discipline — per-component no-symlink-follow opens,
non-blocking opens, <tt>fstat</tt>-based regular-file verification through the
open descriptor, and bounded reads and caps on every Agent-influenced
path (<xref target="sec-4-1"/>).</t>
```

New:

```xml
          <t>Read-side discipline — no symbolic link followed at any component, no
blocking on a special file, a regular-file check on the object actually
opened, and bounded reads and caps on every Agent-influenced path
(<xref target="sec-4-1"/>).</t>
```

Old:

```xml
deployment invariant, such as an OS-level lock held for the process
lifetime (<xref target="sec-4-1"/>).</t>
```

New:

```xml
deployment invariant (<xref target="sec-4-1"/>).</t>
```

### 4.7 `<section anchor="app-history">`: add a bullet

After the `<li>` that begins `<t><strong>The Volume is framed as a trust
boundary.</strong>`, add:

```xml
        <li>
          <t><strong>Volume Layout states properties, not mechanism.</strong>
<xref target="sec-4-1"/> now states what a Runtime's writes and reads in a
Namespace achieve (no symbolic link followed, no special file blocked on, a
created file always new, bounded reads) instead of the open flags and
descriptor walks that achieve them. It no longer prescribes how each side
keeps to a single instance, how writers sharing a tree keep notice
identifiers distinct, or how a Connector that deletes from <tt>processed/</tt> or
<tt>results/</tt> avoids reusing a <tt>req_id</tt>. Any means that achieves the property conforms. Rationale
repeated from <xref target="sec-3-3"/> and <xref target="sec-11"/> was cut.
The mechanism is described, without requirements, in the repository's
implementation guide (<tt>IMPLEMENTING.md</tt>).</t>
        </li>
```

It contains no capitalised BCP 14 keyword. Keep it that way: `normdiff`
reads the back matter. Step 10 consolidates the entries.

### 4.8 `draft/coverage.toml`

**Remove** the 33 entries whose sentences are gone. `check_coverage.py`
names them as STALE:

`085f5ab1ac02 ace0041a313e d7abb5420b0f 14862fff42dc 7c543ab207dd
502af2f588f3 37a939cdf8d5 7dc23866d0ba 54842e29e635 6e819deb910e
675e4a50d944 78b1f9c5e8b2 c98c3752a593 3567af1c1446 68a271ece93f
7de705eab8d3 24f7a56c4dfb 26e19e7fc058 a180a0381222 412fad9fa81f
19764099b262 553979be8d2e 6e0e18a01716 06df2092ab15 21f090a09837
acaa46cdf4f4 9eda82711925 9a63a8047234 99797338f56a 8f118c15e3e5
7557f2d40ac6 37c57ea1f54e 810e7f6e77ee`

**Add** these 25 entries, each with its real class. None is unclassified.
Put them where the removed ones were, or at the end of the file; order
does not matter to the gate. If an id differs from the one here, the XML
differs from 4.1 to 4.7. Fix the XML, not the id.
`python3 draft/tools/check_coverage.py draft/draft-amap.xml --emit` prints
the `text` values exactly.

```toml
[[sentence]]
id = "f37e4469507b"
section = "sec-4"
class = "informative"
note = "A permission; it asks nothing checkable of an implementer. The Connector side is the read-only inbound check of the Conformance section."
text = "The inbound/ subtree is Runtime-owned and MAY be mounted read-only."

[[sentence]]
id = "1938971e5823"
section = "sec-4-1"
class = "operational"
note = "Runtime behaviour on a request it cannot attribute: no document shows it. Check: place a request carrying agent_id where the Runtime has no name for the Namespace and confirm a rejected Result. Reworded for draft-rapp-ammp-01."
text = "A Runtime that cannot name the Namespace in which it found a Submit Request MUST reject that request."

[[sentence]]
id = "42b1da6c7f8b"
section = "sec-4-1"
class = "operational"
note = "Which identifier names a write path is Runtime behaviour no document shows. Check: submit a request whose req_id member differs from its filename and confirm the Result is written under the filename identifier."
text = "An identifier taken from a file's contents MUST NOT determine a write path."

[[sentence]]
id = "d5a8c7264ed6"
section = "sec-4-1"
class = "operational"
note = "Listed in the NOT-CHECKED docstring of fixtures/validate.py: write-side path discipline. Check: plant a symbolic link in place of a Namespace directory and at a predictable Runtime-written name, and confirm no write lands through either."
text = "Every write, rename, directory creation, or archive move a Runtime makes into or within a Namespace MUST reach the object the Runtime resolved from the Namespace root, following no symbolic link at any path component at the moment of the act ()."

[[sentence]]
id = "0018b627d66d"
section = "sec-4-1"
class = "operational"
note = "Listed in the NOT-CHECKED docstring of fixtures/validate.py: write-side path discipline (create new). Check: pre-create a file or a link at the name of a .tmp sibling and confirm the write fails."
text = "A file the Runtime creates, including each .tmp sibling and each Sidecar blob, MUST be new: if anything already exists at that name, the write MUST fail."

[[sentence]]
id = "50f752e8e17d"
section = "sec-4-1"
class = "operational"
note = "Write-side path discipline for the one append target. Check: replace audit/log.jsonl with a FIFO and confirm the drain neither blocks nor writes to it."
text = "Where the Runtime appends to an existing file, as it does to audit/log.jsonl, it MUST write only to a regular file and MUST NOT block on a special file found there, and it SHOULD refuse a file with more than one link."

[[sentence]]
id = "077ebce8565b"
section = "sec-4-1"
class = "operational"
note = "Listed in the NOT-CHECKED docstring of fixtures/validate.py: read-side open discipline. Check: replace a request or a Sidecar with a symbolic link, a FIFO and a second hard link in turn, and confirm the Runtime refuses each without blocking."
text = "When a Runtime opens a path the Agent can influence — every req-<id>.json, every Sidecar ordinal, and, where inbound/ is writable, anything it reads back from there — it MUST NOT follow a symbolic link at any path component, MUST NOT block on a special file, and MUST read only a regular file, judged on the object it opened; it SHOULD refuse a file with more than one link."

[[sentence]]
id = "32ca35df3273"
section = "sec-4-1"
class = "operational"
note = "Listed in the NOT-CHECKED docstring of fixtures/validate.py: caps. Check: submit an over-size Sidecar, and more Sidecars than the cap, and confirm neither is read in full."
text = "It MUST enforce a deployment-configured per-file size cap and per-request Sidecar count cap."

[[sentence]]
id = "58edea7d6b02"
section = "sec-4-1"
class = "operational"
note = "Connector read behaviour. Check: a notice_id outside the pinned pattern, or one naming a path outside the inbound tree, is not resolved."
text = "A Connector's one Agent-influenceable read path — resolving a notice_id to inbound/messages/notice-<id>.json — MUST be built only from a pattern-validated notice_id and MUST confine resolution to the Connector's own inbound/ tree ()."

[[sentence]]
id = "eb94bdc7c48a"
section = "sec-4-1"
class = "operational"
note = "Listed in the NOT-CHECKED docstring of fixtures/validate.py: the filename never-a-path invariant."
text = "A Descriptor's filename is display-only, and MUST NOT be used as a path."

[[sentence]]
id = "6f9d4cb49341"
section = "sec-4-1"
class = "operational"
note = "Listed in the NOT-CHECKED docstring of fixtures/validate.py: Sidecar file existence and size_bytes/sha256 matching the bytes. Check: publish a request with a missing ordinal, or a wrong digest, and confirm it is rejected."
text = "Before acting on a request, the Runtime MUST verify on its private copy (below) that every referenced ordinal exists with the declared size and digest."

[[sentence]]
id = "32ae506740e3"
section = "sec-4-1"
class = "operational"
note = "Listed in the NOT-CHECKED docstring of fixtures/validate.py: inbound Sidecar directories, and the body spool, keyed on the Runtime-minted notice identifier."
text = "A Runtime MUST key each inbound Sidecar directory and each inbound/messages/notice-<id>.json on the notice identifier it minted, and MUST NOT key either on the provider message.id, which is external and not character-set-safe ()."

[[sentence]]
id = "1c5d3ff871c9"
section = "sec-4-1"
class = "operational"
note = "Listed in the NOT-CHECKED docstring of fixtures/validate.py: ingest by copy."
text = "Before validating, evaluating policy on, or composing from any Agent-authored artifact — req-<id>.json and every Sidecar ordinal — the Runtime MUST copy the bytes into Staging and MUST perform every check, including size and sha256 verification, and all composition on that copy alone."

[[sentence]]
id = "f80abbe1823d"
section = "sec-4-1"
class = "operational"
note = "Tree rules: how a consumer derives class and keys state, and how writers mint, are behaviour; per-tree content_ref confinement for the peer tree is also pinned by invalid/peer-attachment-ref-index-mismatch.json."
text = "Every Runtime-owned inbound-class tree is an origin class: a consumer MUST derive the class of a document from the tree it was read from, and MUST NOT derive it from any member of the document. notice_id uniqueness is per tree; where a tree has more than one writer, each MUST mint so that a collision between writers is negligible, and a consumer keying state across trees MUST include the tree in that key. content_ref resolves only within the notices/ directory of the tree the enclosing document was read from."

[[sentence]]
id = "d5c40828447a"
section = "sec-4-1"
class = "operational"
note = "Write authority per tree is structural; checked by the write probe of the peer-origin profile, not by a document."
text = "Write authority per tree is distinct and MUST be structurally enforced; it MUST NOT depend on configuration the writer itself reads. inbound/ is the one tree the core protocol defines; a profile, such as , MAY define others."

[[sentence]]
id = "bc8f8ab528a9"
section = "sec-4-1"
class = "operational"
note = "Listed in the NOT-CHECKED docstring of fixtures/validate.py: connector tolerance of a read-only inbound tree; the prescribed check is in the Conformance section."
text = "A Connector MUST NOT require write access anywhere under inbound/: it MUST start, relay Notices, and resolve bodies when every write, rename, and directory creation under inbound/ fails. inbound/notices/processed/ is an OPTIONAL archive a Connector MAY use only where a deployment leaves inbound writable; nothing on either side may depend on it."

[[sentence]]
id = "6c9a85c4745f"
section = "sec-4-1"
class = "operational"
note = "Where a Connector keeps private state is filesystem layout, invisible to a document validator."
text = "A Connector that keeps such state under outbound/ MUST NOT use a name beginning req-, which is reserved for Submit Requests and their Sidecars."

[[sentence]]
id = "37c6951faa41"
section = "sec-4-1"
class = "operational"
note = "A directory name, chosen once and kept across renames, and treated as opaque by a Runtime: none of it is a document member. Check: the Connector chosen id matches ^[a-z0-9][a-z0-9_-]{0,63}$."
text = "Outbound extension space. outbound/ext/<name>/ is a Connector-owned side channel that a Runtime MAY read by out-of-band agreement. <name> is a stable Connector id: it MUST NOT change when the Connector's repository, package, or deployment is renamed or moved, and a Runtime that reads the directory MUST treat it as opaque, never as a name to parse or to match against a repository or path. <name> MUST be a single path segment of 1 to 64 characters drawn from lowercase ASCII letters, digits, hyphen and underscore, beginning with a letter or digit."

[[sentence]]
id = "7dc2767b2a51"
section = "sec-4-1"
class = "operational"
note = "How a party weighs an outcome against the Runtime delivery record is behaviour; no document shows it."
text = "A Connector's per-Notice outcome file there states what the receiving side did with a Notice; a party MUST NOT treat an outcome as proof of delivery or of non-delivery, and the Runtime's own delivery record is authoritative over it ()."

[[sentence]]
id = "b098b6613d8a"
section = "sec-4-2"
class = "operational"
note = "Deletion rights are filesystem behaviour."
text = "The Connector MUST NOT delete or rewrite a published request; un-publishing is unspecified."

[[sentence]]
id = "400f609245e8"
section = "sec-4-2"
class = "informative"
note = "A permission; it asks nothing checkable of an implementer."
text = "A Runtime MAY treat a request changed after publication as malformed."

[[sentence]]
id = "58fbe7b929f3"
section = "sec-4-2"
class = "operational"
note = "req_id reuse is state across the life of a Namespace; one document cannot show it."
text = "A Connector that deletes here or in results/ MUST NOT thereby reuse a req_id ()."

[[sentence]]
id = "c2282e23cebd"
section = "sec-4-2"
class = "operational"
note = "What a Runtime keeps as durable state is behaviour no document shows."
text = "A Runtime MUST NOT rely on processed/ as durable state (for deduplication, say), since the Connector may delete there."

[[sentence]]
id = "2ddec27c764a"
section = "sec-4-2"
class = "operational"
note = "Deletion rights are filesystem behaviour; the retention age is deployment policy."
text = "Runtime-side deletion SHOULD be age-based and generous: nothing tells the Runtime that a Result has been read, and one deleted unread is a lost verdict."

[[sentence]]
id = "98b723a602db"
section = "sec-10-3"
class = "operational"
note = "The class obligations no validator can observe; each is checked as the note on its own sentence says."
text = "MUST uphold the filesystem and policy obligations of Sections through that no document validator can observe. lists them explicitly as what a green fixture run does not prove, and they are obligations of the class regardless — write-side path discipline, ingest by copy, read-side discipline, and single-writer/single-drainer chief among them."
```

**Header comment.** In the comment at the top, change
"101 remain after the -01 revision moved the Peer Directory's 12 to the
companion, classified)" to "101 remain after the -01 revision moved the Peer
Directory's 12 to the companion, classified; 78 after the -01 rewrite of
Volume Layout gave each sentence it reworded its real class)".

### 4.9 `IMPLEMENTING.md`

Replace the line "Nothing here yet." in each section below with the text
given. Keep the headings, the intro lines and the other Serves lines as
they are. The section numbers are fixed and the ledger cites them. Use no
uppercase BCP 14 keyword anywhere (MUST, SHOULD, SHALL, REQUIRED,
RECOMMENDED, MAY, OPTIONAL, or NOT used as one). Do not quote the draft's
keyworded sentences. Sections 6.1 to 6.3, 8, 9.2, 9.3, 10.1 and 10.2 keep
"Nothing here yet."

In **3.1**, also replace the Serves line
`*Serves:* core draft, "Volume Layout", "Obligations": "Runtime-private Staging
lives outside the mounted Volume".` with:

```markdown
*Serves:* core draft, "Terminology": "Staging"; "Volume Layout",
"Obligations": "Ingest by copy".
```

**2.1 Writing into a Namespace**

````markdown
The draft requires that every write, rename, directory creation or archive
move a Runtime makes in a Namespace reaches the object the Runtime resolved
from the Namespace root, following no symbolic link at any path component at
the moment of the act, and that a file the Runtime creates is new. On a POSIX
system, one way to meet this has three parts. Each closes a gap the other two
leave open, so all three are needed together.

1. **Pin the parent chain.** Open the Namespace root once, and reach every
   directory below it with `openat` from that descriptor. Perform the act
   itself with `openat`, `mkdirat` or `renameat` relative to the pinned parent
   descriptor, never with a path string. A check on a path followed by an act
   on the same path is a race: the Agent can replace a parent directory with a
   symbolic link in between. A no-follow flag on the last component does not
   protect the parents, and `rename` and `mkdir` have no no-follow flag at
   all.
2. **Refuse links while building the chain.** Open each directory component
   with `O_NOFOLLOW|O_DIRECTORY` as it is added to the chain. Otherwise the
   Runtime can acquire its "pinned" descriptor by following a link the Agent
   planted before the first open, or before a re-open after a restart, and
   every write built on that descriptor goes where the Agent chose.
3. **Do not follow the final component.** Open the final name with
   `O_NOFOLLOW` and treat `ELOOP` as a failure. Create a new file, such as a
   `.tmp` sibling or a Sidecar blob, with `O_WRONLY|O_CREAT|O_EXCL` (never
   `O_TRUNC` in place of `O_EXCL`), and treat `EEXIST` as a failure. Every
   name the Runtime writes is one the Agent can predict or observe:
   `results/<id>.json`, the `.tmp` sibling of `processed/req-<id>.json`,
   `inbound/notices/notice-<id>.json`, `inbound/messages/notice-<id>.json`
   and `audit/log.jsonl`. A link planted at such a name would otherwise
   receive the Runtime's write with the Runtime's privileges, even through a
   correctly pinned parent.

This applies to every write the Runtime makes in a Namespace, not only to
the consumption of a request. On Linux, `openat2` with
`RESOLVE_BENEATH|RESOLVE_NO_SYMLINKS` performs the walk of parts 1 and 2 in
one call; the act itself still takes place relative to a parent descriptor
opened that way.
````

**2.2 Appending to the audit log**

````markdown
`audit/log.jsonl` already exists when the Runtime appends to it, so
`O_EXCL` cannot apply. The draft requires instead that the Runtime writes
only to a regular file and does not block on a special file found there,
and asks it to refuse a file with more than one link. One way: open the file
relative to its pinned parent (section 2.1) with
`O_WRONLY|O_APPEND|O_NOFOLLOW|O_NONBLOCK`, then call `fstat` on the
descriptor (not `stat` on the path beforehand), and check `S_ISREG` and that
`st_nlink` is 1.

The non-blocking flag matters. `O_NOFOLLOW` does not apply to a FIFO,
because a FIFO is not a symbolic link, and opening a FIFO for writing blocks
until a reader appears. Without `O_NONBLOCK` the `fstat` is never reached,
and an Agent that plants a FIFO at that name stalls the drain. With it, the
open fails with `ENXIO` when the FIFO has no reader, and the `fstat` check
refuses it when it has one.

A directory that does not exist yet is created with `mkdirat` relative to a
parent pinned as in section 2.1.
````

**2.3 Reading what the Agent can influence**

````markdown
For every path the Agent can influence, the draft requires that the Runtime
follows no symbolic link, does not block on a special file, and reads only a
regular file, judged on the object it opened; it asks the Runtime to refuse
a file with more than one link. One way: reach the file's directory as in
section 2.1, open the file with `O_RDONLY|O_NOFOLLOW|O_NONBLOCK`, then call
`fstat` on the descriptor and refuse anything that is not `S_ISREG`, or
whose `st_nlink` is greater than 1. A `stat` of the path before the open is
a race and says nothing about what was opened. Read only through the
descriptor, within the caps of section 2.4.
````

**2.4 Size and count caps**

````markdown
Read at most the cap plus one byte from each file, and treat reading the
extra byte as exceeding the cap. Do not rely on the size `fstat` reports,
which the Agent can change by writing while the Runtime reads. Count a
request's Sidecar ordinals against the per-request cap before copying any of
them. An attachment over the size cap is reported with the `too_large`
outcome of the Result.
````

**3.1 Where Staging lives**

````markdown
Staging is storage that only the Runtime can reach: outside the mounted
Volume and outside every Agent's mount, for example under the Runtime's own
state directory. A directory inside the Volume, even one the Runtime
believes the Agent cannot see, puts the copy back within the Agent's reach.
````

**3.2 Taking the private copy**

````markdown
Open each Agent-authored file as in section 2.3, and copy its bytes through
that descriptor into a new file in Staging, computing the size and the
SHA-256 digest as the bytes go past. From then on, use only the copy:
validation, recipient policy, the size and digest checks, and composition
all read it, and the Runtime does not go back to the Agent's file after a
decision that depends on its content.

Moving or hard-linking the Agent's file is not a substitute for a copy. The
Agent can still write to the same bytes through a descriptor it kept open or
through another link it made beforehand (core draft, "Why a filesystem
namespace").
````

**3.3 Verifying a published request**

````markdown
Sidecars are written before `req-<id>.json`, and the JSON file's appearance
is the publish signal, so every Sidecar a request describes is complete
when the Runtime sees the request. On the staged copies, check that each
ordinal from 0 to n-1 exists, and that its size and SHA-256 digest equal the
Descriptor's `size_bytes` and `sha256`. A request that fails either check is
malformed. Because the Runtime acts only on its copy, it never has to notice
that the Agent changed a file after publication, though the draft lets it
treat such a request as malformed.
````

**4. Single-instance operation**

````markdown
The draft requires that a Namespace has one Connector instance writing
`outbound/` and one Runtime instance draining it. Nothing in the protocol
provides that exclusion: the `.tmp`-then-rename publish, the commit sentinel
and a `req_id` derived from the directory contents all assume it. Without
it, two drains can send one request twice, and two writers can choose the
same `req_id` and overwrite each other's published request.

One way to keep to a single instance is an exclusive lock held for the life
of the process, such as `flock(fd, LOCK_EX|LOCK_NB)` on a lock file named
for the Namespace, in storage the instance controls (for a Runtime, outside
the Volume). A second instance then fails to start instead of running
alongside the first.
````

**5.1 Choosing the next req_id**

````markdown
A Connector that derives the next `req_id` from the identifiers present in
`outbound/`, `outbound/processed/` and `outbound/results/` loses part of
that history when it deletes from `processed/` or `results/`, and could then
reuse an identifier, which the draft forbids. A Connector that deletes there
keeps its own durable record of the highest `req_id` it has used, such as a
counter in its own storage, and takes the next identifier from that record.
````

**5.2 Minting notice_id when a tree has several writers**

````markdown
Where more than one writer places documents in one tree, the draft requires
that each mints so that a collision between writers is negligible. Two ways
to do that:

- give every identifier at least 128 bits of randomness, spelled in the
  `notice_id` character set, for example as 32 hexadecimal digits; or
- give each writer a prefix no other writer uses, such as `w1.`, followed by
  an identifier unique within that writer.

The companion draft's peer-origin profile requires one of these two for the
peer tree (companion draft, "The Peer Tree").
````

**7. Operational failure**

````markdown
Every artifact is published by writing a `.tmp` sibling in the same
directory and renaming it into place (`renameat`, or `os.replace` in
Python), so a reader sees either no file or the complete one. A writer that
stops partway leaves a `.tmp` entry behind. Readers ignore `*.tmp` entries,
and the writer that left one can remove it when it next starts.

Nothing else here yet: full disks, exhausted quotas and a Runtime that stops
partway through a drain are not covered so far.
````

**9.1 Recording which Notices were relayed**

````markdown
A Connector can keep its record of which Notices it has relayed in its own
storage outside the Volume, or under a name of its own in `outbound/` that
does not begin with `req-`. It keeps no such record under `inbound/`, so
the same Connector works when `inbound/` is read-only (section 9.2).
````

Step 08 adds the derivation formula to 5.1, after this paragraph. Step 09
fills 9.2 and 10.

### 4.10 Counts in repository documents

- `CLAUDE.md`, "Two workflows ...": "marked `baseline = true` and
  unclassified; 101 remain." becomes "... 78 remain."
- `CLAUDE.md`, "Known-wrong, unfixed": "has a 101-sentence unclassified
  baseline" becomes "has a 78-sentence unclassified baseline".
- `WORKFLOWS.md`, "The checks, and what each proves": "101 of the 137 now
  in the core's scope" becomes "78 of the 129 now in the core's scope".
- `draft/README.md`, the coverage paragraph: "101 of the 137 now in the
  core's scope" becomes "78 of the 129 now in the core's scope".
- `draft/coverage.toml` header: see 4.8.

### 4.11 `revision/ledger.md`

Append the 42 rows of section 5 to the table, after the last existing row,
unchanged. In two rows (07-11 and 07-14) a pipe inside backticks is written
`\|`, so that the Markdown table keeps its columns.

### 4.12 Keyword-free text cut from `sec-4`, and where it still is

| Cut | Still stated in |
|---|---|
| "mounts each Agent's Namespace into that Agent's sandbox" (`sec-4` intro) | `sec-3-3`, first sentence |
| "There is exactly one inbound Sidecar directory ... No second, message-specific Sidecar directory exists." | Implied, not stated. The figure shows one inbound Sidecar directory. The tree rules say `content_ref` resolves only within the `notices/` directory of the tree. `sec-7-2` publishes bytes only at `inbound/notices/<notice-id>.attachments/<index>`. See 8.5 |
| "Isolation is structural. A Connector scoped to ..." | `sec-3-3`, second consequence |
| "(`os.replace` or the equivalent)" | `IMPLEMENTING.md` 7 |
| "At any moment a Namespace has exactly one Connector instance writing ... one Runtime instance draining it. Every concurrency-sensitive rule ... no mutual exclusion of its own." | the two MUST NOTs (07-7); `sec-11-4`; `IMPLEMENTING.md` 4 |
| The justifications of legs (a), (b) and (c), the FIFO paragraph, and "This discipline governs every Runtime-side write ..." | `sec-11-2` (threats); `IMPLEMENTING.md` 2.1, 2.2; "Every write ... a Runtime makes into or within a Namespace" (07-9) |
| "The `too_large` value ... presumes that cap: enforcing one is an obligation, not an option." | "It MUST enforce ..." (07-15); `sec-11-2`, last paragraph |
| "Runtime-private Staging lives outside the mounted Volume" | Terminology, "Staging" |
| "Verify-then-use against a live Agent-writable path is a race, not a check." and the paragraph "This obligation is what makes ..." (apart from its MAY) | `sec-3-3`, third consequence; `sec-3-1`, last paragraph; `sec-11-3` |
| "The provider identifier is external ... let a sender influence where the Runtime writes." "Inbound bytes are published only at ..." | `sec-11-1`, second paragraph; `sec-7-2` |
| "... since file permission bits do not bind a same-uid Agent ..." | `sec-11-12`, first paragraph |
| "Such state lives in the Connector's own storage ..." "Either way, the Runtime neither reads nor relies on it." | `IMPLEMENTING.md` 9.1; "outside this protocol" (kept) |
| `ext`: "one directory per <name>", "Because it is also a path segment ...", "so that it names the same directory on case-sensitive and case-insensitive filesystems", "it lies outside the req- prefix the Runtime scans", "written by the receiving Agent's own uid and therefore forgeable by construction", "an inbound tree is a Runtime assertion about origin ..." | `sec-11-15` (forgeable; why no inbound space). The case-insensitivity reason is dropped as rationale; the character rule stays |
| Table: "It is permissive: ...", "the JSON file's presence is the commit signal", "the Runtime's own record lives outside this protocol", "A Connector already tolerates the disappearance ...", "(an outcome it has read, for example)", "A Connector-owned side channel", "It is not read back as authorisation, so deleting or replacing it carries no state." | the column heading "May be deleted by"; "Commit sentinel"; `sec-11-13`; `sec-7-3` ("Enforcement by absence"); `sec-4-1` ("Outbound extension space"); the companion's "The Peer Directory" |

## 5. Proposed ledger

Rows to append to `revision/ledger.md`. Hashes are `normative.sentence_id`.
The new ids are from the trial run of the text in section 4.

| Id | Section (anchor) | -00 sentence (start) | Outcome | New text, or where the property is stated | Mechanism now lives |
|---|---|---|---|---|---|
| 07-1 | `sec-4` | "Within that Namespace, write access may be narrower still: the inbound/ subtree is Runtime-owned and MAY be mounted read-only." (`085f5ab1ac02`) | keep | "The inbound/ subtree is Runtime-owned and MAY be mounted read-only." (`f37e4469507b`) | — |
| 07-2 | `sec-4-1` | "A Runtime MUST reject a Submit Request whose agent_id, when present, does not match …" (`1984d7dfd72d`) | keep | Unchanged | — |
| 07-3 | `sec-4-1` | "A Runtime MUST know the <agent-id> of every Namespace it serves …" (`fb781db6c125`) | keep | Unchanged | — |
| 07-4 | `sec-4-1` | "A Runtime that cannot name the Namespace in which it found a Submit Request MUST reject that request rather than accept its agent_id unchecked." (`ace0041a313e`) | keep | "… MUST reject that request." (`1938971e5823`); the dropped clause restated the consequence | — |
| 07-5 | `sec-4-1` | "Readers MUST ignore *.tmp entries." (`fdb6c6a09de8`) | keep | Unchanged (the preceding "os.replace or the equivalent" left the draft) | `IMPLEMENTING.md` section 7 (the rename call) |
| 07-6 | `sec-4-1` | "Each side MUST ensure single-instance operation over a Namespace by a mechanism outside this protocol, such as an OS-level lock …" (`d7abb5420b0f`) | demote | Property still stated in `sec-4-1` by row 07-7 ("A Runtime MUST NOT run two concurrent drains … a Connector MUST NOT run two concurrent writers …"); the consequence of violation in `sec-11-4` | `IMPLEMENTING.md` section 4 |
| 07-7 | `sec-4-1` | "A Runtime MUST NOT run two concurrent drains of one Namespace, and a Connector MUST NOT run two concurrent writers into one." (`147b9121c88b`) | keep | Unchanged | — |
| 07-8 | `sec-4-1` | "An identifier taken from a file's contents — a req_id member in a request body, for instance — MUST NOT determine a write path." (`14862fff42dc`) | keep | Example dropped (it is in `sec-11-1`): "An identifier taken from a file's contents MUST NOT determine a write path." (`42b1da6c7f8b`) | — |
| 07-9 | `sec-4-1` | "Every write, rename, directory creation, or archive move into or within a Namespace MUST satisfy all three of the following conjunctively." (`7c543ab207dd`) | restate | "Every write, rename, directory creation, or archive move a Runtime makes into or within a Namespace MUST reach the object the Runtime resolved from the Namespace root, following no symbolic link at any path component at the moment of the act ()." (`d5a8c7264ed6`) and "A file the Runtime creates, including each .tmp sibling and each Sidecar blob, MUST be new: if anything already exists at that name, the write MUST fail." (`0018b627d66d`); threat in `sec-11-2` | `IMPLEMENTING.md` section 2.1 |
| 07-10 | `sec-4-1` | "(a) … resolves its full parent chain through pinned directory descriptors … openat, mkdirat, renameat … MUST NOT re-resolve a path string for the act itself." (`502af2f588f3`) | restate | `d5a8c7264ed6` ("… at the moment of the act") | `IMPLEMENTING.md` section 2.1, part 1 |
| 07-11 | `sec-4-1` | "(b) Each directory component … MUST itself have been opened with O_NOFOLLOW\|O_DIRECTORY …" (`37a939cdf8d5`) | restate | `d5a8c7264ed6` ("resolved from the Namespace root, following no symbolic link at any path component") | `IMPLEMENTING.md` section 2.1, part 2 |
| 07-12 | `sec-4-1` | "(c) The final path component MUST NOT be followed … O_NOFOLLOW … ELOOP …" (`7dc23866d0ba`) | restate | `d5a8c7264ed6` | `IMPLEMENTING.md` section 2.1, part 3 |
| 07-13 | `sec-4-1` | "A newly created file … MUST additionally be created with O_EXCL … failing closed on EEXIST." (`54842e29e635`) | restate | `0018b627d66d` ("MUST be new: if anything already exists at that name, the write MUST fail") | `IMPLEMENTING.md` section 2.1, part 3 |
| 07-14 | `sec-4-1` | "It MUST instead open with O_NOFOLLOW\|O_APPEND\|O_NONBLOCK … MUST verify through the resulting descriptor (fstat …) … SHOULD refuse a target whose link count exceeds 1." (`6e819deb910e`) | restate | "Where the Runtime appends to an existing file, as it does to audit/log.jsonl, it MUST write only to a regular file and MUST NOT block on a special file found there, and it SHOULD refuse a file with more than one link." (`50f752e8e17d`); the FIFO threat stays in `sec-11-2` | `IMPLEMENTING.md` section 2.2 |
| 07-15 | `sec-4-1` | "When the Runtime opens any path the Agent can influence … per-component O_NOFOLLOW … non-blocking open … fstat and an S_ISREG test … SHOULD refuse … link count … MUST enforce … size cap … count cap." (`675e4a50d944`) | restate | "When a Runtime opens a path the Agent can influence — … — it MUST NOT follow a symbolic link at any path component, MUST NOT block on a special file, and MUST read only a regular file, judged on the object it opened; it SHOULD refuse a file with more than one link." (`077ebce8565b`) and "It MUST enforce a deployment-configured per-file size cap and per-request Sidecar count cap." (`32ca35df3273`) | `IMPLEMENTING.md` sections 2.3 and 2.4 |
| 07-16 | `sec-4-1` | "A Connector's one Agent-influenceable read path … MUST be built only from a pattern-validated notice_id (the schemas pin the pattern) and MUST confine resolution …" (`78b1f9c5e8b2`) | keep | Parenthetical dropped (`58edea7d6b02`) | — |
| 07-17 | `sec-4-1` | "Nothing else names a blob; a Descriptor's filename is display-only, and MUST NOT be used as a path." (`c98c3752a593`) | keep | "A Descriptor's filename is display-only, and MUST NOT be used as a path." (`eb94bdc7c48a`); the preceding sentence already makes the index the sole binding authority | — |
| 07-18 | `sec-4-1` | "The Runtime MUST verify that every referenced ordinal exists and MUST re-verify size and digest before acting on the request, against the snapshot …" (`3567af1c1446`) | keep | "Before acting on a request, the Runtime MUST verify on its private copy (below) that every referenced ordinal exists with the declared size and digest." (`6f9d4cb49341`) | `IMPLEMENTING.md` section 3.3 (how) |
| 07-19 | `sec-4-1` | "A Runtime MUST NOT name one after the provider message.id." (`68a271ece93f`) | keep | Merged with 07-20: "A Runtime MUST key each inbound Sidecar directory and each inbound/messages/notice-<id>.json on the notice identifier it minted, and MUST NOT key either on the provider message.id, which is external and not character-set-safe ()." (`32ae506740e3`); the reason in full is in `sec-11-1` | — |
| 07-20 | `sec-4-1` | "The same rule extends to the body artifact: inbound/messages/notice-<id>.json MUST be keyed on the notice identifier …" (`7de705eab8d3`) | keep | `32ae506740e3` (row 07-19) | — |
| 07-21 | `sec-4-1` | "Before validating, evaluating policy on, or composing from any Agent-authored artifact … MUST copy the bytes into Runtime-private Staging and MUST act only on that private copy." (`24f7a56c4dfb`) | keep | Merged with 07-22: "… the Runtime MUST copy the bytes into Staging and MUST perform every check, including size and sha256 verification, and all composition on that copy alone." (`1c5d3ff871c9`); "Staging" is defined in Terminology as Runtime-private | `IMPLEMENTING.md` sections 3.1 and 3.2 (how) |
| 07-22 | `sec-4-1` | "All checks — schema validation, recipient policy, size and sha256 verification — and all message composition MUST run over that snapshot, and the Runtime MUST NOT re-read any Agent-writable path after a decision …" (`26e19e7fc058`) | restate | `1c5d3ff871c9`: every check and all composition on the copy alone; "MUST NOT re-read" was the mechanism of that property | `IMPLEMENTING.md` section 3.2 |
| 07-23 | `sec-4-1` | "This obligation is what makes the Connector's "MUST NOT delete or rewrite …" a pure well-formedness rule: a Runtime MAY treat an observed post-publish change as malformed …" (`a180a0381222`) | keep | The permission moves to the `sec-4-2` table, pending-request row: "A Runtime MAY treat a request changed after publication as malformed." (`400f609245e8`). The argument stays in `sec-3-1` (last paragraph) and `sec-11-3` | — |
| 07-24 | `sec-4-1` | "The Runtime MUST NOT place non-clean bytes in an Agent's Namespace. content_ref is …" (`3f9ea9bb8815`) | keep | Unchanged | — |
| 07-25 | `sec-4-1` | "Every Runtime-owned inbound-class tree is an origin class … each MUST mint so that cross-writer collision is negligible — at least 128 bits of entropy …, or a writer-specific prefix — …" (`412fad9fa81f`) | restate | "… where a tree has more than one writer, each MUST mint so that a collision between writers is negligible, and a consumer keying state across trees MUST include the tree in that key …" (`f80abbe1823d`). The companion's `sec-peer-tree` keeps the formula for `peer/` | `IMPLEMENTING.md` section 5.2 |
| 07-26 | `sec-4-1` | "Write authority per tree is distinct and MUST be structurally enforced … a profile, such as the peer-origin profile of , MAY define others." (`19764099b262`) | keep | "… a profile, such as , MAY define others." (`d5c40828447a`) | — |
| 07-27 | `sec-4-1` | "A Runtime MAY expose it to the sandbox read-only — for instance as a read-only mount, which is the mechanism that actually makes a delivered Notice unforgeable …" (`553979be8d2e`) | demote | The permission is stated in `sec-4` (row 07-1: "MAY be mounted read-only") | Security Considerations, `sec-11-12` first paragraph (why a read-only mount, not permission bits) |
| 07-28 | `sec-4-1` | "A Connector MUST NOT require write access anywhere under inbound/ … inbound/notices/processed/ is OPTIONAL — a conventional archive location …" (`6e0e18a01716`) | keep | "… inbound/notices/processed/ is an OPTIONAL archive a Connector MAY use only where a deployment leaves inbound writable; nothing on either side may depend on it." (`bc8f8ab528a9`) | — |
| 07-29 | `sec-4-1` | "Such state lives in the Connector's own storage outside the Volume, or in Connector-owned paths under outbound/ … which MUST NOT use the req- prefix …" (`06df2092ab15`) | keep | "A Connector that keeps such state under outbound/ MUST NOT use a name beginning req-, which is reserved for Submit Requests and their Sidecars." (`6c9a85c4745f`) | `IMPLEMENTING.md` section 9.1 (where to keep it) |
| 07-30 | `sec-4-1` | "Outbound extension space. outbound/ext/<name>/ is a Connector-owned side channel, one directory per <name>, that a Runtime MAY read … MUST NOT change when …" (`21f090a09837`) | keep | Merged with 07-31 and 07-32 into `37c6951faa41` ("… a Runtime MAY read by out-of-band agreement. <name> is a stable Connector id: it MUST NOT change when the Connector's repository, package, or deployment is renamed or moved, and a Runtime that reads the directory MUST treat it as opaque …") | — |
| 07-31 | `sec-4-1` | "A Runtime that reads the directory MUST treat <name> as opaque …" (`acaa46cdf4f4`) | keep | `37c6951faa41` ("MUST treat it as opaque, never as a name to parse or to match against a repository or path") | — |
| 07-32 | `sec-4-1` | "Because it is also a path segment in an Agent-writable tree, <name> MUST be a single path segment of 1 to 64 characters …" (`9eda82711925`) | keep | `37c6951faa41` (same character rule; the case-insensitivity rationale dropped) | — |
| 07-33 | `sec-4-1` | "An outcome is a statement by the receiving side … a party MUST NOT treat an outcome as proof of delivery or of non-delivery …" (`9a63a8047234`) | keep | "A Connector's per-Notice outcome file there states what the receiving side did with a Notice; a party MUST NOT treat an outcome as proof …" (`7dc2767b2a51`); "forgeable by construction" stays in `sec-11-15` | — |
| 07-34 | `sec-4-2` | "The Connector MUST NOT delete or rewrite a published request; the JSON file's presence is the commit signal, and un-publishing is unspecified." (`99797338f56a`) | keep | "The Connector MUST NOT delete or rewrite a published request; un-publishing is unspecified." (`b098b6613d8a`); the publish signal is stated under "Commit sentinel" | — |
| 07-35 | `sec-4-2` | "Caveat: derives req_id from max(pending, processed, results) + 1, so a Connector that deletes here (or in results/) MUST preserve req_id monotonicity by other durable means, such as its own counter." (`8f118c15e3e5`) | restate | "A Connector that deletes here or in results/ MUST NOT thereby reuse a req_id ()." (`58fbe7b929f3`); monotonicity stays in `sec-5-1`. Editor: confirm non-reuse is the property (see plan 8.3) | `IMPLEMENTING.md` section 5.1 |
| 07-36 | `sec-4-2` | "Correspondingly, a Runtime MUST NOT rely on processed/ contents as durable state …" (`7557f2d40ac6`) | keep | "A Runtime MUST NOT rely on processed/ as durable state (for deduplication, say), since the Connector may delete there." (`c2282e23cebd`) | — |
| 07-37 | `sec-4-2` | "No signal in this protocol tells the Runtime that a Connector has read a verdict, so Runtime-side deletion SHOULD be age-based and generous …" (`37c57ea1f54e`) | keep | "Runtime-side deletion SHOULD be age-based and generous: nothing tells the Runtime that a Result has been read, and one deleted unread is a lost verdict." (`2ddec27c764a`) | — |
| 07-38 | `sec-4-2` | "Where a deployment leaves inbound writable, the Connector MAY move or delete per the optional processed/ convention, but MUST NOT depend on the ability." (`151ad7e8ac0c`) | keep | Unchanged | — |
| 07-39 | `sec-4-2` | "Absent a seam-visible consumption signal (), retention MUST be conservative and age-based." (`e16428a415c0`) | keep | Unchanged | — |
| 07-40 | `sec-4-2` | "The Connector MUST NOT delete it." (`94004fdef5c0`) | keep | Unchanged | — |
| 07-41 | `sec-4-2` | "A Runtime MUST NOT delete the directory itself or anything else under it …" (`415bf304df07`) | keep | Unchanged | — |
| 07-42 | `sec-10-3` | "MUST uphold the filesystem and policy obligations of Sections through … write-side path discipline (the conjunctive parent-chain-pinning, no-follow-while-building, and non-following-final-component rule), …" (`810e7f6e77ee`) | restate | The parenthetical naming the demoted legs is removed: "… write-side path discipline, ingest by copy, read-side discipline, and single-writer/single-drainer chief among them." (`98b723a602db`). Otherwise unchanged; step 09 rewrites `sec-10-3` | `IMPLEMENTING.md` section 2.1 |

Totals: 29 `keep` (9 unchanged: 07-2, 07-3, 07-5, 07-7, 07-24, 07-38 to
07-41), 11 `restate` (07-9 to 07-15, 07-22, 07-25, 07-35, 07-42), 2
`demote` (07-6, 07-27), 0 `move`, 0 `add`. Every one of the 41 sentence ids
in `sec-4*`, and every id added or removed anywhere in the draft, appears in
a row.

Rows the editor should look at first, and why:

- **07-9 to 07-15 (restate).** The test is whether a second implementation
  needs the system call to interoperate or to be safe. It does not: it
  needs the Runtime never to be redirected, never to block, and never to
  overwrite. Those are the new sentences. Two points are open. "At the
  moment of the act" carries leg (a). "Resolved from the Namespace root,
  following no symbolic link at any path component" carries leg (b). If the
  editor thinks (b) needs saying outright, add "including when the Runtime
  first opens each directory" to `d5a8c7264ed6` (+9 words; re-measure A3).
- **07-6 (demote).** The single-instance MUSTs that interoperability needs
  are 07-7's two MUST NOTs. 07-6 added only "by a mechanism outside this
  protocol, such as an OS-level lock". Unsure only if the editor reads
  07-6 as covering more than concurrent drains and writers.
- **07-27 (demote).** The MAY is a duplicate of 07-1. Its argument is the
  threat in `sec-11-12`.
- **07-22 (restate).** "MUST NOT re-read any Agent-writable path after a
  decision" became "every check ... and all composition on that copy
  alone". A Runtime may still read the live file for something that
  decides nothing. The editor may prefer to keep the re-read ban: +17
  words.
- **07-25 (restate)** and **07-35 (restate)**: see 8.4 and 8.3.
- **07-37 (keep).** "Age-based" could be read as mechanism. With no read
  signal, age is the only basis a Runtime has, so the plan keeps it. The
  companion relies on the parallel 07-39 ("conservative and age-based").

## 6. Acceptance

| # | Criterion | Check |
|---|---|---|
| A1 (brief) | A ledger row for every normative sentence in the section | The script in section 7, step 6, prints `sec-4 ids at rev-01: 41, without a row: 0`, `removed without a row: 0` and `added without a row: 0` |
| A2 (brief) | For every `demote`, the protected property is stated in the draft and the mechanism is in `IMPLEMENTING.md` | 07-6: `sec-4-1` keeps "A Runtime MUST NOT run two concurrent drains" (`grep -c 'MUST NOT run two' draft/draft-amap.xml` is at least 1), and `IMPLEMENTING.md` section 4 has text. 07-27: `sec-4` keeps "MAY be mounted read-only", and the threat is in `sec-11-12` (Security Considerations, as DESIGN section 3 allows). Every `restate` row names a section of the guide, and each of those sections has text: `awk '/^### 2.1 /,/^### 2.2 /' IMPLEMENTING.md \| grep -c 'Nothing here yet'` is 0, and the same holds for 2.2, 2.3, 2.4, 3.1, 3.2, 3.3, 4, 5.1, 5.2, 7 and 9.1. `grep -c 'Nothing here yet' IMPLEMENTING.md` is 9 (8 sections and the sentence in section 1 that explains the phrase) |
| A3 (brief) | The section is at most half its -00 length | With `secwords` as in section 7, step 2 (it reads its file several times, so give it a file, not a pipe): the -00 rendering saved from `git show main:dist/draft-rapp-ammp-00.txt` gives 2982 and `secwords dist/draft-rapp-ammp-01.txt` gives at most 1491. Expected: 1474 |
| A4 | The gate passes with nothing loosened | `python3 fixtures/validate.py && make -C draft` exits 0, with the two fixture lines unchanged; `check_coverage (draft/draft-amap.xml): 129 normative sentences in scope: 8 fixture, 2 informative, 41 operational, 78 unclassified`; the companion's line unchanged (`160 ... 0 unclassified`); both `check_render: OK`, the companion's including "section numbers for the core match it" |
| A5 | No unclassified entry added | `git diff rev-01 -- draft/coverage.toml \| grep -c '^+class = "unclassified"'` is 0, and `git diff rev-01 -- draft/coverage.toml \| grep -c '^+baseline'` is 0 |
| A6 | `dist/` is generated | After `make -C draft`, `git status --short` is clean; `cmp draft/draft-amap.xml dist/draft-rapp-ammp-01.xml` succeeds; `make -C draft reproducible` reports identical for both drafts |
| A7 | The companion is untouched, and its citations still hold | `git diff rev-01 -- draft/peer dist/draft-rapp-ammp-peer-00.txt dist/draft-rapp-ammp-peer-00.xml` is empty; `grep -c '<section' draft/draft-amap.xml` is 68, as at `rev-01`; by reading, each companion citation in Finding 4 still finds its rule in `sec-4`, `sec-4-1` or `sec-4-2` |
| A8 | `IMPLEMENTING.md` stays non-normative and its citations resolve | `grep -nwE 'MUST\|SHOULD\|SHALL\|REQUIRED\|RECOMMENDED\|MAY\|OPTIONAL\|NOT' IMPLEMENTING.md` prints nothing; step 05's A5 script (section 7, step 8) prints `20 Serves lines, 32 names, 0 missing []`; `grep -E '^#{1,3} ' IMPLEMENTING.md` gives the same 28 headings as at `rev-01` (`diff <(git show rev-01:IMPLEMENTING.md \| grep -E '^#{1,3} ') <(grep -E '^#{1,3} ' IMPLEMENTING.md)` is empty) |
| A9 | The changes entry is there | `awk '/<section anchor="app-history"/,/<\/section>/' draft/draft-amap.xml \| grep -c 'Volume Layout states properties, not mechanism'` is 1 |
| A10 | Counts in documents follow the gate | `grep -n '101' CLAUDE.md WORKFLOWS.md draft/README.md` finds no line about the unclassified baseline; `grep -c '78 of the 129' WORKFLOWS.md draft/README.md` gives 1 for each file; `grep -c '78 remain\|78-sentence' CLAUDE.md` is 2; the header of `draft/coverage.toml` says "78 after the -01 rewrite of Volume Layout" |
| A11 | normdiff matches the ledger | `python3 draft/tools/normdiff.py rev-01` reports, for the core, 33 removed, 25 added, or the same changes paired as "changed" (its pairing is heuristic), all in `sec-4`, `sec-4-1`, `sec-4-2` and `sec-10-3`; for the companion, no change |
| A12 | No demoted mechanism remains in the protocol sections | `awk '/<section anchor="sec-4">/{p=1} /<section anchor="sec-11">/{p=0} p' draft/draft-amap.xml \| grep -c 'O_NOFOLLOW\|O_EXCL\|O_NONBLOCK\|openat\|fstat\|OS-level lock\|128 bits\|max(pending\|conjunctive'` is 1, and that line is the `req_id` formula in `sec-5-1` (step 08's). The same grep over `app-h` (`/<section anchor="app-h">/` to `/<section anchor="app-i">/`) without the `max(pending` term is 0 |
| A13 | Nothing in the draft cites `sec-4-1` for something it no longer says | By reading: every `xref` to `sec-4-1` outside Volume Layout (`grep -n 'target="sec-4-1"' draft/draft-amap.xml`) names a rule that the new `sec-4-1` states |
| A14 | Writing rules and posture | No reviewer named, no other product named, no host path (`check_render` passes); plain sentences. `git diff rev-01 -- IMPLEMENTING.md \| grep -nE '^\+.*(/home/\|Users/\|@gmail\.com)'` prints nothing |
| A15 | Scope | `git diff rev-01 --stat` lists only `draft/draft-amap.xml`, `dist/draft-rapp-ammp-01.xml`, `dist/draft-rapp-ammp-01.txt`, `draft/coverage.toml`, `IMPLEMENTING.md`, `CLAUDE.md`, `WORKFLOWS.md`, `draft/README.md`, `revision/ledger.md`, this plan, and the orchestrator's `revision/PLAN.md` and `revision/COUNT.jsonl` |
| A16 | Word count reported | `wc -w dist/draft-rapp-ammp-01.txt dist/draft-rapp-ammp-peer-00.txt` gives 24528 (was 25848) and 19171 |

## 7. Verification

```sh
cd <repository root>
git diff rev-01 --stat                                       # A15

# 1. the gate (A4, A6)
python3 fixtures/validate.py
make -C draft
make -C draft reproducible
git status --short                                           # clean
cmp draft/draft-amap.xml dist/draft-rapp-ammp-01.xml

# 2. section length (A3)
secwords() {
  T=$1
  a=$(grep -n '^4\.  Volume Layout' "$T" | cut -d: -f1)
  b=$(grep -n '^5\.  Outbound: Submit Request' "$T" | cut -d: -f1)
  awk -v a="$a" -v b="$b" 'NR>=a && NR<b' "$T" \
   | grep -v '^Rapp & Adams .*\[Page [0-9]*\]$' | grep -v '^Internet-Draft  ' \
   | grep -v '^ *+[=+-]*+ *$' | tr '|' ' ' | wc -w
}
git show main:dist/draft-rapp-ammp-00.txt > /tmp/ammp-00.txt   # or any scratch path
secwords /tmp/ammp-00.txt                                    # 2982
secwords dist/draft-rapp-ammp-01.txt                         # <= 1491 (expected 1474)
wc -w dist/draft-rapp-ammp-01.txt dist/draft-rapp-ammp-peer-00.txt   # 24528, 19171

# 3. normative diff (A11)
python3 draft/tools/normdiff.py rev-01

# 4. companion and structure (A7)
git diff rev-01 -- draft/peer dist/draft-rapp-ammp-peer-00.txt dist/draft-rapp-ammp-peer-00.xml
grep -c '<section' draft/draft-amap.xml; git show rev-01:draft/draft-amap.xml | grep -c '<section'

# 5. coverage (A5)
git diff rev-01 -- draft/coverage.toml | grep -c '^+class = "unclassified"'   # 0
git diff rev-01 -- draft/coverage.toml | grep -c '^+baseline'                 # 0

# 6. ledger completeness (A1)
python3 - <<'EOF'
import re, subprocess, sys
sys.path.insert(0, 'draft/tools')
import normative
old = subprocess.run(['git', 'show', 'rev-01:draft/draft-amap.xml'],
                     capture_output=True, text=True, check=True).stdout
new = open('draft/draft-amap.xml').read()
o = normative.extract(old); n = normative.extract(new)
oi = {normative.sentence_id(s) for a, s in o}
ni = {normative.sentence_id(s) for a, s in n}
rows = [l for l in open('revision/ledger.md') if l.startswith('| 07-')]
ids = set(re.findall(r'`([0-9a-f]{12})`', ''.join(rows)))
s4 = [normative.sentence_id(s) for a, s in o if a in ('sec-4', 'sec-4-1', 'sec-4-2')]
print('rows:', len(rows))
print('sec-4 ids at rev-01:', len(s4), ', without a row:', len([i for i in s4 if i not in ids]))
print('removed without a row:', sorted((oi - ni) - ids))
print('added without a row:', sorted((ni - oi) - ids))
EOF
# expected: rows: 42; 41 and 0; [] ; []

# 7. mechanism left in the protocol sections (A12)
awk '/<section anchor="sec-4">/{p=1} /<section anchor="sec-11">/{p=0} p' draft/draft-amap.xml \
  | grep -n 'O_NOFOLLOW\|O_EXCL\|O_NONBLOCK\|openat\|fstat\|OS-level lock\|128 bits\|max(pending\|conjunctive'
awk '/<section anchor="app-h">/{p=1} /<section anchor="app-i">/{p=0} p' draft/draft-amap.xml \
  | grep -c 'O_NOFOLLOW\|O_EXCL\|fstat\|OS-level lock\|conjunctive'      # 0

# 8. the guide (A2, A8)
grep -nwE 'MUST|SHOULD|SHALL|REQUIRED|RECOMMENDED|MAY|OPTIONAL|NOT' IMPLEMENTING.md   # nothing
grep -c 'Nothing here yet' IMPLEMENTING.md                                            # 9
diff <(git show rev-01:IMPLEMENTING.md | grep -E '^#{1,3} ') <(grep -E '^#{1,3} ' IMPLEMENTING.md)
python3 - <<'EOF'
import re, html
x = open('draft/draft-amap.xml').read()
t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x)))
g = open('IMPLEMENTING.md').read()
paras = [re.sub(r'\s+', ' ', p) for p in g.split('\n\n') if p.startswith('*Serves:*')]
names = sorted({n for p in paras for n in re.findall(r'"([^"]+)"', p)})
bad = [n for n in names if n not in t]
print(len(paras), 'Serves lines,', len(names), 'names,', len(bad), 'missing', bad)
EOF
# expected: 20 Serves lines, 32 names, 0 missing []

# 9. changes entry and counts (A9, A10)
awk '/<section anchor="app-history"/,/<\/section>/' draft/draft-amap.xml | grep -c 'Volume Layout states properties, not mechanism'
grep -n '101 \|101-\|137' CLAUDE.md WORKFLOWS.md draft/README.md draft/coverage.toml
grep -n '78 \|78-' CLAUDE.md WORKFLOWS.md draft/README.md draft/coverage.toml

# 10. read the rendering
sed -n '/^4\.  Volume Layout/,/^5\.  Outbound: Submit Request/p' dist/draft-rapp-ammp-01.txt
```

The verifier should also do these by reading:

- Check every `demote` and `restate` row against the question in DESIGN
  section 3: would an implementation built without the old sentence, and
  with the new one, fail to interoperate or be unsafe against the other
  side?
- Read the rendered `sec-4-1` against the companion's citations
  (Finding 4) and against `sec-11-2`, `sec-11-3`, `sec-11-4` and
  `sec-11-12`, and confirm none of them now contradicts it.

## 8. Deviations

### 8.1 Edits outside Volume Layout

The conventions say "Stay inside the step". The plan edits one normative
sentence in `sec-10-3` (07-42), and keyword-free sentences in `sec-11-2`,
`sec-11-12`, `sec-11-14` and `app-h`. Without these edits:

- the `sec-10-3` Runtime class would still name the three legs as
  obligations, which would undo the demotion;
- four other passages would cite `sec-4-1` for text it no longer has.

The edits change only those sentences. Steps 09 and 10 still own the full
rewrite of `sec-10`, `sec-11` and `app-h`. The other choice is to leave all
of them to step 09. `rev-01` would then hold a self-contradicting draft
until step 09 merges.

### 8.2 How length is measured

See Finding 2. The brief does not say whether the figure and the table
count. The plan counts both, which is the stricter reading. Without the
figure and the table, the prose alone falls from about 2300 to about 1000.

### 8.3 `req_id` after a Connector deletes (07-35)

In -00 the caveat says "MUST preserve `req_id` monotonicity by other durable
means, such as its own counter". It exists only because `sec-5-1`'s formula
reads the directories. The plan keeps the requirement the caveat protects,
which is no reuse (`sec-5-1`). The counter goes to `IMPLEMENTING.md` 5.1,
and monotonicity stays stated in `sec-5-1`. If the editor wants
monotonicity said here as well, the sentence becomes "A Connector that
deletes here or in `results/` MUST still keep `req_id` monotonic
(`sec-5-1`)." The outcome is the same, and so is the word count. Step 08
decides `sec-5-1`.

### 8.4 The minting formula leaves the core (07-25)

"At least 128 bits of entropy ... or a writer-specific prefix" is a way to
make collisions negligible. Only the negligibility matters to a consumer,
which is the "uniqueness" case in DESIGN section 3. The companion's "The
Peer Tree" still requires the formula for `peer/`. That is not a
contradiction: a profile may be stricter than the core. Step 10, or a later
companion revision, can decide whether the companion should point to the
core rule instead.

### 8.5 One keyword-free sentence becomes implicit

-00 says "There is exactly one inbound Sidecar directory ... No second,
message-specific Sidecar directory exists." The plan cuts it to fit the
length limit (it is 17 rendered words). The rule still follows from the
figure, the tree rule and `sec-7-2` (section 4.12). WORKFLOWS warns that
keyword-free normative content is invisible to the gates. If the editor
wants it stated, add this after the figure:

```xml
      <t><tt>inbound/notices/&lt;notice-id&gt;.attachments/</tt> is the only inbound
Sidecar directory, for a Deliver Notice and an Inbound Message alike.</t>
```

The section is then 1491 words, exactly at the limit. To make room, the
`sec-4-2` intro sentence ("This table names who may delete each artifact.",
8 words) can be cut.

### 8.6 No informative reference to `IMPLEMENTING.md` yet

D7 says the draft cites the guide informatively. The plan does not add a
`<reference>`, for two reasons:

- The guide reaches `main`, and a stable URL, only when the operator
  promotes `rev-01`.
- References are step 10's work (#30).

The changes entry names `IMPLEMENTING.md` in `<tt>`, next to the
repository link the appendix already gives. If the editor wants the
reference now, it is one `<reference anchor="AMMP-IMPL">` in the
informative references, plus one sentence at the top of `sec-4-1`:
"[AMMP-IMPL] describes ways to meet these obligations." The sentence costs
about 8 words against A3.

## 9. Out of scope

- `sec-5` to `sec-9`, including the `req_id` formula in `sec-5-1`, and the
  duplicate `agent_id` rule there (step 08).
- The rest of `sec-10`, `sec-11` and `app-h` (step 09), including:
  - the duplicate MAY in `sec-11-3`;
  - the MUSTs in `sec-11-13` that repeat 07-35 and 07-36;
  - the mechanism still described in `sec-11-2`'s bullets and its
    audit-log paragraph;
  - the `fixtures/validate.py` NOT-CHECKED docstring and CLAUDE.md's
    paraphrase of it.
- The companion's copy of the minting formula in "The Peer Tree" (8.4).
- `IMPLEMENTING.md` sections 6, 8, 9.2, 9.3 and 10. Their mechanism lives
  in sections other steps rewrite. 6.1 stays empty because 07-37 is `keep`.
- The site's "Filesystem obligations" list (`site/src/implementers.html`),
  which describes the posted -00.
- The informative reference to the guide (8.6), and consolidating the
  changes entries (step 10).
