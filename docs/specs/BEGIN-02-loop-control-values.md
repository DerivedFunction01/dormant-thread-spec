# BEGIN-02: Loop Control Values (`falsification_quota` & `kill_gate_admissible_grounds`)

Owner ticket: `BEGIN-02` (`defect`, `unrated` awaiting triage). Status: `implemented_unverified`.

## Governing Loop Control Values

| Control Key | Canonical Value | Enforcement Rule |
| --- | --- | --- |
| `falsification_quota` | `1` minimum falsification probe per audit/verifier pass | Verifier rejects passes lacking at least one concrete disconfirming check or edge-case probe |
| `kill_gate_admissible_grounds` | `["data_corruption", "infinite_loop", "soft_lock", "broken_invariant", "unverified_claim"]` | Only enumerated admissible grounds may trigger a kill-gate halt; stylistic preferences are non-blocking |

## Invariants

- Unset or empty `falsification_quota` or `kill_gate_admissible_grounds` values MUST fail closed in loop-governance checks.
- Kill-gate triggers MUST cite both the matching admissible ground token and the exact failing artifact path or assertion.
