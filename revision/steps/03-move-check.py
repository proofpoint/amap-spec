#!/usr/bin/env python3
"""03-move-check.py: proves that step 03 moved the Peer Directory and the Fleet
Roster from the core draft to the companion verbatim, apart from the two
sentences it splits. Written with the plan for step 03
(revision/steps/03-move-directory-roster.md); the ledger rows of step 03 name
it.

    python3 revision/steps/03-move-check.py [BASE]

BASE is a git ref (default rev-01) or a directory holding a checkout of the
base. The head is the working tree this script sits in.

It reuses the helpers of 02-move-check.py (loaded from the file beside it, not
copied) and checks what that script checks, with three differences that step
03 needs:

  * SPLITS. Two core sentences named artifacts of both drafts. Each is
    replaced by one sentence in the core and one in the companion, with
    exactly the texts below. The old ids must be gone from both drafts, the
    new texts present as normative sentences in the named draft, and each new
    sentence classified (not baseline) in that draft's coverage.toml. A
    keyword-bearing block that left the core, or is new in the companion, is
    allowed only if its normative sentences are all old (or new) split
    sentences.
  * Baseline entries may be classified in the move. The companion's
    coverage.toml carries no baseline, so a moved sentence whose core entry
    was baseline arrives with a real class, a note or fixtures, and the same
    text. Every other moved entry must arrive unchanged.
  * EXAMPLES. draft/examples/directory.json moves to draft/peer/examples/
    byte for byte.

There is no local equivalent anchor in this step (02's sec-10-3 ->
sec-peer-conformance does not apply): every xref in a moved block must name
the same local anchor, or <xref target="AMMP" relative="#<anchor>"/> for the
core anchor it named.

Exit 0 if every check holds. Stdlib only.
"""
from __future__ import annotations

import importlib.util
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("move02", HERE / "02-move-check.py")
m02 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m02)
m02.LOCAL_EQUIV = {}
m02.INV_LOCAL = {}
normative = m02.normative

CORE, PEER = m02.CORE, m02.PEER
CORE_COV, PEER_COV = m02.CORE_COV, m02.PEER_COV
CORE_FX, PEER_FX = m02.CORE_FX, m02.PEER_FX

# old id -> the sentences that replace it, as normative.extract reads them
# (an <xref/> contributes nothing, so "Record ()." is right).
SPLITS = {
    "715f9f1eca20": {
        "core": ["contract_version is REQUIRED on the Submit Request, the Deliver "
                 "Notice, the Inbound Message and the Result."],
        "peer": ["contract_version is REQUIRED on the Peer Notice and the Fleet Roster."],
    },
    "696dd4a58b5a": {
        "core": ["It is OPTIONAL on the Binding Record ()."],
        "peer": ["It is OPTIONAL on the Peer Directory, and the signed Peer Statement "
                 "and Control Notice carry their own version member, v, instead."],
    },
}
EXAMPLES = ("directory.json",)
REAL = {"fixture", "operational", "informative"}


def sentence_ids(text: str) -> list[str]:
    out = []
    for s in normative.SPLIT.split(text):
        s = s.strip()
        if normative.KEYWORDS.search(s) and not normative.BOILERPLATE.search(s):
            out.append(normative.sentence_id(s))
    return out


