# Step 03: The address chooses the lane; one recipient per peer request

Merge: operator. The step can be done as briefed. No row of the Decisions table, of
`revision/DESIGN.md` section 2, or of `CLAUDE.md` "Posture" has to change. No
`.claude/`, `STEP-LOOP.md`, `.github/`, `spec/` or `CLAUDE.md` edit is needed, and no
count in `CLAUDE.md` goes stale.

## Questions for the operator

Both concern an existing sentence that D8 makes wrong or too narrow and that the brief
does not name. The plan is written for the recommended option of each.

**Q1. The scope of "An unresolved reply key is refused".** The companion says that a
reply key the Runtime cannot resolve from its peer ledger MUST produce `rejected`, and
that a mail notice id never resolves. Read literally, that rejects every ordinary mail
reply. D8 defines a peer request, so the rule can now say what it covers.
- A (recommended): begin the sentence "On a peer request". One clause (P7). It makes
  "any other recipient is mail" true for replies as well.
- B: leave it, and record it as an issue. The two rules then disagree on a mail reply
  in a deployment with both lanes.

Confidence: high. Reversal: P7, one clause of P11, one coverage entry, one ledger row.
No schema or fixture.

**Q2. Who may use a non-routable peer domain.** The companion allows one to "a
deployment confined to one host, with no mail". The condition "no mail" was needed only
because a peer address was also a mailbox.
- A (recommended): "A deployment whose peer traffic stays on one host MAY use a
  non-routable domain." A host with mail and local peers then need not own a routable
  domain just for its peers. It widens a permission; no other implementation is affected.
- B: leave the sentence. It is true but narrower than it needs to be, and suggests that
  mail and peer addresses still share a domain.

Confidence: high. Reversal: P3, one clause of P11, one coverage entry, one ledger row.

## Operator answers (2026-12-30)

The operator answered "go with the recommendations": option A on Q1 and Q2.

- Q1: A. The rule that an unresolved reply key is refused begins "On a peer
  request".
- Q2: A. "A deployment whose peer traffic stays on one host MAY use a
  non-routable domain."

## 1. Outcome

The companion defines a peer domain, which carries only peer traffic, and a peer
request, which is any Submit Request that names an address in one. A peer request is
never sent as ordinary mail, mail is never routed to a peer tree, and a peer request
names exactly one recipient. Three prescribed submissions check this. The advice to use
one address on both lanes and the pool alias are gone; group tasking is an open question.
No schema, fixture or signed case changes: 146 fixtures and 141 signed cases, as before.

## 2. Findings

Everything in section 4 was applied to a clone of `HEAD` in a scratch directory (since
deleted) and run. Every "Replace" text occurs exactly once in its file when the edits are
applied in order.

1. **Baseline.** 146 fixtures, 141 signed cases, core 21,067 words, companion 21,164.
2. **Prototype result.** The gate passes; core coverage 104 (25 fixture, 3 informative, 76
   operational), companion 163 (64, 6, 93), 0 unclassified in both.
   `make -C draft reproducible`, `build_site.py --check` and `test_validator.mjs`
   (`AGREE`) pass. Core 21,091 words (cap 24,000), companion 21,813.
3. **`normdiff`**: core, no normative sentence changed; companion, 4 added, 1 removed,
   3 changed.
4. **No schema can state these rules.** A Submit Request is one shape for both lanes, mail
   may have several recipients, and which domains are peer domains is configuration. So the
   rules are operational, and `WORKFLOWS.md`'s pair of fixtures does not apply: nothing on
   the wire changes. Do not tighten `submit-request.schema.json`.
5. **The examples already comply.** In every fixture, figure and signed case, peer addresses
   are under `fleet.example`, `host-a.fleet.example`, `host-b.fleet.example` or
   `host-c.fleet.example`, and mail addresses under other domains. No fixture has an address
   or a domain in both `delegate_to` and `mail_to`. `valid/directory-both-lanes.json` is
   named for its two non-empty lists (`fleet.example` and `example.com`); keep its name.
6. **The signed cases do not model submission**, only reception, so none can prove a rule of
   this step.
7. **The core says "ordinary mail" of peer traffic between hosts** (Non-goals). With the
   companion's new use of "ordinary mail" that would be false, so C1 rewords it.
