from pathlib import Path


def test_rsc_159_tools_1_pairs():
    path = (
        Path(__file__).resolve().parents[1]
        / "tools"
        / "rs-deob"
        / "remap"
        / "rsc-159-Tools-1.txt"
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
        "call541827d3": "read",
        "call2e3198b4": "loadJagFile",
        "call3cc33792": "encodeChat",
        "call18c46ebf": "charIndex",
        "call85aa3cc8": "decodeChat",
        "call7c884ded": "censorChat",
        "call4e831c9a": "matchCensorChar",
        "call196": "isWordChar",
        "number663": "censorWordCount",
        "number665": "packWordCount",
    }
    for current, standard in expected.items():
        assert mapped.get(current) == standard
