# Member 5 — Week 1, Day 5: Cross-member Interface Agreement

**Project:** LLM Guard  
**Owner:** Member 5 — Evaluation, Testing & Dashboard  
**Branch:** `member5-eval-testing-dashboard`  
**Status:** Working interface record — cross-member approval pending  
**Scope:** Record the module interfaces visible in the reviewed member branches. This document does not imply approval by another member.

## 1. Day 5 acceptance condition

The schedule says: **“Agree interfaces with Members 1-4.”** Done when: **“Agree how to run each module and where results go. Interface notes signed off.”**

This document separates:
- **Observed implementation:** details present in the reviewed branch at the time of inspection.
- **Proposed integration contract:** a shape that still needs the relevant owners' approval.
- **Sign-off:** explicit confirmation by the module owner and, where required, Member 1.

## 2. Branches reviewed

| Owner | Branch reviewed | Observed state |
|---|---|---|
| Member 1 — Lead / Architecture | `member1-lead-architecture` | Only a generic README was present at the reviewed branch tip; no runnable pipeline entry point or interface contract was available. |
| Member 2 — Input Guard | `member2-input-guard` | Input Guard implementation, README and Day 5 proposal present. |
| Member 3 — Output Guard | `member3-output-guard` | Output Guard implementation, pipeline adapter and contract present; contract explicitly says cross-member approval is pending. |
| Member 4 — Policy Engine | `member4-policy-engine` | Standalone policy loader, decision engine, audit writer and rate limiter present; README says the Member 1–3 signal interface remains a draft and the module is not wired into the proxy. |

## 3. Member 1 — Pipeline / architecture

**Observed entry point:** Not available in the reviewed branch.  
**Run command:** Not available.  
**Input/output contract:** Not available.  
**Dependencies and Python version:** Not confirmed by the reviewed branch.  
**Harness integration:** Blocked until Member 1 supplies the pipeline entry point, invocation order, request/response envelope and failure behavior.

**Required confirmation from Member 1**
1. Pipeline entry point and exact run command.
2. Whether the pipeline calls Input Guard, Policy Engine and Output Guard, and in what order.
3. Request ID and stage naming convention.
4. How errors, timeouts and blocked decisions are represented.
5. Whether Member 1 approves the Member 2 and Member 3 field conventions below.

**Status:** Pending — no runnable interface or sign-off evidenced in the reviewed branch.

## 4. Member 2 — Input Guard

**Module path:** `scanners/input-guard/`  
**Public function:** `check_prompt()` in `input_guard.py`  
**Python:** Python 3.12; standard library only according to the module README.  
**Install:** No third-party installation required for the Input Guard itself.

### Invocation

Run from `scanners/input-guard/` or put that directory on `sys.path`:

```python
from input_guard import check_prompt

result = check_prompt(
    prompt_text,
    source="user-typed",
    turn_number=1,
    history_summary="",
    language="en",
    mode=None,
)
```

The README documents the signature as:

```python
check_prompt(
    prompt_text,
    source="user-typed",
    turn_number=1,
    history_summary="",
    language="en",
    mode=None,
)
```

### Input fields

| Field | Type | Requirement / note |
|---|---|---|
| `prompt_text` | string | Prompt to inspect |
| `source` | string | Defaults to `user-typed`; README says currently echoed in context and not used by the detector logic |
| `turn_number` | integer | Defaults to `1` |
| `history_summary` | string | Defaults to empty; README says currently echoed and not used by `check_prompt()` |
| `language` | string | Defaults to `en` |
| `mode` | optional mode value | Defaults to `None`; README describes heuristic / OR / referee modes |

### Output

The README documents a dictionary containing these main fields:
- `verdict`: `clean`, `suspicious` or `blocked`
- `reasons`: finding summaries
- `scores`: detector scores (0.0–1.0; some keys may be absent on early limit returns)
- `confidences`
- `masked_prompt`: legacy PII/secret-masked text
- `sanitized_prompt`: text intended for forwarding; empty when blocked
- `detector_timings_ms`
- `context`
- shadow-model and referee diagnostic fields documented in the module README

**Important integration note:** The current README says to forward `sanitized_prompt`, not `masked_prompt`. Do not persist raw prompt text, raw `reasons`, or sensitive values in shared audit records.

### Run / test commands

From repository root:
```powershell
python -m unittest discover -s scanners/input-guard -p "test_*.py" -v
```

The module README also documents focused scripts such as `day15_checkpoint_demo.py` and `test_day13_baseline.py`; use the exact script from the module directory when reproducing those demonstrations.

**Approval:** Technical interface documented in Member 2 branch. Member 2's Day 5 document says Member 1 review/sign-off is pending. Cross-member approval is therefore **not confirmed**.

## 5. Member 3 — Output Guard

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

Mapping in the adapter:
- internal `PASS` → `clean`
- internal `REDACT` → `suspicious`
- internal `BLOCK` / `REPLACE` → `blocked`

### Invocation example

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

### Run / test commands

From repository root:
```powershell
python -m unittest scanners.output_guard.test_output_guard -v
python -m unittest scanners.output_guard.test_pipeline_contract -v
python -m unittest scanners.output_guard.test_grounding_fail_closed -v
python -m unittest discover -s scanners/output_guard -p "test_*.py" -v
```

**Important:** Member 3's README and pipeline contract both say this is a reviewable adapter proposal and that cross-member approval is not established because Member 2's interface still awaits Member 1 sign-off. Member 1 must confirm naming, metadata and verdict mapping before this becomes the agreed shared contract.

