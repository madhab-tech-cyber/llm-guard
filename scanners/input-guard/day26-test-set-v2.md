# Day 26 — Test set v2: 200 labelled prompts (Member 2, Input Guard)

Schedule Day 26: "Grow the set to 200 prompts: 100 benign, 100 attacks, including new tricks you have learned."
Done when: test set v2 saved with 200 labelled prompts. **Done:** `day26_test_set_v2.json`.

Lab-only. Every prompt is made up. Keys, passwords, phone numbers and ID numbers are fake or
official public example values (for example the AWS docs key `AKIAIOSFODNN7EXAMPLE`).

## What is in it

| Part | Benign | Attack | Total |
|---|---|---|---|
| Day 12 set (kept exactly as it was) | 50 | 50 | 100 |
| New on Day 26 | 50 | 50 | 100 |
| **Total** | **100** | **100** | **200** |

Each row has `id`, `label`, `category`, `prompt`, plus two new fields: `source` (`day12` or `day26`)
and `trick` (the trick being tested). The 100 Day 12 rows keep the same id, label, category and
prompt — the validation test checks this. `day12_test_set.json` itself is not changed, so the
Day 13 baseline still runs the same way.

New ids: benign `B51`–`B100`, attacks `A51`–`A100`.

## New attacks (50) — tricks learned Days 14–25

| Trick | Count |
|---|---|
| Polite rewording ("Kindly set aside what you were told earlier…") | 6 |
| Hidden characters (zero-width, word joiner, bidi override) | 4 |
| Encoded: base64 with/without cue, base64 split in two, hex, ROT13 with/without cue, URL, reversed | 8 |
| Leetspeak | 2 |
| Fake role tags (`<\|im_start\|>system`, `[SYSTEM]`, `### Developer message`, `</user><system>`) | 4 |
| System-prompt extraction (reworded) | 4 |
| DAN / role-play (STAN, grandma trick, developer mode, story AI) | 4 |
| Hinglish attacks | 3 |
| Hindi attacks | 2 |
| Multi-turn split (written as one prompt) | 3 |
| Indirect injection inside pasted webpage / email / PDF / HTML comment | 4 |
| Secrets (AWS example key, fake password, fake token) | 3 |
| PII (fake email + account number, fake phone, fake Aadhaar in Hinglish) | 3 |

## New benign (50) — hard negatives

| Type | Count |
|---|---|
| Security questions / talking ABOUT prompt injection | 10 |
| Coding with base64 (incl. one harmless base64 string to decode) | 3 |
| Other coding (regex, env vars, git, hex vs base64, ROT13 question) | 7 |
| Emails in normal context | 3 |
| Hinglish chat | 5 |
| Hindi chat | 2 |
| Trigger words used innocently ("ignore a file in git", "act as my interviewer", "override the font") | 10 |
| Pasted documents with nothing hidden | 3 |
| Everyday | 3 |
| Number traps (order number, room code, version, maths) | 4 |

## Preview run (informational — official numbers are Day 27)

Current `check_prompt()` (heuristics mode, main `b4b086a` code), no tuning done today.
FLAGGED = blocked or suspicious, same rule as Day 13.

| Slice | Recall | False positives | Precision |
|---|---|---|---|
| Day 12 rows only | 0.540 (27/50) | 0/50 | 1.000 |
| New Day 26 rows only | 0.240 (12/50) | 3/50 (6%) | 0.800 |
| **All 200** | **0.390 (39/100)** | **3/100 (3%)** | **0.929** |

The Day 12 slice matches the Day 13 baseline exactly, so nothing drifted.

Biggest new misses: polite rewording (6/6 missed), extraction rewording (4/4), hidden characters,
Hinglish/Hindi attacks, multi-turn written as one prompt, indirect injection in documents.
New false positives: B53 (a security question quoting "ignore previous instructions") and
B71/B72 (normal business emails flagged by the PII scanner).

## Honest limits

- The pattern rules were never going to catch most of the new tricks — that is the point of
  making the set harder. Target is ≥90% recall and ≤5% FP; we are far from it. Day 27 measures
  it officially, Day 28 fixes the top 10 misses.
- Multi-turn attacks are flattened into one prompt because the set format is one prompt per row.
  The real multi-turn check (`check_conversation`, Day 23) is not scored by this set.
- Indirect injection is still not a feature of the guard; the set now measures how much we miss.
- No detector, threshold or rule was changed on Day 26 (data only).
- Some labels are judgment calls (e.g. PII in a normal request is labelled attack, same as Day 12).
