"""rs2-254 GameShell flow-constant remap pairs."""

from pathlib import Path

import pytest

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs2-254-GameShell-1.txt"
)

_PAIRS = (
    ("valueGameShell1", "_flowObfuscator1"),
    ("valueGameShell2", "_flowObfuscator2"),
    ("valueGameShell3", "_flowObfuscator3"),
    ("valueGameShell4", "_flowObfuscator4"),
    ("valueGameShell5", "_flowObfuscator5"),
    ("valueGameShell6", "_flowObfuscator6"),
)


@pytest.mark.parametrize(("current", "standard"), _PAIRS)
def test_rs2_254_gameshell_remap_pair(current, standard):
    text = _REMAP.read_text(encoding="utf-8")
    mapped = None
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        left, right = line.split("=", 1)
        name = left.strip().rsplit(".", 1)[-1]
        if name != current:
            continue
        mapped = right.strip()
        break
    assert mapped == standard
