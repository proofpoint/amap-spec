# Step 19: The peer statement and Control Notice as compact JWS (#50) (plan)

The step can be planned as briefed. It changes no decision in
`revision/DESIGN.md` section 2: D12 fixes the protected header (exactly `alg`
and `kid`, no `typ`), the algorithm (`Ed25519`, RFC 9864, nothing else), the
removal of `key_id` from the signed payload, and `v` staying 1. Everything else
here is a choice D12 and the brief leave open. `contract_version` stays `"2"`
(Stage 3 conventions); the companion's statement and Control Notice never
carried it. It is an `operator` step, so the pull request stops for the editor.

**The brief asks the editor to choose before anything is implemented.**
Section 0 sets out eight questions. **This plan recommends:**

- **Q1, sizes:** a new cap of **256 bytes** on the decoded protected header,
  and the **12288-octet field limit unchanged**: recomputed for the JWS form, a
  256-byte header and an 8192-byte statement folded at 78 columns come to 11795
  octets as transmitted (the old form came to 11516).
- **Q2, how `v` stays 1:** the statement and the Control Notice keep `v` 1 and
  lose `key_id`. The Changes entry says why that is safe: a statement in either
  form fails the other form's check 1, so no receiver reads a payload under the
  wrong rules. No sentence in the body.
- **Q3, RFC 8037:** informative. RFC 7515 and RFC 9864 are normative.
- **Q4, the cases:** 21 new signed cases and 4 renamed ones (section 4.13),
  135 in all, covering every item the brief lists and a few more.
- **Q5, the `key_id` fixtures:** `invalid/statement-key-id-empty.json` is
  moved with `git mv` to `invalid/statement-key-id.json` and now carries a
  well-formed `key_id` (the old shape, which the closed schema refuses); a new
  `invalid/control-key-id.json` does the same for the Control Notice. 133
  fixtures.
- **Q6, refusal:** every header failure is a check 1 failure, so a statement is
  demoted to mail with no Control Notice and a Control Notice is dropped, as
  check 1 failures are today.
- **Q7, non-canonical base64url** (non-zero trailing bits): no new rule, as
  today.
- **Q8, facts to confirm offline:** RFC 7515's section number for the compact
  serialization (7.1), and the bibliographic details of RFC 7515 and RFC 8037,
  are written from memory (section 0.8).

Sections 1 to 9 implement the recommendations, and each question says what
changes under its other options. The whole plan was prototyped on a scratch
worktree of this branch (removed afterwards). With the recommendations applied,
`make -C draft` passes; the fixture gate reports **133 fixtures checked, 0
unexpected** and **135 signed peer cases and 10 MIME cases checked, RFC 8032
vectors ok, 0 unexpected**; `normdiff` against `HEAD` shows no change in the
core and, in the companion, 2 added, 1 removed and 2 changed sentences; the
browser validator agrees (133); and `python3 site/build_site.py --check` passes
after regeneration.

## Orchestrator additions

