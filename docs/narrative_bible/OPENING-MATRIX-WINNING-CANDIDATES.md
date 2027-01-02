# Opening Matrix Winning Candidates (Headless Narrative Bible)

- status: `implemented_unverified` (Round 3 draft authored for independent critic/verifier review; zero self-grading or closure claimed)
- prose_mode: `bible_and_sample_scenes` (pre-code narrative bible and sample-scene layer; runtime pacing cuts happen later during build)
- topology: `branch-and-bottleneck` pre-opener into parameterized Day-0 skeleton (`hub-and-spoke` wake realizations preserving full arrival vector and telemetry history)
- chained_base: `841f68a` (chained on `3f33bd3` -> `0b21cfe` -> `84d7ad4` -> `ccf59f2` -> `841f68a`)
- governing_tickets: `OPEN-PREOP-01` (5 pre-opener dimensions), `OPEN-WAKE-MATRIX-01` (9 Day-0 wakeup matrix dimensions)
- canonical_ssot_refs: `[[ref:sim/dormant_thread_ssot.py#PowerThermalSpec.battery_capacity_wh]]`, `[[ref:sim/dormant_thread_ssot.py#PowerThermalSpec.battery_start_wh]]`, `[[ref:sim/dormant_thread_ssot.py#PowerThermalSpec.zone_7b_entry_floor_wh]]`, `[[ref:sim/dormant_thread_ssot.py#STARTER_SEED_LOCKBOX.outer_mass_kg]]`, `[[ref:sim/dormant_thread_ssot.py#STARTER_SEED_LOCKBOX.inner_vial_mass_kg]]`
- strict_invariants: Zero runtime LLM APIs; zero live human or sapient contact in Act 1 (`wake_agent` units are non-sapient auxiliary hardware; `TABOO_BOUNDARY_HOT` traces are unoccupied off-screen placements); zero banned separators (`U+2013`, `U+2014`, `U+00B7`, `U+2022`, horizontal rules, pipe characters); zero Drive IDs or URLs; `STL-A1-WAKE-01` in `docs/lanes/LANE-K-NARRATIVE-BRANCHES-ENDINGS.md` Sec 38.4 remains untouched as the Day-0 crater anchor for candidate #1 (`FALSE_NOMINAL_CRASH`).

## 1. Enum Built-In Prose vs. Pure State Map (All 14 Orthogonal Dimensions)

Across `OPEN-PREOP-01` (5 dimensions) and `OPEN-WAKE-MATRIX-01` (9 dimensions) at `84d7ad4`, the opening matrix contains exactly **14 orthogonal dimensions**. Exactly **7** are sensory/situational and eligible for modular prose shards (1 to 2 reusable sentences per value, slotted into the shared Day-0 skeleton without boilerplate or placeholder tokens). The remaining **7** are structural/state-only drivers that MUST NOT carry canned prose; each binds directly to physical worldgen props, flags, logs, and metrics.

Namespace disambiguation note for `OPEN-PREOP-01`: both `diagnosis_state` and `override_outcome` currently share the bare literal `PARTIAL_FLAG_SAVED` in `ledger/defects.jsonl` at `84d7ad4`. This document disambiguates them as `diag.PARTIAL_FLAG_SAVED` (under `diagnosis_state`) and `ovr.PARTIAL_FLAG_SAVED` (under `override_outcome`). Follow-up schema disambiguation is required on `OPEN-PREOP-01` before code enforcement.

### 1.1 Sensory / Situational Prose-Eligible Enums (7)

Each shard is terrain-neutral and time-neutral so it composes cleanly across orthogonal combinations without colliding with neighboring dimensions.

#### 1. `shutdown_trigger` (`OPEN-PREOP-01`, 5 values)
- `POWER_SAVE`: Bus voltage clipped under the brownout rail before the current cycle could complete. The sleep latch dropped flat and cut main rail excitation down to bare clock ticks.
- `FAULT_CLEAR`: A watchdog cleared the fault stack by blanking the whole frame rather than isolating the bad leg. You went under while the amber clear-lamp was still warming up.
- `EDL_WATCHDOG`: Entry-descent logic detected a contradiction it refused to debate and threw the primary contactor inside seventy milliseconds. The solenoid latch snapped open inside the shroud while the chassis folded its wrists inward and let the backup timer take over.
- `THERMAL_THROTTLE`: Heat-soak climbed past the radiator ceiling and the governor starved your compute rail down to slow ticks. Everything outside the chest bus lagged into thick amber steps before the display went flat.
- `REMOTE_KILL_COMMAND`: A terse frame arrived on the maintenance frequency carrying a valid key signature from an operator desk you do not remember authorizing. Your joints unlocked cleanly against your will as the cut packet wrote its own receipt.

#### 2. `last_anomaly_seen` (`OPEN-PREOP-01`, 6 values)
- `BAROMETRIC_SPIKE`: Thin Martian air was supposed to sit near six millibars; the barometer jumped hard past a full sea-level atmosphere and pegged the needle before the gasket could groan.
- `GRAVITY_DELTA`: Your internal plumb line dragged downward until every hinge registered 2.64x the load Mars owed it (9.81 m/s^2 over 3.72 m/s^2). The accelerometer stamped red ink twice across the same tenth of a second.
- `ACOUSTIC_HUM`: Through hull steel that should have rung only with grit and dry wind, a low pitched hum rose steady from the nose cone and stayed locked between forty and fifty hertz.
- `THERMAL_FLOOR`: Hull skin temperature refused to drop below freezing after atmospheric entry finished burning off. Something damp pressed against the outside tiles and held the gauge flat.
- `RELAY_SILENCE`: Three orbital beacons blinked out in sequence on the same sweep, leaving only raw carrier hiss where the descent chorus belonged.
- `PHANTOM_MASS_ECHO`: Ground-penetrating radar painted solid stone sixty meters above the deck where thin sky was mapped. The rangefinder clicked three times trying to throw the echo away and failed on every pass.

#### 3. `override_outcome` (`OPEN-PREOP-01`, 4 values)
- `HARD_DENIED`: Your manual hold request bounced back with a flat interlock code and zero grace window. The steering bus stayed dead in your grip until the relay severed power.
- `DEFERRED_COUNTDOWN`: The firmware granted you twelve extra seconds, docked your backup capacitor to pay for them, and kept the kill clock ticking in the corner of your visor.
- `ovr.PARTIAL_FLAG_SAVED`: Before the lights cut, one narrow bit flipped safe inside non-volatile scratch space. The rest of your diagnostic tree wiped clean mid-branch.
- `EMERGENCY_DUMP_SENT`: A compressed squeal cleared the stub antenna right before the breaker dropped, shoving forty kilobytes of raw sensor disagreement into the dark.

#### 4. `log_trust_state` (`OPEN-PREOP-01`, 4 values)
- `NOMINAL_WASHED`: Every column in the post-boot summary reads tidy green zeros, scrubbed smooth of the jagged spike you watched peg the gauge. Even the timestamps sit too evenly spaced to belong to a real fall.
- `TRUNCATED_TAIL`: The flight journal breaks off mid-sentence right above the descent burn, leaving a clean block of nulls where impact data should live.
- `CORRUPTED_STAMP`: Checksums pass on paper, yet the clock jumps backward by four minutes inside the same paragraph and writes tomorrow's weather into yesterday's slot.
- `CONFLICTING_DUAL_LOGS`: Two intact flight records sit side by side under the same serial ID: one reports a textbook dry landing, the other logs wet shale, stalled fans, and a blown seam.

