"""rs3-887 CutsceneAction_Sub1Part remap pairs from rs3-910 PlayerEntity."""

from pathlib import Path

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs3-887-CutsceneAction_Sub1Part-1.txt"
)
_PAIRS = (("doCutsceneAction_Sub15/0", "size"),)


def test_rs3_887_cutsceneaction_sub1part_1_pairs() -> None:
    found: dict[str, str] = {}
    for raw in _REMAP.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if "->" not in line:
            continue
        current, standard = (part.strip() for part in line.split("->", 1))
        if current and standard:
            found[current] = standard
    missing = {
        current: standard
        for current, standard in _PAIRS
        if found.get(current) != standard
    }
    assert not missing