Approved by the operator and passed on by the orchestrator: the companion uses
"the stamp" for `sender_exposure`, which since step 18 clashes with the core's
term "Stamp" (the `Agent-of` and `AMMP-Mediated-By` header fields). Every
companion use of "stamp" that refers to anything other than the core's stamp is
reworded. Searched: the companion XML, all `schemas/*.json` descriptions
(including the peer schemas), `fixtures/peer-signed/` (code, cases, MIME
cases, receiver files), `draft/peer/coverage.toml`, `draft/peer/fixtures.toml`
and `draft/peer/examples/`. Three uses, all `sender_exposure` (section 4.16);
none in the schemas or `fixtures/peer-signed/` (every other hit is
"timestamp"). The new wording is "exposure record", which the companion
already uses in the same section ("An exposure record belongs on the assertion
side").

---

## 0. Questions for the editor

### 0.1 Q1: the header cap, and the field limit

The 12288-octet limit (`sec-peer-carriage`, "A field body over 12288 octets
MUST be carried as an oversize marker") is the admitting component's carriage
bound. It has to hold every conforming field. With a JWS, what it holds is
`BASE64URL(header) "." BASE64URL(payload) "." BASE64URL(signature)` plus
folding whitespace, so the header's size enters the arithmetic. JSON allows
insignificant whitespace, so without a cap the header has no maximum.

Computed (script in section 7, step 9): unpadded base64url of 8192 bytes is
10923 characters, of a 64-byte signature 86. Folding at the recommended 78
columns adds 3 octets (CRLF SP) per continuation line of 77 characters, and the
field body starts with the SP after the colon of `AMAP-Peer-Statement:`.

| Header cap (bytes) | Encoded content | Folds at 78 | Field body as transmitted | Headroom under 12288 |
|---|---|---|---|---|
| 90 (the minimal header with a 64-character `kid`) | 11131 | 144 | 11564 | 724 |
| 128 | 11182 | 145 | 11618 | 670 |
| **256** | 11353 | 147 | **11795** | **493** |
| 512 | 11694 | 152 | 12151 | 137 |
| (old `k=; s=; b=` form) | 11083 | 144 | 11516 | 772 |

Options:

- **A (recommended): cap the header at 256 bytes; keep 12288.** One new
  sentence, "The protected header MUST NOT exceed 256 bytes.", and the cap in
  check 1. 256 leaves room for member order and whitespace that a JOSE library
  might emit (the minimal header is 90 bytes), and the verifier parses nothing
  larger before the signature is checked (section 4.10, Security
  Considerations). The field limit needs no change: the recomputation is
  recorded in the Changes entry.
- B: cap at 128 bytes. Same shape, less slack for library output.
- C: no header cap; rely on 12288 alone. Then the verifier parses an
  unauthenticated header of up to about 9 KB before verifying, and a sender
  cannot know from the text whether a large statement plus its header fits.
- D: raise the field limit (say 16384). Not needed under A or B.

### 0.2 Q2: how the payload's `v` stays 1 while `key_id` leaves

D12 settles that `v` stays 1. Removing a required member from a closed schema
would normally need a new `v`. It does not here because the carriage changes at
the same time: a receiver of the old form finds no `k`, `s` and `b` tags in a
JWS field, and a receiver of the new form finds no three segments in an old
field, so each fails check 1 and demotes to mail. No payload is ever validated
under the other form's schema, and Stage 3 has no intermediate wire version
that anyone implements.

- **A (recommended):** say this once, in the companion's Changes entry
  (section 4.17). The body says nothing about the earlier form, since the
  -00 is the companion's first revision and its readers never saw `key_id` in
  this document.
- B: also add a keyword-free sentence to `sec-peer-stmt` saying `v` 1 is the
  JWS form. It would be history in the body.

### 0.3 Q3: RFC 8037, normative or informative

RFC 7515 (the JWS) and RFC 9864 (the `Ed25519` algorithm) are needed to
implement the profile: normative. RFC 8037 is cited only where the text says
that its polymorphic `EdDSA` is refused, and as the source of the OKP key form
one test case embeds. Configured keys are raw 32-byte keys (`sec-peer-keys`),
not JWKs.

- **A (recommended):** RFC 8037 informative.
- B: normative, if the editor wants the OKP form available for a later key
  distribution mechanism.

### 0.4 Q4: the test cases

The brief's minimum: `alg` `none`, `alg` `EdDSA`, another `alg`, `typ`, an
embedded `jwk`, `crit`, an unknown header member, a missing `kid`, a wrong
number of segments, base64url with padding. The recommended list (section
4.13) adds:

- `alg` `ed25519` (case: `alg` values are compared exactly);
- `jku` and `b64` (the brief names them as refused);
- an Unsecured JWS (`{"alg":"none"}`, empty signature segment) as a `multi-`
  case, because it is the form an attacker actually sends;
- `alg` given twice (`none`, then `Ed25519`), which a last-value-wins parser
  would accept;
- an empty payload segment (the detached-payload form of RFC 7515);
- the header cap at 256 (placed) and 257 (refused), per Q1;
- the header's members in the other order (placed: no canonicalization);
- the header re-encoded after signing, and a signature over the payload alone
  (both fail at check 4: the signature covers the header);
- a correctly signed statement still carrying `key_id` (refused by the
  schema at check 5(a));
- a Control Notice with `alg` `EdDSA` (dropped: the Control Notice runs the
  same check 1).

`x5u` and `x5c` get no case of their own: the rule is "exactly `alg` and
`kid`", and six cases already add a member.

- **A (recommended):** the 21 new cases and 4 renames of section 4.13, 135 in
  all.
- B: the brief's minimum only (11 new cases, about 125).
- C: A plus `x5u`, `x5c` and Q7's case.

### 0.5 Q5: the fixtures that carry `key_id`

All 30 `statement-*` and `control-*` fixtures carry `key_id`. Once the schemas
drop it, each would fail as an unknown member of a closed object: the valid
ones would turn invalid, and the invalid ones would fail for that reason as well
as their own. So every one loses `key_id` (verified: each invalid one then
fails with exactly its own single error, section 2 finding 9).
`invalid/statement-key-id-empty.json` tests a pattern that no longer exists.

- **A (recommended):** `git mv` it to `invalid/statement-key-id.json`, set
  `key_id` to `"test1"` (the old shape: fails because the closed schema has no
  such member), and add `invalid/control-key-id.json` the same way. This is the
  Stage 3 convention ("an `invalid/` one that the old … shape fails") and step
  17's precedent for repurposing a fixture whose member disappeared. 133
  fixtures (47 valid, 86 invalid); the companion's part 65 (22 valid, 43
  invalid).
- B: keep the old file name and only change its value (the name would no
  longer describe the fixture).
- C: delete it and add nothing (the old shape would be pinned only by the signed
  case `mail-statement-key-id`). Deletes a fixture, which the conventions
  discourage.

### 0.6 Q6: what a header failure leads to

Today every check 1 failure is "mail, demoted" for a statement, with no Control
Notice (the sender is not yet authenticated), and "drop" for a Control Notice.
The JWS header is read in check 1, before the key is chosen.

- **A (recommended):** unchanged. Every header failure, including `alg`
  `none`, is a check 1 failure. The outcomes table and the "Who is told" rules
  need no change.
- B: drop (not demote) a statement whose header names a refused algorithm or
  key source, as hostile. It would add a row to the outcomes table and an
  outcome that depends on why check 1 failed, and a demoted message is already
  harmless ("Mail admission MUST NOT treat an invalid statement as evidence of
  who sent the message").

### 0.7 Q7: non-canonical base64url

Python's decoder, and others, accept base64url whose last character has
non-zero unused bits; some decoders refuse it. For the header and payload
segments the signature covers the encoded text, so nothing can change there.
For the signature segment, a party on the path can change those bits without
breaking a lenient verifier. The statement's digest is unchanged, so check 2
still catches a replay. The old `s=` and `b=` tags had the same property, and
RFC 7515 does not require rejection.

- **A (recommended):** no rule, as today.
- B: require canonical encoding in check 1 and add a case. One more sentence,
  and implementations would need to re-encode to check.

### 0.8 Q8: facts written from memory (no network)

The orchestrator established RFC 9864's title, date and authors. Written from
memory, to be confirmed before posting (none affects the build):

- RFC 7515, "JSON Web Signature (JWS)", M. Jones, J. Bradley, N. Sakimura, May
  2015, DOI 10.17487/RFC7515; the JWS Compact Serialization is its Section 7.1,
  and "JWS Signing Input" is defined in its Section 2.
- RFC 8037, "CFRG Elliptic Curve Diffie-Hellman (ECDH) and Signatures in JSON
  Object Signing and Encryption (JOSE)", I. Liusvaara, January 2017, DOI
  10.17487/RFC8037.
- That RFC 9864's `Ed25519` is EdDSA over edwards25519 as in RFC 8032 (pure
  Ed25519, not Ed25519ph). The text relies on it (section 4.9).

---

## 1. Outcome

When the step is done, the companion carries each Peer Statement and Control
Notice as the payload of a JWS in the compact serialization. The `k=; s=; b=`
field is gone everywhere: from the companion's carriage, verification,
Control Notice, outcomes and conformance text, from both schemas (which lose
`key_id`), from every statement and control fixture, and from every signed case
and MIME case. The protected header is exactly `alg` (`Ed25519`) and `kid`, at
most 256 bytes; everything else is refused at check 1, and one sentence says
why there is no `typ`. `make_cases.py` produces JWS and `check_cases.py`
verifies it, with 21 new cases covering the header rules. The open question
keeps only SPIFFE. RFC 7515, RFC 8037 and RFC 9864 are cited. The companion no
longer calls `sender_exposure` "the stamp". The core is unchanged.

## 2. Findings

What was checked, and how.

1. **Branch state.** `step-19-peer-jws` is at `rev-01` (step 18 merged). The
   gate before the step: 132 fixtures, 0 unexpected; 114 signed peer cases and
   10 MIME cases, RFC 8032 vectors ok, 0 unexpected.
2. **`make_cases.py` reproduces the committed cases byte for byte.** Run on a
   scratch copy: `wrote 114 cases and 10 MIME cases`, and `diff -r` against
   `fixtures/peer-signed/cases` and `mime` was empty. So a regeneration diff
   shows only what the step changed.
3. **Case ids come from a counter, not from signatures.** `nid()` hashes
   `case-id-<n>`. As long as every existing case still calls `stmt()` once, in
   the same place, every existing case keeps its ids, and its JSON differs only
   in the field values (and the four renamed or rewritten cases). Verified in
   the prototype: with the field values and descriptions masked, the 114 old
   cases equal their successors except `mail-key-id-mismatch`, whose
   expectation changes (section 7, step 6). **New cases go at the end of
   `build()`**, after `mail-id-leading-dash`, so no earlier id moves.
4. **What `check_cases.py` must change** (prototyped; the gate passed):
   - `parse_field` returns `(kid, signing_input, payload, signature)`. It
     removes SP, HTAB, CR and LF; splits on `.` into exactly 3 segments;
     decodes each with the existing `_b64u` (which already refuses `=` and an
     empty segment, because its pattern is `[A-Za-z0-9_-]+`); refuses a header
     over 256 bytes, a payload over 8192 or a signature that is not 64 bytes;
     parses the header with the existing `_strict_json` (no BOM, no repeated
     member, no float); and requires a dict whose keys are exactly
     `{"alg", "kid"}`, `alg == "Ed25519"` and `kid` matching `KEY_ID`. Every
     failure raises `Outcome("mail", "header_encoding")` (re-raised as `drop`
     for a Control Notice by `_authenticate`, as now). The signing input is
     `f"{seg0}.{seg1}".encode("ascii")`, the segments after whitespace removal.
   - `_authenticate` verifies over the signing input and drops the
     `key_id_mismatch` check. Check 2's digest stays the SHA-256 of the
     payload bytes.
   - Add `MAX_HEADER_BYTES = 256`. Docstrings that describe `k`, `s` and `b`
     are updated.
5. **What `make_cases.py` must change** (prototyped):
   - `stmt()` no longer puts `key_id` in the statement. The prototype kept the
     signing key in a private member `_kid` (from the `key_id=` keyword
     argument, default `test1`) that `sbytes()` leaves out, so the many
     `stmt(key_id="test3")` calls keep working; any equivalent is fine.
     `cstmt()` likewise (`test3`).
   - A helper builds the JWS: header bytes default to
     `json.dumps({"alg": "Ed25519", "kid": kid}, separators=(",", ":"))`; the
     signing input is `b64u(header) + "." + b64u(payload)`; the signature is
     `ed25519_ref.sign(SECRETS[key], signing_input)` unless a case supplies
     other bytes to sign. `field()` returns `" " + jws`.
   - `cand()` signs with `sign_key or` the statement's key and puts the
     statement's key in the header, so `mail-unknown-key` (header `kid`
     `test9`, signed by `test1`) still reaches `unknown_key`.
   - The two MIME cases with a literal second, non-ASCII statement field
     (`second-statement-field-non-ascii`, `interleaved-fields-message-order`)
     carry `k=test1; s=\xc3\xa9; b=AAAA`. Its content does not matter (it
     becomes an invalid marker) but it is the old form: the prototype used
     `eyJhbGciOiJFZDI1NTE5In0.\xc3\xa9.AAAA`.
   - `oversize-counted-raw` needs no change: it pads whatever the field value
     is to 12300 octets, and its asserts held.
