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
