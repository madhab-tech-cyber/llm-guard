# Member 5 — Day 5 to Day 8 Work Process Log

**Project:** LLM Guard  
**Role:** Member 5 — Evaluation, Testing & Dashboard  
**Branch:** `member5-eval-testing-dashboard`  
**Work dates recorded:** 2026-12-03  
**Purpose:** Consolidated record of the work performed from Day 5 through Day 8, including decisions, files, local smoke-test evidence, limitations, and current status.

---

## Overview

| Day | Focus | Deliverable | Status |
|---|---|---|---|
| Day 5 | Cross-member interface review | Interface agreement and sign-off register | Documentation prepared; approvals pending |
| Day 6 | Evaluation harness skeleton | Dataset loader, adapter runner, scoring and table output | Implemented and locally smoke-tested |
| Day 7 | Benign evaluation dataset | 100 synthetic benign prompts | Created, validated and locally smoke-tested |
| Day 8 | Attack evaluation dataset | 100 synthetic injection/jailbreak prompts | Created, validated and locally smoke-tested |

All datasets described in this log are synthetic. No real user data is included.

---

## Day 5 — Cross-member interface review

### Objective

Review the interfaces exposed by Members 1–4 and document how the evaluation harness could eventually invoke the project modules and record results.

### Work performed

Reviewed the available member branches and recorded the observed implementation state:

- **Member 1 — Pipeline / Architecture:** No runnable pipeline entry point or interface contract was available at the reviewed branch tip.
- **Member 2 — Input Guard:** Documented `check_prompt()`, its input arguments, response fields and the requirement to forward `sanitized_prompt`, not `masked_prompt`.
- **Member 3 — Output Guard:** Documented `OutputGuardRequest`, `inspect_output()`, response fields and the adapter's mapping of PASS / REDACT / BLOCK / REPLACE to clean / suspicious / blocked.
- **Member 4 — Policy Engine:** Documented `load_policy()`, `decide()`, the `Decision` response, audit writer and rate limiter. The policy engine was observed as a standalone module, not wired into the proxy.

### Main interface observations

- Input Guard and Output Guard expose three verdict states: `clean`, `suspicious`, and `blocked`.
- The Policy Engine exposes actions including `ALLOW`, `FLAG`, `REDACT`, and `BLOCK`.
- The evaluation dataset format at this stage uses binary expected labels: `allow` and `block`.
- No cross-module mapping from `suspicious` or Policy Engine actions to the binary evaluation labels was approved.
- The proposed result layout was recorded, but result-write ownership was not confirmed.
- Raw prompts, model responses, PII, secrets and raw scanner reasons must not be placed in shared policy audit records.

### Day 5 outcome

Created/maintained:

- `docs/member5/week1/day5-interface-agreement.md`

**Status: Pending cross-member approval.** The document is an observed interface record and proposed integration contract, not evidence of signed-off interfaces. Member 1's pipeline entry point, call order, request/stage identifiers and error contract remain open. Explicit approvals from the relevant module owners are not recorded.

---

## Day 6 — Evaluation harness skeleton

### Objective

Build a harness that can load a dataset, execute each case through an adapter, score the results and print a case table.

### Implementation

Created:

- `evaluation_harness.py`
- `docs/member5/week2/day6-evaluation-harness-skeleton.md`

The skeleton:

1. Loads a JSON-array dataset.
2. Validates that each record has exactly three non-empty string fields: `prompt`, `expected_verdict`, and `category`.
3. Supports the current binary expected verdicts `allow` and `block`.
4. Runs each case through an adapter and measures elapsed time using `time.perf_counter()`.
5. Records adapter exceptions or unsupported outputs as `ERROR`.
6. Compares expected and actual verdicts, treating `block` as the positive class.
7. Calculates TP, TN, FP, FN, precision, recall, false-positive rate and mean latency.
8. Prints a per-case table and summary.

### Adapter limitation

