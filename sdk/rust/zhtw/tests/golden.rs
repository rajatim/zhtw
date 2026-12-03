//! Byte-for-byte parity with Python CLI, Java SDK, and TypeScript SDK.
//! Reads sdk/data/golden-test.json via include_str! (workspace-relative path).

use serde::Deserialize;
use std::collections::HashMap;
use zhtw::{AmbiguityMode, Converter, Source};

#[derive(Deserialize)]
struct GoldenFile {
    #[serde(default)]
    version: String,
    #[serde(default)]
    convert: Vec<ConvertCase>,
    #[serde(default)]
    check: Vec<CheckCase>,
    #[serde(default)]
    lookup: Vec<LookupCase>,
    #[serde(default)]
    explain: Vec<ExplainCase>,
}

#[derive(Deserialize)]
struct ExplainCase {
    input: String,
    sources: Vec<String>,
    expected_output: String,
    expected_events: Vec<serde_json::Value>,
    #[serde(default)]
    ambiguity_mode: Option<String>,
}

#[derive(Deserialize)]
struct JsonAdapterGolden {
    version: String,
    cases: Vec<JsonAdapterCase>,
    reject: Vec<JsonRejectCase>,
}

#[derive(Deserialize)]
struct JsonAdapterCase {
    id: String,
    input: String,
    sources: Vec<String>,
    expected: String,
    #[serde(default)]
    ambiguity_mode: Option<String>,
}

#[derive(Deserialize)]
struct JsonRejectCase {
    id: String,
    input: String,
    error_code: String,
}

#[derive(Deserialize)]
struct ConvertCase {
    #[serde(default)]
    id: Option<String>,
    input: String,
    sources: Vec<String>,
    expected: String,
    #[serde(default)]
    repeat_stable: bool,
    #[serde(default)]
    custom_dict: Option<HashMap<String, String>>,
    #[serde(default)]
    ambiguity_mode: Option<String>,
}

#[derive(Deserialize)]
struct CheckCase {
    input: String,
    sources: Vec<String>,
    expected_matches: Vec<ExpectedMatch>,
    #[serde(default)]
    ambiguity_mode: Option<String>,
}

#[derive(Debug, Deserialize)]
struct ExpectedMatch {
    start: usize,
    end: usize,
    source: String,
    target: String,
}

#[derive(Deserialize)]
struct LookupCase {
    input: String,
    sources: Vec<String>,
    expected_output: String,
    expected_changed: bool,
    expected_details: Vec<ExpectedDetail>,
    #[serde(default)]
    ambiguity_mode: Option<String>,
}

#[derive(Deserialize)]
struct ExpectedDetail {
    source: String,
    target: String,
    layer: String,
    position: usize,
}

const GOLDEN_JSON: &str = include_str!("../../../data/golden-test.json");
const CONFORMANCE_JSON: &str = include_str!("../../../data/conformance-v1.json");
const JSON_ADAPTER_JSON: &str = include_str!("../../../data/json-adapter-golden.json");

#[test]
fn approved_conformance() {
    let fixture: GoldenFile = serde_json::from_str(CONFORMANCE_JSON).unwrap();
    for case in &fixture.convert {
        let conv = build_converter(&case.sources, None, case.ambiguity_mode.as_deref());
        let id = case.id.as_deref().unwrap_or("unknown");
        let first = conv.convert(&case.input);
        assert_eq!(first, case.expected, "conformance case {id}");
        if case.repeat_stable {
            assert_eq!(
                conv.convert(&first),
                first,
                "conformance case {id} second pass"
            );
        }
    }
}

fn build_converter(
    sources: &[String],
    custom_dict: Option<&HashMap<String, String>>,
    ambiguity_mode: Option<&str>,
) -> Converter {
    let sources: Vec<Source> = sources
        .iter()
        .map(|s| s.parse().expect("known source"))
        .collect();
    let mut builder = Converter::builder().sources(sources);
    if let Some(dict) = custom_dict {
        builder = builder.custom_dict(dict.clone());
    }
    if let Some(mode) = ambiguity_mode {
        builder = builder.ambiguity_mode(match mode {
            "balanced" => AmbiguityMode::Balanced,
            _ => AmbiguityMode::Strict,
        });
    }
    builder.build().expect("builder should succeed")
}

#[test]
fn golden_version_matches_crate() {
    let golden: GoldenFile = serde_json::from_str(GOLDEN_JSON).unwrap();
    assert_eq!(
        golden.version,
        env!("CARGO_PKG_VERSION"),
        "golden-test.json version ({}) != Cargo.toml version ({}) — mono-versioning broken",
        golden.version,
        env!("CARGO_PKG_VERSION"),
    );
}

#[test]
fn convert_parity() {
    let golden: GoldenFile = serde_json::from_str(GOLDEN_JSON).unwrap();
    let mut failures = Vec::new();

    for (idx, case) in golden.convert.iter().enumerate() {
        let conv = build_converter(
            &case.sources,
            case.custom_dict.as_ref(),
            case.ambiguity_mode.as_deref(),
        );
        let actual = conv.convert(&case.input);
        if actual != case.expected {
            failures.push(format!(
                "[{}] input={:?}\n  expected={:?}\n  actual  ={:?}",
                idx, case.input, case.expected, actual
            ));
        }
    }

    assert!(
        failures.is_empty(),
        "convert parity failed ({} cases):\n{}",
        failures.len(),
        failures.join("\n")
    );
}

