from pathlib import Path


def test_rsc_159_gameshell_2_pairs():
    path = (
        Path(__file__).resolve().parents[1]
        / "tools"
        / "rs-deob"
        / "remap"
        / "rsc-159-GameShell-2.txt"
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
        "number994": "state",
        "number995": "drawCount",
        "number996": "insetY",
        "number997": "idleCycles",
        "call30d68b7e": "graphics",
    }
    for current, standard in expected.items():
        assert mapped.get(current) == standard
