from pathlib import Path


_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rsc-115-scanline-1.txt"
)
_PAIRS = (
    ("number1002", "minX"),
    ("number1003", "maxX"),
    ("number1004", "minShade"),
    ("number1005", "maxShade"),
)


def test_rsc_115_scanline_1_pairs():
    found = set()
    for raw in _REMAP.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line or "=" not in line:
            continue
        left, right = line.split("=", 1)
        current = left.strip().rsplit(".", 1)[-1]
        standard = right.split(",", 1)[0].strip()
        if current and standard:
            found.add((current, standard))
    missing = [
        f"{current} -> {standard}"
        for current, standard in _PAIRS
        if (current, standard) not in found
    ]
    assert not missing, "missing pairs: " + ", ".join(missing)
