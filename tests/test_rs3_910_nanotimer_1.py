"""rs3-910 NanoTimer remap: each obfuscated member maps to its standard name."""

from pathlib import Path

import pytest

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs3-910-nanotimer-1.txt"
)

_PAIRS = (
    "doNanoTimer() -> resetClock",
    "doNanoTimer2() -> millisUntilTick",
    "doNanoTimer(long) -> advanceTick",
    "doNanoTimer22() -> getClockNanos",
    "doNanoTimer3() -> averageElapsedNanos",
)


@pytest.mark.parametrize("pair", _PAIRS)
def test_rs3_910_nanotimer_1(pair: str) -> None:
    lines = {
        line.strip()
        for line in _REMAP.read_text(encoding="utf-8").splitlines()
        if line.strip()
    }
    assert pair in lines
