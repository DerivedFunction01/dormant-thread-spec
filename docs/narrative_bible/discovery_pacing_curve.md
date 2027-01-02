# Discovery Pacing Curve (Headless Route Frames)

Canonical anchor: `docs/narrative_bible/README.md`. Spatial SSOT: `assets/routes.jsonl` (`8` inter-zone routes). Paired index: `docs/narrative_bible/zone_vignettes.md`. Zero visual or audio credit.

Each route records its verified identifier, endpoints, `hazard_class`, `sightline_cue`, and a **pending databank-reveal slot** aligned to `SEED-SUBNAUTICA-DATABANK` (graduated headless discovery without exposition dumps).

- `None`; `ZONE_0_CRATER`; `ZONE_1_APPROACH`; `LOW_EXPOSED_RIDGE`; Heading from Zone 0 Crater (Pod Crash Anchor) toward Zone 1 Approach Ridge (headless landmark anchor); LOG-R01 [ROUTE_Z0_Z1_RIM | POD_FALSE_FAULT_SWEEP | NOISE_FLOOR_AMBIGUOUS | HARDWARE_DRIFT]: Watchdog logs repeating 3.4 kHz chassis ripple along the rim scree with zero live voice traffic; actuator stays UNSET_ACT1 pending bench check.
- `None`; `ZONE_1_APPROACH`; `ZONE_2`; `LOW_BASIN_TERRAIN`; Heading from Zone 1 Approach Ridge toward Zone 2 Lower Basin (headless landmark anchor); LOG-R02 [ROUTE_Z1_Z2_BASIN | PIEZO_QUARTZ_COUPLING | REPEATABLE_LAB_DELTA | ENVIRONMENTAL_ANOMALY]: Unloaded quartz splinter produces repeatable voltage drift across wet basalt seams after wind gusts; zero sapient contact logged.
- `None`; `ZONE_2`; `ZONE_3`; `MODERATE_WEIR_CHANNEL`; Heading from Zone 2 Lower Basin toward Zone 3 Weir Valley (headless landmark anchor); LOG-R03 [ROUTE_Z2_Z3_WEIR | SHARD_BUS_CONTACT | REPEATABLE_LAB_DELTA | PREDECESSOR_ARTIFACT]: Corroded weir bus lug passes bounded low-current pulse only when dry salt crust clears; secondary sensor check required before promotion.
- `None`; `ZONE_3`; `ZONE_4`; `MODERATE_RIDGE_EXPOSURE`; Heading from Zone 3 Weir Valley toward Zone 4 Ridge Pass (headless landmark anchor); LOG-R04 [ROUTE_Z3_Z4_RIDGE | FAUNA_DISCHARGE_TRACE | NOISE_FLOOR_AMBIGUOUS | NON_HUMAN_FIELD]: Ridge fauna avoid wet copper pins during barometric drop; residual static tracks storm band rather than relay beacon.
- `None`; `ZONE_4`; `ZONE_5`; `MODERATE_PLATEAU_ISOLATION`; Heading from Zone 4 Ridge Pass toward Zone 5 Archive Plateau (headless landmark anchor); LOG-R05 [ROUTE_Z4_Z5_PLATEAU | PIEZO_QUARTZ_COUPLING | CROSS_SENSOR_CONFIRMED | ENVIRONMENTAL_ANOMALY]: Paired magnetometer and coil readings confirm repeating flux contour around plateau survey cairns across two dry passes.
- `None`; `ZONE_5`; `ZONE_6`; `HIGH_SCREE_INSTABILITY`; Heading from Zone 5 Archive Plateau toward Zone 6 Outer Scree Margin (headless landmark anchor); LOG-R06 [ROUTE_Z5_Z6_SCREE | SHARD_BUS_CONTACT | REPEATABLE_LAB_DELTA | PREDECESSOR_ARTIFACT]: Insulated scree junction leaks attenuated chirp under thermal flex; unshielded bare cores flagged for misfire risk.
- `None`; `ZONE_6`; `ZONE_7A_APPROACH`; `HIGH_THERMAL_APPROACH`; Heading from Zone 6 Outer Scree Margin toward Zone 7A Caldera Approach (headless landmark anchor); LOG-R07 [ROUTE_Z6_Z7A_APPROACH | POD_FALSE_FAULT_SWEEP | CROSS_SENSOR_CONFIRMED | HARDWARE_DRIFT]: Thermal vent harmonic couples directly into Pod telemetry bus; shielding toggle drops induced noise floor to baseline.
- `None`; `ZONE_7A_APPROACH`; `ZONE_7B_CALDERA`; `EXTREME_ACTIVE_CALDERA`; Heading from Zone 7A Caldera Approach toward Zone 7B Active Caldera (headless landmark anchor); LOG-R08 [ROUTE_Z7A_Z7B_CALDERA | FAUNA_DISCHARGE_TRACE | CROSS_SENSOR_CONFIRMED | NON_HUMAN_FIELD]: High-flux caldera plume forces active-gear containment lockout; bare inert traversal keeps passive ward triggers dark.

## Tension and Decompression Beats

