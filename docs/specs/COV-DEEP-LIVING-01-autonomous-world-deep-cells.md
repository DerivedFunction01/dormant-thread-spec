# COV-DEEP-LIVING-01: Autonomous-World Deep Coverage Cell Promotion Plan

Owner ticket: `COV-DEEP-LIVING-01` (P2, `world_merger`, `non_blocking`). Status: `implemented_unverified`.
Cross-references: `TRACE-DECAY-01`, `WORLD-SIM-MORTALITY-01`, `DA-TIMING-MATRIX-01`.

## Priority Promotion Criteria (`thin`/`empty` -> `deep`/`covered`)

| Coverage Axis | Minimum Promotion Criteria for `deep` Status | Verification Signal |
| --- | --- | --- |
| Ecology & Resource Regeneration | Deterministic recharge curves across `DAYS` / `MONTHS` / `YEARS` plus harvest depletion flags | Non-static biomass/stock diff across off-screen ticks |
| Settlement Economy & Trade | Supply-shock pricing tied to `TRACE-DECAY-01` `economic_drift` tiers (`1.00x` -> `BARTER_COLLAPSE` / `BLACK_MARKET_SURGE`) | Price delta verified across at least two trade hubs |
| Faction Autonomy & Scheduling | Named faction patrol, repair, and ceasefire transitions independent of player proximity | Deterministic state delta with zero player input |
| Physical Scarring & Rumor Drift | All 4 `scar_surface` types and 4 `rumor_fidelity` tiers wired cleanly to scene text | Snapshot diff confirms mutated props and rumor tags |

## Invariants

- Promoting a coverage cell to `deep` requires executable/verifiable state deltas rather than static prose stubs.
- Cross-lane references MUST align with `TRACE-DECAY-01` (4-axis decay matrix) and `DA-TIMING-MATRIX-01` (`EARLY` / `ON_TIME` / `LATE` / `SOLO`).
- Any cell lacking a deterministic state-mutation delta remains `thin` until its test fixture passes.
