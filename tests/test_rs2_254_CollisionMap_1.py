from pathlib import Path

REMAP = Path(__file__).resolve().parents[1] / "tools/rs-deob/remap/rs2-254-CollisionMap-1.txt"
PAIRS = (
    ("valueCollisionMap1", "_flowObfuscator1"),
    ("valueCollisionMap2", "_flowObfuscator2"),
    ("valueCollisionMap3", "_flowObfuscator3"),
    ("valueCollisionMap4", "_flowObfuscator4"),
    ("valueCollisionMap5", "_flowObfuscator5"),
    ("valueCollisionMap6", "_flowObfuscator6"),
)


def test_rs2_254_CollisionMap_1():
    found = {}
    for raw in REMAP.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        left, right = line.split("=", 1)
        found[left.strip().rsplit(".", 1)[-1]] = right.strip()
    absent = [f"{current} -> {standard}" for current, standard in PAIRS if found.get(current) != standard]
    assert absent == []