8. **`sec-open-questions` is removed before publication.** Only text that is also removed
   (the changes appendix) may cite it; do not cite it from "Addressing".
9. **Not used:** network. Nothing here depends on an outside document.

## 3. Files

| File | Change |
|---|---|
| `draft/peer/draft-ammp-peer.xml` | P1 to P11 |
| `draft/draft-amap.xml` | C1 to C3, none normative |
| `draft/peer/coverage.toml` | 4.3 |
| `fixtures/validate.py` | V1: the NOT-CHECKED docstring only |
| `revision/ledger.md` | 4.4 |
| `site/src/` `implementers`, `glossary`, `validator`, `changelog` | S1 to S5 |
| `dist/`, `docs/` | regenerated, never by hand |

Read, and stating none of the changed rules: `README.md`, `CONTRIBUTING.md`,
`CONFORMANCE.md`, `WORKFLOWS.md`, `draft/README.md`, `IMPLEMENTING.md`, every schema
description, `draft/coverage.toml`, `fixtures/peer-signed/`, and the other pages of
`site/src/`. None needs an edit.

**Order of work.** Edit the sources; coverage; ledger; `make -C draft`;
`python3 site/build_site.py`. `make sync`, `make_cases.py` and `gen_validator_schemas.mjs`
have nothing to change.

## 4. Interfaces

### 4.1 Exact replacements

Apply in this order.

**C1** `draft/draft-amap.xml`. Replace:

```xml
their own tree, and carries them between hosts as ordinary mail signed by the
sending runtime; it defines
```

with:

```xml
their own tree, and carries them between hosts in mail messages signed by the
sending runtime; it defines
```

**C2** `draft/draft-amap.xml`. Replace:

```xml
Peer Directory states, per peer, which lanes are open.</t>
```

with:

```xml
Peer Directory lists, for each lane, the addresses on it.</t>
```

**C3** `draft/draft-amap.xml`. Replace:

```xml
that such an Agent can cause any send policy allows, and what it cannot do.</t>
        </li>
```

with:

```xml
that such an Agent can cause any send policy allows, and what it cannot do.
The definition of Lane says that the Peer Directory lists addresses for each
lane, since an address is on one lane only (<xref target="AMMP-PEER"/>).</t>
        </li>
```

**P1** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
bind a message to the issuing Runtime nor carry the statement's members.</t>
```

with:

```xml
bind a message to the issuing Runtime nor carry the statement's members.</t>
        <t><strong>Group tasking.</strong> A peer request reaches one Agent
(<xref target="sec-peer-addr"/>). Group tasking by the Runtime, whether by
fan-out from one request or by an alias that expands to several Agents, is not
defined in this revision. It can be added later without a wire break, because
<tt>draft.to</tt> is already a list and the Result is an open document.</t>
```

**P2** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
<t><strong>Both lists are always present</strong>, and empty when that lane is closed for this
Agent;
```

with:

```xml
<t><tt>delegate_to</tt> holds peer addresses and <tt>mail_to</tt> holds mail
addresses. The address chooses the lane (<xref target="sec-peer-addr"/>), so no
address is in both. <strong>Both lists are always present</strong>, and empty when that lane is closed for this
Agent;
```

**P3** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
domain is the Runtime's authority. A deployment confined to one host, with no
mail, MAY use a non-routable domain. Traffic
```

with:

```xml
domain is the Runtime's authority. A deployment whose peer traffic stays on one
host MAY use a non-routable domain. Traffic
```

**P4** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
deployment that may peer across organizations should use domains it controls.
Where an Agent has a bound mailbox (the Binding Record's <tt>address</tt>,
<xref target="AMMP" section="9" relative="#sec-9"/>), the deployment SHOULD use it, so that the Agent has one
identity on both lanes.</t>
```

with:

```xml
deployment that may peer across organizations should use domains it controls.</t>
        <t><strong>Peer domains carry only peer traffic.</strong> A peer address MUST
be in a domain configured as a peer domain, either the Runtime's own or that of a
Runtime configured as a peer (<xref target="sec-peer-keys"/>). A Runtime MUST NOT
use a peer domain for ordinary mail, which is every mail message other than the
signed ones of <xref target="sec-peer-xhost"/>. An Agent that also has a mailbox
therefore has two addresses, one on each lane.</t>
```

