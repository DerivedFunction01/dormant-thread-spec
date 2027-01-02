# SUBN-NEW-06: Vehicle & Auxiliary-Chassis Docking Bay, Module Swap and Stranded-Bot Rescue State Machine

- Ticket ID: `SUBN-NEW-06`
- Priority: `P1` (`blocking`)
- Seed: Subnautica
- Owner Lane: `systems`
- Dependencies: `SUBN-NEW-02` (power-bus load shed and blackstart), `SUBN-NEW-10` (auxiliary chassis / vehicle coupling)
- Producer Status: `implemented_unverified` (awaiting independent verifier review)
- Scope: Pre-code deterministic specification only. Zero runtime LLM calls, zero visual or audio asset contracts.
- Anchors: `docs/lanes/LANE-D-MOBILITY-VEHICLES-FAUNA.md:1`, `docs/lanes/LANE-A-HARDWARE-COMPUTE-SPECS.md:1523`, `assets/coverage/mobility.json:1`

## 1. Orthogonal 4-Axis State Space (256 States)

The docking, module-swap, and stranded-recovery state machine defines four orthogonal axes yielding `4 x 4 x 4 x 4 = 256` discrete states per auxiliary vehicle or chassis unit:

1. `asset_state`:
   - `ACTIVE_PILOTED`
   - `DOCKED_CHARGING`
   - `PARKED_FIELD_IDLE`
   - `STRANDED_DEAD_BATTERY`
2. `dock_capability`:
   - `FIELD_TETHER_PORT`
   - `BASIC_GARAGE_BAY`
   - `FULL_DRYDOCK_GANTRY`
   - `EMERGENCY_TOW_RIG`
3. `module_slot_config`:
   - `SCOUT_LIGHT_ARRAY`
   - `CARGO_RACK_HAUL`
   - `HAZARD_SHIELD_POD`
   - `REPAIR_CRANE_ARM`
4. `rescue_mode`:
   - `SELF_SWAP_CELL`
   - `REMOTE_POD_TOW`
   - `MANUAL_FIELD_REPAIR`
   - `ABANDON_BEACON_MARK`

## 2. Docking and Rescue Schema Contract

Each tracked auxiliary vehicle or chassis exposes the following typed fields:

- `unit_id`: unique chassis identifier string
- `asset_state`: enum from Axis 1
- `dock_capability`: enum from Axis 2 (or `NONE` when undocked in open field)
- `module_slot_config`: enum from Axis 3
- `rescue_mode`: enum from Axis 4 (active recovery transition when stranded or disabled)
- `battery_soc_pct`: numeric state of charge `[0.0, 100.0]`
- `charge_rate_kw`: deterministic rate derived strictly from `dock_capability`:
  - `FIELD_TETHER_PORT`: trickle tether (`<= 1.5 kW`, field stabilization only)
  - `BASIC_GARAGE_BAY`: standard bay (`<= 6.0 kW`, hot-swap light modules)
  - `FULL_DRYDOCK_GANTRY`: heavy gantry (`<= 18.0 kW`, full hull rebuild and heavy module reconfig)
  - `EMERGENCY_TOW_RIG`: recovery link (`0.5 kW` trickle plus tow-lock transport)
- `swap_tier_eligible`: `LIGHT_HOTSWAP_ONLY` (`SCOUT_LIGHT_ARRAY`), `STANDARD_BAY` (`CARGO_RACK_HAUL`), or `HEAVY_GANTRY_REQUIRED` (`HAZARD_SHIELD_POD`, `REPAIR_CRANE_ARM`)
- `beacon_coords`: `{zone_id, x, y, z, beacon_active}` retained whenever `rescue_mode == ABANDON_BEACON_MARK`
- `last_dock_tick`: integer monotonic tick index

## 3. Cross-Effects and Deterministic Recovery Rules

1. **Docking Capability x Asset State (`asset_state x dock_capability`):**
   - `DOCKED_CHARGING` requires physical connection to `FIELD_TETHER_PORT`, `BASIC_GARAGE_BAY`, or `FULL_DRYDOCK_GANTRY`.
   - `FULL_DRYDOCK_GANTRY` is strictly required for heavy hull rebuilds and swapping `HAZARD_SHIELD_POD` or `REPAIR_CRANE_ARM` modules.
   - `BASIC_GARAGE_BAY` supports standard charge and light hot-swap of `SCOUT_LIGHT_ARRAY` or `CARGO_RACK_HAUL`.
   - `FIELD_TETHER_PORT` supports trickle charge and emergency cell handoff only; no structural rebuilds or heavy swaps.
