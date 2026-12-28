# Current version

Current version: **4.6.1** (2026-11-30). [Release notes](https://github.com/rajatim/zhtw/releases/tag/v4.6.1)

## 4.7.0 highlights

<!-- zhtw:disable -->
- The word 返回 (go back) is no longer mixed up with the word after it. Simplified Chinese `返回文件夹` now becomes 返回資料夾 in one pass.
- Eight Simplified Chinese phrases with `文档` (document) are fixed. For example, `请参阅配置文档` becomes 請參閱設定文件, `保存文档后关闭窗口` becomes 儲存文件後關閉視窗, and `长期保存文档原件` becomes 長期保存文件原件. Converting them again gives the same result. Other wording keeps the existing rules.
- The TypeScript SDK (`zhtw-js`) needs Node.js 22 or later. Node.js 20 reached end of life in April 2026. The other SDK requirements and the conversion API are unchanged.
<!-- zhtw:enable -->

## 4.6.1 highlights

Python's `load_profile` has supported custom rule files since 4.6.0. If two selected rules give different targets for the same source term, 4.6.1 reports the filename, the source term, and each rule ID with its target. [Custom rule example](../reference/rule-schema-v2.en.md)

## 4.5.0 highlights

- Added an explicitly enabled JSON string-value adapter that preserves object keys, structure, and unchanged content.
- Added the `explain` CLI and cross-SDK APIs with stable rule IDs, spans, layers, outcomes, and reason codes.
- Added rule schema v2 metadata, stable IDs, and a human review lifecycle.
- Extended Unicode 17.0 Han validation and safe mixed Chinese, English, and number term imports.
- Strengthened Jenkins-only candidates, verification, supply-chain audits, package smoke tests, and interrupted-release recovery.

See the [4.5.0 CHANGELOG](https://github.com/rajatim/zhtw/blob/main/CHANGELOG.md#450---2026-08-30) for all fixes and security updates.

## Compatibility

- Python: 3.10 to 3.13.
- Java: 11 or later; candidates are tested on 11, 17, and 21.
- Node.js: 22 or later; candidates are tested on 22 and 24.
- Rust: minimum supported toolchain 1.80.1, plus stable.
- .NET: `netstandard2.0` and `net8.0`.
- See each package README for Go and Browser WASM requirements.

All SDKs use one version. Do not mix runtime and shared-data versions during an upgrade.

## Public release evidence

Public registries, the GitHub tag, release notes, and checksums must point to the same candidate content. Registry versions are never reused or overwritten. A content fix requires a new patch version.

Internal Jenkins receipts and credential operations are not part of the public API. Users can verify releases through [GitHub Releases](https://github.com/rajatim/zhtw/releases) and each package registry.
