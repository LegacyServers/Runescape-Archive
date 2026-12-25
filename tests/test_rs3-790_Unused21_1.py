from pathlib import Path


REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs3-790-Unused21-1.txt"
)
PAIRS = (
    ("DataBlock1375", "Unused21"),
    ("Unused21", "SelectedWidget"),
)


def test_rs3_790_unused21_1_pairs():
    found = {}
    for raw in REMAP.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if "=" not in line:
            continue
        current, standard = line.split("=", 1)
        found[current.strip()] = standard.strip()
    missing = [f"{current}={standard}" for current, standard in PAIRS if found.get(current) != standard]
    assert not missing, "absent pairs: " + ", ".join(missing)
