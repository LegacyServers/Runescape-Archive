"""rs3-910 MillisTimer remap pairs."""

from pathlib import Path

import pytest

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs3-910-millistimer-1.txt"
)

_PAIRS = (
    ("doNanoTimer()", "resetClock"),
    ("doNanoTimer2()", "millisUntilTick"),
    ("doNanoTimer(long)", "advanceTick"),
    ("doNanoTimer22()", "getClockNanos"),
    ("doMillisTimer()", "averageElapsedNanos"),
)


@pytest.mark.parametrize(("current", "standard"), _PAIRS)
def test_rs3_910_millistimer_1(current: str, standard: str) -> None:
    lines = set(_REMAP.read_text(encoding="utf-8").splitlines())
    assert f"{current} -> {standard}" in lines
