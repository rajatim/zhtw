// zhtw:disable - WASM test inputs intentionally use Simplified Chinese
use serde::Deserialize;
use std::collections::HashMap;
use wasm_bindgen_test::*;
wasm_bindgen_test_configure!(run_in_browser);

#[derive(Deserialize)]
struct Conformance {
    convert: Vec<Case>,
}

#[derive(Deserialize)]
struct Case {
    id: String,
    input: String,
    sources: Vec<String>,
    expected: String,
    #[serde(default)]
    repeat_stable: bool,
}

#[wasm_bindgen_test]
fn approved_conformance() {
    let json = js_sys::JSON::parse(include_str!("../../../data/conformance-v1.json")).unwrap();
    let fixture: Conformance = serde_wasm_bindgen::from_value(json).unwrap();
    let mut converters = HashMap::new();
    for case in &fixture.convert {
        let conv = converters.entry(&case.sources).or_insert_with(|| {
            let options = js_sys::Object::new();
            let sources = serde_wasm_bindgen::to_value(&case.sources).unwrap();
            js_sys::Reflect::set(&options, &"sources".into(), &sources).unwrap();
            zhtw_wasm::create_converter(Some(options.into())).unwrap()
        });
        let first = conv.convert(&case.input);
        assert_eq!(first, case.expected, "conformance case {}", case.id);
        if case.repeat_stable {
            assert_eq!(
                conv.convert(&first),
                first,
                "conformance case {} second pass",
                case.id
            );
        }
    }
}

#[wasm_bindgen_test]
fn convert_smoke() {
    let result = zhtw_wasm::convert("软件测试");
    assert_eq!(result, "軟體測試");
}

#[wasm_bindgen_test]
fn create_converter_default() {
    let conv = zhtw_wasm::create_converter(None).unwrap();
    let result = conv.convert("软件");
    assert_eq!(result, "軟體");
}

#[wasm_bindgen_test]
fn explain_and_json_smoke() {
    let json = zhtw_wasm::convert_json("{\"key\":\"软件\"}").unwrap();
    assert_eq!(json, "{\"key\":\"軟體\"}");
    assert!(zhtw_wasm::explain("软件").is_ok());
}
