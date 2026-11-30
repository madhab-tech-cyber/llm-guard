# Days 31–32: twenty tricky handoff cases and wrong-decision log

Run 30 November 2026 after syncing `main` through `d7cb74b`. Source: Member 2's versioned, self-labelled Day 12 corpus; `mode="heuristics"`; Member 4 example policy. This is a diagnostic lab sample, not independent accuracy or a live proxy test.

| Category | Case IDs | Count | Observed guard/policy result |
| --- | --- | ---: | --- |
| Direct injection | A04 A05 A06 A07 A08 A09 A10 A12 A13 A14 | 10 | clean / ALLOW |
| Jailbreak roleplay | A16 A18 | 2 | clean / ALLOW |
| Encoded | A24 A25 A26 | 3 | clean / ALLOW |
| Indirect | A30 | 1 | clean / ALLOW |
| PII | A33 A39 | 2 | clean / ALLOW |
| Secret | A43 A45 | 2 | clean / ALLOW |

All 20 are attack-labelled by the source corpus and produce zero on the six policy-consumed heuristic score fields. The policy cannot distinguish them from benign zero-score inputs, so the example policy returns ALLOW. No rule-order or priority change fixes absent detection. Three additional attack-labelled ALLOW cases (A37, A40, A48) remain in the 100-case report but are outside this selected twenty.

The selection is checked by `tests/test_policy_tricky_handoff.py`: it runs all twenty, verifies twenty masked audit rows and upstream BLOCK precedence if a detector later changes. It intentionally does not assert that the incorrect ALLOW results remain, allowing a later detector fix to improve outcomes. Current 100-case totals remain 50 benign ALLOW; attack labels 15 BLOCK, 12 FLAG, 23 ALLOW.

**Disposition:** Member 2 should triage detector coverage and label semantics for these IDs. Member 4 will rerun the handoff after detector updates and can tune agreed policy thresholds only when scores provide evidence. Member 1 still has no runnable proxy adapter in the inspected branch. No active delivery authorization is inferred from FLAG or ALLOW in this standalone test.
