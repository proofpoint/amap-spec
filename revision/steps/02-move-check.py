#!/usr/bin/env python3
"""02-move-check.py: proves that step 02 moved the peer-origin profile from the
core draft to the companion verbatim. Written with the plan for step 02
(revision/steps/02-move-peer-profile.md); the ledger rows of step 02 name it.

    python3 revision/steps/02-move-check.py [BASE]

BASE is a git ref (default rev-01) or a directory holding a checkout of the
base. The head is the working tree this script sits in.

What it checks:
  1. Normative sentences (draft/tools/normative.py). Every sentence that left
     the core arrived in the companion with the same id (so the same text),
     the companion gained no other, and the core gained none. A sentence that
     was in coverage scope in the core is in scope in the companion.
  2. Coverage entries. Each moved in-scope sentence has left
     draft/coverage.toml and has an entry in draft/peer/coverage.toml with the
     same class, fixtures, note and text, and no baseline flag. The companion
     carries no baseline entry at all.
  3. fixtures.toml entries. An entry whose block now sits in the companion is
     in draft/peer/fixtures.toml, unchanged, and not in draft/fixtures.toml.
  4. Every block of text (the innermost <t>, <li>, <dd>, <dt>, <td>, <th>,
     read as normative.py reads it, so <xref/> contributes nothing) that left
     the core either arrived in the companion with the same text, or carries
     no RFC 2119 keyword. Every block new in the companion either came from
     the core or carries no keyword. Both residual lists are printed for the
     reader: they must match the plan's list of rewrites and glue.
  5. Cross-references in moved blocks. For a block that arrived, each <xref>
     points at what it pointed at in the core: the same local anchor, a local
     equivalent (LOCAL_EQUIV), or <xref target="AMMP" relative="#<anchor>"/>
     naming the core anchor.

Exit 0 if every check holds. Stdlib only.
"""
from __future__ import annotations

import subprocess
import sys
import tomllib
from collections import Counter
from pathlib import Path
import xml.etree.ElementTree as ET

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "draft" / "tools"))
import normative  # noqa: E402

CORE = "draft/draft-amap.xml"
PEER = "draft/peer/draft-ammp-peer.xml"
CORE_COV = "draft/coverage.toml"
PEER_COV = "draft/peer/coverage.toml"
CORE_FX = "draft/fixtures.toml"
PEER_FX = "draft/peer/fixtures.toml"

# A core anchor whose content now has a local home in the companion under a
# different anchor. References to it became local references there.
LOCAL_EQUIV = {"sec-10-3": "sec-peer-conformance"}
INV_LOCAL = {v: k for k, v in LOCAL_EQUIV.items()}


