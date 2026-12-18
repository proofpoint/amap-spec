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

*Serves:* core draft, "Volume Layout", "Obligations": "Commit sentinel".

Sidecars are written before `req-<id>.json`, and the JSON file's appearance
is the publish signal, so every Sidecar a request describes is complete
when the Runtime sees the request. On the staged copies, check that each
ordinal from 0 to n-1 exists, and that its size and SHA-256 digest equal the
Descriptor's `size_bytes` and `sha256`. A request that fails either check is
malformed. Because the Runtime acts only on its copy, it never has to notice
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

Every artifact is published by writing a `.tmp` sibling in the same
directory and renaming it into place (`renameat`, or `os.replace` in
Python), so a reader sees either no file or the complete one. A writer that
stops partway leaves a `.tmp` entry behind. Readers ignore `*.tmp` entries,
and the writer that left one can remove it when it next starts.

Nothing else here yet: full disks, exhausted quotas and a Runtime that stops
partway through a drain are not covered so far.

## 8. Composing outbound mail

*Serves:* core draft, "Outbound: Submit Request", "Field semantics and
obligations": "Recipient syntax and header-injection discipline"; "Security
Considerations": "Recipient policy and header injection".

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
(every schema except result and binding-record) fail to load on them. Those
engines already treat `$` as the end of the string and never had the gap. On
one of them, remove the `(?!\n)` from each pattern rather than adding a check
outside the pattern, which would be unnecessary. The failure is a compile
error, never a silent acceptance.

`fixtures/validate.py` implements only the keywords these schemas use:
`type`, `const`, `enum`, `minLength`, `pattern`, `minItems`, `minimum`,
`items`, `required`, `properties`, `additionalProperties`, `allOf`, and a
single `if`/`then` pair. All of them are standard JSON Schema 2020-12, so a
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
