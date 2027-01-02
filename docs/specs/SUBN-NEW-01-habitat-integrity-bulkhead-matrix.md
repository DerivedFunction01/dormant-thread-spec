# SUBN-NEW-01: Habitat Structural Integrity, Flood/Spore Breach and Bulkhead Isolation State Machine

- Ticket ID: `SUBN-NEW-01`
- Priority: `P1` (`blocking`)
- Seed: Subnautica
- Owner Lanes: `systems`, `world_merger`
- Dependency: `SUBN-NEW-02` (power-bus load shed and blackstart contract)
- Producer Status: `implemented_unverified` (awaiting independent verifier review)
- Scope: Pre-code deterministic specification only. Zero runtime LLM calls, zero visual or audio asset contracts.
- Anchors: `docs/lanes/LANE-A-HARDWARE-COMPUTE-SPECS.md:1523`, `docs/lanes/LANE-I-SITES-RUINS-CAMPS-TOWNS-ECOSYSTEMS.md:1322`, `assets/coverage/hardware.json:1`

## 1. Orthogonal 4-Axis State Space (256 States)

The state machine defines four orthogonal axes yielding `4 x 4 x 4 x 4 = 256` discrete compartment states per habitat node:

1. `compartment_class`:
   - `MAIN_AIRLOCK`
   - `FABRICATOR_BAY`
   - `STORAGE_HOLD`
   - `POWER_ROOM`
2. `breach_agent`:
   - `WATER_FLOOD`
   - `SPORE_AEROSOL`
   - `THERMAL_SMOKE`
   - `PRESSURE_CRACK`
3. `isolation_state`:
   - `OPEN_CONNECTED`
   - `BULKHEAD_SEALED`
   - `EVACUATED_VENTED`
   - `FLOODED_OFFLINE`
4. `reinforcement_tier`:
   - `BASE_SKIN`
   - `PATCH_PLATED`
   - `RIB_REINFORCED`
   - `PRESSURE_HARDENED`

## 2. Compartment Graph Schema Contract

Each compartment node in the habitat adjacency graph exposes the following typed fields:

- `node_id`: unique compartment identifier string
- `compartment_class`: enum from Axis 1
- `breach_agent`: enum from Axis 2 (or `NONE` when dry and nominal outside the 256 fault states)
- `isolation_state`: enum from Axis 3
- `reinforcement_tier`: enum from Axis 4
- `adjacent_edges`: list of `{target_node_id, bulkhead_id, seal_state, flow_conductance}`
- `structural_margin_pct`: deterministic integrity margin in `[0, 100]`
- `failure_threshold_factor`: multiplier derived strictly from `reinforcement_tier`:
  - `BASE_SKIN`: `1.00`
  - `PATCH_PLATED`: `1.25`
  - `RIB_REINFORCED`: `1.60`
  - `PRESSURE_HARDENED`: `2.10`
- `bus_feed_state`: `NOMINAL_DRY`, `DEGRADED_SHED`, or `ISOLATED_CUT` (wired to `SUBN-NEW-02`)
- `contamination_level`: normalized `[0.0, 1.0]` hazard fill for the active `breach_agent`
- `last_transition_tick`: integer monotonic tick index

## 3. Cross-Effects and Deterministic Propagation Rules

1. **Adjacency Propagation (`compartment_class x breach_agent x isolation_state`):**
   - While an edge is `OPEN_CONNECTED`, active `WATER_FLOOD`, `SPORE_AEROSOL`, or `THERMAL_SMOKE` propagates compartment-by-compartment each tick into adjacent nodes at rate proportional to `flow_conductance`.
   - Transitioning the separating edge to `BULKHEAD_SEALED` sets `flow_conductance = 0.0` for `WATER_FLOOD`, `SPORE_AEROSOL`, and `THERMAL_SMOKE`, deterministically isolating dry adjacent rooms.
   - `PRESSURE_CRACK` stresses local `structural_margin_pct` first and propagates structural load delta to adjacent nodes only when a node crosses below `0.0` or loses bulkhead seating.
2. **Reinforcement Threshold Coupling (`reinforcement_tier`):**
   - Higher `reinforcement_tier` scales the depth and impact stress threshold required to initiate a `PRESSURE_CRACK` or widen an existing breach, reducing ingress rate and delaying transition to `FLOODED_OFFLINE`.
