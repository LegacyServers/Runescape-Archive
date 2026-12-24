from pathlib import Path


def test_rs2_254_filestream_flow_names():
    remap = (
        Path(__file__).resolve().parents[1]
        / "tools"
        / "rs-deob"
        / "remap"
        / "rs2-254-FileStream-1.txt"
    )
    pairs = (("valueFileStream1", "_flowObfuscator1"),)
    found = set()
    for raw in remap.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if "->" not in line:
            continue
        current, standard = (part.strip() for part in line.split("->", 1))
        if current and standard:
            found.add((current, standard))
    missing = [
        f"{current} -> {standard}"
        for current, standard in pairs
        if (current, standard) not in found
    ]
    assert not missing
