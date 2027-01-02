# SUBN-NEW-03: Non-Flat Route Energy Physics, Terrain Slope and Asymmetric Elevation Gating

- Ticket ID: `SUBN-NEW-03`
- Priority: `P1` (`blocking`)
- Seed: Subnautica
- Owner Lane: `systems`
- Dependency: `BOTW-NEW-05` (exertion, encumbrance, and shatter matrix)
- Producer Status: `implemented_unverified` (awaiting independent verifier review)
- Scope: Pre-code deterministic specification only. Zero runtime LLM calls, zero visual or audio asset contracts.
- Anchors: `assets/routes.jsonl:1`, `docs/lanes/LANE-D-MOBILITY-VEHICLES-FAUNA.md:1`, `assets/coverage/mobility.json:1`

## 1. Orthogonal 4-Axis State Space (256 States)

The route energy model defines four orthogonal axes yielding `4 x 4 x 4 x 4 = 256` discrete traversal states per directed route segment:

1. `directionality`:
   - `UPHILL_ASCENT`
   - `LEVEL_TRAVERSE`
   - `DOWNHILL_DESCENT`
   - `SWITCHBACK_LOOP`
2. `surface_friction_band`:
   - `HIGH_TRACTION_ROCK`
   - `LOOSE_SCREE_SLIP`
   - `MUD_OR_SILT_DRAG`
   - `ICE_LOW_FRICTION`
3. `payload_band`:
   - `UNLOADED_RECON`
   - `NOMINAL_PACK`
   - `HEAVY_SALVAGE_HAUL`
   - `OVERWEIGHT_LIMIT`
4. `shielding_state`:
   - `UNSHIELDED_BASE`
   - `DUST_GASKETED`
   - `THERMAL_WRAPPED`
   - `FULL_HAZMAT_SHELL`

## 2. Directed Edge Energy Schema Contract

Every directed edge `(A -> B)` derived from `assets/routes.jsonl` exposes the following deterministic fields:

- `edge_id`: directed identifier (`<from_node>-><to_node>`)
- `horizontal_distance_km`: non-negative segment length in km
- `elevation_delta_m`: signed climb `elev(B) - elev(A)` in meters
- `directionality`: enum from Axis 1 (`UPHILL_ASCENT` when `delta > 0`, `DOWNHILL_DESCENT` when `delta < 0`, `LEVEL_TRAVERSE` when `delta == 0`, `SWITCHBACK_LOOP` for flagged graded zigzags)
- `surface_friction_band`: enum from Axis 2
- `payload_band`: enum from Axis 3
- `shielding_state`: enum from Axis 4
- `grade_factor`: multiplier derived from `directionality` and `elevation_delta_m`:
  - `UPHILL_ASCENT`: `1.00 + 0.008 * abs(elevation_delta_m)` (strictly `> 1.00`)
  - `LEVEL_TRAVERSE`: `1.00`
  - `DOWNHILL_DESCENT`: `max(0.65, 1.00 - 0.003 * abs(elevation_delta_m))` (strictly `<= 1.00`, with braking floor)
  - `SWITCHBACK_LOOP`: `1.00 + 0.005 * abs(elevation_delta_m)` (lower peak grade penalty, longer path distance)
- `surface_multiplier`:
  - `HIGH_TRACTION_ROCK`: `1.00`
  - `LOOSE_SCREE_SLIP`: `1.28`
  - `MUD_OR_SILT_DRAG`: `1.42`
  - `ICE_LOW_FRICTION`: `1.55` (speed-capped under steep grade)
- `payload_multiplier`:
  - `UNLOADED_RECON`: `0.85`
  - `NOMINAL_PACK`: `1.00`
  - `HEAVY_SALVAGE_HAUL`: `1.35`
  - `OVERWEIGHT_LIMIT`: `1.75`
- `shielding_drag_multiplier`:
  - `UNSHIELDED_BASE`: `1.00`
  - `DUST_GASKETED`: `1.06`
  - `THERMAL_WRAPPED`: `1.12`
  - `FULL_HAZMAT_SHELL`: `1.22`
- `segment_energy_wh`: `base_wh_per_km * horizontal_distance_km * grade_factor * surface_multiplier * payload_multiplier * shielding_drag_multiplier`
- `nominal_speed_cap_pct`: integer `[15, 100]` reflecting traction and load gating

## 3. Cross-Effects and Asymmetric Traversal Rules

1. **Directional Asymmetry (`directionality x payload_band`):**
   - For any pair of nodes `(A, B)` with `elev(B) > elev(A)`, `segment_energy_wh(A -> B)` under `UPHILL_ASCENT` is strictly greater than `segment_energy_wh(B -> A)` under `DOWNHILL_DESCENT` at identical `surface_friction_band`, `payload_band`, and `shielding_state`.
   - `HEAVY_SALVAGE_HAUL` and `OVERWEIGHT_LIMIT` amplify both `Wh/km` and thermal/exertion draw on `UPHILL_ASCENT` and impose braking stability penalties on `DOWNHILL_DESCENT`.