6. **Single cause for check 1.** All check 1 failures other than field count
   and size keep the one fixture-internal cause `header_encoding`, as the
   unknown-tag, `k`-pattern, padding and signature-length cases have today. A
   separate cause for header content would make the Unsecured JWS case (three
   check 1 failures at once) depend on an order the draft does not define.
   Causes are labels in `expect`, not wire values (the Control Notice cause
   vocabulary has no pre-authentication causes).
7. **Every new negative header case carries a valid Ed25519 signature over its
   own signing input** (checked in the prototype, section 7, step 7), so it
   fails at check 1 because of the header, not by accident. The exceptions
   are deliberate: `multi-jws-unsecured`, `mail-jws-two-segments`,
   `mail-jws-detached-payload`, `mail-jws-four-segments` and
   `mail-jws-padding` break the segment structure, and
   `mail-jws-header-altered` and `mail-jws-payload-only-signature` exist to
   fail at the signature.
8. **The 12288 arithmetic** is in Q1. The field limit sentence and the
   oversize marker rule do not change.
9. **Fixtures.** All 30 `statement-*` and `control-*` fixtures carry
   `key_id`, each as a line `  "key_id": "...",` directly after `"v": 1,`.
   Removing that line from each (and the schema change) leaves every invalid
   one with exactly one error, its own: checked with
   `validate.check_document` in the prototype (section 7, step 4).
