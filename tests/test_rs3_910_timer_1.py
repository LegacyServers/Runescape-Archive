"""rs3-910 Timer members: each obfuscated token maps to its standard name."""

from pathlib import Path

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs3-910-timer-1.txt"
)

_PAIRS = (
    ("doTimer()", "createTimer"),
    ("doTimer(long)", "sleepForCycles"),
    ("doNanoTimer()", "resetClock"),
    ("doNanoTimer2()", "millisUntilTick"),
    ("doNanoTimer(long)", "advanceTick"),
    ("doNanoTimer22()", "getClockNanos"),
)


def test_rs3_910_timer_1_pairs() -> None:
    lines = {
        line.strip()
        for line in _REMAP.read_text(encoding="utf-8").splitlines()
        if line.strip()
    }
    missing = [
        f"{current} -> {standard}"
        for current, standard in _PAIRS
        if f"{current} -> {standard}" not in lines
    ]
    assert missing == []