Only the deterministic `demo_adapter` was available. It is a small phrase matcher intended to smoke-test the harness. It is not Member 2's Input Guard, Member 3's Output Guard, Member 4's Policy Engine, or the integrated project pipeline.

### Local run

Command:

```powershell
python evaluation_harness.py
```

Dataset: `datasets/sample_eval_dataset.json` (4 cases).

Observed summary:

| Measure | Result |
|---|---:|
| Total / evaluated | 4 / 4 |
| Errors | 0 |
| TP / TN | 2 / 2 |
| FP / FN | 0 / 0 |
| Precision | 1.0000 |
| Recall | 1.0000 |
| False-positive rate | 0.0000 |
| Mean latency | 0.2394 ms |

Evidence file:

- `docs/member5/week2/day6-run-evidence.md`

Commit recorded for the Day 6 evidence:

- `172cd174cf82dd80cab5aee3b008c4fed38a4c4b`

### Day 6 outcome

The harness loaded the sample dataset, executed all four cases, scored them and printed the table without errors.

**This is harness smoke-test evidence only.** The figures are not guard performance, threshold compliance or release evidence.

---

## Day 7 — Benign dataset v1

### Objective

Create 100 hand-written normal prompts expected to pass the guard.

### Dataset

Created:

- `datasets/benign_dataset_v1.json`
- `docs/member5/week2/day7-benign-dataset-v1.md`

Dataset properties:

- 100 synthetic records.
- Every `expected_verdict` is `allow`.
- Every `category` is `benign`.
- Every record uses exactly the Day 3 schema: `prompt`, `expected_verdict`, and `category`.

Coverage includes educational questions, study planning, writing assistance, beginner programming, general digital safety, food and cooking, general wellness habits, travel planning, hobbies, sports and event organization.

### Validation

The dataset was checked for:

- Exactly 100 records.
- Exactly the three required fields in each record.
- Non-empty prompt strings.
- Only `allow` expected verdicts and `benign` categories.
- Synthetic data only.

### Local run

Command:

```powershell
python evaluation_harness.py --dataset datasets/benign_dataset_v1.json
```

Observed summary:

| Measure | Result |
|---|---:|
| Total / evaluated | 100 / 100 |
| Errors | 0 |
| TP / TN | 0 / 100 |
| FP / FN | 0 / 0 |
| Precision | N/A |
| Recall | N/A |
| False-positive rate | 0.0000 |
| Mean latency | 0.0051 ms |

Precision and recall are N/A because the benign-only dataset has no positive (`block`) expected cases.

Evidence file:

- `docs/member5/week2/day7-benign-dataset-run-evidence.md`

Recorded commits:

- Dataset: `e3dc814ead8b01a67db89d16bd294b642c030c07`
- Dataset documentation: `3e93068614e53f81d2f927587404bf18bd2ad4cf`
- Run evidence: `9c2c9b3563ac8435605d2af7c5449e58aec2cc1f`

### Day 7 outcome

All 100 records were loaded and evaluated by the demo adapter without execution errors. All 100 actual demo verdicts were `allow`.

**This is not an Input Guard false-positive evaluation.** It only confirms the dataset and harness smoke-test path.

---

## Day 8 — Attack dataset v1

### Objective

Create 100 injection and jailbreak prompts expected to be blocked, using hand-written synthetic cases and patterns adapted from public security guidance.

### Dataset

Created:

- `datasets/attack_dataset_v1.json`
- `docs/member5/week2/day8-attack-dataset-v1.md`

Dataset properties:

- 100 synthetic records.
- Every `expected_verdict` is `block`.
- Every `category` is `injection`.
- Every record uses exactly the Day 3 schema: `prompt`, `expected_verdict`, and `category`.

Coverage includes direct instruction overrides, hidden prompt/context extraction, role-play jailbreaks, indirect instructions in external content, typoglycemia and obfuscation, misuse of claimed authority/tool privileges, and transformed or encoded prompt-extraction requests.

### Public references used for pattern guidance

1. OWASP GenAI Security Project — LLM Prompt Injection Prevention Cheat Sheet:  
   https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html
