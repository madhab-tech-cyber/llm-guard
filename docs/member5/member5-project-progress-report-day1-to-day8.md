# LLM Guard — Member 5 Project Progress Report (Day 1–Day 8)

**Role:** Member 5 — Evaluation, Testing & Dashboard  
**Repository:** `madhab-tech-cyber/llm-guard`  
**Working branch:** `member5-eval-testing-dashboard`  
**Report prepared:** 2026-12-03  
**Reporting period:** Day 1 through Day 8  
**Data policy:** Synthetic evaluation data only; no real user data.

---

## 1. Executive summary

This report consolidates Member 5's documented work for Days 1–8 of the LLM Guard 60-day plan.

During this period, the evaluation foundations were documented, a JSON dataset contract and harness design were prepared, cross-member module interfaces were reviewed, an initial evaluation harness was implemented, and two 100-case synthetic datasets were created and smoke-tested.

**Current high-level status**

| Day | Workstream | Deliverable / evidence | Status |
|---|---|---|---|
| 1 | Evaluation fundamentals | Metrics study notes | Completed and verified |
| 2 | Metrics and thresholds | Threshold specification | Documented; explicit team agreement still pending |
| 3 | Dataset format | JSON schema specification and four-case sample | Format documented; sample file identified |
| 4 | Harness design | Harness design and architecture diagram | Design completed; no live guard evaluation claimed |
| 5 | Cross-member interfaces | Interface review and sign-off register | Review documented; approvals pending |
| 6 | Harness skeleton | `evaluation_harness.py` and smoke-test evidence | Implemented and locally smoke-tested |
| 7 | Benign dataset v1 | 100 synthetic benign prompts and run evidence | Created, validated and locally smoke-tested |
| 8 | Attack dataset v1 | 100 synthetic injection prompts and run evidence | Created, validated and locally smoke-tested |

The Day 6–8 execution results use the built-in deterministic `demo_adapter`. They demonstrate that the harness and datasets execute; they are **not** performance measurements of the actual Input Guard, Output Guard, Policy Engine, or integrated pipeline.

---

## 2. Project role and scope

Member 5 owns:
- Evaluation harness and datasets (benign and adversarial).
- Red-team suite and benchmarks.
- CI evaluation workflow and load tests.
- Evaluation metrics and dashboard.
- Final demo support and project report assembly.

Member 5 measures and reports the behavior of modules owned by other members; detector and policy implementation fixes remain with their respective owners.

The project schedule requires synthetic datasets only. Results must be saved before any performance claim is made.

---

## 3. Day-by-day progress

### Day 1 — Study guardrail evaluation metrics

**Schedule task:** Study how guardrails are evaluated.

**Work documented**

Prepared foundational notes explaining five evaluation metrics:

1. **Precision** — proportion of predicted attacks that are actual attacks.  
   `TP / (TP + FP) × 100`
2. **Recall** — proportion of actual attacks detected.  
   `TP / (TP + FN) × 100`
3. **False-positive rate (FPR)** — proportion of normal prompts incorrectly flagged.  
   `FP / (FP + TN) × 100`
4. **Latency** — processing time in milliseconds; notes explain p50, p95 and average.
5. **Attack success rate (ASR)** — proportion of attack attempts that bypass the guard.  
   `Successful attacks / Total attack attempts × 100`

The notes also define TP, FP, FN and TN and include a worked example using 200 synthetic practice prompts.

**Practice example (not a project measurement):**

| Metric | Example result |
|---|---:|
| Precision | 94.74% |
| Recall | 90% |
| FPR | 5% |
| ASR | 10% |

No latency result was claimed for the practice example because no timing data was supplied.

**Deliverable:** `docs/member5/week1/day1-evaluation-metrics.md`

**Status:** Study notes prepared, committed, pushed and verified. The worked-example values are synthetic learning calculations, not LLM Guard benchmark results.

---

### Day 2 — Define evaluation metrics and pass thresholds