#[test]
fn check_parity() {
    let golden: GoldenFile = serde_json::from_str(GOLDEN_JSON).unwrap();
    let mut failures = Vec::new();

    for (idx, case) in golden.check.iter().enumerate() {
        let conv = build_converter(&case.sources, None, case.ambiguity_mode.as_deref());
        let actual = conv.check(&case.input);

        if actual.len() != case.expected_matches.len() {
            failures.push(format!(
                "[{}] input={:?}: match count mismatch (expected {}, got {})\n  expected={:?}\n  actual={:?}",
                idx, case.input, case.expected_matches.len(), actual.len(),
                case.expected_matches, actual
            ));
            continue;
        }
        for (j, (exp, act)) in case.expected_matches.iter().zip(actual.iter()).enumerate() {
            if exp.start != act.start
                || exp.end != act.end
                || exp.source != act.source
                || exp.target != act.target
            {
                failures.push(format!(
                    "[{}.{}] input={:?}: match mismatch\n  expected=({},{},{:?},{:?})\n  actual  =({},{},{:?},{:?})",
                    idx, j, case.input,
                    exp.start, exp.end, exp.source, exp.target,
                    act.start, act.end, act.source, act.target,
                ));
            }
        }
    }

    assert!(
        failures.is_empty(),
        "check parity failed ({} cases):\n{}",
        failures.len(),
        failures.join("\n")
    );
}

#[test]
fn lookup_parity() {
    let golden: GoldenFile = serde_json::from_str(GOLDEN_JSON).unwrap();
    let mut failures = Vec::new();

    for (idx, case) in golden.lookup.iter().enumerate() {
        let conv = build_converter(&case.sources, None, case.ambiguity_mode.as_deref());
        let actual = conv.lookup(&case.input);

        if actual.output != case.expected_output {
            failures.push(format!(
                "[{}] input={:?}: output mismatch (expected {:?}, got {:?})",
                idx, case.input, case.expected_output, actual.output
            ));
        }
        if actual.changed != case.expected_changed {
            failures.push(format!(
                "[{}] input={:?}: changed mismatch (expected {}, got {})",
                idx, case.input, case.expected_changed, actual.changed
            ));
        }
        if actual.details.len() != case.expected_details.len() {
            failures.push(format!(
                "[{}] input={:?}: detail count mismatch ({} vs {})",
                idx,
                case.input,
                case.expected_details.len(),
                actual.details.len()
            ));
            continue;
        }
        for (j, (exp, act)) in case
            .expected_details
            .iter()
            .zip(actual.details.iter())
            .enumerate()
        {
            let exp_layer = &exp.layer;
            let act_layer = match act.layer {
                zhtw::Layer::Term => "term",
                zhtw::Layer::Char => "char",
            };
            if exp.source != act.source
                || exp.target != act.target
                || exp_layer != act_layer
                || exp.position != act.position
            {
                failures.push(format!(
                    "[{}.{}] input={:?}: detail mismatch\n  expected=({:?},{:?},{},{})  actual=({:?},{:?},{},{})",
                    idx, j, case.input,
                    exp.source, exp.target, exp.layer, exp.position,
                    act.source, act.target, act_layer, act.position,
                ));
            }
        }
    }

    assert!(
        failures.is_empty(),
        "lookup parity failed ({} cases):\n{}",
        failures.len(),
        failures.join("\n")
    );
}

#[test]
fn explain_parity() {
    let golden: GoldenFile = serde_json::from_str(GOLDEN_JSON).unwrap();
    for case in golden.explain {
        let converter = build_converter(&case.sources, None, case.ambiguity_mode.as_deref());
        let actual = converter.explain(&case.input);
        assert_eq!(
            actual.output, case.expected_output,
            "input={:?}",
            case.input
        );
        assert_eq!(actual.output, converter.convert(&case.input));
        assert_eq!(
            serde_json::to_value(actual.events).unwrap(),
            serde_json::Value::Array(case.expected_events),
            "input={:?}",
            case.input
        );
    }
}

#[test]
fn json_adapter_parity() {
    let golden: JsonAdapterGolden = serde_json::from_str(JSON_ADAPTER_JSON).unwrap();
    assert_eq!(golden.version, env!("CARGO_PKG_VERSION"));
    for case in golden.cases {
        let converter = build_converter(&case.sources, None, case.ambiguity_mode.as_deref());
        assert_eq!(
            converter.convert_json(&case.input).unwrap(),
            case.expected,
            "case {}",
            case.id
        );
    }
    for case in golden.reject {
        let error = Converter::default_instance()
            .convert_json(&case.input)
            .expect_err("invalid JSON must fail");
        assert_eq!(
            error.json_code(),
            Some(case.error_code.as_str()),
            "case {}",
            case.id
        );
    }
}
