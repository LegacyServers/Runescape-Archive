from pathlib import Path


REMAP = Path(__file__).resolve().parents[1] / "tools" / "rs-deob" / "remap" / "rs2-254-Envelope-1.txt"
PAIRS = (
    ("valueEnvelope1", "_flowObfuscator1"),
    ("valueEnvelope2", "_flowObfuscator2"),
)


def test_rs2_254_envelope_pairs():
    found = {}
    for raw in REMAP.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line or "=" not in line:
            continue
        left, right = line.split("=", 1)
        found[left.strip().rsplit(".", 1)[-1]] = right.strip()
    missing = ["%s=%s" % (current, standard) for current, standard in PAIRS if found.get(current) != standard]
    assert not missing, "absent pairs: %s" % ", ".join(missing)
