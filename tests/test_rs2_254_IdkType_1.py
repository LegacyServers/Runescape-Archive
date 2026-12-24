"""rs2-254 IdkType current name to standard name remap pairs."""

from pathlib import Path

PAIRS = {
    "valueIdkType1": "_flowObfuscator1",
}

REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs2-254-IdkType-1.txt"
)


def test_rs2_254_idktype_pairs_present():
    text = REMAP.read_text(encoding="utf-8")
    found = {}
    for raw in text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line or "=" not in line:
            continue
        left, right = line.split("=", 1)
        current = left.strip().split(".")[-1]
        found[current] = right.strip()
    missing = {name: standard for name, standard in PAIRS.items() if found.get(name) != standard}
    assert missing == {}
