from pathlib import Path


def test_rs3_910_utf8_1_remap_pairs() -> None:
    root = Path(__file__).resolve().parents[1]
    text = (root / "tools" / "rs-deob" / "remap" / "rs3-910-utf8-1.txt").read_text(
        encoding="utf-8"
    )
    lines = {line.strip() for line in text.splitlines()}
    required = (
        "doUtf8(CharSequence) -> encodedLength",
        "doUtf8(byte[], int, CharSequence) -> encode",
        "doUtf8(byte[], int, int) -> decode",
    )
    missing = [pair for pair in required if pair not in lines]
    assert missing == []
