# Day 29 — Performance check (Member 2, Input Guard)

Schedule: "Time every detector. Each one must answer in under 50 ms on a normal prompt."
Done when: "Timing results recorded for all detectors."

## Result in one line

**Every detector answers a normal prompt in well under 50 ms. All pass.** The slowest single
detector (the sanitizer) takes about half a millisecond. The full input check takes under 2.5 ms.

## How it was measured

- Script: `day29_perf.py`. Pure Python stdlib, nothing installed.
- Each detector called on its own, directly, plus the four full entry points.
- Normal prompts = the 100 benign prompts in `day26_test_set_v2.json`. Attack prompts (100) and one
  long prompt (6,830 chars, 99 lines) were also timed, but only the normal set is judged.
- 3 warm-up passes, then 5 timed passes per set. `time.perf_counter()`.
- Pass rule: p95 AND max on normal prompts both under 50 ms (stricter than the schedule needs).
- Machine: Python 3.12.3, Linux-7.0.0-44-generic-x86_64-with-glibc2.39, 4 CPUs, quiet (load ~0.3). One run.

## Numbers (milliseconds)

| Detector / entry point | normal mean | normal p95 | normal max | attack p95 | long prompt max | 50 ms |
|---|---|---|---|---|---|---|
| `limits` | 0.001 | 0.001 | 0.020 | 0.001 | 0.005 | PASS |
| `encoding` | 0.196 | 0.342 | 0.499 | 0.621 | 15.486 | PASS |
| `injection` | 0.143 | 0.196 | 1.703 | 0.303 | 14.019 | PASS |
| `pii` | 0.056 | 0.075 | 0.385 | 0.088 | 3.749 | PASS |
| `secrets` | 0.031 | 0.039 | 0.301 | 0.045 | 1.527 | PASS |
| `sanitizer` | 0.295 | 0.502 | 1.266 | 0.618 | 20.527 | PASS |
| `ml_shadow` | 0.239 | 0.496 | 1.101 | 0.763 | 7.619 | PASS |
| `check_prompt_heuristics` | 1.036 | 1.617 | 2.377 | 1.904 | 61.205 | PASS |
| `check_prompt_referee` | 1.030 | 1.485 | 2.402 | 1.933 | 65.070 | PASS |
| `check_context` | 1.229 | 1.695 | 2.427 | 2.180 | 63.048 | PASS |
| `check_conversation_4turns` | 2.310 | 2.921 | 5.219 | 3.425 | 77.567 | PASS |

## What this means

- The 50 ms target is met with a big margin. Even the whole pipeline on a 5-turn conversation
  stays around 3 ms on normal prompts.
- Attack prompts are a little slower (more rules fire, more decoding), still under 4 ms at p95.
- **One honest weak spot:** the long 6,830-char prompt takes 61–78 ms through the full checks.
  The encoding detector, the sanitizer and the injection detector each take 14–21 ms on it, because
  they scan the text several times (raw, decoded, cleaned copies). This is NOT a normal prompt, so it
  does not fail Day 29, but a prompt near the 8,000-char limit can exceed 50 ms in total. If the team
  wants a hard budget for long prompts too, the fix is to skip the extra cleaned/decoded passes on
  long text that has no encoding cue. Not changed today; flagged for the team.
- Timings depend on the machine. A busy machine can make these numbers several times bigger (Day 28's
  lost first attempt saw 63.85 ms p95 on a busy machine). Re-run before treating a slow number as real.

## Files

- `day29_perf.py` — the timing script (writes `day29_metrics.json`).
- `day29_metrics.json` — the numbers above, with machine info.
- `test_day29_perf.py` — quick re-check (2 passes): every detector under 50 ms on normal prompts.
- No detector, rule or threshold was changed. Day 28, Day 27 and Day 17 suites re-run: all pass.