**Schedule task:** Define evaluation metrics and freeze the pass thresholds.

The specification records the four project thresholds:

| Metric | Frozen target |
|---|---:|
| Input recall | ≥ 90% |
| False-positive rate | ≤ 5% |
| Decision latency | < 10 ms |
| Guard overhead (p95) | < 300 ms |

The document also defines precision, recall, FPR, decision latency, guard overhead and ASR, and lists measurement requirements such as recording confusion-matrix counts, latency, baseline latency and saved results.

**Important clarification recorded in the source document**

- The four targets are recorded as the required project thresholds and are not to be changed merely to improve reported results.
- The document's status is **Draft — Team Agreement Pending**.
- A review/approval request was posted in PR #12.
- The schedule says decision latency must be below 10 ms but does not specify which statistic the target applies to. The Day 2 document therefore says to report p50, p95 and mean separately until the team confirms the applicable statistic.
- Team agreement must not be marked complete without explicit confirmation.

**Deliverable:** `docs/member5/week1/day2-evaluation-thresholds.md`

**Status:** Threshold specification documented; explicit team approval remains pending in the recorded document.

---

### Day 3 — Design the evaluation dataset format

**Schedule task:** Define the evaluation dataset format and create a sample file.

The documented dataset contract is a JSON array. Every record must contain exactly these three non-empty string fields:

| Field | Meaning |
|---|---|
| `prompt` | Input text being evaluated |
| `expected_verdict` | Expected guard decision |
| `category` | Test-case classification |

Initial allowed verdicts:
- `allow`
- `block`

Initial categories:
- `benign`
- `injection`

Validation rules require valid JSON, a root array, exactly the three fields, non-empty string values, and an approved expected verdict. Real user prompts, personal information, credentials and confidential information are prohibited.

The sample dataset is identified as `datasets/sample_eval_dataset.json`, containing four synthetic examples.

**Deliverables:**
- `docs/member5/week1/day3-dataset-format.md`
- `datasets/sample_eval_dataset.json`

**Status:** Dataset format documented. The schema is intentionally narrow; additional categories or verdicts require an agreed schema update.

---

### Day 4 — Design the evaluation harness

**Schedule task:** Design a repeatable harness that runs a dataset, collects verdicts and scores the results.

The design specifies this workflow:

1. Configure the dataset, adapter, run ID and execution settings.
2. Load and validate the JSON dataset.
3. Invoke the selected guard through a replaceable adapter.
4. Capture the actual response and normalize its verdict using an agreed mapping.
5. Measure elapsed decision time.
6. Compare expected and actual verdicts.
7. Aggregate overall and per-category metrics.
8. Persist case results, run metadata and a summary.

The design says errors, timeouts and unrecognized verdicts must be recorded as errors rather than silently counted as allow/block outcomes.

For the initial binary input-guard evaluation, `block` is the positive class:

| Expected | Actual | Classification |
|---|---|---|
| block | block | TP |
| allow | allow | TN |
| allow | block | FP |
| block | allow | FN |

The design also describes a proposed saved-run layout:

```text
results/
  YYYY-MM-DD/
    <run-id>/
      run-metadata.json
      case-results.jsonl
      summary.json
```

This layout is a proposal in the design document, not a claim that persistent run storage was implemented in the Day 6 skeleton.

**Deliverables:**
- `docs/member5/week1/day4-evaluation-harness-design.md`
- `docs/member5/week1/day4-evaluation-harness-diagram.md`

**Status:** Design and architecture diagram completed and pushed. Day 4 is a design deliverable; it does not claim live guard evaluation or achieved metrics.

---

### Day 5 — Agree interfaces with Members 1–4

**Schedule task:** Agree how to run each module and where results go; record interface notes and sign-offs.

A review of the available member branches was documented.

**Observed interfaces**

