# draft/ — the Internet-Drafts, the canonical source of AMMP's prose

## 0. Layout

```
draft-amap.xml          THE SOURCE of the core draft: xml2rfc v3 XML, hand-edited. The file you edit.
coverage.toml           the class of every normative sentence in the core's protocol sections
fixtures.toml           which fixtures the core shows inline, and why (data)
peer/                   the companion draft (the peer-origin profile, the Peer Directory and
                        the Fleet Roster): draft-ammp-peer.xml, its own coverage.toml,
                        fixtures.toml and examples/
bib/                    RFC <reference> entries, for adding a citation offline
Makefile                the entry point: `make -C draft`
tools/                  the build and gate machinery; nothing here is content
```

## 1. What this is

`draft-amap.xml` is the canonical normative prose of AMMP (since 2026-09-24),
and `peer/draft-ammp-peer.xml`, the companion, is the canonical prose of the
peer-origin profile, the Peer Directory and the Fleet Roster. Together with `schemas/` and `fixtures/`, they *are* the
contract. They are not
generated from anything. The standards editor edits them directly, and a
change made there is the change (`WORKFLOWS.md`, "Editor-first").
Mechanism the drafts leave to the implementer is described, non-normatively, in
`../IMPLEMENTING.md`; it is not part of the contract.

`spec/contract.md` is frozen: the record of the text this draft was reconciled
against. Its header maps its old sections to the draft's. The peer-origin
profile's prose is now in the companion draft, `peer/draft-ammp-peer.xml`, as
"The Peer-Origin Profile (Optional)", and `spec/peer-origin.md` is frozen in
the same way, as of the text the draft took in.

The draft no longer carries the contract's own version number in its body:
its revisions are draft revisions, and `-00` corresponds to contract 3.1.0.
The -01 resets the wire `contract_version` to `"1"`; the -00 used `"2"`. The core's last appendix, "Changes since draft-rapp-ammp-00", and the
companion's, "Changes", list what changed since the last posted revision;
both are removed before RFC publication. The history before the -00 is in the
posted -00's "Historical Background" appendix, in the frozen
`spec/contract.md` §7, and in git.

The build renders two drafts: the core, `dist/draft-rapp-ammp-01.xml` (a byte
copy of `draft-amap.xml`) and `dist/draft-rapp-ammp-01.txt`; and the companion,
`dist/draft-rapp-ammp-peer-00.xml` (a byte copy of `peer/draft-ammp-peer.xml`)
and `dist/draft-rapp-ammp-peer-00.txt`. On demand it also renders `.html` and
`.pdf`.

## 2. What a tool writes, and what you write

**You write every byte**, except the body of each JSON `<sourcecode>` block.
Those are written from disk by `tools/sync_sources.py`. The table applies to
each draft, and a draft's fixtures and examples are the ones beside its XML. A
schema block may sit in either draft, but must be in at least one:

| draft anchor | file |
|---|---|
| `schema-<name>` | `schemas/<name>.schema.json` |
| `<anchor>-src`, one per `fixtures.toml` entry | `fixtures/<file>` |
| `ex-<stem>` | `examples/<stem>.json` |

`make -C draft sync` rewrites any block that differs from its file. It edits
only the text between `<![CDATA[` and `]]>`, and only in blocks it maps,
folding long lines per RFC 8792 exactly as the old kramdown-rfc build did
(`fold69hardleft4dry`). So:

- **To change a schema, fixture or example:** edit the file, run `make sync`,
  and commit both.
- **To add a schema or a listed fixture:** add a `<figure anchor="…">` with an
  empty `<sourcecode type="json"><![CDATA[]]></sourcecode>` and run
  `make sync`. `make check` fails if a listed fixture has no block in its
  draft, or a schema has no block in either draft.
- **Never paste JSON into the XML by hand.** The check fails on any difference.
- **Never edit `dist/draft-rapp-ammp-01.xml`** (or the companion's
  `dist/draft-rapp-ammp-peer-00.xml`). Each is a byte copy of its source and
  looks identical to it. A direct edit there is not lost silently: `make`
  leaves the edited copy alone and `make check` fails on the mismatch. Move the
  edit into `draft/draft-amap.xml` (or `draft/peer/draft-ammp-peer.xml`).

