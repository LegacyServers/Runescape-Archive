from pathlib import Path


def test_rs2_254_ClientStream_1():
    remap = Path(__file__).resolve().parents[1] / "tools/rs-deob/remap/rs2-254-ClientStream-1.txt"
    found = {}
    for raw in remap.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if "=" not in line:
            continue
        left, right = line.split("=", 1)
        current = left.strip().rsplit(".", 1)[-1]
        standard = right.split(",")[-1].strip()
        found[current] = standard
    pairs = {
        "valueClientStream1": "_flowObfuscator1",
        "valueClientStream2": "_flowObfuscator2",
        "valueClientStream3": "_flowObfuscator3",
    }
    missing = {name: standard for name, standard in pairs.items() if found.get(name) != standard}
    assert not missing