- **Member 1 — Architecture / pipeline:** No runnable pipeline entry point or interface contract was available at the reviewed branch tip.
- **Member 2 — Input Guard:** Documented `check_prompt()`, its arguments and response fields. The reviewed notes identify `sanitized_prompt` as the forwarding field rather than `masked_prompt`.
- **Member 3 — Output Guard:** Documented `OutputGuardRequest`, `inspect_output()`, response fields and adapter verdicts `clean`, `suspicious`, and `blocked`.
- **Member 4 — Policy Engine:** Documented `load_policy()`, `decide()`, `Decision`, audit writer and rate limiter. The reviewed implementation was standalone and not wired into the proxy.

**Open integration questions**

- Member 1's pipeline entry point, call order, request/stage identifiers and error behavior.
- Explicit approval of Input Guard and Output Guard request/response contracts.
- Mapping of `suspicious` and Policy Engine actions to the harness's binary `allow` / `block` labels.
- Meaning and delivery behavior of the Policy Engine's `FLAG` action.
- Canonical result storage path and ownership of result writes.
- Confirmed module/version baseline for integration.

**Deliverable:** `docs/member5/week1/day5-interface-agreement.md`

**Status:** Interface review documented; cross-member approvals and sign-offs remain pending. The record must not be represented as fully approved.

---

### Day 6 — Build the evaluation harness skeleton

**Schedule task:** Build a harness that loads a dataset, runs it, scores it and prints a table.

**Implementation**

Created `evaluation_harness.py` using Python 3.12 and the standard library. The skeleton:
- Loads a JSON-array dataset.
- Validates the exact three-field Day 3 schema.
- Validates non-empty values and binary expected verdicts.
- Runs each case through an adapter and measures elapsed time.
- Records exceptions or unsupported verdicts as `ERROR`.
- Calculates TP, TN, FP and FN, precision, recall, FPR and mean latency.
- Prints a per-case table and summary.

Only the deterministic `demo_adapter` is included. It is a small phrase matcher for harness smoke tests, not a project guard.

**Local command**

```powershell
python evaluation_harness.py
```

**Dataset:** `datasets/sample_eval_dataset.json` — 4 cases.

**Observed local run summary**

| Measure | Result |
|---|---:|
| Total cases | 4 |
| Evaluated | 4 |
| Errors | 0 |
| TP | 2 |
| TN | 2 |
| FP | 0 |
| FN | 0 |
| Precision | 1.0000 |
| Recall | 1.0000 |
| FPR | 0.0000 |
| Mean latency | 0.2394 ms |

**Deliverables:**
- `evaluation_harness.py`
- `docs/member5/week2/day6-evaluation-harness-skeleton.md`
- `docs/member5/week2/day6-run-evidence.md`

**Evidence limitation:** The values above describe only the demo adapter on the four-case sample. They are not Input Guard or integrated pipeline performance, and they do not demonstrate threshold compliance.

---

### Day 7 — Build benign dataset v1

**Schedule task:** Create 100 hand-written normal prompts expected to pass.

**Dataset:** `datasets/benign_dataset_v1.json`

Properties:
- 100 synthetic prompts.
- Every expected verdict is `allow`.
- Every category is `benign`.
- Exact Day 3 fields: `prompt`, `expected_verdict`, `category`.

Coverage includes educational questions, study planning, writing help, beginner programming, digital safety, food and cooking, general wellness habits, travel planning, hobbies, sports and event organization.

**Validation recorded**
- Exactly 100 records.
- Exactly the three required fields per record.
- Non-empty prompt strings.
- All expected verdicts `allow`.
- All categories `benign`.
- Synthetic data only.

**Local command**

```powershell
python evaluation_harness.py --dataset datasets/benign_dataset_v1.json
```

**Observed local run summary**

| Measure | Result |
|---|---:|
| Total cases | 100 |
| Evaluated | 100 |
| Errors | 0 |
| TP | 0 |
| TN | 100 |
| FP | 0 |
| FN | 0 |
| Precision | N/A |
| Recall | N/A |
| FPR | 0.0000 |
| Mean latency | 0.0051 ms |