(P5: the sentence on a peer request with no edge was changed after verify rounds 1, 2 and 3,
and the second submission and the end of "One recipient" after verify round 3; see
"Orchestrator additions".)

**P5** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
the peer. The Runtime's recipient policy recognizes a declared edge and routes
the request to the peer tree rather than to mail. The Result vocabulary,
outbound Sidecars and reply key are the existing ones. Whether a recipient is
a peer is Runtime policy, and out of scope, like an allowlist.</t>
```

with:

```xml
the peer. The Result vocabulary, outbound Sidecars and reply key are the existing
ones.</t>
        <t><strong>The address chooses the lane.</strong> A Submit Request that names
an address in a peer domain, in <tt>draft.to</tt> or <tt>draft.cc</tt>, is a
<em>peer request</em>; any other is mail. Domains are compared whole, and
case-insensitively in ASCII. A Runtime MUST NOT send a peer request as ordinary
mail, whatever its policy decides and even after a hold, and MUST NOT route a
request that is mail to a peer tree. A peer request that names one recipient
and carries a reply key is decided by <xref target="sec-peer-corr"/>. One that
names one recipient, carries no reply key and has no edge is held, as any policy
miss is (<xref target="AMMP" section="6.1" relative="#sec-6-1"/>), or, between
hosts, refused at submission (<xref target="sec-peer-edges"/>). Which pairs have
an edge is the operator's policy, and out of scope, like an allowlist.</t>
        <t><strong>One recipient.</strong> A peer request names exactly one address in
<tt>draft.to</tt> and none in <tt>draft.cc</tt>. A Runtime MUST reject any other
peer request, with a top-level <tt>rejected</tt> Result, before it hands off or
places anything. An Agent that tasks several peers writes one request for each,
and gets a Result for each.</t>
        <t>The prescribed operational check of these two rules is three submissions.
A request with two recipients, one of them a peer address, is rejected, with
nothing handed off or placed. A peer request that carries no reply key, for a
pair with no edge, produces no mail hand-off. A request to the mail address of an Agent whose peer address the
sender has an edge to places nothing in a peer tree.</t>
```

**P6** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
is out of scope. A coarser one (a pool) is a Runtime alias that expands to
several addresses, each resolving to one Namespace, and is not a change to
addressing.</t>
```

with:

```xml
is out of scope.</t>
```

**P7** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
<t><strong>An unresolved reply key is refused, not stripped.</strong> A reply key
(<tt>in_reply_to</tt>, or else <tt>draft.reply_to_message_id</tt>) that the
Runtime
```

with:

```xml
<t><strong>An unresolved reply key is refused, not stripped.</strong> On a peer
request (<xref target="sec-peer-addr"/>), a reply key
(<tt>in_reply_to</tt>, or else <tt>draft.reply_to_message_id</tt>) that the
Runtime
```

**P8** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
(<xref target="sec-peer-origin"/>); a Runtime-asserted peer <tt>from</tt>
(<xref target="sec-peer-addr"/>); <tt>in_reply_to</tt>
```

with:

```xml
(<xref target="sec-peer-origin"/>); a Runtime-asserted peer <tt>from</tt>, the
lane chosen by the recipient's domain, and one recipient per peer request, the
last two proven by the three submissions
(<xref target="sec-peer-addr"/>); <tt>in_reply_to</tt>
```

**P9** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
      <t><strong>Replay and clocks.</strong> A statement
```

with:

```xml
      <t><strong>Lane selection.</strong> The lane of a request follows from the
domain its Agent wrote and the peer domains the Runtime has configured
(<xref target="sec-peer-addr"/>), so a missing or stale edge cannot turn a task
into ordinary mail. A domain missing from the configuration can: an address in it
is a mail address, and only recipient policy then stands between the task and a
send. An operator who retires a peer can keep its domain configured as a peer
domain, with no edges, while Agents may still hold addresses in it.</t>
      <t><strong>Replay and clocks.</strong> A statement
```

**P10** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
from verified content; intake isolation for
```

with:

