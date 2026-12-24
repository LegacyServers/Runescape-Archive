from pathlib import Path


def test_remap_contains_each_current_to_standard_pair():
    path = (
        Path(__file__).resolve().parents[1]
        / "tools/rs-deob/remap/rs3-887-DataBlock1007-1.txt"
    )
    lines = [
        line.split("#", 1)[0].strip()
        for line in path.read_text(encoding="utf-8").splitlines()
    ]
    assert "doDataBlock835/1 -> getGroupIndex" in lines
    assert "doDataBlock835/2 -> addGroup" in lines
