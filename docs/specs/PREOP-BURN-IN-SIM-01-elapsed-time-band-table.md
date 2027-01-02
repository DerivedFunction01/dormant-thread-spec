# PREOP-BURN-IN-SIM-01: Deterministic `elapsed_time_band` Burn-In Tick Table

Owner ticket: `PREOP-BURN-IN-SIM-01` (P1, `world_merger`, `blocking`). Status: `implemented_unverified`.
Cross-references: `DT-GOLEM-REVENG-01`, `DT-CULTURE-PASSIVE-TRACE-01`, `DA-SIM-TICK-01`.

## Deterministic Burn-In Tick Table

| `elapsed_time_band` | Act 1 Ruin Mutation | Fauna Encroachment | Battery / MMRTG Drift | `OFF-*` Pre-Act 2 Pressure |
| --- | --- | --- | --- | --- |
| `DAYS` | Minimal dust accumulation; seals intact | Perimeter scouting only; burrows absent | Nominal baseline (`0-1%` thermal/charge drift) | Baseline low pressure; dormant triggers intact |
| `MONTHS` | Minor corrosion, roof seepage, loose fasteners | Active nesting inside unsealed bays; trail growth | Measurable self-discharge (`2-8%` drift; MMRTG stable) | Moderate drift; early autonomous patrol shifts |
| `YEARS` | Structural sag, silt burial, seized actuators | Climax colonization; predator dens near warm vents | Severe battery depletion (`>25%` capacity loss; MMRTG decay curve) | High baseline pressure; expanded Tier 1-3 passive traces |

## Invariants

- All `elapsed_time_band` burn-in ticks are deterministic functions of band + world seed (no runtime RNG divergence across replay).
- Act 1 zero-sapient rule holds strictly across `DAYS`, `MONTHS`, and `YEARS`: mutation outputs never spawn live sapient NPCs or confirmed settlements prior to Act 2 gates.
- `DT-GOLEM-REVENG-01` bench progression (`v0` -> `v3`) consumes the exact `elapsed_time_band` tokens defined here.
