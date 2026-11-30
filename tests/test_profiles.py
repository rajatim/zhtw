"""Check the experimental profiles against the released text behavior."""

import hashlib
import json
import re
from pathlib import Path

import pytest

from zhtw import convert, explain, load_profile
from zhtw.rules import RuleCatalogError

ROOT = Path(__file__).resolve().parents[1]
SOFTWARE = "\u8f6f\u4ef6"
TAIWAN_SOFTWARE = "\u8edf\u9ad4"


def rule(id, source=SOFTWARE, target="project term", **fields):
    return {
        "id": id,
        "source_locale": "cn",
        "source": source,
        "target": target,
        "rule_class": "custom",
        "domain": "it",
        "trust_level": "custom",
        "priority": 0,
        "context": [],
        "evidence_source": "test fixture",
        "review_status": "approved",
        **fields,
    }


def write_rules(path, records):
    path.write_text(json.dumps({"schema_version": 2, "rules": records}), encoding="utf-8")
    return path


def test_general_profile_matches_release():
    path = ROOT / "tests/data/compatibility/v4.5.0-profile-convert.json"
    golden = json.loads(path.read_text(encoding="utf-8"))
    # Canonical JSON of the conversion cases in the immutable v4.5.0 tag.
    payload = json.dumps(golden, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    assert hashlib.sha256(payload.encode()).hexdigest() == (
        "a29e088a9222ac9e2373d2b46342d5752969b980b787816ab650752eb9a70f11"
    )
    profiles = {}
    for case in golden:
        sources = case["sources"]
        key = tuple(sources)
        if key not in profiles:
            profiles[key] = load_profile("general", sources=sources)
        profile = profiles[key]
        text, mode = case["input"], case.get("ambiguity_mode", "strict")
        assert profile.convert(text, mode) == convert(text, sources, mode) == case["expected"]
        result = profile.explain(text, mode)
        assert result == explain(text, sources, mode)
        assert result.output == case["expected"]
    general = load_profile()
    assert general.convert(SOFTWARE) == convert(SOFTWARE)
    assert general.convert("") == general.explain("").output == ""


def test_profiles_keep_rules_and_files_isolated(tmp_path):
    path = write_rules(
        tmp_path / "rules.json",
        [
            rule("org:it"),
            rule("org:ui", target="UI term", domain="ui"),
            rule("org:hk", source="HK marker", source_locale="hk"),
            rule("org:pending", source="pending", review_status="pending"),
            rule("org:rejected", source="rejected", review_status="rejected"),
        ],
    )
    it = load_profile("it", rules_path=path, sources=["cn"])
    ui = load_profile("ui", rules_path=path)
    assert it.convert(SOFTWARE) == "project term"
    result = it.explain(SOFTWARE)
    assert result.output == it.convert(SOFTWARE)
    assert [event.rule_id for event in result.events if event.outcome == "applied"] == ["org:it"]
    assert it.convert("HK marker pending rejected") == "HK marker pending rejected"
    assert ui.convert(SOFTWARE) == "UI term"
    assert load_profile("medical", rules_path=path).convert(SOFTWARE) == TAIWAN_SOFTWARE
    write_rules(path, [rule("org:it", target="new target")])
    assert load_profile("it", rules_path=path).convert(SOFTWARE) == "new target"
    assert it.convert(SOFTWARE) == "project term"
    assert convert(SOFTWARE) == TAIWAN_SOFTWARE


def test_selection_preserves_identity_guards_and_longest_match(tmp_path):
    guard, injected = "一哄", "皇后"
    path = write_rules(
        tmp_path / "rules.json",
        [
            rule("org:guard", source=guard),
            rule("org:protect", source=injected),
            rule("org:short", source="alpha", target="short"),
            rule("org:long", source="alphabet", target="long"),
        ],
    )
    profile = load_profile("it", rules_path=path)
    text = f"{guard} {injected} alphabet"
    assert profile.convert(text, "balanced") == profile.explain(text, "balanced").output
    assert profile.convert(text) == f"{guard} {injected} long"


def test_profile_file_validation(tmp_path):
    path = tmp_path / "rules.json"
    with pytest.raises(FileNotFoundError):
        load_profile("it", rules_path=path)
    path.write_text('{"terms": {}}', encoding="utf-8")
    with pytest.raises(RuleCatalogError, match="schema-v2"):
        load_profile("it", rules_path=path)
    write_rules(path, [rule("org:one"), rule("org:bad", domain="unknown", source_locale="hk")])
    with pytest.raises(RuleCatalogError, match="domain"):
        load_profile("it", rules_path=path, sources=["cn"])


@pytest.mark.parametrize("reverse", [False, True])
def test_conflict_identifies_file_source_and_both_rules(tmp_path, reverse):
    rows = [rule("org:one", target="first"), rule("org:two", target="second")]
    path = write_rules(tmp_path / "team-it.json", rows[::-1] if reverse else rows)
    with pytest.raises(RuleCatalogError) as exc:
        load_profile("it", rules_path=str(path))
    message = str(exc.value)
    assert repr(path.name) in message and str(tmp_path) not in message
    assert repr(SOFTWARE) in message
    assert "'org:one' -> 'first'" in message and "'org:two' -> 'second'" in message


def test_selected_rules_with_the_same_target_are_accepted(tmp_path):
    path = write_rules(tmp_path / "team-it.json", [rule("org:one"), rule("org:two")])
    profile = load_profile("it", rules_path=path)
    result = profile.explain(SOFTWARE)
    assert profile.convert(SOFTWARE) == result.output == "project term"
    assert [e.rule_id for e in result.events if e.outcome == "applied"] == ["org:two"]


@pytest.mark.parametrize(
    ("domain", "options"),
    [
        ("unknown", {}),
        ("it", {}),
        ("general", {"rules_path": "unused"}),
        ("general", {"sources": []}),
        ("general", {"sources": ["unknown"]}),
    ],
)
def test_profile_rejects_invalid_selection(domain, options):
    with pytest.raises(ValueError):
        load_profile(domain, **options)


@pytest.mark.parametrize("suffix", ["", ".en"])
def test_documented_profile_example(tmp_path, suffix):
    page = (ROOT / f"docs/reference/rule-schema-v2{suffix}.md").read_text(encoding="utf-8")
    data = json.loads(re.search(r"```json\n(.*?)\n```", page, re.DOTALL)[1])
    profile = load_profile(
        "it", rules_path=write_rules(tmp_path / "rules.json", data["rules"]), sources=["cn"]
    )
    assert profile.convert(SOFTWARE) == TAIWAN_SOFTWARE
    applied = next(e for e in profile.explain(SOFTWARE).events if e.outcome == "applied")
    assert applied.rule_id == "team:cn:custom:software"


@pytest.mark.parametrize("reverse", [True, False])
def test_duplicate_profile_ids_fail_before_filtering(tmp_path, reverse):
    rows = [rule("org:one"), rule("org:one", domain="ui", review_status="pending")]
    path = write_rules(tmp_path / "rules.json", rows[::-1] if reverse else rows)
    with pytest.raises(RuleCatalogError, match="duplicate rule ID"):
        load_profile("it", rules_path=path)


def test_locales_with_shared_targets_and_invalid_mode(tmp_path):
    path = write_rules(
        tmp_path / "rules.json",
        [rule("org:hk", source="HK marker", target=TAIWAN_SOFTWARE, source_locale="hk")],
    )
    profile = load_profile("it", rules_path=path, sources=["hk"])
    assert profile.convert("HK marker", "balanced") == TAIWAN_SOFTWARE
    assert profile.explain("HK marker").events[0].rule_id == "org:hk"
    traditional = "\u8edf\u4ef6"
    assert "org:hk" not in {e.rule_id for e in profile.explain(traditional).events}
    for method in (profile.convert, profile.explain):
        with pytest.raises(ValueError, match="ambiguity_mode"):
            method("", "unknown")


def test_profile_id_cannot_shadow_a_protection_rule(tmp_path):
    guard = "皇后"
    builtin_id = next(
        e.rule_id for e in explain(guard).events if e.outcome == "protected" and e.source == guard
    )
    path = write_rules(tmp_path / "rules.json", [rule(builtin_id)])
    with pytest.raises(RuleCatalogError, match="collides"):
        load_profile("it", rules_path=path)
