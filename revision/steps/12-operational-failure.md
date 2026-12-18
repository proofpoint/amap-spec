# Step 12: Operational failure: restored filesystems, full disks, interrupted drains (#45) (plan)

The step can be planned as briefed. Nothing in it changes a decision in
`revision/DESIGN.md` section 2, and nothing in it changes the wire: no schema,
no fixture and no Volume path changes. It is an `operator` step, so the pull
request stops for the editor. Four judgment calls are put to the editor in
section 8, each with the answer this plan takes:

1. **Row 12-1 is `keep`** (the restore clause states the scope of the existing
   rule; it does not add one). The alternative is `add` (8.1).
2. **The Volume-exhaustion threat stays out of Security Considerations**, as
   the brief says. D7 puts threats in Security Considerations, so the editor
   may want one sentence there, with no keyword; this plan does not add it
   (8.2).
3. **No Deletion-rights row for `.tmp` entries or unpublished Sidecar
   directories**, as the brief says. Issue #45 proposed one. The guide says each
   writer removes its own (8.3).
4. **The guide suggests `queued_for_human` for a send the Runtime cannot
   confirm after a crash.** It is guide text and binds nothing, but it reads
   the outcome's meaning, so the editor sees it (8.4).

## 1. Outcome

When the step is done:

- Section "Outbound: Submit Request", "Field semantics and obligations"
  (`sec-5-1`) says that a `req_id` is never reused for the life of the
  Namespace's `outbound/` tree, **including after that tree is restored from
  an older copy**. It states the property and no mechanism. The sentence is
  re-keyed in `draft/coverage.toml` as `operational` and has ledger row 12-1.
- The core's changes entry "Two rules changed scope" says the same, with the
  reason, and the appendix stays at most 600 words (597 measured).
- `IMPLEMENTING.md` section 5.1 explains why `max(pending, processed,
  results) + 1` goes backwards after a restore, what a reused identifier
  breaks on each side, and ways to avoid it on the Connector side, on the
  operator side and on the Runtime side.
- `IMPLEMENTING.md` section 7 covers, in four new subsections:
  7.1 atomic publication and stale `.tmp` entries (who removes them, and
  when); 7.2 a full disk or an exhausted quota, for each class; 7.3
  per-Namespace quotas; 7.4 a Runtime that stops partway through a drain
  (at most once, at least once, and how to avoid a duplicate send). It no
  longer says "Nothing else here yet".
- Nothing else in either draft changes. The gate passes.

## 2. Findings

What I checked, and how. All of it is on the branch
`step-12-operational-failure` at "PLAN: Stage 2, steps 12 to 15 (#67)", which
is `rev-01` plus the Stage 2 briefs (`git diff rev-01 --stat` is empty).

1. **The gate is green at the base.** `python3 fixtures/validate.py`: "121
   fixtures checked, 0 unexpected", then "114 signed peer cases and 10 MIME
   cases checked, RFC 8032 vectors ok, 0 unexpected". `make -C draft`: green;
   `check_coverage (draft/draft-amap.xml): 91 normative sentences in scope: 24
   fixture, 3 informative, 58 operational, 6 unclassified`; companion: `159 …
   63 fixture, 6 informative, 90 operational, 0 unclassified`.
   `python3 site/build_site.py --check`: "site: 15 pages, docs/ matches site/".
   The site does not use `IMPLEMENTING.md` or `dist/` (grep of
   `site/build_site.py`), so it is unaffected.