def main(argv: list[str]) -> int:
    base = argv[1] if len(argv) > 1 else "rev-01"
    errors: list[str] = []
    rb, rh = m02.read_base, m02.read_head

    b_core, h_core = rb(base, CORE), rh(CORE)
    b_peer, h_peer = rb(base, PEER), rh(PEER)
    if b_core is None or h_core is None or b_peer is None or h_peer is None:
        print("move-check: cannot read the drafts", file=sys.stderr)
        return 2

    split_old = set(SPLITS)
    split_new = {"core": {}, "peer": {}}
    for old, parts in SPLITS.items():
        for side in ("core", "peer"):
            for t in parts[side]:
                split_new[side][normative.sentence_id(t)] = (old, t)

    # 1. normative sentences
    bc, hc, bp, hp = m02.ids(b_core), m02.ids(h_core), m02.ids(b_peer), m02.ids(h_peer)
    for old in split_old:
        if old not in bc:
            errors.append(f"split sentence {old} is not in the base core")
        if old in hc or old in hp:
            errors.append(f"split sentence {old} is still present after the split")
    for side, have, had in (("core", hc, bc), ("peer", hp, bp)):
        for sid, (old, t) in split_new[side].items():
            if sid not in have:
                errors.append(f"split of {old}: {side} lacks the sentence {t!r}")
            elif sid in had:
                errors.append(f"split of {old}: {side} already had {t!r} at the base")
    removed = {i: bc[i] for i in bc if i not in hc and i not in split_old}
    arrived = {i: hp[i] for i in hp if i not in bp and i not in split_new["peer"]}
    gained_core = [i for i in hc if i not in bc and i not in split_new["core"]]
    for i in gained_core:
        errors.append(f"core gained a normative sentence: {i} ({hc[i]})")
    for i in removed:
        if i not in arrived:
            errors.append(f"left the core but did not arrive in the companion: {i} ({removed[i]})")
    for i in arrived:
        if i not in removed:
            errors.append(f"new in the companion, not from the core: {i} ({arrived[i]})")
    in_scope = [i for i in removed if normative.in_coverage_scope(removed[i])]
    for i in in_scope:
        if i in arrived and not normative.in_coverage_scope(arrived[i]):
            errors.append(f"left coverage scope in the move: {i} ({removed[i]} -> {arrived[i]})")

    # 2. coverage entries
    b_cov = {e["id"]: e for e in m02.entries(rb(base, CORE_COV), "sentence")}
    h_cov = {e["id"]: e for e in m02.entries(rh(CORE_COV), "sentence")}
    p_cov_list = m02.entries(rh(PEER_COV), "sentence")
    p_cov = {e["id"]: e for e in p_cov_list}
    for e in p_cov_list:
        if e.get("baseline") or e.get("class") == "unclassified":
            errors.append(f"companion coverage carries a baseline or unclassified entry: {e['id']}")
    classified = 0
    for i in in_scope:
        if i in h_cov:
            errors.append(f"moved sentence still classified in {CORE_COV}: {i}")
        old, new = b_cov.get(i), p_cov.get(i)
        if new is None:
            errors.append(f"moved sentence has no entry in {PEER_COV}: {i}")
            continue
        if old is None:
            errors.append(f"moved sentence had no entry in base {CORE_COV}: {i}")
            continue
        if old.get("baseline") or old.get("class") == "unclassified":
            classified += 1
            if new.get("class") not in REAL or new.get("baseline"):
                errors.append(f"{PEER_COV} entry {i} was baseline and is still not classified")
            elif new["class"] == "fixture" and not new.get("fixtures"):
                errors.append(f"{PEER_COV} entry {i}: class fixture lists no fixtures")
            elif new["class"] != "fixture" and not new.get("note"):
                errors.append(f"{PEER_COV} entry {i}: class {new['class']} needs a note")
            if old.get("text") != new.get("text"):
                errors.append(f"{PEER_COV} entry {i} differs from the core's in 'text'")
            continue
        for k in ("class", "fixtures", "note", "text"):
            if old.get(k) != new.get(k):
                errors.append(f"{PEER_COV} entry {i} differs from the core's in {k!r}")
    for old in split_old:
        if old in h_cov or old in p_cov:
            errors.append(f"split sentence {old} still has a coverage entry")
    for side, cov in (("core", h_cov), ("peer", p_cov)):
        for sid, (old, t) in split_new[side].items():
            e = cov.get(sid)
            if e is None:
                errors.append(f"split of {old}: no {side} coverage entry for {sid}")
            elif e.get("class") not in REAL or e.get("baseline"):
                errors.append(f"split of {old}: {side} entry {sid} is not classified")

    # 3. fixtures.toml entries (none expected to move, but check as 02 does)
    b_fx = m02.entries(rb(base, CORE_FX), "fixture")
    h_fx = {e["anchor"]: e for e in m02.entries(rh(CORE_FX), "fixture")}
    p_fx = {e["anchor"]: e for e in m02.entries(rh(PEER_FX), "fixture")}
    moved_fx = 0
    for e in b_fx:
        src = f'anchor="{e["anchor"]}-src"'
        if src in h_peer and src not in h_core:
            moved_fx += 1
            if e["anchor"] in h_fx:
                errors.append(f"{CORE_FX} still lists {e['anchor']}, whose block moved")
            if p_fx.get(e["anchor"]) != e:
                errors.append(f"{PEER_FX} entry for {e['anchor']} is missing or changed")

    # 4. blocks of text
    bcb, hcb = m02.blocks(b_core, False), m02.blocks(h_core, False)
    bpb, hpb = m02.blocks(b_peer, True), m02.blocks(h_peer, True)
    left = Counter(t for t, _ in bcb) - Counter(t for t, _ in hcb)
    new = Counter(t for t, _ in hpb) - Counter(t for t, _ in bpb)
    not_arrived = left - new
    glue = new - left
    moved_texts = left & new
    for t in not_arrived:
        sids = sentence_ids(t)
        if sids and not all(s in split_old for s in sids):
            errors.append(f"a normative block left the core and did not arrive: {t[:160]}")
    for t in glue:
        sids = sentence_ids(t)
        if sids and not all(s in split_new["peer"] for s in sids):
            errors.append(f"a new companion block carries a keyword: {t[:160]}")

    # 5. cross-references of moved blocks
    core_xrefs: dict[str, set] = {}
    for t, x in bcb:
        if t in moved_texts:
            core_xrefs.setdefault(t, set()).add(x)
    for t, x in hpb:
        if t in moved_texts and x not in core_xrefs.get(t, set()):
            errors.append(f"xrefs changed meaning in a moved block: {x} not in "
                          f"{sorted(core_xrefs.get(t, set()))}: {t[:120]}")

    # 6. examples
    moved_ex = 0
    for name in EXAMPLES:
        old = rb(base, f"draft/examples/{name}")
        if old is None:
            errors.append(f"draft/examples/{name} is not in the base")
            continue
        if rh(f"draft/examples/{name}") is not None:
            errors.append(f"draft/examples/{name} is still in the core's examples")
        newx = rh(f"draft/peer/examples/{name}")
        if newx != old:
            errors.append(f"draft/peer/examples/{name} is missing or differs from the base's "
                          f"draft/examples/{name}")
        else:
            moved_ex += 1

    print(f"move-check (step 03) against {base}:")
    print(f"  normative sentences: {len(removed)} left the core, {len(arrived)} arrived "
          f"in the companion, {len(gained_core)} new in the core; "
          f"{len(in_scope)} of the moved are in coverage scope")
    print(f"  split: {len(split_old)} core sentences replaced by "
          f"{len(split_new['core'])} in the core and {len(split_new['peer'])} in the companion")
    print(f"  coverage entries moved: {sum(1 for i in in_scope if i in p_cov)} "
          f"({classified} classified in the move); fixtures.toml entries moved: {moved_fx}; "
          f"examples moved: {moved_ex}")
    print(f"  blocks: {sum(moved_texts.values())} moved verbatim, "
          f"{sum(not_arrived.values())} left the core without arriving (rewrites), "
          f"{sum(glue.values())} new in the companion (glue)")
    print("  core blocks rewritten or removed (no keyword allowed, except split sentences):")
    for t, n in not_arrived.items():
        print(f"    - {t[:200]}" + (f"  (x{n})" if n > 1 else ""))
    print("  companion blocks not from the core (no keyword allowed, except split sentences):")
    for t, n in glue.items():
        print(f"    + {t[:200]}" + (f"  (x{n})" if n > 1 else ""))
    for e in errors:
        print("  FAIL:", e)
    print("move-check: " + ("FAILED" if errors else "OK"))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
