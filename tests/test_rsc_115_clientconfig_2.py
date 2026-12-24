"""rsc-115 ClientConfig current name to standard name remap pairs."""

from pathlib import Path

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rsc-115-clientconfig-2.txt"
)

_PAIRS = (
    ("number444", "npcCount"),
    ("number462", "textureCount"),
    ("number465", "animationCount"),
    ("number472", "locCount"),
    ("number482", "boundCount"),
    ("number492", "roofCount"),
    ("number495", "decorCount"),
    ("number499", "projectileSpriteCount"),
    ("number500", "spellCount"),
    ("number508", "prayerCount"),
    ("number513", "wordCount"),
    ("number515", "badWordCount"),
    ("call8fd2f9f5", "loadConfig"),
)


def test_rsc_115_clientconfig_2_remap_pairs():
    found = {}
    for raw in _REMAP.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if "->" not in line:
            continue
        current, standard = (part.strip() for part in line.split("->", 1))
        if current and standard:
            found[current] = standard
    missing = [
        f"{current} -> {standard}"
        for current, standard in _PAIRS
        if found.get(current) != standard
    ]
    assert not missing, "missing pairs: " + ", ".join(missing)
