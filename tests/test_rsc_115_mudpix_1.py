"""rsc-115 MudPix current-to-standard remap pairs."""

from pathlib import Path

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rsc-115-mudpix-1.txt"
)

_PAIRS = {
    "call3f614d": "drawEntitySprite",
}


def test_rsc_115_mudpix_1_remap_pairs() -> None:
    found: dict[str, str] = {}
    for raw in _REMAP.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if "->" not in line:
            continue
        current, standard = (part.strip() for part in line.split("->", 1))
        current = current.rsplit(".", 1)[-1]
        if current and standard:
            found[current] = standard
    missing = [
        f"{current} -> {standard}"
        for current, standard in _PAIRS.items()
        if found.get(current) != standard
    ]
    assert not missing, "absent remap pairs: " + ", ".join(missing)
