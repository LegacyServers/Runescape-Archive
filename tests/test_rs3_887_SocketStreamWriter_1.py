from pathlib import Path


def test_rs3_887_socketstreamwriter_pairs():
    remap = (
        Path(__file__).resolve().parents[1]
        / "tools"
        / "rs-deob"
        / "remap"
        / "rs3-887-SocketStreamWriter-1.txt"
    )
    found = {}
    for raw in remap.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if "=" not in line:
            continue
        current, standard = line.split("=", 1)
        found[current.strip()] = standard.strip()
    assert found.get("doSocketStreamWriter2/2") == "loadSprite"
