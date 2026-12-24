from pathlib import Path


REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs3-790-SoundSongCutsceneAction-1.txt"
)
PAIRS = (
    ("acp", "SoundSongCutsceneAction"),
    ("SoundSongCutsceneAction", "NamedLinkNode"),
)


def test_rs3_790_soundsongcutsceneaction_1_pairs():
    found = {}
    for raw in REMAP.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if "->" not in line:
            continue
        current, standard = (part.strip() for part in line.split("->", 1))
        if current and standard:
            found[current] = standard
    missing = [
        f"{current} -> {standard}"
        for current, standard in PAIRS
        if found.get(current) != standard
    ]
    assert not missing, "absent pairs: " + ", ".join(missing)