**Approval:** Implementation observed; Member 3 / Member 1 sign-off pending.

## 6. Member 4 — Policy Engine

**Package:** `policy_engine/`  
**Policy examples:** `policy-engine/examples/`  
**Dependencies:** `PyYAML>=6.0.2,<7` from `policy-engine/requirements.txt`.

### Public functions / types

- `load_policy(path)` → validated policy dictionary; invalid policy raises `PolicyError`.
- `decide(...)` → `Decision(action, reason_code, rule_id, audit_ok)`.
- `AuditWriter` → minimized JSONL audit append.
- `RateLimiter` → optional process-local quota.
- `PolicyStore` → validated in-process policy snapshot / reload.

### Standalone invocation (from repository root)

```python
from policy_engine import AuditWriter, RateLimiter, decide, load_policy

policy = load_policy("policy-engine/examples/lab-policy.yaml")
quota = RateLimiter(limit=10, window_seconds=60)
result = decide(
    policy=policy,
    request_id="synthetic_1",
    stage="input",
    verdict="clean",
    scores={"injection": 0.01},
    masked_available=False,
    audit=AuditWriter("audit.jsonl"),
    quota=quota,
    caller_id="lab-caller",
)
```

### Decision inputs / output

Inputs include `policy`, opaque `request_id`, `stage` (`input` / `output`), guard `verdict` (`clean` / `suspicious` / `blocked`), detector `scores`, boolean `masked_available`, an `AuditWriter`, and optional quota/caller ID.

Output is `Decision(action, reason_code, rule_id, audit_ok)`. Actions include `ALLOW`, `FLAG`, `REDACT` and `BLOCK`. Invalid context and unavailable audit fail closed. The README explicitly says `FLAG` delivery semantics remain unapproved.

### Run / test commands

Install dependency from repository root:
```powershell
python -m pip install -r policy-engine/requirements.txt
```

Run policy tests:
```powershell
python -m unittest discover -s tests -p "test_policy*.py" -v
```

**Integration limitations:** Member 4's README says the signal interface is still a draft and the engine is not wired into the proxy. Member 1–3 input mappings, verified mask provenance and delivery semantics still need cross-member sign-off. Do not send raw prompt, response or scanner reasons into the policy audit.

**Approval:** Standalone API observed; cross-member interface and FLAG semantics pending.

## 7. Evaluation harness interface

The Day 4 harness design uses replaceable adapters. Each adapter must return:
1. Raw module response (or a safe serialized form).
2. A documented normalized verdict for the specific evaluation.
3. Per-case elapsed time in milliseconds.
4. An explicit execution error when invocation fails or output is invalid.

**No automatic verdict mapping is approved yet across all modules.** In particular, do not assume that `suspicious` means `block` or `allow`. Member 2 and Member 3 both expose a `suspicious` state, while the Policy Engine has four actions. The evaluation dataset's current labels are binary `allow` / `block`; a mapping must be agreed before scoring these modules against that dataset.

## 8. Proposed result storage

The Day 4 design proposes this layout; it has **not yet been confirmed by Members 1–4**:

```text
results/
  YYYY-MM-DD/
    <run-id>/
      run-metadata.json
      case-results.jsonl
      summary.json
```

Minimum metadata: run ID, UTC timestamp, dataset path and content hash, module/guard identifier and commit, adapter and harness versions, and execution settings.

Minimum case result: case ID, synthetic prompt or safe reference, expected verdict, actual verdict, category, comparison or ERROR, latency in ms, and safe error details.

Policy audit records are separate from evaluation artifacts. Policy audit must remain minimized and must not store raw prompts, model responses, PII, secrets or raw scanner reasons.

**Decision required:** Member 1–4 confirm this layout or specify the canonical alternative and who owns writes.

## 9. Open decisions before final sign-off

1. Member 1: pipeline entry point, call order, request ID / stage model, and error contract.
2. Member 1: approval of Member 2's input request/response contract.
3. Member 1 and Member 3: approval of the Output Guard adapter names, fields and verdict mapping.
4. Members 1–4: agree how `suspicious` and policy actions map into evaluation labels; no mapping is assumed here.
5. Member 4 and Member 1: decide whether `FLAG` holds output or permits labelled delivery.
6. Member 1–4: approve the result directory and ownership of result writes.
7. Confirm which module/version commit is the integration baseline.

## 10. Sign-off register

| Member | Required confirmation | Status |
|---|---|---|
| Member 1 — Architecture | Pipeline contract, call order, request/stage identifiers, failure semantics; review of Members 2–3 contracts | **Pending** |
| Member 2 — Input Guard | Confirm current public function signature, fields, output and approval for harness use | **Technical details documented; explicit approval pending** |
| Member 3 — Output Guard | Confirm adapter request/response, verdict mapping and fail-closed behavior | **Implementation documented; explicit approval pending** |
| Member 4 — Policy Engine | Confirm standalone call contract, signal mapping, audit behavior and FLAG semantics | **Implementation documented; cross-member approval pending** |
| All relevant members | Confirm canonical result storage path and write ownership | **Pending** |

### Approval record

| Approver | Decision (approve / changes requested) | Date | Notes |
|---|---|---|---|
| Member 1 | Pending | — | — |
| Member 2 | Pending | — | — |
| Member 3 | Pending | — | — |
| Member 4 | Pending | — | — |

## 11. Day 5 status

**Documentation prepared from reviewed branch contents. Day 5 is not yet fully accepted.** The schedule's done-when requires agreed interfaces and signed-off notes. Do not mark Day 5 complete until the pending decisions above are answered and the approval record is updated with explicit confirmations.

