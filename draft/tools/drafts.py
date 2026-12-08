"""drafts.py — the drafts this repository builds, and where their files are.

The single list of drafts the gate tools default to. Every file beside a
draft's XML belongs to that draft: its coverage.toml, its fixtures.toml and
its examples/ directory. schemas/ and fixtures/ are shared by all drafts.
A draft's docName is the Makefile's, which passes it to check_render.py.

Stdlib only.
"""
from __future__ import annotations

from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
CORE = REPO / "draft" / "draft-amap.xml"
PEER = REPO / "draft" / "peer" / "draft-ammp-peer.xml"
DRAFTS = (CORE, PEER)

# Which fixtures each draft's Conformance Suite roster counts, by filename
# prefix (the part before the first "-"). Each prefix belongs to exactly one
# draft's roster, and every fixture on disk must carry one of them;
# check_render.py enforces both. The companion owns the fixtures of the
# peer-origin profile, the Peer Directory and the Fleet Roster.
ROSTER_PREFIXES = {
    CORE: ("identity", "message", "notice", "request", "result"),
    PEER: ("control", "directory", "peer", "roster", "statement"),
}


def coverage_toml(xml) -> Path:
    return Path(xml).resolve().parent / "coverage.toml"


def fixtures_toml(xml) -> Path:
    return Path(xml).resolve().parent / "fixtures.toml"


def examples_dir(xml) -> Path:
    return Path(xml).resolve().parent / "examples"


def roster_prefixes(xml) -> tuple[str, ...]:
    """The fixture prefixes the draft's roster counts (empty if none)."""
    return ROSTER_PREFIXES.get(Path(xml).resolve(), ())


def rel(xml) -> str:
    """The draft's path relative to the repository, for messages and git."""
    p = Path(xml).resolve()
    try:
        return p.relative_to(REPO).as_posix()
    except ValueError:
        return p.as_posix()
