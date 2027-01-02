# TRACE-DECAY-01: Elapsed-Time Environmental Scarring and Rumor Drift (4-Axis Matrix)

Owner ticket: `TRACE-DECAY-01` (P2, `world_merger`, `non_blocking`). Status: `implemented_unverified`.
Lanes: `world_merger`, `narrative`. Dependency: `WORLD-SIM-MORTALITY-01`.
Anchors: `docs/narrative_bible/OPENING-MATRIX-WINNING-CANDIDATES.md:87-95`, `docs/lanes/LANE-I-SITES-RUINS-CAMPS-TOWNS-ECOSYSTEMS.md`, `docs/lanes/LANE-E-HUMAN-PERSONAS-FACTIONS.md`.

## Orthogonal 4-Axis Dimensions (`4 x 4 x 4 x 4 = 256` Decay/Drift States)

1. `elapsed_band`: `IMMEDIATE_T0`, `DAYS_1_TO_30`, `MONTHS_1_TO_12`, `YEARS_PLUS` (contiguous brackets closing days 7-30 and months 11-12 gaps).
2. `scar_surface`: `STRIPPED_RELAY_TOWER`, `FLOODED_PORT_DOCK`, `OVERGROWN_HEARTH`, `COLLAPSED_MINE_PORTAL`.
3. `economic_drift`: `STABLE_BASELINE`, `PRICE_INFLATION_SPIKE`, `BARTER_COLLAPSE`, `BLACK_MARKET_SURGE`.
4. `rumor_fidelity`: `DIRECT_LOG_VERIFIED`, `MINOR_OMISSION_DRIFT`, `CONFLICTING_HEARSAY`, `MYTHOLOGIZED_CORRUPTED`.

## Deterministic Transition Matrix

| `elapsed_band` | Physical Scar Progression (`scar_surface`) | `economic_drift` Shift | `rumor_fidelity` Tier |
| --- | --- | --- | --- |
| `IMMEDIATE_T0` | Fresh baseline; seals intact, fasteners clean | `STABLE_BASELINE` (`1.00x` nominal) | `DIRECT_LOG_VERIFIED` |
| `DAYS_1_TO_30` | Surface dust, minor copper tarnish, damp berth edge | `PRICE_INFLATION_SPIKE` (`1.15x-1.40x` on supply shock) | `MINOR_OMISSION_DRIFT` |
| `MONTHS_1_TO_12` | Fastener rust, flooded berths, stripped copper, moss encroachment | `BARTER_COLLAPSE` or regional rationing | `CONFLICTING_HEARSAY` |
| `YEARS_PLUS` | Deep structural decay, overgrown hearths, collapsed portals | `BLACK_MARKET_SURGE` on intact salvage cores | `MYTHOLOGIZED_CORRUPTED` (unless log-anchored) |

## Illegal-Combo Guardrails & Anti-Collapse Rule

- `IMMEDIATE_T0` MUST NOT emit `OVERGROWN_HEARTH` or `MYTHOLOGIZED_CORRUPTED` without an explicit predecessor history flag.
- `DIRECT_LOG_VERIFIED` MUST NOT degrade below minor checksum warning unless a hardware corruption or pruning event fires.
- Anti-collapse rule: advancing `elapsed_band` or off-screen tick count deterministically mutates at least one physical scar state, one price/stock index, and one rumor fidelity tier across `IMMEDIATE_T0` -> `DAYS_1_TO_30` -> `MONTHS_1_TO_12` -> `YEARS_PLUS`.