Why not xml2rfc's own `<sourcecode src="…">`: xml2rfc 3.34.1 crashes on any
non-ASCII UTF-8 in a `src` file (the schemas carry `§` and `—`), and it does no
RFC 8792 folding (schema lines reach 326 characters).

## 3. Building, and the gates

```sh
make -C draft                 # render dist/ and run every gate
make -C draft sync            # rewrite JSON blocks from disk
make -C draft normdiff BASE=origin/main   # the normative diff, for review
make -C draft formats         # also .html and .pdf (pdf needs weasyprint)
make -C draft diff OTHER=theirs.xml       # local diff against another copy
make -C draft reproducible    # two text renders, byte-compared
```

`make -C draft` runs these for each draft:

- `tools/sync_sources.py`: JSON blocks equal disk; every block maps to a
  file; every schema and listed fixture has a block.
- `tools/check_render.py`: the same equality re-derived from the XML, plus the
  fixture roster counts (each draft counts the fixtures whose prefix it owns,
  per `tools/drafts.py`, and every fixture belongs to exactly one draft), the
  pinned `docName`, and no host paths or personal identifiers. For the
  companion it also checks every section number it gives for the core against
  the core's own numbering. For each schema a draft prints, it checks that
  every section the schema's description cites is the name of exactly one
  section of the draft it cites (`AMMP` or `AMMP-PEER`, or, bare, the draft
  that prints it).
- `tools/check_coverage.py`: every RFC 2119 sentence in the protocol sections
  (Architecture through Versioning and Conformance in the core; the Peer
  Directory, the Fleet Roster and the peer-origin profile in the companion)
  has a class in its draft's `coverage.toml` (fixture, operational, informative). The 128 sentences
  present at the switch were an unclassified **baseline**; every one has
  since been classified. Never add a new unclassified entry. `--emit` prints
  stubs for new sentences. The companion has its own `peer/coverage.toml`, which holds the
  sentences of the Peer Directory, the Fleet Roster and the peer-origin
  profile; the check refuses a baseline entry there.
- `fixtures/validate.py`: the conformance suite.

`tools/normdiff.py` is not a gate. It lists the normative sentences added,
removed or changed against a git ref, and CI writes it to every PR's summary.
It is what a reviewer reads instead of the XML diff.

### Toolchain requirement

| tool | version | used for |
|---|---|---|
| xml2rfc | **3.34.1** exactly | rendering `.txt`, `.html`, `.pdf` |
| Python | ≥ 3.11 | the gates (`tomllib`) |
| weasyprint | 63.1 | only `make pdf` / `make formats` |

The repository states the requirement and does not install it.
`tools/preflight.sh` checks the artifact, never the mechanism. On a Mac,
`tools/install-macos-brew.sh` is an optional helper. kramdown-rfc and Ruby are
no longer needed.

## 4. Never transmit anything

- `xml2rfc` is always called with `--no-network`, and never through `kdrfc`,
  which silently POSTs the XML to `https://author-tools.ietf.org/api/render/`
  when it cannot find a local `xml2rfc`.
- The build needs no network: every reference is inlined in the source, and
  `bib/` holds RFC `<reference>` entries to copy in when adding a citation.
- `make -C draft diff` compares renderings **locally**. Submitting, or using
  IETF Author Tools, is the document owner's decision, and nothing here does it.

## 5. What is committed, and what is not

- **Committed:** `draft-amap.xml` (the core source), `dist/draft-rapp-ammp-01.xml`
  (its copy) and `.txt`; `peer/draft-ammp-peer.xml` (the companion source),
  `dist/draft-rapp-ammp-peer-00.xml` (its copy) and `.txt`; each draft's
  `coverage.toml` and `fixtures.toml`, and the companion's `examples/`;
  `bib/`. `make check` fails if `dist/` holds any other `.xml` or `.txt`.
- **Gitignored:** `dist/*.html` and `dist/*.pdf`.
- **Never written by the build:** `schemas/`, `fixtures/`, `spec/`.

## 6. Counsel gates before this draft may be submitted anywhere

**Counsel approved publication on 2026-09-17** — this repository, the local
router, and the Claude Code connector, plus taking AMAP to the IETF. Other
Proofpoint products are explicitly out of scope and remain unpublished.