2. **Shielding Drag on Loose/Soft Surfaces (`shielding_state x surface_friction_band`):**
   - `FULL_HAZMAT_SHELL` stacks mass and hydrodynamic/particulate drag penalties across `LOOSE_SCREE_SLIP` (`1.22 * 1.28 = 1.5616x`) and `MUD_OR_SILT_DRAG` (`1.22 * 1.42 = 1.7324x`).
3. **Switchback Trade-off:**
   - `SWITCHBACK_LOOP` reduces instantaneous steep-slope slip risk compared to direct `UPHILL_ASCENT` while trading extra horizontal distance and time for lower peak motor torque.

## 4. Illegal-Combo Guardrails

Implementations and validation harnesses must reject the following invalid combinations:

1. `UPHILL_ASCENT` energy cost must NEVER be lower than identical-segment `DOWNHILL_DESCENT` energy cost at equal `payload_band`, `surface_friction_band`, and `shielding_state`.
2. `OVERWEIGHT_LIMIT` must NOT traverse `ICE_LOW_FRICTION` steep slopes at nominal dry speed (`nominal_speed_cap_pct == 100`).
3. `HEAVY_SALVAGE_HAUL` must NOT yield equal or lower `Wh/km` than `UNLOADED_RECON` or `NOMINAL_PACK` on the same directed edge and shielding configuration.
4. `FULL_HAZMAT_SHELL` on `MUD_OR_SILT_DRAG` must NOT produce zero drag overhead compared to `UNSHIELDED_BASE`.

## 5. Anti-Collapse Baseline Matrix (Representative Rows)

Route energy calculations must exhibit measurable directional asymmetry and surface/payload scaling across all route segments; flat symmetric `Wh/km` estimates fail the gate.

| Directionality | Surface Friction | Payload Band | Shielding State | Multiplier (ex-elev) | Deterministic Outcome |
| --- | --- | --- | --- | --- | --- |
| `UPHILL_ASCENT` | `HIGH_TRACTION_ROCK` | `NOMINAL_PACK` | `UNSHIELDED_BASE` | `1.000x` | Baseline climb; strictly exceeds reverse descent cost |
| `DOWNHILL_DESCENT` | `HIGH_TRACTION_ROCK` | `NOMINAL_PACK` | `UNSHIELDED_BASE` | `1.000x` | Lower cost than climb; clamped at `0.65` braking floor |
| `LEVEL_TRAVERSE` | `HIGH_TRACTION_ROCK` | `UNLOADED_RECON` | `UNSHIELDED_BASE` | `0.850x` | Minimum baseline cruise energy draw |
| `UPHILL_ASCENT` | `LOOSE_SCREE_SLIP` | `HEAVY_SALVAGE_HAUL` | `FULL_HAZMAT_SHELL` | `2.108x` | High climb slip and drag; elevated battery depletion |
| `UPHILL_ASCENT` | `MUD_OR_SILT_DRAG` | `HEAVY_SALVAGE_HAUL` | `FULL_HAZMAT_SHELL` | `2.339x` | Severe silt suction plus hazmat drag penalty |
| `DOWNHILL_DESCENT` | `ICE_LOW_FRICTION` | `OVERWEIGHT_LIMIT` | `THERMAL_WRAPPED` | `3.038x` | Speed capped below nominal; high slide-arrest demand |
| `SWITCHBACK_LOOP` | `LOOSE_SCREE_SLIP` | `NOMINAL_PACK` | `DUST_GASKETED` | `1.357x` | Lower peak grade torque; longer path time |
| `LEVEL_TRAVERSE` | `ICE_LOW_FRICTION` | `OVERWEIGHT_LIMIT` | `FULL_HAZMAT_SHELL` | `3.309x` | Maximum flat traction penalty; speed cap enforced |

## 6. Acceptance Criteria and Verification Checks

- **AC-1:** Route cost function accounts for elevation delta, surface friction, payload mass, and shielding drag across all 256 states.
- **AC-2:** Asymmetry invariants hold over all directed edges in `assets/routes.jsonl`.
- **VC-1 (Asymmetry):** Unit test verifies `cost(A->B uphill) > cost(B->A downhill)` for every non-zero elevation edge at equal payload and shielding.
- **VC-2 (Payload):** Monotonicity test confirms `UNLOADED_RECON < NOMINAL_PACK < HEAVY_SALVAGE_HAUL < OVERWEIGHT_LIMIT` in `Wh/km`.
- **VC-3 (Ice Gating):** Guardrail test confirms `OVERWEIGHT_LIMIT` on `ICE_LOW_FRICTION` steep slopes enforces `nominal_speed_cap_pct < 100`.
