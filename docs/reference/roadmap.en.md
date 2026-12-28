# Roadmap

This roadmap shows direction, not promised dates. Compatibility or scope changes will first be reviewed through issues, design documents, and tests.

## 4.5.0: complete

- JSON string-value adapter.
- Cross-SDK `explain` with stable rule events.
- Rule schema v2 and human review metadata.
- Stronger cross-SDK packaging, verification, and release evidence.
- Bilingual public product documentation and documentation gates.

## 4.6.0 released on November 30, 2026

The [experimental Python text profile](rule-schema-v2.en.md) is available on PyPI. Call `load_profile` to convert or explain text with approved rules from a local file. The `general` profile keeps the standard conversion behavior.

## 4.6.1 released on November 30, 2026

When two selected profile rules give different targets for the same source term, Python now reports the filename, the term, and each rule ID with its target. [4.6.1 release notes](https://github.com/rajatim/zhtw/releases/tag/v4.6.1)

## 4.7.0: phrase fixes and Node.js 22

This version fixes wrong conversions after the word 返回 (go back) and in eight phrases about documents. It also raises the minimum version for the TypeScript SDK to Node.js 22. The conversion API stays the same. [4.7.0 highlights](../releases/current.en.md)

## Next steps for 4.x

- Use reports from people working with real dictionaries to guide improvements to authoring and migration. Those reports will help decide whether to add profile support to `zhtw explain` or another SDK.
- Prepare independent data and review criteria for the next benchmark.

## Later 4.x releases and 5.0.0: conditional direction

- Expand profiles, context, or structured adapters only after their public contracts are mature.
- Move to 5.0.0 only when an incompatible change is truly needed. A schedule alone does not justify a major version.

Blind-v3 has not run, and it is not a 4.5.0 release condition. A new accuracy claim must freeze its version, data, and scoring method before results are published.

Open a [GitHub Issue](https://github.com/rajatim/zhtw/issues) for proposals. See [Contributing](../guides/contributing.md) for conversion reports.
