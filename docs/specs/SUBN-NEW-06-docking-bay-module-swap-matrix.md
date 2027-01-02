# SUBN-NEW-06: Vehicle & Auxiliary-Chassis Docking Bay, Module Swap and Stranded-Bot Rescue State Machine

Owner ticket: `SUBN-NEW-06` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `SUBN-NEW-02`, `SUBN-NEW-10`, `assets/coverage/mobility.json`, `docs/lanes/LANE-D-MOBILITY-VEHICLES-FAUNA.md`, `docs/lanes/LANE-A-HARDWARE-COMPUTE-SPECS.md`.

## Orthogonal Axes and Exact Member Enums

- `asset_state`: `ACTIVE_PILOTED`, `DOCKED_CHARGING`, `PARKED_FIELD_IDLE`, `STRANDED_DEAD_BATTERY`
- `dock_capability`: `FIELD_TETHER_PORT`, `BASIC_GARAGE_BAY`, `FULL_DRYDOCK_GANTRY`, `EMERGENCY_TOW_RIG`
- `module_slot_config`: `SCOUT_LIGHT_ARRAY`, `CARGO_RACK_HAUL`, `HAZARD_SHIELD_POD`, `REPAIR_CRANE_ARM`
- `rescue_mode`: `SELF_SWAP_CELL`, `REMOTE_POD_TOW`, `MANUAL_FIELD_REPAIR`, `ABANDON_BEACON_MARK`

## Illegal-Combo Guardrails

- `PARKED_FIELD_IDLE` without `FIELD_TETHER_PORT` cannot receive instant `FULL_DRYDOCK_GANTRY` hull rebuilds.
- `STRANDED_DEAD_BATTERY` cannot drive away under `ACTIVE_PILOTED` power prior to charge/rescue.
- `FULL_DRYDOCK_GANTRY` MUST be required for heavy module reconfiguration; abandoned units keep active beacon coordinates for later retrieval.

## Docking Bay and Stranded-Bot Rescue Matrix (Anti-Collapse Baseline)

| `asset_state` | `dock_capability` | `module_slot_config` | `rescue_mode` | Docking / Rescue Rule |
| --- | --- | --- | --- | --- |
| `DOCKED_CHARGING` | `FULL_DRYDOCK_GANTRY` | `CARGO_RACK_HAUL` | `SELF_SWAP_CELL` | Heavy module swap permitted; full recharge |
| `ACTIVE_PILOTED` | `BASIC_GARAGE_BAY` | `SCOUT_LIGHT_ARRAY` | `MANUAL_FIELD_REPAIR` | Light hot-swap only; no drydock hull rebuild |
| `PARKED_FIELD_IDLE` | `FIELD_TETHER_PORT` | `HAZARD_SHIELD_POD` | `ABANDON_BEACON_MARK` | Retains active beacon coords for retrieval |
| `STRANDED_DEAD_BATTERY` | `EMERGENCY_TOW_RIG` | `REPAIR_CRANE_ARM` | `REMOTE_POD_TOW` | Rescue required before returning to `ACTIVE_PILOTED` |