2. **Issue #45** (`gh issue view 45 --json title,body,comments`; the plain
   `--comments` form printed nothing). Title "Operational Considerations: disk
   full, stale .tmp files, restored filesystems, crash mid-drain". Four gaps:
   ENOSPC and quotas; stale `.tmp` cleanup ("no party owns removing `.tmp`
   siblings … and the Deletion rights table has no row for them"); restored
   filesystems (the `req_id` formula rewinds, "collide with provider-side
   idempotency deduplication"); crash mid-drain. It proposed a draft section
   "Operational Considerations" and a Deletion-rights row. No comments. The
   brief (operator) narrows that: one draft sentence, the rest in the guide,
   and no Deletion-rights row. This plan follows the brief.

3. **The sentence today.** `draft/draft-amap.xml`, `<section
   anchor="sec-5-1">`, second `<li>`:
   `req_id MUST NOT be reused for the life of the Namespace's outbound/ tree.`
   (`cb720990a0c6`, `draft/coverage.toml` line 461, `operational`). It was
   restated in step 08 (ledger 08-4). The only other `req_id` rule is in the
   Deletion-rights table (`sec-4-2`, `58fbe7b929f3`: "A Connector that deletes
   here or in results/ MUST NOT thereby reuse a req_id"), which this step does
   not touch. `sec-11-13` keeps a keyword-free pointer ("the non-reuse of
   req_id survives deletion"); it stays as it is (section 9).

4. **The new sentence's id.** I applied the change of section 4.1 to a copy of
   the draft in a scratch directory and ran `normative.extract` and
   `normative.sentence_id` from `draft/tools/normative.py` on it. The result:
   `sec-5-1 82169b416424 req_id MUST NOT be reused for the life of the
   Namespace's outbound/ tree, including after that tree is restored from an
   older copy.` No other normative sentence changed. If the implementer's
   wording differs from section 4.1 by so much as a character, the id differs;
   take the id from `python3 draft/tools/check_coverage.py
   draft/draft-amap.xml --emit`, never by hand.

5. **The precedent.** The companion, `<section anchor="sec-peer-replay">` ("The
   Replay Store, Windows and Recovery"), "Recovery": "The store and H MUST
   survive a restart. If the receiver loses the store, or cannot show that a
   restored store is complete, it MUST restore this barrier …". The core
   sentence follows the same idea (a restore does not reset what was already
   used) without the companion's mechanism.

6. **Why the restore clause passes the interop test.** The Connector chooses
   the `req_id`; the Runtime keys the Result path (`outbound/results/<id>.json`)
   on it and, in any sensible implementation, its own record of what it sent.
   If an identifier is reused after a restore, the new request's Result lands
   on the old one's path, and a Runtime that recognizes a request it has
   already handled (the only way it can avoid resending a restored pending
   request) takes the new request for the old one. A second, independent
   Connector has to know that a restore does not end the tree's "life", or the
   Runtime's defence against duplicate sends breaks. That is the other side of
   the boundary depending on it, so it is draft text, as the brief says.

7. **Why the rest is guidance, checked against the test.**
   - *Full disk:* a write that fails leaves a `.tmp` that readers ignore
     (`sec-4-1`, "All writes are atomic"), so nothing partial is published
     whatever the cause. How each side reports the failure is local.
   - *Quotas:* an Agent that fills its own Namespace harms itself; filling a
     shared filesystem is a deployment matter. No document crosses the
     boundary.
   - *Stale `.tmp`:* if either party removed the other's `.tmp`, the other's
     rename fails and it retries; nothing unsafe happens, and a hostile Agent
     can delete in `outbound/` anyway. Readers already ignore `*.tmp`. So no
     Deletion-rights row is needed for interoperability, which agrees with the
     brief (8.3).
   - *Crash mid-drain:* the draft already fixes what the Agent sees ("exactly
     one Result per Submit Request it consumes", `sec-6-1`; `accepted` only
     once the provider accepted). Whether the Runtime resends is between the
     Runtime and the provider.

8. **The draft's rules the guide text must not contradict.** Read in the
   draft and quoted in the guide text below where they apply:
   - `sec-4-1` "All writes are atomic", "Single writer, single drainer",
     "Commit sentinel" ("the JSON file's presence is the only publish
     signal").
   - `sec-4-2` Deletion rights: the pending-request row lets only the Runtime
     delete, and says "The Connector MUST NOT delete or rewrite a published
     request". It says nothing about unpublished entries. The `processed/` row:
     "A Runtime MUST NOT rely on processed/ as durable state".
   - `sec-6-1`: exactly one Result per consumed request; "A request the
     Runtime never consumes gets no Result, and no signal in this protocol
     distinguishes 'not yet' from 'never'"; `accepted` "means the provider
     accepted the message for relay, nothing more"; the `reason_code`
     vocabulary is open.
   - Non-goals (`sec-non-goals`): "No backup coordination" and "No dependence
     on file timestamps. No rule in this document depends on a file's
     creation, access or modification time." The guide's `.tmp` cleanup needs
     no age, so it fits; the restore guidance addresses identifiers, not
     coordinating a backup, so it fits too.
   - `sec-11-13`: "The Runtime's record of what it sent belongs outside this
     protocol." Section 7.4 of the guide puts that record outside the Volume.
   - The draft does not fix the order in which a Runtime writes an inbound
     message's Sidecars, body spool and Notice (`sec-7`, `sec-7-3`: grep for
     "before" finds no such rule). The guide proposes an order as "one way";
     it does not claim the draft requires it.
   - The `req_id` schema pattern is `^[A-Za-z0-9_][A-Za-z0-9_.-]*(?!\n)$`
     (`schemas/submit-request.schema.json`), so 32 hexadecimal digits and a
     prefixed counter such as `k7f3a9c2.00000001` are both valid, and the
     draft does not require identifiers to increase (step 08).
   - The Result `outcome` enum is `accepted`, `queued_for_human`, `rejected`
     (`schemas/result.schema.json`).

9. **The length budgets.** Measured at the base: `wc -w
   dist/draft-rapp-ammp-01.txt` is 18,747 (limit 24,000); the changes appendix,
   by the awk command of section 7, is 584 (limit 600). I rendered the scratch
   copy carrying both edits of section 4 with `xml2rfc --v3 --no-network
   --text`: core 18,770 words, appendix **597**. Two longer wordings of the
   appendix edit rendered at 594 (no reason given) and 599; section 4.2's
   wording is the one at 597, and it gives the reason.

10. **`IMPLEMENTING.md` rules.** CLAUDE.md: section numbers are fixed so ledger
    rows can cite them, a new section goes at the end, and the guide carries
    no uppercase BCP 14 keyword. Adding subsections inside an existing section
    changes no existing number. Step 09 did the same when it added 10.2.
    Ledger row 07-5 cites "`IMPLEMENTING.md` section 7 (the rename call)"; the
    rename call stays inside section 7 (in 7.1), so the citation holds.
    `grep -nE '\b(MUST|SHOULD|SHALL|REQUIRED|RECOMMENDED|MAY|OPTIONAL)\b'
    IMPLEMENTING.md` is empty at the base. No tool checks this; the verifier
    runs that grep.
    `CONFORMANCE.md`, `README.md` and `draft/README.md` mention
    `IMPLEMENTING.md` but none of its sections or its "Nothing here yet"
    markers, so none needs a change.

11. **Dead ends to avoid.**
    - Do not change the `submit-request` schema's `req_id` description to
      mention restores. It says "never reused for the life of the Namespace's
      outbound/ tree", which is consistent with the new sentence. Changing it
      changes a synced block and a schema, which Stage 2 allows only for
      descriptions, and the brief does not ask for it.
    - Do not edit past ledger rows (08-4, 09-38) that cite `cb720990a0c6`; they
      are history. Row 12-1 records the change.
    - Do not add a row to the Deletion-rights table, or a keyword anywhere
      outside the one `sec-5-1` sentence.
    - Do not touch `sec-11-13`. Its pointer is about deletion and is still
      true; adding "and restore" there would state the idea twice.

## 3. Files

| File | Change |
|---|---|
| `draft/draft-amap.xml` | The `req_id` sentence in `sec-5-1` (4.1); the changes entry "Two rules changed scope" in `app-history` (4.2). |
| `draft/coverage.toml` | The `cb720990a0c6` entry becomes `82169b416424`, same class, note updated (4.3). |
| `dist/draft-rapp-ammp-01.xml`, `dist/draft-rapp-ammp-01.txt` | Regenerated by `make -C draft`, never edited. |
| `IMPLEMENTING.md` | Section 5.1 gains the restore guidance (4.4); section 7 is rewritten with subsections 7.1 to 7.4 (4.5). |
| `revision/ledger.md` | Row 12-1 appended (section 5). |

Nothing else: not the companion, `schemas/`, `fixtures/`, `docs/`, `site/`,
`CLAUDE.md`, `README.md`, `CONFORMANCE.md`, `WORKFLOWS.md` or
`draft/README.md`. `revision/COUNT.jsonl` is the orchestrator's.

## 4. Text changes

### 4.1 Core, `<section anchor="sec-5-1">`: the `req_id` sentence

Replace

```xml
            <t><strong><tt>req_id</tt></strong> MUST NOT be reused for the life of the
Namespace's <tt>outbound/</tt> tree.</t>
```

with

```xml
            <t><strong><tt>req_id</tt></strong> MUST NOT be reused for the life of the
Namespace's <tt>outbound/</tt> tree, including after that tree is
restored from an older copy.</t>
```

Nothing else in the section changes. The sentence names who is bound no more
than before (the Connector chooses the identifier; see finding 6), and no
mechanism: no counter, no high-water mark, no reference to the guide.

### 4.2 Core, `<section anchor="app-history" removeInRFC="true">`: the changes entry

In the entry beginning `<strong>Two rules changed scope.</strong>`, replace

```xml
reused for the life of a Namespace's <tt>outbound/</tt> tree. It need not be
```

with

```xml
reused for the life of a Namespace's <tt>outbound/</tt> tree, including
after a restore from an older copy, which can lack identifiers already
used. It need not be
```

The rest of the entry is unchanged. It carries no RFC 2119 keyword (the
appendix is outside coverage scope, and `normdiff` must show nothing there).
Rendered, the appendix measures 597 words (finding 9). If the implementer's
measurement is over 600, shorten this addition, never another entry's reason;
report the number.

### 4.3 `draft/coverage.toml`

Replace the entry with `id = "cb720990a0c6"` (lines 460 to 465) in place
with:

```toml
[[sentence]]
id = "82169b416424"
section = "sec-5-1"
class = "operational"
note = "Non-reuse is state across the life of a Namespace, including across a restore of its outbound/ tree from an older copy; one document cannot show it. The schema pins only the character set. Reworded for draft-rapp-ammp-01: step 08 removed the derivation formula and \"monotonic\", and step 12 added the restore (IMPLEMENTING.md section 5.1)."
text = "req_id MUST NOT be reused for the life of the Namespace's outbound/ tree, including after that tree is restored from an older copy."
```

Take the `id` from `check_coverage.py --emit` (finding 4). The unclassified
count stays 6; the operational count stays 58.

### 4.4 `IMPLEMENTING.md` section 5.1 ("Choosing the next req_id")

Keep the heading, the *Serves* line and the two existing paragraphs. Append,
after the paragraph ending "takes the next identifier from that record.":

```markdown
**After a restore.** The draft's rule holds across a restore: a `req_id`
used before the Namespace's `outbound/` tree was restored from an older copy
counts as used. The formula `max(pending, processed, results) + 1` goes
backwards after such a restore. The copy holds only the identifiers that
were present when it was taken, so the highest of them can be lower than the
last one used, and the formula then gives an identifier that has already
been used. A Connector's own counter goes backwards in the same way when it
is restored together with the tree, for example because it is kept under
`outbound/` (section 9.1) or on the same snapshot.

A reused identifier does damage on both sides. The new request's Result
lands at the same `results/<id>.json` as the earlier one's, so the Connector
cannot tell the two verdicts apart. A Runtime that keeps a record of the
requests it has handled, or that gives a provider a duplicate-suppression
key derived from the `req_id`, can take the new request for the earlier one
and never send it.

Ways for a Connector to avoid it:

- Keep the high-water mark where a restore of the Volume does not roll it
  back, such as the Connector's own storage, and take the next identifier
  from it rather than from the tree.
- Use identifiers that do not depend on history: 128 bits of randomness
  written as 32 hexadecimal digits, or a counter behind a prefix the
  Connector chooses afresh each time it starts, such as
  `k7f3a9c2.00000001`. The schema's character set allows both, and the
  draft does not require identifiers to increase.

An operator who restores a tree, and whose Connector uses a counter, can
move that counter past every identifier that could have been used since the
copy was taken before the Connector starts again.

A Runtime can also protect itself without relying on the Connector. It
keeps its own durable record of the requests it has consumed, outside the
Volume, keyed by Namespace and `req_id`, with the SHA-256 digest of each
staged request (section 7.4). When a pending request carries an identifier
already in that record, the same digest means the restore brought back a
request the Runtime has already handled: it does not send it again, and
writes the recorded Result again. A different digest means the identifier
was reused: the Runtime does not treat the request as the earlier one, and
answers it by its own policy. A key the Runtime gives a provider to suppress
duplicates is better derived from a value the Runtime minted for that
request, such as the `message_id` it assigned, than from the `req_id` alone.

The companion draft's peer-origin profile has a rule of the same kind for a
receiver's replay store that is lost or restored (companion draft, "The
Replay Store, Windows and Recovery").
```

### 4.5 `IMPLEMENTING.md` section 7 ("Operational failure")

Replace everything from `## 7. Operational failure` up to (not including)
`## 8. Composing outbound mail` with the text below. The existing paragraph
on the `.tmp`-then-rename publish moves into 7.1: its first sentence, with
the `renameat` / `os.replace` call that ledger row 07-5 cites, is kept
verbatim, and the rest of it is replaced by 7.1's text.

```markdown
## 7. Operational failure

How a Runtime or a Connector behaves when the system under it fails: a
write that stops partway, a full disk or an exhausted quota, an Agent that
fills a shared Volume, and a Runtime that stops partway through a drain. A
restore of a Namespace from an older copy is covered in section 5.1.

### 7.1 Atomic publication and stale .tmp entries

*Serves:* core draft, "Volume Layout", "Obligations": "All writes are
atomic", "Single writer, single drainer" and "Commit sentinel"; "Volume
Layout", "Deletion rights".

Every artifact is published by writing a `.tmp` sibling in the same
directory and renaming it into place (`renameat`, or `os.replace` in
Python), so a reader sees either no file or the complete one. Check the
result of every write, and of closing the file, before the rename: a short
write or a failed close means the `.tmp` file is incomplete, and it is
removed, not renamed. For the published file to survive a power failure as
well as a crash, flush the file (`fsync`) before the rename and its
directory after it; otherwise some filesystems can keep the rename and lose
the contents.

A writer that stops partway leaves a `.tmp` entry behind. Readers ignore
`*.tmp` entries, and the writer that left one removes it. Each Namespace has
one Connector instance and one Runtime instance (section 4), so a `.tmp`
entry that a party finds when it starts, in a place only it writes, was left
by that party, and it can remove such entries before it writes anything. No
age threshold is needed, and no rule of the draft depends on file
timestamps. The places each party writes are:

- the Connector: `outbound/` itself, each `req-<id>.attachments/`
  directory, and its own `outbound/ext/<name>/` directory;
- the Runtime: `outbound/results/`, `outbound/processed/`, everything under
  `inbound/` (and `peer/`, under the peer-origin profile), `audit/`, and
  the Namespace root, where it publishes `directory.json`.

Neither party removes the other's `.tmp` entries: it cannot tell an
abandoned write from one in progress, and the draft's "Deletion rights"
give no such right. The same holds for a Sidecar directory with no
`req-<id>.json` beside it, left by a Connector that stopped before
publishing. Nothing is published until the JSON file appears, so the
Runtime ignores the directory; the Connector removes it when it starts,
unless it goes on to publish that request.

The Agent can create `.tmp` entries too, including in `outbound/results/`.
One planted at the name the Runtime is about to create makes the create fail
(section 2.1). A Runtime that gives its `.tmp` files unpredictable names, or
takes a fresh name after a failed create, is not stalled by it.

### 7.2 A full disk or an exhausted quota

*Serves:* core draft, "Volume Layout", "Obligations": "All writes are
atomic" and "Commit sentinel"; "Outbound: Result", "Field semantics and
obligations".

A write that fails for lack of space (`ENOSPC`) or of quota (`EDQUOT`)
fails like any other: the `.tmp` file is removed, nothing is renamed into
place, and nothing is published partially (section 7.1). What remains is to
leave nothing half done, and to make the failure visible.

**A Connector.** Sidecars are written before the request, so a failure can
come after some of them are in place. The Connector removes what it wrote
for that request, its `.tmp` entries and the Sidecar directory, and does not
write `req-<id>.json`. It tells the Agent that the submission failed and
that nothing was submitted, rather than returning a `req_id` for which no
Result will ever come, and it does not retry in a loop the Agent cannot see.

**A Runtime, outbound.** If it cannot copy a request into Staging, it has
not consumed the request: it leaves the request where it is and tries again
later. If it cannot write a Result, it keeps the verdict in its own record
(section 7.4), leaves the request where it is, and writes the Result once
there is space, without deciding or sending again. Until then the Agent sees
no Result, as for any request still being handled.

**A Runtime, inbound.** Writing a message's Sidecars and its Inbound
Message before its Deliver Notice is one way to make sure that a failure
leaves no Notice pointing at parts that are not there. If any of those
writes fails, the Runtime removes what it wrote for that message, keeps the
message in its own store, and publishes it later.

**Making it visible.** The Runtime reports the failure to its operator by
a channel that does not depend on the Volume, because `audit/log.jsonl` is
on the Volume that is full. Whether it goes on sending while it cannot
append to the audit log is its own policy; its record of what it sent is
kept outside the protocol (core draft, "Retention, deletion, and lost
verdicts").

### 7.3 Per-Namespace quotas

*Serves:* core draft, "Security Considerations": "Symlinks, descriptors,
and open discipline"; appendix "Conformance Suite", the list of what a green
run does not prove.

An Agent can write to its Namespace until the filesystem under it is full.
If every Namespace is on one filesystem, the Runtime then cannot write
Results or Notices for any Agent, and, if it keeps its own state there,
cannot work at all. The draft's per-file size cap and per-request Sidecar
count cap bound what one request costs, not how many files an Agent writes.

A limit for each Namespace keeps a full Namespace from affecting anyone but
its own Agent:

- a separate filesystem for each Namespace, such as one volume per Agent;
  or
- a directory quota on each `<agent-id>/` directory, such as an XFS or ext4
  project quota. It counts every file in the Namespace, the Runtime's as
  well as the Agent's, so when it runs out the Runtime cannot write that
  Agent's Results either; only that Agent is affected.

A per-user quota helps only where each Agent writes as a user of its own,
and it counts only the Agent's files. Limit the number of files as well as
their size: an Agent can exhaust a filesystem's inodes with empty files.

Keep the Runtime's own state, its Staging, its records and its logs, on
storage that no Agent can fill (section 3.1). Staging stays bounded if the
Runtime stages one request at a time for each Namespace and removes each
staged copy once the request is answered.

### 7.4 A Runtime that stops partway through a drain

*Serves:* core draft, "Outbound: Result", "Field semantics and
obligations"; "Volume Layout", "Deletion rights"; "Security
Considerations": "Concurrency" and "Retention, deletion, and lost verdicts";
"Runtimes Built from Several Components (Informative)".

A Runtime can stop at any point while it handles a request: after staging
it, after deciding, while it hands the message to the provider, after the
provider accepted it but before the Runtime recorded that, or after writing
the Result but before archiving the request. The draft fixes what the Agent
sees: exactly one Result for each request the Runtime consumes, and
`accepted` only once the provider has accepted the message for relay. It
does not say whether a message is sent at most once or at least once; that
is the Runtime's choice.

**A record outside the Volume.** Either choice needs a durable record of
each request in the Runtime's own storage, keyed by Namespace and `req_id`,
holding the digest of the staged request, the verdict, the `message_id` the
Runtime assigned, and how far the hand-off got. `outbound/processed/` cannot
serve, because the Connector may delete there (core draft, "Deletion
rights"). The staged copy is kept until the Result is written. One order of
work that lets the record answer every question after a restart:

1. Stage the request, decide, and record the verdict.
2. For a request that is to be sent, assign the `message_id` and record
   that the hand-off is starting.
3. Hand the message to the provider, and record its answer.
4. Write the Result.
5. Move the request to `processed/`, or delete it.

After a restart, a pending request with no record is handled from the
start. One whose record holds a verdict that is not a send, or the
provider's answer, gets the Result that follows from it, without deciding
or sending again. One state is uncertain: a hand-off that started and has
no recorded answer. The provider may or may not have accepted the message.

**At most once.** The Runtime does not hand the message off again. If the
provider can say whether it accepted the message, for example by looking it
up by its `message_id`, the Runtime asks and writes the Result that follows.
If it cannot find out, it cannot truthfully write `accepted`, and `rejected`
would tell the Agent that nothing was sent, which invites the Agent to send
it again. `queued_for_human` claims neither: with a reason code of the
Runtime's own (the vocabulary is open) and a `detail` saying that the send
could not be confirmed, it hands the question to a person who can check the
provider's records. A message can then be lost, but it is never sent twice.

**At least once.** The Runtime hands the message off again, from the same
staged copy, to the same recipients and with the same `message_id`. A
provider that suppresses duplicates, by an idempotency key or by
`Message-ID`, then delivers it once; the key comes from the record, not from
the `req_id` alone (section 5.1). Otherwise some recipients can receive two
copies: receiving mail systems do not reliably discard a repeated
`Message-ID`. A message can then be sent twice, but it is never lost.

Which is right depends on the deployment: where a lost message costs more
than a duplicate, at least once; where a duplicate would do harm, at most
once.

A Runtime built from several components (core draft, "Runtimes Built from
Several Components") keeps this record where the component that hands
messages to the provider can update it, so that an inner component that
fails or never answers still leads to exactly one Result. The same record
recognizes a pending request that a restore of the Volume brought back
after the Runtime had already handled it (section 5.1).
```

Style notes for the implementer: no uppercase RFC 2119 keyword anywhere in
the guide (the lowercase words "may" and "can" are fine; avoid lowercase
"must" in the new text, as the guide already does). Keep the section
numbers and headings of sections 1 to 6 and 8 to 11 unchanged. The guide's
own house style for cross-references is "section N.N" (lower case) and "core
draft, "Section name"", which the text above follows.

## 5. Proposed ledger

The step changes one normative sentence. One row, appended to
`revision/ledger.md` after 11-1:

| Id | Section (anchor) | -00 sentence (start) | Outcome | New text, or where the property is stated | Mechanism now lives |
|---|---|---|---|---|---|
| 12-1 | `sec-5-1` | "req_id MUST NOT be reused for the life of the Namespace's outbound/ tree." (`cb720990a0c6`) | keep | "req_id MUST NOT be reused for the life of the Namespace's outbound/ tree, including after that tree is restored from an older copy." (`82169b416424`). States the rule's scope: a restore does not end the tree's life (#45). Re-keyed in `draft/coverage.toml` as `operational`, as before. Editor: `keep` or `add` (plan 8.1) | `IMPLEMENTING.md` section 5.1 (why the derivation goes backwards after a restore, and ways to avoid it); section 7.4 (the Runtime's record that recognizes a restored request) |

No other sentence in the sections the step touches is changed. The other
normative sentences of `sec-5-1` (the `contract_version` check,
`in_reply_to`, recipient syntax, header injection, attachments) and the
`sec-4-2` `req_id` sentence (`58fbe7b929f3`) are unchanged and need no row.

If the implementer's sentence id differs from `82169b416424` (finding 4),
the row carries the id `check_coverage.py --emit` prints.

## 6. Acceptance

| # | Criterion | Check |
|---|---|---|
| A1 | (brief) The `req_id` sentence covers a restore. | `grep -n 'restored from an older copy' draft/draft-amap.xml` finds the `sec-5-1` sentence, and `grep -n 'restore from an older copy'` the changes entry; `make -C draft normdiff BASE=rev-01` lists, for the core, exactly one changed sentence, `cb720990a0c6` → `82169b416424`, and nothing for the companion. |
| A2 | (brief) It has its ledger row and a real coverage class. | Row 12-1 in `revision/ledger.md`; `draft/coverage.toml` has `82169b416424` with `class = "operational"` and a note, no `baseline`, and no `cb720990a0c6`; `check_coverage` reports "91 … 24 fixture, 3 informative, 58 operational, 6 unclassified". |
| A3 | (brief) Every #45 item is either in the draft or in `IMPLEMENTING.md` §5.1 or §7. | Read against issue #45: restore (draft `sec-5-1`; guide 5.1); full disk and quota per class, nothing published partially, failure surfaced (7.2); per-Namespace quotas (7.3); who removes stale `.tmp` entries and when (7.1); Runtime that sends then stops before the Result, at most once and at least once, avoiding a duplicate (7.4). Section 7, step 5 of this plan greps for each. |
| A4 | (brief) §7 no longer says "Nothing else here yet". | `grep -c 'Nothing else here yet' IMPLEMENTING.md` prints 0; `grep -n '^### 7\.' IMPLEMENTING.md` lists 7.1 to 7.4. |
| A5 | (brief) No Deletion-rights row is added. | `git diff rev-01 -- draft/draft-amap.xml` shows no change inside `<section anchor="sec-4-2">`; the script in section 7 counts 9 `<tr>` rows in its `<tbody>`, as at the base. |
| A6 | (brief) The gate passes. | `python3 fixtures/validate.py && make -C draft`: 121 fixtures, 0 unexpected; 114 signed peer cases and 10 MIME cases, 0 unexpected; `make -C draft` green. |
| A7 | (Stage 2) No wire change. | `git diff --stat rev-01 -- schemas fixtures draft/peer draft/examples` is empty; the fixture counts are as in A6. |
| A8 | (Stage 2) Lengths. | `wc -w dist/draft-rapp-ammp-01.txt` ≤ 24,000 (expected 18,770); changes appendix ≤ 600 (expected 597). |
| A9 | (added) The guide stays non-normative, and its numbering holds. | No match for `\b(MUST|SHOULD|SHALL|REQUIRED|RECOMMENDED|MAY|OPTIONAL|NOT RECOMMENDED)\b` in `IMPLEMENTING.md`; the `## ` and `### ` headings of sections 1 to 6 and 8 to 11 are identical to `rev-01`'s (the script compares them). "Nothing here yet" still appears 6 times, as at the base: in 6.1, 6.2, 6.3, 9.2 and 9.3, and once in section 1, which explains the marker. |
| A10 | (added) The changes entry says what changed and why, with no keyword. | Read the rendered entry "Two rules changed scope"; `normdiff` shows no sentence in `app-history`. |
| A11 | (added) `dist/` is generated and reproducible, and the repository's rules hold. | `make -C draft reproducible`; `git status --short dist/` clean after `make -C draft`; `python3 site/build_site.py --check`; no host path or personal identifier in `IMPLEMENTING.md` (`grep -nE '/(home|Users)/' IMPLEMENTING.md` is empty). |
| A12 | (added) The step stays inside itself. | `git diff --name-only rev-01` lists exactly `draft/draft-amap.xml`, `draft/coverage.toml`, `dist/draft-rapp-ammp-01.xml`, `dist/draft-rapp-ammp-01.txt`, `IMPLEMENTING.md`, `revision/ledger.md` (plus `revision/steps/12-operational-failure.md` and `revision/COUNT.jsonl`, which the loop adds). |

## 7. Verification

Run from the repository root on the step's branch.

```sh
# 1. the gate (A6, A2)
python3 fixtures/validate.py && make -C draft
make -C draft reproducible
git status --short dist/            # empty
python3 site/build_site.py --check

# 2. normative diff (A1, A10): core shows one changed sentence; companion nothing
make -C draft normdiff BASE=rev-01

# 3. lengths (A8)
wc -w dist/draft-rapp-ammp-01.txt   # <= 24000; expected 18770
awk '/^Appendix [A-Z]\.  Changes since draft-rapp-ammp-00$/{f=1} /^Authors. Addresses$/{f=0} f' \
  dist/draft-rapp-ammp-01.txt \
  | grep -v -E '^Rapp & Adams .*\[Page [0-9]+\]$|^Internet-Draft .*AMMP' | wc -w   # <= 600; expected 597

# 4. scope (A7, A12)
git diff --stat rev-01 -- schemas fixtures draft/peer draft/examples   # empty
git diff --name-only rev-01

# 5. coverage entry, Deletion rights, the guide (A2, A4, A5, A9, A11, A3)
python3 - <<'EOF'
import re, subprocess, sys, tomllib
sys.path.insert(0, "draft/tools")
import normative

ok = True
def check(cond, msg):
    global ok
    print(("ok   " if cond else "FAIL ") + msg)
    ok &= bool(cond)

xml = open("draft/draft-amap.xml", encoding="utf-8").read()
s = [(a, t) for a, t in normative.extract(xml) if "req_id MUST NOT be reused" in t]
check(len(s) == 1 and s[0][0] == "sec-5-1" and "restored from an older copy" in s[0][1],
      f"sec-5-1 sentence covers a restore: {s}")
sid = normative.sentence_id(s[0][1]) if s else None
cov = {e["id"]: e for e in tomllib.load(open("draft/coverage.toml", "rb"))["sentence"]}
check(sid in cov and cov[sid]["class"] == "operational" and cov[sid].get("note")
      and not cov[sid].get("baseline"), f"coverage entry {sid} is operational with a note")
check("cb720990a0c6" not in cov, "old entry cb720990a0c6 is gone")
ledger = open("revision/ledger.md", encoding="utf-8").read()
check(re.search(r"^\| 12-1 \| `sec-5-1` .*cb720990a0c6.*" + str(sid), ledger, re.M),
      "ledger row 12-1 names the old and new ids")

# Deletion rights: unchanged, 9 rows
def rows(text):
    m = re.search(r'<section anchor="sec-4-2">(.*?)</section>', text, re.S)
    return m.group(1)
base = subprocess.run(["git", "show", "rev-01:draft/draft-amap.xml"],
                      capture_output=True, text=True, check=True).stdout
check(rows(xml) == rows(base) and rows(xml).count("<tr>") == 10,  # 1 header + 9 body
      "sec-4-2 unchanged (9 body rows)")

# The guide
g = open("IMPLEMENTING.md", encoding="utf-8").read()
gb = subprocess.run(["git", "show", "rev-01:IMPLEMENTING.md"],
                    capture_output=True, text=True, check=True).stdout
check(not re.search(r"\b(MUST|SHOULD|SHALL|REQUIRED|RECOMMENDED|MAY|OPTIONAL)\b", g),
      "no uppercase BCP 14 keyword in IMPLEMENTING.md")
check("Nothing else here yet" not in g, "section 7 no longer says 'Nothing else here yet'")
check(g.count("Nothing here yet") == 6, "the five other empty sections, and section 1's note on the marker, are untouched")
heads = lambda t: [l for l in t.splitlines() if re.match(r"#{2,3} ", l)]
keep = lambda hs: [h for h in hs if not re.match(r"#{2,3} 7\.", h) or h == "## 7. Operational failure"]
check(keep(heads(g)) == keep(heads(gb)), "headings outside section 7 unchanged")
check([h for h in heads(g) if h.startswith("### 7.")] == [
      "### 7.1 Atomic publication and stale .tmp entries",
      "### 7.2 A full disk or an exhausted quota",
      "### 7.3 Per-Namespace quotas",
      "### 7.4 A Runtime that stops partway through a drain"], "section 7 subsections")
check(not re.search(r"/(home|Users)/", g), "no host paths in the guide")
flat = lambda s: " ".join(s.split())   # needles may span a line break
sec7 = flat(g[g.index("## 7. Operational failure"):g.index("## 8. Composing outbound mail")])
sec51 = flat(g[g.index("### 5.1"):g.index("### 5.2")])
for needle in ["ENOSPC", "EDQUOT", "nothing is published partially", "A Connector.",
               "A Runtime, outbound.", "A Runtime, inbound.", "project", "inodes",
               "removes it", "when it starts", "At most once.", "At least once.",
               "renameat"]:
    check(needle in sec7, f"section 7 mentions {needle!r}")
for needle in ["After a restore.", "max(pending, processed, results) + 1",
               "high-water mark", "The Replay Store, Windows and Recovery"]:
    check(needle in sec51, f"section 5.1 mentions {needle!r}")
sys.exit(0 if ok else 1)
EOF
```

The verifier also reads, against the draft rules listed in finding 8, the
new guide text: it states no requirement, it does not claim the draft
prescribes anything it does not (for example, the inbound write order), and
it does not contradict the Deletion-rights table, "Single writer, single
drainer", "exactly one Result", or the Non-goals on backups and file
timestamps.

## 8. Deviations

None from the brief. Four points for the editor; the plan takes the answer
given in each.

### 8.1 Row 12-1 is `keep`, not `add`

The sentence already said "for the life of the Namespace's `outbound/`
tree", and a restore does not end that life, so the requirement is unchanged
and the clause states its scope. A reader could have taken a restore to start
a new life, which is why the brief wants it said. If the editor reads the
clause as a new obligation on the Connector, the row becomes `add` with the
reason of finding 6. The coverage class is `operational` either way.

### 8.2 The threat of Volume exhaustion is guide text only

Issue #45 names "an Agent filling a shared Volume to deny service to the
Runtime or to other Agents". That is a threat, and D7 keeps threats in
Security Considerations (RFC 3552). The brief puts quotas in
`IMPLEMENTING.md` section 7, and this plan follows it. Options: (a) as
planned; (b) one keyword-free sentence in `sec-11-2` ("Symlinks,
descriptors, and open discipline") after the caps sentence, for example "Nor
do the caps bound how much an Agent writes in total: on a filesystem that
Namespaces share, one Agent can exhaust it for all, which a limit per
Namespace prevents." Option (b) adds no normative sentence and about 30
words. **Recommendation: (b), at the editor's choice in review**; the plan
does not include it, because the brief does not.

### 8.3 No Deletion-rights row for unpublished entries

Issue #45 proposed a row for stale `.tmp` siblings; the brief says none is
added. Finding 7 shows that no second implementation needs one: either side
removing the other's `.tmp` only makes a rename fail and be retried, and the
Deletion-rights table covers published artifacts. The guide (7.1) says each
writer removes its own `.tmp` entries, and its own unpublished Sidecar
directory, when it starts, and never the other's. **Recommendation: keep it
that way.**

### 8.4 `queued_for_human` for an unconfirmed send

Section 7.4 of the guide suggests `queued_for_human`, with a reason code of
the Runtime's own, when a Runtime that sends at most once cannot find out
whether the provider accepted a message. The draft defines `accepted`
strictly and requires `queued_for_human` for a policy miss; it does not
reserve `queued_for_human` for policy. The guide binds nothing, but the
editor may prefer that it name no outcome. **Recommendation: keep the
suggestion**: `accepted` would be untrue and `rejected` invites the Agent to
send again, which is the duplicate the at-most-once choice exists to avoid.

## 9. Out of scope

- **A keyword-free sentence on Volume exhaustion in Security
  Considerations** (8.2), unless the editor asks for it in review.
- **`notice_id` after a restore.** A Runtime that derives `notice_id` from
  what a tree holds has the same hazard after a restore of `inbound/`. The
  core requires uniqueness per tree but says nothing about restores, and the
  brief names only `req_id`. A candidate for a later step.
- **The `req_id` schema description.** It stays as step 11 left it (finding
  11).
- **`sec-11-13`'s pointer** ("the non-reuse of req_id survives deletion")
  stays as it is.
- **`IMPLEMENTING.md` sections 6.1 to 6.3 (Retention)**, including the
  Runtime's own records, which section 7.4 describes only as far as a drain
  needs.
- Steps 13 to 15. The core's changes appendix is at 597 of 600 words after
  this step, so step 13 or 14, if it adds an entry, has to tighten others.

## Orchestrator additions

- **`IMPLEMENTING.md` section 7.1, one sentence added** after the list of the
  places each party writes:

  > Where a tree has more than one writer (core draft, "Volume Layout",
  > "Obligations": "Tree rules"), a writer that starts removes only the `.tmp`
  > entries it can tell are its own, for example by a prefix in their names.

  Reason: the core's "Tree rules" allow a tree with several writers, so the
  plan's text, which says a `.tmp` entry a party finds at startup in a place
  it writes was left by that party, would have told a writer to remove
  another writer's in-progress `.tmp`. The sentence carries no keyword.

## Operator answers (2026-12-18)

The editor reviewed #70 and decided the following. They are added to this
step as a second commit on the same pull request.

1. **Section 7.4, an unconfirmed send (supersedes the `queued_for_human`
   paragraph).** An at-most-once Runtime that cannot find out whether the
   provider accepted a message does not write `queued_for_human`: the core
   pairs that outcome with "MUST NOT send", so a Connector reads it as "not
   sent", and a person approving it can send the message twice. Instead the
   Runtime leaves the request pending and writes no Result yet, reports the
   uncertainty to its operator by a channel that does not depend on the
   Volume (as section 7.2 does), and writes `accepted` or `rejected` once
   the provider's records have been checked. The core already allows this:
   exactly one Result per consumed request, with no deadline, and no signal
   distinguishes "not yet" from "never". The guide may note that an Agent
   which times out and resubmits under a new `req_id` can still cause a
   duplicate. No keyword. (The orchestrator files a GitHub issue asking
   whether a later revision needs an outcome meaning "may have been sent";
   that is not part of this step.)
2. **`notice_id` after a restore (in scope now).** The core's tree rule
   "notice_id uniqueness is per tree" gains the same scope as `req_id`: for
   the life of the tree, including after it is restored from an older copy.
   Keep the change to that clause; do not otherwise reword the tree rules.
   `IMPLEMENTING.md` gains an "After a restore" paragraph where it covers
   minting inbound notice identifiers (or, if no section does, in section 7
   as a new subsection 7.5), mirroring section 5.1: a derivation from what
   the tree holds goes backwards; a Connector keying state on the tree and
   `notice_id` then treats new mail as already handled. One ledger row,
   `keep`, with the same reasoning as 12-1. Re-key the sentence in
   `draft/coverage.toml` with its existing class.
3. **Security Considerations, one keyword-free sentence** at the end of
   "Symlinks, descriptors, and open discipline": the size and count caps do
   not stop an Agent filling the filesystem under its Namespace; where that
   filesystem is shared, the Agent can deny space to other Namespaces and to
   the Runtime's audit log, which a per-Namespace quota prevents. It may
   point to the guide's section 7.3 informatively. No ledger row (no
   keyword).
4. **Ledger: 12-1 is `keep`**, and so is the new `notice_id` row. Remove
   "Editor: `keep` or `add` (plan 8.1)" from 12-1. The core's changes entry
   titled "Two rules changed scope" is retitled "Two rules state their
   scope" and names both identifiers' restore clause. The appendix stays at
   or under 600 words: tighten older entries to fit, without changing what
   they say.
5. **Defaults the editor accepted.** No Deletion-rights row for `.tmp`
   entries. Fix section 7.1's list of places each party writes: it counts
   all of `inbound/` as Runtime-written, but where a deployment leaves
   `inbound/` writable the Connector may move or delete under
   `inbound/notices/processed/` (core "Deletion rights" table). Steps 13 and
   14 tighten the changes appendix for their own entries.

Section 9's two out-of-scope bullets on Volume exhaustion and `notice_id`
are superseded by answers 2 and 3.