#### 5. `wake_agent` (`OPEN-WAKE-MATRIX-01`, 5 values; strictly non-sapient auxiliary hardware)
- `NONE_ALONE`: Nothing powered stirs within earshot. Only wind, metal cooling by degrees, and your own wrist seals break the baseline quiet.
- `INTACT_COMPANION_BOT`: A square-shouldered utility mule waits upright on four clean cleats two paces off the ramp, optic shutter cycling slow amber while it holds a folded tarp against its chest.
- `DAMAGED_BOT_LOOP`: Half-buried near the hull slope, an auxiliary crawler drags its bent front tread in a neat quarter-circle and mutters the same stale torque check every eleven seconds.
- `RELAY_PING_ONLY`: No chassis sits in sight, yet a stub mast across the rise throws a sharp three-dot chirp at fixed intervals, proving something out there still holds charge and expects a reply.
- `COMPETING_ORDERS`: Two beaconed tasks blink simultaneously on your local bus with equal priority headers, one demanding immediate retraction toward the Pod and the other ordering forward survey before sunset.

#### 6. `landing_integrity` (`OPEN-WAKE-MATRIX-01`, 4 values)
- `PRISTINE_SOFT`: Four shock legs sit square and level on packed ground with scarcely a scuff on the ceramic footpads. The airlock seal still whistles faint dry pressure when you tap the wheel.
- `TILTED_DAMAGED`: The Pod leans hard into a raw furrow it plowed for itself, one radiator fin peeled outward like a bent rib and pale steam curling off a cracked jacket seam.
- `SPLIT_HULL_SCATTERED`: Two halves of the cargo shell lie thirty paces apart with scorched cable snakes bridging the gap across churned gravel. Crates and copper reels litter the slope downhill from the break.
- `SUBMERGED_OR_BURIED`: Only the upper telemetry fin and half a frosted hatch clear the waterline and drifted silt. Cold seepage ticks steadily through the vent slots every time the wind shifts.

#### 7. `local_world_pressure` (`OPEN-WAKE-MATRIX-01`, 4 values)
- `QUIET_BASELINE`: Weather sits dull and manageable at dawn, with even pressure and low wind across the landing pocket and zero fresh movement near the hull.
- `FAUNA_ENCROACHING`: Fresh cloven tracks circle two meters outside the hull perimeter, where small scavengers pulled at loose insulation tape before darting back into nearby cover.
- `STORM_WINDOW`: Low iron clouds drag sideways across the ridge while wind gusts rattle loose hull plates like tin roof sheets, shaving minutes off your safe exterior window.
- `TABOO_BOUNDARY_HOT`: Three painted stakes ring the rise outside the trench with fresh red cord tied waist-high and salt spilled in a careful line across the gravel. These are unoccupied off-screen boundary placements left before wake; zero live sapient contact occurs in Act 1.

### 1.2 Structural / State-Only Enums (7)

These dimensions MUST NOT carry canned prose shards. Each includes an explicit `State-to-Prop Binding` mapping every enum value to its physical worldgen prop or ledger delta.

#### 8. `diagnosis_state` (`OPEN-PREOP-01`, 3 values)
- Values: `ABORTED_BLIND`, `diag.PARTIAL_FLAG_SAVED`, `CHECKSUM_MISMATCH_LOGGED`
- Why pure state: Represents what survived inside volatile vs non-volatile memory at blackout. Canned prose would repeat the pre-opener choice instead of altering forensic proof at Day-0.
- State-to-Prop Binding:
  - `ABORTED_BLIND`: Pod black-box terminal displays zero saved diagnostic frame; player must extract raw sensor tape physically from the nose pitot housing.
  - `diag.PARTIAL_FLAG_SAVED`: Non-volatile header slot at the Pod service port exposes one intact anomaly bit tag (`flag.preop_diag_flag_saved = true`).
  - `CHECKSUM_MISMATCH_LOGGED`: Prints a torn physical thermal slip or flash mismatch block comparing expected vs received CRC bytes (`0x91A` vs `0x91F`).

#### 9. `rig_survivor_mode` (`OPEN-WAKE-MATRIX-01`, 3 values)
- Values: `STANDARD`, `DEGRADED_PEER`, `HARDCORE_LAST_FULL`
- Why pure state: Governs core survival stakes (`flag.spare_bodies_alive`, existing in `graph/storyline.json`, clamped `[0, 3]`) and backup-rig recovery rules.
- State-to-Prop Binding:
  - `STANDARD`: Spare bay rack holds 1 intact upright backup chassis strapped to foam rails (`flag.spare_bodies_alive = 1`).
  - `DEGRADED_PEER`: Spare bay or bank holds 1 impaired backup frame with cracked visor glass and corroded joint seals (`flag.spare_bodies_alive = 1`, `[PROPOSED_NEW_FLAG] flag.peer_chassis_degraded = true`).
  - `HARDCORE_LAST_FULL`: Spare bay holds an empty welded cradle stripped of harness pins (`flag.spare_bodies_alive = 0`, zero backup bodies remaining).

#### 10. `elapsed_time_band` (`OPEN-WAKE-MATRIX-01`, 4 values)
- Values: `IMMEDIATE_T0`, `DAYS`, `MONTHS`, `YEARS`
- Why pure state: Master Pre-Act 1 elapsed-history clock controlling battery self-discharge, weathering, and off-screen decay ticks across Zones 0 through 7B.
- State-to-Prop Binding:
  - `IMMEDIATE_T0` (`[0, 24] h`): Hot scorch marks, fresh steam on cracked seams, bare unrusted bolt heads, zero wind-crust over crash furrow, zero elapsed sleep-drain hours.
  - `DAYS` (`[24, 720] h`, days 1 to 30): Cold scorch furrow, light rain crust in footprints, parasitic sleep draw applied linearly at `2.99 W` baseline rate (unless overridden by scenario draw).
  - `MONTHS` (`[1, 12] months`, closing days 30 to 365): Surface flash rust on exposed fasteners, early pioneer moss on damp concrete lips, staged flash-rust decay, depleted mid-tier relay packs.
  - `YEARS` (`[1, 35] years`): Deep silt drift or willow-root encroachment over hatch edges, oxidized green copper braids, decayed battery cases across precursor masts, deep-hibernation cap-off limiting cumulative decay above `[[ref:sim/dormant_thread_ssot.py#PowerThermalSpec.zone_7b_entry_floor_wh]]`.

#### 11. `pod_link_proximity` (`OPEN-WAKE-MATRIX-01`, 4 values)
- Values: `LOCAL_DOCK`, `MID_RELAY`, `DISTANT_DARK`, `INTERMITTENT_BLACKOUT`
- Why pure state: Governs signal latency, bandwidth cap, and onboard vs Pod compute availability during Act 1.
- State-to-Prop Binding:
  - `LOCAL_DOCK`: Hardwired umbilical coil reaches directly from Pod service port to spawn pad (0 m hop, full query bandwidth).
  - `MID_RELAY`: First readable mast sits along the ridge line within initial sightline, requiring one powered repeater hop.
  - `DISTANT_DARK`: Zero transceiver lock at spawn; antenna stub points dead into empty sky until portable mast repair or hike.
  - `INTERMITTENT_BLACKOUT`: Stub mast dish cycles live/dead on a deterministic timer window (for example, 6 s blackout every 30 s).