10. **Schemas.** `key_id` appears in each schema in `required` and in
    `properties`; nothing else refers to it. The `peer-statement` key_id
    description ("names one key in the signing peer's configured key set;
    opaque, unique within that set, 1-64 characters") moves to prose
    (`kid`, section 4.2). Both descriptions name the `k`/`s`/`b` form and are
    rewritten (section 4.18). `check_render.py` resolves the section names they
    cite; the prototype's descriptions passed it.
11. **Coverage.** `check_coverage.py` (read) keys a sentence on SHA-1 of its
    whitespace-normalized text with the xref text removed; class `fixture`
    entries must name files that exist. Ids computed with
    `check_coverage.py draft/peer/draft-ammp-peer.xml --emit` in the
    prototype: `0569f23c9196`, `ee21d10bb4e4`, `32e3d6d5fc42`. The `app-h`
    count sentence is normative ("MUST reach") and its id depends on the count:
    `5cc15af9bc3d` for 135. `3ed8a813d2f2` ("The signed key_id MUST equal k.")
    leaves, and its coverage entry with it. No other coverage entry names a
    renamed case (`mail-header-oversize` and `mail-header-non-ascii`, which
    are named, keep their names).
12. **xml2rfc 3.34.1** built the prototype with the three new hand-written
    references and `<xref target="RFC7515" section="7.1"/>` under
    `--no-network`, with no warning.
13. **The site.** `site/assets/validator-schemas.js` embeds every schema, so
    it must be regenerated (`node site/tools/gen_validator_schemas.mjs`), then
    `docs/` (`python3 site/build_site.py`), as step 17 did. In the prototype,
    `node site/tools/test_validator.mjs` reported `133 fixtures checked, 0
    unexpected` and `AGREE`, and `--check` passed. The site's prose is not
    updated (it describes the posted -00, as in steps 17 and 18).
14. **The core needs nothing.** It has no `k=`, `key_id`, JWS or Ed25519 text.
    Its open question on proof of origin says a signed origin statement could
    take "the form AMMP-PEER uses for its peer statement", which stays true.
15. **IANA.** The companion's IANA text names the fields and points to
    `sec-peer-carriage` and `sec-peer-control`; it describes no format, so the
    brief's "IANA text describes the JWS form only" holds without an edit.
    Step 20 changes it.
16. **`IMPLEMENTING.md`** has no peer-signing section, and nothing here is
    demoted, so it is not touched.
17. **Dead ends.**
    - A `json.loads`/`json.dumps` round trip of the schema files happened to
      keep their bytes in the prototype, but edit them by hand: one pattern
      holds control-character escapes.
    - The sentence "(the receiver selects a key by `k` alone)" in
      `sec-peer-keys` is split across a line break: a one-line search misses
      it (the prototype did).
    - Do not hand-edit `fixtures/peer-signed/cases/` or `mime/`: regenerate.
      `make_cases.py` deletes stale case files itself; `git mv` the four
      renamed cases first so that history follows them.
18. **Counts that move:** fixtures 132 → 133 (`README.md` line 27,
    `CONTRIBUTING.md` line 36, CLAUDE.md lines 64 and 157); the companion's
    roster sentence 64 (22/42) → 65 (22/43); signed cases 114 → 135
    (`app-h`, `CONTRIBUTING.md` line 37, CLAUDE.md lines 64 and 157). CLAUDE.md
    is the orchestrator's (section 3).

## 3. Files

| File | Purpose |
|---|---|
| `draft/peer/draft-ammp-peer.xml` | The JWS form; the stamp rewording; references; counts; Changes entry (section 4) |
| `draft/peer/coverage.toml` | Remove `3ed8a813d2f2`; re-key `354220739700` → `32e3d6d5fc42`; add `0569f23c9196`, `ee21d10bb4e4`; reword one note (section 4.19) |
| `schemas/peer-statement.schema.json` | Remove `key_id`; rewrite the description (section 4.18) |
| `schemas/peer-control.schema.json` | The same |
| `fixtures/valid/statement-*.json` (4), `fixtures/valid/control-*.json` (4) | Remove the `key_id` line |
| `fixtures/invalid/statement-*.json` (17 besides the one below), `fixtures/invalid/control-*.json` (5) | Remove the `key_id` line |
| `fixtures/invalid/statement-key-id-empty.json` → `statement-key-id.json` | `git mv`; `key_id` becomes `"test1"` (Q5) |
| `fixtures/invalid/control-key-id.json` (new) | `fixtures/valid/control-refused-no-edge.json` with `"key_id": "test3",` after `"v": 1,` (Q5) |
| `fixtures/peer-signed/make_cases.py` | Produce JWS; rename 4 cases; append 21 (section 4.13) |
| `fixtures/peer-signed/check_cases.py` | Verify JWS (finding 4) |
| `fixtures/peer-signed/cases/*.json`, `mime/*` | Regenerated by `make_cases.py`, never edited |
| `dist/draft-rapp-ammp-peer-00.{xml,txt}` | Regenerated by `make -C draft` |
| `site/assets/validator-schemas.js`, `docs/*` | Regenerated (finding 13) |
| `README.md` line 27, `CONTRIBUTING.md` lines 36 and 37 | Counts |
| `revision/ledger.md` | Rows 19-1 to 19-5 (section 5) |

Not touched: the core draft and `draft/coverage.toml`; `IMPLEMENTING.md`;
`fixtures/validate.py` (its docstring describes the statement and control
prefixes without the field form); `receiver*.json` and `rfc8032-vectors.json`
(their `key_id` is configuration, not wire); `spec/`; `.claude/`.

**CLAUDE.md edits for the orchestrator** (with the operator's approval):
line 64, "132 fixtures (47 valid, 85 invalid)" → "133 fixtures (47 valid, 86
invalid)" and "114 signed peer cases" → "135 signed peer cases"; line 157,
"`114 signed peer`" → "`135 signed peer`". Nothing in CLAUDE.md describes the
`k=; s=; b=` form. (If Q4 or Q5 takes another option, the numbers follow the
gate.)

## 4. Text changes

All in `draft/peer/draft-ammp-peer.xml` unless named. Quoted new text is the
recommended text; keep its wording unless a check fails.

### 4.1 `sec-open-questions`, "Identity between Runtimes"

Replace from "Whether that identity should instead be carried" through "which
is close to a detached JWS already." with:

> Whether a workload-identity system such as SPIFFE should replace the
> configured keys, and with them how keys are distributed and attested, is
> open.

The following DKIM and ARC sentence stays. The text before it ("This document
signs traffic between hosts with Ed25519 keys configured per Runtime") stays.

### 4.2 `sec-peer-stmt`

First `<t>`: replace "signs its exact bytes with Ed25519 (RFC8032 5.1), and
carries the bytes and the signature in one header field (sec-peer-carriage).
The receiver verifies the signature over the bytes it received before parsing
them." with:

> and signs its exact bytes as the payload of a JSON Web Signature (JWS)
> `<xref target="RFC7515"/>` with Ed25519 (`<xref target="RFC8032"
> section="5.1"/>`), which it carries in one header field
> (`<xref target="sec-peer-carriage"/>`). The receiver verifies the signature
> over the bytes it received *before* parsing the statement.

The rest ("Nothing is re-serialized: …") stays. Second `<t>`: remove
"`<tt>key_id</tt>`, " from the member list.

### 4.3 `sec-peer-carriage`, "The header field"

The figure becomes:

```
AMAP-Peer-Statement: <header>.<payload>.<signature>
```

Replace the first two bullets (the `s`/`b` bullet and the `k` bullet, which
holds "The signed key_id MUST equal k.") with three:

> The field body is a JWS in the JWS Compact Serialization
> (`<xref target="RFC7515" section="7.1"/>`): three segments separated by
> "`.`", each base64url without padding (`<xref target="RFC4648"
> section="5"/>`). The payload is the statement's bytes, and the signature is
> the 64-byte Ed25519 signature over the JWS Signing Input that
> `<xref target="RFC7515"/>` defines.

> The protected header MUST contain exactly two members: `alg`, whose value is
> `Ed25519` (`<xref target="RFC9864"/>`), and `kid`, which names the signing
> key (`<xref target="sec-peer-keys"/>`) and matches
> `^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$`. The protected header MUST NOT exceed
> 256 bytes. The receiver chooses the key before it verifies, and verifies
> before it parses the statement, so the key id is in the header, where the
> signature covers it.

> Nothing else is accepted in the header. Another `alg`, including `none` and
> the `EdDSA` of `<xref target="RFC8037"/>`, which names no curve, would let a
> message choose how it is verified; `jwk`, `jku`, `x5u` and `x5c` would let it
> choose its key, where this profile's keys are configured
> (`<xref target="sec-peer-keys"/>`); and `crit` and `b64` change how the
> payload is processed. There is no `typ`: the signed `kind`, the separate field
> names and a key used for nothing else already keep a statement and a Control
> Notice apart, from each other and from any other JWS.

(The last sentence is the brief's "one sentence says why there is no `typ`".)
The bullets that follow (field name, exactly one field, folding, 8192, the
`Message-ID`) are unchanged. In particular, "A statement MUST NOT exceed 8192
bytes." stays: the statement is the payload.

Under Q1 B or C, the "MUST NOT exceed 256 bytes" sentence changes or goes, and
so does the cap in check 1 (section 4.5).

### 4.4 `sec-peer-carriage`, "Logging"

"… and `<tt>k</tt>` is validated against the `<tt>key_id</tt>` pattern before it
is used for anything." → "… and `<tt>kid</tt>` is validated against its pattern
before it is used for anything." "A receiver MUST NOT log a raw header field
value unescaped." is unchanged. The candidate, the 12288-octet limit, the
markers, the body rules and "What is published" are unchanged.

### 4.5 `sec-peer-verify`, checks 1 and 3 to 5

- **Check 1**, from "With every SP, HTAB, CR and LF removed" to the end of the
  item:

  > With every SP, HTAB, CR and LF removed, it is three non-empty segments
  > separated by "`.`", each unpadded base64url. The protected header decodes
  > to at most 256 bytes of JSON, read as the statement is in check 5(a), that
  > is an object with exactly the members `alg`, whose value is `Ed25519`, and
  > `kid`, which matches the pattern of `<xref target="sec-peer-carriage"/>`.
  > The payload decodes to at most 8192 bytes, and the signature to 64.

  ("Read as the statement is in check 5(a)" brings UTF-8 without a BOM, no
  repeated member name and no non-JSON constant to the header, which is what
  refuses a header with `alg` twice.) The opening sentences (exactly one
  field, none means ordinary mail, both fields dropped, ASCII and not
  oversize) are unchanged.
- **Check 2** unchanged: "the statement bytes" are the payload.
- **Check 3:** "`<tt>k</tt>` names exactly one configured key" → "`<tt>kid</tt>`
  names exactly one configured key".
- **Check 4:** "over the received bytes" → "over the JWS Signing Input as
  received".
- **Check 5:** "(a) The bytes are UTF-8 without a byte-order mark, and parse as
  JSON with no repeated member name and no non-JSON constant. They validate
  against the schema, and `key_id` equals `k`." → "(a) The payload is UTF-8
  without a byte-order mark, and parses as JSON with no repeated member name
  and no non-JSON constant. It validates against the schema." (b) unchanged.

### 4.6 `sec-peer-outcomes`

The table is unchanged (a header failure is a check 1 failure: "mail,
demoted", no Control Notice; Q6). In "Who is told": "a configured `<tt>k</tt>`
alone is never enough" → "a configured `<tt>kid</tt>` alone is never enough".
This rewords a normative sentence (ledger 19-4).

### 4.7 `sec-peer-replay`, `sec-peer-edges`

No change.

### 4.8 `sec-peer-keys`, "Configuration"

First list item: "a `<tt>key_id</tt>` occurs twice, across all peers (the
receiver selects a key by `<tt>k</tt>` alone);" → "a key id occurs twice, across
all peers (the receiver selects a key by `<tt>kid</tt>` alone);". The `k` is on
the next source line (finding 17).

### 4.9 `sec-peer-keys`, "Verification policy"

First sentence: "Verification is Ed25519 as specified in `<xref
target="RFC8032"/>`, with the cofactorless equation …" → "Verification is
Ed25519 as specified in `<xref target="RFC8032"/>`, which is the JWS algorithm
`Ed25519` of `<xref target="RFC9864"/>`, with the cofactorless equation …". The
"[k]A" in the equation is the hash scalar and stays. The rest is unchanged.

### 4.10 `sec-peer-security`, "Parsing hostile input"

"It verifies the signature over the exact bytes received before parsing
anything, defines no canonicalization …" → "Before it verifies, it reads only
the protected header, which is small and has exactly two members; it verifies
the signature over the exact bytes received before parsing the statement,
defines no canonicalization …". The rest of the paragraph is unchanged.

### 4.11 `sec-peer-control`

- First `<t>`: remove "`<tt>key_id</tt>`, " from the member list.
- **Form:** "carried in an `AMAP-Peer-Control` header field with the `k`, `s`
  and `b` grammar of sec-peer-carriage, signed with the same per-Runtime key."
  → "carried in an `<tt>AMAP-Peer-Control</tt>` header field, as a JWS in the form
  of `<xref target="sec-peer-carriage"/>`, signed with the same per-Runtime
  key." The rest of the paragraph stays.
- "Receiving one" ("applies checks 1 to 5 … with `AMAP-Peer-Control` and the
  control schema in place of the statement's") is unchanged and now brings the
  JWS checks with it.

### 4.12 `sec-peer-conformance`, the artifact table

- peer-statement row, Required cell: `v, kind, id, from, to, ts, subject,
  body_sha256, attachments`; "the payload of a JWS in exactly one
  `<tt>AMAP-Peer-Statement</tt>` field (`<xref target="sec-peer-carriage"/>`)"
  replaces "carried in exactly one … field with the tags `k`, `s` and `b`".
- peer-control row: the same, with `v, kind, id, from, to, ts, about, outcome,
  cause` and `AMAP-Peer-Control`.

Neither cell carries a keyword. The sub-class bullets are unchanged.

### 4.13 `fixtures/peer-signed/make_cases.py`: the cases

**Renamed, in place** (`git mv` the old case file first; the call order and so
every id stays):

| Old | New | Candidate | Expect |
|---|---|---|---|
| `mail-header-padding` | `mail-jws-padding` | payload segment followed by `=` | mail, `header_encoding` |
| `mail-header-unknown-tag` | `mail-jws-four-segments` | a fourth segment after the signature | mail, `header_encoding` |
| `mail-header-k-pattern` | `mail-jws-kid-pattern` | header `{"alg":"Ed25519","kid":"../../etc"}`, signed | mail, `header_encoding` |
| `mail-key-id-mismatch` | `mail-jws-header-altered` | signed under `{"alg":"Ed25519","kid":"test1"}`, sent as `{"kid":"test1","alg":"Ed25519"}` | mail, `signature` |

**Kept with new content:** `mail-header-non-ascii` (a valid JWS followed by
`é`), `mail-signature-length` (signature segment of 63 bytes),
`mail-header-oversize`, `mail-unknown-key` (header `kid` `test9`, signed by
`test1`), `mail-signature-invalid` (payload altered after signing),
`control-bad-signature`, `control-field-carrying-statement`,
`control-in-statement-field`, `control-and-statement-together`. Their
expectations do not change. Descriptions that name `k`, `s` or `b` are
reworded: `mail-unknown-key` "kid test9 names no configured key.";
`mail-signature-length` "The signature segment decodes to 63 bytes.";
`config-duplicate-key-id-across-peers` "… the receiver selects by kid alone
…".

**New, appended at the end of `build()`** in this order, each with one
`stmt()` or `cstmt()`. Unless stated, the header is signed as sent with
`test1`, and the expectation is `pre("mail", "header_encoding")`:

| Case | Header, or what differs | Expect |
|---|---|---|
| `mail-jws-alg-none` | `{"alg":"none","kid":"test1"}` | |
| `multi-jws-unsecured` | `{"alg":"none"}`, signature segment empty (an Unsecured JWS: three check 1 failures, one outcome) | |
| `mail-jws-alg-eddsa` | `{"alg":"EdDSA","kid":"test1"}` (a valid Ed25519 signature, so a verifier taking `EdDSA` as Ed25519 would place it) | |
| `mail-jws-alg-other` | `{"alg":"HS256","kid":"test1"}` | |
| `mail-jws-alg-case` | `{"alg":"ed25519","kid":"test1"}` | |
| `mail-jws-typ` | adds `"typ":"JWT"` | |
| `mail-jws-jwk` | adds `"jwk":{"kty":"OKP","crv":"Ed25519","x":<test1's public key, base64url>}` | |
| `mail-jws-jku` | adds `"jku":"https://keys.example/jwks.json"` | |
| `mail-jws-crit` | adds `"crit":["exp"]` | |
| `mail-jws-b64` | adds `"b64":true` | |
| `mail-jws-unknown-member` | adds `"x-amap":"1"` | |
| `mail-jws-no-kid` | `{"alg":"Ed25519"}` | |
| `mail-jws-duplicate-member` | `{"alg":"none","kid":"test1","alg":"Ed25519"}` | |
| `mail-jws-two-segments` | header and payload only | |
| `mail-jws-detached-payload` | payload segment empty | |
| `mail-jws-header-oversize` | the default header padded with spaces before `}` to 257 bytes | |
| `peer-jws-header-at-limit` | the same, 256 bytes | `peer(st)` |
| `peer-jws-member-order` | `{"kid":"test1","alg":"Ed25519"}`, signed as sent | `peer(st)` |
| `mail-jws-payload-only-signature` | correct header; signature over the payload bytes alone | mail, `signature` |
| `mail-statement-key-id` | correct JWS; payload is the statement plus `"key_id":"test1"` | mail, `statement_schema` |
| `control-jws-alg-eddsa` | a Control Notice (`cstmt()`, `receiver-host-a.json`) with `{"alg":"EdDSA","kid":"test3"}` | `pre("drop", "header_encoding")` |

Total 135 cases (Q4 A). Each description says what the case breaks, in the
style of the existing ones.

### 4.14 `fixtures/peer-signed/check_cases.py`

As finding 4. The verification logic (prototyped):

```python
def parse_field(value):
    if isinstance(value, dict):
        raise Outcome("mail", "header_size" if value.get("oversize") else "header_encoding")
    if any(ord(c) > 0x7F for c in value):
        raise Outcome("mail", "header_encoding")
    segs = re.sub(r"[ \t\r\n]", "", value).split(".")
    if len(segs) != 3:
        raise Outcome("mail", "header_encoding")
    try:
        hb, sb, sig = (_b64u(x) for x in segs)
        if len(hb) > MAX_HEADER_BYTES or len(sb) > MAX_STATEMENT_BYTES or len(sig) != 64:
            raise ValueError("size")
        h = _strict_json(hb)
    except (ValueError, UnicodeError):
        raise Outcome("mail", "header_encoding")
    if not isinstance(h, dict) or set(h) != {"alg", "kid"} or h["alg"] != "Ed25519" \
            or not isinstance(h["kid"], str) or not KEY_ID.match(h["kid"]):
        raise Outcome("mail", "header_encoding")
    return h["kid"], f"{segs[0]}.{segs[1]}".encode("ascii"), sb, sig
```

`_authenticate` then verifies `ed25519_ref.verify(pk, signing_input, sig)`
and no longer compares `st["key_id"]`. The module docstring and the
`mime_candidate` code are otherwise unchanged.

### 4.15 `app-h`, Conformance Suite

- The roster sentence: "**65 fixtures — 22 valid and 43 invalid**".
- The table: the row `invalid/statement-key-id-empty.json` becomes
  `invalid/statement-key-id.json` (it moves in the sort order: after
  `statement-in-reply-to-leading-dash`, before `statement-missing-attachments`),
  and a row `invalid/control-key-id.json` / `peer-control.schema.json` is added
  before `invalid/control-kind-peer.json`. `check_render.py` checks the counts,
  not the rows: compare the table with `ls fixtures/*/statement-*
  fixtures/*/control-*` by eye.
- "`cases/`: 114 sequences" → "135 sequences" (ledger 19-5). Nothing else in
  the appendix names the field form.

### 4.16 The stamp rewording (orchestrator addition)

- `sec-peer-exposure`: "A Peer Notice asserting exposure, with the stamp in
  `message.sender_exposure`:" → "… with the exposure record in
  `message.sender_exposure`:".
- `sec-peer-security`, "Authenticated is not trustworthy": "and absence of the
  stamp means that nothing was assessed." → "and absence of the exposure record
  means that nothing was assessed."
- `draft/peer/coverage.toml`, entry `09d306325d6d`: note "Runtime behaviour
  when computing the stamp." → "Runtime behaviour when computing the exposure
  record."

None carries a keyword.

### 4.17 `app-history`, Changes

Add one bullet after "Identifier length":

> **Signed statements are compact JWS.** A Peer Statement or Control Notice is
> now the payload of a JWS in the compact serialization
> (`<xref target="RFC7515"/>`), replacing the `k`, `s` and `b` tags. The
> protected header is exactly `alg`, which is `Ed25519`
> (`<xref target="RFC9864"/>`), and `kid`, in at most 256 bytes; any other
> member or algorithm fails check 1. `kid` replaces the `key_id` member, which
> both schemas drop, since the signature now covers it. `v` stays 1: a
> statement in either form fails the other form's check 1, so no receiver reads
> it under the wrong rules. The 12288-octet field limit still holds an
> 8192-byte statement with its header, folded at 78 columns. The open question
> on a standard signed envelope is answered; SPIFFE remains open.

The last bullet ("The open question on identity between Runtimes moved here")
stays.

### 4.18 Schema descriptions

- `peer-statement`: "The sending runtime signs the statement's exact UTF-8
  bytes with Ed25519 and ships both in one AMAP-Peer-Statement header field
  (section \"Carriage, and the Candidate the Verifier Sees\"); the receiving
  runtime verifies the signature over the received bytes before parsing, then
  validates against this schema." → "The sending runtime signs the
  statement's exact UTF-8 bytes as the payload of a compact JWS with alg
  Ed25519, carried in one AMAP-Peer-Statement header field (section
  \"Carriage, and the Candidate the Verifier Sees\"); the receiving runtime
  verifies the signature before parsing the payload, then validates it against
  this schema. The signing key is named by the JWS header's kid, not by a
  member here." Remove `key_id` from `required` and `properties`.
- `peer-control`: "Carried in an AMAP-Peer-Control header field with the same
  k/s/b grammar as AMAP-Peer-Statement, signed with the same per-runtime key;"
  → "Carried as the payload of a compact JWS in an AMAP-Peer-Control header
  field, in the same form as AMAP-Peer-Statement, signed with the same
  per-runtime key;". Remove `key_id` from `required` and `properties`.

Then `make -C draft sync` rewrites both blocks in `app-f`.

### 4.19 `draft/peer/coverage.toml`

- Delete the entry `3ed8a813d2f2` ("The signed key_id MUST equal k.").
- `354220739700` → id `32e3d6d5fc42`, text "… a configured kid alone is never
  enough:", class and fixtures unchanged.
- The `app-h` count sentence is outside coverage scope (no entry).
- Add, in `sec-peer-carriage`:

```toml
[[sentence]]
id = "0569f23c9196"
section = "sec-peer-carriage"
class = "fixture"
fixtures = ["peer-signed/cases/mail-jws-alg-none.json", "peer-signed/cases/mail-jws-alg-eddsa.json", "peer-signed/cases/mail-jws-typ.json", "peer-signed/cases/mail-jws-jwk.json", "peer-signed/cases/mail-jws-no-kid.json", "peer-signed/cases/mail-jws-kid-pattern.json", "peer-signed/cases/peer-jws-member-order.json"]
text = "The protected header MUST contain exactly two members: alg, whose value is Ed25519 (), and kid, which names the signing key () and matches ^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$."

[[sentence]]
id = "ee21d10bb4e4"
section = "sec-peer-carriage"
class = "fixture"
fixtures = ["peer-signed/cases/mail-jws-header-oversize.json", "peer-signed/cases/peer-jws-header-at-limit.json"]
text = "The protected header MUST NOT exceed 256 bytes."
```

- The `09d306325d6d` note (section 4.16).

If the final wording differs, take ids from `python3
draft/tools/check_coverage.py draft/peer/draft-ammp-peer.xml --emit`; never
leave an entry unclassified.

### 4.20 References

Normative, before `RFC8032` (the file keeps xml2rfc's `sortRefs`):

```xml
<reference anchor="RFC7515" target="https://www.rfc-editor.org/info/rfc7515">
  <front>
    <title>JSON Web Signature (JWS)</title>
    <author fullname="M. Jones" initials="M." surname="Jones"/>
    <author fullname="J. Bradley" initials="J." surname="Bradley"/>
    <author fullname="N. Sakimura" initials="N." surname="Sakimura"/>
    <date month="May" year="2015"/>
  </front>
  <seriesInfo name="RFC" value="7515"/>
  <seriesInfo name="DOI" value="10.17487/RFC7515"/>
</reference>
<reference anchor="RFC9864" target="https://www.rfc-editor.org/info/rfc9864">
  <front>
    <title>Fully-Specified Algorithms for JOSE and COSE</title>
    <author fullname="M. Jones" initials="M." surname="Jones"/>
    <author fullname="O. Steele" initials="O." surname="Steele"/>
    <date month="October" year="2025"/>
  </front>
  <seriesInfo name="RFC" value="9864"/>
  <seriesInfo name="DOI" value="10.17487/RFC9864"/>
</reference>
```

Informative, before `RFC8792` (Q3 A):

```xml
<reference anchor="RFC8037" target="https://www.rfc-editor.org/info/rfc8037">
  <front>
    <title>CFRG Elliptic Curve Diffie-Hellman (ECDH) and Signatures in JSON Object Signing and Encryption (JOSE)</title>
    <author fullname="I. Liusvaara" initials="I." surname="Liusvaara"/>
    <date month="January" year="2017"/>
  </front>
  <seriesInfo name="RFC" value="8037"/>
  <seriesInfo name="DOI" value="10.17487/RFC8037"/>
</reference>
```

Indent them like the neighbouring entries. Q8 lists what to confirm.

### 4.21 Counts outside the drafts

`README.md` line 27: "**132 fixtures**" → "**133 fixtures**".
`CONTRIBUTING.md` line 36: "# 132 fixtures checked" → "# 133 fixtures
checked"; line 37: "# 114 signed peer cases" → "# 135 signed peer cases".

## 5. Proposed ledger

Rows for `revision/ledger.md`. All in the companion. Ids are for the
recommended text (section 4).

| Id | Section (anchor) | -00 sentence (start) | Outcome | New text, or where the property is stated | Mechanism now lives |
|---|---|---|---|---|---|
| 19-1 | companion `sec-peer-carriage` | (new; no -00 sentence) | add | "The protected header MUST contain exactly two members: alg, whose value is Ed25519 (), and kid, which names the signing key () and matches ^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$." (`0569f23c9196`). D12: the statement and Control Notice are compact JWS with exactly `alg` and `kid`. Interop: both sides must agree on the one header a verifier accepts; safety against the other side: a header that names its own algorithm or key (`none`, `EdDSA`, `jwk`, `jku`) would let a sender choose how it is verified. Check 1 enforces it. Classified `fixture` with the new `mail-jws-*` cases and `peer-jws-member-order`. Operator answers (date) | — |
| 19-2 | companion `sec-peer-carriage` | "The signed key_id MUST equal k." (`3ed8a813d2f2`) | restate | The property, that the key the receiver selects is bound by the signature, is now stated by `0569f23c9196`: `kid` is in the protected header, which the signature covers ("so the key id is in the header, where the signature covers it"). `key_id` leaves both schemas (D12). The coverage entry and the case `mail-key-id-mismatch` go; `mail-jws-header-altered` pins that the header is signed | — |
| 19-3 | companion `sec-peer-carriage` | (new) | add | "The protected header MUST NOT exceed 256 bytes." (`ee21d10bb4e4`). Interop: the verifier parses the header before the signature is checked and needs a bound both sides know, and a sender must know that its field fits the 12288-octet limit (256 + 8192 bytes folded at 78 columns: 11795 octets). Unsure: the number is the editor's (Q1). Classified `fixture` with `mail-jws-header-oversize` and `peer-jws-header-at-limit`. Operator answers (date) | — |
| 19-4 | companion `sec-peer-outcomes` | "A Control Notice () MUST be sent only when every one of these holds; a configured k alone is never enough:" (`354220739700`) | keep | "… a configured kid alone is never enough:" (`32e3d6d5fc42`). The key selector's new name; requirement unchanged. Re-keyed in `draft/peer/coverage.toml`, `fixture` as before | — |
| 19-5 | companion `app-h` | "cases/: 114 sequences of candidates and events …" (`dcda60002507`, row 02-12) | keep | "cases/: 135 sequences of candidates and events …" (`5cc15af9bc3d`). The count follows the regenerated suite; the requirement (every step's outcome MUST be reached) is unchanged. Outside coverage scope | — |

The interop test, row by row: 19-1, without the sentence two implementations
could disagree on which headers to accept, and a lax one could be made to
verify with a key or algorithm the sender chose. 19-2, the old rule protected
against a `k` that differed from the signed `key_id`; with `kid` signed, there
is nothing left to compare. 19-3, without a shared bound a receiver may refuse
a header a sender considers conforming, or parse an unbounded unauthenticated
header. 19-4 and 19-5 are renames and counts.

## 6. Acceptance

| # | Criterion | Check |
|---|---|---|
| A1 | (brief) The companion's carriage, verification steps, Control Notices, outcomes table and IANA text describe the JWS form only. | `grep -n '<tt>k</tt>\|<tt>s</tt>\|<tt>b</tt>\|k=\|key_id\|tags' draft/peer/draft-ammp-peer.xml` prints nothing outside the Changes entry ("`k`, `s` and `b` tags") and the schema blocks (none, after sync). The carriage figure reads `<header>.<payload>.<signature>`. |
| A2 | (brief) `check_cases.py` reports every case as expected. | `python3 fixtures/validate.py` ends "135 signed peer cases and 10 MIME cases checked, RFC 8032 vectors ok, 0 unexpected." |
| A3 | (brief) Ledger rows and coverage classes (in `draft/peer/coverage.toml`). | Rows 19-1 to 19-5 in `revision/ledger.md`, whose ids match `normdiff` (section 7, step 2); `check_coverage` for the companion: 0 unclassified, OK. |
| A4 | (brief) The gate passes. | `python3 fixtures/validate.py && make -C draft`; `git status --porcelain dist/` empty afterwards; `make -C draft reproducible`. |
| A5 | (brief) Protected header exactly `alg` and `kid`; `alg` `Ed25519`; refused: any other `alg` (including `EdDSA` and `none`), `typ`, `jwk`, `jku`, `x5u`, `x5c`, `crit`, `b64`, any unknown member; one sentence on why no `typ`. | Read section 4.3's three bullets in the source; `grep -c 'There is no <tt>typ</tt>' draft/peer/draft-ammp-peer.xml` is 1. |
| A6 | (brief) `key_id` removed from both schemas; `v` stays 1; the rule that the signed `key_id` equals `k` is gone. | `grep -c key_id schemas/peer-statement.schema.json schemas/peer-control.schema.json` gives 0 and 0; `python3 -c "import json;[print(json.load(open(f'schemas/peer-{n}.schema.json'))['properties']['v']) for n in ('statement','control')]"` prints `{'type': 'integer', 'const': 1}` twice; `grep -c 'signed <tt>key_id</tt>' draft/peer/draft-ammp-peer.xml` is 0. |
| A7 | (brief) Kept: the strict Ed25519 rules and configured keys in "Keys"; the 8192-byte limit; the 12288 limit recomputed. | `normdiff` shows no change to `sec-peer-keys` sentences; "A statement MUST NOT exceed 8192 bytes." and the 12288 sentence are unchanged; the Changes entry states the recomputation; section 7 step 9 prints a field body ≤ 12288. |
| A8 | (brief) Control Notices change the same way. | `sec-peer-control` "Form" names the JWS form; `control-jws-alg-eddsa` expects drop, `header_encoding`; all `control-*` cases pass. |
| A9 | (brief) References RFC 7515, RFC 8037 and RFC 9864; the open question on JWS removed, SPIFFE kept. | `grep -c 'anchor="RFC7515"\|anchor="RFC8037"\|anchor="RFC9864"' draft/peer/draft-ammp-peer.xml` is 3; `grep -o 'xref target="RFC\(7515\|8037\|9864\)"' draft/peer/draft-ammp-peer.xml | sort | uniq -c` shows each cited at least once; `sec-open-questions` names SPIFFE and not JWS or COSE. |
| A10 | (brief) `make_cases.py` and `check_cases.py` produce and check JWS; every signed case regenerated. | `grep -rl 'k=\|; s=' fixtures/peer-signed/cases fixtures/peer-signed/mime` prints nothing; running `python3 fixtures/peer-signed/make_cases.py` a second time leaves `git status` unchanged. |
| A11 | (brief) New invalid cases cover at least `alg` `none`, `EdDSA`, another `alg`, `typ`, embedded `jwk`, `crit`, an unknown member, a missing `kid`, a wrong number of segments, padding. | `ls fixtures/peer-signed/cases/` holds `mail-jws-alg-none`, `mail-jws-alg-eddsa`, `mail-jws-alg-other`, `mail-jws-typ`, `mail-jws-jwk`, `mail-jws-crit`, `mail-jws-unknown-member`, `mail-jws-no-kid`, `mail-jws-two-segments`, `mail-jws-four-segments`, `mail-jws-padding`, with the expectations of section 4.13. |
| A12 | (own) Each new header case fails because of its header, not by accident. | Section 7 step 7: every case named there carries a valid Ed25519 signature over its own signing input. |
| A13 | (own) No existing case changed except as section 4.13 says. | Section 7 step 6: only `mail-key-id-mismatch` → `mail-jws-header-altered` differs once field values and descriptions are masked. |
| A14 | (own) Every invalid `statement-*` and `control-*` fixture fails for its own reason only. | Section 7 step 4: one error each; `statement-key-id` and `control-key-id` fail on `key_id` alone. |
| A15 | (own) The stamp rewording (orchestrator addition). | `grep -n -i 'stamp' draft/peer/draft-ammp-peer.xml draft/peer/coverage.toml schemas/peer-*.json fixtures/peer-signed/*.py fixtures/peer-signed/*.json` shows only "timestamp" / "Timestamps" and the `datetime ... .timestamp()` call. |
| A16 | (own) Counts follow the gate. | `app-h`: "65 fixtures — 22 valid and 43 invalid" (checked by `check_render`) and "135 sequences"; README 133; CONTRIBUTING 133 and 135. CLAUDE.md lines 64 and 157 are listed for the orchestrator (section 3). |
| A17 | (own) The browser validator agrees, and `docs/` is what `site/` builds. | `node site/tools/test_validator.mjs` ends "AGREE" with 133 fixtures; `python3 site/build_site.py --check` prints "docs/ matches site/". |
| A18 | (own) The core is untouched. | `git diff --stat rev-01 -- draft/draft-amap.xml draft/coverage.toml dist/draft-rapp-ammp-01.*` is empty; `normdiff` reports no change in the core. |
| A19 | (own) Scope. | `git diff --name-only rev-01` lists only the files of section 3 (plus the case files and `docs/`); nothing under `spec/`, `.claude/`, `IMPLEMENTING.md` or `CLAUDE.md`. |

## 7. Verification

From the repository root, on the step branch.

```sh
# 1. the gate (A2, A4, A16)
python3 fixtures/validate.py && make -C draft && git status --porcelain dist/ && make -C draft reproducible

# 2. normative diff (A3, A18): core none; companion 2 added, 1 removed, 2 changed
python3 draft/tools/normdiff.py rev-01
#    added 0569f23c9196 and ee21d10bb4e4; removed 3ed8a813d2f2;
#    changed 354220739700 -> 32e3d6d5fc42 and dcda60002507 -> 5cc15af9bc3d.
#    Each has its ledger row (19-1 to 19-5).

# 3. old form gone (A1, A6, A10)
grep -n '<tt>k</tt>\|<tt>s</tt>\|<tt>b</tt>\|k=\|key_id\|tags' draft/peer/draft-ammp-peer.xml
grep -c key_id schemas/peer-statement.schema.json schemas/peer-control.schema.json
grep -rl 'k=\|; s=' fixtures/peer-signed/cases fixtures/peer-signed/mime

# 4. invalid statement/control fixtures fail for their own reason (A14)
python3 - <<'EOF'
import glob, json, os, sys
sys.path.insert(0, "fixtures")
import validate as V
for f in sorted(glob.glob("fixtures/invalid/statement-*.json") + glob.glob("fixtures/invalid/control-*.json")):
    errs = V.check_document(os.path.basename(f), json.load(open(f)))
    print(len(errs), os.path.basename(f), errs)
EOF
#    every line starts with 1; only statement-key-id and control-key-id mention key_id.

# 5. regeneration is stable (A10)
python3 fixtures/peer-signed/make_cases.py && git status --porcelain fixtures/peer-signed

# 6. existing cases unchanged apart from field values (A13)
python3 - <<'EOF'
import json, os, subprocess
ren = {"mail-header-padding": "mail-jws-padding", "mail-header-unknown-tag": "mail-jws-four-segments",
       "mail-header-k-pattern": "mail-jws-kid-pattern", "mail-key-id-mismatch": "mail-jws-header-altered"}
def mask(o):
    if isinstance(o, list):
        if len(o) == 2 and isinstance(o[0], str) and o[0].lower().startswith("amap-peer") and isinstance(o[1], str):
            return [o[0], "<FIELD>"]
        return [mask(x) for x in o]
    if isinstance(o, dict):
        return {k: ("" if k == "description" else mask(v)) for k, v in o.items()}
    return o
names = subprocess.run(["git", "ls-tree", "--name-only", "rev-01", "fixtures/peer-signed/cases/"],
                       capture_output=True, text=True).stdout.split()
diff = []
for p in names:
    n = os.path.basename(p)[:-5]
    old = json.loads(subprocess.run(["git", "show", f"rev-01:{p}"], capture_output=True, text=True).stdout)
    new = json.load(open(f"fixtures/peer-signed/cases/{ren.get(n, n)}.json"))
    if mask(old) != mask(new):
        diff.append(n)
print(len(names), diff)
EOF
#    expected: 114 ['mail-key-id-mismatch']

# 7. new header cases carry a valid signature over their own input (A12)
python3 - <<'EOF'
import base64, glob, json, re, sys
sys.path.insert(0, "fixtures/peer-signed")
import ed25519_ref
pub = {v["key_id"]: bytes.fromhex(v["public_key"])
       for v in json.load(open("fixtures/peer-signed/rfc8032-vectors.json"))["vectors"]}
d = lambda x: base64.urlsafe_b64decode(x + "=" * (-len(x) % 4))
for name in ["mail-jws-alg-none", "mail-jws-alg-eddsa", "mail-jws-alg-other", "mail-jws-alg-case",
             "mail-jws-typ", "mail-jws-jwk", "mail-jws-jku", "mail-jws-crit", "mail-jws-b64",
             "mail-jws-unknown-member", "mail-jws-no-kid", "mail-jws-duplicate-member",
             "mail-jws-kid-pattern", "mail-jws-header-oversize", "peer-jws-header-at-limit",
             "peer-jws-member-order", "mail-statement-key-id", "control-jws-alg-eddsa"]:
    c = json.load(open(f"fixtures/peer-signed/cases/{name}.json"))["steps"][0]["candidate"]
    v = [x for n, x in c["fields"] if n.lower().startswith("amap-peer")][0]
    h, p, s = re.sub(r"[ \t\r\n]", "", v).split(".")
    key = pub["test3" if name.startswith("control") else "test1"]
    print(ed25519_ref.verify(key, f"{h}.{p}".encode(), d(s)), len(d(h)), name)
EOF
#    every line starts with True; header lengths 257 and 256 for the two cap cases.

# 8. stamp (A15)
grep -n -i 'stamp' draft/peer/draft-ammp-peer.xml draft/peer/coverage.toml schemas/peer-*.json fixtures/peer-signed/*.py fixtures/peer-signed/*.json

# 9. the field limit (A7)
python3 -c "
import math
b = lambda n: math.ceil(n * 4 / 3)
c = b(256) + 1 + b(8192) + 1 + b(64)
folds = math.ceil((c - (78 - len('AMAP-Peer-Statement:') - 1)) / 77)
print(c, folds, 1 + c + 3 * folds, 1 + c + 3 * folds <= 12288)"
#    11353 147 11795 True

# 10. references and the open question (A9)
grep -c 'anchor="RFC7515"\|anchor="RFC8037"\|anchor="RFC9864"' draft/peer/draft-ammp-peer.xml
sed -n '/anchor="sec-open-questions"/,/<\/section>/p' draft/peer/draft-ammp-peer.xml

# 11. site (A17)
node site/tools/test_validator.mjs
python3 site/build_site.py --check

# 12. scope (A18, A19)
git diff --stat rev-01 -- draft/draft-amap.xml draft/coverage.toml spec/ .claude/ IMPLEMENTING.md CLAUDE.md
```

## 8. Deviations

1. **A fixture is repurposed, not kept** (Q5 A). `invalid/statement-key-id-empty.json`
   tests a pattern on a member that no longer exists. It is moved with
   `git mv` to `statement-key-id.json` and pins the old shape instead, as step
   17 did for the `attestation` fixtures. Nothing is loosened: no other rule
   depended on it.
2. **Four signed cases are renamed and one loses its rule.**
   `mail-key-id-mismatch` tests a rule the brief removes; its successor
   `mail-jws-header-altered` keeps the same position and id and pins that the
   header is signed. The three `mail-header-*` cases whose rule changed form
   take `mail-jws-*` names. `mail-header-non-ascii`, `mail-header-oversize` and
   `mail-two-headers*` keep their names: their rules are unchanged, and
   coverage names two of them.
3. **A header cap is added** (Q1 A). The brief names only the field limit; the
   cap is what makes the field limit computable for the JWS form, and the
   verifier parses the header before verifying.
4. **The core is not touched.** The Stage 3 conventions give the core one
   shared wire-changes entry that steps 16, 17, 18 and 21 extend; this step's
   change is the companion's, so its entry is in the companion's Changes.

## 9. Out of scope

- Renaming `AMAP-Peer-Statement` and `AMAP-Peer-Control`, the IANA registry and
  the `amap.router@` example address: step 20.
- `contract_version` `"1"`: step 21.
- The site's prose (`site/src/*.html`), which describes the posted -00; only
  the validator's schemas and `docs/` are regenerated.
- Code comments in `check_cases.py` and `make_cases.py` that cite
  `spec/peer-origin.md` section numbers (§5.2 and so on): a known-open item in
  CLAUDE.md.
- A signed origin statement for outgoing mail in the core (the step 18 open
  question): not specified in -01.
- Key distribution (SPIFFE, DNS): stays the open question.

## Operator answers (2026-12-22)

- **Q1 to Q7: the plan's recommendations**, as written: a 256-byte cap on the
  decoded protected header and the 12288-octet field limit kept; `v` stays 1,
  explained once in the companion's Changes entry; RFC 7515 and RFC 9864
  normative, RFC 8037 informative; the 21 new and 4 renamed signed cases (135);
  `git mv` of `invalid/statement-key-id-empty.json` to `statement-key-id.json`
  and a new `invalid/control-key-id.json` (133 fixtures); header failures handled
  as today; no new base64url canonicity rule.
- **Q8:** not checked online in this step. The facts stay as the plan wrote them
  and are listed as unverified for the editor to confirm before posting.
- **`CLAUDE.md`:** the orchestrator makes the count edits (133 fixtures, 47
  valid, 86 invalid; 135 signed peer cases), approved by the operator. The
  implementer does not edit `CLAUDE.md`.

The orchestrator made the approved `CLAUDE.md` count edits (2026-12-22): 133
fixtures (47 valid, 86 invalid) on lines 63, 64 and 155, and 135 signed peer
cases on lines 64 and 157.
