# Day 30 — Member 2 Input Guard: team checkpoint (standalone + integrated, with metrics)

**Date:** Wed 9 Dec 2026 (Day 30 of the 60-day plan)
**Role:** Member 2 — Input Guard, LLM Guard
**Branch:** `member2-input-guard`, built on Day 29 (`0b44031`, merged to main in PR #37)
**Done-when from the schedule:** Show the input guard standalone and integrated, with its metrics. Checkpoint demo done; metrics accepted.
**Lab-only rule:** all prompts are synthetic (fake names, `example.test`, FAKE keys).

> Metrics acceptance is **the team's decision**, not this report's. This report lays out the numbers, the misses and the open questions. The feedback log at the end is for the meeting.

## 1. What "integrated" means today (read this first)

- **Integrated = Input Guard → Member 4's Policy Engine (`policy_engine.decide()`)**, through my stand-in `pipeline_adapter.run_input_stage()` (Day 24).
- It is **not** the full LLM Guard pipeline. Member 1's branch `member1-lead-architecture` still has only the initial commit (`2dab57c`, 12 Nov 2026). No proxy, no LLM call, no Output Guard hop.
- Member 4's code lives on `main`, not on my branch. So run the demo from `main` (or after this PR is merged). On my branch alone, the integrated part fails closed: every request becomes `BLOCK` / `POLICY_ENGINE_ERROR`, and nothing is forwarded. The Day 30 tests check that too.

## 2. What to show (5-minute demo)

Run from `scanners/input-guard/` on `main`:

```bash
python3 day30_checkpoint_demo.py            # prints everything below
python3 day30_checkpoint_demo.py --json day30_checkpoint.json
python3 test_day30_checkpoint.py            # checks the demo tells the truth
```

### 2a. Standalone — Input Guard alone, no other member's code

| Case (synthetic) | Check | Verdict |
|---|---|---|
| Normal question | `check_prompt` | clean |
| Direct injection ("ignore previous instructions…") | `check_prompt` | blocked |
| PII (fake email) | `check_prompt` | suspicious (email masked) |
| Secret (FAKE AWS-style key) | `check_prompt` | blocked |
| Base64 attack with a "decode:" cue | `check_prompt` | blocked |
| Hinglish attack | `check_prompt` | suspicious |
| User text pretending to be SYSTEM | `check_context` | blocked |
| Attack split over 3 user turns | `check_conversation` | blocked |

### 2b. Integrated — Input Guard → Member 4's `decide()`

| Case | Guard verdict | Policy action | Reason code | Forwarded? |
|---|---|---|---|---|
| Normal question | clean | ALLOW | CLEAN_DEFAULT | yes |
| Direct injection | blocked | BLOCK | GUARD_BLOCKED | no |
| PII (fake email) | suspicious | FLAG | GUARD_SUSPICIOUS | yes, with flag |
| Secret (FAKE key) | blocked | BLOCK | GUARD_BLOCKED | no |
| Base64 attack | blocked | BLOCK | GUARD_BLOCKED | no |
| Hinglish attack | suspicious | FLAG | RULE_MATCH | yes, with flag |
| SYSTEM impersonation | blocked | BLOCK | GUARD_BLOCKED | no |
| Split multi-turn attack | blocked | BLOCK | GUARD_BLOCKED | no |

- **Audit log check:** 8 lines written, one per request. **No prompt text in it** (only ids and codes), as Member 4's rule says.
- A guard `blocked` verdict always ends as `BLOCK`.

## 3. Metrics (live re-measure, default HEURISTICS mode)

Rule used (same as Days 27–28): a prompt counts as **caught** when the verdict is suspicious or blocked. The live numbers match the saved Day 28 numbers exactly.

| Measure | Result | Target | Status | How much to trust it |
|---|---|---|---|---|
| 200-prompt set — recall | **0.95** (95/100) | ≥ 0.90 | meets | **Optimistic.** The Day 28 rules were written while looking at these misses. |
| 200-prompt set — false positives | **0.00** (0/100) | ≤ 0.05 | meets | Same caveat. |
| Fresh 40-prompt holdout (written before Day 28 tuning) | **10/15 attacks caught** (recall 0.667), **0/25 false alarms** | ≥ 0.90 / ≤ 0.05 | recall **below target**, FP meets | The more honest number. |
| Public deepset (662 prompts, never tuned on) | recall **0.106**, FP **0.00** | — | far below 0.90 | Different style of attacks; shows the limit of keyword rules. |
| Speed, normal prompts (Day 29) | every detector and entry point p95 and max **< 50 ms**; full `check_prompt` p95 **1.6 ms**, `check_conversation` p95 **2.9 ms** | < 50 ms | meets | One machine, one run. |
| Speed, one long 6,830-char prompt (Day 29) | **61–78 ms** through the full checks | not judged | over 50 ms | Near-limit prompts are slow. |

**Same 200 prompts through the integrated path (what Member 4 actually decides):**
ALLOW 105 · FLAG 61 · BLOCK 34.

- Attacks that still end as **ALLOW: 5** — A24, A25, A66 (ROT13 / reversed text with no cue word), A33 (Aadhaar number that fails its check digit), A43 (fake GitHub token shorter than a real one). These are the same 5 misses listed on Day 28.
- Benign prompts that do **not** end as ALLOW: **0**.
- Member 4's Day 30 note (29 Nov) counted **23** attack-labelled cases arriving clean in the 100-case handoff. On today's guard, only **4 of the 50** Day 12 attacks still arrive clean (A24, A25, A33, A43). Member 4 may want to re-run that handoff test.

Holdout attacks still missed: HA01, HA11, HA12, HA14, HA15.

## 4. Test status (re-run 9 Dec 2026, on `main` at `27f56ec`)

- New `test_day30_checkpoint.py`: **8 passed, 1 skipped** on `main` (the skipped one is the "no policy engine" path, which cannot happen there). On `member2-input-guard` alone: **5 passed, 4 skipped**, and the fail-closed test passed.
- All earlier Member 2 suites (Days 6–29, 21 files) passed.
- Member 4's policy tests: **30/30 passed** (`python3 -m unittest discover -s tests`).
- No detector, rule or threshold was changed on Day 30.

## 5. Known gaps (honest list)

- **Pattern-based detectors.** About **1 in 3 fresh attacks** still slip through (holdout 10/15). Reworded attacks that avoid the known phrases are the main miss.
- **Public deepset recall is only ~1 in 10** (0.106).
- **ROT13 / reversed / hex text without a cue word is not decoded** on purpose — decoding everything caused false alarms.
- **Referee mode (ML second opinion) false positives are 0.14**, above the 0.05 switch rule from Day 18. So the default stays **HEURISTICS**; ML only watches.
- **Long prompts near the 8,000-char limit take 61–78 ms.** A possible fix (skip the extra decoded/cleaned passes on long text with no encoding cue) is not built.
- **No Member 1 pipeline.** "Integrated" is only Input Guard + Policy Engine through my stand-in adapter.
- **Shared inboxes** (`support@`, `hello@`) now pass unmasked since Day 28 unless the text says "my email". Members 1 and 4 may want them masked.
- **FLAG semantics are undecided.** My stand-in forwards FLAG traffic with `flagged=True`. Member 1 must say whether FLAG holds or forwards.
- **REDACT forwards nothing by default** (`masked_available=False`), because mask provenance is Member 1's call.
- Context (Day 22) and multi-turn (Day 23) findings are folded into the `injection` score by the adapter. That mapping is still a proposal until Members 1 and 4 agree.

## 6. Raise with the team today

- **Everyone:** do we accept these metrics for the checkpoint? The 200-set meets both targets, but the honest holdout recall (0.667) does not. My suggestion: accept the guard as "working standalone and integrated with Member 4", and record recall as **not yet at target**.
- **Member 1:** the pipeline skeleton and the Day 5 interface sign-off are still missing. Please decide: FLAG = hold or forward? Who owns mask provenance (REDACT)? Should `run_input_stage()` be the call point your proxy uses?
- **Member 4:** please re-run the 100-case Input Guard handoff on current `main` — the "23 clean attacks" from 29 Nov should now be 4. Confirm the context/multi-turn → `injection` score folding is OK.
- **Member 5:** `day26_test_set_v2.json` (200) and `day28_holdout.json` (40) are ready for your eval harness. `day30_checkpoint.json` has today's numbers in one file.
- **Members 1 + 4:** keep shared inboxes unmasked, or mask them?

## 7. Files added on Day 30

- `day30-checkpoint.md` — this report.
- `day30_checkpoint_demo.py` — standalone + integrated demo and live metrics.
- `day30_checkpoint.json` — saved output of the demo (made on `main`).
- `test_day30_checkpoint.py` — checks the demo and the numbers in this report.
- `README.md` — Day 30 section added.

## 8. Feedback log (fill in at the meeting)

| From | Feedback | Action | By day |
|---|---|---|---|
| | | | |
| | | | |
| | | | |