2. **Stranded Recovery Transitions (`STRANDED_DEAD_BATTERY x rescue_mode`):**
   - A unit in `STRANDED_DEAD_BATTERY` (`battery_soc_pct == 0.0`) cannot transition directly to `ACTIVE_PILOTED`.
   - Legal recovery exits require an explicit `rescue_mode`:
     - `SELF_SWAP_CELL`: operator installs a charged spare cell in the field -> transitions to `PARKED_FIELD_IDLE` with `battery_soc_pct > 0.0`, then `ACTIVE_PILOTED`.
     - `REMOTE_POD_TOW`: `EMERGENCY_TOW_RIG` locks unit and hauls to a bay -> transitions to `DOCKED_CHARGING` at destination bay.
     - `MANUAL_FIELD_REPAIR`: restores damaged power/drive linkage enough for tether or tow handoff.
     - `ABANDON_BEACON_MARK`: leaves unit in place with `beacon_active == true` and persisted `beacon_coords` so later retrieval never soft-locks.
3. **Power-Bus Integration (`SUBN-NEW-02`):**
   - `DOCKED_CHARGING` draws load from the host bay power bus; if the host bus enters `ISOLATED_CUT` or load shed, `charge_rate_kw` throttles or halts deterministically.

## 4. Illegal-Combo Guardrails

Implementations and validation harnesses must reject the following invalid combinations:

1. `PARKED_FIELD_IDLE` without `FIELD_TETHER_PORT` (or higher bay) must NOT receive instant `FULL_DRYDOCK_GANTRY` hull rebuilds.
2. `STRANDED_DEAD_BATTERY` must NOT transition directly to `ACTIVE_PILOTED` prior to a valid `rescue_mode` recharge or tow step.
3. `HAZARD_SHIELD_POD` or `REPAIR_CRANE_ARM` heavy module swaps must NOT execute on `FIELD_TETHER_PORT` or `EMERGENCY_TOW_RIG`.
4. `ABANDON_BEACON_MARK` must NOT clear `beacon_coords` or delete the chassis record while unrecovered.

## 5. Anti-Collapse Baseline Matrix (Representative Rows)

Auxiliary vehicles and chassis must obey explicit docking, swap, and stranded-recovery transitions rather than teleporting back to base.

| Asset State | Dock Capability | Module Slot Config | Rescue Mode | Deterministic Outcome |
| --- | --- | --- | --- | --- |
| `ACTIVE_PILOTED` | `FIELD_TETHER_PORT` | `SCOUT_LIGHT_ARRAY` | `SELF_SWAP_CELL` | Field cell swap permitted after park; zero instant rebuild |
| `DOCKED_CHARGING` | `BASIC_GARAGE_BAY` | `CARGO_RACK_HAUL` | `MANUAL_FIELD_REPAIR` | Standard bay recharge (`<= 6.0 kW`); cargo swap allowed |
| `DOCKED_CHARGING` | `FULL_DRYDOCK_GANTRY` | `REPAIR_CRANE_ARM` | `MANUAL_FIELD_REPAIR` | Heavy gantry rebuild and crane arm swap eligible |
| `DOCKED_CHARGING` | `FULL_DRYDOCK_GANTRY` | `HAZARD_SHIELD_POD` | `SELF_SWAP_CELL` | Fast gantry charge (`<= 18.0 kW`); shield pod swap eligible |
| `PARKED_FIELD_IDLE` | `FIELD_TETHER_PORT` | `SCOUT_LIGHT_ARRAY` | `SELF_SWAP_CELL` | Trickle tether stabilization only; no heavy swap |
| `STRANDED_DEAD_BATTERY` | `EMERGENCY_TOW_RIG` | `CARGO_RACK_HAUL` | `REMOTE_POD_TOW` | Unit towed back to bay; enters `DOCKED_CHARGING` |
| `STRANDED_DEAD_BATTERY` | `FIELD_TETHER_PORT` | `SCOUT_LIGHT_ARRAY` | `SELF_SWAP_CELL` | Spare cell restores SoC; unlocks `PARKED_FIELD_IDLE` |
| `STRANDED_DEAD_BATTERY` | `EMERGENCY_TOW_RIG` | `HAZARD_SHIELD_POD` | `ABANDON_BEACON_MARK` | Unit left parked with `beacon_active == true` and coords saved |

## 6. Acceptance Criteria and Verification Checks

- **AC-1:** Docking state machine defines charge rate, swap eligibility, and stranded rescue transitions across all 256 states.
- **AC-2:** Abandoned units retain active `beacon_coords` for deterministic later retrieval.
- **VC-1 (No Direct Drive):** Transition test rejects `STRANDED_DEAD_BATTERY -> ACTIVE_PILOTED` without an intermediate `rescue_mode` step.
- **VC-2 (Heavy Swap Gate):** Swap test confirms `FULL_DRYDOCK_GANTRY` is required for `HAZARD_SHIELD_POD` and `REPAIR_CRANE_ARM` reconfiguration.
- **VC-3 (Beacon Persistence):** Abandonment test verifies `ABANDON_BEACON_MARK` keeps `beacon_active == true` and exact retrieval coordinates.
