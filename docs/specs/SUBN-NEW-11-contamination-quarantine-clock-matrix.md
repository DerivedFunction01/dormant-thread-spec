# SUBN-NEW-11: Ecological Contamination, Quarantine Airlock Cycles and Escalating Global Mission Clock

Owner ticket: `SUBN-NEW-11` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `WORLD-SIM-MORTALITY-01`, `SUBN-NEW-01`, `docs/lanes/LANE-I-SITES-RUINS-CAMPS-TOWNS-ECOSYSTEMS.md`, `docs/lanes/LANE-G-SYSTEMIC-FLORA-ECOLOGY.md`, `docs/lanes/LANE-E-HUMAN-PERSONAS-FACTIONS.md`.

## Orthogonal Axes and Exact Member Enums

- `contamination_vector`: `SPORE_SURFACE_DUST`, `WATERBORNE_MICROBE`, `VECTOR_FAUNA_BITE`, `AIRBORNE_PLUME`
- `airlock_cycle_state`: `CLEAN_NOMINAL`, `DECON_CYCLE_ACTIVE`, `BYPASSED_BREACH`, `LOCKED_QUARANTINE`
- `spread_tier`: `CONTAINED_SITE`, `LOCAL_WATERSHED`, `MULTI_TOWN_ALERT`, `PLANETARY_CRISIS`
- `global_clock_phase`: `EARLY_DORMANT`, `RISING_THRESHOLD`, `CRITICAL_WINDOW`, `POST_BREACH_ADAPT`

## Illegal-Combo Guardrails

- `BYPASSED_BREACH` airlock crossing during active contamination cannot leave hub quarantine status guaranteed `CLEAN_NOMINAL`.
- `PLANETARY_CRISIS` cannot revert to `EARLY_DORMANT` purely by waiting zero-action ticks.
- Zero-action ticks advance `global_clock_phase` monotonically; decontamination cycles consume real tick time and consumables.

## Contamination, Quarantine and Clock Matrix (Anti-Collapse Baseline)

| `contamination_vector` | `airlock_cycle_state` | `spread_tier` | `global_clock_phase` | Quarantine / Clock Rule |
| --- | --- | --- | --- | --- |
| `SPORE_SURFACE_DUST` | `CLEAN_NOMINAL` | `CONTAINED_SITE` | `EARLY_DORMANT` | Baseline monitored containment; zero breach |
| `WATERBORNE_MICROBE` | `DECON_CYCLE_ACTIVE` | `LOCAL_WATERSHED` | `RISING_THRESHOLD` | Consumes real tick time and decon consumables |
| `VECTOR_FAUNA_BITE` | `BYPASSED_BREACH` | `MULTI_TOWN_ALERT` | `CRITICAL_WINDOW` | Propagates contamination flag across airlock |
| `AIRBORNE_PLUME` | `LOCKED_QUARANTINE` | `PLANETARY_CRISIS` | `POST_BREACH_ADAPT` | Irreversible without active cure/containment |
