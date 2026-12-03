"""Independent cross-SDK cases that export must never rewrite."""

import json
from pathlib import Path

import pytest

from zhtw.converter import convert

ROOT = Path(__file__).resolve().parents[1]
CONFORMANCE = json.loads((ROOT / "sdk/data/conformance-v1.json").read_text("utf-8"))


def test_conformance_schema():
    assert CONFORMANCE["schema_version"] == 1
    for case in CONFORMANCE["convert"]:
        assert isinstance(case.get("repeat_stable", False), bool), case["id"]


def test_shared_regressions_keep_approved_text_and_repeat_check():
    regression = json.loads((ROOT / "benchmarks/accuracy/regression-v1.json").read_text("utf-8"))
    approved = {row["id"]: row for row in regression["cases"]}
    shared = [case for case in CONFORMANCE["convert"] if case["id"] in approved]
    assert shared
    for case in shared:
        case_id = case["id"]
        assert case["input"] == approved[case_id]["input"], case_id
        assert case["expected"] == approved[case_id]["expected"], case_id
        assert case.get("repeat_stable") is True, case_id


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
