from pathlib import Path


REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs3-790-AlphaMode-1.txt"
)
PAIRS = (
    ("DataBlock1936", "AlphaMode"),
    ("AlphaMode", "SkillXpMode"),
)


def test_rs3_790_alphamode_1_pairs():
    found = {}
    for raw in REMAP.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if "->" in line:
            current, standard = line.split("->", 1)
        elif "=" in line:
            current, standard = line.split("=", 1)
        else:
            continue
        found[current.strip()] = standard.strip()
    missing = [
        f"{current} -> {standard}"
        for current, standard in PAIRS
        if found.get(current) != standard
    ]
    assert not missing, "absent pairs: " + ", ".join(missing)
