"""rsc-115 GameShell current-to-standard remap pairs."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REMAP = ROOT / "tools" / "rs-deob" / "remap" / "rsc-115-gameshell-2.txt"

PAIRS = (
    ("number972", "mindel"),
    ("number984", "fps"),
    ("call30d68b7e", "shellGraphics"),
    ("call13", "unload"),
    ("call389", "paintLoaded"),
    ("call392", "initFrame"),
    ("call393", "resizeShell"),
    ("call394", "setFrameIcon"),
    ("call395", "applyShellSize"),
    ("call396", "getShellWidth"),
    ("call397", "getShellHeight"),
    ("call398", "getViewBox"),
    ("call400", "setFrameSkipLimit"),
)


def test_rsc_115_gameshell_2_remap_pairs():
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
