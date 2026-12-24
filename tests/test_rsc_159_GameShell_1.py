"""rsc-159 GameShell shell and input remap pairs."""

from pathlib import Path

import pytest

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rsc-159-GameShell-1.txt"
)

_PAIRS = (
    ("call396", "onPaint"),
    ("call399", "getShellWidth"),
    ("call400", "getShellHeight"),
    ("call401", "getFrame"),
    ("call403", "setMaxUpdates"),
    ("flag993", "appletMode"),
    ("number998", "loadState"),
    ("flag1000", "noLogo"),
    ("flag1009", "keyCurlyBraceLeft"),
    ("flag1010", "keyCurlyBraceRight"),
    ("flag1011", "keyArrowLeft"),
    ("flag1012", "keyArrowRight"),
    ("flag1013", "keyArrowUp"),
    ("flag1014", "keyArrowDown"),
    ("flag1015", "keySpace"),
    ("flag1016", "keyN"),
    ("number1017", "mindel"),
    ("flag1024", "lowDetailMode"),
    ("number1001", "progress"),
    ("number1018", "mouseX"),
    ("number1019", "mouseY"),
    ("number1020", "mouseButton"),
    ("number1021", "mouseClickButton"),
    ("number1022", "activeKeyHeld"),
    ("number1023", "keyHeld"),
)


@pytest.mark.parametrize(("current", "standard"), _PAIRS)
def test_rsc_159_gameshell_remap_pair(current, standard):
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
