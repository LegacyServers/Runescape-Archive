"""rs3-790 LocCreateCutsceneActionPart2 class remap pair."""

from pathlib import Path


_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs3-790-LocCreateCutsceneActionPart2-1.txt"
)

_PAIRS = ("DataBlock2056 -> LocCreateCutsceneActionPart2",)


def test_rs3_790_loccreatecutsceneactionpart2_1_pairs() -> None:
    lines = {
        line.split("#", 1)[0].strip()
        for line in _REMAP.read_text(encoding="utf-8").splitlines()
    }
    missing = [pair for pair in _PAIRS if pair not in lines]
    assert missing == [], "absent pairs: " + ", ".join(missing)
