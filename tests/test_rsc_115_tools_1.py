"""rsc-115 jagex.Tools current-to-standard remap pairs."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REMAP = ROOT / "tools" / "rs-deob" / "remap" / "rsc-115-tools-1.txt"

PAIRS = (
    ("number617", "badWordCount"),
    ("number619", "wordCount"),
    ("call541827d3", "openStream"),
    ("call165", "p8"),
    ("call174", "hashName"),
    ("call2e3198b4", "loadFile"),
    ("call3cc33792", "encodeChat"),
    ("call18c46ebf", "charIndex"),
    ("call85aa3cc8", "decodeChat"),
    ("call7c884ded", "censorChat"),
    ("call4e831c9a", "charsMatch"),
    ("call186", "charsContinue"),
)


def test_rsc_115_tools_1_remap_pairs():
    found = set()
    for raw in REMAP.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if "->" not in line:
            continue
        current, standard = (part.strip() for part in line.split("->", 1))
        standard = standard.split("(", 1)[0].strip()
        if current and standard:
            found.add((current, standard))
    missing = [
        f"{current} -> {standard}"
        for current, standard in PAIRS
        if (current, standard) not in found
    ]
    assert not missing, "absent remap pairs: " + ", ".join(missing)
