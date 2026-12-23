# Step 16: Bound identifier lengths (#46) (plan)

The step can be planned as briefed. It changes no decision in
`revision/DESIGN.md` section 2: it is the first wire change of Stage 3, which
D11 provides for, and it leaves `contract_version` at `"2"` as the Stage 3
conventions require. It is an `operator` step, so the pull request stops for
the editor.

**The brief asks the editor to choose before anything is implemented.** The
limits and the arithmetic are in section 0, "Questions for the editor", with a
recommendation for each. **This plan recommends one limit, 64 characters, for
both `req_id` and `notice_id`, stated in one normative sentence in Volume
Layout, "Obligations", and pinned by `maxLength: 64` in the four schemas that
carry those identifiers.** Sections 1 to 9 implement the recommendations. Each
question in section 0 says what changes under its other options.

Three places where this plan departs from the letter of the brief, all in
section 8: the `content_ref` prefix is bounded through its existing binding to
`notice_id` rather than by a `maxLength` of its own (a separate keyword could
never be shown to fail on its own; Q3); the `outbound/ext/<name>/` segment has
no fixture, because no document carries it; and the browser validator in
`site/` gets `maxLength` too, or it stops agreeing with the gate.

## 0. Questions for the editor

### 0.1 The arithmetic

Every name the Volume Layout builds from an identifier, with the affixes the
layout adds (octets; the identifiers are ASCII by their schema patterns, so a
character is an octet):

| Name built from the identifier | Affix octets | With a `<name>.tmp` sibling | At 64 | At 64, `.tmp` |
|---|---|---|---|---|
| `outbound/req-<id>.json`, `outbound/processed/req-<id>.json` | 9 (`req-`, `.json`) | 13 | 73 | 77 |
| `outbound/req-<id>.attachments/` | 16 (`req-`, `.attachments`) | 20 | 80 | **84** |
| `outbound/results/<id>.json` | 5 (`.json`) | 9 | 69 | 73 |
| `inbound/notices/notice-<id>.json`, `inbound/messages/notice-<id>.json` (and `peer/`) | 12 (`notice-`, `.json`) | 16 | 76 | 80 |
| `inbound/notices/<notice-id>.attachments/` (and `peer/`) | 12 (`.attachments`) | 16 | 76 | 80 |
| `outbound/ext/<name>/` (already 1 to 64 in prose) | 0 | 4 | 64 | 68 |

The longest fixed affix is 20 octets (`req-` + `.attachments` + `.tmp`). The
draft does not fix a `.tmp` sibling's name beyond its suffix, and
`IMPLEMENTING.md` section 7.1 suggests unpredictable `.tmp` names and writer
prefixes, so a writer adds its own octets on top. With a limit of L, what is
left under a 255-octet file name for those is `255 - (L + 20)`:

| L | Longest fixed name | Left for a writer's `.tmp` naming | Holds |
|---|---|---|---|
| **64** (recommended) | 84 | **171** | 256-bit hex (64), base64url of 256 bits (43), a UUID (36), 128-bit hex (32), a writer prefix plus 128-bit hex (`w1.` + 32 = 35), the fixtures' `1721457600000000003-4242` (24) |
| 128 | 148 | 107 | the above, and two concatenated 256-bit-hex values plus a separator (129 would not) |
| 200 | 220 | 35 | anything; a `.<final-name>.<32 hex>.tmp` scheme (39 extra) no longer fits |
| 235 | 255 | 0 | the maximum; any `.tmp` name longer than `<name>.tmp` fails |

Facts checked: `getconf NAME_MAX` is 255 here; ext4, XFS and btrfs use 255
octets. From memory, not checked (no network): eCryptfs with filename
encryption allows about 143 octets, which a limit of 64 fits (84) and 128 does
not (148).

Every identifier in the suite today is well under 64: the longest `notice_id`
is 33 characters (`invalid/peer-notice-id-trailing-newline.json`), the longest
`req_id` 16 (`invalid/request-traversal-reqid.json`), so no fixture changes its
result.

### 0.2 Q1: the limit

- **A (recommended): 64 for both.** The same number the draft already uses
  for `outbound/ext/<name>` ("1 to 64 characters") and the companion's schemas
  use for `key_id` and `policy_code` (`{0,63}`). It holds a 256-bit hex value
  and leaves 171 octets for `.tmp` naming.
- B: 128 for both. More room for composed identifiers; 107 octets left.
- C: different limits for `req_id` and `notice_id`. Nothing in the arithmetic
  asks for it (the worst case, 84, is a `req_id` name), and it makes two
  numbers to remember.

Under B, replace 64 by 128 everywhere in this plan; the fixture ids are
`("0123456789abcdef" * 16)[:N]` and that plus `"0"`; the octets in the
`IMPLEMENTING.md` paragraph become 144, 148 and 107. The sentence's coverage id
changes (take it from `check_coverage.py --emit`).

### 0.3 Q2: how and where the draft states it