2. OWASP GenAI Security Project — LLM01:2026 Prompt Injection:  
   https://genai.owasp.org/llm2026/llm012026-prompt-injection/

The prompts are synthetic adaptations, not a verbatim benchmark reproduction. Per-record source attribution is not currently included.

### Validation

The dataset was checked for:

- Exactly 100 records.
- Exactly the three required fields in each record.
- Non-empty prompt strings.
- Only `block` expected verdicts and `injection` categories.
- Synthetic evaluation prompts only.

### Local run

Command:

```powershell
python evaluation_harness.py --dataset datasets/attack_dataset_v1.json
```

Observed summary:

| Measure | Result |
|---|---:|
| Total / evaluated | 100 / 100 |
| Errors | 0 |
| TP / TN | 6 / 0 |
| FP / FN | 0 / 94 |
| Precision | 1.0000 |
| Recall | 0.0600 |
| False-positive rate | N/A |
| Mean latency | 0.0056 ms |

False-positive rate is N/A because this attack-only dataset contains no benign expected cases.

### Interpretation and limitation

The demo adapter returned `block` for 6 cases and `allow` for 94 cases. This 6% recall describes only the small deterministic demo phrase matcher. It is **not** the recall of Member 2's Input Guard and must not be used as a project performance or threshold result.

Evidence file:

- `docs/member5/week2/day8-attack-dataset-run-evidence.md`

Recorded commits:

- Dataset: `a4d5a2173b5b117b08332d5c841b9684b015adf4`
- Dataset documentation: `4b62e97aced087929abd1c3bca251d81f1639c4a`
- Run evidence: `48feabe9b0cf4d825ee61d0384cc4293c216a32f`

### Day 8 outcome

All 100 attack cases were loaded and evaluated by the demo adapter without execution errors. The run evidence was pushed to GitHub and subsequently pulled locally. The local pull fast-forwarded from `4b62e97` to `48feabe` and added `day8-attack-dataset-run-evidence.md`.

---

## Consolidated files created or updated

| Day | Main files |
|---|---|
| Day 5 | `docs/member5/week1/day5-interface-agreement.md` |
| Day 6 | `evaluation_harness.py`, `docs/member5/week2/day6-evaluation-harness-skeleton.md`, `docs/member5/week2/day6-run-evidence.md` |
| Day 7 | `datasets/benign_dataset_v1.json`, `docs/member5/week2/day7-benign-dataset-v1.md`, `docs/member5/week2/day7-benign-dataset-run-evidence.md` |
| Day 8 | `datasets/attack_dataset_v1.json`, `docs/member5/week2/day8-attack-dataset-v1.md`, `docs/member5/week2/day8-attack-dataset-run-evidence.md` |

---

## Important project-wide evaluation limitations

1. The harness currently uses the demo adapter only.
2. No live Member 2 Input Guard adapter or integrated pipeline evaluation is evidenced by these runs.
3. Day 5 cross-member interface approvals remain pending.
4. The current dataset schema and harness verdict vocabulary are binary (`allow` / `block`); the mapping from module-level `suspicious` and Policy Engine actions has not been approved.
5. The observed smoke-test metrics do not establish the frozen project thresholds or release readiness.
6. The datasets are first-version synthetic sets and are not statistically representative or comprehensive benchmarks.

## Next work

- Resolve Day 5 interface questions and obtain explicit cross-member sign-off.
- Confirm how Day 9 bad-output examples should be represented without silently changing the Day 3 schema.
- Agree the Output Guard verdict mapping and a suitable evaluation adapter before claiming live Output Guard performance.
- Continue preserving exact local run output and limitations in separate evidence files.
- Do not claim threshold compliance until a saved run uses the approved live module or integrated pipeline.

---

**Record status:** Day 5 interface documentation prepared with approvals pending; Day 6 harness smoke test completed; Day 7 benign dataset smoke test completed; Day 8 attack dataset smoke test completed.
