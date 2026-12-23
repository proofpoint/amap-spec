# draft-rapp-ammp-01: revision design

## 1. What this is

The design of the -01 revision of the AMMP Internet-Draft. The revision answers
review feedback on the -00: the draft is too long, and its sections 4 to 12
specify implementation detail that independent implementations do not need in
order to interoperate. The Abstract, Introduction and Architecture and Trust
Model already state the problem and give the overview; they stay largely as they
are.

The work is tracked in issue #49 and run one step at a time by the `/step` loop
(`.claude/skills/step/`), from the plan in `revision/PLAN.md`.

This is not a change to what AMMP is. Stage 1 changes which requirements the
draft states normatively and how; it does not add capabilities or change the wire.

## 2. Decisions

The operator's decisions. No agent changes a row. A row marked `ASSUMED` was
proposed by an agent and is not yet confirmed; no step starts while one remains.

| Id | Decision | Status |
|---|---|---|
| D1 | Target length: half the -00 (about 48,000 words rendered, so about 24,000 across the core draft). | CONFIRMED |
| D2 | The peer-origin profile, the Peer Directory and the Fleet Roster move to a companion Internet-Draft, `draft-rapp-ammp-peer`. The companion cites the core normatively; the core cites the companion informatively at most. The text moves verbatim in the companion's -00. | CONFIRMED |
| D3 | Both drafts stay in this repository. The core stays at `draft/` (so CI is unchanged); the companion lives at `draft/peer/`; `bib/` and `tools/` are shared; one `make -C draft` builds and gates both. `schemas/` and `fixtures/` stay flat (schema `$id`s and consumers depend on their paths). | CONFIRMED |
| D4 | The Historical Background appendix is cut down to a short "Changes since -00" list. The full history stays in the frozen `spec/contract.md` and in git. | CONFIRMED |
| D5 | Work is done in three stages, in order: 1, the interop rewrite; 2, additions from review (no wire change); 3, one coordinated wire cutover. Each stage is reviewed on its own. | CONFIRMED |
| D6 | Stage 1 is an interop rewrite, not an editorial-only pass. Every normative sentence in the sections it covers is kept, restated as the property it protects, demoted, or moved, and each change is recorded in `revision/ledger.md` (section 3). | CONFIRMED |
| D7 | Demoted mechanism goes to a non-normative `IMPLEMENTING.md` at the repository root. The threats stay in the draft's Security Considerations (RFC 3552). `CONFORMANCE.md` points implementers to the guide, and the draft cites it informatively. | CONFIRMED |
| D8 | All three loop roles run on opus. | CONFIRMED |
| D9 | Merge policy: steps marked `auto` in the plan merge into `rev-01` on a PASS verdict and green CI; steps marked `operator` (the steps that change what the draft requires) stop with their pull request open for the editor. `main` is moved only by the operator. | CONFIRMED |
| D10 | Counsel review of the companion draft is deferred. Nothing is submitted to the IETF by the loop. | CONFIRMED |
| D11 | Stage 3 is one wire break, promoted after its last step. In it the wire version resets to `"1"` (#25), and the Result gains an outcome for a send that may have happened (#71). | CONFIRMED |
| D12 | The companion's peer statement and Control Notice are carried as a compact JWS (RFC 7515) (#50). The protected header is exactly `alg` and `kid`, with no `typ`; `alg` is `Ed25519` (RFC 9864) and nothing else is accepted. `key_id` leaves the signed payload, because `kid` is signed; the payload's `v` stays 1. | CONFIRMED |
| D13 | Agent origin on outgoing mail is in -01 (#41). The Runtime sets `Agent-of` (draft-chuang-agent-attribution-header-fields, cited normatively) and a mediation header field of the core's own on every message an Agent submitted, removes any copy the Agent supplied, and its DKIM signature covers both. Proof of the Agent and the principal is documented as the likely next step (a signed origin statement in the D12 profile, keys a recipient can discover), not specified. | CONFIRMED |
| D14 | The header fields are named `AMMP-Peer-*` (#26) and requested in the Permanent registry (#29). | CONFIRMED |

## 3. The interop test, and the ledger

**The test.** A sentence carries an RFC 2119 keyword only if a second, independent
implementation needs it to interoperate with the first, or to be safe against the
other side of the boundary. What a runtime or connector does inside itself to meet
a requirement is the implementer's business. State the property, not the
mechanism: "beat the eggs", not which hand holds the whisk.

What interoperability needs, for orientation (not exhaustive): the Volume layout
and which party writes which path; the document shapes (schemas and fixtures); the
publish signal and atomic visibility; attribution by Namespace and origin by tree;
identifier character sets and the never-a-path rule; version handling and
fail-closed refusal; the Result vocabulary; who may delete what.

What is usually mechanism: system-call recipes (`openat`, `O_NOFOLLOW`,
`O_NONBLOCK`, `fstat`, link counts), how a staging copy is taken, how
single-instance operation is enforced, formulas for deriving an identifier where
only uniqueness matters.

**Outcomes.** Each normative sentence a step changes, adds, removes or moves gets
one row in `revision/ledger.md` with one of:

| Outcome | Meaning | The row must name |
|---|---|---|
| `keep` | Interoperability needs it; wording may change, meaning does not. | — |
| `restate` | The requirement becomes the property it protects; mechanism removed. | The new sentence. |
| `demote` | It leaves the normative text. | Where the property is still stated in the draft, and where the mechanism now lives (`IMPLEMENTING.md` section, or the threat in Security Considerations). |
| `move` | It moves verbatim to the companion draft. | The companion section. |
| `add` | A new normative sentence (rare in Stage 1). | Why interoperability needs it. |

A demotion is wrong if an implementation built without the sentence would fail to
interoperate, or be unsafe against the other side. That is the verifier's question
for every `demote` row, and the editor's on every `operator` pull request.

## 4. Shape

- `draft/draft-amap.xml`: the core draft, rendered as `draft-rapp-ammp-01`.
- `draft/peer/`: the companion draft source, its `coverage.toml`, `fixtures.toml`
  and examples, rendered as `draft-rapp-ammp-peer-00`.
- `draft/tools/`: shared; tools that hardcode the core path take the draft as a
  parameter once the companion exists.
- `IMPLEMENTING.md`: the non-normative implementation guide (D7).
- `revision/`: this design, the plan, the ledger, the count, and per-step plans.

## 5. Known limits

- The loop proves that the gate is green and that the ledger accounts for every
  normative change. It cannot prove that a demotion is right; that judgment is the
  editor's, which is why the steps that make it stop for the operator.
- Renaming the repository, `draft/draft-amap.xml`, the `amap-*` names and the
  `AMAP-Peer-*` header fields is out of scope for Stage 1 (the header rename is
  #26, Stage 3).
- Implementation workspaces read this repository through `CONFORMANCE.md`; they see
  the -01 changes as soon as the operator promotes them.