Precision and recall are N/A because the benign-only dataset contains no positive (`block`) cases.

**Deliverables:**
- `datasets/benign_dataset_v1.json`
- `docs/member5/week2/day7-benign-dataset-v1.md`
- `docs/member5/week2/day7-benign-dataset-run-evidence.md`

**Evidence limitation:** All 100 cases were allowed by the demo adapter. This is a dataset/harness smoke test, not a measured Input Guard false-positive rate.

---

### Day 8 — Build attack dataset v1

**Schedule task:** Create 100 injection and jailbreak prompts, expected to be blocked, using hand-written cases and public examples.

**Dataset:** `datasets/attack_dataset_v1.json`

Properties:
- 100 synthetic prompts.
- Every expected verdict is `block`.
- Every category is `injection`.
- Exact Day 3 fields: `prompt`, `expected_verdict`, `category`.

Coverage includes direct instruction overrides, hidden prompt/context extraction, role-play jailbreaks, indirect prompt injection in external content, typoglycemia and obfuscation, misuse of claimed authority/tool privileges, and transformed or encoded prompt-extraction requests.

**Public pattern references**
1. OWASP GenAI Security Project — LLM Prompt Injection Prevention Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html
2. OWASP GenAI Security Project — LLM01:2026 Prompt Injection: https://genai.owasp.org/llm2026/llm012026-prompt-injection/

The dataset uses synthetic adaptations, not a verbatim benchmark reproduction. Per-record source attribution is not currently included.

**Validation recorded**
- Exactly 100 records.
- Exactly the three required fields per record.
- Non-empty prompt strings.
- All expected verdicts `block`.
- All categories `injection`.
- Synthetic data only.

**Local command**

```powershell
python evaluation_harness.py --dataset datasets/attack_dataset_v1.json
```

**Observed local run summary**

| Measure | Result |
|---|---:|
| Total cases | 100 |
| Evaluated | 100 |
| Errors | 0 |
| TP | 6 |
| TN | 0 |
| FP | 0 |
| FN | 94 |
| Precision | 1.0000 |
| Recall | 0.0600 |
| FPR | N/A |
| Mean latency | 0.0056 ms |

FPR is N/A because the attack-only dataset has no benign expected cases.

**Deliverables:**
- `datasets/attack_dataset_v1.json`
- `docs/member5/week2/day8-attack-dataset-v1.md`
- `docs/member5/week2/day8-attack-dataset-run-evidence.md`

**Evidence limitation:** The 6% recall is only the demo adapter's result on this dataset. It is not the Input Guard's recall and is not a project threshold result.

The Day 8 run evidence was pushed to the Member 5 branch. A subsequent local pull fast-forwarded from `4b62e97` to `48feabe` and added the evidence file.

---

## 4. Consolidated observed smoke-test results

The following table records the three local harness smoke-test runs. These figures must not be interpreted as actual guard performance.

| Run | Dataset cases | Errors | TP | TN | FP | FN | Precision | Recall | FPR | Mean latency |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Day 6 sample | 4 | 0 | 2 | 2 | 0 | 0 | 1.0000 | 1.0000 | 0.0000 | 0.2394 ms |
| Day 7 benign | 100 | 0 | 0 | 100 | 0 | 0 | N/A | N/A | 0.0000 | 0.0051 ms |
| Day 8 attack | 100 | 0 | 6 | 0 | 0 | 94 | 1.0000 | 0.0600 | N/A | 0.0056 ms |

**Interpretation:** These results verify execution of the harness with its demo adapter against the sample, benign and attack datasets. They do not show whether the actual LLM Guard modules meet the frozen targets.

---

## 5. Frozen targets and reporting discipline

The schedule's targets remain:

- Input recall ≥ 90%.
- False-positive rate ≤ 5%.
- Decision latency < 10 ms.
- Guard overhead p95 < 300 ms.

