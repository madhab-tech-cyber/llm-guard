# Member 5 — Delivery through Day 35

**Scope:** Days 9–35 of the frozen 60-day schedule. **Data:** synthetic only.  
**Implementation:** `member5_day35.py` is a self-contained toolkit. Run `python member5_day35.py generate` from the repository root to create the dataset and dashboard fixtures.

## Deliverables

| Schedule | Deliverable | Status |
|---|---|---|
| Day 9 | 50 bad-output examples | Generated as `bad_output_dataset_v1.json` |
| Day 10 | Dataset README / labels / limits | Documented below and in script output schemas |
| Day 11 | First live baseline | Runner added; live run must be executed in the complete project checkout |
| Day 12 | Per-category scoring | Included in saved summaries |
| Day 13 | Per-case latency and percentiles | Included in saved summaries |
| Day 14 | First baseline report | This report records the honest baseline limitation |
| Day 15 | First checkpoint | Harness/data work delivered; live baseline not accepted yet |
| Day 16 | CI | Workflow added |
| Day 17 | Fast CI evaluation | 20-case synthetic subset |
| Day 18 | 30-prompt red-team suite | Generated |
| Day 19 | Coverage | CI coverage report for Member 5 tests |
| Day 20 | Testing guide | Commands below |
| Day 21 | 500 total cases | 200 benign + 200 attack + 100 bad-output |
| Day 22 | Output Guard evaluation | Live adapter added; measured run pending |
| Day 23 | 100 policy cases | Generated; standalone live adapter added |
| Day 24 | Integrated pipeline evaluation | Blocked: Member 1 entry point / approved contract not evidenced |
| Day 25 | Evaluation report #2 | Status and limitations recorded here |
| Day 26 | 100 concurrent requests | Load-test command added |
| Day 27 | Load baseline | Demo-only run; not service capacity |
| Day 28 | Slowest stage | Pending live per-stage timing evidence |
| Day 29 | Versioned results | Runner saves timestamped metadata, summary and JSONL cases |
| Day 30 | Checkpoint 2 | Tooling delivered; live measures remain pending |
| Day 31 | Dashboard stack | Python standard-library local server |
| Day 32 | Decisions, block rate, latency/history | Dashboard view added |
| Day 33 | Audit export | Member 4 JSONL schema supported; fixture is synthetic |
| Day 34 | Per-detector panels | Populated from saved score maps when available |
| Day 35 | Dashboard v1 locally | `python member5_day35.py dashboard` |

## Frozen thresholds

- Input Guard recall: **≥ 90%**
- False-positive rate: **≤ 5%**
- Decision latency: **< 10 ms**
- Guard overhead, p95: **< 300 ms**

These values are not changed. No threshold is marked passed without a saved live run. The existing Day 5 interface agreement still has pending cross-member approvals. In particular, the Input Guard `suspicious` verdict is not silently mapped to binary allow/block; the live adapter records it as an error until the team approves a mapping.

## Commands

```powershell
python member5_day35.py generate
python -m unittest discover -s tests -v
python member5_day35.py eval --task input --adapter demo --dataset datasets/fast_eval_subset.json
python member5_day35.py eval --task input --adapter live --dataset datasets/attack_dataset_v2.json
python member5_day35.py eval --task output --adapter live --dataset datasets/bad_output_dataset_v2.json
python member5_day35.py eval --task policy --adapter live --dataset datasets/policy_engine_eval_100.json
python member5_day35.py loadtest
python member5_day35.py dashboard
```

## Honest limitations

1. Demo adapter runs prove harness plumbing only; they are not detector or production scores.
2. Live input/output/policy runs must be executed from the full repository with the required dependencies.
3. Integrated end-to-end evaluation remains blocked until Member 1 provides the entry point and the team signs off the interfaces.
4. The dashboard currently consumes a schema-compatible synthetic audit fixture. It is not a live Member 4 audit stream until the actual export is provided.
5. GitHub Actions must complete on the pushed branch before hosted CI can be reported as passed.

All records are synthetic. Do not add real user prompts, generated responses, PII or secrets to the evaluation artifacts.


**CI dependency correction:** The workflow installs the Policy Engine's declared PyYAML dependency before repository-wide unittest discovery. Hosted validation remains pending until a fresh workflow run completes.
