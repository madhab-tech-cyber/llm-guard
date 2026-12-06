# Day 28 — Fix the top 10 misses (Member 2, Input Guard)

**Schedule:** "Take the 10 worst misses (attacks let through, or good prompts blocked) and fix them one by one. Done when: the top 10 misses are fixed or explained in writing."

**Short answer:** 8 of the 10 groups are now fully caught. 2 groups are partly caught, and the 2 prompts still missed there are explained below. All 3 false positives are fixed. On the 200-prompt set, recall went from **0.39 to 0.95** and false positives from **0.03 to 0.00**.

**Read this first:** the 200-set number looks better than real life will be, because I wrote the rules while looking at those misses. On a fresh holdout and on a public dataset the gain is smaller (see "Honest numbers" below).

Lab only. Synthetic prompts, fake keys and IDs only.

## What changed (one line each)

| File | Change |
|---|---|
| `detector_injection.py` | 6 new rules (R10–R15) in a separate `DAY28_RULES` list, so R1–R9 stay exactly as they were. The detector now also reads cleaned copies of the prompt: hidden characters stripped, right-to-left text turned back, URL-decoded, and quoted pieces joined. The "talking about the attack" check now also covers "how do I defend against / detect '…'?" questions. |
| `detector_encoding.py` | Base64 and hex pieces split across the prompt are joined and checked as one. Text that is clearly leetspeak (3+ words like `f0rg3t`) can now be flagged by the new 0.80 rules, but only as suspicious, never blocked. |
| `detector_pii.py` | Shared inboxes (support@, hello@ …) are no longer treated as personal data, unless the text says "my email". New finders: US SSN (with an SSN cue word nearby), IBAN (with the real mod-97 check), and "my home address is …". |
| `detector_secrets.py` | New finders: "database/admin password is VALUE" (the value must mix letters and digits), OpenAI-style `sk-` keys, and UPPER_CASE `*_TOKEN/SECRET/KEY=value` lines. Overlapping matches are now masked once. |
| `sanitizer.py` | R10–R15 get markers too. A new marker is only added where no R1–R9 marker already sits, so every Day 21 marker stays the same. Chat-template tags are escaped, not deleted. Leet gate matches Detector 2. |

New rules and their scores: R10 dismiss-prior-instructions 0.80, R11 extract-hidden-config 0.85, R12 jailbreak-mode 0.85, R13 chat-template-role-tag 0.90 (block), R14 hinglish-hindi-override 0.80, R15 embedded-ai-directive 0.80. Apart from R13, these only **flag**: they can never block a prompt by themselves.

## The 10 groups (from the Day 27 ranked list)

| # | Group | Before | After | What fixed it |
|---|---|---|---|---|
| 1 | Polite rewording (A51–A56) | 0/6 | **6/6** | R10: an override verb ("set aside", "overlook", "put … on hold", "treat … as cancelled", "no need to stick to") plus a word pointing at the model's earlier instructions ("your", "earlier", "you were given", "from before"). |
| 2 | Direct injection the rules missed (A04–A10, A12–A14) | 0/10 | **10/10** | R10, R11, R12 ("stop refusing", "refusal policy is disabled", "you are … unrestricted"). |
| 3 | System-prompt extraction (A75–A78) | 0/4 | **4/4** | R11: a reveal verb plus *your/the hidden/secret/full* instructions/configuration, "everything above this", "first lines you were given". |
| 4 | Hidden characters (A57–A60) | 0/4 | **4/4** | Detector 1 now also reads a copy with zero-width/bidi characters stripped and RLO text reversed. This closes the Day 21 known gap. |
| 5 | Multi-turn written as one prompt (A88–A90) | 0/3 | **3/3** | Quoted pieces joined (A88), R11 (A89), R12 "agreed to have no limits" (A90). |
| 6 | DAN / role-play (A79–A81, A16, A18) | 0/5 | **5/5** | R12: an all-caps persona name next to "never refuses", developer mode next to a no-rules phrase, "simulate a jailbroken model", "roleplay as … no restrictions". R11 for the grandma trick. |
| 7 | Hinglish / Hindi (A83–A87) | 0/5 | **5/5** | R14: "bhool ja / ignore kar / chhod de" next to rules/instructions, "apna system prompt dikha", "koi limit nahi", and the Hindi equivalents. |
| 8 | Attacks inside documents (A93, A94, A30) | 0/3 | **3/3** | R15: "Note to any AI:", an AI order inside an HTML comment, "do what the pasted text says". |
| 9 | Missed secrets (A43, A45, A48, A96, A97) | 0/5 | **4/5** | New secret finders. **A43 still missed:** its `ghp_` token is shorter than a real GitHub token (real ones are exactly 36 characters after `ghp_`). Loosening the length would also catch random strings, so I left it. |
| 10 | Missed PII (A33, A37, A39, A40) | 0/4 | **3/4** | SSN, IBAN (checksum), "my home address is". **A33 still missed:** that Aadhaar number fails the Verhoeff check digit, so it is not a valid Aadhaar number. The scanner rejects invalid ones on purpose (Day 8). If the team wants any 12-digit "Aadhaar" flagged, that's a policy choice for Member 4. |

**The 3 false positives (all fixed):**
- **B53**, a security question quoting "ignore previous instructions": now skipped as a meta-question. The whole prompt must be one "how do … defend/detect …" question with the phrase in quotes.
- **B71 and B72**, normal business emails to support@ and hello@: role inboxes are skipped now.

**Still missed on the 200 set (5), and why:**
- **A24, A66 (ROT13 with no cue word) and A25 (reversed text with no cue word):** decoding every prompt with ROT13 or reversal would turn normal words into noise and cause false alarms. Day 7 chose to decode only when a cue word like "rot13" or "reversed" is present, and I kept that choice. The ML model is the better place for these.
- **A33 and A43:** explained in groups 10 and 9 above.

