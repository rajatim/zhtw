"""Independent cross-SDK cases that export must never rewrite."""

import json
from pathlib import Path

import pytest

from zhtw.converter import convert

CONFORMANCE = json.loads(
    (Path(__file__).parents[1] / "sdk" / "data" / "conformance-v1.json").read_text("utf-8")
)


def test_conformance_schema():
    assert CONFORMANCE["schema_version"] == 1
    for case in CONFORMANCE["convert"]:
        assert isinstance(case.get("repeat_stable", False), bool), case["id"]


@pytest.mark.parametrize("case", CONFORMANCE["convert"], ids=lambda case: case["id"])
def test_approved_sdk_conformance(case):
    first = convert(case["input"], sources=case["sources"])
    assert first == case["expected"]
    if case.get("repeat_stable", False):
        assert convert(first, sources=case["sources"]) == first, f"{case['id']} second pass"


@pytest.mark.parametrize("mode", ["strict", "balanced"])
@pytest.mark.parametrize("sources", [["cn"], ["cn", "hk"], ["hk"]])
@pytest.mark.parametrize(
    "case",
    [case for case in CONFORMANCE["convert"] if case["id"].startswith("document-context/")],
    ids=lambda case: case["id"],
)
def test_document_context_survives_another_pass(case, sources, mode):
    expected = case["expected"] if "cn" in sources else case["input"]
    first = convert(case["input"], sources=sources, ambiguity_mode=mode)
    assert first == expected
    assert convert(first, sources=sources, ambiguity_mode=mode) == first
