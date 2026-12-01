# Days 33–34: policy trace and audit lookup

Completed 1 December 2026 as a standalone lab change. The audit row now includes `policy_id` alongside `policy_version` and selected `rule_id`, so two different policies using version `0.1` can be distinguished during review. This is a schema change for future rows; old rows without `policy_id` are rejected by the new strict query rather than silently misread. No deployed audit migration is claimed.

`query_audit(path, request_id)` reads a regular, non-symlink local JSONL file, validates every row against the minimized schema, and returns rows for one opaque request ID. Defaults cap reads at 1 MiB and 1000 rows; malformed data, oversized files, symlinks and invalid IDs raise `AuditQueryError`. It does not query a database, implement retention or authorize broad access to the audit file. File permissions and storage lifecycle remain deployment responsibilities.

Local tests cover scoped lookup, bounded reads, corrupt data and symlink rejection. The 100-case Member 2 handoff and twenty tricky cases still have the previously reported outcomes; adding a policy identifier cannot correct missing detector signals. No route integration or cross-member schema sign-off is recorded.
