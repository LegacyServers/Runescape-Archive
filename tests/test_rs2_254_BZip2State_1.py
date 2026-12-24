"""rs2-254 BZip2State current-to-standard remap pairs."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REMAP = ROOT / "tools" / "rs-deob" / "remap" / "rs2-254-BZip2State-1.txt"

PAIRS = {
    "valueBZip2State1": "MTFA_SIZE",
    "valueBZip2State2": "MTFL_SIZE",
    "valueBZip2State3": "BZ_MAX_ALPHA_SIZE",
    "valueBZip2State4": "BZ_MAX_CODE_LEN",
    "valueBZip2State5": "BZ_RUNB",
    "valueBZip2State6": "BZ_N_GROUPS",
    "valueBZip2State7": "BZ_G_SIZE",
    "valueBZip2State8": "BZ_N_ITERS",
    "valueBZip2State9": "BZ_MAX_SELECTORS",
}


def test_rs2_254_BZip2State_1():
    found = {}
    for raw in REMAP.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line or "=" not in line:
            continue
        left, right = line.split("=", 1)
        current = left.strip().split(".")[-1]
        standard = right.strip().split(",")[-1].strip()
        if current in PAIRS:
            found[current] = standard
    missing = [
        f"{current}={standard}"
        for current, standard in PAIRS.items()
        if found.get(current) != standard
    ]
    assert not missing, "absent remap pairs: " + ", ".join(missing)
