from pathlib import Path


def test_rs3_910_stream_1():
    remap = (
        Path(__file__).resolve().parents[1]
        / "tools"
        / "rs-deob"
        / "remap"
        / "rs3-910-stream-1.txt"
    )
    lines = {
        line.strip()
        for line in remap.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    }
    required = (
        "doStream(Buffer, int, int) -> bindBuffer",
        "doStream() -> getPosition",
        "doStream(int) -> setOffset",
        "doStream2(int) -> writeByte",
        "doStream(float) -> writeFloatBigEndian",
        "doStream2(float) -> writeFloatLittleEndian",
        "doStream2() -> flush",
    )
    missing = [pair for pair in required if pair not in lines]
    assert missing == []
