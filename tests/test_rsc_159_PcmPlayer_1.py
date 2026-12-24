"""rsc-159 PcmPlayer remap: each obfuscated member maps to its standard name."""

from pathlib import Path

import pytest

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rsc-159-PcmPlayer-1.txt"
)

_PAIRS = (
    "call69 -> stopPlayback",
    "call70 -> setSamples",
    "number1047 -> samplePos",
    "number1048 -> sampleEnd",
)


@pytest.mark.parametrize("pair", _PAIRS)
def test_rsc_159_pcm_player_1(pair: str) -> None:
    lines = {
        line.split("#", 1)[0].strip()
        for line in _REMAP.read_text(encoding="utf-8").splitlines()
    }
    lines.discard("")
    assert pair in lines
