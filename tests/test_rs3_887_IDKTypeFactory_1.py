from pathlib import Path


def test_remap_contains_each_current_to_standard_pair():
    path = (
        Path(__file__).resolve().parents[1]
        / "tools/rs-deob/remap/rs3-887-IDKTypeFactory-1.txt"
    )
    lines = [
        line.split("#", 1)[0].strip()
        for line in path.read_text(encoding="utf-8").splitlines()
    ]
    assert "doIDKTypeFactory2/0 -> getModel" in lines
    assert "doIDKTypeFactory22/0 -> hasReadyHeads" in lines
    assert "doIDKTypeFactory222/0 -> getHeadModel" in lines