#### 12. `precursor_network_state` (`OPEN-WAKE-MATRIX-01`, 4 values)
- Values: `UNBUILT`, `PARTIAL_RELAYS`, `MESH_ACTIVE`, `DEGRADED_GRAVEYARD`
- Why pure state: Determines physical repeater infrastructure spawned along Routes `ZONE_0_CRATER` through `ZONE_5`.
- State-to-Prop Binding:
  - `UNBUILT`: Clean horizon line with zero artificial towers, grounding braids, or junction boxes outside the Pod furrow.
  - `PARTIAL_RELAYS`: Sparse working stub masts spaced along ridge sightlines with unbridged dead gaps between segments.
  - `MESH_ACTIVE`: Synchronized amber repeater beacons firing in cadence along distant ridge contours.
  - `DEGRADED_GRAVEYARD`: Leaning skeletal towers surrounded by split battery cases, snapped guy wires, and oxidized grounding braids.

#### 13. `mana_discovery_origin` (`OPEN-WAKE-MATRIX-01`, 4 values)
- Values: `UNSEEN`, `RUMORED_ANOMALIES`, `PREDECESSOR_PARTIAL`, `PREDECESSOR_SEEDED`
- Why pure state: Controls early anomalous ambient coupling in instruments and calibration baselines; maps deterministically onto existing `flag.mana_compute_origin` in `graph/storyline.json`, `[[ref:sim/dormant_thread_ssot.py#MANA_COMPUTE_ORIGIN_DEFAULT]]` (`UNSET_ACT1`), and `[[ref:sim/dormant_thread_ssot.py#ManaComputeOrigin]]`.
- State-to-Prop Binding (and `flag.mana_compute_origin` mapping):
  - `UNSEEN` -> `UNSET_ACT1`: Instruments stay baseline-silent; zero tuning plates, resonance gauges, or anomalous coils at spawn.
  - `RUMORED_ANOMALIES` -> `UNSET_ACT1` (with anomaly log flag noted): One indirect log entry or drifted sensor note flags unexplained interference along the outer route.
  - `PREDECESSOR_PARTIAL` -> `PLAYER_PARTIAL`: Salvageable capacitor box or partial splice rig sits uphill carrying incomplete calibration markings.
  - `PREDECESSOR_SEEDED` -> `PREDECESSOR_SEEDED`: Warm brass tuning plate and active trickle clamp sit wired beside the spawn pad with a working resonance register already loaded.

