# Member 5 — Live pipeline evaluation runner

## Why this runner exists

The Day 35 runner's legacy input adapter called `check_prompt()` directly. Member 2's reviewed interface agreement requires the integration boundary `run_input_stage()`, which combines Input Guard and Policy Engine and returns the native guard verdict, policy action, audit status, forwarding state and FLAG marker.

`member5_integrated_eval.py` is the contract-aware live runner. It does not change Member 2, 3 or 4 modules.

## Commands

Generate the synthetic fixtures if they are not present:

```powershell
python member5_day35.py generate
```

Run each live adapter:

```powershell
python member5_integrated_eval.py --task input --dataset datasets/benign_dataset_v2.json
python member5_integrated_eval.py --task input --dataset datasets/attack_dataset_v2.json
python member5_integrated_eval.py --task output --dataset datasets/bad_output_dataset_v2.json
python member5_integrated_eval.py --task policy --dataset datasets/policy_engine_eval_100.json
```

Each run writes `metadata.json`, `summary.json`, `case-results.jsonl` and the minimized policy audit file under `results/<run-id>/`. Metadata identifies the adapter as `live` and the data as `synthetic`, matching the Day 58 evidence gate.

## Scoring and safety rules

- Input Guard's `clean` and `blocked` verdicts are represented as `allow` and `block` for the existing binary-labelled dataset.
- `suspicious` remains `suspicious` with outcome `UNMAPPED`; it is not silently assigned to allow or block.
- Policy `action`, `flagged`, `forward_present`, `reason_code`, `rule_id` and `audit_ok` are retained separately.
- The current adapter's FLAG forwarding is recorded as observed behavior, not an approved delivery policy.
- Output Guard's clean/suspicious/blocked verdicts are mapped to the output dataset's clean/redact/block labels as already documented in the interface agreement.
- Execution exceptions remain visible as ERROR records; they are never counted as correct.
- Guard-overhead p95 is explicitly `null` and marked `not_measured`. End-to-end latency is measured, but this runner does not claim that it isolates overhead. The Day 58 gate must remain blocked until a valid overhead measurement is added.

All datasets and audit records must remain synthetic. Do not put real prompts, outputs, secrets or personal data into the results folder.
