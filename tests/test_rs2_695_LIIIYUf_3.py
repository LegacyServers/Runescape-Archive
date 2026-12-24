"""rs2-695 LIIIYUf current-to-standard remap pairs."""

from pathlib import Path

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs2-695-LIIIYUf-3.txt"
)

_PAIRS = (
    ("valueLIIIYUf71", "developerConsoleIntro"),
    ("valueLIIIYUf74", "MINIMENU_CANCEL"),
    ("valueLIIIYUf75", "membersObject"),
    ("valueLIIIYUf76", "descartar"),
    ("valueLIIIYUf77", "descartar2"),
    ("valueLIIIYUf78", "TAKE"),
    ("valueLIIIYUf80", "MINIMENU_CONTINUE"),
    ("valueLIIIYUf86", "checkingForUpdates"),
    ("valueLIIIYUf87", "fetchingUpdates"),
    ("valueLIIIYUf89", "friendHasLoggedIn"),
    ("valueLIIIYUf90", "friendHasLoggedOut"),
    ("valueLIIIYUf91", "unableToFindPlayer"),
    ("valueLIIIYUf92", "untersuchen"),
    ("valueLIIIYUf93", "angreifen"),
    ("valueLIIIYUf98", "LEVEL"),
    ("valueLIIIYUf102", "MINISEPERATOR"),
    ("valueLIIIYUf103", "MILLION"),
    ("valueLIIIYUf104", "MILLION_SHORT"),
    ("valueLIIIYUf105", "THOUSAND"),
    ("valueLIIIYUf106", "THOUSAND_SHORT"),
    ("valueLIIIYUf107", "SELF"),
    ("valueLIIIYUf113", "veuillezCommencerParSupprimer"),
    ("valueLIIIYUf115", "veuillezCommencerParSupprimer2"),
    ("valueLIIIYUf117", "amarillo"),
    ("valueLIIIYUf118", "vermelho"),
)


def test_rs2_695_LIIIYUf_3_remap_pairs():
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