Act 1 (Zones 0 to 2): Low tension at first sight, rising through curiosity and minor tool friction. Decompression beat follows the first rim tally verification, giving the reader a quiet pause before the quarry ledger conflict.

Act 2 (Zones 3 to 5): Sustained mid-to-high tension driven by competing local agendas, seal integrity anomalies, and rising Wh heat-loss constraints. Decompression beat sits inside the dry relay station rest between ridge deliveries, letting contradictory rumors settle without combat pressure.

Act 3 (Zones 6 to 7B): High tension compressing toward irreversible memory-pruning decisions and the thermal vent window. Final decompression beat occurs only if the player preserves the intact withdrawal margin (`N-END-SOLO`), leaving silence over a settled tally board rather than triumphal noise.

## Out-of-Order Discovery Pacing and `LOG-Z1-A..Z3-B` Site-to-Log Mapping (GAP-SUBN-07)

Status: implemented_unverified (extra_builder_2 producer landing; awaiting independent verifier closure).
Scope: Replaces pending databank-reveal placeholders with a deterministic, out-of-order-safe site-to-log mapping (`LOG-Z1-A` through `LOG-Z3-B`) inside `docs/narrative_bible/discovery_pacing_curve.md` (zero runtime LLM dependency, zero visual/audio asset contracts, preserves Act 1 zero-sapient invariant).

### 1. Site-to-Log Mapping Table (`LOG-Z1-A..Z3-B`)

Every log entry carries an explicit site anchor, era/phase anchor, physical discovery medium, and standalone meaning if read out of sequence:

| Log ID | Zone / Site Anchor | Era / Phase | Physical Medium & Clue Anchor | Tension Band | Standalone Out-of-Order Reading |
| --- | --- | --- | --- | --- | --- |
| `LOG-Z1-A` | `ZONE_1_APPROACH` (`RUIN-02`) | Era A (Terse Quartermaster, reconciled to LANE-K Sec 38.8) | Cold-stamped aluminum tally tag beside windbreak pin | Low / Curiosity | Establishes that an earlier survey team measured wind shear and left abruptly without dismantling the anchor |
| `LOG-Z1-B` | `ZONE_1_APPROACH` (`CAMP-01`) | Era B (Homesick Apprentice, reconciled to LANE-K Sec 38.8) | Wax-sealed maintenance card inside cracked junction box | Low / Friction | Notes a missing spindle bolt and warns future runners not to trust the ridge barometer during mist |
| `LOG-Z2-A` | `ZONE_2` (`RUIN-05`) | Era B (Skeptical Hydrologist, reconciled to LANE-K Sec 38.8) | Stenciled crate manifest & charcoal tally on slate wall | Low-Mid / Anomaly | Reveals quarry output stopped mid-shift while dry storage stayed locked from the inside |
| `LOG-Z2-B` | `ZONE_2` (`CAMP-04`) | Era C (Weary Medic, reconciled to LANE-K Sec 38.8) | Etched slate cairn wedge plus empty battery sleeve | Mid / Decompression | Gives a quiet human logistics note: two extra days of pack draw saved by retreating before floodwater |
| `LOG-Z3-A` | `ZONE_3` (`RUIN-07`) | Era A (Methodical Machinist, reconciled to LANE-K Sec 38.8) | Brass sluice plate stamped with water-level datum ticks | Mid / Conflict | Documents competing calibration marks where two repair shifts disagreed on safe gate clearance |
| `LOG-Z3-B` | `ZONE_3` (`CAMP-06`) | Era C (Quiet Archivist, reconciled to LANE-K Sec 38.8) | Dry-stored graphite rubbing of valve torque log | Mid-High / Warning | Confirms the weir relay tripped intentionally to preserve lower-basin seals rather than failing from wear |

### 2. Out-of-Order Discovery Matrix (Zero Soft-Lock Guarantees)

Players may enter Zones 1 to 3 via alternate ridges or bypass `CAMP-*` markers. Each sequence handles missing prerequisites deterministically:

- **Late-First (`LOG-Z3-B` before `LOG-Z1-A`):** The valve torque rubbing stands as an intriguing engineering mystery; finding `LOG-Z1-A` later retroactively frames the earlier wind-shear withdrawal as the same storm season.
- **Pair-Inverted (`LOG-Z2-B` before `LOG-Z2-A`):** Seeing the empty battery sleeve and retreat note first turns the locked quarry manifest into a forensic check rather than an exposition dump.
- **Single-Log Minimum (`1 of 6` found):** No main-route gate requires collecting all 6 logs. Route progression hinges on physical affordance (`ROUTE_PULL`, `SHELTER_ANCHOR`) while logs supply forensic context and risk foresight.
- **Zero-Exposition Rule:** Every log delivers concrete physical measurements, dates/shifts, or tool states rather than narrator summaries explaining the broader plot.

### 3. Pacing Rhythm and Invariants (`DPC-01..04`)