def read_base(base: str, rel: str) -> str | None:
    p = Path(base)
    if p.is_dir():
        f = p / rel
        return f.read_text(encoding="utf-8") if f.exists() else None
    r = subprocess.run(["git", "-C", str(REPO), "show", f"{base}:{rel}"],
                       capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def read_head(rel: str) -> str | None:
    f = REPO / rel
    return f.read_text(encoding="utf-8") if f.exists() else None


def tag(e) -> str:
    return e.tag.split("}")[-1]


def blocks(xml_text: str | None, companion: bool) -> list[tuple[str, tuple]]:
    """(text, normalized xref targets) for every innermost block, in order."""
    if not xml_text:
        return []
    root = ET.fromstring(xml_text.encode("utf-8"))
    out = []

    def norm_target(x) -> str:
        t = x.get("target", "")
        if companion:
            if t == "AMMP":
                rel = x.get("relative", "")
                return rel[1:] if rel.startswith("#") else "AMMP"
            return INV_LOCAL.get(t, t)
        return t

    def visit(node):
        if tag(node) in normative.SKIP:
            return
        if tag(node) in normative.BLOCK and not any(
                tag(c) in normative.BLOCK for c in node.iter() if c is not node):
            text = normative._text(node)
            if text:
                xrefs = tuple(norm_target(x) for x in node.iter() if tag(x) == "xref")
                out.append((text, xrefs))
            return
        for c in node:
            visit(c)

    for part in root:
        if tag(part) in ("front", "middle", "back"):
            visit(part)
    return out


def ids(xml_text: str | None) -> dict[str, str]:
    """sentence id -> anchor (the first one it appears under)."""
    if not xml_text:
        return {}
    d: dict[str, str] = {}
    for a, s in normative.extract(xml_text):
        d.setdefault(normative.sentence_id(s), a)
    return d


def entries(toml_text: str | None, key: str) -> list[dict]:
    return tomllib.loads(toml_text).get(key, []) if toml_text else []


def main(argv: list[str]) -> int:
    base = argv[1] if len(argv) > 1 else "rev-01"
    errors: list[str] = []

    b_core, h_core = read_base(base, CORE), read_head(CORE)
    b_peer, h_peer = read_base(base, PEER), read_head(PEER)
    if b_core is None or h_core is None or h_peer is None:
        print("move-check: cannot read the drafts", file=sys.stderr)
        return 2

    # 1. normative sentences
    bc, hc, bp, hp = ids(b_core), ids(h_core), ids(b_peer), ids(h_peer)
    removed = {i: bc[i] for i in bc if i not in hc}
    gained_core = [i for i in hc if i not in bc]
    arrived = {i: hp[i] for i in hp if i not in bp}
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
    b_cov = {e["id"]: e for e in entries(read_base(base, CORE_COV), "sentence")}
    h_cov = {e["id"]: e for e in entries(read_head(CORE_COV), "sentence")}
    p_cov_list = entries(read_head(PEER_COV), "sentence")
    p_cov = {e["id"]: e for e in p_cov_list}
    for e in p_cov_list:
        if e.get("baseline") or e.get("class") == "unclassified":
            errors.append(f"companion coverage carries a baseline or unclassified entry: {e['id']}")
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
        for k in ("class", "fixtures", "note", "text"):
            if old.get(k) != new.get(k):
                errors.append(f"{PEER_COV} entry {i} differs from the core's in {k!r}")

    # 3. fixtures.toml entries
    b_fx = entries(read_base(base, CORE_FX), "fixture")
    h_fx = {e["anchor"]: e for e in entries(read_head(CORE_FX), "fixture")}
    p_fx = {e["anchor"]: e for e in entries(read_head(PEER_FX), "fixture")}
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
    bcb, hcb = blocks(b_core, False), blocks(h_core, False)
    bpb, hpb = blocks(b_peer, True), blocks(h_peer, True)
    left = Counter(t for t, _ in bcb) - Counter(t for t, _ in hcb)
    new = Counter(t for t, _ in hpb) - Counter(t for t, _ in bpb)
    not_arrived = left - new
    glue = new - left
    moved_texts = left & new
    for t in not_arrived:
        if normative.KEYWORDS.search(t) and not normative.BOILERPLATE.search(t):
            errors.append(f"a normative block left the core and did not arrive: {t[:160]}")
    for t in glue:
        if normative.KEYWORDS.search(t) and not normative.BOILERPLATE.search(t):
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

    print(f"move-check against {base}:")
    print(f"  normative sentences: {len(removed)} left the core, {len(arrived)} arrived "
          f"in the companion, {len(gained_core)} new in the core; "
          f"{len(in_scope)} of the moved are in coverage scope")
    print(f"  coverage entries moved: {sum(1 for i in in_scope if i in p_cov)}; "
          f"fixtures.toml entries moved: {moved_fx}")
    print(f"  blocks: {sum(moved_texts.values())} moved verbatim, "
          f"{sum(not_arrived.values())} left the core without arriving (rewrites), "
          f"{sum(glue.values())} new in the companion (glue)")
    print("  core blocks rewritten or removed (no keyword allowed):")
    for t, n in not_arrived.items():
        print(f"    - {t[:200]}" + (f"  (x{n})" if n > 1 else ""))
    print("  companion blocks not from the core (no keyword allowed):")
    for t, n in glue.items():
        print(f"    + {t[:200]}" + (f"  (x{n})" if n > 1 else ""))
    for e in errors:
        print("  FAIL:", e)
    print("move-check: " + ("FAILED" if errors else "OK"))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
