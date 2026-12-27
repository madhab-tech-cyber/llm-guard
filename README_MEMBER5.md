# LLM Guard — Member 5 (through Day 35)

Member 5 owns synthetic evaluation datasets, the harness, red-team suite, CI, load tests, metrics dashboard and reporting.

## Quick start

```powershell
python member5_day35.py generate
python -m unittest discover -s tests -v
python member5_day35.py eval --task input --adapter demo --dataset datasets/fast_eval_subset.json
python member5_day35.py dashboard
```

Use `--adapter live` to call the repository's real Input Guard, Output Guard or Policy Engine. Live runs require the complete repository and module dependencies. Input Guard `suspicious` outcomes remain errors until the team approves a binary mapping.

## Evidence and safety

Every evaluation run writes a timestamped folder under `results/` with metadata, aggregate/category metrics and per-case JSONL. All checked-in/generated cases are synthetic. Demo results are harness smoke tests only; they are not guard or production performance.

See [Member 5 Day 35 delivery status](docs/member5/day35-completion-status.md) for the full day-by-day matrix, frozen targets and integration blockers.