3. **Power-Bus Coupling (`SUBN-NEW-02`):**
   - A `POWER_ROOM` in `FLOODED_OFFLINE` automatically drops `bus_feed_state` to `ISOLATED_CUT`, triggering downstream load-shed and blackstart sequencing per `SUBN-NEW-02`.
   - A `FABRICATOR_BAY` loses active craft cycles when `bus_feed_state` is `ISOLATED_CUT` or when its `isolation_state` is `EVACUATED_VENTED` or `FLOODED_OFFLINE`.
4. **Evacuation and Recovery:**
   - `EVACUATED_VENTED` purges `SPORE_AEROSOL` and `THERMAL_SMOKE` faster than passive filtration, while requiring dry pressure equalization and intact bulkhead seals before returning to `OPEN_CONNECTED`.

## 4. Illegal-Combo Guardrails

Implementations and validation harnesses must reject the following invalid combinations:

1. `POWER_ROOM` with `isolation_state == FLOODED_OFFLINE` must NOT output `bus_feed_state == NOMINAL_DRY` without prior isolation and dewatering.
2. Any edge with `isolation_state == BULKHEAD_SEALED` must NOT allow unattenuated `SPORE_AEROSOL` spread into the adjacent sealed compartment.
3. `WATER_FLOOD` in `OPEN_CONNECTED` must NOT leave adjacent connected compartments unchanged past the single-tick propagation delay.
4. `BASE_SKIN` must NOT survive a depth or impact stress spike that exceeds the failure threshold of `PRESSURE_HARDENED`.

## 5. Anti-Collapse Baseline Matrix (Representative Rows)

Hull breaches must propagate compartment-by-compartment until sealed or repaired; an instant single-bar global habitat HP pool fails the gate.

| Compartment | Breach Agent | Isolation State | Reinforcement Tier | Deterministic Outcome |
| --- | --- | --- | --- | --- |
| `MAIN_AIRLOCK` | `WATER_FLOOD` | `OPEN_CONNECTED` | `BASE_SKIN` | Rapid ingress; spreads to adjacent rooms on next tick until sealed |
| `MAIN_AIRLOCK` | `WATER_FLOOD` | `BULKHEAD_SEALED` | `PATCH_PLATED` | Flood contained inside airlock; adjacent dry rooms remain nominal |
| `FABRICATOR_BAY` | `THERMAL_SMOKE` | `OPEN_CONNECTED` | `PATCH_PLATED` | Smoke migrates down corridor; operator visibility and craft rate degrade |
| `FABRICATOR_BAY` | `THERMAL_SMOKE` | `EVACUATED_VENTED` | `RIB_REINFORCED` | Smoke purged cleanly; bay offline until repressurized |
| `STORAGE_HOLD` | `SPORE_AEROSOL` | `BULKHEAD_SEALED` | `RIB_REINFORCED` | Spore plume quarantined; zero unattenuated leak across sealed bulkhead |
| `STORAGE_HOLD` | `PRESSURE_CRACK` | `OPEN_CONNECTED` | `BASE_SKIN` | Crack widens quickly under depth load; cascades toward `FLOODED_OFFLINE` |
| `POWER_ROOM` | `WATER_FLOOD` | `FLOODED_OFFLINE` | `BASE_SKIN` | Bus feed drops to `ISOLATED_CUT`; triggers `SUBN-NEW-02` load shed |
| `POWER_ROOM` | `PRESSURE_CRACK` | `BULKHEAD_SEALED` | `PRESSURE_HARDENED` | High stress margin resists breach; room isolated while backup bus holds |

## 6. Acceptance Criteria and Verification Checks

- **AC-1:** Compartment graph models adjacency, seal state, breach agent, and reinforcement thresholds across all 256 states.
- **AC-2:** Bulkhead closure deterministically isolates dry rooms from adjacent breach propagation.
- **VC-1 (Propagation):** Unit test confirms `BULKHEAD_SEALED` stops `WATER_FLOOD` and `SPORE_AEROSOL` spread into adjacent dry compartments.
- **VC-2 (Power Cut):** Integration test verifies `POWER_ROOM` transitioning to `FLOODED_OFFLINE` cuts `bus_feed_state` to `ISOLATED_CUT` and never reports `NOMINAL_DRY`.
- **VC-3 (Reinforcement):** Boundary test verifies increasing `reinforcement_tier` monotonically raises structural failure threshold (`1.00 < 1.25 < 1.60 < 2.10`).
