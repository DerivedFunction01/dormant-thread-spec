# MUSH-NEW-12: Soft-Lock-Free Alternative Advancement and BANNED_ANOMALY Appeal/Recovery Path

Owner ticket: `MUSH-NEW-12` (P0, 3-axis matrix: 4 x 4 x 4 = 64 states). Status: `implemented_unverified`.
Cross-references: `REZERO-NEW-03`, `BOTW-NEW-12`, `tools/gate/check_multiturn_traversal.py`, `docs/lanes/LANE-K-NARRATIVE-BRANCHES-ENDINGS.md`.

## Orthogonal Axes and Exact Member Enums

- `SanctionBasis`: `FALSE_ACCUSED_FRAME`, `REAL_TABOO_BREACH`, `DEBT_DEFAULT_BAN`, `ANOMALY_QUARANTINE`
- `RecoveryRoute`: `FORMAL_APPEAL_TRIAL`, `OUTSIDE_POLITY_RELOCATE`, `SHADOW_BROKER_WORKAROUND`, `CRISIS_PARDON_SERVICE`
- `AccessOutcome`: `FULL_REINSTATED`, `RESTRICTED_ESCORTED`, `PARALLEL_HUB_UNLOCK`, `PERMANENT_EXILE_END`

## Illegal-Combo Guardrails

- `REAL_TABOO_BREACH` cannot convert to zero-cost `FULL_REINSTATED` on the very next tick without executing a costly recovery route.
- `BANNED_ANOMALY` state may never leave zero outgoing reachable campaign edges; every sanction flag binds >= 2 documented recovery/workaround transitions.
- Zero-cost instant pardon bypasses are rejected during headless traversal.

## Sanction Recovery and Non-Soft-Lock Matrix (Anti-Collapse Baseline)

| `SanctionBasis` | Primary `RecoveryRoute` | Alternate `RecoveryRoute` | Resulting `AccessOutcome` | Cost / Reachability Rule |
| --- | --- | --- | --- | --- |
| `FALSE_ACCUSED_FRAME` | `FORMAL_APPEAL_TRIAL` | `SHADOW_BROKER_WORKAROUND` | `FULL_REINSTATED` | Evidence/hearing tick cost; full access restored |
| `REAL_TABOO_BREACH` | `CRISIS_PARDON_SERVICE` | `OUTSIDE_POLITY_RELOCATE` | `RESTRICTED_ESCORTED` | Multi-turn pardon service; no next-tick reset |
| `DEBT_DEFAULT_BAN` | `SHADOW_BROKER_WORKAROUND` | `CRISIS_PARDON_SERVICE` | `PARALLEL_HUB_UNLOCK` | Parallel hub opens alternate Act progression |
| `ANOMALY_QUARANTINE` | `CRISIS_PARDON_SERVICE` | `OUTSIDE_POLITY_RELOCATE` | `PERMANENT_EXILE_END` | Guaranteed outgoing edge to ending/exile arc |
