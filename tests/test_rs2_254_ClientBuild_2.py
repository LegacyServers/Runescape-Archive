"""rs2-254 ClientBuild flow-constant remap pairs."""

from pathlib import Path

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs2-254-ClientBuild-2.txt"
)

_PAIRS = (
    ("valueClientBuild3", "_flowObfuscator1"),
    ("valueClientBuild4", "_flowObfuscator2"),
    ("valueClientBuild5", "_flowObfuscator3"),
    ("valueClientBuild6", "_flowObfuscator4"),
    ("valueClientBuild7", "_flowObfuscator5"),
)


def test_rs2_254_clientbuild_2_remap_pairs():
    found = {}
    for raw in _REMAP.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line or "=" not in line:
            continue
        left, right = line.split("=", 1)
        current = left.strip().rsplit(".", 1)[-1]
        standard = right.split(",", 1)[0].strip()
        if current and standard:
            found[current] = standard
    missing = [
        f"{current}={standard}"
        for current, standard in _PAIRS
        if found.get(current) != standard
    ]
    assert not missing, "absent remap pairs: " + ", ".join(missing)
