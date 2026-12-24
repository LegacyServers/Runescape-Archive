from pathlib import Path


def test_rsc_159_bzip2_2_pairs():
    path = (
        Path(__file__).resolve().parents[1]
        / "tools"
        / "rs-deob"
        / "remap"
        / "rsc-159-BZip2-2.txt"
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
        "call1349d657": "findSymbolIndex",
        "number645": "unusedConstant1",
        "number646": "unusedConstant2",
        "number649": "unusedConstant0",
        "number655": "unusedConstant0b",
        "number656": "unusedConstant1b",
    }
    for current, standard in expected.items():
        assert mapped.get(current) == standard
