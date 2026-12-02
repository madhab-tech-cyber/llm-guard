# Days 35–36: policy engine as built and safe reload

Completed 2 December 2026. This describes the standalone lab module on `member4-policy-engine`, not a deployed proxy.

```mermaid
flowchart LR
  YAML[Versioned policy YAML] --> Loader[Strict loader and validator]
  Loader --> Store[In-process PolicyStore snapshot]
  Scores[Guard verdict and detector scores] --> Decision[Priority decision]
  Store --> Decision
  Quota[Local caller quota] --> Decision
  Decision --> Audit[Minimized JSONL append + fsync]
  Audit --> Query[Bounded request-ID query]
```

`load_policy` rejects unknown fields, duplicate keys, aliases, invalid thresholds, unknown actions and oversized files. `PolicyStore` validates a candidate file before swapping its in-memory policy under a lock. Readers receive deep copies, so they cannot mutate the active policy. A failed reload raises `PolicyError` and retains the last valid snapshot. This is explicit in-process behavior; there is no file watcher, cross-process coordination, revision pinning or deployment rollback.

`decide` consumes an opaque request ID, stage, guard verdict, 0–1 detector scores, mask availability marker and audit writer, with an optional process-local quota. Invalid contexts, upstream block, unavailable verified mask and audit write failure fail closed. Highest severity matching rule wins; stricter action resolves ties. A suspicious guard verdict cannot be downgraded by an ALLOW rule. The selected policy ID, version and rule ID are written to minimized JSONL; `query_audit` performs bounded request-scoped reads.

Member 2 and 3 score shapes have standalone smoke tests, but their final contract, mask provenance, FLAG delivery and Member 1 call points are not signed off. The 100-case Member 2 engineering corpus still yields 23 attack-labelled ALLOW outcomes; no independent accuracy claim is made. Member 1's runnable pipeline and production storage are unavailable in the inspected repository state.
