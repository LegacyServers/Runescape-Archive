"""rs3-910 Algorithms quicksort member remap pairs."""

from pathlib import Path

import pytest

_REMAP = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "rs-deob"
    / "remap"
    / "rs3-910-algorithms-1.txt"
)

_PAIRS = (
    "doAlgorithms(String[], int[]) -> quicksortStrings",
    "doAlgorithms(String[], int[], int, int) -> quicksortStringsRange",
    "doAlgorithms2(int[], int[], int, int) -> quicksortInts",
    "doAlgorithms3(long[], int[], int, int) -> quicksortLongs",
    "doAlgorithms4(float[], int[], int, int) -> quicksortFloatKeys",
    "doAlgorithms(int[], float[], float[]) -> quicksortIntFloats",
    "doAlgorithms(int[], float[], float[], int, int) -> quicksortIntFloatsRange",
    "doAlgorithms5(int[], Object[], int, int) -> quicksortObjects",
    "doAlgorithms(long[], Object[]) -> quicksortLongObjects",
    "doAlgorithms6(long[], Object[], int, int) -> quicksortLongObjectsRange",
)


@pytest.mark.parametrize("pair", _PAIRS)
def test_rs3_910_algorithms_1(pair: str) -> None:
    lines = {
        line.strip()
        for line in _REMAP.read_text(encoding="utf-8").splitlines()
        if line.strip()
    }
    assert pair in lines
