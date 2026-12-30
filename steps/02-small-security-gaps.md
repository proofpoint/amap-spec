# Step 02: Review corrections: small security gaps

Merge: operator. The step can be done as briefed, and no row of the Decisions
table, of `revision/DESIGN.md` section 2, or of `CLAUDE.md` "Posture" has to
change. No `.claude/`, `STEP-LOOP.md`, `.github/`, `spec/` or `CLAUDE.md` edit is
needed from the implementer; the `CLAUDE.md` lines whose counts go stale are listed
in section 3 for the orchestrator.

## Questions for the operator

The plan is written for the recommended option of each.

**Q1. The wording of the invariant's last sentence (M16).** The brief asks for a
proposal. It appears twice in the core, in the Introduction and in "The
load-bearing invariant", and twice on the site.
- A (recommended): "A compromised Agent or Connector can cause any send that the
  Runtime's policy allows, but it cannot reach the Runtime's credentials or get past
  the Runtime's enforcement." States the power and the limit, claims no "at most",
  and agrees with what `README.md` already says ("A compromised agent can still
  submit requests that policy permits").
- B: "A compromised Agent or Connector can at most make requests that the Runtime's
  policy allows." Shorter, but "at most" is still untrue: Security Considerations
  names a full disk and a DNS lookup as further effects.
- C: only the limit: "A compromised Agent or Connector cannot reach the Runtime's
  credentials or get past its enforcement." True, but silent on the point the finding
  makes.

Confidence: high. Reversal: C1, C2, C12, S1, S6, S10 below. No keyword, no wire effect.

**Q2. How far "not writable" reaches (B01).** The brief says that nothing in `peer/`
can be created, changed or removed from the Agent's side. If the Agent can write the
Namespace root, it can rename `peer/` and put its own directory there without touching
anything inside.
- A (recommended): add "or replace the tree itself" to the rule, and a rename of the
  tree to the prescribed check. Same property, one clause. A read-only mount over
  `peer/` already meets it.
- B: the brief's letter only. A Runtime that relies on permissions inside `peer/`
  passes the check and can still be given a forged tree.

Confidence: high. Reversal: one clause in P2, one sentence in P4, one paragraph of
`IMPLEMENTING.md` section 10.1, and a coverage entry and ledger row for each sentence.

## Operator answers (2026-12-30)

The operator answered "go with the recommendations": option A on Q1 and Q2.

- Q1: A. "A compromised Agent or Connector can cause any send that the
  Runtime's policy allows, but it cannot reach the Runtime's credentials or get
  past the Runtime's enforcement."
- Q2: A. The rule adds "or replace the tree itself", and the prescribed check
  adds a rename of the tree.

The `CLAUDE.md` count lines are the orchestrator's, with the operator's
approval, and are not part of the implementer's work.

## 1. Outcome

The Agent's side can never write `peer/`, and a second write attempt checks it. An
expired key stays expired when the clock steps back; one public key is configured
once. An identifier inside a document equals the one in its file name, or the document
is malformed. Peer message ids are at most 64 characters, in the prose and in three
schemas. Everything in a Peer Notice comes from verified content or from the Runtime.
The text says what establishes "same principal" and what a compromised Agent can do.
Suite: 146 fixtures (51 valid, 95 invalid) and 141 signed cases.

## 2. Findings

Everything in section 4 was applied to a copy of `HEAD` in a scratch directory (since
deleted) and run. Every "Replace" text occurs exactly once in its file.

1. **Baseline.** 136 fixtures (48 valid, 88 invalid), 138 signed cases, core 20,777
   words, companion 20,500.
2. **Prototype result.** `146 fixtures checked, 0 unexpected.` and `141 signed peer
   cases and 10 MIME cases checked, RFC 8032 vectors ok, 0 unexpected.` `make -C draft`
   passes; coverage in scope is core 104 (25 fixture, 3 informative, 76 operational)
   and companion 160 (64, 6, 90), 0 unclassified in both. `make -C draft reproducible`
   and `build_site.py --check` pass; `test_validator.mjs` prints 146 twice and `AGREE`.
   Core 21,059 words (cap 24,000), companion 21,154.
3. **Reasons unchanged.** Every existing `invalid/` fixture gives the same error list
   before and after. Each new one gives one error, `longer than maxLength 64`.
4. **Signed cases.** No existing case file changes; three are added. They go at the
   very end of `build()`, because ids come from a counter.
5. **The reference receiver used `now` for `not_after`.** With that line kept,
   `seq-key-expired-clock-back` places the second message, so the gap was real in the
   suite's own model. The freshness check does
   not cover it: its lower bound is H - P, so after a small step back a recent `ts` still
   passes.
6. **Loss of H needs no new rule.** After H is lost, admission reopens only with a
   floor above B + Fmax, so a statement is accepted only once the current clock itself is
   past B, and with it past any expiry seen before the loss. Do not add a sentence there.
7. **The invariant is stated twice in the core**, once in the Introduction in lower
   case ("agent", "runtime"). The brief names one place.
8. **A fixture's name is not an on-disk name.** `request-minimal.json` does not carry
   `req_id` "minimal". Without C9, the new identifier rule would tell an implementation to
   refuse every valid fixture.
9. **`maxLength` is in the validator's keyword subset**, in both validators.
10. **Header line.** `<`, 64 characters, `@`, a domain of at most 253 and `>` come to
    320, below the 998-octet limit the companion already cites. The limit is from the
    companion's own text; RFC 5322 was not read (no network).
11. **Not checked.** That a Linux mount point cannot be renamed or removed from inside its
    mount namespace: `unshare` is not permitted here. I3 relies on it, and the check it
    describes tests it.

## 3. Files

| File | Change |
|---|---|
| `draft/draft-amap.xml` | C1 to C13 |
| `draft/peer/draft-ammp-peer.xml` | P1 to P19; ten rows in the fixture table (4.4); three schema blocks by sync |
| `draft/coverage.toml`, `draft/peer/coverage.toml` | 4.3 |
| `schemas/peer-notice.schema.json`, `peer-statement.schema.json`, `peer-control.schema.json` | X1 to X8 |
| `fixtures/valid/`, `fixtures/invalid/` | 3 and 7 new files (4.4) |
| `fixtures/validate.py` | V1, V2: the NOT-CHECKED docstring only |
| `fixtures/peer-signed/check_cases.py` | K1 to K3 |
| `fixtures/peer-signed/make_cases.py` | three new cases (4.5) |
| `fixtures/peer-signed/cases/` | regenerated: 3 new files |
| `IMPLEMENTING.md` | I1 to I3 |
| `revision/ledger.md` | 4.6 |
| `README.md`, `CONTRIBUTING.md` | R1 to R3, counts |
| `site/src/` `implementers`, `how-it-works`, `glossary`, `validator`, `changelog` | S1 to S10 |
| `dist/`, `docs/`, `site/assets/validator-schemas.js` | regenerated, never by hand |

Read, and stating none of the changed rules or counts: `CONFORMANCE.md`,
`WORKFLOWS.md`, `draft/README.md`, and the other pages of `site/src/`. `README.md`
already states the invariant correctly.

**For the orchestrator, `CLAUDE.md`** (not the implementer): every `136` to `146`,
`(48 valid, 88 invalid)` to `(51 valid, 95 invalid)`, and every `138` signed cases to
`141`: lines 63, 64, 155 and 157.

**Order of work.** Edit sources, schemas and fixtures; then
`python3 fixtures/peer-signed/make_cases.py` (prints `wrote 141 cases and 10 MIME
cases`); `make -C draft sync`; coverage; `make -C draft`;
`node site/tools/gen_validator_schemas.mjs`; `python3 site/build_site.py`.

## 4. Interfaces

### 4.1 Exact replacements

Apply each to the named file. The JSON blocks inside the drafts are left to
`make -C draft sync`.

**C1** `draft/draft-amap.xml`. Replace:

```xml
compromised agent or connector can at most write a well-formed request that
the runtime then refuses.</t>
```

with:

```xml
compromised agent or connector can cause any send that the runtime's policy
allows, but it cannot reach the runtime's credentials or get past the runtime's
enforcement.</t>
```

**C2** `draft/draft-amap.xml`. Replace:

```xml
Runtime-side. A compromised Agent or Connector can at most write a well-formed
request that the Runtime then refuses.</t>
```

with:

```xml
Runtime-side. A compromised Agent or Connector can cause any send that the
Runtime's policy allows, but it cannot reach the Runtime's credentials or get
past the Runtime's enforcement.</t>
```

**C3** `draft/draft-amap.xml`. Replace:

```xml
fits in a file name of 255 octets.</t>
```

with:

```xml
fits in a file name of 255 octets.</t>
        <t>The <tt>req_id</tt> or <tt>notice_id</tt> inside a document MUST equal
the identifier in the document's file name; a document in which it differs is
malformed. A Runtime MUST reject such a Submit Request, with a Result under the
file name's identifier. A Connector drops such a Notice
(<xref target="sec-7-1"/>), and MUST treat such an Inbound Message as not
resolved and ignore such a Result.</t>
```

**C4** `draft/draft-amap.xml`. Replace:

```xml
It MUST drop, not surface, a Notice that fails either of two independent
checks:</t>
```

with:

```xml
It MUST drop, not surface, a Notice that fails any of three independent
checks:</t>
```

**C5** `draft/draft-amap.xml`. Replace:

```xml
Connector MUST run this check independently of schema validation and MUST
drop the Notice on failure exactly as it would a schema failure.</t>
          </li>
```

with:

```xml
Connector MUST run this check independently of schema validation and MUST
drop the Notice on failure exactly as it would a schema failure.</t>
          </li>
          <li>
            <t><strong>The identifier.</strong> The Notice's <tt>notice_id</tt>
equals the identifier in its file name (<xref target="sec-4-1"/>).</t>
          </li>
```

**C6** `draft/draft-amap.xml`. Replace:

```xml
components; <tt>message.id</tt> is never used as one.</t>
```

with:

```xml
components; <tt>message.id</tt> is never used as one. A document that names
another identifier than its file name does could attach a verdict to the wrong
request, or a body to the wrong Notice, so it is malformed
(<xref target="sec-4-1"/>).</t>
```

**C7** `draft/draft-amap.xml`. Replace:

```xml
<t>The drop rule of <xref target="sec-7-1"/> is two independent checks: this document is schema-valid and is caught only by the content_ref post-check
```

with:

```xml
<t>The drop rule of <xref target="sec-7-1"/> is three independent checks: this document is schema-valid and is caught only by the content_ref post-check
```

**C8** `draft/draft-amap.xml`. Replace:

```xml
make up the rest of the 136.</t>
```

with:

```xml
make up the rest of the 146.</t>
```

**C9** `draft/draft-amap.xml`. Replace:

```xml
<tt>directory-</tt> to peer-directory and <tt>roster-</tt> to roster.</t>
```

with:

```xml
<tt>directory-</tt> to peer-directory and <tt>roster-</tt> to roster. A
fixture's name is not a file name on the Volume: an implementation that reads a
fixture from a Namespace stores it under the identifier the document carries.</t>
```

**C10** `draft/draft-amap.xml`. Replace:

```xml
requires running both checks of <xref target="sec-7-1"/>.</t>
```

with:

```xml
requires running the second check of <xref target="sec-7-1"/> as well as the
first.</t>
```

**C11** `draft/draft-amap.xml`. Replace:

```xml
Runtime-minted notice identifier, not the provider <tt>message.id</tt>.</t>
        </li>
```

with:

```xml
Runtime-minted notice identifier, not the provider <tt>message.id</tt>.</t>
        </li>
        <li>
          <t>A document whose <tt>req_id</tt> or <tt>notice_id</tt> differs from
the identifier in its file name, treated as malformed
(<xref target="sec-4-1"/>).</t>
        </li>
```

**C12** `draft/draft-amap.xml`. Replace:

```xml
Request has no member for. The rule of one writer and one drainer is stated for
<tt>outbound/</tt>.</t>
        </li>
```

with:

```xml
Request has no member for. The rule of one writer and one drainer is stated for
<tt>outbound/</tt>. The invariant (<xref target="sec-3-2"/>) said that a
compromised Agent can at most write a request the Runtime refuses; it now says
that such an Agent can cause any send policy allows, and what it cannot do.</t>
        </li>
```

**C13** `draft/draft-amap.xml`. Replace:

```xml
so, and the Result's <tt>req_id</tt> also has the Submit Request's
character set.</t>
            </li>
```

with:

```xml
so, and the Result's <tt>req_id</tt> also has the Submit Request's
character set.</t>
            </li>
            <li>
              <t>The <tt>req_id</tt> or <tt>notice_id</tt> inside a document equals
the identifier in its file name (<xref target="sec-4-1"/>). A Runtime rejects a
Submit Request in which it differs, and a Connector drops such a Notice
(<xref target="sec-7-1"/>), does not resolve such an Inbound Message, and
ignores such a Result. The -00 said only that the file name is the authority for
paths.</t>
            </li>
```

**P1** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
document <tt>kind</tt> is <tt>peer</tt>. What a Connector does with a peer
```

with:

```xml
document <tt>kind</tt> is <tt>peer</tt>. That two Agents act for the same
principal is the operator's statement, made by an edge between them in the
authorization graph: the Runtime checks the edge (<xref target="sec-peer-edges"/>),
and has no other way to know. What a Connector does with a peer
```

**P2** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
applies to <tt>peer/</tt> unchanged: it is Runtime-owned; it MAY be mounted
read-only; a Connector MUST NOT require write access to it; only the Runtime
deletes from it; and its retention is conservative and age-based.</t>
```

with:

```xml
applies to <tt>peer/</tt>: it is Runtime-owned; a Connector MUST NOT require
write access to it; only the Runtime deletes from it; and its retention is
conservative and age-based.</t>
        <t><strong>Never writable by the Agent's side.</strong> What the core allows
where a deployment leaves <tt>inbound/</tt> writable does not carry over to
<tt>peer/</tt>. A Runtime MUST ensure that neither the Agent nor its Connector
can create, change or remove anything in <tt>peer/</tt>, or replace the tree
itself. An Agent that could write there could forge the one origin a Connector
presents as authenticated.</t>
```

**P3** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
<tt>notice_id</tt> character set (<xref target="sec-peer-corr"/>), and the
```

with:

```xml
<tt>notice_id</tt> character set and length (<xref target="sec-peer-corr"/>), and the
```

**P4** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
component reads. The prescribed operational check is a write attempt against
<tt>peer/</tt> from inside the admitting component, which MUST fail. The rule
is one-directional:
```

with:

```xml
component reads. The prescribed operational check is a write attempt against
<tt>peer/</tt> from inside the admitting component, and another from where the
Agent and its Connector run, with their privileges (<xref target="sec-peer-tree"/>);
both MUST fail. The second tries to create a file in the tree, to change and to
remove one that is there, and to rename the tree. The partition
is one-directional:
```

**P5** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
unguessable, with at least 128 bits of entropy, and MUST be spelled under the
<tt>notice_id</tt> character set (<tt>^[A-Za-z0-9_][A-Za-z0-9_.-]*$</tt>).
```

with:

```xml
unguessable, with at least 128 bits of entropy, and MUST be spelled under the
<tt>notice_id</tt> character set (<tt>^[A-Za-z0-9_][A-Za-z0-9_.-]*$</tt>) in at
most 64 characters, so that its encoded form fits on one line of a mail header.
```

**P6** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
the Namespace. The receiver MUST NOT publish <tt>references</tt> from headers;
it MAY derive them from its own ledger (<xref target="sec-peer-edges"/>). The
```

with:

```xml
the Namespace. The notice's <tt>preview</tt> is an excerpt of the verified body,
or is empty. The receiver MUST NOT take any other member of the Peer Notice, or of the Inbound
Message that holds its body, from a header or from mail content the statement does
not cover; it MAY derive <tt>references</tt> from its own ledger
(<xref target="sec-peer-edges"/>). The
```

**P7** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
<t><strong>Key.</strong> <tt>kid</tt> names exactly one configured key, valid at
the receiver's clock (not-before ≤ now ≤ not-after, inclusive).</t>
```

with:

```xml
<t><strong>Key.</strong> <tt>kid</tt> names exactly one configured key, and that
key is valid: not-before ≤ now and H ≤ not-after, both inclusive, where now is the
receiver's clock and H the latest time it has observed
(<xref target="sec-peer-replay"/>).</t>
```

**P8** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
key by <tt>kid</tt> alone);</t>
            </li>
```

with:

```xml
key by <tt>kid</tt> alone);</t>
            </li>
            <li>
              <t>a public key occurs twice, under two key ids or for two peers (its
holder could then sign as either);</t>
            </li>
```

**P9** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
<t>Validity is inclusive at both ends. Revocation is removing a key or ending
its validity.
```

with:

```xml
<t>Validity is inclusive at both ends. A key has expired once H
(<xref target="sec-peer-replay"/>) is later than its not-after time, and a
receiver MUST NOT accept it again because its clock has stepped back. Revocation
is removing a key or ending its validity.
```

**P10** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
<xref target="sec-peer-carriage"/>, signed with the same per-Runtime key. Its <tt>kind</tt> makes it impossible to read as a peer
statement, and the reverse. It carries
```

with:

```xml
<xref target="sec-peer-carriage"/>, signed with the same per-Runtime key. Its <tt>kind</tt> makes it impossible to read as a peer
statement, and the reverse. Its <tt>id</tt> is minted as a peer message id is
(<xref target="sec-peer-stmt"/>), and <tt>about</tt> is the <tt>id</tt> of the
statement it reports on, so each is at most 64 characters. It carries
```

**P11** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
(<xref target="AMMP" section="4.2" relative="#sec-4-2"/>) applies to <tt>peer/</tt> artifacts exactly as to
inbound ones: written by the Runtime, and deleted by the Runtime only.</t>
```

with:

```xml
(<xref target="AMMP" section="4.2" relative="#sec-4-2"/>) applies to <tt>peer/</tt> artifacts as to
inbound ones, without its exception for a writable <tt>inbound/</tt>: they are
written by the Runtime, and deleted by the Runtime only
(<xref target="sec-peer-tree"/>).</t>
```

**P12** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
write-authority partition, proven by the write probe, and verification placement
(<xref target="sec-peer-origin"/>);
```

with:

```xml
write-authority partition, and a <tt>peer/</tt> that the Agent and its Connector
cannot write, proven by the two write attempts, and verification placement
(<xref target="sec-peer-origin"/>);
```

**P13** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
origin. The write-authority partition and the placement of verification
(<xref target="sec-peer-origin"/>) exist to prevent that, and are checked by a
write probe rather than by configuration review.</t>
```

with:

```xml
origin. The write-authority partition and the placement of verification
(<xref target="sec-peer-origin"/>) exist to prevent that. An Agent that could write
its own <tt>peer/</tt> could forge the same origin, so the tree is never writable
by the Agent's side (<xref target="sec-peer-tree"/>). Both are checked by write
attempts rather than by configuration review.</t>
```

**P14** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
      <t><strong>Replay and clocks.</strong> A statement
```

with:

```xml
      <t><strong>Principals.</strong> The tree's claim that a peer acts for the same
principal is only as good as the operator's graph (<xref target="sec-peer-scope"/>).
An edge between Agents of different principals makes the claim false, and nothing
in this profile detects it.</t>
      <t><strong>Replay and clocks.</strong> A statement
```

**P15** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
including across a clock that steps backwards and a store that is lost. The
```

with:

```xml
including across a clock that steps backwards and a store that is lost. H also
keeps an expired key expired (<xref target="sec-peer-keys"/>). The
```

**P16** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
<strong>65 fixtures — 22 valid and 43 invalid</strong>.</t>
```

with:

```xml
<strong>75 fixtures — 25 valid and 50 invalid</strong>.</t>
```

**P17** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
<tt>cases/</tt>: 138 sequences
```

with:

```xml
<tt>cases/</tt>: 141 sequences
```

**P18** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
authorised peer senders holds write authority over <tt>peer/</tt>, and the
prescribed check is a write attempt from inside the admitting component
that must fail; intake isolation
```

with:

```xml
authorised peer senders holds write authority over <tt>peer/</tt>, nor do the
Agent and its Connector, and the prescribed check is a write attempt from
inside the admitting component and one from where the Agent runs, both of
which must fail; <tt>preview</tt> and every other published member taken only
from verified content; intake isolation
```

**P19** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
          <t><strong>Identifier length.</strong> A Peer Notice's
<tt>notice_id</tt> is at most 64 characters, as
<xref target="AMMP" section="4.1" relative="#sec-4-1"/> now requires of every
<tt>notice_id</tt>, and the peer-notice schema (<xref target="app-f"/>) says
so.</t>
        </li>
```

with:

```xml
          <t><strong>Identifier length.</strong> A Peer Notice's
<tt>notice_id</tt> is at most 64 characters, as
<xref target="AMMP" section="4.1" relative="#sec-4-1"/> now requires of every
<tt>notice_id</tt>, and the peer-notice schema (<xref target="app-f"/>) says
so. A peer message id is at most 64 characters too (<xref target="sec-peer-corr"/>),
wherever a Peer Notice, a Peer Statement or a Control Notice carries one, and so
is a Control Notice's own <tt>id</tt>; the three schemas say so.</t>
        </li>
        <li>
          <t><strong>Security gaps closed.</strong> The Agent and its Connector can
never write <tt>peer/</tt>, which the core's option of a writable
<tt>inbound/</tt> had allowed (<xref target="sec-peer-tree"/>), and the prescribed
check adds a write attempt from where they run (<xref target="sec-peer-origin"/>).
A key's expiry is judged by H, so an expired key stays expired when the clock
steps back, and a receiver refuses to load a configuration in which one public key
occurs twice (<xref target="sec-peer-verify"/>, <xref target="sec-peer-keys"/>).
<tt>preview</tt> comes from the verified body or is empty, and no member of a Peer
Notice or its body comes from a header or from content the statement does not cover
(<xref target="sec-peer-carriage"/>). The text says that an edge is the operator's
statement that two Agents act for the same principal
(<xref target="sec-peer-scope"/>).</t>
        </li>
```

**I1** `IMPLEMENTING.md`. Replace:

```text
*Serves:* core draft, "Volume Layout", "Obligations": "Commit sentinel".
```

with:

```text
*Serves:* core draft, "Volume Layout", "Obligations": "Commit sentinel" and
"Filename identifiers are the authority for paths".
```

**I2** `IMPLEMENTING.md`. Replace:

```text
Descriptor's `size_bytes` and `sha256`. A request that fails either check is
malformed. Because
```

with:

```text
Descriptor's `size_bytes` and `sha256`. A request that fails either check is
malformed. So is one whose `req_id` differs from the identifier in its file
name: the Runtime rejects it, and the file name's identifier is both the
Result's name and the `req_id` the Result carries. Because
```

**I3** `IMPLEMENTING.md`. Replace:

```text
The other items on the draft's list of what a green run does not prove are
checked the same way,
```

with:

```text
Under the peer-origin profile, `peer/` is never writable by the Agent or its
Connector (companion draft, "The Peer Tree"). The same read-only mount, made
over `peer/`, is one way to do it, and it also keeps the directory from being
renamed or replaced; cleared permission bits do not, for the reason above. To
check it, run as the Agent does, inside its Sandbox, and try to create a file
in `peer/notices/`, to change and delete a Notice already there, and to rename
`peer/`. Every attempt fails.

The other items on the draft's list of what a green run does not prove are
checked the same way,
```

**R1** `README.md`. Replace:

```text
**136 fixtures**
```

with:

```text
**146 fixtures**
```

**R2** `CONTRIBUTING.md`. Replace:

```text
# 136 fixtures checked
```

with:

```text
# 146 fixtures checked
```

**R3** `CONTRIBUTING.md`. Replace:

```text
# 138 signed
```

with:

```text
# 141 signed
```

**S1** `site/src/implementers.html`. Replace:

```html
A compromised agent or connector can at most write a well-formed request that the runtime then refuses.
```

with:

```html
A compromised agent or connector can cause any send that the runtime's policy allows, but it cannot reach the runtime's credentials or get past the runtime's enforcement.
```

**S2** `site/src/implementers.html`. Replace:

```html
inbound and peer, both runtime-written and mountable read-only;
```

with:

```html
inbound and peer, both runtime-written, inbound mountable read-only and peer never writable by the agent side;
```

**S3** `site/src/implementers.html`. Replace:

```html
runtime writes, by a separate write authority</text>
```

with:

```html
runtime writes, separate authority; never the agent side</text>
```

**S4** `site/src/implementers.html`. Replace:

```html
<p>Either way it is dropped. Write authority for each tree must be structurally enforced, never configuration the writer reads.</p>
```

with:

```html
<p>Either way it is dropped. Write authority for each tree must be structurally enforced, never configuration the writer reads. A deployment may leave <code>inbound/</code> writable, but never <code>peer/</code>: neither the agent nor its connector may be able to write there, since that would forge an origin the connector presents as authenticated (companion, § The Peer Tree). An edge in the operator's graph is the operator's statement that two agents act for the same principal; the runtime has no other way to know (companion, § Scope).</p>
```

**S5** `site/src/implementers.html`. Replace:

```html
<li><strong>Identifiers.</strong> A <code>req_id</code> or <code>notice_id</code> is at most 64 characters.
```

with:

```html
<li><strong>Identifiers.</strong> A <code>req_id</code> or <code>notice_id</code> is at most 64 characters, and equals the identifier in the document's file name. A document in which it differs is malformed: the runtime rejects the request under the file name's id, and a connector drops the notice, treats the body as not resolved, or ignores the result.
```

**S6** `site/src/how-it-works.html`. Replace:

```html
A compromised Agent or Connector can at most write a well-formed request that the Runtime then refuses."
```

with:

```html
A compromised Agent or Connector can cause any send that the Runtime's policy allows, but it cannot reach the Runtime's credentials or get past the Runtime's enforcement."
```

**S7** `site/src/glossary.html`. Replace:

```html
reached through the peer-origin profile's <code>peer/</code> tree. On a peer notice,
```

with:

```html
reached through the peer-origin profile's <code>peer/</code> tree. That it acts for the same principal is the operator's statement, made by an edge in the operator's graph (companion, § Scope). On a peer notice,
```

**S8** `site/src/validator.html`. Replace:

```html
    <li>Write ordering and atomicity (sidecars
```

with:

```html
    <li>The <code>req_id</code> or <code>notice_id</code> inside a document equals the identifier in its file name.</li>
    <li>Write ordering and atomicity (sidecars
```

**S9** `site/src/changelog.html`. Replace:

```html
<li>A <code>req_id</code> or <code>notice_id</code> is at most 64 characters.</li>
```

with:

```html
<li>A <code>req_id</code> or <code>notice_id</code> is at most 64 characters, and equals the identifier in the document's file name.</li>
```

**S10** `site/src/changelog.html`. Replace:

```html
and are requested in the Permanent registry rather than the Provisional one.</li>
```

with:

```html
and are requested in the Permanent registry rather than the Provisional one.</li>
      <li>Also in the companion, small security gaps closed: the agent and its connector can never write <code>peer/</code>; an expired key stays expired when the receiver's clock steps back; one public key is configured once; a peer message id is at most 64 characters; and nothing in a peer notice comes from a mail header or from content the signed statement does not cover.</li>
      <li>The invariant now says what a compromised agent can do, cause any send that policy allows, and what it cannot: reach the runtime's credentials or get past its enforcement.</li>
```

**V1** `fixtures/validate.py`. Replace:

```python
  - runtime-private staging location (outside the mounted volume).
```

with:

```python
  - the `req_id` or `notice_id` inside a document equal to the identifier in
    its file name (the draft's "Volume Layout", "Obligations"). A fixture's
    own name only selects its schema and is never compared.
  - runtime-private staging location (outside the mounted volume).
```

**V2** `fixtures/validate.py`. Replace:

```python
      authority over `peer/`; prescribed check is a write attempt (`touch`)
      from inside the admitting component against `peer/`, which MUST fail.
```

with:

```python
      authority over `peer/`, and neither the agent nor its connector can
      create, change or remove anything there or replace the tree; prescribed
      check is a write attempt (`touch`) against `peer/` from inside the
      admitting component, and another from where the agent runs. Both MUST
      fail.
    - published content: `preview` is an excerpt of the verified body or is
      empty, and no member of a peer notice or its body comes from a mail
      header or from content the statement does not cover.
```

**X1** `schemas/peer-notice.schema.json`. Replace:

```json
          "type": "string", "minLength": 1,
          "description": "the peer message id: minted
```

with:

```json
          "type": "string", "minLength": 1, "maxLength": 64,
          "description": "the peer message id: minted
```

**X2** `schemas/peer-notice.schema.json`. Replace:

```json
Bare on the wire under the notice_id charset; when carried
```

with:

```json
Bare on the wire under the notice_id charset, in at most 64 characters; when carried
```

**X3** `schemas/peer-notice.schema.json`. Replace:

```json
          "type": "string", "minLength": 1,
          "description": "present if and only if
```

with:

```json
          "type": "string", "minLength": 1, "maxLength": 64,
          "description": "present if and only if
```

**X4** `schemas/peer-notice.schema.json`. Replace:

```json
          "type": "array",
          "items": { "type": "string", "minLength": 1, "pattern": "^[A-Za-z0-9_][A-Za-z0-9_.-]*(?!\\n)$" }
        },
        "sender_standing"
```

with:

```json
          "type": "array",
          "items": { "type": "string", "minLength": 1, "maxLength": 64, "pattern": "^[A-Za-z0-9_][A-Za-z0-9_.-]*(?!\\n)$" }
        },
        "sender_standing"
```

**X5** `schemas/peer-statement.schema.json`. Replace:

```json
      "minLength": 1,
      "description": "the peer message id (section \"Correlation and Replies\"), bare. A sending
```

with:

```json
      "minLength": 1,
      "maxLength": 64,
      "description": "the peer message id (section \"Correlation and Replies\"), bare, at most 64 characters. A sending
```

**X6** `schemas/peer-statement.schema.json`. Replace:

```json
      "minLength": 1,
      "description": "the peer message id this message answers
```

with:

```json
      "minLength": 1,
      "maxLength": 64,
      "description": "the peer message id this message answers
```

**X7** `schemas/peer-control.schema.json`. Replace:

```json
      "type": "string",
      "description": "this notice's own id, minted
```

with:

```json
      "type": "string",
      "maxLength": 64,
      "description": "this notice's own id, minted
```

**X8** `schemas/peer-control.schema.json`. Replace:

```json
      "type": "string",
      "description": "the `id` of the peer statement this notice is about.",
```

with:

```json
      "type": "string",
      "maxLength": 64,
      "description": "the `id` of the peer statement this notice is about.",
```

**K1** `fixtures/peer-signed/check_cases.py`. Replace:

```python
        seen = set()                                # §5.7: key_id unique across ALL peers
```

with:

```python
        seen, seen_pub = set(), set()               # §5.7: key_id, and public key, unique across ALL peers
```

**K2** `fixtures/peer-signed/check_cases.py`. Replace:

```python
                    raise ConfigError("key_small_order" if "small" in str(e) else "key_not_canonical")
```

with:

```python
                    raise ConfigError("key_small_order" if "small" in str(e) else "key_not_canonical")
                if k["public_key"].lower() in seen_pub:   # its holder could sign as either
                    raise ConfigError("duplicate_public_key")
                seen_pub.add(k["public_key"].lower())
```

**K3** `fixtures/peer-signed/check_cases.py`. Replace:

```python
        return not ((nb and self.now < _ts(nb)) or (na and self.now > _ts(na)))
```

with:

```python
        # not-after against H, not now: an expired key stays expired when the clock steps back
        return not ((nb and self.now < _ts(nb)) or (na and self.high > _ts(na)))
```

### 4.2 Limits and rules, as specified after the step

| Member | Limit |
|---|---|
| Peer Notice `message.id`, `message.in_reply_to`, each `message.references[]` | `maxLength` 64, pattern unchanged |
| Peer Statement `id`, `in_reply_to` | the same |
| Control Notice `id`, `about` | the same |

Key check: `not_before <= now and H <= not_after`, inclusive. The loader's new refusal is
`duplicate_public_key` in `check_cases.py`: a name in the suite, not on the wire.

### 4.3 Coverage entries

`python3 draft/tools/check_coverage.py <xml> --emit` prints the texts. If the replacement
texts are used unchanged the ids are these.

| New id | Section | Class | Replaces | Note, or fixtures |
|---|---|---|---|---|
| `dda4c1df1832` | `sec-4-1` | operational | (new) | Listed in the NOT-CHECKED docstring of fixtures/validate.py: a fixture's name is not an on-disk name. Check: read every artifact a Runtime and a Connector wrote and compare its identifier with its file name's. |
| `be9e34186cad` | `sec-4-1` | operational | (new) | Check: write req-A.json whose req_id is B and confirm that nothing is sent, that outbound/results/A.json is rejected with req_id A, and that no results/B.json appears. |
| `1a9594fe2cd7` | `sec-4-1` | operational | (new) | Connector behaviour. Check: store a Notice, an Inbound Message and a Result under a file name whose identifier differs from the document's, and confirm that the Notice is not surfaced, the body reads as not resolved, and the Result is not reported for either request. |
| `5376934a821d` | `sec-7-1` | fixture | `01c92290ac00` | The Connector class drops every invalid notice-* fixture except the version-refusal one; the last listed fails only check 2. Check 3 compares the document with its file name, which no fixture shows; its check is in the note for the identifier rule of Volume Layout.; `invalid/notice-missing-preview.json`, `invalid/notice-wrong-kind.json`, `invalid/notice-attachment-ref-index-mismatch.json` |
| `c89c9827c791` | `sec-peer-tree` | operational | `896ec4ea9e22` | Deletion and retention for peer/; tolerance checked by running the read-only operational check against peer/ as for inbound/. |
| `ee13beeb8976` | `sec-peer-tree` | operational | (new) | Listed in the NOT-CHECKED docstring of fixtures/validate.py: who may write peer/. Check: the write attempt from where the Agent runs, prescribed in Origin Class Follows the Tree. |
| `526a23077e03` | `sec-peer-origin` | operational | `6486b2c7c222` | This sentence is the prescribed operational check itself: two write attempts, one from the admitting component and one from the Agent's side. |
| `ec8241a0dddd` | `sec-peer-origin` | informative | `09d986e4bb94` | A permission stating the direction of the partition; nothing to check. |
| `10ed5581b229` | `sec-peer-corr` | fixture | `701e820aa8fa` | `valid/peer-minimal.json`, `invalid/peer-message-id-encoded.json`, `valid/peer-message-ids-max-length.json`, `invalid/peer-message-id-too-long.json`, `invalid/peer-in-reply-to-too-long.json`, `invalid/peer-references-too-long.json`, `valid/statement-ids-max-length.json`, `invalid/statement-id-too-long.json`, `invalid/statement-in-reply-to-too-long.json`, `valid/control-ids-max-length.json`, `invalid/control-id-too-long.json`, `invalid/control-about-too-long.json` |
| `594627e8c083` | `sec-peer-carriage` | operational | `7072ff46ce30` | The cases do not model outer header fields or a preview. Check: place a message whose From, Subject, Date, References and MIME preamble differ from the statement and the verified body, and confirm that none of that text is in the Peer Notice or its Inbound Message. |
| `4958f3c8c893` | `sec-peer-keys` | fixture | (new) | `peer-signed/cases/seq-key-expired-clock-back.json`, `peer-signed/cases/mail-key-expired.json`, `peer-signed/cases/peer-key-not-after-inclusive.json` |
| `eb9a8367ea7c` | `sec-peer-conformance` | operational | `3d6100731ce6` | The profile's operational obligations, listed in the NOT-CHECKED docstring of fixtures/validate.py. |

`f2e3f699fcbf` (companion, "A receiver MUST refuse to load a configuration in which:")
keeps its id; add `peer-signed/cases/config-duplicate-public-key-one-peer.json` and
`peer-signed/cases/config-duplicate-public-key-across-peers.json` to its `fixtures`.

### 4.4 New fixtures

M64 is `0123456789abcdef` four times, W64 is M64 reversed, L65 is M64 followed by `0`.
Each file is a copy of its base with only the named members changed or added.

| File | Base (in `valid/`) | Members |
|---|---|---|
| `valid/peer-message-ids-max-length.json` | `peer-result.json` | `message.id` M64, `in_reply_to` W64, `references` [W64] |
| `invalid/peer-message-id-too-long.json` | `peer-result.json` | `message.id` L65 |
| `invalid/peer-in-reply-to-too-long.json` | `peer-result.json` | `message.in_reply_to` L65 |
| `invalid/peer-references-too-long.json` | `peer-result.json` | `message.references` [L65] |
| `valid/statement-ids-max-length.json` | `statement-minimal.json` | `id` M64, `in_reply_to` W64 |
| `invalid/statement-id-too-long.json` | `statement-minimal.json` | `id` L65 |
| `invalid/statement-in-reply-to-too-long.json` | `statement-minimal.json` | `in_reply_to` L65 |
| `valid/control-ids-max-length.json` | `control-dropped-duplicate.json` | `id` M64, `about` W64 |
| `invalid/control-id-too-long.json` | `control-dropped-duplicate.json` | `id` L65 |
| `invalid/control-about-too-long.json` | `control-dropped-duplicate.json` | `about` L65 |

Each also gets a row, in the form of its neighbours, in the fixture table of the
companion's "Conformance Suite" appendix, beside the rows of the same prefix and
directory. No tool checks that table row by row; the verifier compares it with the disk.

### 4.5 Signed cases (`make_cases.py`)

The last thing in `build()`, after `mail-statement-subject-del`:

```python
    case("config-duplicate-public-key-one-peer", "One public key configured under two key ids of the "
         "same peer: refused at load.", [],
         patch={"peers": [dict(HA, keys=[{"key_id": "test1", "public_key": PUB["test1"]},
                                         {"key_id": "test2", "public_key": PUB["test1"]}]), HB]},
         config_error="duplicate_public_key")
    case("config-duplicate-public-key-across-peers", "One public key configured for two peers, under "
         "two key ids: its holder could sign as either, so the configuration is refused at load.", [],
         patch={"peers": [HA, dict(HB, keys=[{"key_id": "test3", "public_key": PUB["test1"]}])]},
         config_error="duplicate_public_key")
    st, st2 = stmt(), stmt()
    case("seq-key-expired-clock-back", "test1's not_after is 15:12:00. The clock reaches it and steps "
         "back to 15:11: H equals not_after, so the key is still valid. The clock then reaches 15:12:01 "
         "and steps back to 15:11: H is past not_after, so the key stays expired although the clock is "
         "before it.",
         [{"now": "2026-10-09T15:12:00Z", "event": "restart", "expect": {}},
          {"now": "2026-10-09T15:11:00Z", "candidate": cand(st), "expect": peer(st)},
          {"now": "2026-10-09T15:12:01Z", "event": "restart", "expect": {}},
          {"now": "2026-10-09T15:11:00Z", "candidate": cand(st2), "expect": pre("mail", "key_validity")}],
         patch={"key_validity": {"test1": {"not_after": "2026-10-09T15:12:00Z"}}})
```

### 4.6 Ledger rows

Six columns as in the existing rows; quote old and new text with their ids.

| Id | Section | Old id | Outcome | New id and reason to record |
|---|---|---|---|---|
| P02-1 | `sec-4-1` | (new) | add | `dda4c1df1832`. Two sides that key on different identifiers attach a verdict or a body to the wrong request or Notice |
| P02-2 | `sec-4-1` | (new) | add | `be9e34186cad`. The Agent must find the rejection, so it is under the file name's identifier. Mechanism: `IMPLEMENTING.md` 3.3 |
| P02-3 | `sec-4-1` | (new) | add | `1a9594fe2cd7`. The Connector's side of P02-1 |
| P02-4 | `sec-7-1` | `01c92290ac00` | restate | `5376934a821d`. The drop rule lists the identifier check as its third |
| P02-5 | companion `sec-peer-tree` | `896ec4ea9e22` | restate | `c89c9827c791`. "unchanged" and "MAY be mounted read-only" go; the rest is kept, and P02-6 is the stronger rule |
| P02-6 | companion `sec-peer-tree` | (new) | add | `ee13beeb8976`. A Connector presents this origin as authenticated, so a writer on its side could forge it (Q2). Mechanism: `IMPLEMENTING.md` 10.1 |
| P02-7 | companion `sec-peer-origin` | `6486b2c7c222` | restate | `526a23077e03`. A second write attempt, from where the Agent runs |
| P02-8 | companion `sec-peer-origin` | `09d986e4bb94` | keep | `ec8241a0dddd`. "The rule" becomes "The partition", since another sentence now precedes it |
| P02-9 | companion `sec-peer-corr` | `701e820aa8fa` | restate | `10ed5581b229`. At most 64 characters, so that the encoded form fits a header line |
| P02-10 | companion `sec-peer-carriage` | `7072ff46ce30` | restate | `594627e8c083`. The ban on `references` from headers widens to every member and to all unsigned content |
| P02-11 | companion `sec-peer-keys` | (new) | add | `4958f3c8c893`. The rule check 3 of `sec-peer-verify` applies; without it a clock that steps back revives an expired key |
| P02-12 | companion `sec-peer-conformance` | `3d6100731ce6` | restate | `eb9a8367ea7c`. The class duty names both write attempts |
| P02-13 | companion `app-h` | `bec7f60c56c4` | keep | `4e880dd93798`. 138 to 141; outside coverage scope |
| P02-14 | companion `sec-peer-keys` | `f2e3f699fcbf` | restate | Same sentence and id; its list gains one refusal, a public key that occurs twice |

`normdiff` lists exactly rows P02-1 to P02-13: core 3 added, 1 changed; companion 3 added,
1 removed, and the rest changed. Then one more row, P02-15, for the three rules stated
without a keyword, which `normdiff` and coverage do not see: the invariant (`sec-1` and
`sec-3-2`, Q1), the operator's edge as the statement of a common principal (`sec-peer-scope`,
D7), and `preview` (`sec-peer-carriage`). Outcome `restate`, "no keyword".

## 5. Behaviour and edge cases

- **Order of refusals.** The version check still comes first: a document of another major is
  a version refusal, whatever its identifier. The identifier check needs a document that
  parses, and is independent of the schema.
- **The rejected Result** of a request whose identifier differs carries the file name's
  identifier in `req_id`, never the document's: the Result is itself under the new rule.
- **A file name whose own identifier is not valid** has no safe Result path. The existing
  text ("the validated filename") covers it; the step adds nothing.
- **"Ignore such a Result"** leaves the outcome unknown. It is not evidence that nothing was
  sent. Step 07 (M08) states that for every invalid Result; do not state it here.
- **`peer/`** takes the identifier rule through "Every obligation on `inbound/`", so the
  companion does not repeat it.
- **The core's `inbound/` rules do not change.** A deployment may still leave `inbound/`
  writable; only `peer/` loses the option. Permission bits an Agent with the same uid can reset
  do not satisfy the rule.
- **not-before uses now, not-after uses H.** With H for both, a clock that once jumped ahead
  would activate a future key early.
- **An operator may extend a key** by configuring a later not-after under the same key id. The
  key has then not expired. Configuring it again under a new key id is refused.
- **A duplicate statement is still caught at check 2**, before the key check:
  `multi-duplicate-key-expired` is unchanged.
- **`preview`** is tied to the verified body only. That it is empty when the body is withheld,
  and what it means on the mail tree, is step 05.
- **"any other member"** excludes the Runtime's own values (`notice_id`, `ts`, `task_id`,
  `verdict`), which come from the Runtime. `sha256` still appears only on a `clean`
  Descriptor, by the core rule the same paragraph cites.
- **`derived_from`** holds mail notice ids, not peer message ids, and gets no limit here.
- **DEL and other invisible bytes**: do not retype the pattern lines of
  `peer-statement.schema.json`; insert `maxLength` as X5 and X6 show.
- **`IMPLEMENTING.md`** takes no uppercase BCP 14 keyword and keeps its numbering.

**Every other place that states a changed rule** (read, and consistent after the step unless
listed in 4.1; the verifier reads them again):

| Rule | Places |
|---|---|
| Who may write `peer/` (B01) | core `sec-4` and its figure, `sec-4-1` (Tree rules; Inbound is Runtime-owned), `sec-4-2`, `sec-11-11`, `sec-11-12`; companion Admitting Component definition, `sec-peer-tree`, `sec-peer-origin`, `sec-peer-presentation` (Retention, Deletion rights), `sec-peer-conformance`, `sec-peer-security`, `app-h`; `IMPLEMENTING.md` 7.1, 9.2, 10.1; `validate.py` docstring; site `implementers.html`, `glossary.html` (Tree), `validator.html` |
| Key validity and H (B12) | companion `sec-peer-verify` 2 and 3, `sec-peer-outcomes` (Who is told), `sec-peer-replay` (H), `sec-peer-keys` (Rotation), `sec-peer-control` (Receiving one, by reference), `sec-peer-security` |
| Key ownership (B11) | companion `sec-peer-addr` (A configured peer key), `sec-peer-verify` 3 and 6, `sec-peer-keys`, `sec-peer-security` (Key compromise) |
| Identifier in document and file name (B14) | core `sec-4-1`, `sec-6`, `sec-7-1`, `sec-7-2`, `sec-7-3`, `sec-10-3`, `sec-11-1`, `app-g`, `app-h`; `IMPLEMENTING.md` 2.1, 3.3; `validate.py`; site `implementers.html`, `validator.html`, `changelog.html` |
| Peer id length (M21) | companion `sec-peer-tree`, `sec-peer-corr`, `sec-peer-stmt` (Ids), `sec-peer-carriage` (Message-ID; Comparisons), `sec-peer-control`; the three schemas; site `changelog.html` |
| What is published (B13) | companion `sec-peer-addr` (`message.from`), `sec-peer-carriage`, `sec-peer-exposure`, `app-h` |
| Same principal (B10) | core Origin Class definition; companion Peer Notice definition, `sec-peer`, `sec-peer-scope`, `sec-peer-origin`, `sec-peer-exposure`, `sec-peer-security`; site `implementers.html`, `glossary.html` |
| The invariant (M16) | core `sec-1`, `sec-3-2`, `sec-11`; companion `sec-peer-origin` (unaffected); `README.md`; site `implementers.html`, `how-it-works.html` |

## 6. Tests

No fakes are added. "Document" means the real validator on a real file; "model" means the
suite's reference receiver, a self-check and not an implementation; "reading" means prose no
document can show, whose operational check is in the coverage note.

| # | Criterion | Proof |
|---|---|---|
| A1 | Each rule is in its draft, classified, with a ledger row | `check_coverage` OK in both; `normdiff` against 4.6. Real tools |
| A2 | Each bounded member: valid at 64, invalid at 65 | The ten fixtures of 4.4, one member per invalid file. Document |
| A3 | One key under two ids is refused | `config-duplicate-public-key-one-peer`, `config-duplicate-public-key-across-peers`. Model |
| A4 | A key that expired before H is refused after the clock steps back, and one at H is not | `seq-key-expired-clock-back`. Model |
| A5 | The companion's operational checks name the Agent-side write attempt | `sec-peer-origin`, `sec-peer-conformance`, `app-h`. Reading |
| A6 | Every invalid fixture fails for its old reason | Compare `check_document` errors before and after: no difference. Document |
| A7 | (own) No existing signed case changes | `git diff --stat rev-01 -- fixtures/peer-signed/cases` shows only 3 new files. Model |
| A8 | (own) The identifier rule is stated with its check, and does not condemn the fixtures | C3, C5, C9, C11, V1. Reading |
| A9 | (own) No place still states an old rule | The table in section 5 and the greps in section 7. Reading |
| A10 | (own) Both changes appendices list every requirement changed | Compare C12, C13 and P19 with 4.6. Reading |
| A11 | (own) The companion's fixture table equals the disk | List its rows and the files of its prefixes; the two sets are equal |
| A12 | The core stays at or under 24,000 words; counts agree everywhere | `wc -w`; 146 and 141 in `README.md`, `CONTRIBUTING.md` and both drafts |
| A13 | The gate, the site check and the browser validator pass | Section 7 |

What no test here proves: that a real Runtime keeps `peer/` unwritable, or takes nothing from
a header. Those are operational checks an implementation runs.

## 7. Verification

```
python3 fixtures/validate.py && make -C draft
make -C draft reproducible
make -C draft normdiff BASE=rev-01
python3 site/build_site.py --check
node site/tools/test_validator.mjs
git diff --exit-code -- dist docs        # after rebuilding a committed tree
wc -w dist/draft-rapp-ammp-01.txt
grep -rnE 'at most write|then refuses|write probe|two independent|both checks of' draft/*.xml draft/peer/*.xml site/src IMPLEMENTING.md README.md
grep -rnE '136|138' README.md CONTRIBUTING.md draft/draft-amap.xml draft/peer/draft-ammp-peer.xml
```

The first grep prints nothing but C12's description of the old text, if its wrapping matches;
the second prints no stated count. Also rerun `make_cases.py`, `gen_validator_schemas.mjs` and
`build_site.py` and confirm that the tree does not change.

Mutations, each on a whole copy of the repository. All were tried on the prototype and fail
as stated:

| # | Mutation | Must fail |
|---|---|---|
| M1 | `self.high > _ts(na)` back to `self.now` | `seq-key-expired-clock-back`, step 3: placed |
| M2 | `>` to `>=` on the same line | `peer-key-not-after-inclusive`, and step 1 of the same case |
| M3 | Remove the `duplicate_public_key` refusal | both new `config-` cases load |
| M4 | Remove every `maxLength` from the three peer schemas | the seven new invalid fixtures, and `peer-notice-id-too-long`, pass |
| M5 | `maxLength` 64 to 63 in the three | the three new valid fixtures, and `peer-notice-id-max-length`, fail |
| M6 | "the rest of the 146" to 145 | `check_render`: `suite total says 145, disk has 146 fixtures` |

## 8. Deviations

1. **"Classified in its coverage file" cannot hold for a rule without a keyword.** Coverage
   holds only BCP 14 sentences. The invariant, the same-principal text (D7 asks for no check)
   and the `preview` sentence have none, and are recorded in ledger row P02-15.
2. **One clause beyond the brief** in the `peer/` rule (Q2).
3. **The invariant is corrected in two places in the core**, not one (finding 7).
4. **The drop rule gains a third numbered check**, so that a Connector built from that list
   alone does not miss the identifier rule.
5. **Two sentences in Security Considerations beyond the brief**, on principals and on an
   Agent that writes `peer/`. Neither has a keyword.
6. **The `peer/` rule binds the Runtime**, not "the deployment", because a deployment is not a
   conformance class (as in step 01, Q3).

## 9. Out of scope

- Lanes, peer domains and one recipient per peer request: step 03.
- "Demoted" in text this step touches, and the `mail` outcome of the new signed case: step 04.
- `preview` on the mail tree and for a withheld body, and reading `audit/`: step 05.
- An invalid Result or body in general, and the order of inbound writes: step 07.
- Overlapping domains or Runtime addresses in a configuration, a peer configured with the
  receiver's own key, and how long a retiring key is kept (M31): the -02 issues.
- Identifiers that differ only in letter case on a file system that ignores it: not in the
  brief; worth an -02 issue.
