# SUBN-NEW-11: Ecological Contamination, Quarantine Airlock Cycles and Escalating Global Mission Clock

- Ticket ID: `SUBN-NEW-11`
- Priority: `P1` (`blocking`)
- Seed: Subnautica
- Owner Lanes: `world_merger`, `systems`, `narrative`
- Dependencies: `WORLD-SIM-MORTALITY-01` (shared tick world mortality/clock), `SUBN-NEW-01` (habitat integrity and bulkhead isolation)
- Producer Status: `implemented_unverified` (awaiting independent verifier review)
- Scope: Pre-code deterministic specification only. Zero runtime LLM calls, zero visual or audio asset contracts.
- Anchors: `docs/lanes/LANE-I-SITES-RUINS-CAMPS-TOWNS-ECOSYSTEMS.md:1332`, `docs/lanes/LANE-G-SYSTEMIC-FLORA-ECOLOGY.md:1436`, `docs/lanes/LANE-E-HUMAN-PERSONAS-FACTIONS.md:1537`

## 1. Orthogonal 4-Axis State Space (256 States)

The contamination, quarantine airlock, spread-tier, and global mission clock state machine defines four orthogonal axes yielding `4 x 4 x 4 x 4 = 256` discrete states per monitored hub/watershed cell:

1. `contamination_vector`:
   - `SPORE_SURFACE_DUST`
   - `WATERBORNE_MICROBE`
   - `VECTOR_FAUNA_BITE`
   - `AIRBORNE_PLUME`
2. `airlock_cycle_state`:
   - `CLEAN_NOMINAL`
   - `DECON_CYCLE_ACTIVE`
   - `BYPASSED_BREACH`
   - `LOCKED_QUARANTINE`
3. `spread_tier`:
   - `CONTAINED_SITE`
   - `LOCAL_WATERSHED`
   - `MULTI_TOWN_ALERT`
   - `PLANETARY_CRISIS`
4. `global_clock_phase`:
   - `EARLY_DORMANT`
   - `RISING_THRESHOLD`
   - `CRITICAL_WINDOW`
   - `POST_BREACH_ADAPT`

## 2. Contamination and Airlock Schema Contract

Each monitored habitat hub, settlement gate, or watershed node exposes the following typed fields:

- `node_id`: unique site/hub identifier string
- `contamination_vector`: enum from Axis 1
- `airlock_cycle_state`: enum from Axis 2
- `spread_tier`: enum from Axis 3
- `global_clock_phase`: enum from Axis 4 (monotonic world-level phase)
- `decon_ticks_remaining`: non-negative integer countdown while `airlock_cycle_state == DECON_CYCLE_ACTIVE`
- `decon_consumable_cost`: deterministic chemical/filter unit cost deducted per cycle (e.g., `SPORE_SURFACE_DUST`: `1`, `WATERBORNE_MICROBE`: `2`, `VECTOR_FAUNA_BITE`: `2`, `AIRBORNE_PLUME`: `3`)
- `contamination_flag`: boolean set true upon active ingress or `BYPASSED_BREACH` crossing
- `phase_tick_cursor`: monotonic integer tracking elapsed global ticks since `EARLY_DORMANT`

## 3. Cross-Effects and Monotonic Escalation Rules

1. **Vector x Airlock Cycle (`contamination_vector x airlock_cycle_state`):**
   - Crossing through `DECON_CYCLE_ACTIVE` waits `decon_ticks_remaining` ticks, deducts `decon_consumable_cost`, and clears surface/airborne carryover so the destination hub remains `CLEAN_NOMINAL`.
   - Crossing through `BYPASSED_BREACH` during active contamination skips decontamination, propagates `contamination_flag = true` across the airlock boundary, and increments risk toward the next `spread_tier`.
   - `LOCKED_QUARANTINE` halts routine ingress/egress until cleared by authorized decon or containment protocol.
2. **Global Mission Clock (`global_clock_phase`):**
   - `global_clock_phase` advances monotonically over elapsed world ticks: `EARLY_DORMANT -> RISING_THRESHOLD -> CRITICAL_WINDOW -> POST_BREACH_ADAPT`.
   - Zero-action waiting ticks never pause or roll back the clock phase; ignored early containment sites escalate `spread_tier` irreversibly toward `MULTI_TOWN_ALERT` and `PLANETARY_CRISIS`.
