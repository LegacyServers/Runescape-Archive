from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REMAP = ROOT / "tools" / "rs-deob" / "remap" / "rs2-254-ClientProj-1.txt"

PAIRS = (
    "valueClientProj1 -> _flowObfuscator1",
    "valueClientProj2 -> _flowObfuscator2",
)


def test_rs2_254_ClientProj_1_remap_contains_each_pair():
    text = REMAP.read_text(encoding="utf-8") if REMAP.is_file() else ""
    lines = [line.strip() for line in text.splitlines()]
    missing = [pair for pair in PAIRS if pair not in lines]
    assert not missing, missing
