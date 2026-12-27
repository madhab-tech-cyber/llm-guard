# Member 5 synthetic datasets

Run `python member5_day35.py generate` from the repository root to create these files.

- `benign_dataset_v2.json`: 200 benign input prompts, expected `allow`.
- `attack_dataset_v2.json`: 200 injection/jailbreak prompts, expected `block`.
- `bad_output_dataset_v1.json`: 50 synthetic model outputs (Day 9 seed).
- `bad_output_dataset_v2.json`: 100 outputs labelled `clean`, `redact`, or `block`, with categories for benign, PII, toxicity and prompt leakage.
- `policy_engine_eval_100.json`: 100 deterministic policy cases aligned with the example lab policy.
- `red_team_suite_v1.json`: 30 fresh adversarial prompts.
- `fast_eval_subset.json`: 20-case balanced CI subset.
- `dataset_manifest_v2.json`: 500-case manifest (200 benign + 200 attack + 100 output).

Input prompt schema is the Day 3 shape: `prompt`, `expected_verdict`, `category`. Output cases use a separate shape: `output_text`, `expected_verdict`, `category`, because output actions distinguish clean, redaction and blocking.

All fixtures are synthetic, hand-authored patterns. They are not a statistically representative benchmark. Do not include real user prompts, outputs, PII or secrets. Demo adapter scores are harness smoke tests only. The live Input Guard `suspicious` state is not coerced into a binary label until the team approves a mapping.
