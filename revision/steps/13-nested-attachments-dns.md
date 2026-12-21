# Step 13: Nested attachments and DNS exfiltration (#47) (plan)

The step can be planned as briefed. Nothing in it changes a decision in
`revision/DESIGN.md` section 2, and nothing in it changes the wire: no schema,
no fixture and no Volume path changes. It is an `operator` step, so the pull
request stops for the editor. The plan adds **no RFC 2119 keyword**: both new
sentences are keyword-free, so there is no ledger row and no coverage entry,
and `normdiff` reports nothing. Three points are put to the editor in
section 8, each with the answer this plan takes:

1. **The nested-attachment sentence has no keyword** (8.1). It describes the
   two shapes and how a Connector tells them apart. The alternative is a
   `MUST NOT` that forbids listing a flattened message twice (ledger `add`).
   **Recommendation: no keyword.**
2. **The DNS sentence has no keyword and no guide text** (8.2). It names the
   channel as outside the protocol's boundary, as the brief says. The
   alternatives are a `SHOULD NOT` on the Runtime resolving names before its
   policy decision, or a keyword-free paragraph in `IMPLEMENTING.md`
   section 8. That paragraph is drafted in 8.2, ready to use.
   **Recommendation: neither in this step.**
3. **The changes appendix is tightened by 36 words to make room** (8.3). Each
   cut is listed in 4.3 and none changes what an entry says. The editor sees
   the wording.

## 1. Outcome

When the step is done:

- In section "Inbound attachment Descriptors" (`sec-7-2`), the "MIME edges"
  paragraph says that an attachment that is itself a message
  (`message/rfc822`) and carries attachments of its own is published, at the
  Runtime's choice, either as one opaque Descriptor of that `media_type` or
  flattened into a Descriptor for each attachment it encloses and none for
  itself. It also says that a Connector that finds a `message/rfc822`
  Descriptor therefore knows that the attachments inside it are not listed
  separately. It uses only the members that exist today.
- In Security Considerations, "Recipient policy and header injection"
  (`sec-11-7`), a new paragraph says that recipient policy does not cover
  the DNS. A name the Agent chooses (a recipient's domain, a host in a link
  in the body) reaches the name servers for that name when anything resolves
  it, which can happen before any recipient-policy decision. The name can
  carry data out by a channel outside the protocol's boundary.
- The core's changes appendix gains the entry "Two gaps closed." Older
  entries are tightened without changing their meaning, so the appendix
  measures 596 words (at most 600).
- No normative sentence in either draft changes. The gate passes. The pull
  request references #47, which the operator closes when it merges
  (finding 10).

## 2. Findings