```xml
from verified content; the lane chosen by the recipient's domain, and one
recipient per peer request, checked by the three submissions of
<xref target="sec-peer-addr"/>; intake isolation for
```

(P11: changed after verify round 1, to state how domains are compared and what happens to
a peer request with no edge, and after verify round 2, to limit the latter to a request that
carries no reply key, and after verify round 3, to limit it to one that names one recipient.)

**P11** `draft/peer/draft-ammp-peer.xml`. Replace:

```xml
statement that two Agents act for the same principal
(<xref target="sec-peer-scope"/>).</t>
        </li>
```

with:

```xml
statement that two Agents act for the same principal
(<xref target="sec-peer-scope"/>).</t>
        </li>
        <li>
          <t><strong>The address chooses the lane</strong>
(<xref target="sec-peer-addr"/>). A peer address is in a domain configured as a
peer domain, which a Runtime does not use for ordinary mail; the recommendation
that an Agent use its mailbox as its peer address is gone, and a host with mail
may now use a non-routable domain for peer traffic that stays on it. A Submit
Request that names an address in a peer domain is a peer request and is never
sent as ordinary mail, with or without an edge; any other is mail and is never
routed to a peer tree. Domains are compared whole, and case-insensitively in
ASCII. A peer request that names one recipient and carries a reply key is decided
by <xref target="sec-peer-corr"/>; one that names one recipient, carries no reply
key and has no edge is held, or, between hosts, refused at submission. A peer
request names one address in <tt>draft.to</tt> and
none in <tt>draft.cc</tt>, and any other is rejected before anything is handed off
or placed. Three submissions are prescribed as the check, and
<xref target="sec-peer-conformance"/> names them. The rule for an unresolved reply
key is scoped to peer requests (<xref target="sec-peer-corr"/>). An alias that
expands to several addresses is no longer described; group tasking is an open
question (<xref target="sec-open-questions"/>). No address is in both lists of the
Peer Directory (<xref target="sec-directory"/>).</t>
        </li>
```

**V1** `fixtures/validate.py`. Replace:

```python
    - intake isolation: shared-transport peer candidates
```

with:

```python
    - lane selection: a submit-request that names an address in a configured
      peer domain, in `to` or `cc`, is a peer request, never sent as ordinary
      mail; any other is mail, never routed to a peer tree. A peer request
      names one address in `to` and none in `cc`, and any other is `rejected`.
      The schema permits several recipients because mail does, and which
      domains are peer domains is runtime configuration. Prescribed check:
      the three submissions of the companion's "Addressing".
    - intake isolation: shared-transport peer candidates
```

**S1** `site/src/implementers.html`. Replace:

```html
the runtime has no other way to know (companion, § Scope).</p>
```

with:

```html
the runtime has no other way to know (companion, § Scope).</p>
<p>On the way out, the address chooses the lane. A peer address is in a domain the runtime has configured as a peer domain, and such a domain carries no ordinary mail, so an agent with a mailbox has two addresses, one on each lane. A submit-request that names an address in a peer domain is a peer request: the runtime never sends it as ordinary mail, with or without an edge. Any other request is mail and never reaches a peer tree. A peer request names exactly one address in <code>draft.to</code> and none in <code>draft.cc</code>, or it is rejected; to task several peers, write one request for each (companion, § Addressing).</p>
```

**S2** `site/src/glossary.html`. Replace:

```html
<dd>Another word for a tree: <em>mail</em> (<code>inbound/</code>) or <em>peer</em> (<code>peer/</code>).</dd>
```

with:

```html
<dd>One class of traffic: <em>mail</em>, which arrives in <code>inbound/</code>, or <em>peer</em>, which arrives in <code>peer/</code>. A sender chooses the lane by the address it writes: an address in a configured peer domain is on the peer lane, and any other is mail (companion, § Addressing).</dd>
```

**S3** `site/src/glossary.html`. Replace:

```html
is a bare addr-spec asserted by the runtime (companion, § Addressing).</dd>
```

with:

```html
is a bare addr-spec asserted by the runtime. A peer address is in a domain that carries only peer traffic, so it is never also the agent's mailbox (companion, § Addressing).</dd>
```

**S4** `site/src/validator.html`. Replace:

