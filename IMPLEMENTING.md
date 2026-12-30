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

### 2.2 Appending to the audit log

*Serves:* core draft, "Volume Layout", "Obligations": "Write-side path
discipline"; "Security Considerations": "Symlinks, descriptors, and open
discipline".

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

### 2.3 Reading what the Agent can influence

*Serves:* core draft, "Volume Layout", "Obligations": "Read-side discipline";
"Security Considerations": "Symlinks, descriptors, and open discipline".

For every path the Agent can influence, the draft requires that the Runtime
follows no symbolic link, does not block on a special file, and reads only a
regular file, judged on the object it opened; it asks the Runtime to refuse
a file with more than one link. One way: reach the file's directory as in
section 2.1, open the file with `O_RDONLY|O_NOFOLLOW|O_NONBLOCK`, then call
`fstat` on the descriptor and refuse anything that is not `S_ISREG`, or
whose `st_nlink` is greater than 1. A `stat` of the path before the open is
a race and says nothing about what was opened. Read only through the
descriptor, within the caps of section 2.4.

### 2.4 Size and count caps

*Serves:* core draft, "Volume Layout", "Obligations": "Read-side discipline";
"Outbound: Result", "Field semantics and obligations".

Read at most the cap plus one byte from each file, and treat reading the
extra byte as exceeding the cap. Do not rely on the size `fstat` reports,
which the Agent can change by writing while the Runtime reads. Count a
request's Sidecar ordinals against the per-request cap before copying any of
them. An attachment over the size cap is reported with the `too_large`
outcome of the Result.

## 3. Ingest and staging

How a Runtime takes an Agent-authored request out of the Agent's reach before
it decides anything about it.

### 3.1 Where Staging lives

*Serves:* core draft, "Terminology": "Staging"; "Volume Layout",
"Obligations": "Ingest by copy".

Staging is storage that only the Runtime can reach: outside the mounted
Volume and outside every Agent's mount, for example under the Runtime's own
state directory. A directory inside the Volume, even one the Runtime
believes the Agent cannot see, puts the copy back within the Agent's reach.

### 3.2 Taking the private copy

*Serves:* core draft, "Volume Layout", "Obligations": "Ingest by copy";
"Security Considerations": "Time-of-check to time-of-use, and ingest by copy".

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

### 3.3 Verifying a published request

*Serves:* core draft, "Volume Layout", "Obligations": "Commit sentinel" and
"Filename identifiers are the authority for paths".

Sidecars are written before `req-<id>.json`, and the JSON file's appearance
is the publish signal, so every Sidecar a request describes is complete
when the Runtime sees the request. On the staged copies, check that each
ordinal from 0 to n-1 exists, and that its size and SHA-256 digest equal the
Descriptor's `size_bytes` and `sha256`. A request that fails either check is
malformed. So is one whose `req_id` differs from the identifier in its file
name: the Runtime rejects it, and the file name's identifier is both the
Result's name and the `req_id` the Result carries. Because the Runtime acts only on its copy, it never has to notice
that the Agent changed a file after publication, though the draft lets it
treat such a request as malformed.

## 4. Single-instance operation

*Serves:* core draft, "Volume Layout", "Obligations": "Single writer, single
drainer"; "Security Considerations": "Concurrency".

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

## 5. Identifier derivation

### 5.1 Choosing the next req_id

*Serves:* core draft, "Outbound: Submit Request", "Field semantics and
obligations"; "Volume Layout", "Deletion rights"; "Security Considerations":
"Retention, deletion, and lost verdicts".

The draft requires only that a `req_id` is never reused for the life of the
Namespace's `outbound/` tree. A simple way to choose the next one is to take
one more than the highest identifier present among the pending requests in
`outbound/`, the archived requests in `outbound/processed/` and the Results
in `outbound/results/`, that is `max(pending, processed, results) + 1`,
spelled in the character set the schema allows (the examples use eight
decimal digits). Any other scheme that never repeats an identifier works as
well.

