"""rs2-254 AnimFrame flow-constant remap pairs."""

from pathlib import Path

import pytest

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs2-254-AnimFrame-1.txt"
)

_PAIRS = (("valueAnimFrame1", "_flowObfuscator1"),)


@pytest.mark.parametrize(("current", "standard"), _PAIRS)
def test_rs2_254_animframe_remap_pair(current, standard):
    text = _REMAP.read_text(encoding="utf-8")
    mapped = None
    for raw in text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line or "=" not in line:
            continue
        left, right = line.split("=", 1)
        name = left.strip().rsplit(".", 1)[-1]
        if name != current:
            continue
        mapped = right.strip()
        break
    assert mapped == standard