**Posted, 2026-10-22: `draft-rapp-ammp-00` is an active individual
Internet-Draft** (<https://datatracker.ietf.org/doc/draft-rapp-ammp/>), with
no stream assigned yet. The paragraphs below are the history up to that
point. The companion draft carries the core's front matter as it stands; its
own counsel review is deferred until it is to be posted.

**Status, 2026-09-24: the operator confirmed that counsel's gates are clear.**
The front matter carries `ipr="trust200902"` and `submissionType="independent"`,
and both authors' email addresses. The draft is ready for submission and **has
not been submitted.** The history of each gate is kept below, because each was
a binding legal statement rather than an editorial choice.

**CONFIRMED, 2026-10-21: `submissionType="IETF"` and `category="std"`.** The
editor's review (2026-10-02) had set those two values (Intended status:
Standards Track) in place of `independent` and `info`; the IETF stream is the
one that leads to Dispatch, a BoF and a working group, which is the path the
editor proposes. The owner confirmed both values on 2026-10-21, in session, and
the editor submitted the -00 on that basis. The IANA change controller in
the draft reads `IETF` accordingly. They remain rights statements: any later
change is the owner's, not an editorial choice.

- **`ipr`**: settled 2026-09-21 as `trust200902` (below).
- **`submissionType`**: `IETF`, confirmed 2026-10-21 (above). It was
  `independent` (the Independent Submissions Editor) from 2026-09-24 until the
  editor proposed `IETF` on 2026-09-27; the full BCP 78 grant made either
  possible.

Separately and independently, **BCP 79 (RFC 8179) imposes a patent-disclosure
obligation** on contributors: patents or applications known to be potentially
essential to the technology must be disclosed to the IETF. That obligation is
not satisfied by choosing an `ipr` value, and the original hold on this work
was described as "pending patent counsel" — so it is the question most likely
to matter here. It is being put to counsel.

Settled:

- **Author affiliation is included** (`Proofpoint, Inc.`), per the approval.
- **The draft name** is `draft-rapp-ammp-00`, the Agent Mediated Messaging
  Protocol (renamed from AMAP, the Agent Mailbox Access Protocol, on
  2026-10-18, before first submission; the `draft-<author>-<topic>` form is the
  editor's, 2026-09-27). Confirm it against datatracker before submission —
  both earlier names collided with existing work. The repository and the
  source file `draft-amap.xml` keep their names for now; the header fields of
  the peer-origin profile are `AMMP-Peer-*` from draft-rapp-ammp-peer-00.
- **The date is pinned literally** (not derived from git) and must be bumped
  by hand when the content changes meaningfully — an Internet-Draft's date is
  a meaningful, deliberate signal, not a build artifact.

None of this directory's tooling uploads, submits, or posts anything (see §4),
so building here carries no publication risk by itself.

### `ipr` — SETTLED 2026-09-21: `trust200902`

Proposed by the standards contact in a chat with counsel and agreed without
disagreement. It is the least restrictive of the four variants: the full BCP 78
grant. `noModificationTrust200902`, `noDerivativesTrust200902` and
`pre5378Trust200902` were considered and rejected for a concrete reason — the
derivative-works grant is what allows a working group to ADOPT AND EDIT the
draft, so withholding it would make the document unadoptable and defeat the
point of taking it to the IETF.

**Setting it changed the rendered document substantively.** Under `ipr: none`
xml2rfc emitted no boilerplate. Under a real value it emits the true "Status of
This Memo" (*"This Internet-Draft is submitted in full conformance with the
provisions of BCP 78 and BCP 79"*), a Copyright Notice assigning to the IETF
Trust, an expiry date, and an `Internet-Draft` page header — and it collided
with our hand-written note of the same name, which had to be renamed to
`note_About_This_Draft`. **The document now asserts it is an Internet-Draft
submitted under BCP 78/79. Nothing has been submitted anywhere.** That gap
closes when it is filed, and not before.
**Update, 2026-10-22:** the gap is closed. The -00 was posted that day.

### The second author's email — settled

`T. Adams` was added to the author block on the operator's instruction, and the
author block now carries an email address for each author. The rule that
governed it still holds for any future author: an RFC author block publishes a
working address permanently, as the contact of record for IPR correspondence
under BCP 78/79, so it is the address the author states, never one inferred from
a colleague's address pattern.

Adding a co-author is itself a rights act, not an editorial one: each listed
author makes the BCP 78/79 disclosure commitments. Worth confirming with counsel
in the same pass that settles `ipr` and `submissiontype` rather than separately.
