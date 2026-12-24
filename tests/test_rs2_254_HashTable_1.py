"""rs2-254 HashTable current-to-standard remap pairs."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REMAP = ROOT / "tools" / "rs-deob" / "remap" / "rs2-254-HashTable-1.txt"

PAIRS = {
    "valueHashTable1": "_flowObfuscator1",
    "valueHashTable2": "_flowObfuscator2",
}


def test_rs2_254_HashTable_1():
    found = {}
    for raw in REMAP.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line or "=" not in line:
            continue
        left, right = line.split("=", 1)
        current = left.strip().split(".")[-1]
        standard = right.strip().split(",")[-1].strip()
        if current in PAIRS:
            found[current] = standard
    missing = [
        f"{current}={standard}"
        for current, standard in PAIRS.items()
        if found.get(current) != standard
    ]
    assert not missing, "absent remap pairs: " + ", ".join(missing)