```html
<li>For the peer lane: who may write the peer tree,
```

with:

```html
<li>For the peer lane: that the recipient's domain chooses the lane, that a peer request names one recipient, who may write the peer tree,
```

**S5** `site/src/changelog.html`. Replace:

```html
      <li>The invariant now says
```

with:

```html
      <li>Also in the companion, the address chooses the lane. A peer address is in a domain that carries only peer traffic, a request to one is never sent as ordinary mail, and a peer request names exactly one recipient. An agent with a mailbox no longer uses it as its peer address. Tasking a group through one request is an open question.</li>
      <li>The invariant now says
```

### 4.2 The rules, as specified after the step

| Request | Lane | What the Runtime does |
|---|---|---|
| One `draft.to`, in a peer domain; `draft.cc` absent or empty; no reply key and an edge, or a reply that `sec-peer-corr` permits | peer | places it, or sends it signed |
| The same, with no reply key and no edge | peer | holds it or, between hosts, refuses it at submission; never ordinary mail (changed after verify round 2) |
| The same, with a reply key that is not a permitted reply | peer | what `sec-peer-corr` says: `rejected` if the key does not resolve, its window has expired, or it names a message the Agent itself sent and the edge is not declared (added after verify round 2) |
| Any address in a peer domain, in `to` or `cc`, and more than one recipient in all | peer | `rejected`, before anything is handed off or placed |
| `to` holds one mail address, `cc` a peer address | peer | `rejected`, the same rule |
| No address in a peer domain | mail | the core's rules; never a peer tree |

No new `reason_code` is defined: the vocabulary is open, and the core already says that a
Runtime SHOULD set one.

### 4.3 Coverage entries

In `draft/peer/coverage.toml`, remove the four entries in the "Replaces" column and add
these seven. `python3 draft/tools/check_coverage.py draft/peer/draft-ammp-peer.xml --emit`
prints the texts. If the replacement texts are used unchanged, the ids are these.

| New id | Section | Class | Replaces | Note |
|---|---|---|---|---|
| `86685d9a6234` | `sec-peer-addr` | informative | `80a471f13bea` | A permission; it asks nothing checkable of an implementer. |
| `c89e46043e96` | `sec-peer-addr` | operational | `02705e4de4e3` | Listed in the NOT-CHECKED docstring of fixtures/validate.py: lane selection. Check: compare the address the Runtime gives each Agent on the peer lane, and each address in delegate_to, with its configured peer domains. |
| `74df70ae4ee0` | `sec-peer-addr` | operational | `02705e4de4e3` | Runtime configuration and behaviour. Check: no mailbox bound to an Agent is in a peer domain, and no ordinary mail leaves from or for an address in one. |
| `66ba40c649d8` | `sec-peer-addr` | operational | `02705e4de4e3` | Listed in the NOT-CHECKED docstring of fixtures/validate.py: lane selection. Check: the second and third submissions of Addressing; also release the second from a hold, where the Runtime holds it, and confirm that no ordinary mail leaves. |
| `a5f8fd4cb303` | `sec-peer-addr` | operational | `02705e4de4e3` | Listed in the NOT-CHECKED docstring of fixtures/validate.py: one recipient per peer request. The submit-request schema permits several recipients, because mail does. Check: the first submission of Addressing, also with the peer address in cc, and with two peer addresses that both have an edge. |
| `5352bba6b4bb` | `sec-peer-corr` | operational | `2f2f87f64df3` | Submit-time Runtime behaviour. Check: a peer request whose key is unknown is rejected with unresolved_reply; a request that is mail and whose in_reply_to is a mail notice_id is not. |
| `f880c0dc5bfe` | `sec-peer-conformance` | operational | `eb9a8367ea7c` | The profile's operational obligations, listed in the NOT-CHECKED docstring of fixtures/validate.py. |

### 4.4 Ledger rows

Six columns as in the existing rows; quote the old and new text with their ids. All in the
companion.

