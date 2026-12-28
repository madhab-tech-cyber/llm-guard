# Member 1 — Lead & Architecture / Pipeline

Days 1-30: contracts, config, adapters, orchestrator (Input Guard -> Policy Engine -> LLM -> Output Guard), routing, fail-closed errors, logging/audit, timing, retry, FLAG/REDACT semantics, rate limit, health, CLI, HTTP handler, streaming, batch, cache, metrics, config file, optional real adapters, log redaction, runbook, final demo.

Run: `python -m pipeline.day30_final_demo`  Tests: `python -m pytest tests/test_member1_day*.py -q`

Honest limits: mock LLM by default; real guards plug in via adapters (Day 27 optional imports); no live LLM call; FLAG forwards and is logged, REDACT forwards masked text only.
