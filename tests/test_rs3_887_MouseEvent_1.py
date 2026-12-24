from pathlib import Path


REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs3-887-MouseEvent-1.txt"
)
PAIRS = (
    ("doMouseEvent2/0", "clampDisplayCoord"),
    ("doMouseEvent2222b6/0", "getZoom"),
)


def test_rs3_887_mouseevent_1_pairs():
    found = {}
    for raw in REMAP.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if "=" not in line:
            continue
        current, standard = line.split("=", 1)
        found[current.strip()] = standard.strip()
    missing = [f"{current}={standard}" for current, standard in PAIRS if found.get(current) != standard]
    assert not missing, "absent pairs: " + ", ".join(missing)
