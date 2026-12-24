from pathlib import Path


def test_rsc_159_stream_2_pairs():
    path = (
        Path(__file__).resolve().parents[1]
        / "tools"
        / "rs-deob"
        / "remap"
        / "rsc-159-Stream-2.txt"
    )
    mapped = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if "=" not in line:
            continue
        left, right = line.split("=", 1)
        current = left.strip().rsplit(".", 1)[-1].split("(", 1)[0]
        mapped[current] = right.strip()
    expected = {
        "call143": "readBytes",
        "call6c7d81d6": "startPacket",
        "call60c8c054": "finishPacket",
    }
    missing = [
        f"{current}={standard}"
        for current, standard in expected.items()
        if mapped.get(current) != standard
    ]
    assert not missing, "absent pairs: " + ", ".join(missing)