What I checked, and how. All of it is on the branch
`step-13-nested-attachments-dns`, which is `rev-01` at "step 12: Operational
failure: restored filesystems, full disks, interrupted drains (#45) (#70)"
(`git diff rev-01 --stat` is empty).

1. **The gate is green at the base.** `python3 fixtures/validate.py`: "121
   fixtures checked, 0 unexpected", then "114 signed peer cases and 10 MIME
   cases checked, RFC 8032 vectors ok, 0 unexpected". `make -C draft`: green;
   `check_coverage (draft/draft-amap.xml): 91 normative sentences in scope: 24
   fixture, 3 informative, 58 operational, 6 unclassified`; companion: `159 …
   63 fixture, 6 informative, 90 operational, 0 unclassified`.
   `make -C draft reproducible`: identical. `python3 site/build_site.py
   --check`: "site: 15 pages, docs/ matches site/". The site mentions neither
   DNS nor `message/rfc822`, so it is unaffected.

2. **Issue #47** (`gh -R proofpoint/amap-spec issue view 47`; no comments).
   Title "Nested attachments and DNS exfiltration: one sentence each". (1)
   Inbound Descriptors are a flat list, and the draft does not say what a
   Runtime does with a `message/rfc822` attachment that carries attachments:
   "flatten them into the list, or publish the whole thing as one opaque
   blob. One sentence should state which, or that it is the Runtime's choice
   and how the Descriptor shows it." (2) Recipient policy is named as the
   exfiltration boundary, but resolving an Agent-chosen name (a recipient
   domain, a link in a body) leaks through the DNS before any policy
   decision; "it deserves a sentence in Security Considerations as an
   implementation note". The brief takes the "Runtime's choice" branch of
   (1), and asks for one sentence each.

3. **What the draft says today about attachments.** `<section
   anchor="sec-7-2">` ("Inbound attachment Descriptors"), last paragraph,
   "MIME edges": `filename` is the decoded, sanitized display string; "An
   attachment is any part carrying `Content-Disposition: attachment`
   [RFC2183], or any named or non-inline part, inline images and
   `multipart/related` parts included ([RFC2045], [RFC2046])"; the declared
   `media_type` is display-only, and the Runtime's sniffing governs its
   policy. `grep -n -i 'rfc822\|nested\|flatten'` over the core draft,
   `IMPLEMENTING.md` and `schemas/` finds nothing on nesting. The Inbound
   Message's Descriptors "follow" `sec-7-2` (`sec-7-3`), so one sentence in
   `sec-7-2` covers both documents. RFC 2046, which defines
   `message/rfc822`, is already a normative reference and is cited in the
   same sentence the new one follows.

4. **The Descriptor members today** (`schemas/deliver-notice.schema.json`,
   `message.attachments.items`; the Inbound Message's are the same):
   `filename`, `media_type`, `size_bytes`, `disposition` (required);
   `sha256`, `content_ref` (only with `disposition: "clean"`). No member
   marks nesting. So, with the members that exist, the only way a Connector
   can tell the two shapes apart is `media_type`: a Descriptor of type
   `message/rfc822` is a whole message published as one attachment, and a
   flattened message has no Descriptor of its own. The sentence fixes that
   reading by saying that a flattened message gets "none for itself". An
   attachment taken out of a flattened message is not marked as such; the
   brief does not ask for that, and no member could carry it without a wire
   change.

5. **Why `media_type` is a sound signal here, although it is a display
   string.** On the mail tree the Descriptor's `media_type` is the
   sender-declared type, and a Connector conveys that (`sec-7-1`,
   "Presentation obligations"). But in MIME the declared `Content-Type` is
   what makes a part an encapsulated message at all: a parser descends into
   a part only because it is declared `message/rfc822`. A Runtime that
   flattens a part writes no Descriptor for it, and one that does not
   flatten writes one with the declared type. So a `message/rfc822`
   Descriptor always means "one opaque attachment", whatever the sender
   intended. The converse does not hold (a message declared
   `application/octet-stream` is one opaque attachment of that type), and
   the sentence claims only the one direction. The sentence's safety
   consequence is already in the draft: a `clean` assertion "covers the
   bytes" (`sec-7-2`, "Display strings and declared sizes"), so a `clean`
   opaque message vouches for everything it encloses, and a Runtime that
   cannot determine that "MUST NOT assert clean" (`11bfca921fb0`).

6. **The companion agrees.** Peer Notice Descriptors "are exactly those of"
   core section 7.2 (`draft/peer/draft-ammp-peer.xml`, section "The Peer
   Tree"), so the new sentence applies to them. The companion's selection
   rule (section "Carriage, and the Candidate the Verifier Sees", "Leaves")
   walks the MIME tree "descending only into `multipart/*`. Every other part
   is a leaf, including `message/rfc822`", and the receiver takes the
   Descriptors from the verified statement, in leaf order ("What is
   published"). So on the peer tree the choice is already made: one opaque
   Descriptor. The core grants the choice; the profile makes it. No
   companion change is needed. The companion cites core section numbers
   (`7.2`, `10.1`, `D`); this step adds no section, so `check_render`'s
   companion number check is unaffected.

7. **What the draft says today about recipient policy and the DNS.** `<section
   anchor="sec-11-7">` ("Recipient policy and header injection"), first
   paragraph: "Recipient policy is the exfiltration boundary, and a Runtime
   decision …", then the addr-spec profile. Second paragraph: header
   injection. `grep -n -i 'dns'` finds the DNS only in `sec-11-16`
   ("Special-use domain names", "the public DNS"), which is about where mail
   is handed, not about lookups. "DNS" is on the RFC Editor's list of
   well-known abbreviations, and `sec-11-16` already uses it unexpanded, so
   no expansion and no new reference are needed. `sec-11-7` contains **no
   normative sentence** today (extracted with `draft/tools/normative.py`, see
   section 5).

8. **Why neither sentence carries a keyword (the interop test).**
   - *Nested attachments.* A second Connector handles each Descriptor on its
     own and needs nothing more to interoperate: either shape is a valid
     list of Descriptors with the existing obligations. What the sentence
     adds is how to read a `message/rfc822` Descriptor. A Runtime that both
     listed a flattened message and its enclosed attachments would make a
     Connector present them twice, which is untidy but not unsafe, and the
     sentence's "none for itself" already describes what a Runtime does.
     The paragraph the sentence joins ("MIME edges") is written the same
     way: definitional present tense, no keyword. See 8.1 for the keyword
     alternative.
   - *DNS.* The channel is outside the protocol's boundary: the provider, an
     outbound scanner or the recipient's mail system can resolve names in a
     message after the Runtime has sent it, and a link in a body is never
     subject to recipient policy at all. No requirement on a Runtime or a
     Connector closes it, which is why the brief calls it "outside the
     protocol's boundary". A keyword in `sec-11-7` would also falsify
     Security Considerations' opening claim that, except in `sec-11-8`,
     `sec-11-15` and `sec-11-16`, every requirement it refers to is stated
     in Sections 4 to 10. See 8.2.

9. **Prototype, and what it measured.** I applied the text changes of
   section 4 to a copy of `draft/draft-amap.xml` in a scratch directory and:
   - compared `normative.extract()` (from `draft/tools/normative.py`) on the
     base and on the copy: identical, 96 normative sentences, so no sentence
     id changes, `check_coverage` counts stay as in finding 1, and `normdiff`
     reports nothing. The sentence splitter (`SPLIT` in `normative.py`) only
     matters for paragraphs with a keyword; neither changed paragraph has
     one.
   - rendered it with `xml2rfc --v3 --no-network --text` (3.34.1, the
     Makefile's `X2R`): core 18,970 words (base 18,829; limit 24,000).
   - measured the changes appendix with the awk command of section 7 (step
     12's): **596** (base 599; limit 600).
   An earlier draft of the appendix edits measured 622, then 600; the
   wording in 4.3 is the one at 596. If the implementer's measurement is
   over 600, report the number; do not cut the new entry's reason ("The -00
   did not say").

10. **Closing #47.** The step's pull request targets `rev-01`, not `main`.
    GitHub closes an issue from a "Closes #47" keyword only when the pull
    request merges into the default branch, so it would not fire here. The
    pull request body says "Resolves #47", and the operator closes #47 when
    they merge (the brief: "#47 can be closed against the step's pull
    request").

11. **Dead ends to avoid.**
    - Do not add a `nested`, `parent` or `enclosed_in` member, or a fixture
      with `media_type: "message/rfc822"`. The first is a wire change
      (Stage 3); the second adds a fixture, which Stage 2 allows only if it
      changes no result, and the brief does not ask for one. A fixture could
      not show the property anyway: a validator sees one document, not the
      MIME message it came from.
    - Do not mention `message/global` ([RFC6532]) in the sentence. It is
      the internationalized form of the same thing, but it needs a new
      reference and the brief names `message/rfc822`. Listed in section 9.
    - Do not put the DNS sentence in `sec-11-16` ("Special-use domain
      names"). That section is about handing mail to an outside mail
      system; the DNS sentence qualifies "Recipient policy is the
      exfiltration boundary", which is in `sec-11-7`.
    - Do not start the DNS paragraph with "That boundary": with the addr-spec
      sentences between, the antecedent is unclear. It starts "Recipient
      policy does not cover the DNS".
    - Do not touch the companion, `IMPLEMENTING.md`, `draft/coverage.toml`
      or `revision/ledger.md`: no keyword is added, so none of them changes.

## 3. Files

| File | Change |
|---|---|
| `draft/draft-amap.xml` | One sentence in `sec-7-2` (4.1); one paragraph in `sec-11-7` (4.2); the changes appendix `app-history`: a new entry and tightened older ones (4.3). |
| `dist/draft-rapp-ammp-01.xml`, `dist/draft-rapp-ammp-01.txt` | Regenerated by `make -C draft`, never edited. |

Nothing else: not the companion, `schemas/`, `fixtures/`,
`draft/coverage.toml`, `draft/fixtures.toml`, `IMPLEMENTING.md`,
`revision/ledger.md`, `docs/`, `site/`, `CLAUDE.md`, `README.md`,
`CONFORMANCE.md`, `WORKFLOWS.md` or `draft/README.md`. No count or version
changes, so no documentation follows. `revision/COUNT.jsonl` is the
orchestrator's.

## 4. Text changes

All in `draft/draft-amap.xml`. Each `old` block occurs exactly once; replace
it with the `new` block byte for byte (line breaks inside a `<t>` do not
matter to the rendering, but keep them as given so the measurements of
finding 9 hold).

### 4.1 `<section anchor="sec-7-2">`, the "MIME edges" paragraph

old:

```xml
non-inline part, inline images and <tt>multipart/related</tt> parts included
(<xref target="RFC2045"/>, <xref target="RFC2046"/>). The declared
```

new:

```xml
non-inline part, inline images and <tt>multipart/related</tt> parts included
(<xref target="RFC2045"/>, <xref target="RFC2046"/>). An attachment that is
itself a message (<tt>message/rfc822</tt>) and carries attachments of its own
is published, at the Runtime's choice, either as one opaque Descriptor of that
<tt>media_type</tt> or flattened into a Descriptor for each attachment it
encloses and none for itself, so a Connector that finds a
<tt>message/rfc822</tt> Descriptor knows that the attachments inside it are
not listed separately. The declared
```

It renders as:

> An attachment that is itself a message (message/rfc822) and carries
> attachments of its own is published, at the Runtime's choice, either as
> one opaque Descriptor of that media_type or flattened into a Descriptor
> for each attachment it encloses and none for itself, so a Connector that
> finds a message/rfc822 Descriptor knows that the attachments inside it are
> not listed separately.

No keyword. Nothing else in `sec-7-2` changes.

### 4.2 `<section anchor="sec-11-7">`, a new second paragraph

old:

```xml
some legitimate <xref target="RFC5322"/> addresses cannot be expressed.</t>
```

new:

```xml
some legitimate <xref target="RFC5322"/> addresses cannot be expressed.</t>
        <t>Recipient policy does not cover the DNS: a name the Agent chooses,
such as a recipient's domain or a host in a link in the body, reaches the name
servers for that name as soon as anything resolves it, which a Runtime's
address check or a content scanner can do before any recipient-policy decision
is made, so the name itself can carry data out by a channel outside this
protocol's boundary.</t>
```

The new `<t>` sits between the recipient-policy paragraph and the
header-injection paragraph ("Any Agent-authored string that is composed into
a header field …"), indented like them. No keyword, no new reference. The
section's other paragraphs do not change.

### 4.3 `<section anchor="app-history" removeInRFC="true">`

Eight replacements, in document order. The first seven tighten older entries
without changing what they say; the eighth adds the step's entry.

**(a) The opening paragraph.** old:

```xml
      <t>AMMP was specified and implemented before it was brought to the IETF.
Its contract was versioned on its own scale, from 1.0.0 to 3.1.0, separately
from the wire version (<xref target="sec-10-1"/>), and draft-rapp-ammp-00
corresponds to contract 3.1.0. That history, with the reasons it gives for
several rules in this document, is in the Historical Background appendix of
draft-rapp-ammp-00, in the frozen contract text (<tt>spec/contract.md</tt>)
and in the version control history of the repository at
<eref target="https://github.com/proofpoint/amap-spec"/>. This appendix lists
what has changed since draft-rapp-ammp-00. None of it changes the wire:
<tt>contract_version</tt> is still <tt>"2"</tt>.</t>
```

new:

```xml
      <t>AMMP was specified and implemented before it came to the IETF,
under a contract versioned from 1.0.0 to 3.1.0 separately from the wire
version (<xref target="sec-10-1"/>); draft-rapp-ammp-00 corresponds to
3.1.0. That history, which gives the reasons for several rules here,
is in the Historical Background appendix of draft-rapp-ammp-00, the frozen
contract text (<tt>spec/contract.md</tt>) and the repository's version
control history at <eref target="https://github.com/proofpoint/amap-spec"/>.
None of the changes below alters the wire: <tt>contract_version</tt> is still
<tt>"2"</tt>.</t>
```

(The appendix's title already says it lists the changes since the -00, so
"This appendix lists …" goes; "on its own scale" is what "separately from
the wire version" says.)

**(b) "The peer lane is a companion document."** old:

```xml
keeps the Volume rules a profile builds on, so an implementation that does not
support the profile is unaffected.</t>
```

new:

```xml
keeps the Volume rules a profile builds on, so an implementation without the
profile is unaffected.</t>
```

**(c) "Requirements state properties, not mechanism."**, first sentence. old:

```xml
Reviewers found the -00 too long, and much of it was detail a second
implementation does not need to interoperate.
```

new:

```xml
Reviewers found the -00 too long, much of it detail that a second
implementation does not need to interoperate.
```

**(d) The same entry, second sentence.** old:

```xml
and any means that achieves it
conforms.
```

new:

```xml
and any means achieving it
conforms.
```

**(e) "Two rules state their scope."** old:

```xml
monotonic, and the formula that derived it from the directory contents is
gone, because any value that is never reused interoperates; the
Submit-Request Schema (<xref target="app-a"/>) says the same.
```

new:

```xml
monotonic, and the formula deriving it from the directory is gone, since
any value never reused interoperates; the Submit-Request Schema
(<xref target="app-a"/>) agrees.
```

**(f) "Framing and scope."** old:

```xml
exclude what readers had taken to
be in scope
```

new:

```xml
exclude what readers took to
be in scope
```

**(g) "Definitions and examples."** old:

```xml
so the suite checks every example in this
document.</t>
```

new:

```xml
so the suite checks every example.</t>
```

**(h) The new entry**, between "Definitions and examples." and
"References.". old:

```xml
        <li>
          <t><strong>References.</strong>
```

new:

```xml
        <li>
          <t><strong>Two gaps closed.</strong> The -00 did not say how an
attached message with its own attachments is published
(<xref target="sec-7-2"/>), or that Agent-chosen names can leak data through
the DNS (<xref target="sec-11-7"/>).</t>
        </li>
        <li>
          <t><strong>References.</strong>
```

It renders as: "*Two gaps closed.* The -00 did not say how an attached
message with its own attachments is published (Section 7.2), or that
Agent-chosen names can leak data through the DNS (Section 11.7)." It says
what changed (the two sections now say it) and why (the -00 left both
open), with no keyword.

Measured with all of 4.1 to 4.3 applied: appendix **596** words, core 18,970
(finding 9).

## 5. Proposed ledger

**No rows.** The step adds, removes and changes no normative sentence, in
either draft. The brief allows a keyword only if a sentence passes the
interop test; finding 8 explains why neither does, and section 8 puts that
to the editor.

For the record, the normative sentences of the sections the step touches,
all unchanged (ids from `normative.sentence_id`):

| Section | Id | Sentence (start) | Outcome |
|---|---|---|---|
| `sec-7-2` | `11bfca921fb0` | "A Runtime that cannot make the determination MUST NOT assert clean …" | unchanged, no row |
| `sec-7-2` | `544119e67923` | "A Runtime MAY publish an attachment's bytes at inbound/notices/… only for a Descriptor …" | unchanged, no row |
| `sec-7-2` | `6f052fc1425f` | "The content_ref binding. content_ref's leading notice_id prefix MUST equal …" | unchanged, no row |
| `sec-7-2` | `1018ab1f2cf6` | "The array index is the binding authority (): a consumer that resolves bytes MUST derive …" | unchanged, no row |
| `sec-7-2` | `e2c7b22bb259` | "A consumer MUST tolerate a Descriptor whose bytes it does not resolve …" | unchanged, no row |
| `sec-7-2` | `1179040d9242` | "A Connector MUST resolve published bytes only within the notices/ directory …" | unchanged, no row |
| `sec-11-7` | — | (no normative sentence) | — |
| `app-history` | — | (no normative sentence) | — |

If the editor chooses a keyword (8.1 option B, or 8.2 option B), the rows
are drafted there.

## 6. Acceptance

| # | Criterion | Check |
|---|---|---|
| A1 | (brief) The inbound attachment text says what a Runtime may do with a `message/rfc822` attachment carrying attachments: one opaque attachment or flattened into the Descriptor list. | The script in section 7 finds, inside `<section anchor="sec-7-2">`, one sentence containing `message/rfc822`, "at the Runtime's choice", "opaque Descriptor" and "flattened". |
| A2 | (brief) The sentence says how a Connector can tell which, using the Descriptor members that exist today. | The same sentence contains "a Connector that finds a" … "Descriptor knows". `git diff --stat rev-01 -- schemas fixtures` is empty. Reader's check: the signal is `media_type`, an existing member (finding 4). |
| A3 | (brief) Security Considerations says, in one sentence, that an Agent-chosen name reaches the DNS (a recipient domain, a link in a body) before any recipient-policy decision is made, and that it is an exfiltration channel outside the protocol's boundary. | The script finds, inside `<section anchor="sec-11-7">`, one `<t>` that is one sentence (one terminal period) and contains "DNS", "recipient's domain", "link in the body", "before any recipient-policy decision" and "outside this protocol's boundary". |
| A4 | (brief) Each sentence adds an RFC 2119 keyword only if it passes the interop test; any keyword gets a ledger row and a coverage class. | Neither sentence carries a keyword (the script checks both). `make -C draft normdiff BASE=rev-01` prints "No normative sentence was added, removed or changed." for both drafts; `git diff rev-01 -- revision/ledger.md draft/coverage.toml draft/peer` is empty. If the editor chose a keyword (section 8), this criterion is checked against the rows drafted there instead. |
| A5 | (brief) The gate passes. | `python3 fixtures/validate.py && make -C draft`: 121 fixtures, 0 unexpected; 114 signed peer cases and 10 MIME cases, 0 unexpected; `check_coverage` counts unchanged from finding 1. |
| A6 | (brief) #47 can be closed against the step's pull request. | The pull request body says "Resolves #47" (finding 10); A1 to A3 cover both items of the issue. |
| A7 | (Stage 2) No wire change. | `git diff --stat rev-01 -- schemas fixtures draft/peer draft/examples` is empty; the fixture counts are as in A5. |
| A8 | (Stage 2) Lengths. | `wc -w dist/draft-rapp-ammp-01.txt` ≤ 24,000 (expected 18,970); changes appendix ≤ 600 (expected 596), by the command in section 7. |
| A9 | (added) The changes entry says what changed and why, and the tightened entries say what they said. | Read the rendered appendix against `git show rev-01:dist/draft-rapp-ammp-01.txt`: each of the seven edits of 4.3 (a) to (g) removes words, not content. The new entry names both sections and the reason. |
| A10 | (added) `dist/` is generated and reproducible, and the repository's rules hold. | `make -C draft reproducible`; `git status --short dist/` empty after `make -C draft`; `python3 site/build_site.py --check`; `check_render` (part of `make -C draft`) reports no host paths or personal identifiers. No reviewer or other product is named in the new text (reader's check). |
| A11 | (added) The step stays inside itself. | `git diff --name-only rev-01` lists exactly `draft/draft-amap.xml`, `dist/draft-rapp-ammp-01.xml`, `dist/draft-rapp-ammp-01.txt` (plus `revision/steps/13-nested-attachments-dns.md` and `revision/COUNT.jsonl`, which the loop adds). |

## 7. Verification

Run from the repository root on the step's branch.

```sh
# 1. the gate (A5, A10)
python3 fixtures/validate.py && make -C draft
make -C draft reproducible
git status --short dist/            # empty
python3 site/build_site.py --check

# 2. normative diff (A4): "No normative sentence was added, removed or changed." twice
make -C draft normdiff BASE=rev-01

# 3. lengths (A8)
wc -w dist/draft-rapp-ammp-01.txt   # <= 24000; expected 18970
awk '/^Appendix [A-Z]\.  Changes since draft-rapp-ammp-00$/{f=1} /^Authors. Addresses$/{f=0} f' \
  dist/draft-rapp-ammp-01.txt \
  | grep -v -E '^Rapp & Adams .*\[Page [0-9]+\]$|^Internet-Draft .*AMMP' | wc -w   # <= 600; expected 596

# 4. scope (A4, A7, A11)
git diff --stat rev-01 -- schemas fixtures draft/peer draft/examples \
  draft/coverage.toml draft/fixtures.toml revision/ledger.md IMPLEMENTING.md   # empty
git diff --name-only rev-01

# 5. the two sentences (A1 to A4)
python3 - <<'EOF'
import re, subprocess, sys
sys.path.insert(0, "draft/tools")
import normative

ok = True
def check(cond, msg):
    global ok
    print(("ok   " if cond else "FAIL ") + msg)
    ok &= bool(cond)

xml = open("draft/draft-amap.xml", encoding="utf-8").read()
base = subprocess.run(["git", "show", "rev-01:draft/draft-amap.xml"],
                      capture_output=True, text=True, check=True).stdout
check(normative.extract(xml) == normative.extract(base),
      "normative sentences identical to rev-01")

def section(text, anchor):
    m = re.search(r'<section anchor="%s">(.*?)</section>' % re.escape(anchor), text, re.S)
    return m.group(1)
plain = lambda s: " ".join(re.sub(r"<[^>]+>", "", s).split())
KW = re.compile(normative.KEYWORDS.pattern)

s72 = plain(section(xml, "sec-7-2"))
i = s72.find("An attachment that is itself a message")
j = s72.find("not listed separately.", i)
sent = s72[i:j + len("not listed separately.")] if i >= 0 and j >= 0 else ""
for needle in ["message/rfc822", "at the Runtime's choice", "opaque Descriptor",
               "flattened", "none for itself", "a Connector that finds a", "knows"]:
    check(needle in sent, f"sec-7-2 nested sentence contains {needle!r}")
check(sent and not KW.search(sent), "nested sentence carries no keyword")

paras = re.findall(r"<t>(.*?)</t>", section(xml, "sec-11-7"), re.S)
dns = [plain(p) for p in paras if "DNS" in p]
check(len(dns) == 1, "sec-11-7 has one DNS paragraph")
d = dns[0] if dns else ""
check(d.count(". ") == 0 and d.endswith("."), "the DNS paragraph is one sentence")
for needle in ["Recipient policy does not cover the DNS", "a name the Agent chooses",
               "recipient's domain", "link in the body",
               "before any recipient-policy decision", "outside this protocol's boundary"]:
    check(needle in d, f"DNS sentence contains {needle!r}")
check(d and not KW.search(d), "DNS sentence carries no keyword")
check(len(paras) == 3, "sec-11-7 has three paragraphs (policy, DNS, header injection)")

hist = plain(section(xml.replace('<section anchor="app-history" removeInRFC="true">',
                                 '<section anchor="app-history">'), "app-history"))
check("Two gaps closed. The -00 did not say" in hist, "changes entry present")
check(not KW.search(hist), "changes appendix carries no keyword")
sys.exit(0 if ok else 1)
EOF
```

The verifier also reads:

- the two new sentences in the rendered text, against findings 4 to 8: the
  nested sentence claims only the one direction (a `message/rfc822`
  Descriptor means the enclosed attachments are not listed separately),
  and it does not contradict "MIME edges" or the companion's selection rule
  (finding 6);
- the DNS sentence against the brief: it names a recipient domain and a
  link in a body, says the name can reach the DNS before any
  recipient-policy decision, and calls the channel outside the protocol's
  boundary, with no requirement;
- the changes appendix, rendered, against `rev-01`'s (A9).

## 8. Deviations

None from the brief. Three points for the editor; the plan takes the answer
given in each.

### 8.1 The nested-attachment sentence: no keyword (recommended)

**Option A (planned).** The sentence of 4.1, keyword-free, in the style of
the "MIME edges" paragraph it joins. A second implementation interoperates
without more: each Descriptor is handled on its own whichever shape the
Runtime chose (finding 8).

**Option B.** Bind the one thing the Connector's reading depends on: "A
Runtime that flattens such a message MUST NOT also list it as a
Descriptor." This is a ledger row `add` in `sec-7-2`, with class
`operational` in `draft/coverage.toml` (a validator sees one document, not
the MIME message it came from), and the new sentence id taken from
`python3 draft/tools/check_coverage.py draft/draft-amap.xml --emit`. Its
justification would be that a Connector which tells the Agent "the
attachments of this forwarded message are inside it" is wrong otherwise.
That is presentation, not interoperability or safety, so the plan does not
take it.

**Recommendation: A.**

### 8.2 The DNS sentence: no keyword, and no guide text (recommended)

**Option A (planned).** The paragraph of 4.2: a threat description in
Security Considerations (RFC 3552), keyword-free, naming the channel as
outside the protocol's boundary, as the brief says.

**Option B.** Add "A Runtime SHOULD NOT resolve a name taken from a Submit
Request before its recipient-policy decision." It would close only the
Runtime's own pre-decision lookups, not those of downstream systems or of
links in a sent body (finding 8). It would also make `sec-11-7` a fourth
exception to the opening claim of Security Considerations, which would then
need editing. A ledger row `add`; `sec-11` is outside coverage scope, so no
coverage entry. Not recommended.

**Option C.** Leave the draft as in A, and add a keyword-free paragraph at
the end of `IMPLEMENTING.md` section 8 ("Composing outbound mail"), which
already serves "Recipient policy and header injection". Ready to use:

```markdown
**Names the Agent chooses.** A Runtime that resolves a recipient's domain,
or follows a link in a body, before its recipient-policy decision sends that
name to the DNS even for a request it then rejects. Checking a domain only
after policy has admitted the recipient avoids that for the Runtime's own
lookups. Systems after the Runtime, such as the provider, an outbound
scanner or the recipient's mail system, can still resolve names in a
message that was sent. A deployment that needs to narrow the channel sends
its own components' lookups through a resolver it controls, and gives the
Agent's sandbox no resolver of its own.
```

If taken, the core sentence can end with "(<xref target="AMMP-IMPL"/>,
section 8)", as `sec-11-2` already points to section 7.3; that adds 4 words
to the core and none to the appendix. The brief asks for one sentence and
no guide text, so the plan does not include it.

**Recommendation: A in this step; C is a reasonable addition if the editor
wants Security Considerations to name a countermeasure.**

### 8.3 The changes appendix is tightened to fit

The appendix was at 599 of 600 words after step 12. The new entry costs 33
rendered words (counting the bullet, as the awk measure does), so 4.3 (a) to
(g) remove 36 from older entries, and the appendix ends at 596. Each cut removes words, not content: a sentence the
title already says, "on its own scale" (said again by "separately from the
wire version"), "contract" before "3.1.0" the second time, "that does not
support" → "without", "in this document" after "every example", and the like.
The editor may prefer other cuts; any that keep the total at or under 600
and change no entry's meaning will do. Step 14 starts with 4 words of room
and will need to tighten too.

## 9. Out of scope

- **`message/global`** ([RFC6532], the internationalized message type).
  The same choice applies to it, but naming it needs a new reference and the
  brief names `message/rfc822`. A candidate for the editor's pass.
- **A member that marks a flattened attachment's origin** (for example the
  index of the enclosing message). That is a wire change, Stage 3.
- **A fixture with a `message/rfc822` Descriptor.** It would pass the gate
  for any reading, so it proves nothing about the sentence (finding 11).
- **Guide text on DNS or on flattening** (`IMPLEMENTING.md`), unless the
  editor takes 8.2 option C in review. Guidance on flattening (depth limits,
  what happens to the enclosed message's own headers and body, caps) is not
  asked for.
- **The companion.** Its selection rule already treats `message/rfc822` as
  a leaf (finding 6).
- Steps 14 and 15.
