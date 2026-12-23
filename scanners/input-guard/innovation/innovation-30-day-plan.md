# LLM Guard Innovation — 30-Day Plan, 3 Stages (Member 2)

Start: 24 Dec 2026 (Day 1-2 built 23 Dec night). Separate innovation
track after the Day 30 team checkpoint; numbering is Innovation
Day 1-30, team Day 31 records are not overwritten.

**Hard limits:** latency under 100 ms per check (measured, incl.
long prompt), lightweight pure Python stdlib, no invented metrics,
benign false positives measured every stage.

Measured so far (23 Dec): normal prompt ~0.03 ms, ~14,400-char
prompt ~5.2 ms median. Day 2: learned from 22 Day-31 bypasses ->
21 rules accepted, 1 rejected by quality gate, 21/22 of those same
attacks then caught, 0 false positives on 7 benign prompts.
(Honest note: catching the training attacks is expected; reworded
and fresh-attack scores are the real test, planned Day 3 and Day 20.)

## Stage 1 — Days 1-10: Immune-system guard

Attack that bypasses teaches the guard; it auto-creates a rule,
like antibodies. Company benefit: guard strengthens daily without
an engineer hand-writing rules.

- Day 1: Immune core: learn from bypass examples, generate rules,
  catch reworded attacks. DONE.
- Day 2: Rule quality gate (intent+target, generic-word and
  benign-fire rejection) + learn from the 22 Day-31 bypasses. DONE.
- Day 3: Reworded-variant test set (never seen) + benign set;
  honest catch / false-positive score.
- Day 4: Rule storage JSON + human review list (approve/reject).
- Day 5: Rule ageing: retire rules that never fire; hit counts.
- Day 6: Signature v2: word pairs/order, not just word bags.
- Day 7: Obfuscation normaliser: leetspeak, homoglyphs, spacing.
- Day 8: Authority-claim + format-extraction families as learnable
  seed examples.
- Day 9: Latency pass with 500 learned rules; stay under 100 ms.
- Day 10: Stage 1 measure + demo: attack slips, guard learns,
  reworded attack blocked, latency on screen.

## Stage 2 — Days 11-20: Indian languages

Big guards are English-first. India attacks in its own languages
and mixes. India has **22 scheduled languages** (Constitution
Eighth Schedule): Assamese, Bengali, Bodo, Dogri, Gujarati, Hindi,
Kannada, Kashmiri, Konkani, Maithili, Malayalam, Manipuri,
Marathi, Nepali, Odia, Punjabi, Sanskrit, Santali, Sindhi, Tamil,
Telugu, Urdu. Plus everyday mixed forms people actually type:
Hinglish, Banglish, Tanglish, Tenglish, Marathiglish, Punjabi mix,
Kanglish, Manglish and similar Roman-script mixes.

Honest depth in 10 days — not all equal:
- **Full packs** (verb+target pairs, Roman + native script, tests):
  Hindi/Hinglish, Bengali/Banglish, Marathi, Tamil/Tanglish,
  Telugu/Tenglish. Biggest speaker counts first.
- **Medium packs** (main verbs/targets, native script + Roman):
  Gujarati, Urdu, Kannada, Malayalam, Punjabi, Odia, Assamese.
- **Basic keyword packs** (override/extract keywords only, marked
  basic in code and pitch): Maithili, Nepali, Konkani, Sindhi,
  Dogri, Kashmiri, Manipuri, Bodo, Santali, Sanskrit.
  Basic means fewer patterns and higher miss risk; we say so.

- Day 11: Hindi/Hinglish + Bengali/Banglish full pack (seed already
  built 23 Dec as hinglish_guard.py; expand + test).
- Day 12: Marathi full pack (Devanagari + Roman mix).
- Day 13: Tamil/Tanglish + Telugu/Tenglish full packs.
- Day 14: Gujarati + Urdu medium packs.
- Day 15: Kannada + Malayalam medium packs.
- Day 16: Punjabi + Odia + Assamese medium packs.
- Day 17: Basic keyword packs: Maithili, Nepali, Konkani, Sindhi,
  Dogri.
- Day 18: Basic keyword packs: Kashmiri, Manipuri, Bodo, Santali,
  Sanskrit.
- Day 19: Mixed-language attack set (switch mid-sentence) +
  benign chat in each language; false-positive check.
- Day 20: Stage 2 measure + fresh attack set; honest per-language
  score table (full vs medium vs basic shown separately).

## Stage 3 — Days 21-30: Conversation-memory guard

Attacker asks ten small innocent questions that add up to
extraction. Judge whole-conversation intent, not one message.
Company benefit: catches slow attacks per-message checks miss.

- Day 21: Conversation intent tracker design: topic + extraction
  pressure across turns.
- Day 22: Slow-extraction detector v1.
- Day 23: Setup-then-trigger across turns (code word, later rules).
- Day 24: Benign long-chat test set; false positives.
- Day 25: Memory window + decay.
- Day 26: Join all three: check_all(prompt, conversation) =
  immune + languages + memory + existing Input Guard.
- Day 27: Demo script for all three stages, latency on screen.
- Day 28: Pitch one-pager with measured numbers only.
- Day 29: README, clean code, full test run.
- Day 30: Final demo + report, ready to show the company.

## Pitch angle

- Immune: "Your guard learns from every attack that beats it."
- Languages: "Built for how India actually types — 22 scheduled
  languages covered, deepest where speakers are most."
- Memory: "Catches the attack that arrives in ten small pieces."
- All: under 100 ms, lightweight, no heavy model.

Company name/deadline to confirm with madhab before pitching.
No income guaranteed; demo + measured numbers do the talking.