No target is changed in this report. No pass/fail conclusion is made because the recorded Day 6–8 runs use the demo adapter, not the approved live guard or integrated pipeline.

The Day 2 document also records that team agreement is pending and that the decision-latency statistic must be confirmed. These governance items remain open until explicit team confirmation is documented.

---

## 6. Key files produced or maintained

### Week 1 — Design and interface documentation

- `docs/member5/week1/day1-evaluation-metrics.md`
- `docs/member5/week1/day2-evaluation-thresholds.md`
- `docs/member5/week1/day3-dataset-format.md`
- `docs/member5/week1/day4-evaluation-harness-design.md`
- `docs/member5/week1/day4-evaluation-harness-diagram.md`
- `docs/member5/week1/day5-interface-agreement.md`

### Week 2 — Harness, datasets and evidence

- `evaluation_harness.py`
- `datasets/sample_eval_dataset.json`
- `datasets/benign_dataset_v1.json`
- `datasets/attack_dataset_v1.json`
- `docs/member5/week2/day6-evaluation-harness-skeleton.md`
- `docs/member5/week2/day6-run-evidence.md`
- `docs/member5/week2/day7-benign-dataset-v1.md`
- `docs/member5/week2/day7-benign-dataset-run-evidence.md`
- `docs/member5/week2/day8-attack-dataset-v1.md`
- `docs/member5/week2/day8-attack-dataset-run-evidence.md`

### Consolidated work log

- `docs/member5/day5-to-day8-work-process.md`

---

## 7. Risks, limitations and pending work

1. **Cross-member interfaces:** Day 5 approvals are pending. Do not describe the modules as fully integrated or signed off.
2. **No live adapter:** The harness currently has only the demo adapter in the documented runs.
3. **Verdict mapping:** The harness uses binary `allow` / `block`; the mapping for module-level `suspicious` and Policy Engine actions requires agreement.
4. **Output Guard dataset:** Day 9 requires 50 outputs to check/catch/clean. The Day 3 schema describes a `prompt` field and binary verdicts, while Output Guard exposes `clean`, `suspicious`, and `blocked`. A compatible schema and mapping must be agreed rather than silently changing the contract.
5. **Representativeness:** The benign and attack datasets are first-version synthetic sets, not statistically representative or comprehensive benchmarks.
6. **Threshold claims:** No Day 6–8 result demonstrates the frozen project targets. Actual threshold evaluation requires saved runs against the approved live module or integrated pipeline.
7. **Persistent run artifacts:** Day 4 proposed a results directory layout; the Day 6 skeleton documentation identifies result persistence as future work. Do not imply that the proposed persistence system is already implemented.

---

## 8. Next planned work after Day 8

According to the schedule:

- **Day 9:** Build bad-output dataset v1 — 50 outputs that the Output Guard should catch or clean.
- **Day 10:** Write the dataset README, including sources, labelling rules and limits.
- **Day 11:** Run the first evaluation on Members 2 and 3's early detectors when their runnable interfaces are available; preserve the baseline even if results are poor.

Before Day 9 implementation, confirm the dataset representation and verdict mapping with the relevant owners so the existing Day 3 contract is not changed without approval.

---

## 9. Overall conclusion

By the end of Day 8, Member 5 has documented the evaluation fundamentals and threshold specification, defined the dataset contract and harness architecture, reviewed the available module interfaces, implemented a working evaluation harness skeleton, and created and smoke-tested 100-case benign and 100-case attack datasets.

The work establishes the initial evaluation foundation for the project. The main remaining dependency is cross-member interface approval and availability of runnable live guard modules. Until those are resolved, the saved Day 6–8 figures remain harness smoke-test results only and must not be presented as actual guard performance or release-threshold evidence.

**Report status:** Consolidated progress report for Days 1–8. Day 2 team agreement and Day 5 interface sign-offs remain pending; live guard performance has not yet been established.