A Connector that derives the next `req_id` from the identifiers present in
`outbound/`, `outbound/processed/` and `outbound/results/` loses part of
that history when it deletes from `processed/` or `results/`, and could then
reuse an identifier, which the draft forbids. A Connector that deletes there
keeps its own durable record of the highest `req_id` it has used, such as a
counter in its own storage, and takes the next identifier from that record.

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

### 5.2 Minting notice_id when a tree has several writers

*Serves:* core draft, "Volume Layout", "Obligations": "Tree rules".

Where more than one writer places documents in one tree, the draft requires
that each mints so that a collision between writers is negligible. Two ways
to do that:

- give every identifier at least 128 bits of randomness, spelled in the
  `notice_id` character set, for example as 32 hexadecimal digits; or
- give each writer a prefix no other writer uses, such as `w1.`, followed by
  an identifier unique within that writer.

The companion draft's peer-origin profile requires one of these two for the
peer tree (companion draft, "The Peer Tree").

**After a restore.** The draft's uniqueness rule holds for the life of a
tree, including after the tree is restored from an older copy, whether the
tree has one writer or several. A Runtime that derives the next `notice_id`
from the identifiers the tree holds, for example one more than the highest
under `notices/`, goes backwards after such a restore: the copy lacks the
identifiers minted after it was taken, so the derivation gives one already
used. A Connector that keys its record of relayed Notices on the tree and
`notice_id` (section 9.1) then takes the new Notice for one it has already
handled, and the Agent never sees the new message. Random identifiers of
128 bits, as above, do not depend on what the tree holds. A writer that
counts, with or without a prefix, keeps its counter where a restore of the
Volume does not roll it back, such as the Runtime's own storage.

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

How a Runtime or a Connector behaves when the system under it fails: a
write that stops partway, a full disk or an exhausted quota, an Agent that
fills a shared Volume, and a Runtime that stops partway through a drain. A
restore of a Namespace from an older copy is covered in section 5.1.

### 7.1 Atomic publication and stale .tmp entries

*Serves:* core draft, "Volume Layout", "Obligations": "All writes are
atomic", "Single writer, single drainer", "Filename identifiers are the
authority for paths" and "Commit sentinel"; "Volume Layout", "Deletion
rights".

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
  directory, its own `outbound/ext/<name>/` directory, and, where a
  deployment leaves `inbound/` writable and the Connector archives Notices,
  `inbound/notices/processed/` (core draft, "Deletion rights");
- the Runtime: `outbound/results/`, `outbound/processed/`, everything else
  under `inbound/` (and `peer/`, under the peer-origin profile), `audit/`,
  and the Namespace root, where it publishes `directory.json`.

Where a tree has more than one writer (core draft, "Volume Layout",
"Obligations": "Tree rules"), a writer that starts removes only the `.tmp`
entries it can tell are its own, for example by a prefix in their names.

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

**Names within the file-name limit.** The draft limits a `req_id` and a
`notice_id` to 64 characters. The longest name the layout builds from one
is a request's Sidecar directory, `req-<id>.attachments`: 80 octets at that
limit, or 84 with a `.tmp` suffix. A file name of 255 octets, the limit of
common filesystems, then leaves 171 octets for whatever a writer adds to
its `.tmp` names, such as a random part or a writer prefix.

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
`accepted` only once the provider has accepted the message for relay. After
a restart in the middle of a hand-off it leaves the Runtime a choice: hand
the same message over again before writing the Result, or report
`possibly_sent`. While it runs, a Runtime does not repeat a hand-off whose
outcome it cannot establish.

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
3. Hand the message to the provider, and record its answer, for each
   recipient. A message accepted for some recipients and refused for others
   is `accepted`, and the Result's `recipients` lists only the accepted ones.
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
If it cannot find out, it writes `possibly_sent`, naming the recipients and
the `message_id` of the hand-off, and reports the unconfirmed send to its
operator by a channel that does not depend on the Volume (section 7.2).
`accepted` would be untrue, and `rejected` or `queued_for_human` would tell
the Agent that nothing was sent; a person who approved a held request could
then send the message twice. How long the Runtime tries to find out first is
its own choice: the draft sets no deadline for a Result, and an Agent cannot
tell "not yet" from "never" while it waits. Once `possibly_sent` is written,
the Runtime never hands that message off again, so a duplicate can come only
from a new submission under a new `req_id`, which the outcome warns against.

