# Member 5 testing guide

Run all commands from the repository root using Python 3.12.

## Generate fixtures
```powershell
python member5_day35.py generate
```

This creates 500 input/output evaluation cases, 100 policy cases, 30 red-team prompts, a 20-case CI subset and a minimized synthetic audit export.

## Test and evaluate
```powershell
python -m unittest discover -s tests -v
python member5_day35.py eval --task input --adapter demo --dataset datasets/fast_eval_subset.json
python member5_day35.py eval --task input --adapter live --dataset datasets/attack_dataset_v2.json
python member5_day35.py eval --task output --adapter live --dataset datasets/bad_output_dataset_v2.json
python member5_day35.py eval --task policy --adapter live --dataset datasets/policy_engine_eval_100.json
```

The demo adapter validates the harness only. The live adapter imports the actual guard modules. Input Guard `suspicious` outcomes remain explicit errors until the team approves a binary mapping.

## Load test and dashboard
```powershell
python member5_day35.py loadtest
python member5_day35.py dashboard
```

Open `http://127.0.0.1:8765`. The dashboard labels fixture data as synthetic demo data.

## Result and data policy
Runs are saved under timestamped `results/` folders with metadata, aggregate/category summary and per-case JSONL. Never put real user prompts, outputs, PII, credentials or raw scanner reasons in shared evaluation or audit files. Demo scores are not detector or production performance.