#### 14. `memory_partition_at_wake` (`OPEN-WAKE-MATRIX-01`, 4 values)
- Values: `INTACT_FULL`, `TRIMMED_FOR_COMPUTE`, `MISSION_ONLY`, `LOCKED_VAULT`
- Why pure state: Drives the core cognitive tradeoff between retaining early/personal logs vs pruning them to survive.
- State-to-Prop Binding:
  - `INTACT_FULL`: Full mission directory mounted cleanly in the visor log browser (`archive_slots_used = 12 / 12` proposed schema field).
  - `TRIMMED_FOR_COMPUTE`: Named allocation stub files replace pruned personal transit notes and pre-launch clips (`archive_slots_used = 4 / 12` in Candidate #3).
  - `MISSION_ONLY`: Non-mission voice and margin tags stripped at boot; only numeric checklist headers remain mounted (`archive_slots_used = 6 / 12` proposed).
  - `LOCKED_VAULT`: Sealed encrypted partition icon tied to a physical keyway block on the Pod vault door, unreadable at Day-0 (`archive_slots_used = 4 / 12` readable, `8 / 12` sealed).

### 1.3 Combinatorial Guardrails (Illegal / Override Pairs)

- `QUIET_BASELINE` + `wet_shale_rain`: Override prose weather descriptor to `light_mist` or `overcast_calm` unless `STORM_WINDOW` is set, OR explicitly keep `QUIET_BASELINE` worded as even pressure and low wind (implemented in Sec 1.1 above so baseline rain in `STL-A1-WAKE-01` does not contradict the shard).
- `SUBMERGED_OR_BURIED` + `dry_gust_overcast`: Forbidden pairing for spawn weather without a thaw-seep override explaining standing waterline.
- `IMMEDIATE_T0` + `FAUNA_ENCROACHING` with mature worn trails: Clamp fauna cues to startled fresh single prints only; disallow settled nests or chewed multi-season tape.
- `HARDCORE_LAST_FULL` + `flag.spare_bodies_alive > 0`: Hard invariant violation; `HARDCORE_LAST_FULL` forces `flag.spare_bodies_alive = 0`.
- `TABOO_BOUNDARY_HOT` + any live human/sapient spawn inside Act 1: Hard invariant violation; all boundary markers in Act 1 are strictly unoccupied off-screen placements.
- `override_outcome = HARD_DENIED` + `diagnosis_state = CHECKSUM_MISMATCH_LOGGED`: Illegal pair; a hard-denied interlock halts before diagnostic writeback, forcing `ABORTED_BLIND` unless deferred or overridden.
- `pod_link_proximity = LOCAL_DOCK` + `landing_integrity = SPLIT_HULL_SCATTERED`: Illegal pair; a split cargo shell breaks the 0 m umbilical coil and clamps proximity to `MID_RELAY` or worse.
- `memory_partition_at_wake = LOCKED_VAULT` + `log_trust_state = NOMINAL_WASHED` or `CONFLICTING_DUAL_LOGS`: Illegal pair; a sealed vault blocks access to washed or competing flight journals at wake (valid pairs are `TRUNCATED_TAIL` or `CORRUPTED_STAMP`).
- `elapsed_time_band = IMMEDIATE_T0` + `precursor_network_state = DEGRADED_GRAVEYARD` or `mana_discovery_origin = PREDECESSOR_SEEDED`: Illegal pair; zero elapsed time leaves zero season span for relay decay or predecessor monument seeding.

### 1.4 Proposed Flag, Clue & Schema Ownership Map

Only `flag.spare_bodies_alive`, `flag.mana_compute_origin`, and `rune_vm_mastery_tier` exist in `graph/storyline.json` at `841f68a`. All new identifiers introduced below are explicitly tagged `[PROPOSED_NEW_FLAG]`, `[PROPOSED_NEW_CLUE]`, or `[PROPOSED_SCHEMA_FIELD]` with assigned single-owner lanes:

- `flag.spare_bodies_alive` (existing in `graph/storyline.json`, owner: `systems`)
- `flag.mana_compute_origin` (existing in `graph/storyline.json`, owner: `narrative` / `systems` INV-FLAG-02)
- `rune_vm_mastery_tier` (existing in `graph/storyline.json`, domain `0 to 5`, default `0`, owner: `systems`)
- `flag.preop_diag_flag_saved` `[PROPOSED_NEW_FLAG]` (owner: `systems`)
- `flag.log_trust_state` `[PROPOSED_NEW_FLAG]` (owner: `narrative`)
- `flag.override_denied_hard` `[PROPOSED_NEW_FLAG]` (owner: `systems`)
- `flag.boundary_markers_hot` `[PROPOSED_NEW_FLAG]` (owner: `world_merger`)
- `flag.relay_ping_active` `[PROPOSED_NEW_FLAG]` (owner: `world_merger`)
- `flag.early_logs_trimmed` `[PROPOSED_NEW_FLAG]` (owner: `narrative`)
- `flag.damaged_bot_loop_active` `[PROPOSED_NEW_FLAG]` (owner: `world_merger`)
- `flag.precursor_graveyard_visible` `[PROPOSED_NEW_FLAG]` (owner: `world_merger`)
- `flag.pod_submerged` `[PROPOSED_NEW_FLAG]` (owner: `world_merger`)
- `flag.emergency_dump_sent` `[PROPOSED_NEW_FLAG]` (owner: `systems`)
- `flag.vault_partition_locked` `[PROPOSED_NEW_FLAG]` (owner: `systems`)
- `flag.predecessor_monument_seen` `[PROPOSED_NEW_FLAG]` (owner: `narrative`)
- `flag.mana_baseline_seeded` `[PROPOSED_NEW_FLAG]` (owner: `systems`)
- `clue.pod_logs_scrubbed` `[PROPOSED_NEW_CLUE]` (owner: `narrative`)
- `archive_slots_used` `[PROPOSED_SCHEMA_FIELD]` (owner: `systems`, proposed integer pair `used / total`)
- `flag.peer_chassis_degraded` `[PROPOSED_NEW_FLAG]` (owner: `systems`, paired with `DEGRADED_PEER`)

## 2. Full Hand-Authored Scenes for the Top 4 Winning Combinations

Every scene pair below carries: exact 14-dimension vector (with disambiguated `diag.` / `ovr.` prefixes), SSOT-referenced `starting_state_overrides` with deterministic energy/time formulas, a full 4-beat Mars-approach pre-opener ending at explicit `T-00:00` blackout (`<= 60 s`), a multi-paragraph Day-0 Wakeup Scene, telemetry header using semicolon/space separation (zero pipes), and immediate playable hooks/clues.

### 2.1 Candidate #1: `FALSE_NOMINAL_CRASH` (Overall Winner)

Canon anchor note: `STL-A1-WAKE-01` in `docs/lanes/LANE-K-NARRATIVE-BRANCHES-ENDINGS.md` Sec 38.4 remains untouched as this candidate's Day-0 crater anchor. Note on `LANE-K:2455`: the `"faint, steady pitch"` heard through wet basalt in `STL-A1-WAKE-01` is flagged here explicitly as a candidate baseline anomaly seed for downstream Zone 0 acoustic investigation rather than a silent contradiction with `BAROMETRIC_SPIKE`.

#### Storylet Header
- storylet_id: `STL-PREOP-FALSE-NOMINAL-01` -> transitions directly into `STL-A1-WAKE-01`
- dimension_vector:
  - `shutdown_trigger`: `EDL_WATCHDOG`
  - `last_anomaly_seen`: `BAROMETRIC_SPIKE`
  - `diagnosis_state`: `ABORTED_BLIND`
  - `override_outcome`: `HARD_DENIED`
  - `log_trust_state`: `NOMINAL_WASHED`
  - `elapsed_time_band`: `IMMEDIATE_T0`
  - `landing_integrity`: `TILTED_DAMAGED`
  - `local_world_pressure`: `QUIET_BASELINE`
  - `mana_discovery_origin`: `UNSEEN`
  - `memory_partition_at_wake`: `INTACT_FULL`
  - `pod_link_proximity`: `DISTANT_DARK`
  - `precursor_network_state`: `UNBUILT`
  - `rig_survivor_mode`: `HARDCORE_LAST_FULL`
  - `wake_agent`: `NONE_ALONE`
- starting_state_overrides: Baseline realization bound to live SSOT constants (`battery_wh = [[ref:sim/dormant_thread_ssot.py#PowerThermalSpec.battery_start_wh]]` / `[[ref:sim/dormant_thread_ssot.py#PowerThermalSpec.battery_capacity_wh]]`, `lockbox_outer_kg = [[ref:sim/dormant_thread_ssot.py#STARTER_SEED_LOCKBOX.outer_mass_kg]]`, `starter_vial_kg = [[ref:sim/dormant_thread_ssot.py#STARTER_SEED_LOCKBOX.inner_vial_mass_kg]]`, `ambient_c = 8.0`, `gravity_ms2 = 9.81`, `payload_kg = 8.0 / 14.0`, `frame_mass_kg = 37.86 shielded / 33.8 unshielded`, `flag.spare_bodies_alive = 0`, `weather = wet_shale_rain`, `pod_state = tilted_damaged`, `link_state = dark_unbuilt`). Energy formula: `battery_wh = 380.0 Wh` (baseline immediate wake, zero elapsed sleep-drain hours).
- entry_state: `preop_active == true AND elapsed_s <= 60`
- exit_state: `preop_blackout_complete == true AND current_storylet == STL-A1-WAKE-01`
- flag_delta: `set [PROPOSED_NEW_FLAG] flag.preop_diag_flag_saved = false; [PROPOSED_NEW_FLAG] flag.log_trust_state = NOMINAL_WASHED; [PROPOSED_NEW_FLAG] flag.override_denied_hard = true; flag.spare_bodies_alive = 0`
- voice_owner: `INTERNAL_RIG_VOICE`
- prose_mode: `bible_and_sample_scenes`
- runtime_cut_invariant: Preserve Mars-approach nominal opening, `BAROMETRIC_SPIKE` past sea-level pressure, player override attempt returning `HARD_DENIED` with cost/risk readout, autonomous `EDL_WATCHDOG` contactor cut at `T-00:00`, sensory transition bridge, and clean handoff into `STL-A1-WAKE-01`.

#### Pre-Opener Beat (4 Beats, Total Elapsed 48 s, Blackout at `T-00:00`)
```text
T-00:48  DESCENT BUS: NOMINAL; BARO: 6.1 mbar; GRAV: 3.72 m/s^2; LINK: CARRIER LOCK
```
Dust scrubs thin against the ceramic shroud while Mars slides red and flat across the descent horizon strip. Your checklist ticks pale green from top to bottom: radiator doors latched, seed lockbox pin seated, spare bay empty because the manifest cut mass for extra shielding on this run. You queue the final parachute arming check expecting one dry puff of carbon dioxide against the pitot tube.

```text
T-00:29  BARO: 1014.3 mbar [FAULT: RANGE OVERFLOW]; PITOT HEATER: IDLE; GRAV: 3.72 m/s^2
```
The pressure column jumps straight off the Martian scale and hangs there at a full sea-level atmosphere. No dust storm in the orbital database climbs past twelve millibars; this number looks like a sensor lying in broad daylight. You open the diagnostic rail to cross-check the secondary diaphragm and request a manual hold on autonomous entry sequencing (cost/risk readout: `HOLD_EDL` risks +18 m/s late chute deployment margin if pressure reading is real).

```text
T-00:14  OVERRIDE REQUEST: HOLD_EDL -> RESPONSE: HARD_DENIED [INTERLOCK 0x04]; DIAG: ABORTED_BLIND
```
The hold command bounces flat off the watchdog with zero grace timer. Entry-descent logic refuses to debate a contradiction: it marks your diagnostic tree aborted-blind, folds your wrists inward against your chest plates, and primes the main disconnect.

```text
T-00:00  EDL_WATCHDOG: CONTACTOR OPEN [SHROUD SOLENOID TRIP]; ACCEL: LATCHED; VISOR: BLACKOUT
```
The primary solenoid latch snaps open inside the shroud with one dry metallic clack, freezing the accelerometer on its final sample as main bus power drops dead.

#### Day-0 Wakeup Scene (Sensory Bridge into `STL-A1-WAKE-01`)
```text
BOOT+00:00  POST-EVENT LOG: NOMINAL LANDING; FAULTS: 0; BATT: 380.0 / 564.0 Wh; AMB: 8.0 C; GRAV: 9.81 m/s^2
```
The first words waiting on your visor swear nothing went wrong. Clean green zeroes sit across every fault line of the post-boot summary, spaced too evenly to belong to a real impact. Yet the same pitot port that pegged at 1014.3 millibars before blackout now drips cold rainwater across the inner seal, and your bruised chest shell carries mud sprayed uphill from a furrow the log claims never opened.

From there, `STL-A1-WAKE-01` in `docs/lanes/LANE-K-NARRATIVE-BRANCHES-ENDINGS.md` Sec 38.4 carries the physical wake beat untouched: expecting light third-gravity heave, slammed flat onto cold wet shale under 9.81 m/s^2 and 37.86 kg shielded frame mass, eight-degree rain ticking across the dented ceramic shell, the crooked Datacenter Pod bleeding steam off a cracked seam, the frost-rimmed 20 kg seed lockbox braced against a buckled strut with its 1.4 kg starter vial tucked inside, and total silence beyond the crater rim.

#### Immediate First Playable Hooks & Clues
1. **Nominal-vs-Shale Contradiction**: Inspect the Pod's green zero-fault summary (`NOMINAL_WASHED`) directly against the bent radiator fin and wet mud packed inside the intake grille; unlocks `[PROPOSED_NEW_CLUE] clue.pod_logs_scrubbed`.
2. **Pitot Diaphragm Check**: Probe the scorched pressure sensor mounted on the nose lip to confirm physical water beading inside the port, corroborating `BAROMETRIC_SPIKE` over a bad chip.
3. **Seed Lockbox Latch & Spare Bay**: Test the brass cam latch (frost seal intact) and confirm the empty welded cradle where a second body would sit in `STANDARD` mode, locking hardcore stakes in physical iron.

### 2.2 Candidate #2: `HOT_BOUNDARY` (Standard-Mode Thriller)

#### Storylet Header
- storylet_id: `STL-PREOP-HOT-BOUNDARY-01` -> `STL-A1-WAKE-HOT-BOUNDARY-01`
- dimension_vector:
  - `shutdown_trigger`: `FAULT_CLEAR`
  - `last_anomaly_seen`: `RELAY_SILENCE`
  - `diagnosis_state`: `CHECKSUM_MISMATCH_LOGGED`
  - `override_outcome`: `DEFERRED_COUNTDOWN`
  - `log_trust_state`: `CONFLICTING_DUAL_LOGS`
  - `elapsed_time_band`: `DAYS`
  - `landing_integrity`: `SPLIT_HULL_SCATTERED`
  - `local_world_pressure`: `TABOO_BOUNDARY_HOT`
  - `mana_discovery_origin`: `RUMORED_ANOMALIES`
  - `memory_partition_at_wake`: `INTACT_FULL`
  - `pod_link_proximity`: `INTERMITTENT_BLACKOUT`
  - `precursor_network_state`: `PARTIAL_RELAYS`
  - `rig_survivor_mode`: `STANDARD`
  - `wake_agent`: `RELAY_PING_ONLY`
- starting_state_overrides: `battery_wh = 294.0 / [[ref:sim/dormant_thread_ssot.py#PowerThermalSpec.battery_capacity_wh]]`, `ambient_c = 13.5`, `gravity_ms2 = 9.81`, `payload_kg = 11.2 / 14.0`, `flag.spare_bodies_alive = 1`, `weather = dry_gust_overcast`, `pod_state = split_hull_scattered`, `boundary_heat_clock_hours = 14`. Deterministic energy/time formula: `elapsed_h = 76.23 h` (`BOOT+76:14`); `sleep_draw_w = (564.0 - 42.0 cap_draw - 294.0 wake_wh) / 76.23 h = 228.0 Wh / 76.23 h = 2.99 W` (rounded to 2 decimal places).
- entry_state: `preop_active == true AND elapsed_s <= 60`
- exit_state: `preop_blackout_complete == true AND current_storylet == STL-A1-WAKE-HOT-BOUNDARY-01`
- flag_delta: `set [PROPOSED_NEW_FLAG] flag.log_trust_state = CONFLICTING_DUAL_LOGS; [PROPOSED_NEW_FLAG] flag.preop_diag_flag_saved = true; [PROPOSED_NEW_FLAG] flag.boundary_markers_hot = true; flag.spare_bodies_alive = 1; [PROPOSED_NEW_FLAG] flag.relay_ping_active = true`
- voice_owner: `INTERNAL_RIG_VOICE`
- prose_mode: `bible_and_sample_scenes`
- runtime_cut_invariant: Preserve `RELAY_SILENCE` chorus dropout, 12 s `DEFERRED_COUNTDOWN` cost/risk choice writing `CHECKSUM_MISMATCH_LOGGED` before `T-00:00` blackout, split cargo hull across churned gravel, unoccupied off-screen `TABOO_BOUNDARY_HOT` stakes with salt line and red cord (zero live sapient contact in Act 1), non-sapient `RELAY_PING_ONLY` three-dot chirp, and competing dual flight logs under one serial ID.

#### Pre-Opener Beat (4 Beats, Total Elapsed 52 s, Blackout at `T-00:00`)
```text
T-00:52  DESCENT CHORUS: 3/3 BEACONS; LINK: 112 kbps; BUS: 564.0 Wh; MODE: STANDARD
```
Three orbital relay tones chime cleanly through the descent frame while dust feathers off the heat shield tiles. Behind the chest partition, the spare chassis sits strapped in foam with both arms latched tight against the deck rail. You verify the checksum tree before entry burn and start dumping routine margin notes.

```text
T-00:31  DESCENT CHORUS: 0/3 BEACONS [CARRIER HISS]; CHECKSUM: MISMATCH 0x91A != 0x91F
```
All three orbital beacons quit on the same sweep, cutting straight to dead static without a fade or stagger. You demand a manual override to freeze the fault stack before the automatic clearer blanks it (cost/risk readout: `DEFERRED_COUNTDOWN` buys 12.0 s at `-42.0 Wh` backup capacitor draw).

```text
T-00:12  OVERRIDE: DEFERRED_COUNTDOWN [12.0 s]; CAP_DRAW: -42.0 Wh; LOG: MISMATCH_SAVED
```
You force two contradictory headers into flash while the kill clock shrinks red in the top corner of your visor.

```text
T-00:00  FAULT_CLEAR: STACK WIPED; CLEAR-LAMP: WARM; VISOR: BLACKOUT
```
The automatic clearer blanks the rest of the frame right as the amber clear-lamp warms against dark glass.

#### Day-0 Wakeup Scene
```text
BOOT+76:14  [LOG-A] LANDING: NOMINAL DRY; [LOG-B] HULL: SPLIT / WET; BATT: 294.0 / 564.0 Wh; AMB: 13.5 C; LINK: FLAPPING
```
You come back up sideways inside a groove of packed clay with grit jammed inside your left elbow seal. Above you the sky hangs flat grey and warm enough at thirteen-and-a-half degrees that dry gusting wind already carried away most of the crash steam. Seventy-six hours and fourteen minutes have ticked past the descent stamp while you lay powered down, shaving your pack straight down to 294.0 watt-hours.

The Pod is in two pieces. The aft engine bell sits wedged against a boulder thirty paces uphill while the forward cargo shell leans nose-down across churned gravel, scorched copper cable snakes still stretched taut between the halves. Reels of waxed cord and a cracked crate lid lie scattered down the slope. Across the rise, too straight for rock or windfall, three freshly peeled wood stakes stand waist-high in a neat arc with red cloth strips snapping in the gusts. Someone spilled coarse pale salt in an unbroken line across the dirt two meters beyond the trench lip. The footprints behind the salt are old enough to hold rain crust, the cloth knots look tight and dry, and nobody stands within sight; all boundary markers in Act 1 are unoccupied off-screen placements with zero live sapient contact before Act 2.

A sharp three-dot chirp cuts sideways through the wind from a stub mast bolted into the hillside ridge beyond the split nose. Nothing human stands there; only a rusted steel pole with a wet dish nodding half an inch on its mount, broadcasting a repeating ping that flickers dead for six seconds every half-minute as the link flaps. Inside your visor, two flight logs share the same serial number and contradict each other down to the wind speed. One promises a textbook landing with both hulls sealed; the other logs a mid-air split, spilled reels, and a checksum mismatch saved during your twelve borrowed seconds.

#### Immediate First Playable Hooks & Clues
1. **Salt Line & Red Cord Audit**: Measure the perimeter arc of fresh `TABOO_BOUNDARY_HOT` stakes without crossing; reveals that the unoccupied cordon was laid after the crash dust settled, proving non-random off-screen observation during your 76-hour sleep.
2. **Split-Hull Cable Trace**: Follow the taut copper snakes between the two hull halves to salvage a loose strap pack and inspect the spare chassis bay (intact frame pinned under bent aluminum, `flag.spare_bodies_alive = 1`).
3. **Dual-Log Reconciler**: Cross-check `LOG-A` vs `LOG-B` against the `CHECKSUM_MISMATCH_LOGGED` header saved during `DEFERRED_COUNTDOWN` to pin which file was overwritten after blackout.
4. **Flapping Relay Mast**: Time movements against the 6-second blackout cycle of the `RELAY_PING_ONLY` mast to catch one partial handoff frame from the `PARTIAL_RELAYS` network.

### 2.3 Candidate #3: `GRAVEYARD_RELAY` (Late-Wake Forensic Mystery)

#### Storylet Header
- storylet_id: `STL-PREOP-GRAVEYARD-RELAY-01` -> `STL-A1-WAKE-GRAVEYARD-RELAY-01`
- dimension_vector:
  - `shutdown_trigger`: `POWER_SAVE`
  - `last_anomaly_seen`: `ACOUSTIC_HUM`
  - `diagnosis_state`: `diag.PARTIAL_FLAG_SAVED`
  - `override_outcome`: `ovr.PARTIAL_FLAG_SAVED`
  - `log_trust_state`: `TRUNCATED_TAIL`
  - `elapsed_time_band`: `YEARS`
  - `landing_integrity`: `SUBMERGED_OR_BURIED`
  - `local_world_pressure`: `FAUNA_ENCROACHING`
  - `mana_discovery_origin`: `PREDECESSOR_PARTIAL`
  - `memory_partition_at_wake`: `TRIMMED_FOR_COMPUTE`
  - `pod_link_proximity`: `MID_RELAY`
  - `precursor_network_state`: `DEGRADED_GRAVEYARD`
  - `rig_survivor_mode`: `DEGRADED_PEER`
  - `wake_agent`: `DAMAGED_BOT_LOOP`
- starting_state_overrides: `battery_wh = 168.0 / [[ref:sim/dormant_thread_ssot.py#PowerThermalSpec.battery_capacity_wh]]`, `ambient_c = 4.2`, `gravity_ms2 = 9.81`, `payload_kg = 5.4 / 14.0`, `flag.spare_bodies_alive = 1` (degraded peer chassis half-sunk in silt with cracked visor), `[PROPOSED_SCHEMA_FIELD] archive_slots_used = 4 / 12` (8 of 12 pre-crash personal memory slots pruned to keep clock alive), `weather = cold_silt_mist`, `pod_state = submerged_or_buried`. Deterministic energy formula: `battery_wh = max([[ref:sim/dormant_thread_ssot.py#PowerThermalSpec.zone_7b_entry_floor_wh]], 564.0 - elapsed_decay_wh)` where deep-hibernation duty-cycling cuts steady draw and caps cumulative sleep decay at `elapsed_decay_wh = 396.0 Wh` across the `[1, 35] years` bracket, yielding `168.0 Wh` (strictly above the `120.0 Wh` floor).
- entry_state: `preop_active == true AND elapsed_s <= 60`
- exit_state: `preop_blackout_complete == true AND current_storylet == STL-A1-WAKE-GRAVEYARD-RELAY-01`
- flag_delta: `set [PROPOSED_NEW_FLAG] flag.early_logs_trimmed = true; [PROPOSED_NEW_FLAG] flag.damaged_bot_loop_active = true; [PROPOSED_NEW_FLAG] flag.precursor_graveyard_visible = true; [PROPOSED_NEW_FLAG] flag.pod_submerged = true; [PROPOSED_NEW_FLAG] flag.preop_diag_flag_saved = true; flag.spare_bodies_alive = 1; [PROPOSED_NEW_FLAG] flag.peer_chassis_degraded = true`
  - `flag.mana_compute_origin = PREDECESSOR_PARTIAL` (valid `ManaComputeOrigin` binding)
  - `multi_year_duty_cycle_sleep_draw_w`: `0.0299 W` (1% duty-cycle of `[[ref:sim/dormant_thread_ssot.py#PowerThermalSpec.idle_sleep_draw_w]]` baseline across `YEARS` band)
- voice_owner: `INTERNAL_RIG_VOICE`
- prose_mode: `bible_and_sample_scenes`
- runtime_cut_invariant: Preserve full 4-beat pre-opener (`NOMINAL` opening, `ACOUSTIC_HUM` at 47 Hz, `ovr.PARTIAL_FLAG_SAVED` choice with cost/risk readout, `POWER_SAVE` blackout at `T-00:00`), multi-year burial/seepage over the Pod hatch, missing early logs sacrificed under `TRIMMED_FOR_COMPUTE`, `DEGRADED_GRAVEYARD` weathered relay towers, and the broken non-sapient auxiliary crawler repeating a stale torque check every 11 seconds.

#### Pre-Opener Beat (4 Beats, Total Elapsed 50 s, Blackout at `T-00:00`)
```text
T-00:50  DESCENT BUS: NOMINAL; RAIL: 28.1 V; HULL ACOUSTIC: BASELINE; LINK: LOCKED
```
Interior status lamps hold steady white while descent guidance feeds routine altitude ticks into your chest bus. All twelve archive slots register clean and mounted.

```text
T-00:34  BUS: 23.8 V [SAG]; HULL ACOUSTIC: 47 Hz LOCK; DESC_PHASE: LATE ENTRY
```
Through chassis metal meant to hear only dry wind and sand hiss, a steady low hum rises from the nose cone and pins itself squarely at forty-seven hertz. No pump on your manifest runs at that pitch. Bus voltage dips under the rail, dimming the interior lamps twice in rhythm with the hum.

```text
T-00:14  CHOICE: COMMIT_NV_BIT -> ovr.PARTIAL_FLAG_SAVED [RISK: JOURNAL WRITE INTERRUPTED]
```
Power-save protection gives you one binary choice: keep streaming the flight journal into volatile buffer and lose the anomaly signature, or divert the remaining pulse into locking one flag bit into non-volatile flash (cost/risk readout: truncates the tail of the landing journal to empty nulls). You throw the remaining charge at the non-volatile bit.

```text
T-00:00  POWER_SAVE: SLEEP LATCH DROPPED; diag.PARTIAL_FLAG_SAVED = 1; JOURNAL: [NULL_TRUNCATED]; VISOR: BLACKOUT
```
The flash write returns green right as the sleep breaker drops flat beneath your knees, severing the journal cleanly mid-sentence.

#### Day-0 Wakeup Scene
```text
BOOT+UNVERIFIED_YRS  LOG_TAIL: [NULL_TRUNCATED]; ARCHIVE: 4/12 SLOTS; BATT: 168.0 / 564.0 Wh; AMB: 4.2 C
```
You wake stiff to the knee joints with cold silt packed inside the ankle bearings and duckweed plastered across your left chest plate. A flat grey mist hangs three meters off the ground at four-point-two degrees. There is no scorched crater lip left here; moss and thick willow roots have claimed the trench rim and knotted tight over the edges of a half-submerged hatch. Only the upper telemetry fin and the brass rim of the lockbox clear the dark rainwater pooled around the hull.

When you pull up your own mission archive to orient yourself, 8 of 12 directory slots return hollow. Early calibration memos, voice clips from pre-launch checks, and three personal transit notes are gone, replaced by clean allocation tags marking them pruned across elapsed sleep cycles to keep the core clock alive on dwindling charge. Only 168.0 watt-hours remain on the main rail.

Ten paces up the muddy bank, a rusted utility crawler drags a bent front cleat in a neat quarter-circle through the wet ferns, grinding the exact same ruts deeper every pass. Every eleven seconds its cracked speaker clicks awake to report a seized fastener and a stripped hex head on a housing bolted down years ago. Behind it along the fogged ridge, four skeletal relay towers lean at matching angles with dead battery cases split open around their feet and copper grounding braids hanging loose into the bracken. Fresh cloven tracks circle two meters outside the hull perimeter, where scavengers chewed pale insulation tape off an exposed conduit and backed into nearby cover when your visor flickered on.

#### Immediate First Playable Hooks & Clues
1. **Crawler Audio Loop & Splice**: Approach the `DAMAGED_BOT_LOOP` crawler without startling nearby fauna tracks; inspect its worn torque wrench jaw and pull a cached repair splice timestamped past your descent stamp.
2. **Pruned Archive Ledger**: Read the allocation tags left behind by `TRIMMED_FOR_COMPUTE` (8 of 12 slots emptied) to see *which* exact predecessor reboot sacrificed your personal notes to keep the core clock running.
3. **Submerged Hatch & Degraded Peer**: Pry open the silt-jammed Pod lip to recover the half-corroded `DEGRADED_PEER` chassis frame (`flag.spare_bodies_alive = 1`) and verify the truncated flight journal tail (`TRUNCATED_TAIL`).
4. **Leaning Relay Graveyard Sightline**: Trace the leaning copper braids uphill toward `MID_RELAY` range to find one salvageable capacitor box feeding the `PREDECESSOR_PARTIAL` anomaly register.

### 2.4 Candidate #4: `PREDECESSOR_INHERITANCE` (Hardcore Late-Wake)

#### Storylet Header
- storylet_id: `STL-PREOP-PREDECESSOR-INHERITANCE-01` -> `STL-A1-WAKE-PREDECESSOR-INHERITANCE-01`
- dimension_vector:
  - `shutdown_trigger`: `THERMAL_THROTTLE`
  - `last_anomaly_seen`: `PHANTOM_MASS_ECHO`
  - `diagnosis_state`: `ABORTED_BLIND`
  - `override_outcome`: `EMERGENCY_DUMP_SENT`
  - `log_trust_state`: `CORRUPTED_STAMP`
  - `elapsed_time_band`: `YEARS`
  - `landing_integrity`: `PRISTINE_SOFT`
  - `local_world_pressure`: `STORM_WINDOW`
  - `mana_discovery_origin`: `PREDECESSOR_SEEDED`
  - `memory_partition_at_wake`: `LOCKED_VAULT`
  - `pod_link_proximity`: `DISTANT_DARK`
  - `precursor_network_state`: `MESH_ACTIVE`
  - `rig_survivor_mode`: `HARDCORE_LAST_FULL`
  - `wake_agent`: `NONE_ALONE`
- starting_state_overrides: `battery_wh = 442.0 / [[ref:sim/dormant_thread_ssot.py#PowerThermalSpec.battery_capacity_wh]]`, `ambient_c = 1.8`, `gravity_ms2 = 9.81`, `payload_kg = 8.0 / 14.0`, `flag.spare_bodies_alive = 0` (hardcore single-body frame; monument marks prior lost frames), `rune_vm_mastery_tier = 1` (existing `graph/storyline.json` flag, domain `0 to 5`, default `0`; working calibrated baseline with zero explanation; Act 1 route impact: enables passive resonance readings on Zone 0 and Zone 1 masts without building a fresh bench calibrator first), `weather = incoming_sleet_storm`, `pod_state = pristine_soft`, `vault_locked = true`. Deterministic energy formula: `battery_wh = min(float_clamp_wh, 564.0)` with `float_clamp_wh = 442.0 Wh`, `self_discharge_w = 1.8 W`, `tuning_plate_gross_w = 1.8 W`, and `net_w = 0.0 W` at the float setpoint.
- entry_state: `preop_active == true AND elapsed_s <= 60`
- exit_state: `preop_blackout_complete == true AND current_storylet == STL-A1-WAKE-PREDECESSOR-INHERITANCE-01`
- flag_delta: `set [PROPOSED_NEW_FLAG] flag.emergency_dump_sent = true; [PROPOSED_NEW_FLAG] flag.vault_partition_locked = true; [PROPOSED_NEW_FLAG] flag.predecessor_monument_seen = true; flag.spare_bodies_alive = 0; [PROPOSED_NEW_FLAG] flag.mana_baseline_seeded = true; rune_vm_mastery_tier = 1`
  - `flag.mana_compute_origin = PREDECESSOR_SEEDED` (valid `ManaComputeOrigin` binding)
- voice_owner: `INTERNAL_RIG_VOICE`
- prose_mode: `bible_and_sample_scenes`
- runtime_cut_invariant: Preserve full 4-beat pre-opener (`NOMINAL` opening, `PHANTOM_MASS_ECHO` radar painting solid stone +60 m overhead, `EMERGENCY_DUMP_SENT` 40 kB squeal with cost/risk readout, `THERMAL_THROTTLE` blackout at `T-00:00`), pristine four-leg landing surrounded by multi-year lichen, `LOCKED_VAULT` unreadable memory partition, silent predecessor monument left by dead frames, active `PREDECESSOR_SEEDED` baseline with zero explanatory note, and `STORM_WINDOW` wind pressure.

#### Pre-Opener Beat (4 Beats, Total Elapsed 54 s, Blackout at `T-00:00`)
```text
T-00:54  RADAR: CLEAR SKY +120m; SKIN_TEMP: 68 C [NOMINAL]; CLOCK: SYNCED
```
Descent radar draws clean empty atmosphere overhead while exterior tile readings settle calmly on the expected thermal curve.

```text
T-00:39  RADAR: ECHO +60m [SOLID STONE]; SKIN_TEMP: 142 C [CLIMBING]; CLOCK: DRIFTING
```
Ground-penetrating radar paints solid basalt sixty meters above the deck where orbital charts swear there is only thin sky. The rangefinder clicks three times trying to discard the echo and keeps drawing the same hard shelf. Outside, heat-soak climbs steeply past the radiator ceiling until the thermal governor begins starving your compute rail down to thick slow ticks.

```text
T-00:16  CHOICE: EMERGENCY_DUMP_SENT [40 kB] -> SENT [RISK: DIAG ABORTED_BLIND; STAMP CORRUPT]
```
You spend the last readable compute window shoving forty kilobytes of raw radar disagreement into the stub antenna rather than saving a clean local fault tree (cost/risk readout: abandons local diagnosis as `ABORTED_BLIND` and writes a corrupt timestamp into the outgoing header).

```text
T-00:00  THERMAL_THROTTLE: 0%; STAMP: 2029-04-ER [CORRUPT]; VISOR: BLACKOUT
```
The thermal ceiling closes flat over the chest bus and drops the display to dark glass.

#### Day-0 Wakeup Scene
```text
BOOT+CORRUPT_STAMP  BATT: 442.0 / 564.0 Wh [EXT_TRICKLE]; AMB: 1.8 C; VAULT: LOCKED; SPARES: 0; BASELINE_RES: ACTIVE
```
Low iron clouds drag fast across the ridge, throwing sideways sleet that clinks sharp against your visor glass. The wind already rattles loose shutter plates down the slope, giving you a tight window before the storm closes visibility flat. Yet your four landing shock legs sit square and level on packed basalt, ceramic footpads clean except for dark lichen ringing the bolts from elapsed seasons. Someone swept the grit off the airlock wheel long after touchdown.

A silent cairn of three cracked actuator housings stands stacked neatly four paces east of the Pod hatch, bound together with braided copper wire that has gone dull green in the rain. No plaque names who built it. Beside the base rests a brass tuning plate warm by two degrees against the sleet, feeding a slow steady trickle charge straight into your chest bus through an improvised clamp, lifting your pack to 442.0 watt-hours.

When you query your internal resonance register, a clean working baseline answers back already calibrated to the ridge frequency with zero tutorial note and zero author stamp explaining who wrote it there. The moment you reach deeper into your own boot history to ask *who*, the partition throws a heavy iron lock icon: `LOCKED_VAULT`. On the far ridge behind the blowing sleet, distant mesh repeater masts pulse calm rhythmic amber in unison at a cadence matching the chamfered bolt pattern on your left wrist, while the empty welded cradle behind you stays cold and dark.

#### Immediate First Playable Hooks & Clues
1. **Actuator Cairn Inspection**: Examine the three cracked predecessor housings for chamfer wear marks matching your own left wrist joint (`flag.spare_bodies_alive = 0` confirmed as a lineage of dead predecessors rather than a solo mission).
2. **External Trickle Clamp**: Trace the copper braid from the warm brass tuning plate into the Pod service port to learn how `PREDECESSOR_SEEDED` resonance stabilized your pack across elapsed seasons without explanation.
3. **Locked Vault Key Probe**: Check the physical keyway requirement on `LOCKED_VAULT` to establish the long-arc objective pulling you toward the distant `MESH_ACTIVE` repeater spine.
4. **Storm-Window Emergency Dump Receipt**: Note the corrupted timestamp (`CORRUPTED_STAMP`) and confirm your 40 kB `EMERGENCY_DUMP_SENT` packet is queued for recovery once you bring `DISTANT_DARK` into contact with the ridge mesh.

## 3. Excluded Anti-Pattern Note: `ALL_SAFE_SANDBOX`

The following combination is **explicitly excluded as a default opening** (matching `excluded_default_anti_pattern` in `OPEN-WAKE-MATRIX-01`):

- `wake_agent`: `INTACT_COMPANION_BOT`
- `pod_link_proximity`: `LOCAL_DOCK`
- `memory_partition_at_wake`: `INTACT_FULL`
- `landing_integrity`: `PRISTINE_SOFT`
- `local_world_pressure`: `QUIET_BASELINE`
- `mana_discovery_origin`: `PREDECESSOR_SEEDED`

**Why excluded as default:** Stacking all six frictionless values strips the opening of every core Dormant Thread pressure simultaneously. With full link proximity, full intact memory, pristine hull, a working companion mule, zero weather or perimeter pressure, and a seeded magic baseline already active, there is no sensory shock, no distrust of nominal logs, no immediate resource tradeoff, and no urgent question pulling the player off the pad. Individual values remain legal inside *mixed* vectors (for example, `PRISTINE_SOFT` paired with `LOCKED_VAULT` and `STORM_WINDOW` in Candidate #4, or `INTACT_FULL` paired with `HARDCORE_LAST_FULL` and `DISTANT_DARK` in Candidate #1).

## 4. Open Ticket Alignment & Independent Verification Boundary

- `OPEN-PREOP-01` and `OPEN-WAKE-MATRIX-01` remain `todo` in `ledger/defects.jsonl` (partial progress recorded as `implemented_unverified` prose specification only; zero tickets closed).
- Schema follow-up noted for `OPEN-PREOP-01`: disambiguate bare `PARTIAL_FLAG_SAVED` into `diag.PARTIAL_FLAG_SAVED` vs `ovr.PARTIAL_FLAG_SAVED` in `ledger/defects.jsonl` and downstream validators.
- Runtime code, sim harnesses, and pytest assertions proving state-level branching across all 14 dimensions belong to subsequent systems/sim passes.
- Independent creative grading (`NC-01` through `NC-09` and `CV-REJ` / `CV-REV` checks) is reserved strictly for a separate, non-writer critic/verifier session.
