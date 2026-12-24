"""rsc-115 Client hooks use the earliest standard names."""

from pathlib import Path

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rsc-115-client-3.txt"
)

_PAIRS = (
    "callce3f88fa -> sendCommand",
    "call486 -> showLoginMessage",
    "call207 -> onAdminLogin",
    "call2975af -> onLoginSuccess",
    "callea3e37 -> clearSession",
    "call494 -> canReadPackets",
)


def test_rsc_115_client_3_pairs() -> None:
    lines = set()
    for raw in _REMAP.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if line:
            lines.add(line)
    missing = [pair for pair in _PAIRS if pair not in lines]
    assert missing == []
