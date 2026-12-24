"""rs3-887 FontPart8 members: current name maps to the rs3-902 FontPart name."""

from pathlib import Path


def test_rs3_887_fontpart8_remap_pairs() -> None:
    remap = (
        Path(__file__).resolve().parents[1]
        / "tools"
        / "rs-deob"
        / "remap"
        / "rs3-887-FontPart8-1.txt"
    )
    expected = {
        "doFontPart11/5": "drawChar",
    }
    found: dict[str, str] = {}
    for raw in remap.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if "->" not in line:
            continue
        current, standard = (part.strip() for part in line.split("->", 1))
        if current and standard:
            found[current] = standard
    missing = {
        current: standard
        for current, standard in expected.items()
        if found.get(current) != standard
    }
    assert not missing