3. **Bulkhead Integration (`SUBN-NEW-01`):**
   - `SPORE_AEROSOL` and `WATER_FLOOD` breach events from `SUBN-NEW-01` bind directly to `SPORE_SURFACE_DUST`/`AIRBORNE_PLUME` and `WATERBORNE_MICROBE` vectors here; sealed bulkheads prevent cross-compartment spread while `airlock_cycle_state` governs hub boundary crossings.

## 4. Illegal-Combo Guardrails

Implementations and validation harnesses must reject the following invalid combinations:

1. `BYPASSED_BREACH` airlock crossing during active contamination must NOT leave destination hub quarantine status guaranteed `CLEAN_NOMINAL`.
2. `PLANETARY_CRISIS` must NOT revert to `EARLY_DORMANT` purely by waiting zero-action ticks.
3. `DECON_CYCLE_ACTIVE` must NOT complete with zero tick duration or zero `decon_consumable_cost` deducted.
4. `global_clock_phase` transitions must never decrement monotonically (`POST_BREACH_ADAPT` cannot step back to `CRITICAL_WINDOW`, `RISING_THRESHOLD`, or `EARLY_DORMANT`).

## 5. Anti-Collapse Baseline Matrix (Representative Rows)

Ignoring contamination vectors and bypassing airlocks must escalate real spread tiers and clock deadlines across settlements and habitats.

| Contamination Vector | Airlock Cycle State | Spread Tier | Global Clock Phase | Deterministic Outcome |
| --- | --- | --- | --- | --- |
| `SPORE_SURFACE_DUST` | `CLEAN_NOMINAL` | `CONTAINED_SITE` | `EARLY_DORMANT` | Nominal crossing; low background spore monitoring |
| `SPORE_SURFACE_DUST` | `DECON_CYCLE_ACTIVE` | `CONTAINED_SITE` | `EARLY_DORMANT` | Consumes ticks and `1` decon unit; hub stays clean |
| `WATERBORNE_MICROBE` | `BYPASSED_BREACH` | `LOCAL_WATERSHED` | `RISING_THRESHOLD` | `contamination_flag = true` crosses boundary; watershed escalates |
| `VECTOR_FAUNA_BITE` | `LOCKED_QUARANTINE` | `LOCAL_WATERSHED` | `RISING_THRESHOLD` | Gate sealed; triage and decon required before release |
| `AIRBORNE_PLUME` | `DECON_CYCLE_ACTIVE` | `MULTI_TOWN_ALERT` | `CRITICAL_WINDOW` | Heavy decon cycle (`3` units); slows regional expansion |
| `AIRBORNE_PLUME` | `BYPASSED_BREACH` | `MULTI_TOWN_ALERT` | `CRITICAL_WINDOW` | Cross-hub contamination spike; escalates toward planetary tier |
| `WATERBORNE_MICROBE` | `LOCKED_QUARANTINE` | `PLANETARY_CRISIS` | `POST_BREACH_ADAPT` | Irreversible adaptation regime; permanent mitigation burden |
| `SPORE_SURFACE_DUST` | `CLEAN_NOMINAL` | `PLANETARY_CRISIS` | `POST_BREACH_ADAPT` | Baseline cannot reset phase; adaptation rules persist |

## 6. Acceptance Criteria and Verification Checks

- **AC-1:** Contamination model couples `contamination_vector`, `airlock_cycle_state`, `spread_tier`, and `global_clock_phase` across all 256 states.
- **AC-2:** Decon cycles deterministically consume real tick time and consumable units.
- **VC-1 (Bypass Propagation):** Quarantine test verifies `BYPASSED_BREACH` propagates `contamination_flag = true` across the airlock boundary.
- **VC-2 (Clock Monotonicity):** Clock test confirms zero-action ticks advance `global_clock_phase` monotonically and never revert `PLANETARY_CRISIS` to `EARLY_DORMANT`.
- **VC-3 (Decon Cost):** Boundary test verifies `DECON_CYCLE_ACTIVE` fails to complete without deducting required `decon_consumable_cost` and ticks.