- `DPC-01` (Anchored Logs): Every `LOG-Z*` entry must bind both a site token (`ZONE_*` plus `RUIN-*` or `CAMP-*`) and an era/phase label.
- `DPC-02` (Out-of-Order Integrity): No log in `LOG-Z1-A..Z3-B` may contain a dangling pronoun or required prerequisite that makes it unintelligible when discovered first.
- `DPC-03` (Decompression Pairing): At least one `Low` or `Decompression` beat (`LOG-Z1-A`, `LOG-Z2-B`) must sit between every two escalating conflict/warning logs on the primary spine (`ZONE_0_CRATER` to `ZONE_3`).
- `DPC-04` (Pure-Text Headless Parity): Discovery flags and log availability resolve from node visitation booleans and physical state checks with zero runtime LLM calls and zero mandatory graphical/audio assets.

## MANA-DISC-01: Hybrid Mana Discovery 5-Axis Origin Note

Owner ticket: `MANA-DISC-01` (5-axis matrix: 4 x 3 x 4 x 4 x 8 = 1536 theoretical states). Status: `implemented_unverified`.
Unified origin default: `UNSET_ACT1` across `mana_discovery_origin` and `flag.mana_compute_origin` (eliminating `UNSET` vs `UNSET_ACT1` drift; zero live sapient contact in Act 1 discovery beats; zero runtime LLM APIs).
Axes: `discovery_channel` (`POD_FALSE_FAULT_SWEEP`, `PIEZO_QUARTZ_COUPLING`, `SHARD_BUS_CONTACT`, `FAUNA_DISCHARGE_TRACE`), `signal_confidence` (`NOISE_FLOOR_AMBIGUOUS`, `REPEATABLE_LAB_DELTA`, `CROSS_SENSOR_CONFIRMED`), `attribution_frame` (`HARDWARE_DRIFT`, `ENVIRONMENTAL_ANOMALY`, `NON_HUMAN_FIELD`, `PREDECESSOR_ARTIFACT`), `origin_flag_target` (`UNSET_ACT1`, `PLAYER_FULL`, `PLAYER_PARTIAL`, `PREDECESSOR_SEEDED`), `route_slot_reveal` (`ROUTE_Z0_Z1_RIM`..`ROUTE_Z7A_Z7B_CALDERA`).

### Cross-Lane Anchor Reconciliation (`DT-CULTURE-LOG-RECON-01`)

All six `LOG-Z1-A..Z3-B` site and era bindings above are reconciled verbatim to canonical `docs/lanes/LANE-K-NARRATIVE-BRANCHES-ENDINGS.md` Section 38.8 (`RUIN-02` / Era A, `CAMP-01` / Era B, `RUIN-05` / Era B, `CAMP-04` / Era C, `RUIN-07` / Era A, `CAMP-06` / Era C), preserving zero living Act 1 sapients and out-of-order intelligibility (`DPC-01..DPC-03`).

## DA-TIMING-MATRIX-01: Unified Discovery and Reveal Timing Matrix

Aligns narrative discovery beats, Act 1 zero-sapient boundaries, and post-Act 1 reveal escalations into a single deterministic timing matrix binding `LANE-K`, `LANE-E`, and `LANE-I`.

### 1. Phase and Beat Timing Matrix
- **Beat `T0_WAKE` (Act 1, `ZONE_0_POD`)**: Solo survival, pod telemetry, and inert salvage only. Zero live sapient NPCs, zero human voices, zero fresh contemporary handwriting.
- **Beat `T1_APPROACH` (Act 1, `ZONE_1_APPROACH`: `RUIN-02`, `CAMP-01`)**: Era A and Era B cultural logs paired with indirect `ACT1_TRACE_*` Tier 1-3 autonomous cast residue (`DT-CULTURE-PASSIVE-TRACE-01`).
- **Beat `T2_DEPTH` (Act 1, `ZONE_2`: `RUIN-05`, `CAMP-04`)**: Era B and Era C logs plus dormant mechanical relics (B-27 sentinel wedge opportunity gated until post-burn-in).
- **Beat `T3_THRESHOLD` (Act 1 Climax, `ZONE_3`: `RUIN-07`, `CAMP-06`)**: Era A and Era C synthesis logs; completes pre-contact pacing curve and unlocks Act 2 perimeter crossing.
- **Beat `T4_FIRST_CONTACT` (Act 2+, Inhabited Zones)**: Enables `observer_tech_familiarity` (`NONE`, `GUILD_CRAFT`, `MAGE_SCHOLAR`, `PRECURSOR_WITNESS`), `cover_armor_fit` / `behavior_cadence_score`, and four-channel leak checks (`acoustic_leak`, `rf_leak`, `thermal_leak`, `optical_leak`).

### 2. Invariant Gates
- **No Early Reveal (`no_early_sapient_gate`)**: Beats `T0_WAKE` through `T3_THRESHOLD` reject live human/sapient presence, voice dialogue, or fresh handwriting flags.
- **Single-Source Era Binding**: Site-to-era assignments match `docs/lanes/LANE-K-NARRATIVE-BRANCHES-ENDINGS.md` Section 38.8 without drift.
- **Post-Contact Escalation Floor**: `robot_reveal` requires either unmistakable optical/mechanical exposure or `PRECURSOR_WITNESS` `rf_leak` confirmation; minor leaks degrade cover margin before breaking cover.
