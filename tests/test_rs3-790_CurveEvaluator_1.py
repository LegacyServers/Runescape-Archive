"""rs3-790 CurveEvaluator type remap pairs."""

from pathlib import Path

import pytest

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs3-790-CurveEvaluator-1.txt"
)

_PAIRS = (
    "DataBlock160 -> CurveEvaluator",
    "CurveEvaluator -> ParticleLimits",
)


@pytest.mark.parametrize("pair", _PAIRS)
def test_rs3_790_curveevaluator_remap_pair(pair: str) -> None:
    lines = {
        raw.split("#", 1)[0].strip()
        for raw in _REMAP.read_text(encoding="utf-8").splitlines()
    }
    lines.discard("")
    assert pair in lines
