"""rsc-159 ClientStream read, close, and buffer remap pairs."""

from pathlib import Path

import pytest

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rsc-159-ClientStream-1.txt"
)

_PAIRS = (
    ("call139", "read"),
    ("call140", "available"),
    ("flag673", "closed"),
    ("flag678", "writerClosed"),
    ("number675", "bufLen"),
    ("number676", "bufPos"),
)


@pytest.mark.parametrize(("current", "standard"), _PAIRS)
def test_rsc_159_clientstream_remap_pair(current, standard):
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