| Id | Section | Old id | Outcome | New id and reason to record |
|---|---|---|---|---|
| P03-1 | `sec-peer-addr` | `80a471f13bea` | restate | `86685d9a6234`. The condition "no mail" was needed only while a peer address was also a mailbox (Q2) |
| P03-2 | `sec-peer-addr` | (new) | add | `c89e46043e96`. The sender's Runtime picks the lane from the domain, so both Runtimes must agree which domains are peer domains (D8) |
| P03-3 | `sec-peer-addr` | `02705e4de4e3` | restate | `74df70ae4ee0`. The advice to share one address is reversed: a peer domain is not used for ordinary mail (D8). `normdiff` lists the old sentence as removed and the new one as added |
| P03-4 | `sec-peer-addr` | (new) | add | `66ba40c649d8`. What an Agent sends as a peer request cannot leave as ordinary mail, nor mail enter the tree a Connector presents as authenticated |
| P03-5 | `sec-peer-addr` | (new) | add | `a5f8fd4cb303`. One Result and one peer message id cannot report on several tasks (D8) |
| P03-6 | `sec-peer-corr` | `2f2f87f64df3` | restate | `5352bba6b4bb`. Scoped to peer requests; read literally it refused every mail reply (Q1) |
| P03-7 | `sec-peer-conformance` | `eb9a8367ea7c` | restate | `f880c0dc5bfe`. The class duty names both rules and their check |
| P03-8 | `sec-peer-addr`, `sec-directory`, `sec-peer-exposure`, `sec-peer-security`, `sec-open-questions`, `app-h`; core `terminology`, `sec-non-goals` | (no keyword) | restate | The definition of a peer request, the comparison of domains (whole, and case-insensitive in ASCII; added after verify round 1), the hold, or refusal at submission between hosts, of a request with one recipient, no reply key and no edge (changed after verify rounds 2 and 3), one recipient as the shape of a peer request, and the three submissions; the pool alias removed and group tasking an open question; no address in both Directory lists; the lane-selection threat; the core's definition of Lane and its "ordinary mail" |

`normdiff` lists exactly P03-1 to P03-7: 4 added, 1 removed (P03-3's old text), 3 changed.

## 5. Behaviour and edge cases

- **Any peer address makes the request a peer request**, in `cc` as well as in `to`. A mixed
  request is therefore rejected whole. It is never split, and its mail part is never sent.
- **"Exactly one address"** counts elements of `draft.to`: the same address twice is two. An
  empty `draft.cc` is none.
- **Domains compare whole.** `x@sub.fleet.example` is not in `fleet.example`. Case does not
  matter. A domain with a trailing dot matches the schema's pattern but is not an addr-spec,
  so the core's "MUST reject" for recipient entries that do not parse applies before the lane
  is chosen. An implementation must not let it through as mail.
- **Order.** Version, schema and recipient syntax come first; then the lane; then the
  recipient count; then the reply key and the edge.
- **"Ordinary mail" is defined in P4** because peer traffic between hosts is itself carried
  in mail messages. Do not shorten the rule to "never sent as mail".
- **Held or refused, without a reply key.** The step does not choose between them: the core
  holds a policy miss, and the companion's "At submission" has a sending Runtime refuse what it
  knows the receiver will refuse. With a reply key, `sec-peer-corr` decides (changed after
  verify round 2). Releasing a held request
  does not supply an edge and never turns it into ordinary mail. The step says nothing more
  about releases; what follows a hold is step 07 (D14).
- **A permitted reply needs no edge** (`sec-peer-corr`), hence "carries no reply key" in P5.
- **A request to a Runtime's own address** (for example an answer to a delivery failure
  notice) is a peer request with no edge, and is held or refused, or `rejected` if it carries a
  reply key that does not resolve. Control Notices are written
  by a Runtime, are not Submit Requests, and are unaffected.
- **A mail request whose reply key is a peer message id** is mail, by the address. The core's
  rule that a reply key is only a hint applies.
- **A domain missing from the configuration is mail.** That is the limit of the design; P9
  states it. The advice in P9 has no keyword: it is for operators.
- **Conflict until step 04.** After this step the companion still says that a candidate which
  fails verification is demoted to mail, although a peer domain carries no ordinary mail.
  Step 04 (D9) removes demotion. Do not touch it here.

**Every other place that touches a changed rule** (read, and consistent after the step; the
verifier reads them again):

