"""rs2-254 Client flow-constant remap pairs."""

from pathlib import Path


_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs2-254-Client-3.txt"
)
_PAIRS = (
    ("valueClient30", "_flowObfuscator26"),
    ("valueClient31", "_flowObfuscator27"),
    ("valueClient32", "_flowObfuscator28"),
    ("valueClient33", "_flowObfuscator29"),
    ("valueClient34", "_flowObfuscator30"),
    ("valueClient36", "_flowObfuscator31"),
    ("valueClient37", "_flowObfuscator32"),
    ("valueClient38", "_flowObfuscator33"),
    ("valueClient39", "_flowObfuscator34"),
    ("valueClient40", "_flowObfuscator35"),
    ("valueClient42", "_flowObfuscator36"),
    ("valueClient45", "_flowObfuscator37"),
    ("valueClient46", "_flowObfuscator38"),
    ("valueClient47", "_flowObfuscator39"),
    ("valueClient48", "_flowObfuscator40"),
    ("valueClient9", "_flowObfuscator41"),
    ("valueClient12", "_flowObfuscator42"),
    ("valueClient14", "_flowObfuscator43"),
    ("valueClient18", "_flowObfuscator44"),
    ("valueClient20", "_flowObfuscator45"),
    ("valueClient35", "_flowObfuscator46"),
    ("valueClient41", "_flowObfuscator47"),
    ("valueClient44", "_flowObfuscator48"),
)


def test_rs2_254_client_3_remap_pairs():
    found = {}
    for raw in _REMAP.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line or "=" not in line:
            continue
        left, right = line.split("=", 1)
        current = left.strip().rsplit(".", 1)[-1]
        standard = right.strip()
        if current and standard:
            found[current] = standard
    missing = [
        f"{current} -> {standard}"
        for current, standard in _PAIRS
        if found.get(current) != standard
    ]
    assert not missing, "missing pairs: " + ", ".join(missing)
