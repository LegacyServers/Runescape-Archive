"""rs3-790 PureJavaModelRelated1 class remap pair."""

from pathlib import Path

import pytest

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs3-790-PureJavaModelRelated1-1.txt"
)

_PAIRS = ("DataBlock2135 -> PureJavaModelRelated1",)


@pytest.mark.parametrize("pair", _PAIRS)
def test_rs3_790_purejavamodelrelated1_1(pair: str) -> None:
    lines = {
        line.strip()
        for line in _REMAP.read_text(encoding="utf-8").splitlines()
        if line.strip()
    }
    assert pair in lines