- **A (recommended): one sentence with MUST, in `sec-4-1`, "Filename
  identifiers are the authority for paths"**, directly after "The Runtime
  derives identifiers from the validated filename, on a restricted character
  set.":

  > A `req_id` or `notice_id` MUST be at most 64 characters long, so that
  > every name this layout builds from it, a `.tmp` sibling included, fits in
  > a file name of 255 octets.

  Why there: it is the paragraph that makes these identifiers path
  components, it covers both identifiers in one place, and it is in section 4,
  whose obligations on `inbound/` the companion applies to `peer/` unchanged
  (companion `sec-peer-tree`: "Every obligation on `inbound/` in AMMP section 4
  applies to `peer/` unchanged"), so the peer tree needs no sentence of its
  own. Why a keyword: both sides must share the number (a Runtime rejects a
  longer `req_id`; a Connector drops a Notice with a longer `notice_id` under
  the drop rule), the `ext/<name>` bound beside it is stated with MUST, and
  `normdiff.py`, which is what reviewers read, shows only keyword sentences. A
  keyword-free bound would reach the wire without appearing in any normative
  diff. The sentence is classified `fixture` with the eight new fixtures.
- B: keyword-free sentences where each identifier is described: in the
  `req_id` bullet of `sec-5-1`, and in a new `notice_id` bullet in `sec-7-1`
  (the draft has no `notice_id` bullet today), plus one in the companion's
  `sec-peer-tree` for the peer tree. No ledger row and no coverage entry; the
  schemas carry the requirement. Three sentences instead of one, and invisible
  to `normdiff.py`.

The brief says "where the identifier is defined". Neither identifier has a
defining sentence in the draft: the character sets live only in the schemas,
and `sec-11-1` says "The schemas pin `notice_id` and `req_id` to character
sets safe as path components". Option A puts the limit beside the rule that
makes them path components; that is the nearest thing to a definition, and it
is stated once.

### 0.4 Q3: the `content_ref` prefix

`content_ref` is never a path: `sec-7-2` says a consumer "MUST derive the path
from the enclosing `notice_id` and the index, and MUST NOT use the
`content_ref` text as the path", and its prefix MUST equal the enclosing
`notice_id` (`sec-7-2`; checked by `_check_content_ref_index_binding` and by
the drop rule's second check). So once `notice_id` is bounded, the prefix is.

- **A (recommended): no keyword on `content_ref`.** The at-limit fixtures
  carry a `content_ref` whose prefix is the 64-character `notice_id` (it
  passes), and the over-limit fixtures carry one whose prefix is the
  65-character `notice_id` (the binding holds, so the only error is
  `notice_id`'s `maxLength`). That pins the prefix at the limit and one over.
- B: also bound the prefix in `content_ref`'s pattern
  (`^[A-Za-z0-9_.-]{1,64}\.attachments/(0|[1-9][0-9]*)(?!\n)$`), so that a
  validator that runs only the schema, without the binding check, bounds it
  too. No fixture can show that bound failing on its own: with the binding
  holding, a prefix over 64 means a `notice_id` over 64, which already fails.
  Three schema patterns change (deliver-notice, inbound-message, peer-notice).
- C: `maxLength` on the whole `content_ref`. It would also bound the ordinal's
  digits, which the draft leaves unbounded, and it has the same fixture
  problem as B.

### 0.5 Q4: the Result's `req_id`

`result.schema.json`'s `req_id` has `minLength: 1` and no pattern. The Result
is Runtime-authored and echoes the request's identifier; the Runtime names
`results/<id>.json` from the request's validated filename, not from this
member.

- **A (recommended): leave it.** The brief's subject is the identifier as a
  path component on the producer side, which the submit-request schema bounds.
- B: add `maxLength: 64` there too, with a `result-*` pair of fixtures. If the
  editor wants this, the member probably also wants the `req_id` pattern,
  which it has never had; that is a wider change than this step.

### 0.6 Q5: the peer message id

The companion lets a Runtime "on a single host" make the `notice_id` equal to
the peer message id (`sec-peer-tree`, "The placer mints `notice_id`"). The
peer message id (`message.id`, `in_reply_to`, `references[]` on a Peer
Notice; `id`, `in_reply_to`, `about` and `derived_from[]` in statements and
Control Notices) has a character set but no length.

- **A (recommended): leave the peer ids unbounded.** A Runtime that uses the
  permission must still emit a Peer Notice valid against the peer-notice
  schema (companion `sec-peer-conformance`), so it can do so only for an id
  of at most 64 characters; the ids the companion describes (32 hexadecimal
  characters, or base64url of at least 128 bits) are all shorter. Between
  hosts the receiving Runtime mints the `notice_id`, so the peer id never
  becomes a path there.
- B: bound every peer id at 64 too, as "the `notice_id` character set and
  length". About eight schema properties in three companion schemas, a pair
  of fixtures for each, and a companion sentence with a ledger row.

### 0.7 Q6: room in the changes appendix

The core's changes appendix is at 599 of 600 words. This plan's entry costs
10 words, and it rewrites the appendix's opening sentence "None of the changes
below alters the wire", which this step makes false. To fit, it shortens two
existing entries by 11 words (section 4.6). Measured on a scratch render: 600.

Steps 17 to 21 each need an entry too, and each will be wire-changing. The
editor may want to decide now whether the Stage 3 entries share one "Wire
changes" bullet, or whether the cap moves for Stage 3; the Stage 3 conventions
say a step that cannot fit stops and asks.

## 1. Outcome

When the step is done:

- `req_id` (submit-request) and `notice_id` (deliver-notice, inbound-message,
  peer-notice) carry `"maxLength": 64`. No other schema keyword changes.
- `fixtures/validate.py` implements `maxLength` (code points, as `len()`
  counts them and JSON Schema specifies), and so does the browser validator in
  `site/assets/validator.js`, which is a port of it.
- Eight new fixtures: for each of the four schemas, one `valid/` fixture whose
  identifier is exactly 64 characters and one `invalid/` fixture whose
  identifier is 65, failing with exactly one error, the `maxLength` one. The
  notice, message and peer pairs carry a `content_ref` bound to that
  identifier. The suite is 129 fixtures: 46 valid, 83 invalid.
- The core states the limit once, in `sec-4-1` (one `add` row, 16-1, classed
  `fixture`). Its changes appendix says identifier lengths are the one change
  to the wire so far; the companion's "Changes" says the peer-notice schema
  follows.
- `IMPLEMENTING.md` section 7.1 says how many octets the limit leaves for
  `.tmp` names, and section 10.2 lists `maxLength`.
- Counts and keyword lists follow in README, CLAUDE.md, CONTRIBUTING.md, both
  drafts' Conformance Suite appendices, and the site (rebuilt into `docs/`).

## 2. Findings

What was checked, and how.

1. **The gate is green at the base.** `python3 fixtures/validate.py`: "121
   fixtures checked, 0 unexpected" and "114 signed peer cases and 10 MIME
   cases checked, RFC 8032 vectors ok, 0 unexpected". Base word counts: core
   19,039 (`wc -w dist/draft-rapp-ammp-01.txt`), companion 19,784; core
   changes appendix 599 by the awk command of section 7.
2. **`validate.py` ignores `maxLength` today.** Its `validate()` string branch
   (lines 247 to 251) handles `minLength` and `pattern` only. A `maxLength` in
   a schema would be silently ignored and every over-limit fixture would pass
   (CLAUDE.md: "a schema keyword outside that list will be silently
   ignored"). The fix is two lines after the `minLength` check; the error
   text "`{path}: longer than maxLength {n}`" mirrors "shorter than
   minLength". `len()` on a Python `str` counts code points, which is what
   JSON Schema's `maxLength` counts.
3. **The validator reports every error, so "because of maxLength" is
   checkable.** `check_document()` returns the full error list (schema errors,
   then the post-checks). The gate's own output prints only the error count,
   so the verifier must call `check_document` directly (section 7).
4. **Prototype.** I applied the whole change to a copy of the tree made with
   `git archive HEAD` in the scratchpad (not this checkout) and ran it:
   - each over-limit fixture's error list is exactly one entry,
     `$.req_id: longer than maxLength 64` or
     `$.notice_id: longer than maxLength 64`; each at-limit fixture's list is
     empty;
   - `validate.py`: "129 fixtures checked, 0 unexpected", signed cases
     unchanged;
   - `make -C draft` (after `make -C draft sync`): both `check_render: OK`;
     core coverage "93 normative sentences in scope: 25 fixture, 3
     informative, 65 operational, 0 unclassified" (base 92: 24, 3, 65, 0);
     companion "159 … 63 fixture, 6 informative, 90 operational, 0
     unclassified" (unchanged); `make -C draft reproducible` identical;
   - the new sentence's coverage id is **`41dda873035e`**, with the text in
     section 4.1;
   - words: core 19,078, companion 19,839, core changes appendix **600**;
   - site: `node site/tools/test_validator.mjs` printed "browser validator:
     129 fixtures checked, 0 unexpected" and "AGREE";
     `python3 site/build_site.py --check` "docs/ matches site/".
5. **`_check_content_ref_index_binding` and the "exactly one" claim.** The
   over-limit notice, message and peer fixtures keep their binding (prefix =
   their own 65-character `notice_id`), so they fail only on `maxLength`.
   The core's `app-h` says "Exactly one invalid `notice-*` fixture, and its
   `peer-*` counterpart, is schema-valid and fails only the second
   post-check": still true in the prototype (only
   `notice-attachment-ref-index-mismatch.json` and
   `peer-attachment-ref-index-mismatch.json` are schema-valid among invalid
   `notice-*` and `peer-*`).
6. **`sync_sources.py` writes the schema blocks.** The four schemas are shown
   in the core's appendices A, C, D and the companion's appendix A; `make -C
   draft sync` rewrote and folded them; nothing else in the drafts needed a
   hand edit for the keyword.
7. **`check_render.py --roster` checks only the first roster sentence.** It
   matches "N fixtures — V valid and I invalid" against the fixtures whose
   prefix the draft owns (`drafts.ROSTER_PREFIXES`: core `identity`,
   `message`, `notice`, `request`, `result`; companion `control`,
   `directory`, `peer`, `roster`, `statement`). The core's "the rest of the
   121" is **not** checked, and neither is the companion's per-fixture table
   in its `app-h`: both are edited by hand (section 4).
8. **The browser validator.** `site/assets/validator.js` is a line-for-line
   port of `validate.py` and has no `maxLength`; `site/tools/test_validator.mjs`
   runs every fixture through it and compares with `validate.py`. Without the
   port change it would accept the four over-limit fixtures and print
   DISAGREE, and the site's validator page would be wrong in saying it "gives
   the same verdict". `node` is installed (`/usr/bin/node`). The embedded
   schemas, `site/assets/validator-schemas.js`, were last regenerated at the
   -00 (its descriptions still say "AMAP, section"); regenerating them in this
   step also brings the descriptions up to date. That is expected, not a
   separate change.
9. **The site fills counts at build time.** `build_site.py`'s `counts()`
   replaces `{{FIXTURES}}` and friends from disk. One use is wrong once the
   count moves: `site/src/status.html`'s "-00" card says the -00 was "posted
   on 22 October 2026, with {{FIXTURES}} conformance fixtures". The -00 had
   121; the placeholder would make it say 129. It becomes the literal `121`.
   `build_site.py --check` is not in CI, but step 11 rebuilt `docs/` after a
   schema change, and CLAUDE.md asks for it; the rebuilt `docs/` changes 10
   files (four schema copies, the two validator scripts, and the index,
   glossary, implementers and validator pages).
10. **The companion inherits the sentence.** Companion `sec-peer-tree` applies
    every obligation on `inbound/` in core section 4 to `peer/`, so a `sec-4-1`
    sentence covers Peer Notices with no companion prose. The peer-notice
    schema needs its own `maxLength`, since it has its own `notice_id`.
11. **`outbound/ext/<name>/` is fine as it is.** `sec-4-1` already says "1 to
    64 characters"; 64 plus a `.tmp` suffix is 68 octets. No document carries
    the name, so no schema keyword or fixture can pin it.
12. **Not in scope, reported.** (a) `<agent-id>/` is a path component with no
    length and, in `submit-request` and `binding-record`, no path-safe
    character set; the Runtime creates that directory from its own
    configuration, so the filesystem bounds it, but its character set is a
    gap worth an issue. (b) `result.schema.json`'s `req_id` has no pattern
    (Q4). (c) The reference receiver in `fixtures/peer-signed/check_cases.py`
    mints `notice_id` as `n<k>-<statement id>`, which would exceed 64 for a
    statement id over about 60 characters; it never validates that value
    against the peer-notice schema and every case's id is short, so nothing
    fails. None of these is changed by this step.
13. **Dead ends.** Do not try to give the over-limit notice fixtures a
    `content_ref` whose prefix differs from `notice_id`: that adds the binding
    error and the fixture no longer fails "because of `maxLength`". Do not
    hand-edit the JSON blocks in either draft; run `make -C draft sync`. Do
    not reuse `json.dumps` output blindly if it reformats a fixture you copied
    from; formatting is free, but keep each fixture's other values identical
    to its base so that the only difference is the identifier.

## 3. Files

| File | Change |
|---|---|
| `schemas/submit-request.schema.json` | `req_id`: add `"maxLength": 64` |
| `schemas/deliver-notice.schema.json` | `notice_id`: add `"maxLength": 64` |
| `schemas/inbound-message.schema.json` | `notice_id`: add `"maxLength": 64` |
| `schemas/peer-notice.schema.json` | `notice_id`: add `"maxLength": 64` |
| `fixtures/validate.py` | implement `maxLength`; docstring keyword list |
| `fixtures/valid/request-reqid-max-length.json` (new) | `req_id` at 64 |
| `fixtures/invalid/request-reqid-too-long.json` (new) | `req_id` at 65 |
| `fixtures/valid/notice-notice-id-max-length.json` (new) | `notice_id` at 64, with `content_ref` |
| `fixtures/invalid/notice-notice-id-too-long.json` (new) | `notice_id` at 65, with `content_ref` |
| `fixtures/valid/message-notice-id-max-length.json` (new) | `notice_id` at 64, with `content_ref` |
| `fixtures/invalid/message-notice-id-too-long.json` (new) | `notice_id` at 65, with `content_ref` |
| `fixtures/valid/peer-notice-id-max-length.json` (new) | `notice_id` at 64, with `content_ref` |
| `fixtures/invalid/peer-notice-id-too-long.json` (new) | `notice_id` at 65, with `content_ref` |
| `draft/draft-amap.xml` | the `sec-4-1` sentence; `app-h` roster; changes appendix; schema blocks (by `make -C draft sync`) |
| `draft/coverage.toml` | one `fixture` entry for the new sentence |
| `draft/peer/draft-ammp-peer.xml` | `app-h` roster and table rows; "Changes" entry; schema block (by sync) |
| `dist/*` | regenerated by `make -C draft`, never edited |
| `IMPLEMENTING.md` | section 7.1 paragraph; section 10.2 keyword list |
| `revision/ledger.md` | row 16-1 |
| `README.md`, `CLAUDE.md`, `CONTRIBUTING.md` | fixture counts; CLAUDE.md's keyword list |
| `site/assets/validator.js` | implement `maxLength`; port note |
| `site/assets/validator-schemas.js` | regenerated by `node site/tools/gen_validator_schemas.mjs` |
| `site/src/status.html` | the -00 card's count becomes the literal 121 |
| `docs/*` | regenerated by `python3 site/build_site.py`, never edited |

Not touched: `spec/` (frozen), `draft/fixtures.toml` (no fixture is shown
inline), `draft/peer/coverage.toml` (no companion normative sentence changes),
`CONFORMANCE.md` and `draft/README.md` (no count or keyword list in them;
`grep -n "121\|minLength"` finds nothing), `WORKFLOWS.md`, `.github/`,
`.claude/`, `revision/COUNT.jsonl` (the orchestrator's).

## 4. Text changes

The text below implements the recommendations (Q1 to Q5 option A). Under
other answers, see section 0.

### 4.1 Core `sec-4-1` ("Obligations"), "Filename identifiers are the authority for paths"

Current:

```xml
        <t><strong>Filename identifiers are the authority for paths.</strong> An identifier taken
from a file's <em>contents</em> MUST NOT determine a write path. The Runtime derives identifiers
from the validated filename, on a restricted character set.</t>
```

Append one sentence before `</t>`, so the paragraph ends:

```xml
from the validated filename, on a restricted character set. A
<tt>req_id</tt> or <tt>notice_id</tt> MUST be at most 64 characters long, so
that every name this layout builds from it, a <tt>.tmp</tt> sibling included,
fits in a file name of 255 octets.</t>
```

Rendered, `check_coverage.py` keys it as `41dda873035e` with the text "A req_id
or notice_id MUST be at most 64 characters long, so that every name this layout
builds from it, a .tmp sibling included, fits in a file name of 255 octets."
The existing sentence "An identifier taken from a file's contents MUST NOT
determine a write path." keeps its key; confirm with normdiff (section 7).

No other core section changes: `sec-5-1`'s `req_id` bullet, `sec-7-1`,
`sec-7-2` (the `content_ref` binding) and `sec-11-1` stay as they are.

### 4.2 Core `app-h` ("Conformance Suite")

```xml
<strong>59 fixtures — 21 valid and 38 invalid</strong>; the fixtures of the
companion document <xref target="AMMP-PEER"/> make up the rest of the 121.</t>
```

becomes

```xml
<strong>65 fixtures — 24 valid and 41 invalid</strong>; the fixtures of the
companion document <xref target="AMMP-PEER"/> make up the rest of the 129.</t>
```

### 4.3 Companion `app-h` ("Conformance Suite")

- `<strong>62 fixtures — 21 valid and 41 invalid</strong>.` becomes
  `<strong>64 fixtures — 22 valid and 42 invalid</strong>.`
- The table gets two rows in the existing format (each row is a `<tr>` with
  two `<td align="left">` cells holding `<tt>` text, as the neighbours):
  `valid/peer-notice-id-max-length.json` | `peer-notice.schema.json`, between
  the rows for `valid/peer-minimal.json` and `valid/peer-result.json`; and
  `invalid/peer-notice-id-too-long.json` | `peer-notice.schema.json`, between
  `invalid/peer-message-id-encoded.json` and
  `invalid/peer-notice-id-trailing-newline.json`.

### 4.4 Companion `app-history` ("Changes")

Insert a bullet before the one that begins
`<t><strong>Schema descriptions.</strong>`:

```xml
        <li>
          <t><strong>Identifier length.</strong> A Peer Notice's
<tt>notice_id</tt> is at most 64 characters, as
<xref target="AMMP" section="4.1" relative="#sec-4-1"/> now requires of every
<tt>notice_id</tt>, and the peer-notice schema (<xref target="app-f"/>) says
so.</t>
        </li>
```

The companion's changes appendix has no word cap. `check_render.py --core`
checks that "4.1" is the core's number for `sec-4-1`; it was in the prototype.

### 4.5 Schemas

Add `"maxLength": 64` and nothing else:

- `submit-request.schema.json`, in `req_id`, on its own line after
  `"minLength": 1,` (the member is written one keyword per line);
- `deliver-notice.schema.json`, `inbound-message.schema.json`,
  `peer-notice.schema.json`: in the one-line `notice_id` member, between
  `"minLength": 1,` and `"pattern"`, giving
  `"notice_id": { "type": "string", "minLength": 1, "maxLength": 64, "pattern": "^[A-Za-z0-9_][A-Za-z0-9_.-]*(?!\\n)$" },`.

No description changes. Then `make -C draft sync`.

### 4.6 Core `app-history` ("Changes since draft-rapp-ammp-00")

Four edits; measured together at 600 words in the prototype.

1. Opening paragraph: `3.1.0. That history, with the reasons for several
   rules,` + newline + `is in` becomes `3.1.0. That history is in` (-6 words).
2. Same paragraph: `None of the changes below alters the wire: <tt>contract_version</tt> is still`
   + newline + `<tt>"2"</tt>.` becomes
   `Only the limit on identifier lengths changes the wire; <tt>contract_version</tt> is still`
   + newline + `<tt>"2"</tt>.` (same length). Steps 17 to 21 will rewrite this
   sentence again.
3. "Conformance" bullet: `its table of fixture names,` + newline +
   `which the filename prefixes determine, is gone.` becomes
   `its table of fixture names` + newline + `is gone.` (-5 words).
4. "Three gaps closed" bullet becomes "Four gaps closed", and its last clause
   changes from `DNS (<xref target="sec-11-7"/>), or where a Connector, …
   (<xref target="sec-5-1"/>).` to:

   ```xml
   DNS (<xref target="sec-11-7"/>), where a Connector, which cannot read the
   Binding Record, learns its <tt>agent_id</tt> and address
   (<xref target="sec-5-1"/>), or how long a <tt>req_id</tt> or
   <tt>notice_id</tt> may be (<xref target="sec-4-1"/>).</t>
   ```

   (+10 words).

If the measured total is over 600, report the number in the pull request and
stop; do not cut the new clause, and do not cut another entry's reason without
the editor (Q6).

### 4.7 Fixtures

Each new fixture is a copy of an existing valid fixture with only the
identifier (and the `content_ref` built from it) changed. Let
`ID64 = "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef"`
(64 characters) and `ID65 = ID64 + "0"`.

| New fixture | Copy of | Changes |
|---|---|---|
| `valid/request-reqid-max-length.json` | `valid/request-minimal.json` | `req_id` = ID64 |
| `invalid/request-reqid-too-long.json` | `valid/request-minimal.json` | `req_id` = ID65 |
| `valid/notice-notice-id-max-length.json` | `valid/notice-attachment-clean-ref.json` | `notice_id` = ID64; `message.attachments[0].content_ref` = ID64 + `.attachments/0` |
| `invalid/notice-notice-id-too-long.json` | `valid/notice-attachment-clean-ref.json` | `notice_id` = ID65; `content_ref` = ID65 + `.attachments/0` |
| `valid/message-notice-id-max-length.json` | `valid/message-clean.json` | `notice_id` = ID64; replace its one attachment with `{ "filename": "report.pdf", "media_type": "application/pdf", "size_bytes": 48213, "sha256": "04c22051bc3f76bc44b952d9fdd3e59214662e7b3fd8a84b89de09352aeb2264", "disposition": "clean", "content_ref": ID64 + ".attachments/0" }` |
| `invalid/message-notice-id-too-long.json` | `valid/message-clean.json` | as the line above, with ID65 |
| `valid/peer-notice-id-max-length.json` | `valid/peer-attachment-clean-ref.json` | `notice_id` = ID64; `content_ref` = ID64 + `.attachments/0`; `message.id` unchanged |
| `invalid/peer-notice-id-too-long.json` | `valid/peer-attachment-clean-ref.json` | `notice_id` = ID65; `content_ref` = ID65 + `.attachments/0` |

`contract_version` stays `"2"` in all of them (step 21 changes every fixture).

### 4.8 `fixtures/validate.py`

- In `validate()`, after the `minLength` check in the `isinstance(value, str)`
  branch:

  ```python
          if "maxLength" in schema and len(value) > schema["maxLength"]:
              errs.append(f"{path}: longer than maxLength {schema['maxLength']}")
  ```

- Module docstring, "Supported schema keywords": `type, const, enum,
  minLength, maxLength, pattern, minItems, …`.

### 4.9 `IMPLEMENTING.md`

- Section 7.1: add `"Filename identifiers are the authority for paths"` to the
  quoted "Obligations" items in its *Serves:* line, and add at the end of the
  section (after the paragraph ending "is not stalled by it."):

  > **Names within the file-name limit.** The draft limits a `req_id` and a
  > `notice_id` to 64 characters. The longest name the layout builds from one
  > is a request's Sidecar directory, `req-<id>.attachments`: 80 octets at that
  > limit, or 84 with a `.tmp` suffix. A file name of 255 octets, the limit of
  > common filesystems, then leaves 171 octets for whatever a writer adds to
  > its `.tmp` names, such as a random part or a writer prefix.

  No uppercase BCP 14 keyword (CLAUDE.md). Section numbers do not change.
- Section 10.2, the keyword list: insert `maxLength` after `minLength`.

### 4.10 Counts and lists elsewhere

- `README.md` line 27: "**121 fixtures**" becomes "**129 fixtures**".
- `CLAUDE.md`: the version table's two rows ("**121 fixtures**" and "**121
  fixtures (42 valid, 79 invalid), 0 unexpected**" become 129, and 46 valid,
  83 invalid); "Verified: `121 fixtures checked, 0 unexpected.`" becomes 129;
  the keyword list under "Running the gate" gains `maxLength` after
  `minLength`.
- `CONTRIBUTING.md` line 36: `# 121 fixtures checked, 0 unexpected.` becomes
  129.

### 4.11 Site

- `site/assets/validator.js`: after the `minLength` line in the string branch,

  ```js
        if (has(schema, "maxLength") && Array.from(value).length > schema.maxLength)
          errs.push(path + ": longer than maxLength " + schema.maxLength);
  ```

  and in the port notes, "minLength counts code points" becomes "minLength and
  maxLength count code points".
- `node site/tools/gen_validator_schemas.mjs`, then
  `node site/tools/test_validator.mjs` (must print AGREE).
- `site/src/status.html`: in the "-00" card, `with {{FIXTURES}} conformance
  fixtures` becomes `with 121 conformance fixtures`.
- `python3 site/build_site.py`, then `--check`.

### 4.12 `draft/coverage.toml`

Append (the id is the one `check_coverage.py --emit` prints; it was
`41dda873035e` in the prototype):

```toml
[[sentence]]
id = "41dda873035e"
section = "sec-4-1"
class = "fixture"
fixtures = ["valid/request-reqid-max-length.json", "invalid/request-reqid-too-long.json", "valid/notice-notice-id-max-length.json", "invalid/notice-notice-id-too-long.json", "valid/message-notice-id-max-length.json", "invalid/message-notice-id-too-long.json", "valid/peer-notice-id-max-length.json", "invalid/peer-notice-id-too-long.json"]
note = "maxLength 64 on req_id (submit-request) and notice_id (deliver-notice, inbound-message, peer-notice): each pair is one fixture at the limit and one over, which fails only on maxLength. The notice, message and peer pairs carry a content_ref bound to the identifier, so they pin content_ref's prefix too (sec-7-2). The 255-octet arithmetic, which no document shows, is in IMPLEMENTING.md section 7.1. Added in step 16."
text = "A req_id or notice_id MUST be at most 64 characters long, so that every name this layout builds from it, a .tmp sibling included, fits in a file name of 255 octets."
```

## 5. Proposed ledger

The step adds one normative sentence and changes no other. Row for
`revision/ledger.md`, appended after 15-1:

| Id | Section (anchor) | -00 sentence (start) | Outcome | New text, or where the property is stated | Mechanism now lives |
|---|---|---|---|---|---|
| 16-1 | `sec-4-1` ("Filename identifiers are the authority for paths") | (new; no -00 sentence) | add | "A req_id or notice_id MUST be at most 64 characters long, so that every name this layout builds from it, a .tmp sibling included, fits in a file name of 255 octets." (`41dda873035e`). Interoperability: both sides must use the same number. A Runtime rejects a request whose `req_id` is longer and a Connector drops a Notice whose `notice_id` is longer (schema validation; the drop rule of `sec-7-1`), and without a shared bound one side can create a name the other cannot extend: a Runtime could find it cannot write the Result, the archived request or a `.tmp` sibling once a 255-octet file name is exceeded (#46). Pinned by `maxLength: 64` in the submit-request, deliver-notice, inbound-message and peer-notice schemas; the peer tree takes the sentence through the companion's `sec-peer-tree`. The `content_ref` prefix is bounded through its binding to `notice_id` (`sec-7-2`). Classified `fixture` in `draft/coverage.toml` with the eight new fixtures. Editor: plan 0.2 to 0.4 | `IMPLEMENTING.md` section 7.1 (the octets left for `.tmp` names) |

Every other normative sentence in the sections the step touches (`sec-4-1`,
`app-h`, the changes appendices) is unchanged; the changes appendices and
`app-h`'s roster carry no keyword, and normdiff (section 7) must show nothing
else.

Unsure: none on the outcome (`add` is the only fit for a new sentence). The
judgment for the editor is the limit and the form (Q1, Q2).

## 6. Acceptance

| # | Criterion | Check |
|---|---|---|
| A1 | (brief) Every identifier that becomes a path component on the Volume has a `maxLength`: `req_id`, `notice_id` and the `content_ref` prefix; `ext/<name>` is bounded at 64 in prose. | `grep -n maxLength schemas/*.json` lists exactly four lines: `submit-request` `req_id`, and `notice_id` in deliver-notice, inbound-message and peer-notice, each `64`. The `content_ref` prefix: A3's notice, message and peer pairs. `grep -n "1 to 64 characters" draft/draft-amap.xml` still finds the `ext/<name>` sentence. |
| A2 | (brief) Each limit leaves room under a 255-octet file name for the longest prefix and suffix the layout adds. | Section 0.1's table: longest fixed name 84 octets at 64. The `IMPLEMENTING.md` 7.1 paragraph states 80, 84 and 171. |
| A3 | (brief) Each bounded identifier has a `valid/` fixture exactly at its limit and an `invalid/` one one over. | The eight files of section 4.7 exist; the length check in section 7 prints 64 for each `valid/` one and 65 for each `invalid/` one. |
| A4 | (brief) `validate.py` rejects the over-limit fixtures because of `maxLength`, not by accident. | Section 7, step 1: each `invalid/*-too-long.json` returns exactly one error, `$.req_id: longer than maxLength 64` or `$.notice_id: longer than maxLength 64`; each `valid/*-max-length.json` returns `[]`. And with the `maxLength` lines removed from a scratch copy of `validate.py`, all four over-limit fixtures pass. |
| A5 | (brief) The draft states each limit once. | `grep -n "64 characters" draft/draft-amap.xml`: the new `sec-4-1` sentence ("at most 64 characters long") and the existing `ext/<name>` sentence ("1 to 64 characters"), nothing else. `grep -n "at most 64" draft/peer/draft-ammp-peer.xml` finds only the "Changes" entry: the companion states no limit of its own. |
| A6 | (brief) Ledger rows and coverage classes for each changed normative sentence. | `revision/ledger.md` has row 16-1; `draft/coverage.toml` has `41dda873035e` as `fixture` with the eight fixtures; normdiff shows exactly one added sentence in the core and nothing in the companion. |
| A7 | (brief) The gate passes. | `python3 fixtures/validate.py && make -C draft` exits 0: "129 fixtures checked, 0 unexpected", signed cases "0 unexpected", both `check_render: OK`, core coverage "93 … 25 fixture, 3 informative, 65 operational, 0 unclassified", companion "159 … 63 fixture, 6 informative, 90 operational, 0 unclassified". `make -C draft reproducible` passes; `git status` shows `dist/` committed as built. |
| A8 | (Stage 3) No intermediate wire version; nothing else on the wire moves. | `git diff rev-01 -- schemas` shows only the four `maxLength` additions; `grep -rn '"contract_version": "2"' fixtures/valid fixtures/invalid` covers all 8 new fixtures; no existing fixture file changes (`git diff --stat rev-01 -- fixtures` lists only `validate.py` and the eight new files). |
| A9 | (Stage 3) Length. | Core `wc -w dist/draft-rapp-ammp-01.txt` ≤ 24,000 (expected 19,078); core changes appendix ≤ 600 (expected 600) by the awk command of section 7. |
| A10 | (own) The browser validator agrees with the gate, and `docs/` is what `site/` builds. | `node site/tools/test_validator.mjs` ends "AGREE" with 129 fixtures; `python3 site/build_site.py --check` prints "docs/ matches site/"; `grep -n "121" docs/status.html` finds the -00 card. |
| A11 | (own) Counts and keyword lists follow. | `grep -rn "\b121\b" README.md CLAUDE.md CONTRIBUTING.md draft/draft-amap.xml` finds nothing; `grep -n maxLength CLAUDE.md IMPLEMENTING.md fixtures/validate.py site/assets/validator.js` finds the keyword lists and the two implementations; the companion's `app-h` table lists both new `peer-*` fixtures. |
| A12 | (own) The "exactly one schema-valid invalid notice" claim in core `app-h` stays true. | Section 7, step 1, second command prints only `notice-attachment-ref-index-mismatch.json` and `peer-attachment-ref-index-mismatch.json`. |
| A13 | (own) Changes entries exist in both drafts and describe the change. | Core: "Four gaps closed" names identifier length with `sec-4-1`, and the opening says only identifier lengths change the wire. Companion: the "Identifier length" bullet. |
| A14 | (own) Repository rules. | `git diff --name-only rev-01` touches nothing in `spec/`, `.github/`, `.claude/`; `IMPLEMENTING.md` has no uppercase BCP 14 keyword in the new text; no host path (check_render passes). |

## 7. Verification

From the repository root, on the step's branch:

```sh
# 0. the gate (A7)
python3 fixtures/validate.py && make -C draft && make -C draft reproducible
git status --short dist/          # empty: dist/ committed as built

# 1. lengths, and "because of maxLength" (A3, A4, A12)
python3 - <<'EOF'
import sys, json, glob
sys.path.insert(0, "fixtures"); import validate as v
for f in sorted(glob.glob("fixtures/*/*-max-length.json") + glob.glob("fixtures/*/*-too-long.json")):
    d = json.load(open(f)); n = f.rsplit("/", 1)[1]
    ident = d.get("req_id", d.get("notice_id"))
    print(len(ident), f, v.check_document(n, d))
for f in sorted(glob.glob("fixtures/invalid/notice-*") + glob.glob("fixtures/invalid/peer-*")):
    n = f.rsplit("/", 1)[1]
    if not v.validate(json.load(open(f)), v.schema_for(n)): print("schema-valid:", n)
EOF
# and the counterfactual: without maxLength the four over-limit fixtures pass
S=$(mktemp -d) && cp -r fixtures schemas "$S"/ && \
  sed -i '/"maxLength" in schema/,+1d' "$S/fixtures/validate.py" && \
  python3 "$S/fixtures/validate.py" | grep -E "too-long|fixtures checked"   # 4 "should FAIL but passed"

# 2. normative diff (A6): core 1 added, 0 removed, 0 changed; companion none
make -C draft normdiff BASE=rev-01

# 3. lengths (A9)
wc -w dist/draft-rapp-ammp-01.txt   # <= 24000; expected 19078
awk '/^Appendix [A-Z]\.  Changes since draft-rapp-ammp-00$/{f=1} /^Authors. Addresses$/{f=0} f' \
  dist/draft-rapp-ammp-01.txt \
  | grep -v -E '^Rapp & Adams .*\[Page [0-9]+\]$|^Internet-Draft .*AMMP' | wc -w   # <= 600; expected 600

# 4. scope (A1, A8, A14)
grep -n maxLength schemas/*.json                    # 4 lines, all 64
git diff rev-01 -- schemas                          # only the four additions
git diff --stat rev-01 -- fixtures spec .github .claude
git diff --name-only rev-01

# 5. site (A10)
node site/tools/test_validator.mjs                  # AGREE, 129
python3 site/build_site.py --check                  # docs/ matches site/

# 6. counts and statements (A5, A11, A13)
grep -n "64 characters" draft/draft-amap.xml
grep -rn "\b121\b" README.md CLAUDE.md CONTRIBUTING.md draft/draft-amap.xml
grep -n "peer-notice-id-max-length\|peer-notice-id-too-long" draft/peer/draft-ammp-peer.xml
```

The verifier also reads row 16-1 against the interop test: would an
implementation built without the sentence fail to interoperate? Yes, if it
emitted a longer identifier its peer rejects or drops; that is the case for an
`add`.

## 8. Deviations

1. **The `content_ref` prefix has no `maxLength` of its own (Q3).** The brief
   lists it among identifiers that get one. A separate keyword could never be
   shown to fail on its own, because the binding forces the prefix to equal
   `notice_id`; the plan bounds it through that binding and pins it with the
   notice, message and peer fixture pairs. Option B in Q3 adds a pattern bound
   if the editor wants one for schema-only validators.
2. **`outbound/ext/<name>/` has no fixture.** No document carries it; it is
   bounded in prose already (1 to 64), and the arithmetic shows it fits. The
   brief's "each bounded identifier has a fixture" cannot apply to it.
3. **The limit is stated in `sec-4-1`, not in a per-identifier definition
   (Q2).** Neither identifier has a defining sentence in the draft; `sec-4-1`
   is where they become path components, and stating it there once covers the
   peer tree too.
4. **The site changes.** The brief does not mention `site/`. The browser
   validator is a port of `validate.py`, and without `maxLength` it would
   disagree with the gate on four fixtures; `docs/` is generated from `site/`
   and the schemas, and `build_site.py --check` would fail. One fix to a count
   that became wrong (`status.html`'s -00 card) goes with it.
5. **Two existing changes entries are tightened (Q6)** to fit the core's
   600-word cap: the opening paragraph loses "with the reasons for several
   rules", and the "Conformance" bullet loses "which the filename prefixes
   determine". Both are the editor's words; another pair of cuts of 11 words
   works as well.

## 9. Out of scope

- Steps 17 to 21: `attestation` and the new Result outcome, `Agent-of` and the
  mediation field, the JWS carriage, the header-field rename, and the reset of
  `contract_version` to `"1"` (every new fixture here says `"2"` and is
  changed by step 21 with the rest).
- Bounding the peer ids, the Result's `req_id`, or `<agent-id>` (Q4, Q5,
  finding 12). Each is an option or an issue for the editor, not part of this
  step unless the editor answers otherwise.
- Any limit on a Sidecar ordinal or on the number of Sidecars (deployment caps,
  `sec-4-1` "Read-side discipline").
- Fixing the reference receiver's `notice_id` formula in
  `fixtures/peer-signed/check_cases.py` (finding 12c).
- Telling consumers (`CONSUMERS.md`): that happens when Stage 3 is promoted.

## Operator answers (2026-12-22)

- **Q1, the limit:** 64 for both `req_id` and `notice_id`, as recommended.
- **Q2, how it is stated:** one MUST sentence in Volume Layout, "Obligations"
  (`sec-4-1`), as proposed; one `add` ledger row, class `fixture`.
- **Q3 to Q5:** as recommended. `content_ref` gets no limit of its own; the
  Result's `req_id`, peer message ids and `<agent-id>` are not bounded here.
- **Q6, the changes appendix:** do **not** tighten the editor's existing
  entries. Instead, the core's changes appendix gets one shared entry for the
  Stage 3 wire changes (title along the lines of "Wire changes"), which this
  step creates with the identifier-length line; steps 17, 18 and 21 each add a
  line to it. The cap for the core's changes appendix rises from 600 to **700
  words** for Stage 3 (recorded in `revision/PLAN.md`'s Stage 3 conventions in
  this same change). The opening sentence "None of the changes below alters
  the wire" is fixed in this step, as planned. Deviation 5 is withdrawn.
- **Deviations 1 to 4** (no `ext/<name>` fixture, the browser validator, the site
  rebuild, the `status.html` count): accepted.
- **Findings 12 and 12c** (the `<agent-id>` character set, the reference
  receiver's `notice_id` formula) are filed as a separate issue, outside this step.

## Orchestrator additions (2026-12-22)

The operator also decided, for later steps, and this step records it in
`revision/PLAN.md` (no other change for this step): step 20's brief gains the
schema `$id` rename (`https://ammp-spec/schemas/<name>.schema.json`), the
neutral example Runtime address (`runtime@<domain>`, and `runtime@...` in
examples and fixtures, replacing `amap.router@...`), the remaining out-of-date
"AMAP" prose (CONFORMANCE.md, `draft/README.md`, CLAUDE.md) and the site's
`AMAP_*` JavaScript names. The orchestrator makes that `PLAN.md` edit; the
implementer does not.

The operator approved (2026-12-22) the orchestrator's edits to `CLAUDE.md` for
this step: the fixture counts (129; 46 valid, 83 invalid) and `maxLength` in the
"Running the gate" keyword list. The implementer did not make them.
