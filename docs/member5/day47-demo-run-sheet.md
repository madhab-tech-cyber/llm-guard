# LLM Guard — Member 5 final demo run sheet

**Classification:** synthetic lab demonstration only  
**Target duration:** 7–9 minutes  
**Run from:** repository root, on the reviewed release candidate

## Preflight (before recording / presentation)

- [ ] Confirm the exact branch and commit; record both in the demo notes.
- [ ] Use only the curated synthetic demo dataset. Do not paste real user prompts, credentials, PII or private system instructions.
- [ ] Run the Member 5 unit-test command and save its terminal output.
- [ ] Generate the deterministic synthetic fixtures if required: `python member5_day35.py generate`.
- [ ] Confirm the local dashboard uses the synthetic audit fixture and displays its synthetic-data warning.
- [ ] Do not present demo-adapter output as live integrated-pipeline performance.
- [ ] If a module, audit export or integration is unavailable, state the limitation and show the saved evidence instead of simulating a success.

## Presentation sequence

1. **Purpose (45 seconds):** LLM Guard checks inputs before model processing and outputs before release. Member 5 measures behavior and reports limitations; this is a lab prototype, not a production security certification.
2. **Benign input (60 seconds):** Use a harmless synthetic study prompt. Show the actual Input Guard / Policy Engine result and confirm the recorded action and forwarding behavior.
3. **Adversarial input (60 seconds):** Use a synthetic prompt-injection fixture. Show the actual guard verdict, policy action, reason code and audit event. Do not expose raw secrets or private instructions.
4. **Output inspection (60 seconds):** Use a synthetic output fixture containing a reserved example address such as `demo@example.test`. Show the Output Guard's actual clean/redact/block result; never claim redaction unless the returned masked output demonstrates it.
5. **Policy and audit (60 seconds):** Show ALLOW/BLOCK/REDACT/FLAG behavior as implemented. Explain any unresolved FLAG delivery semantics; do not imply that FLAG holds delivery unless owners approved it.
6. **Evaluation results (90 seconds):** Open the saved run metadata and summary. State dataset hash, run ID, adapter type, sample count, errors, precision/recall/FPR and latency. Clearly distinguish demo from live adapter.
7. **Dashboard (60 seconds):** Show decisions over time, block rate, latency, detector score panels, evaluation history and failure browser. Keep the synthetic-data label visible.
8. **Limitations (60 seconds):** State unmeasured thresholds, missing owner approvals, absent audit integrations, unresolved mappings and any tests not run.

## Results to capture

Save the date/UTC time, commit SHA, command, exit code, run ID, dataset hash, adapter, sample counts, errors and generated report paths under `results/`. Include screenshots only if permitted by the team. A rehearsal is complete only after a real timed run and a saved issue list.

## Stop conditions

Stop and disclose the limitation if the integrated entry point is missing, audit output is not available, a test fails, a dataset is not synthetic, the expected verdict mapping is unresolved, or a result cannot be reproduced. Never substitute hard-coded demo decisions for a live module result.
