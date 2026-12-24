"""Check rs3-887 Statics remap pairs from rs3-910 ScriptRunner."""

from pathlib import Path

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs3-887-Statics-1.txt"
)
_PAIRS = (
    ("doStatics3222b46/1", "random_sound_pitch"),
    ("doStatics3222b54/1", "getbit_range"),
)


def test_rs3_887_statics_remap_pairs():
    found = {}
    for raw in _REMAP.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if "=" not in line:
            continue
        left, right = line.split("=", 1)
        found[left.strip().rsplit(".", 1)[-1]] = right.strip()
    for current, standard in _PAIRS:
        assert found.get(current) == standard
