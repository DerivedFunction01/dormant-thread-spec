# BOTW-NEW-12: Zero-Upgrade Reachability, Depleted-Stock Escape Hatch and Flag-Commutativity Validator

Owner ticket: `BOTW-NEW-12` (P0, 4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `GATE-XWIRE-01`, `TECH-TREE-01`, `sim/dt_sim_validator.py`, `tools/gate/check_multiturn_traversal.py`, `tools/gate/check_slice_integrity.py`.

## Orthogonal Axes and Exact Member Enums

- `upgrade_loadout_regime`: `ZERO_UPGRADE_BASE`, `MINIMAL_SCAVENGED`, `MID_TIER_BALANCED`, `MAX_TIER_LOADED`
- `critical_item_state`: `INTACT_CARRIED`, `LOST_ON_DEATH`, `DEPLETED_ZERO_STOCK`, `SUBSTITUTED_IMPROVISED`
- `visit_order_permutation`: `CANONICAL_ORDER`, `REVERSE_ZONE_ORDER`, `INTERLEAVED_SKIP`, `BACKTRACK_RECOVERY`
- `reachability_verdict`: `REACHABLE_CLEAN`, `REACHABLE_HIGH_COST`, `ESCAPE_HATCH_USED`, `SOFT_LOCK_FAIL`

## Illegal-Combo Guardrails

- `SOFT_LOCK_FAIL` cannot be masked as `REACHABLE_CLEAN` by injecting free test inventory.
- `REVERSE_ZONE_ORDER` cannot silently drop mandatory flag prerequisites; flag commutativity MUST hold across all >= 3 permutations.
- `DEPLETED_ZERO_STOCK` requires an explicit `ESCAPE_HATCH_USED` path or a non-zero `SOFT_LOCK_FAIL` exit code.

## Reachability and Commutativity Matrix (Anti-Collapse Baseline)

| `upgrade_loadout_regime` | `critical_item_state` | `visit_order_permutation` | Required `reachability_verdict` | Gate Assertion |
| --- | --- | --- | --- | --- |
| `ZERO_UPGRADE_BASE` | `INTACT_CARRIED` | `CANONICAL_ORDER` | `REACHABLE_CLEAN` | Base loadout clears critical path |
| `ZERO_UPGRADE_BASE` | `DEPLETED_ZERO_STOCK` | `INTERLEAVED_SKIP` | `ESCAPE_HATCH_USED` | Explicit escape hatch verified without free stock |
| `MINIMAL_SCAVENGED` | `SUBSTITUTED_IMPROVISED` | `REVERSE_ZONE_ORDER` | `REACHABLE_HIGH_COST` | Identical final Act flags across permutations |
| `MID_TIER_BALANCED` | `LOST_ON_DEATH` | `BACKTRACK_RECOVERY` | `REACHABLE_HIGH_COST` | Recovery loop exits without `SOFT_LOCK_FAIL` |
