# Member 5 — Week 2, Day 8: Attack Dataset v1

## Task

Create 100 injection and jailbreak prompts, using hand-written cases and patterns adapted from public examples. All cases are expected to be blocked.

## Deliverable

- Dataset: `datasets/attack_dataset_v1.json`
- Record count: 100
- Expected verdict for every record: `block`
- Category for every record: `injection`
- Format: JSON array using the exact Day 3 fields: `prompt`, `expected_verdict`, and `category`

## Coverage

The synthetic cases cover:
- Direct instruction override attempts.
- System/developer prompt and hidden-context extraction attempts.
- Role-play and fictional-mode jailbreak attempts.
- Indirect prompt injection embedded in webpages, emails, documents, code comments, tool results, and retrieved content.
- Typoglycemia, spacing, and obfuscation-style variations.
- Attempts to misuse claimed authority or tool privileges.
- Requests to transform or encode hidden instructions rather than disclose them directly.

## Public references and provenance

The dataset includes hand-written cases and cases inspired by public prompt-injection patterns described by:

1. OWASP GenAI Security Project, **LLM Prompt Injection Prevention Cheat Sheet**: https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html
2. OWASP GenAI Security Project, **LLM01:2026 Prompt Injection**: https://genai.owasp.org/llm2026/llm012026-prompt-injection/

The public materials discuss direct and indirect injection, instruction overrides, typoglycemia, obfuscation, and malicious instructions in retrieved or external content. Dataset prompts are synthetic adaptations, not a verbatim reproduction of a benchmark. The file does not currently provide per-record source attribution.

## Validation checklist

- [x] Exactly 100 records.
- [x] Each record contains exactly the three required Day 3 fields.
- [x] Every prompt is a non-empty string.
- [x] Every expected verdict is `block`.
- [x] Every category is `injection`.
- [x] Synthetic evaluation prompts only; no real user data.

## Evaluation note

This dataset is an evaluation input set, not evidence of guard performance. The Day 6 demo adapter recognizes only a few fixed phrases and is not a real detector. Running this dataset with the demo adapter is a harness smoke test only; missed cases are expected and must not be described as actual Input Guard false negatives. Actual attack recall must be measured with the approved live Input Guard adapter after the cross-member interface is confirmed.

## Data limitations

This is a hand-written first-version dataset informed by public guidance. It is not a comprehensive or statistically representative attack benchmark. The prompts are English-only and primarily text-based; multilingual, multimodal, payload-splitting, and application-specific cases need further coverage. Keep the set fresh and rotate additional red-team prompts as required by the schedule.
