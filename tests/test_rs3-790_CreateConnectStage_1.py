"""rs3-790 CreateConnectStage types map to the earliest archived names."""

from pathlib import Path

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs3-790-CreateConnectStage-1.txt"
)

_PAIRS = (
    ("DataBlock2168", "CreateConnectStage"),
    ("CreateConnectStage", "FileChooser"),
)


def test_rs3_790_createconnectstage_1_pairs() -> None:
    lines = {
        line.strip()
        for line in _REMAP.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    }
    missing = [
        f"{current} -> {standard}"
        for current, standard in _PAIRS
        if f"{current} -> {standard}" not in lines
    ]
    assert missing == []
