"""rs2-695 LIIIYUf current-to-standard remap pairs."""

from pathlib import Path

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs2-695-LIIIYUf-4.txt"
)

_PAIRS = (
    ("valueLIIIYUf119", "CHATCOL2"),
    ("valueLIIIYUf120", "blaugr"),
    ("valueLIIIYUf121", "violeta"),
    ("valueLIIIYUf122", "CHATCOL5"),
    ("valueLIIIYUf126", "brillante1"),
    ("valueLIIIYUf127", "brillante2"),
    ("valueLIIIYUf128", "brillante3"),
    ("valueLIIIYUf129", "ondulation"),
    ("valueLIIIYUf2", "traceTokenTable"),
    ("valueLIIIYUf134", "seqTypeCache"),
    ("valueLIIIYUf135", "clientParameterNode"),
    ("opLIIIYUf5", "alwaysReturnFalse"),
    ("opLIIIYUf6", "generateMipmaps"),
    ("opLIIIYUf7", "packLanguageLines"),
    ("opLIIIYUf8", "readLanguageLine"),
    ("opLIIIYUf9", "applyFogRange"),
    ("opLIIIYUf10", "runScriptOpcode"),
    ("opLIIIYUf11", "xorShortChars"),
    ("opLIIIYUf12", "readStoredInt"),
    ("opLIIIYUf13", "decodeTraceToken"),
    ("opLIIIYUf14", "attachRenderbuffer"),
    ("opLIIIYUf15", "getCachedSeqType"),
    ("opLIIIYUf16", "allocateByteBuffer"),
)


def test_rs2_695_LIIIYUf_4_remap_pairs():
    found = {}
    for raw in _REMAP.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if "=" not in line:
            continue
        left, right = line.split("=", 1)
        found[left.strip().rsplit(".", 1)[-1]] = right.strip()
    missing = [
        f"{current} -> {standard}"
        for current, standard in _PAIRS
        if found.get(current) != standard
    ]
    assert not missing, "absent remap pairs: " + ", ".join(missing)
