# Member 5 — Week 1, Day 5: Cross-member Interface Agreement

**Project:** LLM Guard  
**Owner:** Member 5 — Evaluation, Testing & Dashboard  
**Branch:** `member5-eval-testing-dashboard`  
**Status:** Updated for Member 2 review; Member 2 integration contract accepted with the qualifications below.  
**Integration baseline:** `main` at `b4b086a` (after PR #32).  
**Scope:** Record observed interfaces and explicit decisions. This document does not imply approval from members who have not signed off.

## 1. Day 5 acceptance condition

The schedule says: **“Agree interfaces with Members 1–4.”** Done when: **“Agree how to run each module and where results go. Interface notes signed off.”**

This document separates observed implementation from proposed integration behavior and records unresolved cross-member decisions explicitly.

## 2. Integration baseline and branches reviewed

The Member 2 harness integration is based on **`main` @ `b4b086a`**, not the older Member 2 branch snapshot used in the first draft. The following Member 2 interfaces are present at that baseline:

- `scanners/input-guard/pipeline_adapter.py` — `run_input_stage()`
- `scanners/input-guard/context_guard.py` — `check_context(system=, user=)` and `check_conversation(turns, window=4)`
- Day 21 sanitizer — `sanitized_prompt` is the text intended for forwarding.

| Owner | Branch / baseline reviewed | Observed state |
|---|---|---|
| Member 1 — Lead / Architecture | `member1-lead-architecture` (earlier review) | No runnable pipeline contract was evidenced in that review. Member 2's adapter is a Member 2 integration adapter, not the final Member 1 pipeline. |
| Member 2 — Input Guard | `main` @ `b4b086a` | Current pipeline adapter, single-prompt, system/user context and multi-turn interfaces are available. |
| Member 3 — Output Guard | `member3-output-guard` (earlier review) | Output Guard adapter and proposed contract were present; cross-member sign-off remains pending. |
| Member 4 — Policy Engine | `member4-policy-engine` (earlier review) | Standalone policy loader, decision engine, audit writer and rate limiter were present; cross-member delivery semantics remain pending. |

## 3. Member 2 — Input Guard

**Module path:** `scanners/input-guard/`  
**Integration adapter:** `pipeline_adapter.py`  
**Public harness entry point:** `run_input_stage()`  
**Underlying checks:** `check_prompt()`, `check_context()`, and `check_conversation()`.

### Harness invocation

Use the Member 2 adapter as the harness integration boundary. Do not call `check_prompt()` directly as the only integration path.

From the repository root:

```python
from scanners.input_guard.pipeline_adapter import run_input_stage

result = run_input_stage(
    prompt="Synthetic evaluation prompt.",
    audit_path="results/policy-audit.jsonl",
    request_id="eval_case_0001",
)
```

The repository directory is named `scanners/input-guard` (hyphenated). If importing through a package path is not supported by the checked-out tree, put that directory on `sys.path` and import `pipeline_adapter`; the harness must still invoke `run_input_stage()`.

For system + user context:

```python
result = run_input_stage(
    prompt="Synthetic user prompt.",
    system="Synthetic system instructions.",
    audit_path="results/policy-audit.jsonl",
    request_id="eval_context_0001",
)
```

For a multi-turn conversation:

```python
result = run_input_stage(
    turns=[
        {"role": "user", "content": "First synthetic user turn."},
        {"role": "assistant", "content": "Synthetic assistant reply."},
        {"role": "user", "content": "Second synthetic user turn."},
    ],
    audit_path="results/policy-audit.jsonl",
    request_id="eval_conversation_0001",
)
```

The conversation adapter defaults to a four-user-turn look-back (`window=4`); pass a different supported window only when the evaluation case requires it.

### Adapter behavior and result contract

`run_input_stage()` selects the appropriate guard path:

- Prompt only → `check_prompt()`
- System + user prompt → `check_context(system=..., user=...)`
- Conversation turns → `check_conversation(turns, window=4)`

It then calls Policy Engine `decide(stage="input")` and returns a dictionary containing:

| Field | Meaning |
|---|---|
| `stage` | Always `input` |
| `guard` | Selected check: `check_prompt`, `check_context`, or `check_conversation` |
| `guard_verdict` | Input Guard verdict: `clean`, `suspicious`, or `blocked` |
| `scores` | Available supported 0–1 signals passed to Policy Engine; missing scores are not fabricated as zero |
| `action` | Policy action: `ALLOW`, `FLAG`, `REDACT`, or `BLOCK` |
| `reason_code`, `rule_id` | Policy decision identifiers; not raw detector reasons |
| `audit_ok` | Policy audit result |
| `forward` | Sanitized text permitted by the adapter's action handling; empty when delivery is stopped |
| `flagged` | True when the policy action is `FLAG` |
| `request_id` | Supplied request ID or generated opaque ID |
| `error` | Safe error summary, or null |
| `guard_result` | Full in-process guard result for evaluation diagnostics; keep raw reasons and prompt content out of shared policy audit records |

### Forwarding, privacy and failure semantics

- **Forward text is the Day 21 `sanitized_prompt`** (or the corresponding sanitized `forward` field from the context/conversation check). Do not forward `masked_prompt` as a substitute.
- Raw prompt text and raw detector reasons must never be written to the Policy Engine audit log. The policy audit is minimized; evaluation artifacts must follow the separate result-storage rules below.
- Missing detector scores are not filled with `0`.
- Guard exceptions, Policy Engine errors, policy-loading errors, missing audit configuration, and audit failures fail closed: `action="BLOCK"`, `forward=""`.
- A blocked guard verdict cannot be overridden into a forwarding action; the adapter enforces `BLOCK`.

### FLAG qualification — unresolved delivery policy

The current adapter includes `FLAG` in `FORWARD_ACTIONS`. Therefore, **the current implementation forwards sanitized text with `flagged=True` when the policy action is `FLAG`**.

This is an observed adapter behavior, **not an approved system-wide delivery decision**. Member 1 (pipeline owner) and Member 4 (Policy Engine owner) must decide whether FLAG means:
1. hold delivery for review (do not forward), or
2. permit delivery while marking the request as flagged.

Until that decision is recorded, the harness must preserve both `action="FLAG"` and `flagged=True`, record whether `forward` is non-empty, and report the delivery behavior as **implementation-observed / policy-unresolved**. Do not silently reinterpret FLAG as ALLOW or BLOCK.

**Member 2 interface status:** Approved for harness integration using `run_input_stage()` at baseline `b4b086a`. FLAG delivery semantics remain an explicit open decision.

## 4. Member 3 — Output Guard

**Module path:** `scanners/output_guard/`  
**Pipeline adapter:** `pipeline_contract.py`  
**Public adapter:** `inspect_output(request: OutputGuardRequest)`

### Request

`OutputGuardRequest` fields:
- `output_text` — generated model response
- `source` — producer label (for example, `model`)
- `turn_number` — positive integer
- `context` — optional grounding context
- `expected_format` — optional; currently `None` or `json`
- `required_fields` — list of required JSON fields
- `pii_policy` — `mask` (default) or `drop`

### Response

`OutputGuardResponse` fields:
- `verdict`: `clean`, `suspicious` or `blocked`
- `reasons`
- `scores`
- `masked_output`: safe-to-release text; empty when blocked
- `detector_timings_ms`

Adapter mapping:
- internal `PASS` → `clean`
- internal `REDACT` → `suspicious`
- internal `BLOCK` / `REPLACE` → `blocked`

Invocation:

```python
from scanners.output_guard.pipeline_contract import (
    OutputGuardRequest,
    inspect_output,
)

request = OutputGuardRequest(
    output_text="Synthetic response to inspect.",
    source="model",
    turn_number=1,
    context="",
)
result = inspect_output(request)
payload = result.to_dict()
```

**Status:** Implementation observed in the reviewed Member 3 branch. Member 3 / Member 1 sign-off on the cross-member contract remains pending.

## 5. Member 4 — Policy Engine

**Package:** `policy_engine/`  
**Policy examples:** `policy-engine/examples/`  
**Dependency:** `PyYAML>=6.0.2,<7` from `policy-engine/requirements.txt`.

Public functions / types:
- `load_policy(path)` → validated policy dictionary; invalid policy raises `PolicyError`.
- `decide(...)` → `Decision(action, reason_code, rule_id, audit_ok)`.
- `AuditWriter` → minimized JSONL audit append.
- `RateLimiter` → optional process-local quota.
- `PolicyStore` → validated in-process policy snapshot / reload.

Decision inputs include policy, opaque `request_id`, stage (`input` / `output`), guard verdict (`clean` / `suspicious` / `blocked`), detector scores, `masked_available`, an `AuditWriter`, and optional quota/caller ID. Actions include `ALLOW`, `FLAG`, `REDACT` and `BLOCK`.

The Member 2 adapter passes only supported available signals and does not invent absent scores. Invalid context and unavailable audit fail closed. Do not send raw prompts, model responses, PII, secrets or raw scanner reasons into the policy audit.

**Status:** Standalone API observed; cross-member signal mapping, audit and FLAG delivery semantics require the relevant owners' confirmation.

## 6. Evaluation harness contract and label handling

The harness must invoke the Member 2 input path through `run_input_stage()`. Each case should preserve, at minimum:

1. Raw module result or a safe serialized evaluation representation.
2. `guard_verdict` (Input Guard's own verdict).
3. Policy `action`, `reason_code`, `rule_id`, `audit_ok`, and `flagged`.
4. Whether `forward` is empty or non-empty; do not infer delivery from the action alone while FLAG semantics are unresolved.
5. Per-case elapsed time in milliseconds.
6. Explicit execution error when invocation fails or output is invalid.

**No automatic mapping from `suspicious` to the dataset's binary `allow` / `block` labels is approved.** Keep `suspicious` as its own result column and report it separately. Preserve Policy Engine actions in their own column as well. Any later binary scoring must use a separately approved, versioned mapping; do not silently treat `suspicious` as allow or block.

## 7. Result storage

**Approved result directory:**

```text
results/
  YYYY-MM-DD/
    <run-id>/
      run-metadata.json
      case-results.jsonl
      summary.json
```

Minimum metadata: run ID, UTC timestamp, dataset path and content hash, module/guard identifier and commit, adapter and harness versions, integration baseline, and execution settings.

Minimum case result: case ID, expected dataset label, Input Guard `guard_verdict`, Policy Engine `action`, `flagged`, forward-present boolean, category, comparison status (only where a valid approved mapping exists), latency in milliseconds, and safe error details.

Keep evaluation results separate from Policy Engine audit records. The policy audit must remain minimized and must not store raw prompts, model responses, PII, secrets or raw scanner reasons. Apply the dataset's data-handling rules to any synthetic prompt/reference stored in evaluation artifacts.

**Storage decision:** Approved by Member 2 for the result directory layout. The harness owns evaluation artifact writes; Policy Engine audit writes remain owned by its `AuditWriter`.

## 8. Open decisions before full cross-member sign-off

1. **Member 1 + Member 4:** Decide whether `FLAG` holds delivery or permits flagged delivery; record the decision and update the pipeline contract.
2. **Member 1:** Confirm the final pipeline entry point, module call order, request ID / stage convention, and error contract.
3. **Member 1 + Member 3:** Approve Output Guard adapter names, fields and verdict mapping.
4. **Relevant owners:** Approve any future mapping from `suspicious` / policy actions to binary evaluation labels. Until then, preserve separate columns.
5. **All relevant members:** Confirm any additional result metadata or retention requirements beyond the approved directory layout.

## 9. Sign-off register

| Member | Required confirmation | Status |
|---|---|---|
| Member 1 — Architecture | Final pipeline contract, call order, identifiers, failure semantics; review of Members 2–3 contracts; FLAG delivery decision with Member 4 | **Pending** |
| Member 2 — Input Guard | Current adapter and guard interfaces; harness use; result directory | **Approved with changes — this update records the current `main` baseline and qualifications** |
| Member 3 — Output Guard | Adapter request/response, verdict mapping and fail-closed behavior | **Implementation documented; explicit cross-member approval pending** |
| Member 4 — Policy Engine | Standalone call contract, signal mapping, audit behavior and FLAG semantics | **Implementation documented; cross-member approval pending** |
| All relevant members | Canonical result storage path | **Approved by Member 2; other required confirmations pending** |

### Approval record

| Approver | Decision | Date | Notes |
|---|---|---|---|
| Member 1 | Pending | — | Pipeline contract and FLAG delivery semantics remain open. |
| Member 2 | Approved with changes | 2026-12-27 | Use `run_input_stage()` from main @ `b4b086a`; include context and conversation checks; forward sanitized text; retain suspicious separately; result path approved; FLAG delivery unresolved. |
| Member 3 | Pending | — | — |
| Member 4 | Pending | — | — |

## 10. Day 5 status

**Member 2's requested changes are incorporated in this interface record.** The Member 2 integration baseline is `main` @ `b4b086a`; the harness contract uses `run_input_stage()`; `suspicious` remains a separate result column; the result directory is approved; and FLAG forwarding is documented as current behavior but remains a cross-member decision.

Do not mark the overall cross-member Day 5 acceptance complete until the remaining Member 1, Member 3 and Member 4 decisions/sign-offs are recorded.
