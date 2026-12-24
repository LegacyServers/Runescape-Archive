"""rs3-790 anc class remap to ProxyAuthenticationRequiredException."""

from pathlib import Path

PAIRS = ("anc -> ProxyAuthenticationRequiredException",)


def test_rs3_790_proxy_authentication_required_exception_1() -> None:
    path = (
        Path(__file__).resolve().parents[1]
        / "tools/rs-deob/remap/rs3-790-ProxyAuthenticationRequiredException-1.txt"
    )
    lines = [
        line.split("#", 1)[0].strip()
        for line in path.read_text(encoding="utf-8").splitlines()
    ]
    missing = [pair for pair in PAIRS if pair not in lines]
    assert not missing, "absent remap pairs: " + ", ".join(missing)
