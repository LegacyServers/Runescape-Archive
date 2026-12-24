"""rsc-115 Stream members: each obfuscated token maps to its standard name."""

from pathlib import Path

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rsc-115-stream-2.txt"
)

_PAIRS = (
    ("number591", "length"),
    ("number592", "retry"),
    ("number593", "maxRetries"),
    ("call130", "read"),
    ("call131", "available"),
    ("call135", "g2"),
    ("call136", "g4"),
    ("call146", "putRsaLong"),
    ("call6c7d81d6", "beginPacket"),
    ("call60c8c054", "finishPacket"),
)


def test_rsc_115_stream_2_pairs() -> None:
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