| Rule | Places |
|---|---|
| The address chooses the lane | core Non-goals, Lane, `sec-5-1` (recipients), `sec-6-1` (policy miss), `sec-9`, `sec-11-7`; companion `sec-directory`, `sec-peer-corr` (reply key, `peer_routed`), `sec-peer-xhost`, `sec-peer-edges` (Permission, At submission), `sec-peer-keys` (domain set), `sec-peer-conformance`, `sec-peer-security`, `app-h`; `validate.py`; site `implementers.html`, `glossary.html` (Lane, Peer), `validator.html`, `changelog.html` |
| One recipient | companion `sec-peer-addr` ("a single unit addressed to one Agent"), `sec-peer-stmt` (`to` is one address), `sec-peer-edges` ("the request's recipient"); `peer-statement.schema.json` (`to`) |
| One address, two lanes | companion `sec-peer-addr`, `sec-directory`; `directory.schema.json` (`delegate_to`, `mail_to`, which claim no overlap) |

**Sentences and paragraphs that a later step also names:** the peer-domain rule of P4 and
the changes list (04); the "At submission" and hold wording (07, D14); "Addressing" on
at-most-once and `message.from`, and the Directory's "sorted" lists (08). This step leaves
the text those items change as it is.

## 6. Tests

No fake is added and no fixture. "Reading" means prose that no document can show; its
operational check is in the text and the coverage note, for an implementation to run.

| # | Criterion | Proof |
|---|---|---|
| A1 | Each rule is stated once, classified, with a ledger row | `check_coverage` OK; `normdiff` against 4.4; reading. Real tools |
| A2 | The companion's operational checks name the three cases | `sec-peer-addr`, and by reference `sec-peer-conformance` and `app-h`. Reading |
| A3 | Nothing recommends one address for both lanes, and no example shows it | The first grep and the script of section 7, on the real files; reading of the site |
| A4 | Every invalid fixture fails for its old reason | `git diff --stat rev-01 -- schemas fixtures` lists only `fixtures/validate.py`, whose diff is inside the docstring. Real |
| A5 | (own) No signed case changes | The same diff |
| A6 | (own) The pool alias is gone, and group tasking is in Open Questions | Grep and reading |
| A7 | (own) The changes appendix lists every requirement in 4.4, Q1 and Q2 included | Compare P11 with 4.4. Reading |
| A8 | (own) No retained section cites `sec-open-questions` | `grep -n sec-open-questions`: its anchor, and citations inside `app-history` only |
| A9 | (own) The core stays under 24,000 words, with no normative change | `wc -w`; `normdiff` |
| A10 | The gate, the site check and the browser validator pass | Section 7 |

What no test here proves: that a real Runtime chooses the lane by address or rejects a second
recipient. Those are the three submissions an implementation runs.

## 7. Verification

```
python3 fixtures/validate.py && make -C draft
make -C draft reproducible
make -C draft normdiff BASE=rev-01
python3 site/build_site.py --check
node site/tools/test_validator.mjs
git diff --stat rev-01 -- schemas fixtures
wc -w dist/draft-rapp-ammp-01.txt
grep -rnE 'identity on both|\(a pool\)|coarser|as ordinary mail signed' draft/peer/draft-ammp-peer.xml draft/draft-amap.xml site/src
grep -n sec-open-questions draft/peer/draft-ammp-peer.xml
```

The first grep prints nothing. The lanes of every directory example share no domain:

```
python3 - <<'PY'
import glob, json
for f in glob.glob("fixtures/*/directory-*.json") + ["draft/peer/examples/directory.json"]:
    d = json.load(open(f))
    dom = lambda k: {a.rsplit("@", 1)[-1].lower() for a in d.get(k, [])}
    assert not dom("delegate_to") & dom("mail_to"), f
PY
```

Also rerun `make_cases.py`, `gen_validator_schemas.mjs` and `build_site.py` on the committed
tree and confirm that nothing changes.

Mutations, each on a copy of the repository:

| # | Mutation | Must fail |
|---|---|---|
| M1 | Delete the entry `66ba40c649d8` from `draft/peer/coverage.toml` | `check_coverage`: UNCLASSIFIED |
| M2 | Change "MUST reject any other peer request" to "SHOULD" in the companion | `check_coverage`: one UNCLASSIFIED and one STALE |
| M3 | Put `bravo@fleet.example` in `mail_to` of `valid/directory-both-lanes.json` | the script above. The gate stays green: the schema cannot see it |

