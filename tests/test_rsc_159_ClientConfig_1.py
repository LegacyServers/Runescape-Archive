from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REMAP = ROOT / "tools" / "rs-deob" / "remap" / "rsc-159-ClientConfig-1.txt"

PAIRS = (
    ("call8fd2f9f5", "loadConfig"),
    ("number476", "objCount"),
    ("number477", "objSpriteCount"),
    ("number489", "npcCount"),
    ("number508", "textureCount"),
    ("number511", "animationCount"),
    ("number518", "locCount"),
    ("number528", "boundCount"),
    ("number538", "roofCount"),
    ("number541", "decorCount"),
    ("number545", "projectileSpriteCount"),
    ("number546", "spellCount"),
    ("number554", "prayerCount"),
    ("number559", "packWordCount"),
    ("number561", "censorWordCount"),
    ("number563", "modelCount"),
    ("number567", "stringPos"),
    ("number568", "integerPos"),
)


def test_rsc_159_clientconfig_1_remap_contains_each_pair():
    found = {}
    for raw in REMAP.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if "=" not in line:
            continue
        left, right = line.split("=", 1)
        left = left.strip()
        if left.startswith("ClientConfig."):
            left = left[len("ClientConfig.") :]
        current = left.split("(", 1)[0]
        found[current] = right.strip()
    missing = [f"{current} -> {standard}" for current, standard in PAIRS if found.get(current) != standard]
    assert missing == []
