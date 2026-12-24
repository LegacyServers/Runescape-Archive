"""rs3-910 ServerKeyProperties member remap pairs."""

from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
REMAP = ROOT / "tools" / "rs-deob" / "remap" / "rs3-910-serverkeyproperties-1.txt"

PAIRS = (
    "doServerKeyProperties() -> isPauseButton",
    "doServerKeyProperties(int) -> isOpTransmitted",
    "doServerKeyProperties2() -> getTargetMask",
    "doServerKeyProperties3(int) -> unpackTargetMask",
    "doServerKeyProperties22() -> getAncestorDepth",
    "doServerKeyProperties222() -> isDragTarget",
    "doServerKeyProperties2222b() -> isUseTarget",
    "doServerKeyProperties2222() -> isMoveable",
)


@pytest.mark.parametrize("pair", PAIRS)
def test_rs3_910_serverkeyproperties_1(pair: str) -> None:
    lines = {line.strip() for line in REMAP.read_text(encoding="utf-8").splitlines() if line.strip()}
    assert pair in lines