## 8. Deviations

1. **Two existing sentences are changed beyond the brief** (Q1, Q2).
2. **"Fixtures pin the change" does not apply** (finding 4).
3. **Three sentences without a keyword are added beyond the brief**: the Directory's two
   lists share no address (P2), the lane-selection threat (P9), and the core's definition of
   Lane (C2), which said that lanes are open "per peer".
4. **The peer-domain rule binds the Runtime**, not the deployment, because a deployment is
   not a conformance class.
5. **"Never sent as mail" becomes "never as ordinary mail"**, since peer traffic between
   hosts travels in mail messages.

## 9. Out of scope

- Demotion, which messages are candidates on reception, and `site/src/identity.html`'s "A
  message that fails verification is treated as ordinary mail": step 04. Its planner should
  also consider a delivery status notification from a mail provider, which arrives at a peer
  address without a statement and would be dropped.
- `accepted` on the peer lane, at-most-once, which address a Runtime asserts, and "sorted":
  step 08. What follows a hold: step 07.
- Overlap between the Runtime's own domains and a peer's in a configuration: the -02 issues.
- Threading a mail reply: issue, by D16.

## Orchestrator additions

Item 1 was added after verify round 1, items 2 and 3 after verify round 2,
items 4 and 5 after verify round 3.

1. **What happens with no edge cites the right rule for each half.** The first text of P5
   said that a peer request with no edge "is held or rejected, as any request to a recipient
   that policy does not allow", citing the core's section 6.1. That section requires
   `queued_for_human` for any policy miss and gives no choice to reject. The refusal comes
   from "At submission" in the companion's `sec-peer-edges`. The sentence now cites the core
   for the hold and `sec-peer-edges` for the refusal, and P11 follows. No requirement is
   added, and no normative (BCP 14) sentence is added, removed or changed, so there is no new
   coverage entry or ledger row; row P03-8 carries the new wording.
2. **The no-edge sentence covers only a request without a reply key.** The text of item 1 let
   a Runtime hold a follow-up whose edge is not declared, which `sec-peer-corr` requires it to
   reject. P5 and P11 now limit the sentence to a peer request that carries no reply key, and
   leave one that carries a reply key to `sec-peer-corr`, whose text is unchanged. The refusal
   at submission is "between hosts", the scope of the section it cites. No normative sentence
   is added, removed or changed.
3. **Three edits beyond the replacement list, approved.** Each scopes a statement of the
   reply-key refusal to peer requests, as the answer to Q1 requires. None is normative.
   - Companion `sec-peer-exposure`, last sentence of "Lineage declared by the sender is not
     included": "and the request is refused" becomes "and a peer request that carries it is
     refused".
   - Companion changes appendix, "Contradictions removed": "since it is refused" becomes
     "since a peer request that carries it is refused".
   - `fixtures/validate.py`, the docstring's "`in_reply_to` iff resolved" item: "a reply key it
     cannot resolve" becomes "a reply key on a peer request that it cannot resolve".
4. **The second submission covers only a request without a reply key.** A reply within its
   window needs no declared edge, and between hosts it is handed off as signed mail, so a
   conformant Runtime would have failed the submission as first written. P5 now limits it as
   item 2 limits the rule. Checking the rest of the step's text against the same cases found
   one more sentence to correct: "gets a Result and a peer message id for each" is not true of
   a request that is held or refused, since the id is minted when the submit is accepted. It
   now says "gets a Result for each". Neither sentence is normative.
5. **The one-recipient rule alone decides a request with more than one recipient.** A request
   with two recipients, one of them a peer address with no edge, and no reply key was "held"
   by the no-edge sentence and rejected by "One recipient". The no-edge sentence, and the one
   that leaves a request with a reply key to `sec-peer-corr`, now cover only a peer request
   that names one recipient; the second had the same overlap. P5, P11 and row P03-8 follow.
   The table of section 4.2 already says so, and the second submission stays true as written.
   No requirement and no normative sentence is added, removed or changed.
