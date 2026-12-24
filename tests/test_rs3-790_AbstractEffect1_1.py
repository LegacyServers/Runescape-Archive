"""rs3-790 AbstractEffect1 current name to standard name remap pairs."""

from pathlib import Path

import pytest

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs3-790-AbstractEffect1-1.txt"
)

_PAIRS = (
    "DataBlock2506 -> AbstractEffect1",
    "AbstractEffect1 -> SkillIterator",
)


@pytest.mark.parametrize("pair", _PAIRS)
def test_rs3_790_abstracteffect1_remap_pair(pair: str) -> None:
    lines = {
        line.split("#", 1)[0].strip()
        for line in _REMAP.read_text(encoding="utf-8").splitlines()
    }
    lines.discard("")
    assert pair in lines
