# BESTIARY-WIRE-01: Act 1 Mana-Reactive Fauna Slice Wiring (5-Axis Matrix)

Owner ticket: `BESTIARY-WIRE-01` (5-axis matrix: 8 x 6 x 4 x 4 x 4 = 3072 interaction cells). Status: `implemented_unverified`.
Cross-references: `GATE-XWIRE-01`, `NOISE-SIG-01`, `MOB-SOC-01`, `assets/coverage/bestiary.json`, `data/slices/slice_01..slice_06`.

## Orthogonal Axes and Exact Member Enums

- `species_id`: `B-24_LUMEN_JELLY`, `B-02_ARC_HORN_STAG`, `B-25_NULL_MOTH`, `B-27_RUIN_SENTINEL_GOLEM`, `B-21_VAULT_CENTIPEDE`, `B-18_PULSE_RAY`, `B-05_COPPER_MITE`, `B-09_REFERENCE_FAUNA`
- `slice_band`: `SLICE_01_OPENING`, `SLICE_02_TRANSITION`, `SLICE_03_REGIONAL`, `SLICE_04_ORIGIN`, `SLICE_05_RECOVERY`, `SLICE_06_ENDINGS`
- `mana_cue_channel`: `EM_DISCHARGE_RIPPLE`, `ACOUSTIC_STRIDULATION`, `THERMAL_SCORCH_TRACE`, `MINERAL_CORROSION_FILM`
- `behavioral_state`: `DORMANT_GRAZING`, `CURIOUS_APPROACH`, `TERRITORIAL_AGGRESSION`, `BLOOM_SWARM`
- `player_interaction_outcome`: `PASSIVE_OBSERVE_LOG`, `SIGNAL_DISRUPTION`, `HARVEST_OR_SALVAGE`, `EVASIVE_WITHDRAWAL`

## Illegal-Combo Guardrails

- `B-27_RUIN_SENTINEL_GOLEM` cannot enter `BLOOM_SWARM` (solitary construct species).
- No Act 1 fauna encounter may grant live human or sapient contact or human-speech clues.
- `SLICE_01_OPENING` cannot place lethal `TERRITORIAL_AGGRESSION` apex ambushes on the Day-0 spawn tile before first diagnostic action.

## Species-Specific Sensory Cue and Slice Wiring Table (Anti-Collapse)

| `species_id` | Target `slice_band` | Primary `mana_cue_channel` | Unique Physical / Sensory Cue | Default State / Outcome |
| --- | --- | --- | --- | --- |
| `B-24_LUMEN_JELLY` | `SLICE_01_OPENING` | `EM_DISCHARGE_RIPPLE` | Translucent bell pulses pale cyan rings in wet shale seep puddles | `DORMANT_GRAZING` / `PASSIVE_OBSERVE_LOG` |
| `B-02_ARC_HORN_STAG` | `SLICE_02_TRANSITION` | `EM_DISCHARGE_RIPPLE` | Antler tines snap dry ozone arcs across brush ahead of storm fronts | `TERRITORIAL_AGGRESSION` / `EVASIVE_WITHDRAWAL` |
| `B-25_NULL_MOTH` | `SLICE_03_REGIONAL` | `ACOUSTIC_STRIDULATION` | Velvet wingbeats mute relay clicks into clipped dead-air flutter | `CURIOUS_APPROACH` / `SIGNAL_DISRUPTION` |
| `B-27_RUIN_SENTINEL_GOLEM` | `SLICE_04_ORIGIN` | `THERMAL_SCORCH_TRACE` | Basalt joint vents sear crisp rectangular soot arcs along lintels | `TERRITORIAL_AGGRESSION` / `EVASIVE_WITHDRAWAL` |
| `B-21_VAULT_CENTIPEDE` | `SLICE_03_REGIONAL` | `MINERAL_CORROSION_FILM` | Segmented feet leave bitter verdigris etch trails on iron piping | `CURIOUS_APPROACH` / `HARVEST_OR_SALVAGE` |
| `B-18_PULSE_RAY` | `SLICE_05_RECOVERY` | `EM_DISCHARGE_RIPPLE` | Flat gill-slits ripple flooded conduit silt at steady 2 Hz cadence | `DORMANT_GRAZING` / `PASSIVE_OBSERVE_LOG` |
| `B-05_COPPER_MITE` | `SLICE_01_OPENING` | `MINERAL_CORROSION_FILM` | Pinpoint rust-red colonies pit exposed copper bus leads overnight | `BLOOM_SWARM` / `SIGNAL_DISRUPTION` |
| `B-09_REFERENCE_FAUNA` | `SLICE_02_TRANSITION` | `ACOUSTIC_STRIDULATION` | Baseline clicking ridge-grazer used to calibrate Act 1->2 trail logs | `DORMANT_GRAZING` / `PASSIVE_OBSERVE_LOG` |
