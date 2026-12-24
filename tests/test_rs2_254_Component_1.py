"""rs2-254 Component flow-constant and unused-field remap pairs."""

from pathlib import Path

import pytest

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs2-254-Component-1.txt"
)

_PAIRS = (
    ("valueComponent1", "_flowObfuscator1"),
    ("valueComponent2", "_flowObfuscator2"),
    ("valueComponent3", "unusedShort1"),
    ("valueComponent4", "unusedBoolean1"),
)


@pytest.mark.parametrize(("current", "standard"), _PAIRS)
def test_rs2_254_component_remap_pair(current, standard):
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
