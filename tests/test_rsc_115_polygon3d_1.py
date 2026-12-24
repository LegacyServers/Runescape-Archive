"""rsc-115 Polygon3D current name to standard name remap pairs."""

from pathlib import Path

REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rsc-115-polygon3d-1.txt"
)

PAIRS = {
    "number1001": "linkedFace",
    "number1000": "drawIndex",
    "number985": "minScreenX",
    "number986": "minScreenY",
    "number987": "maxScreenX",
    "number988": "maxScreenY",
    "number989": "minZ",
    "number990": "maxZ",
    "number992": "face",
    "number993": "depth",
    "number994": "normalX",
    "number995": "normalY",
    "number996": "normalZ",
    "number997": "normalDot",
    "number998": "fillIndex",
}


def test_rsc_115_polygon3d_1_pairs():
    mapped = {}
    for raw in REMAP.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if "=" not in line:
            continue
        left, right = line.split("=", 1)
        current = left.strip().rsplit(".", 1)[-1].split("(", 1)[0]
        mapped[current] = right.strip()
    missing = [
        f"{current} -> {standard}"
        for current, standard in PAIRS.items()
        if mapped.get(current) != standard
    ]
    assert not missing, "absent pairs: " + ", ".join(missing)
