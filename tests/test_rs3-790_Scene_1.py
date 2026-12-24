"""rs3-790 Scene type remap: each current name maps to its standard name."""

from pathlib import Path

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs3-790-Scene-1.txt"
)
_PAIRS = (
    ("DataBlock2383", "Scene"),
    ("Scene", "UninstantiableMarker"),
)


def test_rs3_790_scene_1_pairs_present():
    lines = set()
    for raw in _REMAP.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if line:
            lines.add(line)
    missing = [
        f"{current} -> {standard}"
        for current, standard in _PAIRS
        if f"{current} -> {standard}" not in lines
    ]
    assert not missing, "absent pairs: " + ", ".join(missing)
