"""rs3-790 Unused15Part class remap: ahu maps to the rs3-831 name."""

from pathlib import Path

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs3-790-Unused15Part-1.txt"
)

_PAIRS = ("ahu -> Unused15Part",)


def test_rs3_790_unused15part_1_pairs() -> None:
    lines = {
        line.split("#", 1)[0].strip()
        for line in _REMAP.read_text(encoding="utf-8").splitlines()
    }
    missing = [pair for pair in _PAIRS if pair not in lines]
    assert missing == [], "absent pairs: " + ", ".join(missing)
