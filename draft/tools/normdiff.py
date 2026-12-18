#!/usr/bin/env python3
"""normdiff.py — the normative diff of each draft between a git ref and the
working tree: every RFC 2119 sentence added, removed or changed.

Why: the draft XML is canonical and hand-edited, and an XML diff is a poor way
to see a change in meaning. A reviewer reads this instead. CI writes it to the
job summary on every pull request. A change in meaning then also needs its
schemas/ and fixtures/ counterpart (WORKFLOWS.md), and check_coverage.py makes
the new sentence's classification a decision.

    normdiff.py [BASE] [--draft XML]...    BASE is a git ref; default origin/main

With no --draft, every draft in drafts.DRAFTS that exists in the working tree
is reported, each under its own heading. A draft that does not exist at BASE
is diffed against nothing: every normative sentence in it is new.

For the core only: if BASE predates the canonical XML (draft/draft-amap.xml),
the committed rendering in dist/ (draft-rapp-ammp-00.xml; draft-rapp-amap-00.xml
or draft-amap-00.xml before the 2026-10 rename) is used instead, so the diff
can span the switch. Informational: always exits 0 unless git itself fails.

Stdlib only.
"""
from __future__ import annotations

import difflib
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import drafts  # noqa: E402
import normative  # noqa: E402

REPO = drafts.REPO
CANDIDATES = ("draft/draft-amap.xml", "dist/draft-rapp-ammp-00.xml", "dist/draft-rapp-amap-00.xml", "dist/draft-amap-00.xml")


def ref_exists(ref: str) -> bool:
    r = subprocess.run(["git", "-C", str(REPO), "rev-parse", "--verify", "--quiet",
                        f"{ref}^{{commit}}"], capture_output=True, text=True)
    return r.returncode == 0


def at_ref(ref: str, rel_path: str) -> tuple[str, str] | None:
    """(path at ref, XML) for the draft at rel_path, or None if it is absent."""
    candidates = CANDIDATES if rel_path == CANDIDATES[0] else (rel_path,)
    for path in candidates:
        r = subprocess.run(["git", "-C", str(REPO), "show", f"{ref}:{path}"],
                           capture_output=True, text=True)
        if r.returncode == 0:
            return path, r.stdout
    return None


def report(base: str, xml: Path) -> None:
    name = drafts.rel(xml)
    found = at_ref(base, name)
    head_xml = xml.read_text(encoding="utf-8")
    if found is None:
        base_path, old = "absent", []
    else:
        base_path, base_xml = found
        old = normative.extract(base_xml)
    new = normative.extract(head_xml)
    old_ids = {normative.sentence_id(s): (a, s) for a, s in old}
    new_ids = {normative.sentence_id(s): (a, s) for a, s in new}
    removed = [old_ids[i] for i in old_ids if i not in new_ids]
    added = [new_ids[i] for i in new_ids if i not in old_ids]

    # pair a removed and an added sentence as "changed" when they are close
    changed, used = [], set()
    for ra, rs in removed:
        best, score = None, 0.0
        for k, (aa, as_) in enumerate(added):
            if k in used:
                continue
            r = difflib.SequenceMatcher(None, rs, as_).ratio()
            if r > score:
                best, score = k, r
        if best is not None and score >= 0.6:
            used.add(best)
            changed.append((ra, rs, added[best][0], added[best][1]))
    changed_old = {rs for _, rs, _, _ in changed}
    removed = [(a, s) for a, s in removed if s not in changed_old]
    added = [x for k, x in enumerate(added) if k not in used]

    print(f"## Normative diff: {name}: {base} ({base_path}) → working tree\n")
    if found is None:
        print(f"{name} does not exist at {base}: every normative sentence in it is new.\n")
    if not (added or removed or changed):
        print("No normative sentence was added, removed or changed.\n")
        return
    print(f"{len(added)} added, {len(removed)} removed, {len(changed)} changed. "
          "A change in meaning needs its schemas/ and fixtures/ counterpart, and "
          f"every new or reworded sentence needs a class in {drafts.rel(drafts.coverage_toml(xml))}.\n")
    if added:
        print("### Added\n")
        for a, s in added:
            print(f"- `{a}`: {s}")
        print()
    if removed:
        print("### Removed\n")
        for a, s in removed:
            print(f"- `{a}`: {s}")
        print()
    if changed:
        print("### Changed\n")
        for oa, os_, na, ns in changed:
            print(f"- `{oa}` → `{na}`\n  - before: {os_}\n  - after:  {ns}")
        print()


def main(argv: list[str]) -> int:
    args, xmls = [], []
    it = iter(argv[1:])
    for a in it:
        if a == "--draft":
            xmls.append(Path(next(it)))
        elif a.startswith("--draft="):
            xmls.append(Path(a.split("=", 1)[1]))
        else:
            args.append(a)
    base = args[0] if args else "origin/main"
    if not ref_exists(base):
        sys.exit(f"normdiff: {base} is not a commit")
    for xml in xmls or [d for d in drafts.DRAFTS if d.exists()]:
        report(base, xml)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
