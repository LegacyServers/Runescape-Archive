"""rs2-254 Client flow-constant remap pairs."""

from pathlib import Path

import pytest

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs2-254-Client-2.txt"
)

_PAIRS = (
    ("valueClient2", "_flowObfuscator1"),
    ("valueClient3", "_flowObfuscator2"),
    ("valueClient4", "_flowObfuscator3"),
    ("valueClient7", "_flowObfuscator4"),
    ("valueClient16", "_flowObfuscator5"),
    ("valueClient19", "_flowObfuscator6"),
    ("valueClient26", "_flowObfuscator7"),
    ("valueClient43", "_flowObfuscator8"),
    ("valueClient1", "_flowObfuscator9"),
    ("valueClient5", "_flowObfuscator10"),
    ("valueClient6", "_flowObfuscator11"),
    ("valueClient8", "_flowObfuscator12"),
    ("valueClient10", "_flowObfuscator13"),
    ("valueClient11", "_flowObfuscator14"),
    ("valueClient13", "_flowObfuscator15"),
    ("valueClient15", "_flowObfuscator16"),
    ("valueClient17", "_flowObfuscator17"),
    ("valueClient21", "_flowObfuscator18"),
    ("valueClient22", "_flowObfuscator19"),
    ("valueClient23", "_flowObfuscator20"),
    ("valueClient24", "_flowObfuscator21"),
    ("valueClient25", "_flowObfuscator22"),
    ("valueClient27", "_flowObfuscator23"),
    ("valueClient28", "_flowObfuscator24"),
    ("valueClient29", "_flowObfuscator25"),
)


@pytest.mark.parametrize(("current", "standard"), _PAIRS)
def test_rs2_254_client_remap_pair(current, standard):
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
