"""rsc-159 BZipState unused finals: current name maps to the standard name."""

from pathlib import Path

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rsc-159-BZipState-2.txt"
)

_PAIRS = (
    ("number573", "unusedState0"),
    ("number574", "unusedState1"),
)


def test_rsc_159_bzipstate_2_pairs():
    found = {}
    for raw in _REMAP.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line or "=" not in line:
            continue
        left, right = line.split("=", 1)
        found[left.strip().rsplit(".", 1)[-1]] = right.strip()
    missing = [
        f"{current}={standard}"
        for current, standard in _PAIRS
        if found.get(current) != standard
    ]
    assert not missing, "absent pairs: " + ", ".join(missing)
