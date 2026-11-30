# 4.6 development plan

**Status** — First development milestone implemented and reviewed.

**Date** — 2026-11-30

**Baseline** — v4.5.0 (13030e8). Development started from main at 7c797bc.

**Delivery endpoint** — Tested development changes on main.

## Goal

Let a Python caller select explicitly supplied domain rules for one text conversion workload. Keep the 4.5.0 default output as the compatibility contract. Prepare dependencies for the next release alongside the first feature. See the [public roadmap](../reference/roadmap.en.md).

## First milestone

1. Start with the critical certifi alert. Keep dependency and feature changes in separate commits. Refresh affected Python lockfile entries within the supported Python range. Check the TypeScript test dependencies against their patched versions and the SDK's Node 20 support. Run each ecosystem's tests after its updates. Verify the counts again on main because code changes alone cannot close a registry alert.
2. Add an experimental Python text API for feedback before fixing its long-term interface. A caller prepares a reusable profile with `load_profile("it", rules_path=path, sources=["cn"])`, then calls its `convert(text)` or `explain(text)` method. Both accept the existing strict and balanced ambiguity modes. `load_profile("general")` selects the 4.5.0 behavior. Existing calls to `zhtw.convert` and `zhtw.explain` keep their existing signatures.
3. Use the existing schema-v2 custom rule file as the explicit source of profile rules. Validate the whole file, then select approved rules for the exact domain and selected locales. Existing built-in rules of every domain stay active. A selected profile rule wins an exact source collision with an ordinary built-in conversion. Preserve built-in identity entries and existing longest-match and overlap behavior. Reject two eligible profile rules with different targets for one source. A record declares one existing schema domain and one locale. The same sources select the base and profile rules, defaulting to CN then HK. Use the same matcher and rule IDs for conversion and explanation. An unknown domain, a missing required file, a legacy file, or a file supplied to the general profile is an error. A valid file with no matching approved rule leaves the base conversion in effect.
4. Document the preview in the English and Traditional Chinese rule references. Include a working example using a caller-supplied rule. Only the Python text API is in the first milestone.

## Acceptance and review

- Pin the expected conversion cases from the 4.5.0 tag by digest and compare them with both default and general-profile output. Cover CN, HK, strict and balanced behavior, empty input, and identity protection.
- Use synthetic custom rules to test two profiles in the same process, locale filtering, inactive review states, malformed files, and a rule that overrides an ordinary built-in entry. Check that the explanation reports the winning rule ID and produces the same output as conversion.
- Run pytest, lint the changed Python files, build the bilingual documents, and check the lockfile. For TypeScript changes, use the frozen lockfile, run unit tests, build the package, and exercise its published entry points.
- Review the plan before coding and the complete diff before integration. Record checks and open blockers at handoff.

## Plan review

The review resolved precedence, locale selection, and the release baseline. The preview reads local JSON with literal patterns and uses the existing schema validation. Each prepared object holds its own snapshot. Reopening the file builds a new snapshot. The default caches never hold profile rules. Keep a development tool that needs a newer interpreter separate from the supported Python 3.10 runtime.

## First milestone results

The Python preview passed all 21 frozen 4.5.0 conversion examples. The new tests cover conflicting targets, repeated IDs, file changes, locale selection and protected text. Both language references include the tested example. The release version remains 4.5.0 during development.

The Python and TypeScript lockfiles now contain patched versions of the dependencies flagged at the start of this milestone. Local Python and npm dependency audits reported zero known vulnerabilities in the tested environments. The Node 20 tests exercised both module formats and packed installation. Python 3.10 users can install the development hooks in a separate Python 3.11 tool environment.

## Later milestones and release

Use feedback from the Python preview to settle CLI and cross-SDK support. Start custom-rule authoring improvements with the validation errors found in the preview. Document supported SDKs and test identical inputs before claiming feature parity. A new structured adapter and a fresh accuracy benchmark each need their own evidence and scope.

Release readiness includes clearing blocking dependency alerts, checking every publishing credential and the Maven signing key, then building and verifying the same release candidate. The maintainer approves the exact candidate before publication. The version update belongs to that release step.

## Risks and rollback

A domain field on an existing rule is descriptive. Only a separate file explicitly selected by the caller can change profile output. Build each profile once from its inputs and keep its rules out of the default caches. Preserve existing locale selection, character conversion, identity guards, and rule ordering. Test dependency upgrades on the supported runtimes. If an upgrade requires a higher minimum runtime, record the constraint before changing compatibility.

The change affects the Python text API, tests, dependency files, and the paired reference pages. Revert the feature and dependency commits independently if either introduces a regression. Production publication and changes to the shared release service have separate approval steps.

## Follow-up from the first candidate build

The candidate reached the public documentation check with updated package versions and an older current-version page. Fix candidate preparation so it writes the selected version, release date, and tag link into both languages. Keep named historical highlights and the previous published version on development main. Verify both pages, a repeated run, and a damaged header before retrying the non-publishing build. Reverting this fix restores the earlier candidate preparation behavior.
