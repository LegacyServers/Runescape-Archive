from pathlib import Path


def test_rs3_790_jagexception_1_remap_pairs() -> None:
    root = Path(__file__).resolve().parents[1]
    text = (
        root / "tools" / "rs-deob" / "remap" / "rs3-790-JagException-1.txt"
    ).read_text(encoding="utf-8")
    lines = {line.strip() for line in text.splitlines()}
    required = ("anc -> JagException",)
    missing = [pair for pair in required if pair not in lines]
    assert missing == []
