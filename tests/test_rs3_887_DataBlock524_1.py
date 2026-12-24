from pathlib import Path


PAIRS = (
    "doDataBlock1039/1 -> decode",
    "doDataBlock1039/4 -> reverseDecode",
    "doDataBlock10392/1 -> reverseDecode",
)


def test_remap_contains_each_current_to_standard_pair():
    path = (
        Path(__file__).resolve().parents[1]
        / "tools/rs-deob/remap/rs3-887-DataBlock524-1.txt"
    )
    lines = [
        line.split("#", 1)[0].strip()
        for line in path.read_text(encoding="utf-8").splitlines()
    ]
    missing = [pair for pair in PAIRS if pair not in lines]
    assert not missing, "absent remap pairs: " + ", ".join(missing)