**At least once.** The Runtime hands the message off again, from the same
staged copy, to the same recipients and with the same `message_id`. A
provider that suppresses duplicates, by an idempotency key or by
`Message-ID`, then delivers it once; the key comes from the record, not from
the `req_id` alone (section 5.1). Otherwise some recipients can receive two
copies: receiving mail systems do not reliably discard a repeated
`Message-ID`. A message can then be sent twice, but it is not lost to the
restart. If the outcome of that hand-off cannot be established either, the
Runtime writes `possibly_sent`, as above, and does not try again. For a peer
message between hosts, the record also holds the signed statement: the same
statement is sent again, never a new one for the same `id` (companion draft,
"The Replay Store, Windows and Recovery").

Which is right depends on the deployment: where a lost message costs more
than a duplicate, at least once; where a duplicate would do harm, at most
once.

A Runtime built from several components (core draft, "Runtimes Built from
Several Components") keeps this record where the component that hands
messages to the provider can update it, so that an inner component that
fails or never answers still leads to exactly one Result. The same record
recognizes a pending request that a restore of the Volume brought back
after the Runtime had already handled it (section 5.1).

## 8. Composing outbound mail

*Serves:* core draft, "Outbound: Submit Request", "Field semantics and
obligations": "Recipient syntax and header-injection discipline", and "The
Stamp"; "Security Considerations": "Recipient policy and header injection" and
"What the stamp shows".

The draft requires that no Agent-authored string introduces a header
boundary into the composed message. The Runtime rejects or strips CR, LF and
NUL in each Agent-authored string it composes into a header field, even where
schema validation was bypassed upstream, and places `body_text` only after
the header section it has itself terminated.

The schemas' control-character patterns on `subject`, `filename`,
`media_type`, `reply_to_message_id`, `in_reply_to`, `agent_id` and `ts` are
the first defense. A Runtime built from several components cannot assume
that every path to its composer passed through its validator, so the
composer checks again. Rejecting the request, with a top-level `rejected`
Result, tells the Agent more than stripping the characters silently.

Two members are easy to overlook, because they go directly into headers
rather than into a body or a display field:

- `draft.reply_to_message_id` becomes the `In-Reply-To:` header;
- an attachment's `media_type` becomes the `Content-Type:` of its MIME part
  (RFC 2045).

An attachment's `filename` goes into a `Content-Disposition:` parameter,
encoded as RFC 2231 describes rather than copied in raw. `body_text` may
carry line breaks; it cannot add a header because the composer writes the
empty line that ends the header section before it.

The stamp is set last, just before the message is signed. The composer
removes any `Agent-of` or `AMMP-Mediated-By` field already present in what it
was handed, then sets each once: `Agent-of` from the principal configured for
the Agent's Namespace, and `AMMP-Mediated-By: r=<domain>` with the Runtime's
own domain. In a Runtime built from several components, the component that
signs cannot assume that an earlier one removed them, so it removes them
again. A Runtime with no principal configured for an Agent has a
configuration fault, not a policy decision to make; it refuses that Agent's
requests with a `rejected` Result rather than sending them unstamped. The
Result's `stamp` copies the values set: `principal` is the address in
`Agent-of`, and `runtime` the domain in `r=`.

The DKIM signature lists `Agent-of` and `AMMP-Mediated-By` in its `h=` tag
once more than each occurs in the message. RFC 6376 describes this: a header
field name listed in `h=` with no matching instance signs the absence of
another, so an instance added after signing breaks the signature. Its signing
domain is the `r=` domain or a parent of it.

The draft-chuang-agent-attribution-header-fields document asks receivers to
check that the address in `Agent-of` is aligned with a passing DKIM signing
domain. Where the principal's address is in a different organizational domain
from the Runtime's, the message therefore carries two signatures: one by the
Runtime's domain, and one aligned with the principal's address. A Runtime that
hands messages to a hosted provider that signs only a fixed set of header
fields signs the message itself before handing it over, since the provider's
signature may cover neither field.

## 9. Connector practice

### 9.1 Recording which Notices were relayed

*Serves:* core draft, "Volume Layout", "Obligations": "Consumption tracking is
Connector-private".

A Connector can keep its record of which Notices it has relayed in its own
storage outside the Volume, or under a name of its own in `outbound/` that
does not begin with `req-`. It keeps no such record under `inbound/`, so
the same Connector works when `inbound/` is read-only (section 9.2).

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

The draft prescribes one operational check by name: a Connector run against
an inbound tree it cannot write. Cleared permission bits do not make such a
tree, because an Agent that owns the files can set the bits again; the tree
has to be mounted read-only. On Linux, one way is a bind mount of the
Namespace's `inbound/` directory onto itself, remounted read-only
(`mount --bind` followed by `mount -o remount,bind,ro`); in a container, a
volume mounted read-only does the same. With the tree mounted so, start the
Connector, let it relay every pending Notice and resolve their bodies, and
have it submit a request. Any write it attempts under `inbound/` fails with
`EROFS`; the check passes when everything it does still works.

Under the peer-origin profile, `peer/` is never writable by the Agent or its
Connector (companion draft, "The Peer Tree"). The same read-only mount, made
over `peer/`, is one way to do it, and it also keeps the directory from being
renamed or replaced; cleared permission bits do not, for the reason above. To
check it, run as the Agent does, inside its Sandbox, and try to create a file
in `peer/notices/`, to change and delete a Notice already there, and to rename
`peer/`. Every attempt fails.

The other items on the draft's list of what a green run does not prove are
checked the same way, against a real filesystem rather than a document. For
example, plant a symbolic link, a FIFO or a second hard link at a name the
Runtime is about to write or read, and confirm that the Runtime refuses it,
does not stall, and changes nothing outside the Namespace (sections 2.1 to
2.3).

### 10.2 Schema patterns on other regular-expression engines

*Serves:* core draft, appendix "Conformance Suite".

Every pattern in the schemas that ends in `$` is written `(?!\n)$`. In
Python's `re`, in Java and in .NET, a bare `$` also matches before a single
trailing newline, unlike the ECMA-262 dialect that JSON Schema specifies, and
these patterns exist to keep control characters out of the values they
check. The lookahead closes that gap in the schemas themselves, so it does
not depend on any one validator.

Engines without lookahead, such as RE2 (Go's `regexp`), Rust's `regex` crate
and POSIX ERE, cannot compile `(?!`, so the schemas that carry the guard
(every schema except binding-record) fail to load on them. Those
engines already treat `$` as the end of the string and never had the gap. On
one of them, remove the `(?!\n)` from each pattern rather than adding a check
outside the pattern, which would be unnecessary. The failure is a compile
error, never a silent acceptance.

`fixtures/validate.py` implements only the keywords these schemas use:
`type`, `const`, `enum`, `minLength`, `maxLength`, `pattern`, `minItems`,
`minimum`, `items`, `required`, `properties`, `additionalProperties`,
`allOf`, and a single `if`/`then` pair. All of them are standard JSON Schema 2020-12, so a
full validator gives the same results.

## 11. Minting task_id

*Serves:* core draft, "Task Correlation".

The draft requires a `task_id` that the Runtime mints and that no one else
can guess, so that a sender who has seen one cannot predict another. One
way is an HMAC (RFC 2104) with SHA-256 over the identifier of the thread's
root message, under a key the Runtime keeps in its own storage outside the
Volume, keeping enough of the output, written in hexadecimal, that guessing
is impractical. The same thread then always gets the same `task_id`, and
without the key no one can compute one. A counter, a timestamp or an
unkeyed hash is guessable, and does not meet the requirement.

How the Runtime decides which thread a message belongs to is its own
policy. A matching `task_id`, or a subaddress or header token a sender
supplies, never by itself admits a message to a task; correlation that a
Runtime can rely on combines header threading with the sender identity it
verified for that message.
