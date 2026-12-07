<!-- zhtw:disable -->
# Blind-v3 Fresh Accuracy Benchmark Plan

Date: 2026-08-01

Status: `ready_for_private_collection`

Tracking issue: [#53](https://github.com/rajatim/zhtw/issues/53)

## 1. Goal

Blind-v3 will provide fresh evidence for a future zhtw release after 4.4.3. It
must measure generalization on inputs that were not used to build, review, or tune
the converter.

Blind-v2 remains a published monitoring set. Its 5,896-case candidate pool, 1,960
frozen inputs, expected values, misses, and post-result review artifacts must not
be reused in Blind-v3.

## 2. Private-by-default storage

All pre-run Blind-v3 material stays under `benchmarks/accuracy/private/`:

```text
benchmarks/accuracy/private/blind-v3/
  candidate-pool.json
  inputs.json
  expected.json
  annotation-ledger.jsonl
  evaluation-ledger.jsonl
  detailed-output/
```

The repository may publish schemas, process documentation, source manifests,
license records, preregistration hashes, and aggregate final reports. It must not
publish candidate text, frozen input text, expected values, acceptable variants,
case IDs linked to results, converter output, or detailed misses before the formal
one-shot run is complete.

Repository ignore rules and tests reject accidental top-level Blind-v3 artifacts.
Before every push, `scripts/audit_benchmark_publication.py` remains mandatory.

## 3. Source collection

Build at least `max(3 × N, 1,800)` new input candidates. Every source must be one
of the following:

- new public-domain text collected after the Blind-v2 freeze;
- newly pinned permissive-license corpora that Blind-v2 did not use;
- newly created project-original text written without converter output;
- private, permissioned user text with a recorded right to use and publish only
  aggregate results.

Do not select text because zhtw, OpenCC, zhconv, or an LLM converts it well or
badly. Do not use search queries based on known Blind-v2 misses. Record source
class, license, citation, retrieval date, immutable revision, and content hash.

Use the Blind-v2 domain and risk quotas as the starting distribution. Recalculate
the formal sample size with paired power analysis before freezing. Exact and
near-duplicate checks must cover Blind-v1, Blind-v2, all public regression cases,
all public benchmark inputs, dictionary source and target phrases, and the new
candidate pool itself.

## 4. Annotation and review

For each frozen case:

1. Codex prepares the first expected-value proposal, acceptable variants, risk,
   and reason without seeing converter output.
2. Agy performs an independent review with only the input and annotation rules.
3. Codex compares both reviews and lists disagreements, high-risk cases, and low
   confidence cases.
4. The maintainer reviews the complete packet and makes the final human decision.
5. Metadata records `single_human_with_ai_advisory`; AI output is never ground
   truth.

Review packets and expected values remain private. Public artifacts contain only
coverage totals, hashes, reviewer roles, and approval dates.

## 5. Freeze and one-shot run

Before evaluation, commit a public preregistration containing:

- source manifest hashes and license summary;
- frozen input and expected hashes;
- selected zhtw commit and version;
- locked competitor versions and container digest;
- normalization and accepted-output rules;
- primary endpoint, risk metrics, idempotency metric, ranking policy, and power
  result;
- random seed and deterministic replacement policy.

Run the formal comparison once on a controlled local or self-hosted machine. Do
not upload private artifacts or detailed logs. Only aggregate results may be read
first. Any interrupted rerun must use identical hashes and be written to the
private evaluation ledger.

After the first score is visible, Blind-v3 is no longer fresh for a converter
changed in response to that score. Such changes require Blind-v4 for a new fresh
claim.

## 6. Required outputs

- private candidate pool, frozen inputs, expected values, annotation ledger, and
  evaluation ledger;
- public source and license manifest;
- public preregistration with immutable hashes;
- aggregate market report with confidence intervals and paired tests;
- current-version idempotency result;
- publication audit result;
- optional independent reproduction package that contains no private data.

## 7. Completion gates

- [ ] New candidate pool reaches the required size and source quotas.
- [ ] No Blind-v1, Blind-v2, public benchmark, regression, or dictionary leakage.
- [ ] Every case has a maintainer decision after Codex and independent Agy advice.
- [ ] Power analysis fixes the final N before sampling.
- [ ] Inputs, expected values, competitor locks, code, and protocol are frozen.
- [ ] The one-shot ledger proves no post-score tuning occurred.
- [ ] Aggregate report passes publication and license audits.
- [ ] README claims name the evaluated zhtw version and Blind-v3 result.

## 8. Execution order

1. Create schemas and private directory templates outside git.
2. Collect and license-check new sources.
3. Normalize, classify, and deduplicate the candidate pool.
4. Run power analysis and freeze the deterministic sample.
5. Complete Codex, Agy, and maintainer annotation.
6. Commit preregistration hashes.
7. Run the one-shot comparison.
8. Publish the aggregate report and update product claims.

Blind-v3 work must not start by copying the public Blind-v2 candidate pool.

## First source pilot, 2026-12-05

The first private collection batch contains 24 candidate sentences from the Simplified Chinese Apache ECharts Handbook. The handbook covers technical documentation. Other domains still need separate sources. These sentences have not been annotated, frozen for evaluation, or scored.

| Source record | Value |
| --- | --- |
| Source and attribution | [Apache ECharts Handbook contributors, The Apache Software Foundation](https://github.com/apache/echarts-handbook/tree/27e5d82c72bfe0ee5ec6e1cb9c3cee8971f9da50) |
| Source class and license | Permissive license, [Apache License 2.0](https://github.com/apache/echarts-handbook/blob/27e5d82c72bfe0ee5ec6e1cb9c3cee8971f9da50/LICENSE) |
| Revision and retrieval date | `27e5d82c72bfe0ee5ec6e1cb9c3cee8971f9da50`, retrieved 2026-12-05 |
| Preparation | Selected complete prose sentences and normalized Unicode and whitespace. The private source record retains the original files, license and checksums. |
| SHA-256 of the private source record | `315657f9dc5c2d6a3c9ddf36dea0db73b74c4d243abc9330fac1b283bb5aabb9` |
| SHA-256 of the private input batch | `22c0f90a18152871d7a2c618455fec253dd7d1fc505fc6caa96f025cfbf5cd1b` |

The source does not appear in the recorded Blind-v1 or Blind-v2 sources. We checked the 24 sentences against each other, 1,008 Blind-v1 inputs, all 5,896 Blind-v2 candidates and its 1,960 frozen inputs, 1,251 public regression cases, 66 public benchmark datasets, the pinned public corpus, shared SDK fixtures and the dictionary's source and target text. No exact or near duplicates met the existing check's threshold of 0.85 Jaccard similarity on sets of five consecutive characters. Repeating collection from the same source bytes reproduced the batch checksum. Collection and duplicate checks used no converter output for the new sentences.

## Home cooking source pilot, 2026-12-05

The second batch adds 24 Simplified Chinese cooking instructions from 24 different recipes in HowToCook’s vegetable dish category. Together with the 24 ECharts documentation sentences, the private pool now holds 48 candidates. Recipe instructions cover one kind of everyday writing. Casual conversation still needs its own source.

| Source record | Value |
| --- | --- |
| Source and attribution | [HowToCook contributors](https://github.com/Anduin2017/HowToCook/tree/58c1b9af7900a9489c340bca39ef94a9a62314b1) |
| Source class and license | Public-domain dedication under [the Unlicense](https://github.com/Anduin2017/HowToCook/blob/58c1b9af7900a9489c340bca39ef94a9a62314b1/LICENSE) |
| Revision and retrieval date | `58c1b9af7900a9489c340bca39ef94a9a62314b1`, retrieved 2026-12-05 |
| Preparation | Selected cooking steps from recipe method sections, removed list markers and normalized Unicode and whitespace. Excluded four recipe pages during the source and credit check. |
| SHA-256 of the private source record | `eb7d597e549a0b9945386a11176b6348ec338c8723bee1bbaddf7706acfaf950` |
| SHA-256 of the second batch | `10a4565e8b0fbfcd22e842a8118d5fa29038d7e702f5d9c83ec911c6070641ed` |
| SHA-256 of the combined pool | `30b491d48cfb81078c40d3f1f9840244365892ace68f2dbc8d62aeffaaa31df0` |

HowToCook does not appear in the recorded sources from the first two blind benchmarks. All 48 candidates passed the exact and near-duplicate checks against each other and 972 pinned public reference files. The checks used the same similarity threshold of 0.85. Each new entry matched its original recipe line after normalization and removal of the list marker. An offline rerun reproduced both batches and the combined pool. The cases await annotation and formal evaluation.

## Everyday dialogue source pilot, 2026-12-05

The third batch adds 24 question-and-answer exchanges from 24 different conversations in CrossWOZ. Eight cover metro stations, eight cover restaurant opening hours and eight cover prices. Each exchange counts as one input, bringing the private pool from 48 to 72 candidates. CrossWOZ participants played the roles of a user and a service agent, so this batch covers everyday service requests. [CrossWOZ study](https://aclanthology.org/2020.tacl-1.19/)

| Source record | Value |
| --- | --- |
| Source and attribution | [CrossWOZ by Qi Zhu, Kaili Huang, Zheng Zhang, Xiaoyan Zhu and Minlie Huang](https://github.com/thu-coai/CrossWOZ/tree/df82c9fdff91b9b130f2d6b89110d3870ba6260e) |
| Source class and license | Permissive license, [Apache License 2.0](https://github.com/thu-coai/CrossWOZ/blob/df82c9fdff91b9b130f2d6b89110d3870ba6260e/LICENSE) |
| Revision and retrieval date | `df82c9fdff91b9b130f2d6b89110d3870ba6260e`, retrieved 2026-12-05 |
| Preparation | Kept a user question and its immediately following reply on separate lines. Checked their roles, the requested topic and the reply against the original turns. Normalized Unicode and whitespace within each turn. |
| SHA-256 of the private source record | `f4d9a15fe4bf8b3108fae2bdfb7503fbbcd4d9362f9bdd8b667c4b0551a6021b` |
| SHA-256 of the third batch | `a42b58063f8fa5ed6314b6d2950561c8e765f641e808939291f659a25c9c2b17` |
| SHA-256 of the combined pool | `ac7b0069c147d7053e42d7e95e33300066f7ca81883ea9e9eb55dbb8504edd46` |

CrossWOZ did not appear in the recorded sources for Blind-v1 or Blind-v2. We checked each complete exchange and each individual turn against the other cases in the pool and 972 pinned reference files. We found no exact matches or near duplicates at the existing 0.85 similarity threshold. An offline rerun reproduced the batch and combined pool, including the original 48 entries in order. Annotation and formal scoring are still pending.

## Editor interface source pilot, 2026-12-05

The fourth batch adds 24 Godot editor messages. Eight guide an action, eight ask the user to confirm an action, and eight report an error. The private pool now holds 96 candidates. This batch covers one desktop editor.

| Source record | Value |
| --- | --- |
| Source and attribution | [Godot Engine contributors and translators](https://github.com/godotengine/godot-editor-l10n/tree/7dbf6ea64dc26c895203cc72556201018eb0e934) |
| Source class and license | Permissive license. The [upstream translation policy](https://github.com/godotengine/godot-editor-l10n/blob/7dbf6ea64dc26c895203cc72556201018eb0e934/README.md#license) covers the catalog keys and translations under the [MIT License](https://github.com/godotengine/godot-editor-l10n/blob/7dbf6ea64dc26c895203cc72556201018eb0e934/LICENSE.txt). |
| Revision and retrieval date | `7dbf6ea64dc26c895203cc72556201018eb0e934`, retrieved 2026-12-05 |
| Preparation | Selected entries from the Simplified Chinese editor catalog and stored each decoded Chinese message verbatim. Nine messages contain placeholders and four contain embedded line breaks. |
| SHA-256 of the private source record | `4307b944adc5df7b8c4342b94f776a5b874120b3ba450ae60b8afb7c45141c27` |
| SHA-256 of the fourth batch | `f088871efe25dff39ebd9353463940de0c3f29683fc216a9436509f7812188c3` |
| SHA-256 of the combined pool | `1e29e3bf1b72eb3497ce351cac8705d5a9082f293f48c6f03ddde3e75791822a` |

Godot did not appear in the recorded Blind-v1 or Blind-v2 sources. The 24 messages passed exact and near-duplicate checks against one another, the previous 72 inputs (including individual dialogue turns), and 972 pinned reference files. The near-duplicate threshold was 0.85. A second catalog reader matched all 24 messages byte for byte. An offline rerun reproduced the new batch and the full pool, with the previous entries in their original order. The candidates await annotation and formal scoring.

## First coverage inventory, 2026-12-05

We reviewed the 96 original inputs to plan the next collection batch. Each entry has a proposed domain and one main conversion risk. The figures below count planning agreements. A pending label in one dimension does not prevent counting the other. No maintainer decisions or expected translations were recorded. The private candidate pool still matches the fourth batch checksum.

| Domain | Starting share | Regional word or meaning | Wording or name to protect | Ordinary script conversion | Risk under review | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Developer and technical text | 25% | 1 | 2 | 2 | 1 | 6 |
| Interface messages | 20% | 3 | 1 | 5 | 14 | 23 |
| Known model-generated text | 15% | 0 | 0 | 0 | 0 | 0 |
| Formal documents and news | 15% | 0 | 0 | 0 | 0 | 0 |
| Social and everyday text | 15% | 0 | 0 | 18 | 26 | 44 |
| Legal, financial and medical text | 10% | 0 | 0 | 0 | 0 | 0 |
| Domain under review | — | 1 | 0 | 13 | 9 | 23 |
| **Total** | **100%** | 5 | 3 | 38 | 50 | **96** |

Both labels were usable for 32 inputs. The private maintainer queue contains the other 64 inputs, with both proposals and the reason for deferral. Of these, 14 need a domain decision only, 41 need a risk decision only and nine need both. The previous benchmark used starting risk shares of 40% for regional word choices, 40% for protecting wording and 20% for ordinary script conversion. These weights guide collection until the next sampling plan is frozen.

We used a cue-based first pass and a separate on-device language-model pass with a general regional vocabulary list. Gemini reviewed the general rubric and suggested terms without receiving any case text or labels. An early model pass overused the ordinary-script label. We discarded its results and checked the revised method against 12 synthetic examples (four per risk), all of which received their intended risk label. Differences, competing risks and evidence that did not match the source text remained in the private queue. Agreement between the two methods is provisional.

For batch five, prioritize 24 formal notices or news items from a new, clearly licensed source. The four current sources cover technical documentation, recipes, service dialogue and software interfaces. Formal writing and known model-generated text each start at 15%, and high-stakes text starts at 10%. Formal writing is the first choice because a dated notice has a traceable publisher and can fill a missing domain without commissioning new material. Screen the proposed texts against previous benchmarks before adding them.

## News reporting source pilot, 2026-12-06

The fifth batch adds 24 Simplified Chinese news sentences from 24 different articles by three VOA Chinese reporters. This brings the private pool from 96 to 120 candidates and provides the first pilot for the formal documents and news category. All 24 come from one newsroom.

| Source record | Value |
| --- | --- |
| Source and attribution | [Voice of America, Chinese Service](https://www.voachinese.com/) |
| Source class and terms | VOA’s terms place text it produces exclusively in the public domain. Third-party material has separate terms. [Chinese terms](https://www.voachinese.com/p/3874.html) · [English terms](https://learningenglish.voanews.com/p/5374.html) |
| Retrieval and revision | Retrieved 2026-12-06. The private source record contains each article’s URL, publication and retrieval times, byline, and SHA-256 of the archived HTML. |
| Selection | For each article, checked the named byline and reporter’s role, looked for a reference to the reporter’s own interview or observation, and rejected stories whose article body mentioned a wire service. Selected one complete event description after screening out quotations, attribution markers, and captions. |
| SHA-256 of the private source record | `221111574e3941705c6a4c3333a3a5339c99f8af75575767b51a56f05208da6e` |
| SHA-256 of the fifth batch | `e1ce9a253942e5d598d9a7a27beb4b2978aab70560670349229c870254ea4606` |
| SHA-256 of the combined pool | `a5443198db42d00f4239ec5b60186b6fbabf8f0e01fbdcb89fd68c930fe50da2` |

A search for VOA’s names and domains found no matches in the source details of 8,864 earlier blind benchmark entries. The 24 sentences passed exact and near-duplicate checks within the batch, against the previous 96 inputs and their individual lines, and against 345,335 distinct strings from 972 pinned reference files. The near-duplicate threshold was 0.85. A second HTML reader extracted the same 24 sentences from the archived articles and matched their UTF-8 text exactly. Offline replay reproduced the batch and the full pool with the original 96 entries in order.

The 64 items awaiting maintainer decisions in the first coverage inventory are unchanged. That inventory covers the original 96 inputs. The new candidates await annotation and formal scoring.

## Model-generated writing pilot, 2026-12-06

The sixth batch adds 24 Simplified Chinese messages written by one local model. The prompts asked for notices, practical instructions, work updates and chat replies, with six situations per format. The private collection now holds 144 candidates. This is the first Blind-v3 batch collected specifically for model-generated writing.

| Source record | Value |
| --- | --- |
| Source and model | Project-original fictional situations, written for this collection. The generator used [Qwen2.5-1.5B-Instruct, Q4_K_M](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/tree/91cad51170dc346986eccefdc2dd33a9da36ead9). The model distribution uses the [Apache 2.0 license](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/blob/91cad51170dc346986eccefdc2dd33a9da36ead9/LICENSE). |
| Generation and record | Generated on 2026-12-06. Each run used one situation in a fresh context. Its private record stores the full prompt, model revision and weight checksum, runner version, sampling settings, UTC timestamps and raw response. |
| Selection | A language check identified Simplified Chinese. A separate local model ranked the 24 situations by similarity to each reply. The intended situation had to rank first. The collector rejected any message that appeared in full in its prompt after removing final punctuation. |
| SHA-256 of the private source record | `dcac5591b075913fb0f3bf5668d1e43f77ab7f63f102661fb97ef8a9e247a08f` |
| SHA-256 of the sixth batch | `62671e364c8b53e381b3c41d5dad4219307c1a47258ea307e4aeb9e3104106a3` |
| SHA-256 of the combined pool | `3b0cfc322e3c2bdfd6e04d0f1aa51b8715ba1339b536b89ca04b20d8de2ca8c2` |

A second reader matched all 24 messages to the text fields in their raw model responses. Exact and near-duplicate checks covered complete messages and individual sentences, the previous 120 inputs, and 345,335 distinct reference strings from 972 pinned files. There were no matches at the 0.85 near-duplicate threshold. Replaying the archived responses reproduced the batch and the combined pool, with the first 120 entries in their original order. The candidates await annotation and formal scoring.

## Financial services source pilot, 2026-12-06

The seventh batch adds 24 Simplified Chinese sentences about financial procedures from 12 U.S. consumer finance booklets. They cover tasks such as opening an account, using a debit card and checking a credit report. The private pool grew from 144 to 168 candidates. The procedures apply to U.S. services.

| Source record | Value |
| --- | --- |
| Source and attribution | [United States Federal Trade Commission (FTC), Simplified Chinese consumer publications](https://consumer.gov/language/chinese) |
| Source class and terms | The FTC describes its own consumer education materials as public domain and notes exceptions for third-party material. This collection uses agency text and excludes third-party quotations and graphics. [FTC website policy](https://www.ftc.gov/policy-notices/website-policy) · [FTC consumer education reuse guidance](https://consumer.ftc.gov/features/librarians) |
| Edition and collection | The booklets carry an August 2024 imprint. The private record includes the official PDF URLs, retrieval times, page and line locations, and checksums of the page-numbered text snapshots collected on 2026-12-06. |
| Selection | Kept complete sentences that identify a financial task and its object. Removed PDF list markers and joined wrapped lines. |
| SHA-256 of the private source record | `f658aa1d82500bd1fa41f7d1eae62a603767eadb23fb2f7a41206485a596aa60` |
| SHA-256 of the seventh batch | `3140b51d517cf4656c7856b3dd90684deb5f4f2fc838845781b439ad2f9a3b74` |
| SHA-256 of the combined pool | `2d85c4b39e7ddcb2b485a3fb0db58173d40de1077f41c06f0cbb5e09ed83e555` |

For 22 inputs, the Chinese text matched on two sites run by the same publisher, consumer.gov and the FTC bulk-order catalog. The other two inputs came from one account-opening PDF on consumer.gov. We retrieved that same file twice. The catalog separately confirmed the booklet’s title and publication month. The collection stores the extracted page text. The checksums cover those text records and the candidate data.

Blind-v2 used four other FTC booklets. None of the 24 sentences appeared within the 252 earlier FTC excerpts, after removing layout spaces and ignoring the final full stop of each new sentence. Exact and near-duplicate checks against the other new sentences, the previous 144 inputs and 345,335 distinct reference strings from 972 pinned files found no matches at the 0.85 similarity threshold. Offline replay reproduced the batch and the 168-entry pool with the previous entries in order. This collection step ends at input verification. Annotation and converter scoring are pending.

## Risk coverage of the latest 72 inputs, 2026-12-06

We reviewed batches five through seven to choose what to collect next. The source receipts identify the three groups. Two passes reviewed each input for its main conversion risk. One used word and name cues. A separate on-device model read each input in context, and its observations were checked against the general vocabulary list from the first inventory. For a specific risk, both passes had to point to overlapping wording in the input. Unclear cases and high-stakes material went to the maintainer queue. These are provisional planning labels.

| Source group | Regional word or meaning | Wording or name to protect | Ordinary script conversion | Awaiting review | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| News reports | 0 | 5 | 6 | 13 | 24 |
| Model-generated writing | 0 | 0 | 17 | 7 | 24 |
| Financial instructions | 0 | 0 | 0 | 24 | 24 |
| **Total** | **0** | **5** | **23** | **44** | **72** |

The clearest contribution from the news batch was five cases involving wording or names to protect. The generated batch added 17 ordinary script cases. All 24 financial instructions require human review. Both passes suggested regional wording for three of them and ordinary script conversion for 13. They differed on the other eight. The three possible regional wording cases come first in the financial review queue.

Across all 168 inputs, the two inventories give provisional primary risks for 74 cases. These include five regional wording cases, eight protection cases and 61 ordinary script cases. The other 94 await a primary-risk decision. The broader maintainer queue contains 108 distinct inputs, including 14 from the first inventory that need only a domain decision. The input pool and the earlier 64-item queue retain their original checksums. Expected translations and accuracy scores are still pending.

For the next batch, collect 24 Simplified Chinese instructions from a second developer documentation source covering a command-line tool or an SDK. The benchmark gives developer text a starting weight of 25%. The ECharts handbook is the only dedicated developer source so far and supplied 24 of 168 inputs (14.3%). Other collections may also contain developer text. The final domain count depends on individual review. Look for prose that explains an option or configuration key so the benchmark can cover both regional terminology and exact technical identifiers. Select by the documented task and source license before any converter run.

## Second developer documentation source, 2026-12-06

The eighth batch adds 24 Simplified Chinese instructions from the Helm 3 manual. Thirteen explain a command-line option and 11 explain a configuration field. Across 15 pages, 17 different names appear as the main option or field in a sentence. Together, the ECharts and Helm manuals supplied 48 of the 192 inputs (25%). This share counts inputs by source. Each input still needs its own domain and risk review before it can count toward the final benchmark mix.

| Source record | Value |
| --- | --- |
| Source and attribution | Helm Authors, [Helm 3 Chinese documentation](https://helm.sh/zh/docs/v3/) |
| License and changes | The documentation is available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We took complete sentences and removed Markdown formatting, including the backticks around code. The words and technical names match the visible source text. |
| Revision | [Pinned source repository revision](https://github.com/helm/helm-www/tree/af4ceca0d6d0d305d88e5c2d91f3f30aaa011dcc), collected on 2026-12-06. The private record keeps the source files, their Git and SHA-256 checksums, and each sentence’s location. |
| SHA-256 of the private source record | `7423150a68764abc16b79801d846f63f7f2d81f9b80bf8e71c9a97f0fe422917` |
| SHA-256 of the eighth batch | `38115c5fc637817260a1c7772f64fc557d9d03dafdf71a0e1bbfc386d822185a` |
| SHA-256 of the combined pool | `f21db1ad7789356cead87df9b4dbce34421870bf5cf6c98f6e4f1b619b6dfce0` |

We chose sentences that explain what a named option or field does. A local model identified the name and a phrase from the sentence explaining its use. A separate Markdown reader found all 24 complete sentences in the rendered source pages and matched every inline code span exactly. A language check identified the prose in all 24 as Simplified Chinese.

A search of the source details for 8,864 earlier blind benchmark entries found no Helm source. Exact and near-duplicate checks found no matches within the new batch, against the previous 168 inputs and their individual lines and sentences, or against 345,335 distinct normalized reference strings from 972 pinned files. The near-duplicate threshold was 0.85. Offline replay reproduced the 24 inputs and the 192-entry pool, including the original 168 in order. Expected translations and accuracy scores are still pending.

## What the 24 Helm instructions can test, 2026-12-06

We checked the main option or configuration name in each input against the Helm source. All 24 matched exactly. A separate on-device reading chose the same main name in 22 cases. The regional wording review looked only at the prose around the code.

| Regional wording in the prose | Inputs | Provisional primary risk |
| --- | ---: | --- |
| The word and its technical meaning have regional usage evidence | 11 | Both wording and name protection are relevant. A maintainer will choose the main risk. |
| A word may differ by region, but the evidence is incomplete | 4 | Wording needs review. |
| The review found no clear regional cue | 9 | Seven provisionally test name protection. Two need review because the readings picked different main names. |

We checked general computing terms against the Simplified Chinese and Taiwan Chinese translations of the same English messages in Git. A positive finding needed a word outside code, at least two paired messages that showed different word choices, and a local reading that confirmed the technical meaning in the Helm sentence. Git provides evidence from one software project. The vocabulary list has limited coverage. [Git Simplified Chinese catalog](https://github.com/git/git/blob/9a2fb147f2c61d0cab52c883e7e26f5b7948e3ed/po/zh_CN.po) · [Git Taiwan Chinese catalog](https://github.com/git/git/blob/9a2fb147f2c61d0cab52c883e7e26f5b7948e3ed/po/zh_TW.po)

Two early methods failed checks on synthetic examples and were discarded before use on the benchmark inputs. The final method passed six of six name checks and 11 of 12 meaning checks. We excluded the concept from the failed meaning check from automatic decisions. Gemini reviewed the general review criteria only. The records and all 17 primary-risk decisions awaiting human review stay private.

Across 192 inputs, the provisional primary counts are five for regional wording, 15 for protection and 61 for ordinary script conversion. The remaining 111 await a primary-risk decision, including the 11 new inputs with evidence for both risks. This inventory preserves the original pool. Expected translations and accuracy scores are still pending.

For the next batch, collect 24 Simplified Chinese interface messages from a second, clearly licensed desktop application. Godot supplied the only dedicated interface batch so far, with 24 of 192 inputs (12.5%) against a starting domain weight of 20%. Prioritize everyday tasks such as managing files, printing and using input devices. Select by task before any converter run, and favor self-contained instructions that make sense without a code name or option.

## Second desktop interface source, 2026-12-07

The ninth batch adds 24 Simplified Chinese interface messages from Files, a Windows file manager. Six cover browsing files, six cover organizing them and six cover pointer actions. Five cover deletion or recovery, and one covers the clipboard. Printing remains a gap in this batch. Godot and Files together supplied 48 of the 216 candidates (22.2%). This is the share from dedicated interface sources. The final domain count depends on individual review.

| Source record | Value |
| --- | --- |
| Source and attribution | Files Community and contributors to its Simplified Chinese translation. [Files v4.1.3 source](https://github.com/files-community/Files/tree/5575070660267f3f27f91bbb67c357d309644bf6) |
| License and edition | The pinned v4.1.3 source carries the MIT license. Its translation configuration links the English resources to the locale catalogs. [License at this revision](https://github.com/files-community/Files/blob/5575070660267f3f27f91bbb67c357d309644bf6/LICENSE) · [Translation configuration](https://github.com/files-community/Files/blob/5575070660267f3f27f91bbb67c357d309644bf6/crowdin.yml) |
| Selection | Collected on 2026-12-07. Each input contains one complete, unchanged Chinese resource value describing a desktop task. Its resource key also identifies an English entry and a use in the interface code. |
| SHA-256 of the private source record | `58956020ce8e487ecabf1a741ef8cdd08f8110523f61f2a3ad1087e82e101fa6` |
| SHA-256 of the ninth batch | `863b51c29263061f916c731f60ad940adc4ba2d8075a1fba16f1e79dd98c0426` |
| SHA-256 of the combined pool | `3011c1acbac143b9e88f3b852523726dbeaff00724855167c3c8bcb7813374d4` |

Two XML readers matched all 24 Chinese strings exactly. We traced their resource keys to 19 interface source files and checked the language of each string. This verifies the source text and where the application uses it. On-screen behavior was not tested. A search for the publisher, project domain and Files UWP name found no matches in the source details of 8,864 earlier blind benchmark entries.

Exact and near-duplicate checks found no matches within the batch, against the original 192 inputs and their lines and sentences, or against 345,335 distinct normalized strings from 972 pinned reference files. The near-duplicate threshold was 0.85. Offline replay reproduced the batch and the combined pool byte for byte, with the original inputs in order. Individual risk labels, expected translations and accuracy scores are still pending for these 24 messages.

## Regional wording in Files and the printing decision, 2026-12-07

Seven of the 24 Files messages contain an action or gesture for which we found a regional word choice. These cover four distinct action terms. The table counts each message once. A supported term can appear alongside another word that still needs review.

| Strongest supported finding in the message | Inputs |
| --- | ---: |
| Action or gesture only | 6 |
| Both an action and an object or interface term | 1 |
| Object or interface term only | 1 |
| A possible difference needs more evidence | 11 |
| No specific clue found in the vocabulary reviewed | 5 |
| **Total** | **24** |

We checked each word against the English message for the same Files resource. For a positive finding, the same difference in word choice had to appear in both Nautilus and Thunar, using their Simplified Chinese and Taiwan Chinese translations of matching English messages. We required at least two distinct English messages across the projects, including one short example. These sources show how two file managers use the terms. [Nautilus translation catalogs](https://github.com/GNOME/nautilus/tree/0b6a85dc214a9004711c8d96205f362cab0e0613/po) · [Thunar translation catalogs](https://github.com/xfce-mirror/thunar/tree/d092c744055d2b49c675e1240add026dfb9727a3/po)

A separate offline reading checked the word’s role without seeing a proposed Taiwan form. It passed six of eight synthetic checks and confused a state and part of a control name with actions. We held ambiguous uses for review and checked the English verb in all seven messages counted for actions. The private worksheet records each cue and its evidence. Human decisions, expected translations and accuracy scores remain pending.

**Collect a small printing pilot next.** We screened all 216 Chinese inputs and the English originals of the 24 Godot and 24 Files messages. None matched the printing cues we checked. The GTK 4.18.0 catalogs supply examples of Simplified Chinese and Taiwan Chinese wording for printing, printers and print preview. We propose two messages each for choosing a printer, changing paper or duplex settings, previewing a job, and handling the queue or an error. These eight messages are still to be collected. Source selection and the license and overlap checks come next. The pool remains at 216. [GTK translation catalogs](https://github.com/GNOME/gtk/tree/cc053c489d5f5ae51497677ab74bb968aac1dc3d/po)

## Printing interface pilot, 2026-12-07

The tenth batch adds eight Simplified Chinese messages from Apache OpenOffice 4.1.16. Adding these eight messages brings the private pool from 216 to 224 candidates. We selected the source text by task. Collection and verification used no converter output.

| Planned task | Coverage in this batch | Messages |
| --- | --- | ---: |
| Choose a printer | Printer selection | 2 |
| Change paper or duplex settings | Paper size and paper source | 2 |
| Preview a print job | Document preview | 2 |
| Handle the queue or an error | Printer errors | 2 |

The first three rows contain six extended tips. For each tip, we matched a help bookmark to its control or command. Both messages in the last row appear in error dialog code. Duplex settings and print queue controls remain open. We verified the source files and left on-screen display, physical printing and converter scoring untested.

| Source record | Value |
| --- | --- |
| Source and rights | The Apache Software Foundation and contributors. The Simplified Chinese catalog names the Apache License 2.0 in its header. [OpenOffice 4.1.16 source](https://github.com/apache/openoffice/tree/277251aa7ecd29029fba9e68f043c890fa833362) · [License](https://github.com/apache/openoffice/blob/277251aa7ecd29029fba9e68f043c890fa833362/main/LICENSE) · [NOTICE](https://github.com/apache/openoffice/blob/277251aa7ecd29029fba9e68f043c890fa833362/main/NOTICE) |
| Preparation | Collected on 2026-12-07. We kept each complete message and its line breaks. We verified all 15 archived files against the Git file hashes at the linked 4.1.16 revision. |
| SHA-256 of the private source record | `2dfc0b91f5e5ef754c5e3d975590ca024d69b603de5c67d35305c93bdf8a4091` |
| SHA-256 of the tenth batch | `b37e5f1e884089c9e7a6c91552dbd406a3df71d5450267ca6320cdabbc6aff58` |
| SHA-256 of the combined pool | `cb3c085bd3451b4645bcf4f31e9a5b5f726fa0835099f84cd60b44213e281530` |

All eight messages matched an English resource and passed a Simplified Chinese language check. A second XML reader confirmed all six tips, and a second decoder confirmed the line breaks in both error messages. A search for OpenOffice and related names in the source details for 8,864 earlier blind benchmark entries found no matches.

Exact and near-duplicate checks found no matches among the eight inputs, against the previous 216 inputs and their lines and sentences, or against 345,335 distinct normalized strings from 972 pinned reference files. The near-duplicate threshold was 0.85. An offline replay reproduced the batch and combined pool byte for byte and preserved the order of the first 216 entries. Human review and accuracy scoring are still pending.
