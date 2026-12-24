"""rs3-910 StringTools members: each obfuscated token maps to its standard name."""

from pathlib import Path

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs3-910-stringtools-1.txt"
)

_PAIRS = (
    ("doStringTools(CharSequence, char)", "countChar"),
    ("doStringTools(Object[], int, int)", "concat"),
    ("doStringTools(CharSequence)", "isInt"),
    ("doStringTools(CharSequence, int, boolean)", "isIntRadix"),
    ("doDataBlock12722(CharSequence, int, boolean)", "parseIntRadix"),
    ("doStringTools(int, boolean)", "toStringSigned"),
    ("doStringTools(int, int, boolean)", "toStringRadix"),
    ("doStringTools3(CharSequence)", "rawHashCode"),
    ("doDataBlock12722222(CharSequence)", "longHashCode"),
    ("doStringTools(String, char, String)", "replaceChar"),
)


def test_rs3_910_stringtools_1_pairs() -> None:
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
