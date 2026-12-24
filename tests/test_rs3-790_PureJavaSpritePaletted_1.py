"""rs3-790 PureJavaSpritePaletted: DataBlock2501 maps to the rs3-831 name."""

from pathlib import Path

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs3-790-PureJavaSpritePaletted-1.txt"
)

_PAIRS = (("DataBlock2501", "PureJavaSpritePaletted"),)


def test_rs3_790_purejavaspritepaletted_1_pairs() -> None:
    lines = {
        line.strip()
        for line in _REMAP.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.strip().startswith("#")
    }
    missing = [
        f"{current} -> {standard}"
        for current, standard in _PAIRS
        if f"{current} -> {standard}" not in lines
    ]
    assert missing == []
