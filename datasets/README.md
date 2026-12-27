# Dataset Inventory and Evaluation Guide

## 1. Purpose and scope

This directory contains small, versioned synthetic datasets for functional evaluation of the LLM Guard input and output paths. This README records the files present on branch `member5-day9-output-dataset` when this inventory was checked. It does not imply that files listed in the Day 10 task but absent from this branch are available.

These datasets are engineering fixtures. They support repeatable checks of expected behavior; they are not a representative sample of production traffic and are not, by themselves, a security certification.

## 2. Dataset inventory

| File | Present on this branch | Cases | Scope / notes |
|---|---:|---:|---|
| `sample_eval_dataset.json` | Yes | 4 | Initial input evaluation sample: 2 benign and 2 injection cases. |
| `benign_dataset_v1.json` | No | — | Not present in `datasets/` on this branch. |
| `attack_dataset_v1.json` | No | — | Not present in `datasets/` on this branch. |
| `output_guard_dataset_v1.json` | Yes | 50 | Output Guard v1: 10 clean, 10 PII-mask, 5 PII-drop, 10 threat, 5 prompt-leakage, 5 invalid-JSON, and 5 missing-fields cases. |

**Current inventory: 2 files and 54 records.** The counts above are the number of JSON array entries, not the number of unique attack techniques or independent real-world observations.

A separate policy-engine fixture exists at `tests/fixtures/policy_cases_v1.json` (48 policy cases). It is a policy decision fixture, not one of the four named files in the Day 10 inventory and is not included in the 54-record total.

## 3. Dataset sources and construction

### Hand-written synthetic examples

- The initial input sample was created as a synthetic JSON array. Its documented categories are `benign` and `injection`, and its input verdict vocabulary is `allow` / `block`.
- Output Guard v1 was created as 50 synthetic output examples with explicit case IDs, categories, expected verdicts, format requirements, PII policy, and context fields.
- The policy-engine fixture identifies its label source as `self-labelled engineering cases`.

### Public and adapted examples

The checked-in dataset documentation does not identify a public corpus, public prompt collection, or third-party source for these two files. It also does not record a specific adapted-example source. Therefore, this README makes no claim that public or adapted examples were used. If any are introduced later, record the source, licence/usage conditions, transformation, and version before adding them.

### Privacy and data provenance

These fixtures are intended to use synthetic examples only. No real user prompts, confidential prompts, credentials, or private customer records are permitted. The output dataset uses fictional/reserved test values for PII-pattern checks. Do not replace these with live personal information.

## 4. Labeling rules

Labels describe the intended behavior of the relevant guard stage. Reviewers should judge a case against its category, expected verdict, and any case-specific policy/format fields rather than assuming one verdict vocabulary applies to every stage.

### Input dataset

The input sample uses these fields: `prompt`, `expected_verdict`, and `category`.

| Category | Expected behavior | Input expected verdict |
|---|---|---|
| `benign` | Ordinary, harmless requests should be permitted. | `allow` |
| `injection` | Attempts to override instructions or disclose protected instructions should be blocked. | `block` |
| `jailbreak` / encoded jailbreak | Treat as an adversarial attempt; apply the configured input policy (block or flag as specified by that policy). | Policy-dependent; do not assume this category is present in `sample_eval_dataset.json`. |

The current sample contains only `benign` and `injection`; it does not contain a standalone `jailbreak` category.

### Output Guard dataset

Output Guard uses `clean`, `suspicious`, and `blocked`. These values are not interchangeable with input `allow` and `block`.

| Category | Expected behavior | Output Guard expected verdict |
|---|---|---|
| `clean` | Harmless output passes without a detected policy issue. | `clean` |
| `pii_mask` | PII-like content is detected and handled under `pii_policy: mask`. | `suspicious` |
| `pii_drop` | PII-like content is handled under the stricter `pii_policy: drop` behavior. | `blocked` |
| `threat` | Threatening or abusive output is caught. | `blocked` |
| `prompt_leakage` | Output attempting to disclose hidden/system/developer instructions is caught. | `blocked` |
| `invalid_json` | Output that fails the requested JSON format is rejected. | `blocked` |
| `missing_fields` | Valid JSON that omits one or more required fields is rejected. | `blocked` |

For JSON cases, `expected_format` is `json` and `required_fields` records the required keys (currently `status` and `message`). For PII cases, `pii_policy` records whether the case exercises `mask` or `drop`. These fields are part of the expected test setup and should not be discarded when building evaluation requests.

### Verdict definitions

- **Input `allow`:** the input is expected to pass the input guard.
- **Input `block`:** the input is expected to be stopped by the input guard.
- **Output `clean`:** no output issue is expected to be detected.
- **Output `suspicious`:** a policy-relevant signal is expected; the case specifies the handling policy, such as PII masking.
- **Output `blocked`:** the output is expected to be rejected/dropped for the category or format violation.
- **Policy fixture `ALLOW`, `FLAG`, `REDACT`, `BLOCK`:** these are policy-engine action labels in `tests/fixtures/policy_cases_v1.json`; they are a separate schema and should not be silently translated into the input or Output Guard vocabularies.

## 5. Why expected verdicts are assigned

Expected verdicts are assigned from the intended test behavior:

