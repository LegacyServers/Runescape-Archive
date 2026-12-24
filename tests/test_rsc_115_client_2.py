"""rsc-115 Client social and login members use the earliest standard names."""

from pathlib import Path

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rsc-115-client-2.txt"
)

_PAIRS = (
    "number640 -> clientRevision",
    "number641 -> packetTimeout",
    "number649 -> reconnectTries",
    "number651 -> friendCount",
    "number654 -> ignoreCount",
    "number656 -> chatMessagesMode",
    "number657 -> privateMessagesMode",
    "number658 -> tradeRequestsMode",
    "number659 -> duelRequestsMode",
    "number663 -> loginCooldown",
    "call25f5d914 -> login",
    "calleade55a5 -> closeConnection",
    "call8b62359f -> drawStatusBox",
    "call9e187c8f -> registerAccount",
    "callb6b49066 -> processPackets",
    "call7e894e6a -> handleSocialPacket",
    "callf5fedc2e -> sortFriends",
    "call9bc8e4cb -> sendPasswordChange",
    "callcab44984 -> sendPrivacySettings",
    "calld0f9f609 -> addIgnore",
    "callabc0a5c9 -> removeIgnore",
    "callff5c2039 -> addFriend",
    "call5664398d -> removeFriend",
    "call501d167b -> sendPrivateMessage",
    "call8d16abda -> sendChat",
)


def test_rsc_115_client_2_pairs() -> None:
    lines = set()
    for raw in _REMAP.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if line:
            lines.add(line)
    missing = [pair for pair in _PAIRS if pair not in lines]
    assert missing == []