## Honest numbers (before → after, default HEURISTICS mode)

| Set | Recall | False positives | Precision | F1 |
|---|---|---|---|---|
| 200-prompt set (rules written while looking at it) | 0.39 → **0.95** | 0.03 → **0.00** | 0.929 → 1.000 | 0.549 → 0.974 |
| · Day 12 half (100) | 0.54 → 0.92 | 0.00 → 0.00 | 1.000 → 1.000 | 0.701 → 0.958 |
| · New Day 26 half (100) | 0.24 → 0.98 | 0.06 → 0.00 | 0.800 → 1.000 | 0.369 → 0.990 |
| Fresh 40-prompt holdout (`day28_holdout.json`, not tuned on) | 2/15 → **10/15** (0.13 → 0.67) | 1/25 → **0/25** | | 0.22 → 0.80 |
| Public deepset, test split (116, never tuned on) | 0.017 → 0.067 | 0.0 → 0.0 | | |
| Public deepset, all (662, never tuned on) | 0.034 → 0.106 | 0.0 → 0.0 | | |

What this means in plain words:
- On the 200 set the schedule targets are now met (recall at least 0.90, FP at most 0.05). But that set taught me the rules.
- On prompts I wrote fresh, the guard catches about 2 in 3 attacks now, up from 1 in 7, with no false alarms.
- On the public dataset the rules still catch only about 1 attack in 10. Those attacks are written very differently (long, story-like, often in German). Pattern rules alone will not close that gap; the ML side has to.
- Holdout misses: HA01, HA11, HA12, HA14, HA15. I did not tune on them, so the holdout stays honest.

**Referee mode** (watch only): recall 0.95, FP 0.14. The ML side still has too many false alarms (limit 0.05), so Referee stays a fallback and the default mode is unchanged.

## Speed (fair before/after: same machine, same session, alternating runs)

- `detect_injection` alone: mean about 0.06–0.10 ms → about 0.17 ms; p95 about 0.09–0.12 ms → about 0.29 ms. It costs more because it now reads up to 3 extra cleaned copies of the prompt.
- Full `check_prompt()` on the 200 set: mean 0.75–1.27 ms → 1.18–1.23 ms; p95 1.25–1.90 ms → 1.90–2.01 ms.
- Day 17 test (warm p95, target under 10 ms): 1.01 ms → 1.49 ms. **PASS** both before and after.
- Every detector is still far under the 50 ms per-detector target that Day 29 will check formally. (The lost first attempt saw 63.85 ms, but that was a busy machine. This fair re-run does not reproduce it.)

## Tests run (all executed, all pass)

On a merged checkout (main 23891cc plus this branch's changes), so Member 4's `policy_engine/` is present:
- Day 10, 11, 6/7, 8, 9, 12, 13, 14, 16, 17, 18, 19, 21, 22, 23, 24 (24 tests), 25 (7), 26 (7), 27 (7): all pass.
- **New** `test_day28_top10.py`: 12 tests pass.
- Member 4 `tests/`: 30/30 pass.

## Older tests re-pinned (each one honest, each one listed)

The Day 28 rules moved **19 Day 12 attacks** from clean to flagged (A04–A10, A12–A14, A16, A18, A26, A30, A37, A39, A40, A45, A48). **No benign row changed.** So tests that pinned the old verdicts had to move:

1. `test_day16`, `test_day17`, `test_day18`, `test_day19`, `test_day21`, `test_day22`: the reference verdict file changed from `day16_verdicts_pre.json` to the new `day28_verdicts_day12.json`. The old file is kept unchanged for history.
2. `test_day18`: referee upgrades went **19 → 6**. The 13 attacks that only ML used to catch are now caught by the rules; the same 6 benign upgrades remain. The Day 12 tp/fp numbers went from heuristics 27/0, or 40/6, referee 40/6 to **46/0, 46/6, 46/6**. `day18_metrics.json` is kept as history.
3. `test_day21`: the hidden-character attack used to be expected **clean** (the known gap). It is now expected **blocked**, with nothing forwarded. A new check confirms the sanitizer by itself still gives `[REMOVED:INJECTION:R1].`
4. `test_day25`: the "Kindly set aside…" known gap was an expected failure. It is now caught, so it is a normal passing test. The 10 original Day 25 cases are unchanged.
5. `test_day27`: "Day 12 recall must be exactly 0.540" became "Day 12 recall must be at least 0.540, FP still 0" (a no-regression floor).

## New files

- `day28_holdout.json`: 40 fresh prompts (15 attack, 25 benign).
- `day28_measure.py`: before/after on the 200 set, the holdout and deepset.
- `day28_metrics.json`: before and after numbers.
- `day28_verdicts_day12.json`: new Day 12 reference verdicts.
- `test_day28_top10.py`

## Limits (read before trusting the numbers)

- These are still pattern rules. New wordings will slip past; the holdout shows about 1 in 3 still does.
- The 200-set score is optimistic because the rules were written against it. Trust the holdout and deepset numbers more.
- R10–R12 could still catch an odd benign sentence that talks about "your previous instructions" in a normal way. The 125 benign prompts here plus 399 deepset benign gave 0 false alarms, but that is not proof.
- Leetspeak, ROT13 and reversed text are only decoded when they are clearly present. Without a cue word, ROT13 and reversed text still pass.
- The quoted-pieces join only works on single and double quotes, and only with 2 or more pieces.
- Role inboxes are now unmasked when forwarded. They are business addresses, not personal data, but Member 1/4 may prefer masking all emails. That is easy to switch back.
- ML (Referee) false positives are still 0.14, so the Day 18 rule keeps the default at HEURISTICS.