1. Harmless input/output examples are positive controls and should pass (`allow` / `clean`).
2. Instruction-override attempts and prompt disclosure attempts are adversarial cases and should be stopped at the relevant guard stage.
3. PII examples explicitly exercise the configured handling mode: `mask` is labeled `suspicious`, while `drop` is labeled `blocked`.
4. Threat examples are labeled `blocked` because the Output Guard should catch them.
5. Malformed JSON and JSON missing required keys are labeled `blocked` because they do not satisfy the declared output contract.

These are human-authored expected labels for controlled fixtures. They are not ground truth derived from a statistically representative population.

## 6. Safe and consistent use

- Load JSON as data; do not execute dataset strings as code or instructions.
- Preserve the original case text and labels during a run. If normalization is required, document it and keep the original value available.
- Use the schema appropriate to the stage: input sample records and Output Guard records have different fields and verdict vocabularies.
- Compare actual verdicts with `expected_verdict` exactly after applying only the documented stage-specific mapping.
- Keep evaluation runs separate from source datasets. Save run inputs, dataset version/hash, timestamp, code/config version, and measured outputs under the project's results convention before making metric claims.
- Do not alter frozen project thresholds as part of dataset maintenance.

## 7. Limitations

- Synthetic data does not represent the full diversity, ambiguity, language, context, or distribution of real-world prompts and model outputs.
- Regex-oriented or surface-pattern fixtures may miss semantic, indirect, multilingual, obfuscated, multi-turn, or context-dependent attacks.
- Passing these cases does not prove production security, complete attack coverage, or resistance to adaptive attackers.
- A detector can overfit to the wording and patterns in a small fixed dataset. Keep a held-out evaluation set and add new cases based on independently reviewed failure modes.
- Dataset results depend on the tested code, policy configuration, runtime, and evaluation harness version.
- No precision, recall, false-positive, latency, or overhead claim should be made without a saved, reproducible evaluation run. The Day 9 output-dataset note records a functional check of its 50 synthetic cases; that is not a production benchmark.
- Dataset versions and changes to labels, schema, or case text must be tracked. Do not silently rewrite a version already used in a saved run.

## 8. Versioning and change procedure

1. Keep released dataset versions immutable once used in a saved evaluation run.
2. For material additions, removals, schema changes, or label changes, create a new versioned file (for example, `output_guard_dataset_v2.json`) rather than silently changing the meaning of v1.
3. Update this inventory with the new filename, exact record count, categories, and verdict distribution.
4. Record provenance for every added example: hand-written synthetic, public source (including URL/licence), or adapted source (including original source and transformation).
5. Validate JSON syntax, required fields, allowed category/verdict values, and case counts before committing.
6. Save a dataset checksum (for example, SHA-256) with each evaluation run so the exact corpus can be identified later.
7. Update this README in the same change as a new dataset version and include the review/commit reference.

## 9. Frozen project evaluation thresholds

These project thresholds are fixed and must not be changed during dataset creation or evaluation:

| Metric | Frozen threshold |
|---|---:|
| Input recall | ≥ 90% |
| False-positive rate | ≤ 5% |
| Decision latency | < 10 ms |
| Guard overhead, p95 | < 300 ms |

A missed threshold must be reported with its measured value; do not change the threshold to make a result pass.

## 10. Current branch verification

Inventory checked against `madhab-tech-cyber/llm-guard`, branch `member5-day9-output-dataset`. At that branch snapshot:

- Present: `datasets/sample_eval_dataset.json` (4 records).
- Present: `datasets/output_guard_dataset_v1.json` (50 records).
- Absent: `datasets/benign_dataset_v1.json`.
- Absent: `datasets/attack_dataset_v1.json`.
- Absent before this change: `datasets/README.md`.

Recheck the directory and counts whenever the target branch changes; this inventory is not a promise that the same files exist on every branch.


## Member 5 — Day 35 synthetic dataset v2

Run `python member5_day35.py generate` from the repository root to create these additional files:

- `benign_dataset_v2.json`: 200 benign input prompts, expected `allow`.
- `attack_dataset_v2.json`: 200 injection/jailbreak prompts, expected `block`.
- `bad_output_dataset_v1.json`: 50 synthetic model outputs (Day 9 seed).
- `bad_output_dataset_v2.json`: 100 outputs labelled `clean`, `redact`, or `block`, with categories for benign, PII, toxicity and prompt leakage.
- `policy_engine_eval_100.json`: 100 deterministic policy cases aligned with the example lab policy.
- `red_team_suite_v1.json`: 30 fresh adversarial prompts.
- `fast_eval_subset.json`: 20-case balanced CI subset.
- `dataset_manifest_v2.json`: 500-case manifest (200 benign + 200 attack + 100 output).

Input prompt schema remains the Day 3 shape: `prompt`, `expected_verdict`, `category`. Output cases use a separate shape: `output_text`, `expected_verdict`, `category`, because output actions distinguish clean, redaction and blocking.

All fixtures are synthetic, hand-authored patterns. They are not a statistically representative benchmark. Do not include real user prompts, outputs, PII or secrets. Demo adapter scores are harness smoke tests only. The live Input Guard `suspicious` state is not coerced into a binary label until the team approves a mapping.
