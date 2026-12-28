# Member 5 — Days 59–60 release sign-off and v0.1 handoff

**Scope:** Member 5 — Evaluation, Testing & Dashboard  
**Release candidate:** `v0.1` (experimental synthetic-data lab release only)  
**Safety boundary:** no real prompts, outputs, secrets or personal data; no production-readiness claim.

## Day 59 — release sign-off

Day 59 is a review decision, not a code-only milestone. The release remains blocked until the following evidence is saved:

- [ ] Day 58 readiness report exists and says `PASS`; link the full-test and full-eval workflow runs and the live-adapter run IDs.
- [ ] Integrated pipeline owner confirms the exact release-candidate commit.
- [ ] Members 1–4 have each recorded an explicit approval or a specific blocking reason.
- [ ] Whole-team review is recorded; all blockers have an owner and disposition.
- [ ] Final report and curated synthetic demo dataset have recorded SHA-256 hashes.
- [ ] No unresolved critical/high-severity issue is hidden or silently accepted.
- [ ] Release classification remains experimental; not production approved.

Create `results/team-release-signoff.json` from actual team responses:

```json
{
  "release_candidate_commit": "<40-character-reviewed-commit-sha>",
  "owner_signoffs": {
    "member1": "pending",
    "member2": "pending",
    "member3": "pending",
    "member4": "pending"
  },
  "whole_team_review": "pending",
  "unresolved_blockers": ["<list each blocker, owner and disposition>"]
}
```

Do not replace pending values with approved unless the named owner explicitly approves. An unanswered request is pending, not approval.

## Day 60 — final demo, report and repository tag

- [ ] Run the final demo on the exact reviewed commit using only the curated synthetic dataset.
- [ ] Record the timed rehearsal (7–9 minutes), run ID, commit SHA, issue review and Member 1's explicit approval in `results/final-demo-rehearsal.json`.
- [ ] Publish the completed report as `docs/member5/final-project-report.md`; remove every evidence placeholder only after attaching its supporting run or review.
- [ ] Record the report path and SHA-256 in `results/final-report-evidence.json`.
- [ ] Record the curated dataset path, SHA-256 and `data_classification: synthetic` in `results/demo-dataset-evidence.json`.
- [ ] Run the final release gate below and review every check.
- [ ] Only if the result is `READY_TO_TAG`, create annotated tag `v0.1` on the exact reviewed commit and verify the tag points to that SHA.
- [ ] Attach the final report, demo evidence, CI links and known limitations to the release notes.

## Gate command

```powershell
python -m unittest discover -s tests -p "test_member5_*.py" -v
python member5_final_release_gate.py
```

The gate writes `results/day60-release-readiness.json`. It requires the Day 58 gate to pass, a complete timed rehearsal, a hash-verified final report, a hash-verified synthetic dataset, explicit approvals from Members 1–4, whole-team review and an empty unresolved-blockers list. It also checks that the sign-off commit matches the rehearsal commit.

A `BLOCKED` result is an expected and honest outcome when evidence is missing. `READY_TO_TAG` is permission to perform a final human review; the script does not create a Git tag.

## Manual tag procedure (only after READY_TO_TAG)

```powershell
git status --short
git rev-parse HEAD
git tag -a v0.1 <reviewed-commit-sha> -m "LLM Guard v0.1 - experimental synthetic lab release"
git show v0.1 --no-patch
git push origin v0.1
```

Verify the tag target equals the reviewed commit. Do not tag a dirty or different checkout. Do not describe this lab release as production approved.

## Current disposition at authoring time

- The Day 58 evidence gate and Member 5 validation workflow are merged.
- The merged-commit Member 5 validation and Day 35 synthetic evaluation workflows completed successfully.
- These workflow results do not supply the full integrated live evaluation, team approvals, final timed rehearsal or completed final report.
- Therefore Day 59 sign-off and Day 60 tag remain **pending** until the required artifacts are produced by the responsible owners.
