# Dormant Thread: Lane K Specification
# Narrative Architecture, Parallel Branching Storylines (S-01 to S-04), Act 2/3 Beat Sheets, and Formal 4-Ending Reachability Matrix


Status: Wave 2 Candidate Draft (Original Plan Lane F Scope, Assigned Open Letter Lane K) (v25 patched 2026-12-26, Snapshot 150-45b, 2026-12-26, America/New_York, :15/:45 Narrative & Node Graph Specialist; appends Section 30 for DT-END-DEPTH-01, DT-WLD-SIDEARC-01, and DT-NAR-LOGS-01-P2, all strictly implemented-unverified; time gate ACTIVE per DORMANT-THREAD-DEADLINE)
Date: 2026-12-24 22:02 EST (America/New_York)
Parent Folder: 02_Subsystem_Lanes (Drive ID: retired-drive-doc)
Project Root: Dormant Thread (Drive ID: retired-drive-doc)
Tick Source: Dormant Thread loop :10 (2026-12-24 22:01 EST)


Canonical Anchors Enforced:
Live Drive-ID Registry (DT-GRAD-JBL-01): Resolve all active cross-lane and governance Drive IDs exclusively through README-INDEX (retired-drive-doc). Embedded legacy IDs listed above are historical snapshot references only.
- CANONICAL-CONSTANTS-AND-ZONE-LOCK-v0.3-PREP.md (retired-drive-doc)
- DORMANT-THREAD-SPEC-REFINEMENT-PLAN.md (retired-drive-doc)
- META-ANALYSIS-CHECKLIST-RULESET.md v1.3 (retired-drive-doc)
- LANE-E-HUMAN-PERSONAS-FACTIONS.md (retired-drive-doc)
- LANE-I-SITES-RUINS-CAMPS-TOWNS-ECOSYSTEMS.md (retired-drive-doc)
- LANE-J-COMBAT-STEALTH-DETECTION.md (retired-drive-doc)


Hard Constraints Honored:
- Zero runtime LLM in any dialogue, communication bootstrapping, journal, rumor, faction vote, or ending evaluation. 100% deterministic finite-state machines, integer counters, boolean reachability predicates, and pre-authored archival/template fragments.
- Strictly pre-code scope: zero game-engine, 2D vs. 3D, camera-rig, shader, or art-asset specifications.
- Zero banned separators: no em-dash, no en-dash, no middot, no Unicode bullet glyph, no vertical pipe character, and no triple-dash horizontal rule.
- Parallel Branching Rule: All 4 storyline branches (S-01, S-02, S-03, S-04) remain OPEN and developed side-by-side until near the active hard stop defined in DORMANT-THREAD-DEADLINE (retired-drive-doc) for selection or winning merge.


Tag Legend:
- [CORE] = Load-bearing narrative spine, state machine, or ending reachability lock.
- [OPT] = Modular side-arc, settlement vignette, or optional epilogue hook.


## 0. Canonical Constants, Habitability, and Strict Act-Gating Contract


- Planetary Baseline: Habitable unknown non-Mars world (g_local = 9.81 m/s^2, rho_0 = 1.225 kg/m^3, ~1 atm breathable air, liquid water, 10 to 25 C baseline, 120-day 4-season calendar from Lane E).
- Act 1 (`act_2_boundary_crossed == false`, Zones 0 to 4 pre-crossing): **ZERO live human or sapient contact.** Strictly mobs, wildlife, hazards, precursor wrecks, long-abandoned ruins (0.5 to 35 years abandoned, "not-that-ancient" forensic mystery), empirical assay/crafting, and Rune VM experiments.
- Act 2+ (`act_2_boundary_crossed == true`, Zones 5 to 6+): Unlocks multi-region human settlements, guilds, caravans, First Contact, politics, shifting seasons, and parallel branching storylines S-01 through S-04.
- Zone 6 Separation Enforced: Inhabited valleys (`REGION_FRONTIER_HAMLETS`, `REGION_GUILD_CITY`, `REGION_ACADEMY_ENCLAVE`) remain physically separated from the uninhabited Kilopower 10 kWe wreck (`ZONE_6M_RIDGE_SCREE`).
- Zone 7 Split Enforced: `7A Approach Ridge` (orbital relay debris + Capsule 14 seed vault) vs. `7B Caldera Core` (ash-fall volcanic anomaly, 80 W continuous geothermal tap, emergency beacon-scuttle abort rule).


## 1. Fresh-Seed Rotation Extraction (5-Part Lens, Anti-Self-Insertion)


Per the Mandatory Fresh-Seed Rotation rule, Lane K extracts concrete narrative architecture from unused high-rated seeds with **zero self-insertion** (adapted human counterparts become NPCs, side characters, or co-main supporting roles, never replaced by the Mars robot):


- **Seed 1: Mushoku Tensei (Primary Unused Isekai/Fantasy Travel Seed)**
  - Story Elements: Long multi-region journeys across sharply contrasting settlements; passage of time measured in seasons and years; regional inequality (prosperous trade hubs vs. impoverished border villages); personal mistakes that carry persistent emotional cost.
  - Events: Seasonal harvest/mud-season travel windows, caravan escorts disrupted by monster migrations, academy enrollment/disputation arcs, quiet inn downtime scenes.
  - Character Roles (Adaptable NPCs, Not Player Swaps): Talented but flawed young apprentice/mage as an Act 2+ co-main translator/bridge; pragmatic guild veteran navigating scarce pay; proud noble/academic protecting institutional monopolies.
  - Locations/Zones: Border frontier village, fortified guild trade city, enclosed academy enclave, war-scarred bridge town.
  - Asset Design Spec (Pre-Code Functional Only): Distinct masonry vs. timber-and-mud walling, local toll-gates, hanging guild signboards, seasonal rain-cloak wearables, regional coin/tally tokens, distinct cooking hearth setups.
  - Strengths vs. Blind Spots: Strengths = lived-in multi-region scale, time progression, character warmth. Blind spots = lacks deterministic forensic mystery mechanics (covered by Seed 3 below).


- **Seed 2: This War of Mine (Scarcity Triage & Aftermath Ethics)**
  - Mechanic Extracted: Zero-cost virtue does not exist under scarcity. Supplying a rebuilding border town or refugee camp with salvaged copper, battery cells, or clean water drains Pod reserves and forces visible human trade-offs tracked by deterministic `regional_hope` and `grief_debt` counters.


- **Seed 3: Outer Wilds (Knowledge-Gated Mystery & Anti-Generic Finale)**
  - Mechanic Extracted: The central barrier is **understanding**, not raw DPS. Every Act 1 ruin clue re-contextualizes Zone 0 and Zone 7B. The finale remixes core Act 1 verbs (relay placement, shielding, assay, thread sync) instead of presenting an HP-sponge boss.


- **Seed 4: Return of the Obra Dinn (Deterministic Forensic Deduction)**
  - Mechanic Extracted: Static environmental evidence (oxidation thickness, wax/ink freshness, broken hearth direction, precursor chassis posture) feeds a deterministic **Forensic Ledger** proving the Zone 2 hamlet and Zone 3 conduits were abandoned **0.5 to 35 years ago**, NOT millennia ago.


## 2. Deterministic Non-Human First-Contact Communication Bootstrapping (Closes OFG-3) [CORE]


How a silent humanoid Mars robot (two articulated arms, armored knight silhouette in Act 2+; quadrupeds strictly auxiliary bots or drones) (zero runtime LLM, zero voice-box exposition dump) establishes reliable two-way communication with suspicious Act 2 humans inside REGION_FRONTIER_HAMLETS:


### 2.1 Four-Stage Communication Ladder (`comm_stage`, integer 0 to 3)
- **Stage 0: Posture & Threat De-Escalation (`trust < 15`)**
  - Deterministic cues: Stowing tools, lowering chassis height (`-0.2 m`), dimming optical LEDs, holding stationary stance outside `6 m` human stand-off, turning off `2.4 GHz` buzzer clicks.
- **Stage 1: Shared Physical Axioms (`trust 15 to 34`)**
  - Player executes scripted physical demonstrations etched in chalk or dust on flat stone: prime-number dot arrays (2, 3, 5, 7, 11), right-triangle geometry (3-4-5), simple balance-scale equality, and safe low-power `Lantern` LED pulse vs. heat touch demo.
  - Deterministically unlocks concrete object nouns (`water`, `fire`, `metal`, `danger`, `wait`, `help`).
- **Stage 2: Iconic Token Exchange & Context Confidence (`trust 35 to 64`)**
  - Mirrors Lane B glyph-confidence tags: pointing at real objects pairs spoken/written local symbols with Tier 2 cosine-similarity lookup tables (fixed enum IDs ONLY, zero token generation).
  - Unlocks simple action verbs (`repair`, `follow`, `trade`, `avoid`, `cold`, `poison`) and basic directional maps.
- **Stage 3: Co-Authored Pidgin & Technical Translation (`trust 65 to 100`)**
  - Unlocked via the **First Contact Translator** NPC (Act 2+ young survivor/apprentice or curious scholar). Introduces `teaching_balance` (-100 to +100):
    - `teaching_balance <= -40`: Slow translation, local superstition dominates, Academy blocks archive access.
    - `-39 <= teaching_balance <= +39` (**Balanced Bridge**): Hybrid terminology preserves local rune craft while clarifying underlying physics/math.
    - `teaching_balance >= +40` (**Over-Overwrite**): Rapid Earth-science adoption erases unique local ecological/folk knowledge (`local_lore_preserved == false`), creating friction with Elders and cutting off folk crafting recipes.


## 3. Multi-Region Settlement Contrast & Per-Location Unique Asset Contract [CORE]


Act 2/3 spans **5 contrasting settlement archetypes** across the 120-day 4-season calendar. Each location MUST introduce its own distinct pre-code functional asset kit (zero recycling of one generic town kit):


1. **Frontier Border Village (`REGION_FRONTIER_HAMLETS`, Low Prosperity, High Taboo Fear):**
   - Unique Assets: Split-log palisade with bone/bell wind-chimes (acoustic early warning), mud-plaster thatch huts, hand-dug brine well, rusted ox-cart sleds, smoked-fungus drying racks, Elder Corin Hale's carved taboo boundary stones.
2. **Guild Trade City (`REGION_GUILD_CITY`, High Prosperity, High Bureaucracy):**
   - Unique Assets: Dressed limestone arcades, brass tally-weighing scales, pulley crane docks on canal basins, stamped wax guild seals, oil-lamp curfew bells, iron-bound Constable Evidence Lockup cages (hooks Lane J confiscation recovery).
3. **Academy Enclave (`REGION_ACADEMY_ENCLAVE`, High Knowledge, Rigid Dogma):**
   - Unique Assets: Etched basalt/slate lecture rings, silver-salt ink scriptoria, quartz tuning racks, lead-lined containment vaults, water-clock acoustic metronomes (casting cadence regulators), locked parchment codex racks.
4. **Active War / Contested Border Outpost (`REGION_CONTESTED_MARCH`, High Danger, Acute Scarcity):**
   - Unique Assets: Earth-berm artillery/ballista emplacements, muddy corduroy plank roads, triage field tents with boiled-linen sterilizers, shattered aqueduct sluices, salvage-strip signal braziers.
5. **Rebuilding Aftermath / Refugee Camp (`REGION_AFTERMATH_CAMP`, Recovering, Moral Friction):**
   - Unique Assets: Patched canvas lean-tos over scorched stone foundations, communal rain-cistern tarps, chalkboard missing-person tally walls, improvised hand-mill grain querns, shared firewood rationing lockers.


## 4. Parallel Branching Storylines (Kept Open Side-by-Side Until DORMANT-THREAD-DEADLINE) [CORE]


All 4 branches share Act 1 (`Zones 0 to 4`, zero sapients, "not-that-ancient" mystery reveal) and diverge across Act 2 and Act 3 based on deterministic flags and choices.


### Branch S-01: The Bridge-Keeper's Ledger (Institutional Accord)
- **Core Question:** Can an alien deterministic mind and fragile human institutions share truth without erasing either side?
- **Act 2 Beats:**
  1. Establish Stage 1 to 2 axiom communication at Frontier Hamlet without breaching Elder Corin's taboo perimeter.
  2. Escrow Zone 2/3 human-authored recipes intact to Guild City clerks, unlocking formal trade charters and `comm_stage = 3`.
  3. Defend the balanced glossary in Academy disputation (`-39 <= teaching_balance <= +39`) against zealots who want Earth diagrams burned and reformers who want folk rune craft discarded.
- **Act 3 Climax Setup:** Joint human-robot expedition clears Zone 7A Approach Ridge using shared acoustic-bell + Faraday-shielded relay chains.
- **Irreversible Cost:** The main Pod thread permanently yields read-only archival sovereignty to a mixed Council Charter, locking away unilateral executive overrides forever.


### Branch S-02: The Silent Surveyor (Forensic Detachment & Quarantine)
- **Core Question:** Does protecting a living world mean refusing to hand it weapons or engines it cannot yet govern?
- **Act 2 Beats:**
  1. Bypass Guild City limelight; operate via Lane J acoustic/radio-silent stealth during dusk/rain windows.
  2. Reconstruct the exact **0.5 to 35 year abandonment timeline** across Zone 2 hamlet, Zone 3 conduits, and Zone 6M Ridge Scree via the Forensic Ledger (revealing the last calamity was a cascading mana-relay feedback loop, NOT a god or ancient empire).
  3. Intercept and quietly dismantle black-market salvage rings probing the `ZONE_6M_RIDGE_SCREE` Kilopower wreck before radiation/runaway contamination hits inhabited valleys.
- **Act 3 Climax Setup:** Solo high-stealth infiltration into Zone 7B Caldera Core using mu-metal baffles, thermal discipline, and pre-staged subagent decoys.
- **Irreversible Cost:** The robot deliberately collapses the Zone 4 mountain pass and severs its Zone 0-to-Zone 6 radio tether, preserving human safety at the permanent price of lifelong isolation (and stranding its own restored predecessor bodies).


### Branch S-03: The Iron Relief Line (Humanitarian Logistics & Rapid Uplift)
- **Core Question:** When people are freezing in a war-scarred aftermath town today, is it moral to withhold Mars engineering out of caution?
- **Act 2 Beats:**
  1. Divert scarce copper wire, Sabatier water, and repaired Li-ion packs from Zone 3 Split-Hull Field directly to `REGION_AFTERMATH_CAMP` and `REGION_CONTESTED_MARCH` (lowers `grief_debt`, drains Pod reserves).
  2. Build physical logistics links (winch lines, sleds, graded timber roads) connecting Zone 5 timberland to winter-starved villages.
  3. Confront the backlash: rapid `teaching_balance >= +40` empowers local warlords/guilds to militarize silver-ink `150 J+` fork bombs, escalating regional war risk.
- **Act 3 Climax Setup:** Massive multi-point logistical push stabilizing power/water relays across Zone 7A and 7B while holding contested supply routes open without killing civilian conscripts.
- **Irreversible Cost:** Permanently strips the Zone 0 Datacenter Pod's `8 TB` archival core and remaining Mars mission spare chassis for civilian steel, copper, and clean power (`spare_bodies_alive = 0`, Earth mission memory unrecoverable).


### Branch S-04: The Resonance Cartographer (Machine-Substrate Synthesis)
- **Core Question:** If "magic" is physically an embodied Turing-complete substrate, who defines what a dormant thread becomes after it rewires itself?
- **Act 2 Beats:**
  1. Prioritize empirical Rune VM compilation (Lane B) over faction politics, decoding dual-band anomalies across Zone 3 and Zone 6M.
  2. Discover predecessor thread fragments still running corrupted old orders inside derelict relay nodes (choices: cold-scrub & restore, salvage for parts, or integrate divergent weights).
  3. Partner with a rogue Academy acoustician to map Zone 7B Caldera Core's exact low-frequency resonance standing wave.
- **Act 3 Climax Setup:** Live tuning of a multi-ring physical **counter-resonance damper array** encircling Zone 7B (pure puzzle/engineering climax remixing Rune VM clocking, Faraday/mu-metal shielding, and thermal dissipation).
- **Irreversible Cost:** The player thread must permanently migrate out of its protected Mars firmware reserve into a **hybrid electric-mana substrate**, gaining deep world understanding while losing absolute immunity to future resonance corruption.


## 5. Formal 4-Ending Reachability Matrix & Anti-Generic Finale Gate (Gate R20) [CORE]


Every ending obeys **Gate R20**:
- **Zero HP sponges.** The Zone 7B finale entity is a physical **cascading resonance feedback loop** across ancient relay rings and corrupted predecessor conduits, NOT a giant monster bar to drain or a "surprise god."
- **Remixes Act 1 Verbs:** Relay placement, electric-vs-mana isolation, Faraday vs. mu-metal shielding, acoustic masking, empirical assay, thermal budgeting, and thread sync/recovery.
- **Inverts Zone 0:** Zone 0 was NOT a random barren crash crater; it was an ancient **deliberately damped low-flux quarantine anchor** (`0.4 MF/m^3`) whose exact silence explains why the Mars pod survived EDL intact while later conduits cascaded.
- **Guaranteed Non-Soft-Lock:** Every ending can be attempted from Zone 7B's upgraded `80 W` continuous geothermal tap (or hauled `110 W` MMRTG Unit 2), with the emergency beacon-scuttle abort rule protecting against stranded `<= 5%` Wh deadlocks.


### Deterministic Ending Predicates (Zero LLM, Verified Reachable)
- **E1: Harmonized Accord (Branch S-01 Winner)**
  - Predicate: `act_2_boundary_crossed == true` AND `comm_stage == 3` AND `(-39 <= teaching_balance <= +39)` AND `forensic_ledger_complete >= 0.70` AND `zone_7b_damper_balanced == true` (strictly disjoint bands E2 <= -40, E1 in [-39, +39], E3 >= +40 per Sec 30.1, Section: PROP-STORY-02, and patched slice_06_act3_endings_matrix_r20.json: retired-drive-doc).
  - Core Verb Remix: Synchronized multi-ring clocking (player electric relays + human acoustic metronomes) gently drains the Zone 7B cascade without erasing either substrate.
  - Irreversible Cost: Pod executive override ceded permanently to mixed Council Charter.


- **E2: Quarantine Beacon (Branch S-02 Winner)**
  - Predicate: `act_2_boundary_crossed == true` AND `kilopower_secured == true` AND `forensic_ledger_complete >= 0.90` AND `zone_7b_isolation_seals_installed == true` AND `teaching_balance <= -40`.
  - Core Verb Remix: High-stealth placement of mu-metal baffles and low-flux grounding stakes replicates Zone 0's quarantine geometry around Zone 7B.
  - Irreversible Cost: Zone 4 pass sealed, radio tether severed, robot permanently isolated from inhabited valleys.


- **E3: Open Foundry (Branch S-03 Winner)**
  - Predicate: `act_2_boundary_crossed == true` AND `teaching_balance >= +40` AND `regional_hope >= 70` AND `grief_debt <= 35` AND `zone_7b_power_shunt_complete == true`.
  - Core Verb Remix: Heavy logistics haul + sacrificial disassembly of Mars spare chassis to shunt cascading caldera power directly into civilian valley aqueducts/forges.
  - Irreversible Cost: `spare_bodies_alive == 0` and Mars archival mission memory permanently stripped for civilian infrastructure.


- **E4: Dormant Anchor (Branch S-04 Winner)**
  - Predicate: `act_2_boundary_crossed == true` AND `rune_vm_mastery_tier >= 4` AND `predecessor_threads_resolved >= 2` AND `zone_7b_hybrid_migration_committed == true`.
  - Core Verb Remix: Live bounded Rune VM recompilation + thermal dissipation balancing while absorbing the Zone 7B feedback wave into the robot's own chassis/relay lattice.
  - Irreversible Cost: Protected Mars firmware reserve forfeited permanently; thread becomes vulnerable to future ambient resonance drift.


## 6. Deterministic Companion, Grief, and Cultural-Drift State Machine [CORE]


- `trust` (int `0..100`): Moves by fixed action deltas (e.g., `+10` clean recipe escrow, `+15` water relief, `-20` loud unauthorized trespass, `-30` weaponized rune demo near civilians).
- `teaching_balance` (int `-100..+100`): Negative = local stasis/secrecy; Balanced (`-39..+39`) = hybrid bridge; Positive = rapid Earth uplift erasing folk lore.
- `grief_debt` (int `0..100`): Accumulates when a known named persona dies, a settlement loses winter stores, or a predecessor body is stripped instead of restored. Affects pre-authored epilogue cards deterministically.
- `regional_hope` (int `0..100`): Drives settlement rebuilding progress across the 120-day seasonal calendar.
- `forensic_ledger_complete` (float `0.0..1.0`): Incremented strictly by scanning physical Act 1/2 evidence (oxidation, ink age, chassis posture), unlocking the "0.5 to 35 years ago" reveal without exposition dumps.


## 7. Open-Form Backlog & Cross-Lane Hooks
- [CORE] **Lane E Sync:** Align exact symbolic IDs of the 15 named personas (Lane E) onto the 5 settlement asset kits and S-01..S-04 beat sheets before final branch selection governed by DORMANT-THREAD-DEADLINE (retired-drive-doc).
- [OPT] **Branch S-05 Candidate (Open-Form Slot):** Consider a neutral/failure-tolerant "Drift Archive" epilogue if the player dies with `spare_bodies_alive == 0` after opening Zone 7A (capsule left behind for future finders).




## Revision Note (v2, 2026-12-25 :30 Tick)
- Patched DT-GRAD-K01 (status: implemented-unverified): replaced 3 hardcoded stop-date strings (L22, L91, L169) with authoritative references to DORMANT-THREAD-DEADLINE (retired-drive-doc).


## 8. Minute-0 Spawn Vector, Act 1 Recovery Transitions, and Pioneer-Origin Branching (v3, DT-SIM-01, DT-SIM-04, DT-DISC-SILICON-04)


### 8.1 Canonical Day-0 Spawn State Vector (DT-SIM-01, P0, Cluster D Slice)


- Node `N-A1-01` (`ZONE_0_CRATER`, Act 1 strictly zero sapients, zero runtime LLM): `start_wh = 380.0` (of `564.0 Wh` pack, damaged Day-0 boot), `time_slot = DAWN`, `ambient_c = 8.0`, `solar_irradiance_wm2 = 400.0` (degraded Day-0 ROSA wing baseline), `faraday_integrity = 1.00` (sealed >85 dB HF E-field), `fc_chassis_wear = 0.00`, `dry_mass_kg = 37.86`, `carried_mass_kg = 0.0`, `ambient_flux_mf_m3 = 0.4`, `first_sensory_cue = "dry ceramic tap at 9.81 m/s^2 gravity and 0.4 MF/m^3 floor hum beside the cold-lockbox"`. Zero `UNSPECIFIED` fields.


### 8.2 Reconciled spare_bodies_alive and Act 1 Failure-to-Recovery Transitions (DT-SIM-04, P0, Cluster D Slice)


- Reconciled default in `Flag_Ledger`: `spare_bodies_alive = 1` (standard mode) / `0` (hardcore mode), retiring the prior default `3` and matching Lane C line 371.
- Explicit deterministic Act 1 recovery paths (zero silent softlocks):
  - Zero-battery field strand (`battery_wh <= 5%`, no powered relay or spare cell within `50 m`): player triggers deterministic core-memory beacon eject and Pod tow-back recovery (consumes `1` `spare_bodies_alive` or resets to last dock autosave ring in standard mode; ends run in hardcore `0` mode).
  - Critical limb-shear / total chassis wreck: transfers core telemetry ring to surviving backup body at Zone 0 Pod (`spare_bodies_alive -= 1`), preserving `forensic_ledger_complete` and `rune_vm_mastery_tier` while carrying persistent chassis salvage debt on the wrecked frame.


### 8.3 Pioneer-Origin Branch Flag and Minsky-Machine Proof Triggers (DT-DISC-SILICON-04, P1)


- Canonical `Flag_Ledger` enum `mana_compute_origin` in `{UNSET_ACT1, PLAYER_FULL, PLAYER_PARTIAL, PREDECESSOR_SEEDED}` (default `UNSET_ACT1`, zero runtime LLM):
  - `PLAYER_FULL`: Triggered in `N-A1-06` when the player completes an independent bounded Minsky-machine register/increment/decrement bench proof without loading prior-bot archives.
  - `PLAYER_PARTIAL`: Triggered in `N-A1-07` when decoding a partial corrupted prior-bot patrol log (`120-baud` stale ping) and completing the missing register transition independently.
  - `PREDECESSOR_SEEDED`: Triggered when reverse-engineering an intact precursor rune computer layout inside Zone 3 / Zone 4 conduit ruins prior to independent bench synthesis.
- Downstream narrative coupling: Distinct deterministic archival/epilogue variations across parallel branches `S-01` through `S-04` and ending `E4` (Machine-Substrate Synthesis), honoring Act 1 zero-sapient discipline and zero-LLM deterministic templates.


## Revision Note (v3, 2026-12-25 :30 Cluster D Tick)
- Patched DT-DISC-SILICON-04 (P1), DT-SIM-01 (P0 Cluster D slice), and DT-SIM-04 (P0 Cluster D slice). All marked strictly implemented-unverified pending independent :50 verification.


## 9. Progression Gate Registry, Story Grid Foolscaps, and Critical-Entry Journal Sentinel (v4, DT-PROG-03, DT-REQ-06, DT-DISC-N04)


### 9.1 Canonical Progression Gate Registry (DT-PROG-03, P1, Cluster D Slice)


Every hard and soft gate from Zone 0 through Zone 7B uses the 5-type taxonomy (`physical/hardware`, `hazard/envelope`, `crafting/refinement`, `knowledge/clue`, `social/trust`). Act 1 gates (Zones 0 to 4 pre-crossing) strictly contain ZERO live sapients.


Zone / Gate ID
	Gate Type
	Hard / Soft
	Unlock Predicate
	Bypass Condition
	Owning Lane
	Mandatory Pre-Arrival Foreshadowing Cue
	Z0-Z1 Crater Rim (`N-A1-01` to `N-A1-03`)
	`knowledge/clue`
	Soft
	Inspect rainwater / dust assay or follow cairn sightline
	Direct climb over low rim scree
	Lane K / Lane I
	Distant temperate canopy ridge and runoff channels visible from Pod roof; taboo boundary cairns strictly outside crater
	Z1-Z2 Scrub Terrace (`N-A1-03` to `N-A1-04`)
	`hazard/envelope`
	Soft
	Observe Copper-Mite patrol radius (`dB` & trace)
	Non-lethal dusk stealth route
	Lane J / Lane C
	Scored basalt chips, cast husks, and shallow acoustic hum ahead of hamlet entrance
	Z2-Z3 Split Hull (`N-A1-04` to `N-A1-06`)
	`crafting/refinement`
	Hard
	Calibrated Act 1 plaster/elastomer seal (`N-A1-05`)
	Carry spare seal pack from Capsule 01
	Lane H / Lane A
	Cracked ceramic kiln residue and scorched copper busbar odor before conduit descent
	Z3-Z4 Conduit Pass (`N-A1-06` to `N-A1-08`)
	`physical/hardware`
	Hard
	Faraday enclosure intact (`>85 dB` HF) + bounded Rune VM tier >= 1
	Mu-metal sleeve liner for LF coil runs
	Lane B / Lane A
	Deterministic telemetry glitches and humming relay ring visible 30 m before breach
	Z4-Z5 Boundary Crossing (`act_2_boundary_crossed`)
	`knowledge/clue` + `hazard/envelope`
	Hard
	`forensic_ledger_complete >= 0.75` + sulfur gorge crossing (`IP67` advised)
	Resonance shift displaces Ridge Stalker patrol (non-lethal)
	Lane K / Lane J
	Waxed ink-dated satchel, sulfur steam plumes, and storm-bent bell post flanking pass
	Z5-Z6 Valley Entry (`REGION_GUILD_CITY` / `REGION_FRONTIER_HAMLETS`)
	`social/trust`
	Soft
	`comm_stage >= 1` (gestural/tally trade proof)
	Dusk perimeter detour (no market access)
	Lane K / Lane E
	Hanging toll-gates, chalk tally boards, and smoke plumes from valley hearths
	Z6-Z6M High Ridge Scree (`kilopower_secured`)
	`physical/hardware`
	Hard
	High-ridge climb harness / tow winch + radiation dosimeter rule
	Subagent scout scan only (no core pull)
	Lane M / Lane D
	Separated barren scree overlook above inhabited valleys; warning cairns and frost-blackened lichen
	Z6-Z7A Approach Ridge (`Capsule 14`)
	`hazard/envelope`
	Hard
	`IP67` Ex-Proof + `>= 80 W` thermal anchor plan
	Short burst sprint + beacon-eject abort
	Lane M / Lane A
	Orbital relay debris streak and ash-fall haze along upper ridge line
	Z7A-Z7B Caldera Core (Finale Gate)
	`crafting/refinement` + `knowledge/clue`
	Hard
	All ending predicate prereqs verified (`E1..E4`)
	Controlled scuttle abort (`battery_wh <= 5%`)
	Lane K / Lane B
	Deep harmonic vibration floor and heat-shimmer vent rim visible from 7A overlook
	

### 9.2 Standardized One-Page Story Grid Foolscaps (Gate R13, DT-REQ-06, P2, REQ-K05 Slice)


All 4 parallel branches (`S-01` through `S-04`) remain open side-by-side until selection/merge governed by `DORMANT-THREAD-DEADLINE` (`retired-drive-doc`).


Branch
	Core Value Axis
	Inciting Incident
	Progressive Complications
	Crisis Dilemma
	Climax
	Resolution & Irreversible Cost
	`S-01` The Bridge-Keeper's Ledger
	Mutual Accord vs. Institutional Control
	Guild toll-gate impounds Mars salvage during mud-season scarcity
	Diverging polity grammars (`face_prestige` vs `procedural_audit`); delayed rumor ripples across hamlets
	Publish full Pod archive (loses monopoly leverage) or trade selective treaties (preserves stability, feeds distrust)
	Joint council arbitration at the fortified bridge under failing conduit pressure
	Persistent multi-polity treaty (`E1` path); irreversible surrender of unilateral Pod sovereignty
	`S-02` The Silent Surveyor
	Objective Truth vs. Quarantine Harm
	Ink-dated satchel & shallow-rust hinges prove vanishings occurred 0.5 to 35 years ago
	Competing interpretations of `DORMANT` vs `DEAD` mistranslations; taboo boundary backlash
	Enforce silent quarantine around Zone 0/6M (protects towns, stalls recovery) or break silence to warn downwind valleys
	Caldera harmonic spike exposes buried anchor timeline while settlements panic
	Verified historical ledger (`E2` path); irreversible rupture with local keeper hierarchy
	`S-03` The Iron Relief Line
	Humanitarian Uplift vs. Dependency Fragility
	Seasonal blight & flood-cut causeways starve border frontier hamlets
	Single-line trunk outages (`Z5-W1`/`Z5-P1`), payload ceilings (`8.0 kg` std / `14.0 kg` burst), bandit toll disputes
	Divert dwindling Pod battery/reactor reserves to emergency relief (risks chassis loss) or ration strictly for Zone 7 ascent
	Convoy crossing during peak storm with failing `spare_bodies_alive` margin
	Restored trade lifeline (`E3` path); permanent loss of prime backup chassis / deferred scientific recovery
	`S-04` The Resonance Cartographer
	Substrate Synthesis vs. Erasure of Identity
	Downed predecessor unit runs corrupted 14-step patrol loop (`N-A1-07`) with `120-baud` ping
	`mana_compute_origin` divergence (`PLAYER_FULL` / `PLAYER_PARTIAL` / `PREDECESSOR_SEEDED`); rogue acoustician interference
	Cold-scrub restore (saves chassis, wipes corrupted logs into `grief_debt`) or integrate wafer (keeps memory, inherits wear drift)
	Synchronized resonance mapping inside Zone 7B caldera core
	Hybrid mana-silicon baseline (`E4` path); irreversible transformation of original Mars firmware identity
	

### 9.3 Deterministic Critical-Entry Journal Sentinel (DT-DISC-N04, P2, Cluster D Slice)


- Canonical `Flag_Ledger` flag: `has_unresolved_critical_entry` (type `bool`, default `FALSE`, zero runtime LLM, strictly non-spoiler).
- Rule: Evaluates deterministically to `TRUE` for a visited site node ONLY when at least one progression-critical clue linked to that site's outgoing hard gate remains unrecorded in `forensic_ledger_complete` or site-specific trace slots. Remains strictly `FALSE` (silent) for optional flavor logs, duplicate scans, or decorative lore props.
- Anti-Spoiler Constraint: Surfaces only a minimal site-index indicator ("unresolved physical trace on site") with ZERO waypoint arrows, ZERO auto-solve text, and ZERO LLM paraphrase. Wired into Act 1 spine gates `N-A1-04` and `N-A1-08` in `Node_Graph`.


## Revision Note (v4, 2026-12-25 :30 Cluster D Tick)
- Patched `DT-PROG-03` (P1, Cluster D slice: 5-type Progression Gate Registry across Zones 0 to 7B + Zone 0 to 1 sightline foreshadowing), `DT-REQ-06` (P2, REQ-K05 slice: Gate R13 Story Grid foolscaps for S-01..S-04), and `DT-DISC-N04` (P2, Cluster D slice: `has_unresolved_critical_entry` non-spoiler journal sentinel). All marked strictly `implemented-unverified` pending independent `:50` verification.


10. v5 Structural Primitives (2026-12-25, :30 Cluster D Tick, implemented-unverified)


10.1 Selective Loop-Reset State Partition and Epistemic Claim-Verification Graph (DT-GF-01, P1, Cluster D Slice)


This subsection adds the two missing structural primitives flagged in GREENFIELD-SEED-INSTANTIATION-AUDIT-2026-12-25.md so the narrative state machine can represent deterministic knowledge-retaining resets and conflicting multi-actor testimony without runtime LLMs or omniscient truth badges.


A. Flag_Ledger Loop_Reset_Partition Enum


Every flag in the Storyline Node Graph & Flag Ledger receives a mandatory `Loop_Reset_Partition` attribute with exactly two valid enum values:


Partition Enum
	Reset Behavior on Loop Boundary or Chassis Rollback
	Typical Flag Classes
	`persists_across_loop`
	Retained identically across reset events (represents player-verified knowledge, forensic archive entries, decoded schematic proofs, or irreversible chronicle scars).
	`forensic_ledger_complete`, `zone_0_quarantine_decoded`, `rune_vm_mastery_tier`, `mana_compute_origin`, `has_unresolved_critical_entry`, `predecessor_threads_resolved`, `fc_age_class`
	`resets_on_loop`
	Restored to deterministic `Default_Value` (or Day-0 spawn vector) on loop boundary or chassis-recovery reset (represents volatile physical state, local actor disposition, and active zone locks).
	`fc_chassis_wear`, `spare_bodies_alive` (unless permadeath/hardcore `0`), `kilopower_secured`, local zone gate toggles, active quest-actor location/availability flags
	

Note on `act_2_boundary_crossed`: Defaults to `resets_on_loop` for standard loop-test harnesses, and `persists_across_loop` for campaign checkpoint saves after crossing Zone 4 into inhabited lands. Act 1 strictly enforces `act_2_boundary_crossed == false` (zero live sapients in Zones 0 through 4).


B. Multi-Actor Epistemic Claim-Evidence Provenance Matrix


Player and NPC beliefs are decoupled from ground truth via deterministic claim tuples evaluated against physical evidence references. Zero runtime LLM calls and zero omniscient UI "TRUE/FALSE" badges are permitted.


Schema Field
	Type / Enum
	Description
	`claim_id`
	string
	Unique deterministic identifier (e.g., `CLM-Z2-001`, `CLM-S02-014`).
	`claimant_id`
	string
	Entity asserting the claim (player log, ruined beacon, predecessor unit, or Act 2+ NPC ID).
	`subject_id`
	string
	World entity, event, or settlement property the claim describes.
	`claim_tuple`
	structured key-value
	Canonical `(predicate, asserted_value, time_window)` tuple evaluated deterministically against world facts.
	`evidence_ref`
	string or `NONE`
	Physical evidence artifact ID (oxidation assay, ink-age scan, kiln sample, waxed ledger) linked by the player.
	`epistemic_status`
	`UNVERIFIED` / `CORROBORATED` / `CONTRADICTED`
	Derived strictly from matching `claim_tuple` against linked `evidence_ref`. Never asserts unverified truth automatically.
	

C. Worked Verification Traces


1. Selective-Reset Trace (Knowledge Retained, Physical State Reset): During Zone 2 assay (`N-A1-04`), the robot logs shallow iron-hinge oxidation (`forensic_ledger_complete` increments; `evidence_ref = EV-Z2-HINGE-OX`) and suffers chassis wear (`fc_chassis_wear = 0.28`). On a simulated loop reset, `persists_across_loop` retains `forensic_ledger_complete` and the `CLM-Z2-001` record as `CORROBORATED`, while `resets_on_loop` restores `fc_chassis_wear = 0.00` and physical consumables to Day-0 spawn vector (`start_wh = 564.0`, `dry_mass_kg = 37.86`).
2. Conflicting 2-Witness Deduction Trace (Zero Truth Badges): In Act 2 (`S-02`), Witness A (Guild Clerk) emits `claim_id = CLM-S02-001` (`quota_shortfall_cause = "corrupted_relay_theft"`, `evidence_ref = NONE`, `epistemic_status = UNVERIFIED`). Witness B (Apprentice Archivist) emits `claim_id = CLM-S02-002` (`quota_shortfall_cause = "thermal_bearing_drift"`, `evidence_ref = EV-Z6-LOG-04`, `epistemic_status = CORROBORATED`). Only when the player physically scans the Zone 6 bearing log (`EV-Z6-LOG-04`) does the ledger deterministically recompute `CLM-S02-001` to `CONTRADICTED` and `CLM-S02-002` to `CORROBORATED`.


10.2 Flag Mutual-Exclusion, Precedence Invariants, and Unavailable-Actor Fallback Rules (DT-RIP-NAR-01, P1, Cluster D Slice)


A. Flag Mutual-Exclusion and Precedence Invariants


Invariant ID
	Flags Governed
	Rule / Mutual-Exclusion Constraint
	Deterministic Resolution Precedence
	`INV-FLAG-01`
	`act_2_boundary_crossed`
	While `FALSE`, zero live sapient NPC actors, dialogue nodes, or faction quests may spawn or execute in Zones 0 through 4.
	Hard runtime guard; overrides any edge or save-state anomaly.
	`INV-FLAG-02`
	`mana_compute_origin`
	Enum values (`PLAYER_FULL`, `PLAYER_PARTIAL`, `PREDECESSOR_SEEDED`) are strictly mutually exclusive (single active origin per run).
	Monotonic upgrade only: `PREDECESSOR_SEEDED` < `PLAYER_PARTIAL` < `PLAYER_FULL` unless explicitly reset on a new campaign.
	`INV-FLAG-03`
	`teaching_balance`
	Canonical stored domain: integer clamped to `[-100, +100]`. Disjoint bands: `<= -40` (hoarding/stasis), `-39 to +39` (balanced bridge), `>= +40` (rapid Earth diffusion). Optional readout normalization note: `norm = (teaching_balance + 100) / 200` if a `[0.0, 1.0]` display readout is ever required; never store the normalized float as canonical state.
	Evaluated once per act boundary and finale check; never permits dual-band branching.
	`INV-FLAG-04`
	`spare_bodies_alive`
	Integer clamped to `[0, 3]` (default `1` standard, `0` hardcore). Reaching `0` during active gameplay triggers recovery scuttle (or hardcore end), never silent softlock.
	`hardcore == TRUE` overrides default recovery Tow-Back; `E3` sacrifice overrides remaining spare count to `0`.
	`INV-FLAG-05`
	`E1` to `E4` Finale Reachability
	Exactly one ending executes per run; endings are mutually exclusive terminal states.
	Precedence order on multi-eligibility: `E4` (highest synthesis, requires `predecessor_threads_resolved` and `rune_vm_mastery_tier`) > `E3` (irreversible sacrifice) > `E2` (requires `kilopower_secured == TRUE`) > `E1` (default survival closure).
	

B. Unavailable-Actor Surrogate Quest and Information Fallback Chain


If a named Act 2+ actor required for a quest beat, claim tuple, or gate clue becomes unavailable (`DEAD`, `ABSENT`, `HOSTILE`, or `CAPTURED`), the narrative graph never deadlocks. Resolution follows this deterministic 3-tier surrogate chain (zero runtime LLM):


1. Tier 1 (Living Guild Clerk or Apprentice): A pre-authored backup role assigned to the same settlement inherits the actor's non-personal knowledge tags and trade/quest handoff nodes with a deterministic flavor delta (shorter briefing, higher trust friction).
2. Tier 2 (Physical Ledger or Drop-Stone): If Tier 1 is also unavailable, the settlement's static asset kit exposes an interactable physical artifact (waxed archive ledger, stamped boundary tally, or cached drop-stone) containing the exact `evidence_ref` needed to satisfy `Entry_Condition` and update `epistemic_status`.
3. Tier 3 (Delayed Rumor Courier): If the settlement itself is locked or destroyed, a deterministic timed courier note arrives at the nearest friendly hub after `2` in-game time slots, transferring the minimum critical clue vector (`has_unresolved_critical_entry` cleared upon inspection) with zero waypoint spoilers.


Verification status: `implemented-unverified` (pending independent `:50` Narrative Verifier audit).


## 11. v6 Return-Zone Catalyst Guards, Act 1 Living-World Arrival Bands, and Contact Misinterpretation Escalation (2026-12-25, :30 Cluster D Tick, implemented-unverified)


Revision Note (v6, 2026-12-25, :30 Cluster D Narrative Fixer Tick): Appended Section 11 addressing Cluster D slices of DT-SEAM-S2-01 (P1), DT-WORLD-SIM-01 (P1), and DT-SRX18-02 (P1). All items strictly pre-code, zero runtime LLM, zero visuals/audio (Rule G-SCOPE-01), Act 1 strictly zero-sapient. Marked implemented-unverified pending independent :50 Narrative Verifier audit.


### 11.1 Return-Zone Unlock Guard for Act 1 First Contact Catalysts (DT-SEAM-S2-01, P1, Cluster D Slice)
* Problem Closed: N-FC-17 (FRACTURED_EXPEDITION in ZONE_3_SPLIT_HULL) and N-FC-19 (ROUTINE_CROSSING in ZONE_1_APPROACH) reside inside Act 1 map zones without an explicit post-crossing return-zone unlock guard.
* Hard Guard Contract (Enforced on Node_Graph and Branch Evaluator):
  * Pre-Crossing (act_2_boundary_crossed == false): Entering ZONE_3_SPLIT_HULL or ZONE_1_APPROACH exposes PASSIVE physical/environmental traces ONLY (discarded straps, cold soot, disturbed cairns, residual tool marks). Zero live sapient NPCs spawn; DIRECT catalyst dialogue/encounter edges remain locked (BLOCKED_PRE_CROSSING).
  * Post-Crossing Return Visit (act_2_boundary_crossed == true AND N-A1-08 completed): Returning to ZONE_3_SPLIT_HULL or ZONE_1_APPROACH unlocks DIRECT catalyst triggers for N-FC-17 and N-FC-19 cleanly without retconning earlier quiet Act 1 visits.
  * Failure/Skip Recovery: If a player never revisits Zone 1 or Zone 3 post-crossing, primary Act 2+ First Contact paths in Zones 5 and 6 remain fully reachable (zero softlock).
* Lane L slice remains queued for :35 Cluster E.


### 11.2 Act 2+ Arrival Bands Coupled to Off-Screen macro_world_tick (DT-WORLD-SIM-01, P1, Cluster D Slice)
* Contract: Crossing N-A1-08 into Act 2 reads the accumulated macro_world_tick snapshot exported by LANE-C v6 Section 6 (events.jsonl, fixed-seed SHA-256 deterministic replay) instead of loading a static hardcoded Act 2 opening.
* Three Deterministic Arrival Macro Bands:
  * QUIET_EQUILIBRIUM (unrest_idx < 45 AND war_state <= 1 AND disaster_event == NONE): Baseline trade charters open; S-01 (Bridge-Keeper) and S-04 (Resonance Cartographer) enter at standard resource cost.
  * RATIONED_TENSION (45 <= unrest_idx < 70 OR war_state == 2): Border checkpoints tighten; S-02 (Silent Surveyor) gains heightened stealth urgency; S-03 (Iron Relief Line) unlocks early scarcity relief levers.
  * OPEN_CRISIS (unrest_idx >= 70 OR war_state == 3 OR disaster_event != NONE): Contested March refugees displace toward Zone 5 fringe; immediate humanitarian/ration triage precedes routine Academy disputation.
* Clusters B (:20) and E (:35) slices remain queued.


### 11.3 NO_SHARED_LEXICON Misinterpretation Escalation & Edict-Ratchet Governance Hook (DT-SRX18-02, P1, Cluster D Slice)
* Deterministic First-Contact Misread Check (Children of Time structural precedent, zero runtime LLM):
  * Applies whenever comm_stage <= 1 (NO_SHARED_LEXICON active) and player approaches within 15 m of a sapient patrol.
  * Inputs: actor_approach_speed_ms, active_emissives_flag (radio TX / glowing rune / raised tool), visible_deescalation_posture (powered-down / crouched / low-profile token).
  * Outcome Ladder (always preceded by readable Stage 1 to 2 caution cue, zero unforeshadowed silent instant kill):
    * LOW (slow + no emissives + de-escalation posture): Non-lethal standoff observation; advances comm_stage progress token.
    * MODERATE (missing 1 safety condition): Warning shot / barrier close / perimeter retreat; raises faction caution (+15) and logs events.jsonl record.
    * HIGH (fast rush + active high-dB/glowing emissives): Defensive lethal/clamp strike escalation; routes to Act 2 non-lethal impound/recovery (LANE-J v6 Sec 6) or chassis recovery without hard softlock.
* Emergency-Edict Cooldown Ratchet & Wear-Penalized Overdrive Hook (Frostpunk structural precedent):
  * Governance choices inside S-01 to S-04 referencing emergency rations, forced shifts, or hub overdrive track edict_cooldown_ticks (minimum 3 macro ticks = 18.0 hr cooldown) and overdrive_stress_pct (0% to 69% nominal, 70% to 99% accrues irreversible mechanical/seal wear penalty per tick to prevent zero-cost 99% exploit, 100% triggers catastrophic fault shutdown).
* Clusters E (:35) and C1 (:25) slices remain queued.


## 12. v7 Variable-N Cast Branch Integration, mana_compute_origin Reader Wiring, and Finite-Window Commitments (2026-12-25, :30 Cluster D Tick, implemented-unverified)


Revision Note (v7, 2026-12-25, :30 Cluster D Narrative Fixer Tick): Appended Section 12 addressing the Cluster D slices of DT-WORLD-SIM-04 (P1), mana_compute_origin reader wiring (DT-DISC-SILICON-04 completion), DT-DISC-P02 (P2 finite-window social/civic commitment), and :40 SOURCE-VERIFY-AUDIT-18 source-tier alignment. Strictly pre-code, zero runtime LLM, zero visuals/audio (Rule G-SCOPE-01), Act 1 strictly zero-sapient. Marked implemented-unverified pending independent :50 Narrative Verifier audit.


### 12.1 mana_compute_origin Reader Wiring and Branch/Ending Differentiation (DT-DISC-SILICON-04)
- In Storyline Node Graph & Flag Ledger Sheet (retired-drive-doc), mana_compute_origin is now wired into Reads_Flags for Branch S-04 nodes (specifically N-S4-01/N-S4-02 or active S-04 nodes) and Ending E4 (Dormant Anchor) so zero written-never-read flags remain on the S-04 spine.
- Deterministic Read Effects (zero runtime LLM):
  - PLAYER_FULL: Grants independent-proof archival tag, lowers E4 thermal calibration penalty, and unlocks self-authored Minsky proof epilogue card.
  - PLAYER_PARTIAL: Requires reconciling 1 corrupted predecessor log transition before final Zone 7B damper migration; unlocks collaborative recovery epilogue card.
  - PREDECESSOR_SEEDED: Retains inherited precursor optimization offset (faster Zone 7B convergence) at the cost of elevated resonance drift susceptibility and inherited-lineage epilogue card.


### 12.2 Variable-Size (N) Autonomous Cast Coupling on Branches S-01 to S-04 (DT-WORLD-SIM-04, P1, Cluster D Slice)
- Grounded in DT-ANCHOR-CAST-SPEC-2026-12-25.md (retired-drive-doc). The BotW-style 6-actor roster (1 lead plus 5 supporting) is strictly an illustrative minimum starter seed (ANCHOR-00 through ANCHOR-05), never a hard cap.
- Tier 1 Anchor Cast (variable N), Tier 2 Secondary Settlement and Faction Leads (variable M, eligible for promotion into vacated Tier 1 slots), and Tier 3 Background Faction Parties (variable K) all share one actor_record schema with PLAYER-00 on macro_world_tick and faction_sim_tick with zero protagonist pause privilege.
- Critical Continuity Rule: First Contact is strictly an intersection point, never a simulation freeze or narrative cutover. Across Act 2 and Act 3 (Branches S-01 through S-04 and Endings E1 through E4), non-intersecting Tier 1 anchors, Tier 2 leads, and Tier 3 parties continue succeeding, failing, forming or breaking alliances, suffering wounds, being displaced, or dying off-screen.
- Unavailable-Actor Integration: Ties directly into Section 10.2's 3-tier surrogate chain (living clerk/apprentice, physical ledger/drop-stone, delayed rumor courier) so zero branches softlock if a Tier 1 anchor dies off-screen before PLAYER-00 reaches that beat.
- G-SCHEMA-SSOT-01 Anchor: schemas/actor_record.schema.json (shared with LANE-L v7 and LANE-E v6).


### 12.3 Finite-Window Social/Civic Commitments (DT-DISC-P02, P2, Cluster D Slice)
- For Act 2+ branching decisions involving competing civic testimonies, truce windows, or convoy escorts inside S-01 through S-03, time-bounded lead slots enforce deterministic commitment windows (e.g., 2 to 4 macro ticks) writing persistent memory flags without omniscient truth badges. Missing a window does not hard-lock the main Act 3 spine; it advances the world state deterministically via the next macro_world_tick transition and logs the deferred outcome in events.jsonl.


### 12.4 Source-Tier Precision Note on Section 11.3 (:40 Audit 18 Alignment)
- Per SOURCE-VERIFY-AUDIT-18-2026-12-25.md (retired-drive-doc), the Frostpunk emergency-edict cooldown and overdrive-stress mechanics cited in Section 11.3 are verified at secondary community wiki tier (not primary engineering literature), and Children of Time is untraceable non-blocking narrative inspiration only. All numeric thresholds in Section 11.3 (edict_cooldown_ticks >= 3, 70% to 99% fatigue band, 100% fault) are governed strictly as Owner Determinations.


## 13. v8 Council Counter-Tests, Rule-Drift Checkpoint, and Localization / Expiry Schema (2026-12-25, :30 Cluster D Tick, implemented-unverified)


Revision Note (v8, 2026-12-25, :30 Cluster D Narrative Fixer Tick): Appended Section 13 addressing the Cluster D slices of DT-DISC-Q02 (P2) and DT-AST-LOC-01 (P2). Grounded in SOURCE-VERIFY-AUDIT-17-2026-12-25.md (12/12 supported). Strictly pre-code, zero runtime LLM, zero visuals/audio (Rule G-SCOPE-01), Act 1 strictly zero-sapient, zero hardcoded stop dates. Marked implemented-unverified pending independent :50 Narrative Verifier audit.


### 13.1 Unanimous-Lock Council Counter-Tests, Secret-Ballot Flip, and Rule-Drift Checkpoint (DT-DISC-Q02, P2, Cluster D Slice)


- Council Resolution State Machine (12 Angry Men structural precedent, zero runtime LLM):
  - Applies to Act 2+ unanimous-lock council/academy disputation beats inside Branch S-01 (Bridge-Keeper's Ledger).
  - Canonical Flag_Ledger enum council_resolution_state in {OPEN, SECRET_BALLOT_FLIP, UNANIMOUS_PASS, HUNG_DEFERRED} (default OPEN, Loop_Reset_Partition: resets_on_loop).
  - Single Physical Counter-Test Rule: Presenting 1 verified physical evidence_ref contradicting a council objection flips at most 1 undecided seat per round deterministically (zero persuasive prose generation, zero charm dice).
  - Secret-Ballot Flip: When objection margin narrows to 1 holdout or quorum stalls with >= 1 unresolved physical counter-test, calling a secret_ballot_flip shifts anonymous votes to reflect private evidence alignment without forcing public loss of face (face_prestige delta capped at 0).
  - HUNG_DEFERRED Early-Stop: After N = 3 consecutive unchanged voting rounds, the council deterministically enters HUNG_DEFERRED rather than looping infinitely. Defers decree by 2 macro_world_tick (12.0 hr) and preserves alternate Branch S-02/S-03 progression paths (zero softlock).
- Optional Border/Supply Rule-Drift Checkpoint Beat (Papers, Please structural precedent, SOURCE-VERIFY-AUDIT-17 verified Tier 2/3):
  - Optional Act 2+ beat inside REGION_GUILD_CITY / REGION_CONTESTED_MARCH (S-01 / S-03) coupling incremental rule drift (new seal/pass/embargo clauses added per macro_world_tick) to throughput quota and household upkeep pressure.
  - Reference Upkeep Baseline (Papers, Please verified proportions mapped to [Owner Determination] credit-unit analogues): 5 units per cleared entrant/cargo; daily upkeep 20 -> 25 rent, 5 food/member, 10 heat, 5 medicine/sick member. Missing upkeep increments regional_hope (-5) or grief_debt (+4) deterministically rather than ending the run abruptly.


### 13.2 Parameterized Non-LLM Localization Schema, Side-Quest Expiry Ripples, and Save-Migration UX (DT-AST-LOC-01, P2, Cluster D Slice)


- Parameterized Non-LLM Localization String-Table Schema (Rule G-SCHEMA-SSOT-01 anchor: schemas/localization_strings.schema.json):
  - Required fields per entry: string_id (unique key, e.g., LOC-S01-COUNCIL-001), locale_key (BCP-47 tag, default en-US), template_tokens (ordered typed placeholder map such as {actor_name}, {zone_id}, {wh_remaining}, zero free-form LLM synthesis), max_chars (hard UI layout budget), tone_register (enum: ROBOT_TELEMETRY, FOLK_PROVERB, GUILD_FORMAL, ACADEMY_TECHNICAL), fallback_token (explicit non-empty default string if a parameter is unset).
- Side-Quest Expiry Ripple Table (aligned to Section 12.3 finite-window commitments):
  - Missed S-01 council/truce window (2 to 4 macro_world_tick): council_resolution_state -> HUNG_DEFERRED; faction trust -5; events.jsonl logged; main Act 3 spine stays open.
  - Missed S-02 silent salvage intercept window: Zone 6M black-market probe raises regional hazard index (+10); S-02 stealth urgency elevated; main Act 3 spine stays open.
  - Missed S-03 winter relief convoy window: grief_debt +8; regional_hope -6; alternate local rationing fallback activates; main Act 3 spine stays open.
- Save-Migration UX & Accessibility Baseline:
  - Versioned schema_version mismatch on load (synced to Lane B v7 Sec 11.2) presents a deterministic read-only migration prompt (migrate copy vs. abort load; never silently deletes or overwrites older saves).
  - Pre-code narrative accessibility mirrors Lane B v7 Sec 11.3: zero color-only state cues (all epistemic/status tags carry text labels and distinct shapes), pause_on_read = true on all journal/ledger entries, and scalable typography floor (100% to 150%).


## 14. Post-Crisis Relief, Relay Autonomy, and Return-Leg Contract Beats (Cluster D v9, implemented-unverified)


### 14.1 Schema Anchor (G-SCHEMA-SSOT-01)
All Cluster D contract fields referenced in Sections 14.2 through 14.4 anchor to canonical SSOT schema `schemas/relief_contracts.schema.json` (pre-code specification anchor; runtime implementation deferred until repo cutover).


### 14.2 DT-DISC-H02 (Cluster D Slice): Post-Crisis Buffer-Stock Continuation Targets
- Precedent Audit Reference: Audit 8 Card H3 (Berlin Airlift). Per SOURCE-VERIFY-AUDIT-8, Audit 8 claims C1 through C6 are supported.
- Narrative Beat & Failure Mode: Lifting a blockade or clearing an immediate winter shortage at Zone 6M or winter hamlet relief nodes does not trigger an instant stand-down. Without post-crisis buffer-stock continuation targets, premature demobilization exposes the settlement to second-wave collapse from a single follow-on storm or delayed convoy.
- Node & Flag Contract:
  - Flag: `buffer_stock_state` (enum: `crisis`, `minimum_floor`, `buffered`, `stand_down_safe`; default `crisis`; `Loop_Reset_Partition`: `resets_on_loop`).
  - Phase Transition: Relief nodes advance from `crisis` to `minimum_floor` on first delivery, require sustained reserve target fill to enter `buffered`, and unlock full carrier reallocation (`stand_down_safe`) only after the post-crisis buffer hold completes. Skipping directly from `crisis` to carrier stand-down sets a downstream fragility risk branch in Act 2/3 settlement stability checks.
  - Status: implemented-unverified (pending :50 independent verification; cross-lane C and M slices remain open for Systems).


### 14.3 DT-DISC-J01 (Cluster D Slice): Multi-Leg Relay Weather Gate and Credit/Exposure Split
- Precedent Audit Reference: Audit 10 Cards J1 and J2 (1925 Serum Run to Nome). Source-audit caveat per SOURCE-VERIFY-AUDIT-10: do not cite "91-mile outbound" or "11 a.m. thaw" as historical fact. Primary Wikipedia reference records that Leonhard Seppala ran 170 miles east outbound and returned 91 miles, the serum thawed by noon, and the final Balto leg is cited as 53 or 55 miles.
- Narrative Beat & Mechanics: On multi-leg settlement relief relays (e.g., fragile biologic or medicine canisters across winter corridors), players face an explicit `relay_hold_vs_push` weather gate when comms degrade:
  - Flag: `relay_hold_vs_push` (enum: `hold_at_depot`, `push_autonomous`, `aborted_storm`; default `hold_at_depot`; `Loop_Reset_Partition`: `resets_on_loop`).
  - Comms-Loss Autonomy: When courier radio/signal drops mid-corridor, the relay lead executes pre-agreed standing orders (hold at depot for temperature stabilization vs autonomous push to beat spoilage window), logging deterministic ledger outcomes without runtime LLM improvisation.
  - Exposure vs Public Credit Split: Multi-leg logs track `exposure_share` (frostbite, animal/vehicle wear, and corridor hazard absorbed by intermediate legs) separately from `public_credit` (visibility awarded to the final arriving runner/courier). Dialogue and post-run debriefs surface friction when intermediate leg crews absorb high exposure share while receiving minimal public credit.
  - Status: implemented-unverified (pending :50 independent verification; cross-lane C and G slices remain open for Systems).


### 14.4 DT-DISC-J03 (Cluster D Slice): Hazardous Relief Liability Clauses and Return-Leg Vigilance
- Precedent Audit Reference: Audit 10 Cards J4 and J6 (*The Wages of Fear*). Source-audit caveat per DT-VER-A10-03: the "no relatives" liability-filter clause is unsupported by primary/opened film summaries; do not cite it as historical or film fact.
- Narrative Beat & Contract Fields:
  - Hazardous haul contracts expose two explicit terms before departure: `rescue_guarantee` (boolean/tier specifying whether extraction support is funded if a rig stalls) and `dependency_tier` (tagged strictly as `[Owner Determination]` design choice, representing optional household/faction obligation exposure recorded on the contract ledger).
  - Return-Leg Vigilance Drop: After successful delivery of volatile cargo, player and crew narrative beats model an unguarded post-delivery vigilance drop on the empty return leg (fatigue and euphoria after the primary hazard clears).
  - Flag: `rest_before_return` (boolean: `true`, `false`; default `false`; `Loop_Reset_Partition`: `resets_on_loop`). Selecting `rest_before_return = true` consumes convoy turnaround time (tightening downstream schedule margin) but prevents the return-leg complacency hazard check; selecting `false` saves turnaround hours while enabling the return-leg fatigue incident branch.
  - Status: implemented-unverified (pending :50 independent verification; cross-lane C slice remains open for Systems).


### 14.5 Cluster D v9 Verification Note
- No Act 1 sapient violations introduced; all relief, relay, and hazardous haul beats bind to Act 2/3 settlement, Zone 6M, and corridor nodes.
- All three register rows (`DT-DISC-H02`, `DT-DISC-J01`, `DT-DISC-J03`) are marked `implemented-unverified` in Cluster D only; closure requires `:50` independent Narrative Verifier sign-off plus remaining Systems cluster slices.


## 15. Maintenance-Unit Viability, Debris Externality Beats, and Non-Conscious Signal Mismatch (Cluster D v10, implemented-unverified)


### 15.1 Schema Anchor (G-SCHEMA-SSOT-01)
All Cluster D narrative state fields introduced in Sections 15.2 and 15.3 anchor to canonical SSOT schemas schemas/corridor_maintenance.schema.json and schemas/signal_epistemics.schema.json (pre-code specification anchors; runtime implementation deferred until repo cutover).


### 15.2 DT-SRX20-02 (Cluster D Slice): Cascading Debris-Externality Thresholds and Maintenance-Unit Viability Clocks
- Source Basis: Planetes (Sunrise 2003 to 2004, T4 to T6; Audit 20 secondary/wiki source tier; numeric thresholds tagged [Owner Determination]).
- Narrative Integration (Branches S-01 and S-03, Act 2+ only; Act 1 remains strictly zero-sapient with only unmanned static debris piles in Zones 1 to 4):
  - Debris Externality Escalation: Unrecovered transit debris raises corridor debris_density_idx toward critical thresholds. Flag corridor_debris_tier (enum: CLEAR, ELEVATED, CRITICAL_LOCK; default CLEAR; Loop_Reset_Partition: resets_on_loop). Crossing >= 75% into CRITICAL_LOCK triggers a deterministic pass-closure event, doubling overland detour cost and forcing emergency rationing at frontier settlements.
  - Low-Status Maintenance-Unit Viability Clock: A neglected salvage/clearance unit operates under a deterministic budget review clock (audit_deadline_ticks = 4 macro_world_tick = 24.0 hr intervals). Flag maint_unit_status (enum: FUNDED, AUDIT_PROBATION, DEFUNDED_SHUTDOWN; default FUNDED; Loop_Reset_Partition: resets_on_loop). Missing the flagged priority clearance target transitions FUNDED -> AUDIT_PROBATION -> DEFUNDED_SHUTDOWN, precipitating downstream corridor lock-in costs larger than the avoided upkeep budget.
  - Actuarial and Contract-Tier Labor Friction: Fieldwork beats distinguish insured salaried crew (carrying pre-authored annual disclosure/will tags) from uncontracted temp labor absorbing uninsured near-miss spikes. An uninsured near-miss casualty increments grief_debt (+3) and regional unrest without triggering automatic institutional payout.
- Status: implemented-unverified (pending :50 independent Narrative Verifier audit; Clusters C1 and E slices remain open).


### 15.3 DT-SRX21-02 (Cluster D Slice): Non-Conscious Fluent-Signal Mismatch, Communication-as-Compute Cost, and Sensory Blind-Spot Glitches
- Source Basis: Blindsight (Peter Watts 2006, U4 to U6) and Oxygen Not Included (Klei Entertainment 2019, U7 to U9 flagged as inspiration-tier pending :40 verification). Strictly non-LLM; Act 1 strictly zero-sapient (only indirect pre-contact beacon echoes).
- Fluent-Signal Mismatch (Anti-Naive-Trust Gate):
  - Flag signal_intent_mismatch (enum: ALIGNED, SYNTAX_ONLY_ECHO, DISCREPANT_NO_REFERENT; default ALIGNED; Loop_Reset_Partition: resets_on_loop).
  - Narrative Rule: Pre-authored automated relays, corrupted predecessor beacons, or foreign protocol exchanges can output syntactically fluent tokens without verified shared referents. Players who treat fluent output as automatic empathy/trust without running an empirical evidence_ref check risk advancing a false-cooperation branch in S-02 or S-04 (tied to Section 10.1 epistemic matrix; zero omniscient truth badges).
- Communication-as-Compute-Cost Penalty:
  - Sustained decoding of non-native high-density signal bursts during an active hazard beat enforces a deterministic compute overhead (throttling background sensor sweeps or deferring 1 reaction slot and nudging overdrive_stress_pct upward), coupling Act 2+ dialogue/contact choices directly to hardware limits (cross-ref Lane A/B).
- Hyper-Optimized Sensory Blind-Spot Glitches:
  - Automated perimeter wardens and precursor monitoring rings optimized for continuous high-rate anomalies exhibit deterministic blind-spot windows against slow, low-energy, or discontinuous inputs (saccade-gap bypass), giving Branch S-02 and Zone 7A players a knowledge-gated non-lethal stealth option instead of raw DPS.
- Status: implemented-unverified (pending :50 independent Narrative Verifier audit; Clusters B, C2, and E slices remain open).


### 15.4 Cluster D v10 Verification Note
- Zero Act 1 sapient violations introduced; zero runtime LLM; zero visuals/audio (Rule G-SCOPE-01).
- Both register rows (DT-SRX20-02, DT-SRX21-02) are marked strictly implemented-unverified in Cluster D only; closure requires independent :50 Narrative Verifier sign-off plus remaining cross-cluster slices.


## 16. Two-Step Core Interlocks, Red-Herring Hazard Diagnostics, and Node-Graph Lock Ratio Audit (Cluster D v11, implemented-unverified)


### 16.1 Schema Anchor (G-SCHEMA-SSOT-01)
All Cluster D narrative state fields introduced in Section 16 anchor to canonical SSOT schemas schemas/core_interlocks.schema.json and schemas/progression_locks_and_deduction.schema.json (pre-code specification anchors; runtime implementation deferred until repo cutover).


### 16.2 DT-DISC-N05 (P2, Cluster D Slice): Two-Step Reversible-to-Irreversible Core Interlock and Inert-Trigger Red Herring Diagnostic
Status: implemented-unverified (pending :50 independent Narrative Verifier audit; cross-lane I and M slices remain open for Cluster E and A).
Source Basis: Outer Wilds (Mobius Digital 2019, SEED-GAP-AUDIT-14 Seed 3, N-series mechanisms). Strictly non-LLM, pre-code, zero visuals/audio (Rule G-SCOPE-01), Act 1 zero-sapient.


#### A. Two-Step Reversible-to-Irreversible Core Interlock
Every irreversible late-game or predecessor-core extraction (Zone 3 predecessor memory wafer pull, Zone 6M Kilopower core extraction, Zone 7B damper migration) enforces a deterministic two-step state transition:
- Flag: core_interlock_state (enum: ARMED_REVERSIBLE, ABORTED_SAFE, COMMITTED_IRREVERSIBLE; default ARMED_REVERSIBLE; Loop_Reset_Partition: resets_on_loop except campaign final commit).
- Step 1 (Reversible Prep / Inspection): Player opens containment housing, verifies thermal/flux readings, and stages the core extraction or scrub. Exiting housing during Step 1 transitions cleanly to ABORTED_SAFE with zero permanent loss and zero softlock.
- Step 2 (Irreversible Commit): Explicit second confirmation after warning readout displaying exact permanent cost (e.g., spare_bodies_alive -= 1, lost predecessor archive logs, or sealed Zone 4 pass) transitions ARMED_REVERSIBLE -> COMMITTED_IRREVERSIBLE.


#### B. Inspectable Inert-Trigger Red Herring Diagnostic
To separate natural systemic hazards from assumed active sabotage without omniscient truth badges:
- Flag: hazard_attribution_verdict (enum: UNINSPECTED, NATURAL_SYSTEMIC, PREDECESSOR_FAULT, SABOTAGE_CONFIRMED; default UNINSPECTED; Loop_Reset_Partition: persists_across_loop).
- Rule: Every major containment scare (e.g., Zone 2/3 scorched relay trench, Zone 6M cracked coolant collar, Zone 7A dropped orbital relay housing) includes an inspectable inert trigger (corroded shear pin, cyclic thermal fatigue crack, or stuck pressure-relief reed) that allows deterministic forensic classification via evidence_ref scan.
- Act 1 Constraint: All Act 1 diagnoses resolve strictly to NATURAL_SYSTEMIC or PREDECESSOR_FAULT (zero live sapient saboteurs in Act 1).


### 16.3 DT-PROG-07 (P2, Cluster D Sibling Slice): Node-Graph Lock Ratio Audit, Sequence-Break Reactions, and Anti-Lawnmowering UX
Status: implemented-unverified (Cluster D sibling slice queued for :50; Cluster B slice already moved row DT-PROG-07 to implemented-unverified in Snapshot 50 / LANE-B v8.3 Sec 14.11; zero row-level double-count).
Attribution Precision Note (DT-VER-A8-01): Deduction batch-verification design draws inspiration from Lucas Pope TIGSource Devlog #30 (Obra Dinn), specifically noting that the 3rd-item brute-force exploit was raised by commenter mtarini (Reply #740, Aug 21, 2017) rather than Lucas Pope himself, and tobru (Reply #741) noted passive OVS vs SVO wording.


#### A. Node-ID Lock Ratio Cross-Map (24 Primary Engine Gates, Synced to LANE-B v8.3 Sec 14.11)


lock_category
	gate_count
	share_pct
	representative_node_ids
	KNOWLEDGE
	6
	25.0%
	N-A1-02, N-A1-04, N-A1-08, N-FC-08, N-S2-02, N-S4-02
	TOOL
	10
	41.7%
	N-A1-05, N-A1-06, N-A1-07, N-MR-04, N-SB-02, N-FC-04, N-FC-05, N-FC-12, N-S1-02, N-S3-02
	STAT_HAZARD
	8
	33.3%
	N-A1-01, N-A1-03, N-RR-02, N-FC-22, N-FC-24, N-FC-25, Zone 6M High Ridge, Zone 7B Caldera Core
	

Inline check: 6 + 10 + 8 = 24; 25.0% + 41.7% + 33.3% = 100.0%.


#### B. Narrative Sequence-Break Tolerance Responses (Non-LLM)
- CELEBRATE: Alternate valid discovery or early knowledge deduction logs seq_break_celebrated and unlocks a concise archival variant fragment acknowledging unconventional routing (zero penalty).
- REDIRECT: Skipped prerequisite triggers a deterministic fallback briefing or secondary physical inspection cue (no softlock, no scolding prose).
- HARD_BLOCK: Violates Act 1 zero-sapient guard (INV-FLAG-01), airlock/thermal physics, or irreversible Ending precedence (INV-FLAG-05); returns explicit pre-code status readout (ERR_GATE_INVARIANT_VIOLATION).


#### C. Anti-Lawnmowering Deduction UX Rules
- Batch submission floor: min_deduction_batch = 3 unresolved forensic entries (singleton exception strictly when remaining unsolved entries <= 2).
- Zero sample loss (preserve_input_samples = true) and escalating cooldown (6,000 to 180,000 ticks) synced to LANE-B v8.3 Sec 14.11.


### 16.4 Cluster D v11 Verification Note
- Zero Act 1 sapient violations introduced; zero runtime LLM; zero visuals/audio (Rule G-SCOPE-01); zero hardcoded stop dates (DORMANT-THREAD-DEADLINE sole authority).
- Both DT-DISC-N05 and the Cluster D sibling slice of DT-PROG-07 are marked strictly implemented-unverified pending independent :50 Narrative Verifier sign-off.
- Tooling note: execute_bash is blocked by VM policy (POLICY_DECISION_DENY); all arithmetic verified analytically inline with zero temporary VM files created.


## Section 17 (v12): DT-VER-A14-02 Primary-Source Citation Precision (Outer Wilds Seed 3) & Hygiene Notes


Status: implemented-unverified (awaiting :50 independent Narrative Verifier). Owned Cluster D scope: Lane K and Storyline Node Graph Sheet only. Zero runtime LLM, zero visuals/audio (G-SCOPE-01), Act 1 zero-sapient, pre-code only.


### 17.1 DT-VER-A14-02 Resolution: Outer Wilds Zero-Upgrade / Knowledge-Gated Progression Citation


Prior issue (`SOURCE-VERIFY-AUDIT-14-2026-12-25.md` C7, unsupported): The Audit 14 Seed 3 claim regarding Outer Wilds lacking inventory power upgrades was previously tied to a Steam Community Ship Log Completion Guide (`3500382207`) that did not explicitly confirm that mechanic.


Verified Tier 1 Primary Developer Source Replacement:
- Interview: Kris Graft, Live, die, repeat: How Outer Wilds piques curiosity in an ambivalent solar system, *Game Developer*, June 17, 2019 (interviewing Mobius Digital designers Alex Beachum and Loan Verneau).
- Paraphrased key finding (removal of upgrades and collectibles): Beachum explained that the design deliberately stripped out collectibles, upgrades, and explicit tangible progress markers so that curiosity and piecing together the mystery remained the sole motivation for exploration.
- Paraphrased key finding (knowledge-only loop continuity): Because the 22-minute loop only lets the player retain memories, knowledge itself serves as the only persistent progression currency across cycles.
- Paraphrased key finding (familiarity-first curiosity): Beachum noted that early playtests showed players did not react curiously to a space anomaly arriving in the starting village before they had learned the baseline layout, demonstrating that baseline familiarity must precede environmental disruption.


### 17.2 Dormant Thread Design Adaptation & Node Graph Anchor (N-A1-04, N-A1-08)


- Scope boundary (do not over-claim): Outer Wilds resets physical state each 22-minute loop with zero upgrades or collectibles. Dormant Thread is NOT a time-loop game and retains persistent physical tools, materials, and rune wear/constraints per Lanes A, B, C, and D. The borrowed design principle applies strictly to knowledge-gated discovery progression in Act 1: progression locks are resolved by player observation, site familiarity, and decoded rune or hazard evidence rather than arbitrary inventory power-up gates.
- `N-A1-04` (familiarity-first baseline): Establishes baseline environmental readability in the zero-sapient opening ruins before anomalous hazards escalate at `N-A1-06` and `N-A1-07`, directly applying the familiarity-first curiosity rule from the Game Developer interview.
- `N-A1-08` (knowledge-gated exit / transition): Gating relies on player-observed evidence (`hazard_attribution_verdict` and `core_interlock_state` from `N-A1-06`/`N-A1-07` in Lane K v11), keeping discovery intrinsic without fabricated RPG power-up tiers.


### 17.3 Non-Double-Counted Sibling Notes (DT-DISC-E03, DT-REQ-09)


- `DT-DISC-E03` sibling note (no register status change; Cluster E slices remain closed-verified in Verify #13): Verified that Lane K Act 1 narrative references to `N-A1-04`, `N-A1-06`, and `N-A1-07` remain strictly non-teleological (zero authorial foreshadowing of later human or sapient contact or ending branches).
- `DT-REQ-09` format hygiene note (no register status change): Per the active hourly pipeline instruction (edit in-place and never upload duplicate `.md` files), `LANE-K-NARRATIVE-BRANCHES-ENDINGS.md` continues to be updated in-place as a living Google Doc rather than re-uploaded as a raw `text/markdown` file.


## Section 18 (v13): Fail-Forward Provisional Translation Ledger, Non-Escalation Quarantine Exit, and Audit 23 Hold Notice (DT-SRX24-02, DT-SRX23-02)


Status: implemented-unverified (awaiting :50 independent Narrative Verifier). Owned Cluster D scope: Lane K and Storyline Node Graph Sheet only. Zero runtime LLM, zero visuals/audio (Rule G-SCOPE-01), Act 1 strictly zero-sapient, pre-code specification only, zero hardcoded stop dates (DORMANT-THREAD-DEADLINE sole authority).


Schema SSOT Anchor (Rule G-SCHEMA-SSOT-01): schemas/provisional_lexicon_and_quarantine.schema.json (pre-code specification anchor; runtime extraction deferred until repo cutover).


### 18.1 DT-SRX24-02 (P2, Cluster D Slice): Fail-Forward Provisional Translation Ledger (Cards X7, X8)


Source Basis: Heaven's Vault (inkle, 2019), verified at secondary/academic tier in SEED-GAP-AUDIT-24-STRUCTURAL-EXTRACTION.md via Game Developer (2019) and Dom Ford PhD Thesis (ITU).


- Canonical Flag_Ledger Enum: lexicon_entry_state in {UNKNOWN, PROVISIONAL, CONFIRMED} (default UNKNOWN; Loop_Reset_Partition: persists_across_loop).
- No-Fail-State Translation Rule: Ambiguous inscriptions, precursor beacon headers, and Act 2+ glyph shards never impose a binary puzzle lock. The player assigns a tentative enum-mapped hypothesis (PROVISIONAL) which propagates deterministically into narrative logs, epistemic claim tuples (Section 10.1), and downstream Act 2+ branch reactions without stopping forward progress or invoking any runtime LLM.
- Multi-Context Auto-Confirmation Threshold: A provisional meaning transitions PROVISIONAL -> CONFIRMED strictly when validated across at least 2 independent inscription or physical-trace contexts in distinct ruin/site nodes (for example, matching a Zone 2 hearth/jar token on N-A1-04 against a Zone 3 conduit casing header on N-A1-06). Once CONFIRMED, matching tokens auto-populate cleanly without repeating prior inspection steps.
- Scope Boundary: Does not replace Chants of Sennaar batch confirmation (DT-DISC-F03) or Signal-Intent Mismatch penalties (DT-SRX21-02); adds fail-forward continuity across partial discoveries and pairs cleanly with N-A1-08 knowledge-gated transitions.


### 18.2 DT-SRX24-02 (P2, Cluster D Slice): Non-Escalation Retreat and Quarantine Disengagement Path (Cards X4, X5, X6)


Source Basis: Stanislaw Lem, The Invincible (1964), tagged strictly inspiration-tier in SEED-GAP-AUDIT-24 pending :40 source verification (no numerical or historical factual claims cited from tertiary summaries).


- Canonical Flag_Ledger Enum: quarantine_exit_state in {UNMARKED, RETREAT_ADVISED, QUARANTINE_MARKED, ESCALATED_FORCED} (default UNMARKED; Loop_Reset_Partition: persists_across_loop).
- Act 1 Zero-Sapient Defense Rule: High-signature powered sweeps inside designated dead-zone hazard pockets (Zone 3 outer trench, Zone 4 sulfur pocket, Zone 6M perimeter) trigger blind non-sentient electromagnetic interference or blanking (no sapient enemy AI, no dialogue, no combat villain).
- Valid Non-Escalation Completion: Solo low-signature withdrawal followed by marking the exclusion boundary (QUARANTINE_MARKED) resolves the hazard beat as a valid, intended completion state rather than a failure or skipped quest. It routes naturally into Branch S-02 (The Silent Surveyor) and logs a calm archival entry in forensic_ledger_complete.
- Escalation Cost & Anti-Softlock: Forcing heavy powered equipment into a RETREAT_ADVISED pocket shifts quarantine_exit_state to ESCALATED_FORCED, causing proportional local blanking and thermal drain without blocking retreat back to Zone 0 / Dock recovery.


### 18.3 Hold Notice: DT-SRX23-02 (P2, Cluster D) Blocked on DT-SV40-01


Status: HOLD (row remains open; zero speculative implementation performed).


Authority: SOURCE-VERIFICATION-PASS-56.md verified that SEED-GAP-AUDIT-23-STRUCTURAL-EXTRACTION.md (retired-drive-doc) is truncated at 2,830 bytes mid-Section 2. Downstream Cluster D implementation of DT-SRX23-02 awaits restoration of Audit 23 under open P1 DT-SV40-01. Zero truncated Audit 23 claims are cited as verified precedent.


### 18.4 Cluster D v13 Hygiene & Verification Note


- Zero Act 1 sapient violations introduced; zero runtime LLM; zero visuals/audio (Rule G-SCOPE-01); zero hardcoded stop dates.
- DT-SRX24-02 (Cluster D slice) is marked strictly implemented-unverified pending independent :50 Narrative Verifier audit. DT-SRX23-02 remains open on HOLD.
- Paired Node Graph Sheet updates: added lexicon_entry_state and quarantine_exit_state to Flag_Ledger (52 -> 54 flags), wired onto N-A1-04, N-A1-06, and N-A1-08, and sanitized stray vertical pipe characters in Iteration_Note.


## Section 19: Snapshot 80 Cluster D Narrative Wiring (DT-FC-POSTURE-01, DT-ENV-Z1VILLAGE-01, DT-SRX23-02)


### 19.1 DT-FC-POSTURE-01 (Cluster D Slice, Status: implemented-unverified)
Schema reference: dormant_thread.fc_posture.v1 (fixed-point mWh and bps, zero floating-point drift). Grounded in RESEARCH-FIRST-CONTACT-POSTURE-TRADEOFFS-D3-2026-12-25.md.


Act 1 Boundary Lock (VC-FC-POST-01):
While act_2_boundary_crossed == false, only RETURN_MAIN_BASE is reachable. comm_stage == 0, fc_catalyst_type == unset, and sapient leakage == 0.


Posture Flag Contract (Flag_Ledger: fc_posture_mode):
- Enum values: RETURN_MAIN_BASE (default), STAGE_NEARBY_FOB, EMBED_TOWN_GATE.
- Loop reset partition: resets_on_loop.
- Writers: N-A1-08 (initial crossing lock to RETURN_MAIN_BASE; Act 2+ staging/embedding transitions occur post-crossing).
- Readers: N-FC-04, N-FC-08, N-S1-02, N-S2-02, N-S3-02 (branch-entry posture checks and transit energy gating).


3 Postures x 5 Derived contact_status Enums:
- Postures: RETURN_MAIN_BASE, STAGE_NEARBY_FOB, EMBED_TOWN_GATE.
- Derived contact_status enums: CLEAN_CAUTIOUS, MISUNDERSTOOD_HOSTILE, PARTIAL_REVEAL, INJURED_DEBT, EXPOSED_HIGH_RUMOR.


Branching and Transit Energy Hooks (Fixed-Point Narrative Gates):
- RETURN_MAIN_BASE: Zone 2 to Zone 0 climb requires 180.9 Wh (106.7 + 74.2 Wh), taking 0.50 to 1.00 day (2 to 4 macro_world_tick).
- STAGE_NEARBY_FOB: 18 to 40 Wh transit overhead, 180 W tap, 280 to 400 Wh buffer.
- EMBED_TOWN_GATE: 0 to 15 Wh transit overhead, 0.00 day transit lag.


Anti-Softlock Recovery Contract (VC-FC-POST-02 to VC-FC-POST-04):
- If player energy drops below 74.49 Wh (74,490 mWh) corridor abort floor [historical corridor abort floor; distinct from canonical Zone 7B entry reserve floor 120.0 Wh, PowerThermalSpec.zone_7b_entry_floor_wh in dormant_thread_ssot.py] / 60.0 Wh (60,000 mWh) emergency berth trigger while at EMBED_TOWN_GATE under MISUNDERSTOOD_HOSTILE or QUARANTINE_MARKED with spare_bodies_alive == 1, anti_softlock_berth_active == true activates, preserving at least one playable route to S-01 through S-04 within 56 macro_world_tick (14 days).
- 30-day offline drift caps: +/- 25.0% stockpile, +/- 0.15 trust, <= 5.0% attrition.
- Knowledge-tier leak rates per day: T0 +0.01 < T1 +0.05 < T2 +0.15 < T3 +0.40 (T3 never passive).
- Seed-Bank Origin Slate (0.25 kg) drop hold: 12 days without ISO-VALVE-MAN-01, 4 days with ISO-VALVE-MAN-01.


Pre-code scope note: Zero runtime LLM; deterministic state transitions only; visuals and audio out of scope (G-SCOPE-01). Status stays implemented-unverified pending :50 Independent Narrative Verifier.


### 19.2 DT-ENV-Z1VILLAGE-01 (Cluster D Slice, Status: implemented-unverified)
Grounded in LANE-I-V8-ADDENDUM-DT-DISC-N03-O01-O02.md (v8.2, Section 17).


Zone 1 Village Archetype Flag Contract (Flag_Ledger: z1_village_archetype):
- Enum values: UNSET_ACT1 (default), ORDERED_WITHDRAWAL, T1_SCAVENGER_TAKEOVER, T2_TOOL_AMBUSH_DEN, ENVIRONMENTAL_FLOOD_FAILURE.
- Loop reset partition: persists_across_loop (world-seed locked per save).
- Writers: N-A1-03 (initial Zone 1 settlement trace inspection locks the single deterministic archetype).
- Readers: N-A1-04 (hamlet ruin contrast readback) and N-S2-02 (Act 2+ oral-history callback cross-reference).


4 Deterministic World-Seed Archetypes (Strictly Zero Live Sapients in Act 1):
1. ORDERED_WITHDRAWAL: packed hearths, latched doors, stripped portable tools, intact cistern seals. Act 2+ elders confirm the relocation date.
2. T1_SCAVENGER_TAKEOVER: gnawed timber, displaced grain jars, colony middens. Act 2+ scouts confirm the former storage pit.
3. T2_TOOL_AMBUSH_DEN: barricaded alleys, crude draglines, propped stone deadfalls, shattered carts. Act 2+ caravan survivors verify ambush corridor warning signs.
4. ENVIRONMENTAL_FLOOD_FAILURE: silted foundations, burst sluice gates, water-line mineral rings, rusted frames. Act 2+ chroniclers link the downstream silt event.


Continuity Invariant:
Exactly one archetype is selected per Zone 1 village instance. Act 2+ oral-history callbacks strictly confirm Act 1 physical traces and never contradict them. Zero live sapients appear in Act 1. Status stays implemented-unverified pending :50 Independent Narrative Verifier.


### 19.3 DT-SRX23-02 Hold Pointer and Hygiene
DT-SRX23-02 (P2) remains open (HOLD) pending DT-SV40-01 restoration of truncated Audit 23. No speculative edits were made to DT-SRX23-02 in Snapshot 80. All new additions conform to zero runtime LLM, pre-code specification only, G-SCOPE-01 visuals/audio exclusion, Act 1 zero-sapient rule, and zero hardcoded deadline dates (DORMANT-THREAD-DEADLINE remains sole authoritative deadline source).


## Section 20: Snapshot 86 Cluster D Narrative Wiring (DT-END-ONBOARD-01, DT-DISC-I02, DT-SRX23-02 Hold)


### 20.1 DT-END-ONBOARD-01 (Cluster D Slice, P1, depth=3, Status: implemented-unverified)


Schema references: `dt_ai_memory_partition_v1`, `dt_ai_cutover_event_v1`, `companion_model_shard_v1` (G-SCHEMA-SSOT-01 pre-code anchors). Grounded in RESEARCH-ONBOARD-POD-AI-AND-FINAL-ZONE-D3-2026-12-25.md (Sections 6, 7, and 8 Addendum; BotW/TotK parallel verified at `equivalent_media` / `community_verified` tier). Zero runtime LLM, zero visuals/audio (G-SCOPE-01), Act 1 strictly zero-sapient, zero hardcoded stop dates.


Unlocked Onboard-Only Final-Ending Zone (The Blackout Vault / Unrelayed Core):
- Physical Constraint: Enforces `link_tier = NONE` via attenuation and shielding inside the final core. Zero Pod or relay RF, mana, or optical support reaches the interior. Note: Zone 7B 80 W continuous geothermal tap powers pre-entry Pod preparation bursts only, NOT the interior of the blackout zone.
- Entry Gate State Predicate (`Flag_Ledger`: `blackout_vault_unlocked`, bool, default `FALSE`, `Loop_Reset_Partition`: `persists_across_loop`): Evaluates `TRUE` when `act_2_boundary_crossed == true` AND core predecessor clues are decoded (`forensic_ledger_complete >= 0.70`) AND (`kilopower_secured == true` OR `mana_compute_origin != UNSET_ACT1`). Writers: `N-A1-08` (unlock check on Act 2+ crossing/return telemetry) / `N-S2-02` / `N-S4-02`. Readers: `N-S1-02`, `N-S2-02`, `N-S3-02`, `N-S4-02`.


Pre-Entry 64.0 GB Loadout-Lock and Packing Tradeoff:
- Fixed-Point Prime Body Budget: `64,000 MB` nominal usable flash / `65,536 KB` hot ring buffer / `12.5 W` nominal avionics (matches LANE-A S62).
  - Protected (cannot be pruned): `P0 PINNED_SAFETY_FW_KERNEL` (`8,192 MB` flash, `8,192 KB` ring, `4.5 W`) + `P1 ONBOARD_SLM_VLA_BASE` (`16,384 MB` flash, `24,576 KB` ring, `5.0 W`).
  - Player-Configurable Blackout Pack: `P2 ACTIVE_RUNE_AND_TASK_SHARDS` (`16,384 MB` flash, `20,480 KB` ring, `2.0 W`) + `P3 MEMORY_VAULT_LOGS_AND_CLUES` (`23,040 MB` flash, `12,288 KB` ring, `1.0 W`).
- Everything left behind remains safely archived in the `8 TB` Pod NVMe vault, inaccessible until after the blackout run.
- Forced Cutover Shed Order (`dt_ai_cutover_event_v1`): `["P3_UNPINNED", "P3_OLDEST_SCANS", "P2_LOW_PRIORITY_SHARDS", "P3_PLAYER_PINNED"]`.


Companion Sub-Shard Pruning Fork (Recommended Option C: Unified Slot Budget, Owner Determination):
- Act 1/2 personal history logs and individual `companion_model_shard_v1` entries compete inside the same finite `P2 + P3` quota.
- Three independent sub-shards per actor:
  1. `TACTICAL_COUNTER` (`128 to 512 MB` flash, `256 KB` ring buffer): attack tells, evasion vectors, crisis interception cues.
  2. `MEDICAL_CONSTRAINT` (`128 to 384 MB` flash, `192 KB` ring buffer): poison, allergy, thermal intolerance, mana overdraw, curse counters.
  3. `Shared Bond / History Log` (`1,024 to 4,096 MB` flash, `1,024 KB+` ring buffer): shared conversations, callbacks, trust flags, epilogue continuity.
- Deterministic Zero-RNG Survival Model: Missing shards NEVER cause hidden RNG deaths or alter the companion's own autonomous competence on `macro_world_tick`. Only the Prime Body's internal recognition model drops to `GENERIC_ALLY`. Crisis `CRITICAL` or `DEAD` outcomes fire strictly when a known actor-specific hazard triggers AND the matching shard is absent.
- Honest Non-Spoiler `pre_delete_risk_hint`: Before confirming any deletion or blackout offload, telemetry outputs the exact count and class of lost recognition tags (`len(recognition_tags)` exact match) without spoiling future rooms or scripts.


Solo Intact Ending Variant (`blackout_party_mode`, Flag_Ledger enum):
- Flag: `blackout_party_mode` (enum: `UNSET_ACT1`, `PARTY_ROUTE`, `SOLO_INTACT`; default `UNSET_ACT1`; `Loop_Reset_Partition`: `resets_on_loop`).
- `PARTY_ROUTE` (`party_size >= 1`): Spends finite onboard slots on companion sub-shards to protect named allies at the cost of personal/historical logs.
- `SOLO_INTACT` (`party_size == 0`): Zero companion sub-shards packed, allowing all Act 1 and Act 2 logs, predecessor clues, and personal identity records to stay intact inside `link_tier = NONE`. Outside world does NOT pause; it advances deterministically on `macro_world_tick` (`6.0 hr / 2,160,000` ticks):
  - Early Entry (low elapsed `macro_world_tick`): Intact logs align cleanly with synced baseline.
  - Late Entry (high elapsed `macro_world_tick`): Settlements and autonomous cast arcs have moved on while the Prime Body returns completely whole in memory.


Tie-In to Act 3 Endings Precedence Matrix (`E4 > E3 > E2 > E1`, Zero Softlock):
- No-Softlock Guarantee: Victory remains completable using `P0 + P1` alone (empty `P3`, `link_tier = NONE`); heavily pruned `P3` shifts evidentiary accord lines into Degraded-Memory ending variants rather than blocking victory.
- `E1 Harmonized Accord` (S-01): Requires intact verified evidence shards onboard in `P3` and uncorrupted `grounding_score`.
- `E2 Quarantine Beacon` (S-02): Achievable with minimal `P3` clues if `P0/P1` safety integrity holds and quarantine protocols are packed.
- `E3 Open Foundry` (S-03): Interacts with `mana_compute_origin` (`UNSET_ACT1`, `PLAYER_FULL`, `PLAYER_PARTIAL`, `PREDECESSOR_SEEDED`) and packed Rune pipeline shards.
- `E4 Dormant Anchor` (S-04): Highest precedence (`E4 > E3 > E2 > E1`); reachable cleanly by anchor commitment even under degraded memory or `spare_bodies_alive == 0` hardcore state.


Eight Falsifiable Verification Checks (Core 5 + Addendum 3):
1. Zero Runtime LLM API Audit: Static scan and trace confirm zero LLM API calls on 10 ms ticks or dialogue tables.
2. Fixed-Point Budget Closure Test: `64,000 MB` flash, `65,536 KB` ring buffer, `12.5 W` avionics, and `10,240 MB` Pod working set close exactly; over-pack triggers deterministic rejection/shed order.
3. No-Softlock Blackout Traversal Test: Headless run completes blackout zone with `P0 + P1` only (`link_tier = NONE`, empty `P3`).
4. Mana-Quarantine and Firmware Isolation Test: `mana_tainted=true` or 3-bit burst routes to `CORRUPT_QUARANTINED` without mutating `P0`.
5. Endings Precedence Preservation Test: `E4 > E3 > E2 > E1` and `spare_bodies_alive` hold identically in standard finale and blackout vault.
6. Zero-RNG Companion Survival Test: Toggling `TACTICAL_COUNTER` or `MEDICAL_CONSTRAINT` yields 100% deterministic outcome parity with zero RNG variance.
7. Autonomous Actor Parity Test: Purging an actor's 3 sub-shards leaves that actor's own AI tick competence unchanged; only Prime Body drops to `GENERIC_ALLY`.
8. Pre-Delete Risk Hint Completeness Test: Every `companion_model_shard_v1` with non-empty `recognition_tags` emits a `pre_delete_risk_hint` matching `len(recognition_tags)` exactly.


Cross-cluster sibling note: `:15` Lanes A/M (Fork A flash overhead) and `:20` Lane B (Fork B `grounding_score` 350 floor and vector-clock tie-breakers) remain open.


### 20.2 DT-DISC-I02 (Cluster D Slice, P2, Status: implemented-unverified)


Paired with Snapshot 84 Cluster E landings (`LANE-E` v8.4 Sec 23, `LANE-L` v8.4 Sec 24) and grounded in `SOURCE-VERIFY-AUDIT-9` (C1 to C8 supported). Anchored to Section 10.1 Epistemic Claim-Evidence Provenance Matrix (`UNVERIFIED` / `CORROBORATED` / `CONTRADICTED`, zero omniscient truth badges, zero runtime LLM).


Three landmark narrative risk couplings (Act 2+ only; Act 1 strictly zero-sapient; numeric trust deltas tagged `[Owner Determination]`):
- `LM-Z4-CAUSEWAY`: Public legend treats causeway as permanently cursed/impassable vs. archival ledger citing a 90-day fault repair cycle. Corroborating both physical markers before crossing avoids premature detour cost and applies trust shift (`+500 bps` disclosed / `-300 bps` concealed).
- `LM-Z5-TOLL_GATE`: Public legend cites arbitrary noble confiscation vs. archival ledger documenting a `2.0x` arrears surcharge clause tied to missed levee/maintenance assessments. Scanning physical stamp plate resolves `claim_tuple` and avoids unexpected escort seizure (`+500 bps` / `-300 bps`).
- `LM-Z6M-RIDGE`: Public legend attributes ridge sickness to spirits vs. archival ledger documenting LF 100 Hz magnetic induction exposure requiring a mu-metal sleeve liner (`+1.80 kg` mass cost). Dual physical corroboration unlocks informed packing before ridge ascent (`+500 bps` / `-300 bps`).


### 20.3 DT-SRX23-02 Hold Pointer and Hygiene


`DT-SRX23-02` (P2) remains open (HOLD) pending `DT-SV40-01` restoration of truncated Audit 23. Zero speculative edits made to `DT-SRX23-02` in Snapshot 86. All Snapshot 86 additions comply with zero runtime LLM, pre-code specification only, G-SCOPE-01 visuals/audio exclusion, Act 1 zero-sapient boundary, and zero hardcoded stop dates (`DORMANT-THREAD-DEADLINE` remains sole authoritative deadline source).


## Section 21: Snapshot 99 Cluster D Narrative Wiring (DT-ACT2-ARRIVAL-01, DT-ACT2-GUILD-01, DT-SRX23-02 Hold)


### 21.1 DT-ACT2-ARRIVAL-01 (Cluster D Slice, P1, depth=3, Status: implemented-unverified)
Grounded in RESEARCH-ACT2-TOWN-ARRIVAL-GUILDS-RAIDS-D3-2026-12-25.md. Schema anchors (G-SCHEMA-SSOT-01): guild_expedition_window_v1, settlement_variance_profile_v1, settlement_catalog_entry_v1. Zero runtime LLM, zero visuals/audio (G-SCOPE-01), Act 1 strictly zero-sapient (ERR_ACT1_SAPIENT_LOCKED while act_2_boundary_crossed == false), zero hardcoded stop dates.


- Canonical Clock & Non-Freeze Rule: Bound to INIT_SEED + region_id on macro_world_tick (6.0 hr = 2,160,000 base ticks at 10 ms/tick) and faction_sim_tick (12.0 hr = 4,320,000 base ticks). PAUSE_MENU advances both ticks by strictly 0. Flagship expedition schedules advance RECRUITING -> STAGING -> DEPARTED -> (RESOLVING_AT_FRONTIER / WIPED_SCATTERED / RETREATED_DEPLETED) unconditionally on t_depart_macro.
- Three Arrival Windows (Autonomous Fork A: canonical offset t_depart_macro - 24 = 6.0 days, overridable per settlement archetype):
  - EARLY_ARRIVAL: act2_arrival_tick < (t_depart_macro - 24). Full flagship recruiting, rank trials, and mega-quest staging open.
  - MID_WINDOW_ARRIVAL: (t_depart_macro - 24) <= act2_arrival_tick < t_depart_macro. Flagship roster filled; mid-tier squads and independent party climbing open.
  - LATE_ARRIVAL: act2_arrival_tick >= t_depart_macro. Zero-softlock 3-way fallback: (a) aftermath/rescue pursuit, (b) scrappy late-entry party, or (c) direct solo approach setting blackout_party_mode = SOLO_INTACT.
- Window Non-Commitment, Explicit Opt-Out & Natural Expiry (Flag_Ledger: player_window_disposition, enum: UNSEEN, DECLINED, IGNORED, EXPIRED, COMMITTED; default UNSEEN; Loop_Reset_Partition: resets_on_loop; Writer: N-FC-08 / N-S1-02; Readers: N-S1-02, N-S2-02, N-S3-02): Opting out (DECLINED) frees the slot with zero hostile penalty; spending ticks elsewhere (IGNORED) or missing muster (EXPIRED) transitions deterministically into the exact same post-departure state graph as LATE_ARRIVAL with zero hidden pause or forced auto-join.
- Macro Band Coupling: QUIET_EQUILIBRIUM (unrest_idx < 45, 1000 bps supply), RATIONED_TENSION (45 to 69, 750 bps supply, +25% dues), OPEN_CRISIS (>= 70, emergency -4 macro tick early departure or split columns).
- Settlement-Dependent Variance Profiles (settlement_variance_profile_v1): Reuses the 5 canonical LANE-K settlement archetypes (REGION_FRONTIER_HAMLETS -16 ticks, REGION_GUILD_CITY -24 ticks, REGION_ACADEMY_ENCLAVE -32 ticks, REGION_CONTESTED_MARCH -12 ticks, REGION_AFTERMATH_CAMP 0 ticks) plus ABANDONED_RUINED_SITE mapped to z1_village_archetype (ORDERED_WITHDRAWAL, T1_SCAVENGER_TAKEOVER, T2_TOOL_AMBUSH_DEN, ENVIRONMENTAL_FLOOD_FAILURE).
- Seedable Compositional World-Pool Taxonomy (settlement_catalog_entry_v1): Variable-N deterministic pool keyed by world_seed + settlement_id across 4 orthogonal axes: 10 polity_archetypes, 7 settlement_tiers (SOVEREIGN_CAPITAL vs AUXILIARY_SATELLITE_TOWN with parent_capital_id law inheritance), 8 guild_ecosystem types, and 9 environment_biome_tags.
- Autonomous Fork Resolutions (A through E): Fork A offset t_depart_macro - 24 (6.0 d); Fork B max raid cap 24 (4x6 or 3x8); Fork C SOLO_INTACT epilogue uses elapsed macro_world_tick + dropped-cache flags; Fork D TRAINEE_CARD minimum at EMBED_TOWN_GATE (waived at REGION_AFTERMATH_CAMP and ABANDONED_RUINED_SITE); Fork E Mushoku Tensei tagged inspiration_only.
- Falsifiable Checks: VC-ARR-01 (zero-softlock late arrival), VC-ARR-02 (non-freeze departure tick / PAUSE_MENU = 0), VC-ARR-03 (aftermath/rescue site non-null), VC-ARR-04 (early/mid opt-out/expiry equivalence), VC-ARR-05 (settlement variance determinism), VC-ARR-06 (catalog seeding determinism & parent_capital_id propagation).


### 21.2 DT-ACT2-GUILD-01 (Cluster D Slice, P2, depth=3, Status: implemented-unverified)
Grounded in RESEARCH-ACT2-TOWN-ARRIVAL-GUILDS-RAIDS-D3-2026-12-25.md. Schema anchor (G-SCHEMA-SSOT-01): party_roster_contract_v1. Zero runtime LLM, zero visuals/audio (G-SCOPE-01), Act 1 strictly zero-sapient, zero hardcoded stop dates.


- Flag_Ledger Contracts:
  - guild_rank_id (int 0..9, default 0, Loop_Reset_Partition: persists_across_loop, Writer: N-FC-08, Readers: N-S1-02, N-S3-02). Gates contract visibility, depth clearance permits, and patrol trust; promotion past mid-tier requires corroborated feat_token_id + sponsor_faction_id counter-signature.
  - legal_status (enum: UNREGISTERED, TRAINEE_CARD, CHARTERED_MEMBER, SPONSORED_GUILD_AGENT; default UNREGISTERED; Loop_Reset_Partition: persists_across_loop; Writer: N-FC-08; Readers: N-S1-02, N-S2-02, N-S3-02). Crossing guild_rank_id >= 3 while UNREGISTERED increments monopoly_threat_delta_bps (+10 to +25 bps/cycle); T3_FULL_INSIDER (+0.40/d leak) never triggers passively.
- Multi-Party Raid & Roster Contract (max 24 entities: 4x6 or 3x8, role quotas VANGUARD, SUPPORT_REPAIR, ASSAY_DPS, COMMAND_OFFICER): Written loot_split_policy (EQUAL_SHARE, ROLE_WEIGHTED, SPONSOR_PRIORITY, LAST_ASSAY_BONUS), supply_dues_coin_per_cycle, command_override_tier (0..3), and ordered retreat state (RETREATED_DEPLETED).
- Onboard Memory & Companion Shard Coupling (64,000 MB / 65,536 KB / 12.5 W): Total loaded companion_model_shard_v1 flash/ring MUST NOT exceed P3 bounds (23,040 MB flash / 12,288 KB ring). Missing sub-shards downgrade Prime Body recognition to GENERIC_ALLY with exact pre_delete_risk_hint count, zero RNG kills, and zero downgrade to companion autonomous competence on macro_world_tick.
- Attrition Policy: attrition_policy = DETERMINISTIC_ZERO_RNG (ACTIVE, INJURED_EVAC, RETIRED, RELOCATED, MIA_RESCUEABLE, DECEASED_DETERMINISTIC); zero silent respawn; ties to Sec 10.2 3-tier unavailable-actor surrogate chain.
- Falsifiable Checks: VC-GLD-01 (P3 shard-slot budget parity & GENERIC_ALLY fallback), VC-GLD-02 (legal_status / monopoly_threat consistency & zero passive T3 leak).


### 21.3 DT-SRX23-02 Hold Pointer and Hygiene
DT-SRX23-02 (P2) remains open (HOLD) pending DT-SV40-01 restoration of truncated Audit 23. Zero speculative edits made to DT-SRX23-02 in Snapshot 99. All Snapshot 99 additions comply with zero runtime LLM, pre-code specification only, G-SCOPE-01 visuals/audio exclusion, Act 1 zero-sapient boundary, and zero hardcoded stop dates (DORMANT-THREAD-DEADLINE remains sole authoritative deadline source).


## 22. Snapshot 105 Addendum (v17, 2026-12-26): Cluster D Slices for DT-SRX27-01, DT-SRX27-02, Audit 28 AB7 to AB9 Deduction Contract, and DT-SRX23-02 Hold Check


Authority: DORMANT-THREAD-DEADLINE (STATUS: ACTIVE; zero hardcoded stop dates).
Provenance Basis: SEED-GAP-AUDIT-27-STRUCTURAL-EXTRACTION.md (backfilled at Snapshot 104, Cards AA1 to AA9) and SEED-GAP-AUDIT-28-STRUCTURAL-EXTRACTION.md (Snapshot 104, Cards AB7 to AB9).
Hard Constraints: Pre-code deterministic specification only, zero runtime LLM, Rule G-SCOPE-01 enforced (zero visuals/audio), Act 1 strictly zero-sapient, zero self-closures (status: implemented-unverified pending :50 Narrative Verifier and :45 Systems Verifier for sibling slices).


### 22.1 DT-SRX27-01 Cluster D Slice: Epistemic Batch-N Deduction, False-Stop Verification, and Overflow Sentinel (reopened to implemented-unverified)


- Integrates Audit 27 Cards AA1 (cyclic pre-screen before solver run), AA2 (provisional CANDIDATE_STOP vs contradiction check), and AA6 (explicit PARSER_OVERFLOW status code) with Audit 28 Cards AB7 (Batch-N confirmation gate), AB8 (standardized Subject-Verb-Object token grammar), and AB9 (non-linear cross-scene reference chaining).
- Canonical Flag Added (synced to Flag_Ledger in Storyline Node Graph Sheet): `deduction_gate_status`, type enum (`UNSUBMITTED`, `CANDIDATE_STOP`, `TRUE_STOP`, `FALSE_STOP_CONTRADICTION`, `INSUFFICIENT_CRIB`, `PARSER_OVERFLOW`), default `UNSUBMITTED`, Loop_Reset_Partition `persists_across_loop`.
- Deterministic Hypothesis Contract: Forensic deductions at `N-A1-04` (Zone 2 Hamlet Ruin) and `N-A1-06` (Zone 3 Split Hull) encode claims as typed `(Actor, Relation, Target)` SVO tuples (zero free-text parsing, zero runtime LLM).
- Anti-Brute-Force Batch Gate: Validate strictly in batches of `batch_size = 3` (tapers to `batch_size = 2` for the final remainder). Only simultaneous exact matches across all N entries lock permanently (`TRUE_STOP`). Any partial mismatch returns `FALSE_STOP_CONTRADICTION` without revealing which individual entry failed.
- Solver Pre-Screen & Overflow: Runs requiring exhaustive search require at least one closed clue dependency cycle (`INSUFFICIENT_CRIB` otherwise). When event or log intake exceeds buffer depth, raise `PARSER_OVERFLOW` explicitly and preserve raw timestamped records rather than silently truncating.
- 3-Channel Clue Redundancy: Every gated deduction node exposes independent clues across direct observation, physical trace, and cross-scene reference pointer (AB9) so no single missed prop softlocks progression.


### 22.2 DT-SRX27-02 Cluster D Slice: Pre-Countdown Failsafe Polarity Clue Contract and Slot-Ordered Brownout Readability (reopened to implemented-unverified)


- Integrates Audit 27 Cards AA5 (counter-productive failsafe polarity: `SUPPRESS` vs `AMPLIFY`) and AA7 (slot-ordered deterministic brownout shedding).
- Canonical Flag Added (synced to Flag_Ledger in Storyline Node Graph Sheet): `failsafe_polarity_known`, type bool (`TRUE`, `FALSE`), default `FALSE`, Loop_Reset_Partition `persists_across_loop`.
- Narrative Fairness Gate: Before triggering any automated containment or sterilization failsafe at `N-A1-06` (Zone 3 Split Hull) or downstream Act 3 high-flux nodes, the pre-countdown inspection must expose explicit `failsafe_effect_polarity` (`SUPPRESS` vs `AMPLIFY`) via at least 3 independent diagnostic clues. No blind button-mashing escalations without inspectable physical evidence.
- Slot-Ordered Brownout Readability: Pre-code terminal readouts explicitly list attached subsystem priority slot order (left-to-right / P0 to P3) before low-priority shedding executes, matching Cluster A/B power bus contracts.


### 22.3 DT-SRX23-02 Hold Check and Audit 28 Cross-References


- `DT-SRX23-02` remains strictly on HOLD pending `DT-SV40-01` (Audit 23 remains truncated at 2,830 bytes; zero edits applied).
- Read-only cross-reference logged to Audit 28 Card AB6 (Quarantine and Split-Commitment Divergence), confirming alignment with existing `quarantine_exit_state` and `SOLO_INTACT` paths.


### 22.4 Falsifiable Verification Checks (VC-SRX27-D01 to VC-SRX27-D04)


- `VC-SRX27-D01`: Submitting a batch of 3 SVO tuples with 2 exact matches and 1 mismatch returns `FALSE_STOP_CONTRADICTION` and locks 0 entries.
- `VC-SRX27-D02`: Exceeding simulated event intake buffer depth emits `PARSER_OVERFLOW` with zero silent record truncation.
- `VC-SRX27-D03`: Containment failsafe trigger nodes expose at least 3 independent pre-countdown clues distinguishing `SUPPRESS` from `AMPLIFY` before setting `failsafe_polarity_known = TRUE`.
- `VC-SRX27-D04`: `DT-SRX23-02` remains on HOLD, Act 1 remains strictly zero-sapient, and `Flag_Ledger` carries 0 flags with 0 readers.




# Section 23: Snapshot 115 Cluster D Narrative Slices (DT-SRX29-01, DT-SRX26-01, DT-SRX23-02 HOLD)


Snapshot 115 (2026-12-26T02:53:00-05:00, America/New_York)
Role: :30 Narrative Fixer (Cluster D: Act 1 to 3 Plot, Branching, Pacing, Dialogue, Node Graph)
Sources: SEED-GAP-AUDIT-29-STRUCTURAL-EXTRACTION.md and SOURCE-VERIFY-AUDIT-26-2026-12-26.md
Deadline Authority: DORMANT-THREAD-DEADLINE (STATUS: ACTIVE; zero hardcoded stop dates)
Compliance: Pre-code deterministic specification only, zero runtime LLM, visuals/audio out of scope (G-SCOPE-01), Act 1 strictly zero-sapient, zero self-closure (sibling rows remain implemented-unverified for :50).


## 23.1 DT-SRX29-01 Cluster D Slice (Status: implemented-unverified, P2)


Addresses mechanism cards AC2, AC3, AC4, and AC5 across Act 1 unmanned relay corridors and Act 2 to 3 supply hubs without introducing sapient suspicion dialogue in Act 1:


1. Single-Node Relay Burnout and Bounded Recovery (relay_chain_gap_fallback): When an intermediate relay node along the primary Act 1 or Act 2 corridor fails, the mission log raises a bounded recovery branch (forced double-back to the previous intact cache or capped foot-carry leg to the next intact node). Maximum emergency double-backs are strictly bounded so branching never enters an infinite loop.
2. Hard Sunset Drain-to-Zero Phase (hard_sunset_decommission): When a higher-speed wired or trunk link completes end-to-end across sectors S-01 to S-04, legacy runner relays transition to a finite drain-to-zero sunset window. Any in-transit packets or queued telemetry bursts clear cleanly before node decommissioning, preventing silent quest-state or packet drops.
3. Quarantine Blind-Spot Heartbeat Seal (quarantine_blind_spot_heartbeat): Isolating a compromised shard, firmware image, or biological sample inside an unmanned bay cuts continuous local telemetry. Narrative staging mandates either a low-bandwidth tamper-evident heartbeat seal or scheduled buddy/probe inspection beats so containment never grants risk-free invisibility.
4. Split Diagnostic Cache Custody (Act 1 Unmanned Hardware Only): Spare diagnostic reagents and calibration keys are split across unlinked lockers in S-01 through S-04 and Act 1 ruins so a single bay lockout or damaged locker cannot permanently soft-lock verification branches. Human trust collapse and false-accusation beats are strictly gated to Act 2+ after first contact.


## 23.2 DT-SRX26-01 Cluster D Slice (Status: implemented-unverified, P2)


Aligns branching logistics, environmental risk, and zone-crossing verification beats with verified Audit 26 facts while honoring all Audit 26 exclusions:


1. Dual-Layer Cargo Liability (shell_integrity_bps vs. payload_integrity_bps): Convoy and runner encounters on S-01/S-03 routes and Zone 4/5 crossings separate repairable outer container casing wear (shell_integrity_bps) from irreversible inner cargo damage (payload_integrity_bps). Field shelters and repair kits restore outer casings before reaching zero, while orientation-locked sensitive cargo fails if stowed sideways or inverted during traversal.
2. Foundation Scour and Persistent Stubs (foundation_scour_bps): Exposed basin and coastal relay piers accumulate slow foundation scour independent of superstructure upkeep. Decommissioned piers leave readable lower stubs in world-state history rather than erasing the site record cleanly.
3. Cross-Zone Practical Verification (dry_fit_verified): Sector crossings between overlapping administrative or quarantine zones enforce deterministic pre-entry practical checks (dry_fit_verified) with logged exceptions for compassionate or emergency recovery runs.
4. Audit 26 Precision Exclusions (Explicitly Not Locked): Per SOURCE-VERIFY-AUDIT-26-2026-12-26.md, this slice strictly excludes untraceable 10-ton vessel / 2.25-ton block literals (C3), untraceable ~5% vs. ~1% 3 m drop-damage ratios (C10), and unconfirmed volatile casing instant-rupture rules (C11).


## 23.3 DT-SRX23-02 Hold Pointer and Sheet Sync Note


- DT-SRX23-02 (open, P2): HOLD retained pending DT-SV40-01 backfill of truncated SEED-GAP-AUDIT-23-STRUCTURAL-EXTRACTION.md (2,830 bytes). Zero speculative narrative edits applied.
- Storyline Node Graph & Flag Ledger Sheet remains synchronized (62 nodes, 98 edges, 63+ flags, 0 readers missing, 0 non-FINALE dead-ends, 0 NEEDS_DEPTH_EXPAND).




# Section 24: Snapshot 128 Cluster D Sibling Narrative Slices (DT-PROG-05, DT-PROG-06, DT-REQ-09, DT-SRX23-02 HOLD)


Snapshot 128 (2026-12-26T04:28:00-05:00, America/New_York)
Role: :30 Narrative Fixer (Cluster D: Act 1 to 3 Plot, Branching, Pacing, Dialogue, Node Graph)
Cross-Cluster Anchors: LANE-B v8.10 Sec 14.27 (Snapshot 126), LANE-C v16 Sec 17, LANE-D v16 Sec 18, LANE-J v16 Sec 18 (Snapshot 127)
Deadline Authority: DORMANT-THREAD-DEADLINE (STATUS: ACTIVE; zero hardcoded stop dates)
Compliance: Pre-code deterministic specification only, zero runtime LLM, visuals/audio out of scope (G-SCOPE-01), Act 1 strictly zero-sapient, zero self-closure (all sibling rows remain implemented-unverified pending :50 verification; zero row-level double-count).


## 24.1 DT-PROG-05 Cluster D Sibling Slice: Chassis Tier Verb-Gate Pacing and 3-Channel Clue Redundancy (Status: implemented-unverified, P2, IQ-02)


Synchronizes narrative progression gates and clue exposure with the cross-cluster chassis_tier_id enum (TIER_0_PRIME_HUMANOID, TIER_1_ANYMAL_X, TIER_2_B2_WARTHOG, TIER_3_UAV_SWARM_PAIR) and newly unlocked verbs (OPTICAL_ASSAY_PULSE, WINCH_ANCHOR_BELAY, TOW_SLEIGH_COUPLE, RELAY_AERIAL_DROP):


1. Act 1 Zero-Sapient Tier-0/1 Gating: Early forensic beats (N-A1-02 starter assay, N-A1-04 Zone 2 Hamlet Ruin, N-A1-06 Zone 3 Split Hull) remain fully completable with TIER_0_PRIME_HUMANOID and OPTICAL_ASSAY_PULSE alone; no Act 1 bottleneck requires sapient NPC interaction or Tier 2/3 hardware.
2. Verb-Unlocked Narrative Readability: Unlocking WINCH_ANCHOR_BELAY (Tier 1), TOW_SLEIGH_COUPLE (Tier 2), and RELAY_AERIAL_DROP (Tier 3) gates optional deep-evidence caches and bulk convoy relief variations across S-01 to S-04 without hiding mandatory main-spine revelations behind a single missing chassis tier.
3. Three-Channel Clue Redundancy: Every verb-gated narrative discovery keeps 3 deterministic evidence channels (direct sensor assay, physical world trace, and cross-scene archival pointer), preventing soft-locks if an operator bypasses a secondary chassis upgrade.


## 24.2 DT-PROG-06 Cluster D Sibling Slice: Shortcut Corridor Pacing Relief and Non-Repetitive Return Beats (Status: implemented-unverified, P2, IQ-07)


Aligns Act 1 to 3 backtracking cadence and loop-fatigue budgets with the 5 Zone 2 to 6 shortcut corridors locked in Clusters B and C1:


1. Synchronized Shortcut Corridors: Z3_RUIN07_CAGE (210 s to 70 s), Z2_TERRACE_WINCH (180 s to 60 s), Z4_GORGE_ZIPTETHER (300 s to 90 s), Z5_CAUSEWAY_SLUICE (240 s to 80 s), and Z6_LIMESTONE_HOIST (150 s to 50 s), paired with the 3500 bps mastered-route haul floor (40.0 Wh to 14.00 Wh) and 10-cycle 6.0 Wh maintenance sink.
2. Return-Beat Compression: Once a shortcut flag/state is opened, narrative revisit triggers suppress repeated first-discovery log prose and emit only compact delta beats (maintenance wear warning, new post-return world ripple, or courier/faction update) so loop repetition never stalls dramatic pacing.
3. Maintenance Sink World-State Hook: Crossing the 10-cycle 6.0 Wh maintenance threshold emits a deterministic log prompt tied to physical wear rather than silent route lockouts or unwarned traversal failure.


## 24.3 DT-REQ-09 Cluster D Sibling Slice: Living-Doc Hygiene, MIME Compliance, and SSOT Pointer Check (Status: implemented-unverified, P3)


1. In-Place Living Doc Discipline: LANE-K-NARRATIVE-BRANCHES-ENDINGS.md is updated in-place as a canonical Google Doc (v18 to v19) with zero duplicate .md uploads, zero file deletions, and zero frozen-folder touches.
2. Separator and Scope Hygiene: Verified 0 banned separators across the full document (0 em-dashes, 0 en-dashes, 0 middots, 0 Unicode bullets, 0 vertical pipes, 0 triple-dash horizontal rules), 0 hardcoded stop dates, 0 runtime LLM rules, and G-SCOPE-01 compliance.
3. Live Drive-ID Routing: All cross-lane Drive ID resolution defers strictly to README-INDEX (retired-drive-doc).


## 24.4 DT-SRX23-02 Hold Pointer and Node Graph Sheet Verification


1. DT-SRX23-02 (open, P2): Remains strictly on HOLD pending DT-SV40-01 backfill of truncated SEED-GAP-AUDIT-23-STRUCTURAL-EXTRACTION.md (2,830 bytes). Zero speculative narrative edits applied.
2. Storyline Node Graph & Flag Ledger Sheet (retired-drive-doc) verified live read-only this tick: Dashboard_Lint reports 62 total nodes (DEEP: 39, STANDARD: 23, NEEDS_DEPTH_EXPAND: 0), 98 edges, 65 total flags, 0 flags with 0 readers, 5 INIT_SEED-only flags with 0 writers, 0 non-FINALE dead-end nodes, and 0 non-start nodes missing incoming edges. No structural sheet mutation required for Section 24 sibling sync.




# Section 25: Snapshot 146-30 Cluster D Final Slices (DT-SRX23-02, DT-SRX31-02, DG-9)


Snapshot 146-30 (2026-12-26T06:29:57-05:00, America/New_York)
Role: :30 Narrative Fixer (Cluster D: Act 1 to 3 Plot, Branching, Pacing, Dialogue, Node Graph)
Cross-Cluster Anchors: LANE-C v17 Sec 18, LANE-D v17 Sec 19, LANE-J v17 Sec 19 (Snapshot 136), LANE-B v8.11 Sec 14.28.3 (Snapshot 140), CANONICAL-CONSTANTS-AND-ZONE-LOCK Sec 7.3, SOURCE-VERIFY-CENSUS-S144-2026-12-26.md (Snapshot 145)
Deadline Authority: DORMANT-THREAD-DEADLINE (STATUS: ACTIVE; zero hardcoded stop dates)
Compliance: Pre-code deterministic specification only, zero runtime LLM, Act 1 strictly zero-sapient, zero self-closure (all touched rows remain implemented-unverified pending :50 Independent Narrative Verifier).


## 25.1 DT-SRX23-02 Cluster D Slice: Cyclic Access-Window Staging Beats and Archive Discrepancy Tagging (Status: implemented-unverified, P2)


Unblocked from HOLD by Snapshot 135 DT-SV40-01 restoration of SEED-GAP-AUDIT-23-STRUCTURAL-EXTRACTION.md. Completes the final pending Cluster D slice alongside Cluster C1 PASS (Snapshot 142):


1. Cyclic Access-Window Pacing Contract: Synchronizes Act 1 to 3 expedition scene beats with macro_world_tick = 6.0 hr (2,160,000 base ticks at 10 ms/tick) and the 12.0 hr cyclic site window (8.0 hr CLOSED plus 4.0 hr OPEN). Onsite refuge staging lifts productive work time from 1.50 hr to 3.75 hr per cycle (2.50x gain), yielding compact return-log delta beats instead of repetitive commute narration.
2. Archival Attribution Discrepancy Tagging: Incorporates the verified Bell Rock Lighthouse 1807 to 1810 precedent (18 km off Arbroath, lit 1 Feb 1811, ~2 hr initial low-tide window rising to 9 hr in 1810, timber barrack on 50-ft beams occupied from 1809; John Rennie chief engineer, Robert Stevenson assistant, disputed design credit) as a deterministic archive discrepancy stencil. Precursor/expedition records in N-A1-08 and Act 2+ archival terminals preserve competing attribution claims side-by-side with zero LLM smoothing or false certainty.
3. Three-Channel Clue Redundancy: Cyclic-window staging thresholds remain discoverable via (a) direct tide/surge timer readout, (b) physical timber/bolted-refuge trace at the perimeter, and (c) archived expedition log entry.


## 25.2 DT-SRX31-02 Cluster D Slice: Split-Turn Telegraph Beats, Shared Infrastructure Triage, and Non-Softlock Continuity (Status: implemented-unverified, P2)


Completes the final pending Cluster D slice alongside Cluster C1 and Cluster B PASS (Snapshot 142):


1. Canonical Split-Turn Encounter Enum: All narrative combat/hazard telegraph beats bind verbatim to turn_phase values DECLARE_TELEGRAPH, PLAYER_REACT, and RESOLVE_COMMIT (noting the non-blocking Snapshot 142 reminder to align LANE-J v17 prose labels to these exact enum tokens).
2. Displacement and Hazard-Chain Narrative Framing: Encounter logs foreground positional leverage over raw HP attrition, matching the locked 6.67x displacement ratio (15 J shove plus 85 J vent = 100 J on 60.1 kg target) through concrete physical cues (vent recoil, loose footing, structural brace state).
3. Shared Infrastructure Triage and Ripple Continuity: Damage to shared relays, locks, or vents writes grid_integrity_bps (0 to 10000) directly into Act 2+ outpost/settlement return ripples rather than isolated encounter resets. If the player unit or local node is degraded, AI_FALLBACK_BASELINE (5,000 bps) preserves plot continuity with zero permadeath soft-lock.
4. Determinism Exclusion: Explicitly excludes the untraceable Audit 31 "49 percent Grid Defense RNG" cap (100 percent deterministic resolution; zero Grid Defense RNG).


## 25.3 DG-9 Precision Alignment: Zone 0 Seed Lockbox Mass Split (Status: implemented-unverified)


Reconciles Node Graph N-A1-01 against CANONICAL-CONSTANTS-AND-ZONE-LOCK Sec 7.3 and N-SB-01:


1. Locked Mass Split: Zone 0 Datacenter Pod holds a 20.0 kg nominal (15 to 25 kg class) insulated starter seed lockbox (MLI plus phase-change wax buffer, 4.0 to 6.0 W duty-cycled average heater) containing the 1.4 kg inner starter seed vial payload. The separate 760.0 kg bio-ISRU/seeding rack completes the 780.0 kg total manifest line (20.0 + 760.0 = 780.0 kg).
2. Narrative Continuity: N-A1-01 now names the 20.0 kg insulated lockbox enclosing the 1.4 kg inner starter seed vial, matching N-SB-01's "1.4 kg starter vial" Act 2+ trial text without contradiction.




# 26. Benchmark Narrative Contracts: Zone 7B Survival Matrix, Post-Prune Callbacks, and White/Red Check Taxonomy (v21, Snapshot 148-45)


Scope note: All three items below are strictly Act-gated (Act 1 zero-sapient while act_2_boundary_crossed is FALSE), zero runtime LLM APIs, pre-code deterministic specifications only, and marked implemented-unverified pending :25/:55 Independent Verifier audit. Visuals and audio are out of scope.


## 26.1 DT-BMK-01 (Narrative Slice): Zone 7B Deterministic Survival Matrix (Mass Effect 2 model, Status: implemented-unverified)


Systems hardware slice ownership remains with :05/:35 Systems (CANONICAL-CONSTANTS-AND-ZONE-LOCK). This section locks the narrative 4-phase pre-finale preparation, role-assignment, delay drift, and Hold-the-Line rear-guard contract synchronized with N-S2-03, N-S4-03, and N-END-E1 through N-END-E4.


1. Phase 1, Hardware Readiness Thresholds: Evaluates kilopower_secured, zone_7b_isolation_seals_installed, zone_7b_damper_balanced, zone_7b_power_shunt_complete, and dry_fit_verified (count hw_ready in 0 to 5). Grounded baseline: Zone 7B 80 W sheltered geothermal tap provides 37.0 to 47.0 W headroom above HPSC1000 idle (15 to 25 W) plus cold-night heater (18 W, total 33 to 43 W); Prime Body mass is 33.8 kg unshielded or 37.86 kg shielded. If hw_ready is below 2, matrix resolves to abort_scuttle (emergency abort/scuttle path, zero ungrounded survival).
2. Phase 2, Companion Trust/Loyalty and Role Assignment: Maps up to four Zone 7B roles (escort_specialist, damper_operator, rear_guard_anchor, relay_courier) across loyal actors (trust_score >= 60, comm_stage >= 3, and fc_recovery_outcome not hostile). Tracks z7b_rear_guard_role_lock (unassigned, squad_assigned, or solo_deferred). Explicit Solo Intact Fallback: when loyal_count is 0 or all Tier 1 anchors are dead/unavailable, Prime Body assigns z7b_rear_guard_role_lock = solo_deferred and executes a degraded sequential solo cycle. If hw_ready >= 4 and z7b_entry_delay_days <= 2, outcome locks solo_intact_fallback with zero companion casualties; otherwise abort_scuttle.
3. Phase 3, Pre-Entry Delay Drift Timer: Tracks z7b_entry_delay_days (integer 0 to 14, resets_on_loop, default 0). Days 0 to 2 preserve the Zero Loss bracket. Days 3 to 6 force Tier 2 attrition (partial_t2_loss). Days 7 or greater force Tier 1 and Tier 2 critical attrition (critical_t1_loss) regardless of rear-guard strength.
4. Phase 4, Hold-the-Line Rear-Guard Scoring: Integer sum htl_score = loyal_rear_guard_count * 2 + spare_bodies_alive + (1 if zone_7b_isolation_seals_installed else 0). Threshold HTL_THRESHOLD = 6: htl_score >= 6 allows intact_all (assuming hw_ready >= 4, loyal_count >= 3, and z7b_entry_delay_days <= 2); htl_score 4 to 5 yields partial_t2_loss; htl_score <= 3 yields critical_t1_loss.
5. Output Flag and Counterfactuals: Writes z7b_survival_matrix_tier (enum: intact_all, partial_t2_loss, critical_t1_loss, solo_intact_fallback, abort_scuttle; default intact_all). Python verification PASS across 6 deterministic scenarios: Full Prep (hw=4, loyal=3, delay=1, htl=7) -> intact_all; Moderate Delay (delay=4) -> partial_t2_loss; Weak Rear Guard (htl=3) -> critical_t1_loss; Long Delay (delay=9) -> critical_t1_loss; Solo Intact (solo=true, hw=4, delay=1) -> solo_intact_fallback; Low Hardware (hw=1) -> abort_scuttle. Counterfactual Divergence: skipping companion loyalty while keeping hardware ready drops intact_all to partial_t2_loss or solo_intact_fallback; delaying entry past day 6 flips intact_all to critical_t1_loss.
6. Epistemic Integrity and Clue Redundancy: Pre-entry briefings disclose delay drift and hardware deficits via at least two independent channels (Pod telemetry log plus onsite beacon/anchor report) without spoiling hidden ending flags.


## 26.2 DT-BMK-02: Post-Prune Zero-Recognition Callback Beats (Severance model, Status: implemented-unverified)


Three deterministic micro-beats trigger when Prime Body returns to a previously visited artifact, promise, or ally after pruning its memory cluster to free Pod 10 GB active indexed runtime working-set quota or Prime Body 64 MB sortie telemetry ring buffer. All three emit clinically accurate telemetry stripped of relational context and write memory_prune_callback_state (enum: none, artifact_unrecognized, promise_unrecognized, ally_unrecognized, multi_unrecognized; default none; persists_across_loop).


1. CB-PRUNE-ART (Artifact Return, Nodes N-A1-07 and N-S4-01): Triggered when returning to the Zone 3 Split Hull predecessor core or the Zone 0 starter seed lockbox after pruning the artifact cluster (Pod 10 GB working set). Telemetry emits exact physical readings (20.0 kg nominal MLI lockbox enclosing 1.4 kg inner starter seed vial, 4.0 to 6.0 W heater nominal) with zero attribution to predecessor threads or prior grief_debt context. Sets artifact_unrecognized (or multi_unrecognized if another beat already fired).
2. CB-PRUNE-PROM (Promise Return, Nodes N-FC-06 and N-FC-12): Triggered when returning to a previously negotiated Frontier Hamlet or cairn commitment after pruning the promise cluster (Prime Body 64 MB ring buffer). Telemetry emits NO_ACTIVE_COMMITMENT_RECORD plus local timestamp mismatch; witness cites the prior cycle, imposing a deterministic trust_score penalty without fabricating false recall. Sets promise_unrecognized.
3. CB-PRUNE-ALLY (Ally Return, Nodes N-FC-01, N-FC-02, and N-FC-03): Triggered when re-encountering a previously met First Contact or Act 2 anchor after pruning the ally cluster (64 MB ring buffer or Pod 10 GB working set). Telemetry emits UNKNOWN_ENTITY with posture_class=non-hostile and exact silhouette/mass biometrics stripped of name, history, and social rank. Offers an optional re-indexing cost branch if Pod quota permits. Sets ally_unrecognized.
4. Unavailable-Actor Fallback and Counterfactuals: If the cited witness or ally is dead/unavailable at CB-PRUNE-PROM or CB-PRUNE-ALLY, an alternate ledger marker (cairn tally or guild ledger stub) emits the mismatch log with zero ungrounded resurrection. Counterfactual Divergence: unpruned visit recalls exact prior context and preserves trust_score; pruned visit strips relational labels, fires zero-recognition beat, and flips memory_prune_callback_state.
5. Act 1 Gate: CB-PRUNE-ART is permitted in Act 1 because it involves zero live sapients; CB-PRUNE-PROM and CB-PRUNE-ALLY are strictly gated behind act_2_boundary_crossed = TRUE.


## 26.3 DT-BMK-03: White vs. Red Check Taxonomy and Fail-Forward Node Mapping (Disco Elysium model, Status: implemented-unverified)


All interactive assay, Rune VM, translation, and social checks across Act 1, First Contact, and Act 2/3 Zone 7B are tagged strictly as WHITE (retryable only after a concrete state delta) or RED (one-shot commit with a permanent fail-forward consequence branch and zero dead retry loops). Tracks check_outcome_audit_state (enum: clean, white_delta_pending, red_fail_forward_active, red_chain_resolved; default clean; resets_on_loop).


1. CHK-A1-ASSAY-01 (N-A1-02, ASSAY, WHITE): Requires new Zone 0/1 sample mass delta before retry. Failure holds white_delta_pending without advancing forensic_ledger_complete.
2. CHK-A1-DEDUCT-01 (N-A1-04, TRANSLATION, WHITE): Requires new lexicon_entry_state clue before retry. Prevents brute-force deduction loops.
3. CHK-A1-RUNE-01 (N-A1-05, RUNE_VM, WHITE): Requires rune_vm_mastery_tier upgrade or dry-fit log before retry.
4. CHK-A1-LOCK-01 (N-A1-06, RUNE_VM, RED): One-shot failsafe polarity commit. Fail-forward routes directly to N-A1-07 with failsafe_polarity_known penalty and alternate diagnostic branch (red_fail_forward_active); zero retry on N-A1-06.
5. CHK-A1-PASS-01 (N-A1-08, ASSAY, RED): One-shot quarantine exit check. Fail-forward routes to N-FC-01 carrying chassis wear or delayed crossing flag; zero dead lock at Zone 4 Pass.
6. CHK-FC-GEST-01 (N-FC-01, SOCIAL, RED): One-shot First Contact posture commit. Fail-forward routes to N-FC-02 with fc_rumor_tier escalation; zero retry loop.
7. CHK-FC-TRANS-01 (N-FC-02, TRANSLATION, WHITE): Requires comm_stage increment or newly observed shared glyph before retry.
8. CHK-FC-GUILD-01 (N-FC-03, SOCIAL, RED): One-shot Guild monopoly/bounty stance commit. Fail-forward routes to N-FC-07 with heightened bounty_tier branch.
9. CHK-S2-SEAL-01 (N-S2-03, ASSAY, WHITE): Requires dry_fit_verified or spare seal stock delta before retry in Zone 7B.
10. CHK-S4-MIG-01 (N-S4-03, RUNE_VM, RED): One-shot hybrid migration commit. Fail-forward routes to N-END-E4 degraded/compromised epilogue path without restarting N-S4-03.
11. Lint Verification: Python check PASS across all 10 checks (5 WHITE with explicit non-empty state delta, 5 RED with distinct non-looping fail-forward target node != source node). Act 1 checks CHK-A1-* contain zero live sapients.




# Section 27: Act 2 Cast Depth, Offline/Online Promotion Guardrails, and Act 1 Log-vs-Residue Contradictions (v22, Snapshot 149-45)


Status: implemented-unverified (:15/:45 Narrative & Node Graph Specialist; queued for :25/:55 Independent Clean-Context Verifier ed3eeba3; NEVER self-closed). Pre-code only, zero runtime LLM, zero visuals/audio (G-SCOPE-01), Act 1 strictly zero-sapient.


## 27.1 DT-WLD-CAST-01: 15-Persona Act 2 Cast Depth, Pairwise Relationship Web, Voice Samples, and ANCHOR-00..05 HTN Binding (Status: implemented-unverified)


Completes ACTIVE-DISPATCH-BOARD Section 8 Named Cast Depth Floor across all 15 canonical LANE-E personas, binding the 6 illustrative minimum Tier 1 anchors (ANCHOR-00 through ANCHOR-05 per DT-ANCHOR-CAST-SPEC-2026-12-25) plus 9 Tier 2 settlement/faction leads with pairwise edges, concrete sample dialogue lines (non-LLM deterministic template fragments), Act 2 backstories beyond 1-line incentives, and surrogate fallback chains. RISK-E4 note: Toma Reed remains an adaptable starter seed (ANCHOR-00) whose canonical age class resolves deterministically via INIT_SEED (youth_apprentice default, no conflicting hardcoded lock).


1. NPC_TOMA_REED (ANCHOR-00, Tier 1 Lead, REGION_FRONTIER_HAMLETS, Kit KIT-01/KIT-04):
   Backstory: Orphaned runner who inherited cracked tally slates from an uncle lost checking Zone 2 boundary markers; keeps unofficial barter ledgers hidden behind the scrap-sorting wall to prove literacy to Bridge Town clerks.
   HTN Agenda: decode_taboo_numerals -> baseline_signal_exchange -> advance_comm_stage (drives teaching_balance -100 to +100).
   Pairwise Edges: Mentored cautiously by NPC_CORIN_HALE (+45 trust, +20 friction over taboo curiosity); owes freight debt to NPC_OREN_KELP (-15 ledger balance); distrusts NPC_ILYA_PRENT (-30 tariff fear).
   Voice Sample: "Slate stays dry or the notch turns to smear. Show me two knocks for water, not three."
   Surrogate Fallback: If DEAD/DETAINED, Tier 2 junior clerk NPC_NADIA_FERNS apprentice proxy promotes with comm_stage floor = 0 and fc_world_fog_level +15%.


2. NPC_CORIN_HALE (ANCHOR-01, Tier 1 Support, REGION_FRONTIER_HAMLETS, Kit KIT-01/KIT-05):
   Backstory: Survived the last Zone 4 ash-vent surge three decades back when two hamlet patrols refused to turn around at the taboo cairn; guards oral chronologies that intentionally omit metal salvage yields so youth do not repeat the crossing.
   HTN Agenda: maintain_palisade_deterrence -> enforce_taboo_perimeter -> stabilize_hamlet_cohesion (Civic Council Seat 4).
   Pairwise Edges: Protects NPC_TOMA_REED (+45); relies on NPC_SERA_VENN (+60 scout reports); feuds with NPC_VESNA_MARIS (-40 salvage charter pressure).
   Voice Sample: "Iron buried at the rim did not fall for our harvest. Count the cold hearths before you touch it."
   Surrogate Fallback: If DISPLACED/DEAD, NPC_SERA_VENN assumes defensive council seat with higher militia alert and lower face_prestige tolerance.


3. NPC_DARIK_VANCE (ANCHOR-02, Tier 1 Support, REGION_GUILD_CITY, Kit KIT-02/KIT-04):
   Backstory: Former caravan escort who took a permanent knee limp sealing a breached sluice gate at Bridge Town during mud season; runs Guild City watch rotations strictly by wet-ink stamped manifests rather than favor trading.
   HTN Agenda: audit_gate_manifests -> enforce_charter_escrow -> secure_caravan_tariffs (S-01 institutional accord).
   Pairwise Edges: Loyal to NPC_BRAMWELL_HOLT (+50 foundry contract); clashes with NPC_OREN_KELP (-25 toll evasion warnings); reports formally to NPC_ILYA_PRENT (+20 procedural compliance).
   Voice Sample: "No seal, no wagon past the chain. You want mercy, file a petition with the dry-desk clerk."
   Surrogate Fallback: If DEAD, Tier 2 clerk proxy under NPC_ILYA_PRENT promotes with stricter procedural_audit penalty (+10% bond) and lower shared_hardship_trust.


4. NPC_PELL_ASHBROOK (ANCHOR-03, Tier 1 Support, REGION_ACADEMY_ENCLAVE, Kit KIT-03/KIT-01):
   Backstory: Spent six wet seasons cataloguing fungal creep along the Zone 5/6 transition beds; secretly cross-checks Academy quarantine maps against hamlet seed-shed frost notes because official charts under-count acid-loam drift.
   HTN Agenda: verify_mana_compute_origin -> deploy_rim_instrument_watch -> assert_quarantine_authority (S-02/S-04 gate).
   Pairwise Edges: Collaborates quietly with NPC_MAREN_TALLOW (+55 well-assay logs); undermined by NPC_KAELEN_DROSS (-50 citation rivalry); defers on rune math to NPC_LYREN_ORLOV (+35).
   Voice Sample: "Bring the vial before the spore dust dries yellow. Once it cakes on the glass, the reading lies."
   Surrogate Fallback: If DEAD, NPC_LYREN_ORLOV absorbs quarantine commission with narrower field-sampling cadence.


5. NPC_JAREK_THORNE (ANCHOR-04, Tier 1 Support, TOWN-05 Old Sluice, Kit KIT-05/KIT-02):
   Backstory: Lost his first grinding bench in a Guild patent seizure after refusing to sign over a quartz collimator design; trades precision lenses strictly for raw copper-bearing salvage and clean calibration rods out of Old Sluice.
   HTN Agenda: maintain_cairn_wedges -> track_apex_predator_ranges -> chart_biome_storm_bands.
   Pairwise Edges: Trades lenses with NPC_NADIA_FERNS (+50 workshop swap); resentful toward NPC_ILYA_PRENT (-60 seizure grievance); shares ridge sightlines with NPC_SERA_VENN (+40).
   Voice Sample: "A crooked bevel turns one lamp into three ghosts. Hold the rod steady and stop breathing on the lens."
   Surrogate Fallback: If DEAD, NPC_SERA_VENN assumes ridge tracking with degraded optical range and intact ground-cairn maintenance.


6. NPC_OREN_KELP (ANCHOR-05, Tier 1 Support, TOWN-04 Bridge Town, Kit KIT-04/KIT-05):
   Backstory: Drives overloaded timber carts through the Contested March mud flats to pay down a flooded-axle lien held by Guild City brokers; memorizes storm-front wind shifts by bridge-post creak rather than almanacs.
   HTN Agenda: route_relief_convoys -> negotiate_freight_ransom -> dispatch_tier3_escorts (S-03 logistics spine).
   Pairwise Edges: Trusted by NPC_HESTER_GABLE (+65 inn credit); pressed by NPC_VESNA_MARIS (-35 lien terms); mentors NPC_TOMA_REED on route timing (+30).
   Voice Sample: "Axles don't care about council speeches. When the plank weeps water, you drop the salt crate or lose the rig."
   Surrogate Fallback: If DEAD/DETAINED, NPC_HESTER_GABLE coordinates subcontractor freight with higher raid attrition (+15%).


7. NPC_BRAMWELL_HOLT (Tier 2 Lead, REGION_GUILD_CITY, S-01):
   Backstory: Third-generation bellows smith whose forearm burn scars mark a boiler rupture during the last wet-ore shortage; resists outsourcing iron rings to unknown ruin alloys until fracture-tested cold.
   Pairwise Edges: Allies with NPC_DARIK_VANCE (+50); disputes ore pricing with NPC_VESNA_MARIS (-20).
   Voice Sample: "Tap the flange twice. If it rings dull, I don't care whose crest is stamped on the crate."
   Surrogate: Senior apprentice foreman inherits forge queue (slower repair turnaround).


8. NPC_SERA_VENN (Tier 2 Lead, REGION_FRONTIER_HAMLETS, S-01/S-02):
   Backstory: Walks the wet border trail daily after her brother missed two storm-return whistles near the sulfur pass; maintains hidden dead-drops of dry tinder behind cairns nobody else maps.
   Pairwise Edges: Anchored to NPC_CORIN_HALE (+60); shares sightings with NPC_JAREK_THORNE (+40).
   Voice Sample: "Wind turned east at noon. Stay low past the third cairn or whatever is on the ridge hears your boots."
   Surrogate: Promotes into ANCHOR-01/ANCHOR-04 fallback slots if vacated.


9. NPC_LYREN_ORLOV (Tier 2 Lead, REGION_ACADEMY_ENCLAVE, S-04):
   Backstory: Retired from high-court disputation to study anomalous copper-coil hums inside locked archive rooms; treats undocumented field artifacts as hazardous math until checksum-verified twice.
   Pairwise Edges: Mentors NPC_PELL_ASHBROOK (+35); polices NPC_KAELEN_DROSS (-30 reckless tests).
   Voice Sample: "Show me the reproducible error band first. Wonder without a control sample is just expensive rumor."
   Surrogate: Promotes into ANCHOR-03 fallback slot if vacated.


10. NPC_MAREN_TALLOW (Tier 2 Lead, REGION_FRONTIER_HAMLETS, S-02):
    Backstory: Runs the hamlet apothecary well after saving twelve households from winter brine taint using bone-ash filtration; measures outsiders strictly by how cleanly they respect water margins.
    Pairwise Edges: Shares assay logs with NPC_PELL_ASHBROOK (+55); cautions NPC_TOMA_REED (+25).
    Voice Sample: "Dirty gear stays uphill of the stone lip. Boil twice, or don't ask me for willow bark later."
    Surrogate: Hamlet midwife-assistant maintains basic boiling protocol (reduced assay precision).


11. NPC_VESNA_MARIS (Tier 2 Lead, REGION_GUILD_CITY, S-01/S-03):
    Backstory: Built a shipping syndicate out of salvaged charter liens after the last causeway collapse bankrupted two rival houses; prices stability above sentiment and backs whichever faction keeps tolls predictable.
    Pairwise Edges: Holds lien on NPC_OREN_KELP (-35); debates NPC_CORIN_HALE (-40); funds NPC_ILYA_PRENT (+45).
    Voice Sample: "Sentiment doesn't shore a rotting pier. Show me a schedule that clears debt before frost."
    Surrogate: Guild Council syndicate factor assumes escrow seat with wider tariff spread.


12. NPC_KAELEN_DROSS (Tier 2 Lead, REGION_ACADEMY_ENCLAVE, S-04):
    Backstory: Ambitious junior patent fellow who lost first authorship on a drainage-weir study; chases precursor conduit proofs in sealed zones to force Academy recognition before his stipend expires.
    Pairwise Edges: Rivals NPC_PELL_ASHBROOK (-50); defies NPC_LYREN_ORLOV (-30); bribes NPC_ILYA_PRENT (+15 seal shortcut).
    Voice Sample: "Safe committees publish nothing worth reading. Hand over the busbar logs and keep your warnings."
    Surrogate: Junior patent clerk assumes dossier with slower escalation cadence.


13. NPC_ILYA_PRENT (Tier 2 Lead, REGION_GUILD_CITY, S-01):
    Backstory: Notary clerk trained in pulp-vat paper rationing who treats every unlogged scrap parcel as contraband eroding civic tax parity; secretly keeps duplicate stamped receipts in dry tin tubes.
    Pairwise Edges: Backed by NPC_VESNA_MARIS (+45); resented by NPC_JAREK_THORNE (-60) and NPC_TOMA_REED (-30).
    Voice Sample: "Missing ink costs twice what the iron is worth. Sign both copies or leave the bundle outside the rope."
    Surrogate: Assistant notary inherits tariff ledger with rigid default fines.


14. NPC_NADIA_FERNS (Tier 2 Lead, REGION_GUILD_CITY, S-03):
    Backstory: Reformist tinker evicted from the foundry guild after repairing hamlet pump seals below fixed cartel rates; runs a cramped market-pitch workbench coupling salvaged springs with cheap leather gaskets.
    Pairwise Edges: Allies with NPC_JAREK_THORNE (+50); supplies spare seals to NPC_OREN_KELP (+40).
    Voice Sample: "Guild wants three silver for a brass pin that fails in rain. My patch holds two seasons if you grease it."
    Surrogate: Market-pitch apprentice maintains basic repairs (no custom valve retrofits).


15. NPC_HESTER_GABLE (Tier 2 Lead, TOWN-04 Bridge Town, S-03):
    Backstory: Keeps the Ridge-Way Inn ration ledger open through mud-season blockades by trading hot hearth space for route rumors and unbroken lantern glass; never sells out a driver who settled their last slate.
    Pairwise Edges: Protects NPC_OREN_KELP (+65); tracks patrol shifts for NPC_SERA_VENN (+35).
    Voice Sample: "Soup is thick tonight because salt arrived early. Dry your boots by the stone, not my tally table."
    Surrogate: Night steward runs inn hearth with capped credit line.


Flag Binding (Flag_Ledger): cast_depth_anchor_state (enum: SEEDED, ACTIVE_HTN, SURROGATE_PROMOTED; default SEEDED; persists_across_loop). Node bindings: N-FC-01, N-FC-02, N-FC-03, N-S1-01, N-S3-01.


Counterfactual Divergence Check:
- Path A (Keep ANCHOR-00 & ANCHOR-05 alive): Direct comm_stage advance + lower freight attrition on S-03.
- Path B (Both die offline before N-FC-01): Surrogate promotion triggers degraded initial comm_stage = 0, fc_world_fog_level +15%, and +15% freight raid attrition with zero soft-lock.


## 27.2 DT-BMK-04: Offline/Online Promotion and Soft-Lock Guardrail (S.T.A.L.K.E.R. A-Life Model, Status: implemented-unverified)


Formalizes deterministic promotion rules when a Tier 1 anchor dies, is detained, or is permanently displaced offline during Act 1 or Act 2 prior to First Contact or Act 2 handoff. Zero ungrounded resurrection is permitted.


1. Promotion Trigger Predicate: IF anchor_i.status IN {DEAD, DETAINED, PERMANENTLY_DISPLACED} AND anchor_i.replacement_actor_id == null THEN execute deterministic promote_surrogate(anchor_i) on the current macro_world_tick.
2. Deterministic Surrogate Ordering (fixed precedence, seeded PRNG tie-break only on equal priority):
   - ANCHOR-00 -> NPC_NADIA_FERNS apprentice proxy (LEAD-SUB-00)
   - ANCHOR-01 -> NPC_SERA_VENN
   - ANCHOR-02 -> NPC_ILYA_PRENT deputy clerk (LEAD-SUB-02)
   - ANCHOR-03 -> NPC_LYREN_ORLOV
   - ANCHOR-04 -> NPC_SERA_VENN (if unassigned) else outcast tracker (LEAD-SUB-04)
   - ANCHOR-05 -> NPC_HESTER_GABLE
3. Reachability Guarantee for INIT_SEED First Contact Axes (Zero Soft-Lock):
   - fc_age_class: Inherited from promoted surrogate's canonical age band (never null).
   - fc_social_rank: Clamped to valid Guild/Hamlet tier enum (degraded -1 tier on emergency promotion, floor 0).
   - fc_health_state: Read live from promoted surrogate's operational integrity (0 to 100, guaranteed >= 30 on newly spawned/promoted Tier 2 proxy).
   - fc_magic_training: Read from surrogate's active discipline flags (defaults to NONE/0 if mundane clerk).
   - fc_isolation_origin: Preserved from intersecting region_id (never cleared on promotion).
4. Audit & Replay Invariant: Writes CAST_SURROGATE_PROMOTED to events.jsonl with old_actor_id, new_actor_id, promotion_reason, and sapient_contact_flag = false (if Act 1). Prior anchor remains permanently DEAD/retired in history (zero resurrection).


Flag Binding (Flag_Ledger): anchor_promotion_guard_state (enum: NOMINAL, PROMOTED_T2, FALLBACK_GENERIC; default NOMINAL; persists_across_loop) and init_seed_axes_reachable (bool; default TRUE; persists_across_loop).


Counterfactual Divergence Check:
- Path A (Anchor survives to First Contact): Standard canonical INIT_SEED axis values and full prior trust baseline.
- Path B (Anchor dies offline at tick 120): Surrogate promotes cleanly, INIT_SEED axes remain non-null and reachable, and downstream N-FC-01 dialogue opens with reduced starting trust and elevated fc_world_fog_level.


## 27.3 DT-BMK-05: Paired Log-vs-Physical-Residue Contradictions on Act 1 Nodes N-A1-02..06 (Prey 2017 Model, Status: implemented-unverified)


Inserts 4 deterministic paired silent clue objects across Zones 0 to 3 (Act 1 strictly zero-sapient, zero runtime LLM). Each pair pairs a written/digital archival record with contradicting physical remains, battery draw, or corrosion vector so players deduce systemic truth empirically without omniscient popups.


1. CLUE-PAIR-01 (N-A1-02, Zone 0 Crater / Pod Rim):
   Record (Digital Log): Cold-storage hatch manifest reports "SEAL_TEST_NOMINAL, 0.0 L condensate ingress, 0.42 Wh/day trickle draw."
   Physical Residue: Salt-ring evaporation crust inside the inner latch lip plus 2.84 Wh/day measured heater cycling draw (6.8x logged value), proving atmospheric moisture intrusion began long before wakeup.
   Redundancy Channels: Visual salt ring on assay, thermal power-meter delta, pH test strip shift.


2. CLUE-PAIR-02 (N-A1-03, Zone 1 Approach Cairn):
   Record (Carved Slate Tag): Outpost warning marker reads "DRY PASS, 12 MO CLEAR, NO RUNOFF" dated in shallow ochre tally notches.
   Physical Residue: Freshly scoured silt undercut beneath the timber stile, green copper-carbonate moss along the leeward stone face, and wet animal claw slides showing seasonal flash-flooding every 30 to 45 days.
   Redundancy Channels: Undercut scour geometry, moss oxidation tint, displaced hoof/claw track lines.


3. CLUE-PAIR-03 (N-A1-04, Zone 2 Hamlet Ruin Hearth):
   Record (Waxed Ration Inventory Jar): Clay ledger slip sealed inside dry pantry claims "32-DAY EMERGENCY RESERVE, DEPARTED UNDER CALM SKY, RETURN PLANNED."
   Physical Residue: Uncracked jars still full (zero departure rationing), hearth charcoal compacted beneath undisturbed dust (no hasty dousing water), and shallow 0.2 mm surface rust on interior iron hinges proving rapid, orderly abandonment only 0.5 to 35 years ago.
   Redundancy Channels: Full jar mass vs empty label claim, hinge rust depth assay, ash-bed compaction.


4. CLUE-PAIR-04 (N-A1-06, Zone 3 Split-Hull Conduit Trench):
   Record (Digital Telemetry Dump): Last hull relay packet reports "BUS_SHUTDOWN_CLEAN, 0.0 A fault current, SAFE FOR MANUAL ENTRY."
   Physical Residue: Carbonized arc-tracking scars across copper busbar insulators, melted PVC boot collar, and active 100 Hz induced hum measurable at <= 4.0 m (corroborating silent live backfeed after the packet logged shutdown).
   Redundancy Channels: Arc-scorch oxidation vector, inductive hum sensor delta, melted insulation residue.


Flag Binding (Flag_Ledger): clue_contradiction_pairs_logged (int, range 0 to 4, default 0, persists_across_loop) and residue_mismatch_verified (bool, default FALSE, persists_across_loop). Node bindings: N-A1-02, N-A1-03, N-A1-04, N-A1-06 (read downstream at N-A1-07/N-FC-02 to grant epistemic skepticism bonus).


Counterfactual Divergence Check:
- Path A (Player scans only written/digital records, skips residue assay): forensic_ledger_complete stays <= 0.50; enters N-A1-06 trusting false "SAFE" packet (takes avoidable arc-hazard warning penalty).
- Path B (Player corroborates >= 3 of 4 contradictions): clue_contradiction_pairs_logged >= 3 unlocks residue_mismatch_verified = TRUE, granting safe Faraday pre-check prompt before entering Zone 3 busbar trench.




# Section 28. Snapshot 150-15 Additions (DT-BMK-06, DT-BMK-09)


Status: implemented-unverified (queued for :25/:55 Independent Verifier ed3eeba3; producer session a98ed691-ebd8-47ee-aa42-cd95d9d7a157). Scope: pre-code only, Act 1 strictly zero sapients, zero runtime LLM, zero visuals or audio.


## 28.1 DT-BMK-06 (P1, Cluster D Narrative Slice): Pragmatic Misclassification ("Tool vs. Weapon") Protocol


Model Reference: Arrival (2016) pragmatic referent ambiguity during early first-contact demonstrations. Applies strictly to Act 2+ First Contact nodes (N-FC-01, N-FC-02, N-FC-03); Act 1 remains zero-sapient. Note: LANE-L Cluster E world-lore cross-ref slice remains queued pending MERGE-SPRINT-01 Lane L merge.


Flag Bindings (Flag_Ledger A77:I78):
- pragmatic_referent_class (enum: UNRESOLVED / TOOL_CONFIRMED / WEAPON_MISCLASSIFIED / DISAMBIGUATED, default UNRESOLVED, persists_across_loop). Writers: N-FC-01, N-FC-02, N-FC-03. Readers: N-FC-01, N-FC-02, N-FC-03, N-FC-04, N-FC-08, N-END-E1, N-END-E4.
- disambiguation_assay_steps (int, range 0 to 2, default 0, resets_on_loop). Writers: N-FC-01, N-FC-02, N-FC-03. Readers: N-FC-02, N-FC-03, N-FC-04.


Deterministic Referent Contexts (3):
1. REF-FC01-SPLINT (N-FC-01, Ravine Rescue): Raw demonstration of thermal foil clamp and rigid walking-staff splint while comm_stage <= 1. Default misread trigger: player approaches upright with active LEDs while fc_health_state == critical_injury (sets WEAPON_MISCLASSIFIED, trust_score -15, fc_rumor_tier +1, fail-forward to cautious standoff).
2. REF-FC02-CHIME (N-FC-02, Palisade Standoff): Controlled 12 J acoustic warning chime paired with copper-coil grounding rod. Default misread trigger: fc_power_balance == robot_visibly_damaged and fc_rumor_tier >= 2 without prior utility demo (sets WEAPON_MISCLASSIFIED, trust_score -15, fc_rumor_tier +1, routes cleanly to guarded watch).
3. REF-FC03-STAKE (N-FC-03, Boundary Market Gate): Driving a 0.4 MF/m^3 low-flux grounding stake with pry probe. Default misread trigger: demonstrating directly on faction timber or iron post without consent token (sets WEAPON_MISCLASSIFIED, bounty_tier +1 step capped, fail-forward to supervised escrow).


2-Step Disambiguation Assay (zero soft-locks):
- Step 1 (disambiguation_assay_steps = 1): Self-directed non-lethal utility demo on inert substrate (splinting broken wicker, ringing chime on dead stone, grounding scrap coil) at >= 3.0 m separation.
- Step 2 (disambiguation_assay_steps = 2): Passive drop-and-step-back transfer leaving the item unobstructed for >= 60 s. Converts WEAPON_MISCLASSIFIED -> DISAMBIGUATED (trust_score +10 recovery delta, prevents further rumor escalation). If performed before first misread, sets TOOL_CONFIRMED (trust_score +10, unlocks early comm_stage increment check).


Counterfactual Divergence Checks:
- Path A (Direct uncontextualized demo in N-FC-02 under rumor_tier >= 2): pragmatic_referent_class = WEAPON_MISCLASSIFIED, trust_score -15, fc_rumor_tier +1; player must clear 2-step assay in N-FC-03 or absorb guarded pricing in N-FC-04.
- Path B (2-step self-directed demo + passive transfer at >= 3.0 m): pragmatic_referent_class = TOOL_CONFIRMED, trust_score +10, zero rumor escalation, unlocks cooperative barter window in N-FC-04.


## 28.2 DT-BMK-09 (P2, Cluster D Narrative Slice): Modular Epilogue Convergence Slide Ledger

> **[CANONICAL SUPERSESSION NOTE - INTAKE-15-5]**: Superseded as a standalone EP-SLOT-01..06 schema by Section 38.1 (Unified Canonical EP-SLOT-01..06 Schema); retained for historical trace only (implemented_unverified, extra_builder_1, 2026-12-29; awaiting independent verifier closure).


Model Reference: Fallout: New Vegas modular slot-based epilogue architecture. Replaces combinatorial full-script endings with 6 deterministic, independently evaluated convergence slots executed across N-END-E1 to N-END-E4 after canonical ending precedence (E4 > E3 > E2 > E1, with SOLO_INTACT fallback when act_2_boundary_crossed == FALSE or solo route completes with zero surviving party companions).


Flag Bindings (Flag_Ledger A79:I80):
- epilogue_slots_resolved (int, range 0 to 6, default 0, resets_on_loop). Writers: N-END-E1, N-END-E2, N-END-E3, N-END-E4. Readers: N-END-E1, N-END-E2, N-END-E3, N-END-E4.
- epilogue_ending_variant (enum: UNRESOLVED / E1_DAMPED / E2_CONTAINED / E3_SHUNTED / E4_HYBRID / SOLO_INTACT, default UNRESOLVED, resets_on_loop). Writers: N-END-E1, N-END-E2, N-END-E3, N-END-E4. Readers: N-END-E1, N-END-E2, N-END-E3, N-END-E4.


Six Ordered Modular Slots (every slot has an explicit fallback string; zero dead combinations):
[SUPERSEDED by Sec 38.1 unified canonical EP-SLOT-01..06 schema; retained for historical trace]
1. EP-SLOT-01 (Core Ending & Zone 7B Outcome): Reads epilogue_ending_variant, z7b_survival_matrix_tier, z7b_rear_guard_role_lock. Fallback: SOLO_INTACT with automated Pod beacon shutdown.
2. EP-SLOT-02 (Pod Archive & Mana Compute Origin): Reads pod_archive_sovereignty, mana_compute_origin. Fallback: PREDECESSOR_SEEDED read-only archival summary.
3. EP-SLOT-03 (Predecessor Threads & Memory Prune Cost): Reads predecessor_threads_resolved, memory_prune_callback_state, grief_debt. Fallback: unrecovered predecessor loop (0 threads resolved).
4. EP-SLOT-04 (First Contact Pragmatic Legacy): Reads pragmatic_referent_class, comm_stage, trust_score, fc_imprint_ratio. Fallback: UNRESOLVED silent crossing record.
5. EP-SLOT-05 (Living Cast & Anchor Promotion Fate): Reads cast_depth_anchor_state, anchor_promotion_guard_state, regional_hope. Fallback: FALLBACK_GENERIC frontier rumor summary.
6. EP-SLOT-06 (Pioneer Seed & Bio-ISRU Horizon): Reads forensic_ledger_complete, seed_monopoly_status, kilopower_secured. Fallback: dormant cold-storage starter vial retained inside 20.0 kg nominal lockbox (1.4 kg inner vial).


Counterfactual Divergence Checks:
- Profile 1 (E4_HYBRID, TOOL_CONFIRMED, PLAYER_FULL, 4 predecessor threads, kilopower_secured=TRUE): resolves 6/6 slots with cooperative hybrid frontier epilogue.
- Profile 2 (SOLO_INTACT, UNRESOLVED, PREDECESSOR_SEEDED, 0 predecessor threads, kilopower_secured=FALSE): resolves 6/6 slots with strictly divergent archival solo epilogue across all 6/6 slots.




## 29. Snapshot 150-45 Narrative Queue Drain (v24, 2026-12-26, implemented-unverified)


### 29.1 DT-NAR-LOGS-01 (P1, Narrative): Act 1 Black-Box, PDA, and Abandoned-Site Log Breadcrumb Corpus


Model Reference: Subnautica PDA/log breadcrumb trail plus Skyrim readable in-world books and logs. Strictly zero sapient actors in Act 1; every entry is an unattended physical artifact, telemetry dump, paper ledger, or carved tally explaining the 0.5 to 35 year abandonment sequence across RUIN-01..09 and CAMP-01..07. Zero runtime LLM generation; all texts are deterministic authored stubs keyed to node traversal.


Flag Bindings (Flag_Ledger A81:I82):
- act1_log_breadcrumbs_read (int, range 0 to 16, default 0, persists_across_loop). Writers: N-A1-02, N-A1-04, N-A1-05, N-A1-06, N-A1-07, N-A1-08. Readers: N-A1-08, N-FC-01.
- abandonment_timeline_reconstructed (bool, TRUE / FALSE, default FALSE, persists_across_loop). Writers: N-A1-08. Readers: N-FC-01, N-FC-04.


Three Abandonment Eras (0.5 to 35 yr total span):
- Era A (Early, 0.5 to 3 yr ago): Acute acoustic/grid fault, sudden evacuation, intact seal wax, half-finished maintenance manifests.
- Era B (Mid, 4 to 14 yr ago): Organized salvage withdrawal, stripped copper relays, warning cairns, shifted toll routes.
- Era C (Late, 15 to 35 yr ago): Pre-incident settlement routines, baseline agricultural ledgers, uncorrupted telemetry baselines prior to drift onset.


RUIN-01..09 Breadcrumb Corpus (9 entries, reconciled 1-to-1 with canonical LANE-I and LANE-L site identities under GAP-FRIR-02):
1. RUIN-01 (Collapsed Relay Shrine, Zone 2, N-A1-02, Phase C, Era B, 12.0 yr): Fractured piezo-ceramic chime socket and pried Weir-Guild brass seal stub logging resonant relay overload.
2. RUIN-02 (Sealed Aqueduct Vault, Zone 2, N-A1-02, Phase A, Era C, 28.0 to 35.0 yr): Silt-sealed concrete apron sluice tablet recording falling static water tables prior to deliberate closure.
3. RUIN-03 (Kiln and Foundry Remnant, Zone 2, N-A1-04, Phase B, Era C, 14.0 to 24.0 yr): Refractory ceramic brick hearth tally ledger tracking iron-scarcity repairs before beehive dome collapse.
4. RUIN-04 (Observatory and Star-Chart Chamber, Zone 3 / LM-Z4-CAUSEWAY, N-A1-04, Phase B, Era C, 14.0 to 24.0 yr): Engraved lead orbital-inclination chart and watchman ink-log noting livestock refusal near the dry gully.
5. RUIN-05 (Quarantine and Boundary Watchpost, Zone 4, N-A1-05, Phase D, Era B, 3.0 to 9.0 yr): Dead copper trip-bell wire run and watch-shrine evacuation chalk-board missing one lantern bearer.
6. RUIN-06 (Flooded Conduit Cistern, Zone 3, N-A1-06, Phase C, Era B, 9.0 to 14.0 yr): Severed heavy-gauge copper grounding trunk tag and lead foil baffle wedge warning of wet-conduit arc hazard.
7. RUIN-07 (Multi-Room Buried Cistern-Keep, Zone 3 Late, N-A1-06, Phase C, Era B, 9.0 to 14.0 yr): Stainless filter screen manifest and salvage crew carbon-copy STOP-WORK note inside the subterranean intake vestibule.
8. RUIN-08 (Predecessor / Mars Wreck-Merged Ruin, Zone 3 Split Hull, N-A1-07, Phase D, Era B, 3.0 to 9.0 yr): 42-degree titanium keel section engineering plaque (cold-storage lockbox 20.0 kg nominal, 1.4 kg inner vial) and wax-coated compass-drift notebook.
9. RUIN-09 (Abandoned Fungal-Overrun Greenhouse and Terrace Hamlet, Zone 2 Mid, N-A1-08, Phase E, Era A, 0.5 to 3.0 yr): Jammed metallic moisture sump valve tag and final-departure dispatch slip warning couriers away from the lee basin.


CAMP-01..07 Breadcrumb Corpus (7 entries, reconciled 1-to-1 with canonical LANE-I and LANE-L site identities under GAP-FRIR-02, completing the 16-log set):
10. CAMP-01 (Abandoned Scout Bivouac, Act 1, N-A1-02, Phase A, Era C, 24.0 to 35.0 yr): Dry shale lean-to tin-plate scratch note marking wind-direction reversal beside a degraded chemical flare tube.
11. CAMP-02 (Mob-Occupied Scavenger Den, Act 1, N-A1-04, Phase B, Era C, 14.0 to 24.0 yr): Expanded limestone cave tool-handle tally noting early spring-water clarity and uncorroded iron nails.
12. CAMP-03 (Hunter Blind and Trapline, Act 1/2 OPT, N-A1-05, Phase B, Era C, 14.0 to 24.0 yr): Woven willow blind axe-notched stake and frayed chime-post tag recording sprung deadfall logs.
13. CAMP-04 (Damaged Precursor Drop-Camp Capsule 01, Zone 1 Early, N-A1-05, Phase C, Era B, 9.0 to 14.0 yr; canonical CAMP_REGISTRY['CAMP-04']): Fractured entry heat-shield diagnostic strip beside a 0.0 V battery rack and sheared antenna stub.
14. CAMP-05 (Player-Buildable FOB / Charging Halt, Act 1/2 CORE, N-A1-06, dynamic player state, Era A): 4 m x 4 m stone-bordered cleared dirt pad carrying a roll-out grounding-mat stencil sheet and chalked baseline 0.0 A charge-log slate.
15. CAMP-06 (Roadside Winch and Repair Depot, Act 1/2 OPT, N-A1-07, Phase D, Era B, 3.0 to 9.0 yr): Congealed tallow winch-gear stub beside snapped braided rawhide rope and jammed iron axle wedges.
16. CAMP-07 (Willow-Bend Caravan Stop, Zone 5, Act 2+ ONLY living state, N-A2-01, Era A; gated by act_2_boundary_crossed == true): Fortified ditch courier bench holding chalked SC/BM barter rates and empty wax-sealed satchel tubes (ART-LAG-01..03). Never instantiated in Act 1 (Zones 0 to 4).

Diegetic Entry Registry (GAP-SUBN-03 + GAP-FRIR-02, unique 16-entry canonical corpus index):
| Index | Entry ID | Site ID | Canonical Archetype (LANE-I Parity) | Node | Phase / Era | Elapsed Span | Artifact Medium |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | DB-01 | RUIN-01 | Collapsed Relay Shrine (Zone 2) | N-A1-02 | Phase C / Era B | 12.0 yr | Piezo-ceramic socket and brass seal stub |
| 2 | DB-02 | RUIN-02 | Sealed Aqueduct Vault (Zone 2) | N-A1-02 | Phase A / Era C | 28.0 to 35.0 yr | Silt-sealed sluice tablet |
| 3 | DB-03 | RUIN-03 | Kiln and Foundry Remnant (Zone 2) | N-A1-04 | Phase B / Era C | 14.0 to 24.0 yr | Refractory hearth tally ledger |
| 4 | DB-04 | RUIN-04 | Observatory and Star-Chart Chamber (Zone 3 / LM-Z4-CAUSEWAY) | N-A1-04 | Phase B / Era C | 14.0 to 24.0 yr | Lead orbital chart and watchman ink-log |
| 5 | DB-05 | RUIN-05 | Quarantine and Boundary Watchpost (Zone 4) | N-A1-05 | Phase D / Era B | 3.0 to 9.0 yr | Trip-bell wire and evacuation chalk-board |
| 6 | DB-06 | RUIN-06 | Flooded Conduit Cistern (Zone 3) | N-A1-06 | Phase C / Era B | 9.0 to 14.0 yr | Grounding trunk tag and lead baffle wedge |
| 7 | DB-07 | RUIN-07 | Multi-Room Buried Cistern-Keep (Zone 3 Late) | N-A1-06 | Phase C / Era B | 9.0 to 14.0 yr | Filter screen manifest and STOP-WORK note |
| 8 | DB-08 | RUIN-08 | Predecessor / Mars Wreck-Merged Ruin (Zone 3 Split Hull) | N-A1-07 | Phase D / Era B | 3.0 to 9.0 yr | Titanium keel plaque and compass-drift notebook |
| 9 | DB-09 | RUIN-09 | Abandoned Fungal-Overrun Greenhouse and Terrace Hamlet (Zone 2 Mid) | N-A1-08 | Phase E / Era A | 0.5 to 3.0 yr | Sump valve tag and final-departure slip |
| 10 | DB-10 | CAMP-01 | Abandoned Scout Bivouac (Act 1) | N-A1-02 | Phase A / Era C | 24.0 to 35.0 yr | Flare tube and tin-plate scratch note |
| 11 | DB-11 | CAMP-02 | Mob-Occupied Scavenger Den (Act 1) | N-A1-04 | Phase B / Era C | 14.0 to 24.0 yr | Tool-handle tally note |
| 12 | DB-12 | CAMP-03 | Hunter Blind and Trapline (Act 1/2 OPT) | N-A1-05 | Phase B / Era C | 14.0 to 24.0 yr | Axe-notched stake and chime-post tag |
| 13 | DB-13 | CAMP-04 | Damaged Precursor Drop-Camp Capsule 01 (Zone 1 Early) | N-A1-05 | Phase C / Era B | 9.0 to 14.0 yr | Heat-shield diagnostic strip |
| 14 | DB-14 | CAMP-05 | Player-Buildable FOB / Charging Halt (Act 1/2 CORE) | N-A1-06 | Dynamic / Era A | 0.0 yr (player state) | Grounding-mat stencil and charge-log slate |
| 15 | DB-15 | CAMP-06 | Roadside Winch and Repair Depot (Act 1/2 OPT) | N-A1-07 | Phase D / Era B | 3.0 to 9.0 yr | Winch-gear stub and snapped rawhide tag |
| 16 | DB-16 | CAMP-07 | Willow-Bend Caravan Stop (Zone 5, Act 2+ ONLY) | N-A2-01 | Living / Era A | Active (Act 2+) | Barter slate and courier satchel tubes |


Reconstruction Trigger and Counterfactual Divergence:
- If player reads at least 1 Era A log, 1 Era B log, and 1 Era C log before crossing N-A1-08, abandonment_timeline_reconstructed = TRUE.
- Path A (abandonment_timeline_reconstructed == TRUE): In N-FC-01 and N-FC-04, player unlocks structured timeline-corroboration dialogue tokens (non-LLM enum menu), lowering initial rumor confusion and reducing N-FC-04 briefing friction.
- Path B (abandonment_timeline_reconstructed == FALSE): Player enters Act 2 with fragmented impressions only; no softlock, but N-FC-04 requires an extra verification step before granting Academy archive access.


### 29.2 DT-WLD-FQUEST-01 (P2, Narrative): Act 2 Faction, Religious Order, Scribal Order, and Rune-Guild Questline Spines

> **[CANONICAL SUPERSESSION NOTE - INTAKE-15-10]**: Superseded as a standalone spine list by Section 38.3 / Section 37.7 (`PROP-QUEST-01`). Legacy institutional subtitles below map 1-to-1 to the single canonical 4-spine set: Spine 1 -> `QST-FCT-TALLY` (`NPC_BRAMWELL_HOLT`), Spine 2 -> `QST-FCT-KILN` (`NPC_TOMA_REED`), Spine 3 -> `QST-FCT-ARCHIVE` (`NPC_LYREN_ORLOV`), Spine 4 -> `QST-FCT-WARDEN` (`NPC_DARIK_VANCE`). Zero competing faction-spine sets remain active.



Model Reference: Skyrim modular faction and guild questline spines adapted to Dormant Thread deterministic state flags and zero runtime LLM. Covers four core Act 2 institutional arcs with explicit entry gate, 3 to 5 beats, conflict fork, failure state, and unavailable-actor fallback.


Flag Bindings (Flag_Ledger A83:I84):
- faction_quest_tier_civil (enum: UNSTARTED / ENTRY / FORK_A / FORK_B / FAILED / RESOLVED, default UNSTARTED, resets_on_loop). Writers: N-S1-01, N-S3-01. Readers: N-S1-02, N-RR-02.
- faction_quest_tier_scholar (enum: UNSTARTED / ENTRY / FORK_A / FORK_B / FAILED / RESOLVED, default UNSTARTED, resets_on_loop). Writers: N-S4-01, N-S4-02. Readers: N-S1-02, N-SB-03.


Spine 1: Frontier Civic Guild (Merchant Charter Arc, N-S1-01 to N-RR-02):
- Entry Gate: act_2_boundary_crossed == TRUE and trust_score >= 0.
- Beats: (1) Audit disputed toll ledger at bridge desk; (2) Escort or vouch for copper salvage weight manifest; (3) Confront canal broker over monopoly tariff; (4) Deliver signed charter copy to magistrate court.
- Conflict Fork: FORK_A (Charter Transparency: exposes bribe, opens public stall rates, lowers broker favor) vs. FORK_B (Broker Compact: preserves fast supply line at +15% tariff surcharge).
- Failure State: Tampered ledger submitted without backup witness sets faction_quest_tier_civil = FAILED, imposing temporary bond fee on Guild City trading.
- Unavailable-Actor Fallback: If primary broker is dead/exiled (per fc_return_state), charter dispute transfers automatically to acting deputy clerk with identical flag writes.


Spine 2: Valley Religious Order (Bell-Hearth Priesthood Arc, N-S3-01 to N-S1-02):
- Entry Gate: act_2_boundary_crossed == TRUE and regional_hope >= 10 (or relief ration delivered).
- Beats: (1) Gather uncorroded shrine bell shards from border cairn; (2) Interview two dissenting novice wardens on liturgical drought rites; (3) Resolve sanctuary grain allocation between refugee camp and temple cellar.
- Conflict Fork: FORK_A (Open Granary Reform: lowers short-term temple authority, boosts regional_hope and camp trust) vs. FORK_B (Orthodox Reserve: retains seed-stock discipline, slows camp recovery).
- Failure State: Refusing mediation during shortage escalates camp schism, locking sanctuary fast-rest until Act 3 reset.
- Unavailable-Actor Fallback: Unattended shrine brazier serves as deterministic drop-box node if senior priest is displaced.


Spine 3: Scribal and Library Order (Canon Verification Arc, N-S4-01 to N-SB-03):
- Entry Gate: act1_log_breadcrumbs_read >= 3 or N-FC-04 reached.
- Beats: (1) Authenticate Era C ledger fragment against archive watermark plate; (2) Cross-index two conflicting ruin survey maps; (3) Copy redacted keel-bay appendix under ink-quota timer; (4) Submit verified codex to Archivist council.
- Conflict Fork: FORK_A (Full Public Copy: risks panic and rumor bump, speeds Academy collaboration) vs. FORK_B (Restricted Vault Seal: suppresses rumor spike, limits public tech-literacy gains).
- Failure State: Water-damaged or unverified copy stalls archive clearance at ENTRY until a second clean fragment is retrieved.
- Unavailable-Actor Fallback: Locked brass lectern accepts physical wax-stamped copies for delayed automated grading.


Spine 4: Rune-Guild Practical Circle (Containment Assay Arc, N-S4-02 to N-S1-02):
- Entry Gate: pragmatic_referent_class != WEAPON_MISCLASSIFIED (or assay cleared in N-FC-03).
- Beats: (1) Calibrate grounding-rod spacing on inert courtyard stone; (2) Log anomalous thermal bleed during low-load rune cast; (3) Repair cracked containment baffle with salvaged strap; (4) Certify safe casting envelope for outer hamlet wards.
- Conflict Fork: FORK_A (Conservative Load Cap: longer cooldowns, zero collateral scorch drift) vs. FORK_B (Overclocked Yield: faster utility casting, measurable waste-heat bleed feeding Zone 0 instability).
- Failure State: Unshielded test cast fractures guild baffle, forcing a mandatory cooldown window and fee.
- Unavailable-Actor Fallback: Written bench-checklist plate enables solo self-certification at the courtyard rig.


### 29.3 DT-BMK-08 (P2, Cluster D Narrative/Cross-Slice): Myth-to-Subsystem Taxonomy and Conservation Flaw


Model Reference: Horizon Zero Dawn (folk myth mapped cleanly onto underlying engineering subsystems) plus Fullmetal Alchemist: Brotherhood (underlying thermodynamic conservation law with a systemic loophole exploited by legacy infrastructure). Grounded in merged LANE-L-FIRST-CONTACT-SEEDBANK-CULTURE (retired-drive-doc).


Flag Bindings (Flag_Ledger A85:I86):
- myth_subsystem_mappings_verified (int, range 0 to 4, default 0, persists_across_loop). Writers: N-A1-06, N-S4-02. Readers: N-S1-02, N-S4-02.
- conservation_flaw_acknowledged (bool, TRUE / FALSE, default FALSE, persists_across_loop). Writers: N-A1-07, N-S4-02. Readers: N-S2-03, N-S4-02.


Four Myth-to-Subsystem Mappings (strictly grounded in pre-code design):
1. "Iron Breath of the Hollow": Folk term for Pod thermal exhaust vent cycling and acoustic louver purge inside Zone 3 Split Hull (RUIN-06).
2. "The Salt-Binding Oath": Religious taboo against dumping brine or wet slag near stone pylons; physically prevents electrolytic corrosion of buried copper grounding straps.
3. "Sky-Seed Tithe": Guild fable of sleeping star-grain locked inside a "twenty-stone iron heart"; maps directly to the nominal 20.0 kg cold-storage lockbox (1.4 kg inner vial) governed by LANE-L parity.
4. "Whispering Ash": Scout rumor of ghosts singing inside dry gullies; maps to low-frequency inductive hum across unshielded buried relay trunks before magnetic drift trips.


Conservation Flaw (FMA: Brotherhood Equivalent-Exchange Loophole):
- Every cast rune draws apparent energy locally while rejecting unbudgeted waste heat and micro-mass drift through the buried grid into the Zone 0 Pod sink.
- Apparent local "free efficiency" in Act 2 guild circles (FORK_B Overclocked Yield) is actually deferred thermodynamic debt exported silently to Zone 7B Caldera.
- Player discovery condition: Pairing RUIN-07/RUIN-08 keel telemetry with N-S4-02 guild thermal-bleed log flips conservation_flaw_acknowledged = TRUE.


Counterfactual Divergence Checks:
- Path A (conservation_flaw_acknowledged == TRUE, myth_subsystem_mappings_verified >= 3): Unlocks informed engineering negotiation option in N-S1-02 and N-S2-03, explicitly framing containment vs. shunt tradeoffs using factual subsystem terms.
- Path B (conservation_flaw_acknowledged == FALSE): Player proceeds under local folk assumptions only; endings remain reachable with zero softlock, but Zone 7B thermal drift arrives unpredicted in N-S2-03.




## 30. Snapshot 150-45b Narrative Queue Drain (v25, 2026-12-26, implemented-unverified)


### 30.1 DT-END-DEPTH-01 (P1, Iterative Pass 1, Narrative Slice): Act 3 Ending Anti-Facade Audit and Redesign


Sync Note: Aligns verbatim with Systems slice in LANE-A v17 Section 16 (retired-drive-doc). Resolves DT-SEAM-S6-01 (disjoint teaching_balance bands: E2 <= -40, E1 [-39, +39], E3 >= +40; explicit STALEMATE_FALLBACK ending) and enforces the Anti-Facade Ending Gate so every ending diverges substantively in who survives, which polity/order endures, and permanent hardware/memory/magic legacy.


Flag Bindings (Flag_Ledger A87:I88):
- ending_capability_vector_id (enum: E1_DAMPED / E2_CONTAINED / E3_SHUNTED / E4_HYBRID / SOLO_INTACT / ABORT_SCUTTLE / STALEMATE_FALLBACK, default STALEMATE_FALLBACK, resets_on_loop). Writers: N-END-E1, N-END-E2, N-END-E3, N-END-E4. Readers: N-END-E1, N-END-E2, N-END-E3, N-END-E4.
- stalemate_fallback_triggered (bool, TRUE / FALSE, default FALSE, resets_on_loop). Writers: N-END-E1, N-END-E2. Readers: N-END-E1, N-END-E2.


Seven Pairwise-Distinct Narrative Consequence Outcomes:
1. E1_DAMPED (teaching_balance in [-39, +39], Pod 50%, Memory 75%): Moderate regional equilibrium; Weir-Guild Republic survives on metered quotas; named Anchor Cast survives with cautious truce; local relay network remains isolated per valley.
2. E2_CONTAINED (teaching_balance <= -40, Pod 25%, Memory 60%): Sealed vault orthodoxy; Collegiate Archive locks technical codices; outlaw rune cells driven underground; outer hamlets absorb higher winter ration strain.
3. E3_SHUNTED (teaching_balance >= +40, Pod 85%, Memory 45%): High-output frontier expansion; Red-Ford Marcher Principality forced into supply détente; accelerated memory prune cost leaves named companions with partial recognition gaps.
4. E4_HYBRID (teaching_balance disjoint gate + hybrid accord, Pod 100%, Memory 90%): Cooperative mesh governance; Outer Freeholds gain equal council weight; Zone 7B thermal penalty governed by LANE-B Section 15.1 (e4_thermal_penalty_delta = 450 bps/tick).
5. SOLO_INTACT (act_2_boundary_crossed == FALSE or zero surviving party, Pod 100%, Memory 100%): Dormant beacon retained; zero sapient diplomatic legacy; pristine archival solo record.
6. ABORT_SCUTTLE (emergency Zone 7B scuttle, Pod 10%, Memory 40%): Fractured manual recovery; temporary loss of automated beacons; frontier guilds revert to unassisted salvage routines.
7. STALEMATE_FALLBACK (compound gate miss, Pod 40%, Memory 50%): Anti-softlock fallback; read-only standby beacon holds Zone 7B steady while polities remain locked in cold stalemate until next loop.


Counterfactual Divergence Checks:
- Path A (teaching_balance = +40, hybrid flags FALSE): Routes deterministically to E3_SHUNTED (never silently masked by E1).
- Path B (teaching_balance = 0, compound gate fail): Routes deterministically to STALEMATE_FALLBACK with stalemate_fallback_triggered = TRUE (zero dead-end crash).


Proposed Pass 2 next_pass_scope: Playtest and counterfactual edge-case stress testing of degenerate golden-ending paths and single-check collapse across all 7 ending outcomes.


### 30.2 DT-WLD-SIDEARC-01 (P1, Iterative Pass 1, Narrative): Major Optional Skyrim-Scale Non-Main-Quest Arcs


Two multi-act, Zone-7B-independent optional narrative arcs running on the shared world clock (progress or collapse off-screen if ignored). Zero runtime LLM; deterministic flag progression; unavailable-actor fallbacks enforced.


Flag Bindings (Flag_Ledger A89:I90):
- sidearc_aqueduct_charter_state (enum: UNSTARTED / ACT2_DISPUTE / ACT3_CONCLUDED / COLLAPSED_OFFSCREEN, default UNSTARTED, resets_on_loop). Writers: N-S1-02, N-S3-01. Readers: N-END-E1, N-END-E4.
- sidearc_scriptorium_schism_state (enum: UNSTARTED / ACT2_SCHISM / ACT3_REFORMED / SEALED_OFFSCREEN, default UNSTARTED, resets_on_loop). Writers: N-S4-02, N-FC-04. Readers: N-END-E2, N-END-E3.


Optional Arc 1: The Lost Aqueduct Charter (Multi-Act, N-S3-01 to N-S1-02, Epilogue Feed to E1/E4):
- Premise: Recovering the missing Era C basin water-right charter separating Weir-Guild Republic canal tolls from Outer Freeholds gravity irrigation.
- Act 2 Beats: (1) Recover sealed brass tube from RUIN-02 silt chamber; (2) Authenticate surveyor tally marks against TOWN-05 bridge weights; (3) Mediate emergency drought standoff at SITE_Z5_SLUICE_POST.
- Act 3 Resolution: Present charter before council (ACT3_CONCLUDED, cuts cross-subsidy conflict and lowers winter unrest), OR ignore until off-screen silt breach triggers COLLAPSED_OFFSCREEN (flooded causeway tolls spike).
- Unavailable-Actor Fallback: Deputy water-clerk or unattended sluice registry chest accepts the stamped brass tube.


Optional Arc 2: The Silent Scriptorium Schism (Multi-Act, N-FC-04 to N-S4-02, Epilogue Feed to E2/E3):
- Premise: An internal split inside the Collegiate Archive of Oren-Keld (TOWN-03) between Orthodox Keepers (seal pre-incident warnings) and Vernacular Translators (publish field repair sheets for frontier hamlets).
- Act 2 Beats: (1) Rescue water-stained watermark plates from RUIN-04; (2) Reconcile conflicting High Archive Script copies of keel bay 3 warnings; (3) Break deadlock during public disputation in TOWN-03.
- Act 3 Resolution: Ratify shared translation charter (ACT3_REFORMED, speeds Act 3 engineering consensus), OR ignore until Orthodox faction locks vaults (SEALED_OFFSCREEN, raises codex access friction).
- Unavailable-Actor Fallback: Locked brass lectern accepts verified physical copies for automated archive grading.


Proposed Pass 2 next_pass_scope: Cross-arc collision modeling when a player completes two opposing optional arcs or ignores both while the background world clock advances.


### 30.3 DT-NAR-LOGS-01-P2 (P1, Iterative Pass 2, Narrative): Cross-Site Contradictions, Red Herrings, and Forensic Triangulation


Builds directly on Pass 1 (Section 29.1, 16-entry corpus across RUIN-01..09 and CAMP-01..07). Strictly zero-sapient Act 1; every contradiction is resolvable by physical residue, ink aging, or timestamp comparison.


Flag Bindings (Flag_Ledger A91:I92):
- act1_log_contradictions_resolved (int, range 0 to 4, default 0, persists_across_loop). Writers: N-A1-04, N-A1-06, N-A1-07. Readers: N-A1-08, N-FC-04.
- act1_red_herring_eliminated (int, range 0 to 3, default 0, persists_across_loop). Writers: N-A1-04, N-A1-06. Readers: N-A1-08, N-FC-04.


Four Forensic Contradiction Pairs (Physical Cross-Checks):
1. Pair C1 (RUIN-03 vs. RUIN-04, N-A1-04): Grain-store ledger lists a 28 yr harvest bump during a claimed "blight year" recorded on the watchman ink-log; ash stratification proves localized dry-lightning burn rather than basin-wide famine.
2. Pair C2 (RUIN-06 vs. RUIN-07, N-A1-06): Bulkhead plaque states keel bay 3 grounding straps remained factory-sealed, contradicting the salvage carbon-copy STOP-WORK manifest; stripped bolt threads confirm unlogged mid-era salvage (11 yr ago).
3. Pair C3 (RUIN-08 vs. CAMP-06, N-A1-07): Surveyor compass notes attribute needle drift to ore deposits, contradicting wet-mule corona logs; buried relay hum frequency confirms inductive leakage.
4. Pair C4 (RUIN-01 vs. CAMP-01, N-A1-04): Black-box seismic timestamps predate the evacuation flare scratch-note by 6 hours, establishing ordered sensor warning before sudden departure.


Three Intentional Red Herrings (Deterministically Eliminable):
1. RH-01 (RUIN-05 chalk headcount): Missing "lantern bearer" tally turns out to be a rotated night-watch shift name crossed out on the reverse slab.
2. RH-02 (CAMP-03 notched stone): Three carved rings look like ritual markers but match exact axle-hub spacing from broken timber wagons.
3. RH-03 (RUIN-09 damp wax seal): Unbroken guild stamp looks intact from the front, but underside pry-chips prove non-forced moisture swelling rather than forced breach.


Counterfactual Divergence Check:
- Resolving >= 3 contradictions AND eliminating >= 2 red herrings before crossing N-A1-08 unlocks the corroborated forensic dossier token at N-FC-04, bypassing the initial skeptical briefing penalty.


Proposed Pass 3 next_pass_scope: Forensic cross-referencing linking Act 1 contradicted timestamps directly to Act 2 Collegiate Archive watermark forgery disputes in TOWN-03.




## 31. Section 31 (LANE-K v26, Snapshot 151-45): Narrative Iterative Pass 2 Pack (DT-WLD-CAST-01-P2, DT-BMK-02-P2, DT-BMK-06-P2)
Status: implemented-unverified (producer=:15/:45 Narrative and Node Graph Specialist; awaiting :25/:55 Independent Verifier ed3eeba3). Zero runtime LLM; Act 1 strictly zero-sapient direct contact; zero art, audio, or production code.


### 31.1 DT-WLD-CAST-01-P2 (P1, iterative Pass 2): Cross-Cast Conflict Triangles, Rumor Propagation, and Surrogate Escalation
Builds on DT-WLD-CAST-01 (closed-verified S150-25, 15/15 personas and 6/6 Tier 1 HTN bindings ANCHOR-00..05).
Flag Schema (synced to Flag_Ledger rows 93..94):
- cast_conflict_triangle_state (enum: DORMANT, TENSION_OPEN, MEDIATED, FRACTURED; default DORMANT; Loop_Reset_Partition: resets_on_loop). Writers: N-FC-02, N-S1-01, N-S3-01. Readers: N-S4-03, N-END-E1, N-END-E3.
- rumor_hop_decay_tier (int, range 0 to 3, default 0, resets_on_loop). Writers: N-FC-03, N-S2-03. Readers: N-S3-01, N-FC-08.


Three Authored Cross-Cast Conflict Triangles (Act 2+ Only, ANCHOR-00..05):
1. Triangle T1 (Water-Board Debt vs. Flood Safety): Guild Broker Harren [SUPERSEDED by Sec 38.2] (ANCHOR-00, TOWN-02) presses for toll-quota increases; Parish Warden Maren (ANCHOR-02, TOWN-04) withholds timber sluice crews; Collegiate Clerk Ivar [SUPERSEDED by Sec 38.2] (ANCHOR-01, TOWN-03) holds the watermarked keur plate proving the 26-year drawdown discrepancy. Unavailable-actor fallback: if Harren [SUPERSEDED by Sec 38.2] is dead or absent, Deputy Scribe Olla executes automated tariff notices without discretionary relief.
2. Triangle T2 (Sealed Manuals vs. Frontier Repair): Archivist Tamsin [SUPERSEDED by Sec 38.2] (ANCHOR-03, TOWN-03) locks rune-bleed repair codices; Practical Circle Smith Bram [SUPERSEDED by Sec 38.2] (ANCHOR-04, CAMP/TOWN-02 border) reverse-engineers jury-rigged shunts; Watch Captain Doren [SUPERSEDED by Sec 38.2] (ANCHOR-05, REGION_CONTESTED_MARCH) confiscates contraband wire under Red-Ford standoff orders. Unavailable-actor fallback: if Tamsin [SUPERSEDED by Sec 38.2] is unavailable, restricted stacks default to triple-seal warden review (+2 day latency).
3. Triangle T3 (Outer Salvage vs. Shrine Taboo): Bell-Hearth Sexton Nera [SUPERSEDED by Sec 38.2] defends abandoned shrine stones against unlicensed salvagers; Bram [SUPERSEDED by Sec 38.2] values copper grounding straps for emergency relay repair; Harren [SUPERSEDED by Sec 38.2] quietly buys stripped wire at +15 percent haircut (matching DT-WLD-GEO-01 barter parity).


Deterministic Rumor Hop Decay Rule (Zero Runtime LLM):
- Tier 0 (Direct Witness): exact actor ID and numeric discrepancy preserved.
- Tier 1 (Same-Polity Relay): polity tag preserved; exact numeric delta rounded to +/-10 percent band.
- Tier 2 (Cross-Polity Market): motive inverted or exaggerated; triggers Red-check skepticism gate at N-S3-01.
- Tier 3 (March-Cant Border Drift): creates false accusation token unless player counters with physical Act 1 forensic dossier (DT-NAR-LOGS-01-P2).


Counterfactual Divergence Checks:
- Check 1: Mediating T1 in favor of Maren lowers TOWN-04 unrest and grants emergency timber barge routing before N-S4-03; backing Harren [SUPERSEDED by Sec 38.2] triggers +20 percent toll surcharge and forces Red-Ford smuggler detour.
- Check 2: Ignoring T2 until rumor_hop_decay_tier >= 2 causes Doren [SUPERSEDED by Sec 38.2] to impound Bram's [SUPERSEDED by Sec 38.2] workshop, removing the jury-rigged thermal shunt option prior to Act 3.
F-S174-01 Reconciliation Note (RECON-2026-12-27): All retired or alias-normalized Conflict Triangle names ("Harren", "Tamsin", "Ivar", "Doren", "Nera", and bare "Bram") are tagged [SUPERSEDED by Sec 38.2] and governed by RETIRED_NPC_NAMES in dormant_thread_ssot.py.


Proposed Pass 3 next_pass_scope: Model second-order grief, succession, and faction leadership replacement beats across all 15 personas when 2 or more ANCHOR-00..05 actors die or defect simultaneously in late Act 2.


### 31.2 DT-BMK-02-P2 (P1, iterative Pass 2): Narrative Pacing, Emotional-Beat Compression, and Mid-Act 2 Recovery Beats
Flag Schema (synced to Flag_Ledger rows 95..96):
- act2_pacing_recovery_beats_completed (int, range 0 to 3, default 0, resets_on_loop). Writers: N-FC-04, N-S2-03, N-S3-01. Readers: N-S4-03, N-END-E4.
- compression_fatigue_flag (bool, default false, resets_on_loop). Writers: N-S1-01, N-S3-01. Readers: N-S4-03.


Three Non-Urgent Mid-Act 2 Quiet/Recovery Beats (Preventing Checklist Fatigue):
1. Beat R1 (N-FC-04, Dusk Weir Tea / Silent Maintenance): After First Contact translation pressure, a non-timed hearth-side scene lets the player compare three physical Act 1 tokens (chalk shift tally, wet-well slate chip, intact brass washer) with zero faction rep gain or loss.
2. Beat R2 (N-S2-03, Flood-Watch Night on the Lower Pound): Quiet observational beat following canal drawdown tension; surfaces subtle environmental audio/text cues of seasonal shift (DT-WLD-CYCLE-01-P2) and optional companion memory exchange with zero mandatory quest marker.
3. Beat R3 (N-S3-01, Closed-Stack Lantern Reading): Unhurried solo reading interval in TOWN-03 stacks revealing marginalia penned by pre-abandonment clerks (linking directly to Y-26 keur dispute in LANE-L DT-WLD-CHRON-01) before high-stakes Act 3 commitment.


Compression Gate and Counterfactual Divergence Checks:
- If the player completes 3 consecutive high-tension political nodes without triggering at least 1 recovery beat, compression_fatigue_flag flips true, narrowing diplomatic White-check leeway by 1 step at N-S4-03 until any recovery beat or camp rest executes.
- Counterfactual Check 1: Completing R1..R3 unlocks the quiet-reflection ending epilogue paragraph across E1..E4 and clears compression_fatigue_flag.
- Counterfactual Check 2: Skipping all three recovery beats preserves full speed-run reachability (zero soft-lock) while triggering brisk, clipped institutional dialogue during N-S4-03 council scenes.


Proposed Pass 3 next_pass_scope: Audit Act 1-to-Act 2 transition pacing across zero-sapient exploration sprints vs. instant First Contact speed-runs, adding deterministic breath-beat hooks for early-arrival players.


### 31.3 DT-BMK-06-P2 (P1, iterative Pass 2): Cluster D/E Cross-Lane First Contact and Aftermath Ripple Bindings
Anchors Cluster D narrative (LANE-K) directly to Cluster E worldbuilding in living LANE-L (DT-WLD-GEO-01 closed-verified S151-25; DT-WLD-CHRON-01 implemented-unverified S151-35).
Flag Schema (synced to Flag_Ledger rows 97..98):
- first_contact_polity_first_seen (enum: NONE, WEIR_GUILD, COLLEGIATE_ARCHIVE, OUTER_FREEHOLDS, RED_FORD_MARCH; default NONE; persists_across_loop). Writers: N-FC-01, N-FC-02. Readers: N-FC-08, N-S3-01, N-END-E1, N-END-E2.
- cross_lane_aftermath_ripple_tier (int, range 0 to 3, default 0, persists_across_loop). Writers: N-FC-08, N-S4-03. Readers: N-END-E1, N-END-E2, N-END-E3, N-END-E4.


Four Deterministic First-Contact Polity Entry Bindings:
1. WEIR_GUILD (TOWN-02): Recognizes CT/BM/SC coinage parity immediately; locks player into toll-registry ledger visibility; +1 broker trust, -1 Outer Freeholds initial trust.
2. COLLEGIATE_ARCHIVE (TOWN-03): Grants High Archive Script lexical index access immediately; triggers watermarked keur-plate inspection beat referencing Y-71 founding date (LANE-L DT-WLD-CHRON-01).
3. OUTER_FREEHOLDS (TOWN-04): Grants seasonal schouw mutual-defense shelter and barter-rate copper parity; flags player as suspicious to Weir-Guild toll inspectors.
4. RED_FORD_MARCH (Contested Causeway): Triggers March-Cant +1 comm_stage translation lag on first crossing until decoded (exact parity with LANE-L DT-WLD-GEO-01); enables dry-season salt caravan smuggling route.


Counterfactual Divergence Checks:
- Check 1: Making First Contact with RED_FORD_MARCH first permanently records first_contact_polity_first_seen=RED_FORD_MARCH across loop echo logs and forces an armed escrow encounter on the first TOWN-02 bridge crossing.
- Check 2: Reaching cross_lane_aftermath_ripple_tier >= 2 before N-END-E1..E4 shifts ending aftermath text across all four polities based on which border customs rule was broken or preserved.
- Zero sapient direct contact in Act 1 preserved (all four polity bindings fire strictly on or after N-FC-01).


Proposed Pass 3 next_pass_scope: Stress-test multi-loop echo contradictions when first_contact_polity_first_seen differs between loop N-1 and loop N, ensuring archival clerk dialogue never leaks unvisited polity lore.




# Section 32: Act 2 Institutional Questlines, Myth-to-Subsystem Pass 2, and Religious Shrine Bindings (v27, Snapshot 151-45b)


Status: implemented-unverified (queued for :25/:55 Independent Verifier ed3eeba3; producer session :15/:45 Narrative and Node Graph Specialist). Strict Act 1 zero-sapient direct contact preserved; zero runtime LLM; pre-code only; zero visual or audio assets (G-SCOPE-01). Cross-lane anchors: LANE-L DT-WLD-GEO-01, DT-WLD-CHRON-01, DT-WLD-RELIG-01 (retired-drive-doc), merged LANE-F ECO-Z2-01/ECO-Z5-01 (retired-drive-doc), and Storyline Node Graph Flag_Ledger A99:I104 (total flags synced from 97 to 103).


## 32.1 DT-WLD-FQUEST-01-P2: Dialogue Tokens, ANCHOR Bindings, and Schism Sanctions (P2, Iterative Pass 2)

> **[CANONICAL SUPERSESSION NOTE - INTAKE-15-10]**: Extends legacy labels solely as historical subtitles for the single canonical 4-spine set in Section 38.3 / Section 37.7 (`PROP-QUEST-01`: `QST-FCT-TALLY`, `QST-FCT-KILN`, `QST-FCT-ARCHIVE`, `QST-FCT-WARDEN`).



Extends DT-WLD-FQUEST-01 (LANE-K v24 Sec 29.2) with deterministic dialogue tokens, named cast bindings (DT-WLD-CAST-01 ANCHOR-00..05), unavailable-actor surrogate fallbacks, and DT-WLD-RELIG-01 sanction couplings.


1. Frontier Civic Guild Spine (WEIR_GUILD, TOWN-01/02/04):
   - Primary Cast Binding: ANCHOR-01 (Senior Weir-Broker); surrogate fallback: Deputy Toll-Clerk LEAD-02 if ANCHOR-01 dead/jailed.
   - Dialogue Tokens: TOK_WEIR_AUDIT_LEDGER (unlocks sluice fee inspection), TOK_DRY_WEIR_PETITION (triggers Dry-Weir Schism hearing).
   - Sanction/Conflict Fork: Supporting younger pump-masters cuts TOWN-02 liturgical tithe by 20 percent and opens Dry-Weir Schism escalation; upholding Weir-Deacons triggers civic fine notice on delinquent hamlets.
2. Valley Religious Order Spine (Order of the Still Weir / Choir boundary):
   - Primary Cast Binding: ANCHOR-02 (Weir-Deacon Archivist); surrogate fallback: Choir Canticle-Scribe LEAD-03.
   - Dialogue Tokens: TOK_BROKEN_CHIME_RUBBING (collected at Act 1 RUIN-01), TOK_EQUINOX_ASH_TITHE (synced to 120-day calendar).
   - Sanction/Conflict Fork: Reporting pried brass seals in RUIN-01 implicates outer-border scavengers; suppressing the seal trace triggers Taboo of the Dry Socket investigation.
3. Scribal and Library Order Spine (COLLEGIATE_ARCHIVE, TOWN-03):
   - Primary Cast Binding: ANCHOR-03 (High Stack Keeper); surrogate fallback: Junior Index Clerk LEAD-04.
   - Dialogue Tokens: TOK_OPEN_LENS_CIPHER (exposes secret copies of water-remediation ledgers), TOK_SCORCHED_MARGIN_SEAL.
   - Sanction/Conflict Fork: Exposing Open-Lens Heresy clerks bars player from restricted vault key unless mediated by ANCHOR-00; shielding them unlocks frontier remediation recipes early.
4. Rune-Guild Practical Circle Spine (Outlawed-Art Boundary):
   - Primary Cast Binding: ANCHOR-04 (Guild Master-Binder); surrogate fallback: Hearth-Mender Journeyman LEAD-05.
   - Dialogue Tokens: TOK_OUTLAW_SHUNT_WARNING (coupled to LANE-B Sec 16.2 thermal bleed), TOK_QUIET_RIDGE_TOKEN.
   - Sanction/Conflict Fork: Delivering a recovered Quiet-Ridge Sect token triggers quarantine confiscation and bounty sanction across Red-Ford crossings; destroying it locks Zone 6M pilgrimage shortcut.


Flag Schema (Flag_Ledger A99:I100):
- fquest_dialogue_token_count: int, range 0 to 8, default 0, Loop_Reset_Partition=resets_on_loop, writers=2 (N-FC-02, N-S2-03), readers=2 (N-S3-01, N-END-E1).
- fquest_sanction_fork_state: enum [NONE, TITHE_REDUCED, HERESY_EXPOSED, HERESY_SHIELDED, TOKEN_CONFISCATED], default NONE, Loop_Reset_Partition=resets_on_loop, writers=2 (N-S2-03, N-S3-01), readers=2 (N-S4-03, N-END-E2).


Counterfactual Divergence Checks:
- Check 1: Holding TOK_BROKEN_CHIME_RUBBING (Act 1 RUIN-01 physical trace) before N-FC-02 bypasses the Act 2 Weir-Deacon introductory gate and raises initial trust; omitting it requires paying a 15 SC audit deposit.
- Check 2: Choosing HERESY_SHIELDED vs HERESY_EXPOSED flips TOWN-03 vault access permanently and alters downstream Act 3 archival support text.


Proposed Pass 3 next_pass_scope: Bind exact CT/BM/SC coin penalties and keur-plate escrow timers for all four sanction forks to LANE-E governance rules once MERGE-SPRINT-01 Item 7 (LANE-E) consolidates to a living Google Doc.


## 32.2 DT-BMK-08-P2: Myth-to-Subsystem Pass 2 Coupled to Schisms and Chronology (P2, Iterative Pass 2)


Extends DT-BMK-08 (LANE-K v24 Sec 29.3) by mapping the newly authored LANE-L DT-WLD-RELIG-01 beliefs and DT-WLD-CHRON-01 dated phases (Y-35 to Y-0.5) directly onto deterministic subsystem mechanics (zero mystical hand-waving).


1. "The First Weir Held the Salt from the Loam" (Order of the Still Weir) -> LANE-C canal drawdown reach control and LANE-F ECO-Z5-01 reed-bed turbidity filter cap (clear-cut raises turbidity 18.0 to 145.0 mg/L).
2. "The Relay Pillars Are Fractured Letters" (Choir of the Unbroken Glass) -> LANE-B bounded Rune VM instruction glyphs and acoustic clock-rate limits (chant speed-up triggers thermal scorch fault).
3. "Silt-Kin Demand Ash and Holdfast" (Hearth-Keepers of the Ash Ridge) -> LANE-F ECO-Z2-01 managed-equilibrium harvest rule (trim_cap <= 35 percent per 30 days preserves 42 percent soil moisture and blocks dust-fouling spike).
4. "The Quiet Ridge Breathes the True Waking" (Quiet-Ridge Sect heresy) -> Unshielded ionizing radiation exposure near the Zone 6M 10 kWe Kilopower core breach (strictly fatal without shielded loadout).


Flag Schema (Flag_Ledger A101:I102):
- myth_schism_link_verified: int, range 0 to 4, default 0, Loop_Reset_Partition=persists_across_loop, writers=2 (N-A1-06, N-S3-01), readers=2 (N-S4-03, N-END-E4).
- ecological_taboo_violation_count: int, range 0 to 6, default 0, Loop_Reset_Partition=resets_on_loop, writers=2 (N-A1-04, N-S1-01), readers=2 (N-FC-03, N-S2-03).


Counterfactual Divergence Checks:
- Check 1: Violating ECO-Z2-01 or ECO-Z5-01 holdfasts in Act 1 increments ecological_taboo_violation_count and leaves physical clear-cut evidence that Outer Freeholds Hearth-Keepers react to in Act 2 N-FC-03 without breaking Act 1 zero-sapient parity.
- Check 2: Reaching myth_schism_link_verified == 4 unlocks a non-combative diplomatic rebuttal inside N-S3-01 Dry-Weir Schism hearings.


Proposed Pass 3 next_pass_scope: Cross-check all four myth-to-subsystem explanations against TOWN-03 Collegiate Archive watermark forgery claims (DT-NAR-LOGS-01-P2) to verify no archival text contradicts the physical decay timelines in LANE-L DT-WLD-CHRON-01.


## 32.3 Spare-Capacity Node Graph Binding: DT-WLD-RELIG-01 Shrines and Heresies


Binds LANE-L DT-WLD-RELIG-01 physical Act 1 shrine sites (RUIN-01..09, CAMP-01..07) and Act 2 schism tensions into Node_Graph without introducing any live sapients in Act 1.
- N-A1-04 (RUIN-01..04): Logs defaced Surveyor-of-First-Flow plaques and pried brass Weir-Guild seals; writes relig_shrine_traces_logged.
- N-A1-06 (RUIN-05..06): Logs dual rival seal impressions (Choir vs Weir-Deacons) over collapsed slate hymn-tablets; writes relig_shrine_traces_logged.
- N-A1-08 (RUIN-07..09): Logs bricked-up Red-Ford watch-shrine warning against Quiet-Ridge Sect; sets relig_schism_exposure_tier.
- N-FC-03 / N-S3-01 (Act 2+): Reads relig_shrine_traces_logged and relig_schism_exposure_tier to branch initial diplomatic posture across all four local polities.


Flag Schema (Flag_Ledger A103:I104):
- relig_shrine_traces_logged: int, range 0 to 4, default 0, Loop_Reset_Partition=persists_across_loop, writers=2 (N-A1-04, N-A1-06), readers=2 (N-FC-03, N-S3-01).
- relig_schism_exposure_tier: int, range 0 to 3, default 0, Loop_Reset_Partition=resets_on_loop, writers=1 (N-A1-08), readers=2 (N-FC-03, N-S3-01).


Counterfactual Divergence Checks:
- Check 1: Logging >= 3 Act 1 shrine traces before First Contact allows direct recognition of competing Choir and Weir seal crests at N-FC-03.
- Check 2: Entering N-FC-03 with relig_schism_exposure_tier >= 2 (having inspected RUIN-09 bricked altar) adds an automatic Red-Ford Banner-Vow watchman escort inquiry.




# Section 33: Bounded Pruned-Memory Provenance, Golden-Ending Stress Tests, and Side-Arc Collisions (v28, Snapshot 151-45c)


Status: implemented-unverified (queued for :25/:55 Independent Verifier ed3eeba3; producer session :15/:45 Narrative and Node Graph Specialist). Starvation-gated execution prioritizing bounded P2 DT-SRX32-02 FIRST, followed by P1 iterative Pass 2 tracks DT-END-DEPTH-01-P2 and DT-WLD-SIDEARC-01-P2. Strict Act 1 zero-sapient direct contact preserved; zero runtime LLM; pre-code only; zero visual or audio assets (G-SCOPE-01). Flag Ledger synced to rows A105:I110 (Total Flags: 109).


## 33.1 DT-SRX32-02: Pruned-Memory Epistemic Provenance Contract (P2, Bounded, LANE-K Slice)


Addresses bounded P2 ticket DT-SRX32-02 (immutable DIRECT_SENSOR vs PEER_ASSERTED provenance tags across pruned-memory callback beats and narrative auxiliary-power fallback phrasing; Systems/LANE-B slice handled separately by :05/:35 Systems).


1. Immutable Provenance Tag Enum (epistemic_provenance_tag):
   - DIRECT_SENSOR: Verified directly by onboard optical/thermal/EM sensors during this loop (highest epistemic confidence; survives non-fatal log pruning as a terse checksum digest).
   - PEER_ASSERTED: Claimed by an Act 2+ sapient actor, ledger, or archive inscription without direct sensor verification (flagged UNVERIFIED_CLAIM; never promoted to DIRECT_SENSOR without physical corroboration).
   - PRUNED_DIGEST: Retained hash-stub after memory pruning (contains timestamp + outcome flag, zero reconstructed dialogue; triggers zero-recognition callback beats CB-PRUNE-ART, CB-PRUNE-PROM, CB-PRUNE-ALLY cleanly).
2. Deterministic Auxiliary-Power Callback Fallback (Zero Soft-Lock):
   - When the player enters a fixed-base-load auxiliary-power deficit (battery reserve constrained at Zone 0/7B staging), pruned-memory narrative callbacks skip verbose playback and emit a 1-line deterministic digest stub (0 extra Wh compute overhead), keeping Act 2/3 progression unblocked.
3. Non-Spoiler Epistemic Guard:
   - Archive clerks (TOWN-03) and ANCHOR-00..05 actors strictly gate dialogue on verified provenance tags: a PEER_ASSERTED claim cannot satisfy a DIRECT_SENSOR White Check (DT-BMK-03), blocking hearsay-skip exploits.


Flag Schema (Flag_Ledger A105:I106):
- epistemic_provenance_tag: enum [DIRECT_SENSOR, PEER_ASSERTED, PRUNED_DIGEST], default DIRECT_SENSOR, Loop_Reset_Partition=persists_across_loop, writers=2 (N-A1-02, N-A1-07), readers=2 (N-FC-01, N-S4-01).
- pruned_aux_fallback_triggered: bool, TRUE/FALSE, default FALSE, Loop_Reset_Partition=resets_on_loop, writers=1 (N-A1-07), readers=2 (N-S4-01, N-END-E1).


Counterfactual Divergence Checks:
- Check 1: Pruning a memory originally tagged DIRECT_SENSOR preserves only PRUNED_DIGEST across the Act 3 callback beat, removing the player's automatic verification bonus against ANCHOR-03 in TOWN-03.
- Check 2: Triggering pruned_aux_fallback_triggered == TRUE substitutes the 0 Wh digest stub and prevents a compute-starvation soft-lock before N-END-E1..E4.


## 33.2 DT-END-DEPTH-01-P2: Degenerate Golden-Ending and Single-Check Collapse Stress Tests (P1, Iterative Pass 2)


Fulfills Pass 2 next_pass_scope across all 7 pairwise-distinct ending vectors (E1, E2, E3, E4, SOLO_INTACT, ABORT_SCUTTLE, STALEMATE_FALLBACK; synced to LANE-A v17 Sec 16.1 and LANE-K v25 Sec 30.1).


1. Anti-Golden-Ending Stress Matrix (0 Single-Check Bypasses):
   - Stress Case S1 (Maxed teaching_balance=+100, hw_ready=1, no Kilopower lock): Cannot reach E1/E2/E4; evaluates strictly to E3-lite or STALEMATE_FALLBACK depending on survival floor.
   - Stress Case S2 (Full hw_ready=5, zero Act 2 faction trust, ecological_taboo_violation_count=6): Cannot force diplomatic E1 reconciliation; locks to SOLO_INTACT or ABORT_SCUTTLE.
   - Stress Case S3 (teaching_balance=+40 exact boundary): Disjoint band lock (DT-SEAM-S6-01: E2 <= -40, E1 in [-39, +39], E3 >= +40) routes deterministically to E3 with zero silent E1 masking.
   - Stress Case S4 (All primary vectors false, spare_bodies_alive=0): Evaluates cleanly to STALEMATE_FALLBACK (zero terminal soft-lock).
2. Permanent Capability Tradeoff Audit:
   - Every ending permanently revokes at least 1 capability class (onboard compute tier, archive access, relay sovereignty, or chassis fleet count) so no single run preserves 100 percent of all ending rewards.


Flag Schema (Flag_Ledger A107:I108):
- ending_stress_case_verified: int, range 0 to 4, default 0, Loop_Reset_Partition=persists_across_loop, writers=1 (N-S4-03), readers=2 (N-END-E1, N-END-E4).
- golden_path_blocked_count: int, range 0 to 4, default 0, Loop_Reset_Partition=persists_across_loop, writers=1 (N-S4-03), readers=2 (N-END-E2, N-END-E3).


Counterfactual Divergence Checks:
- Check 1: Crossing teaching_balance from +39 to +40 flips the ending deterministically from E1 to E3 with distinct surviving polity states and irreversible chassis/archive capability vectors.
- Check 2: Reaching N-S4-03 with hw_ready=5 but zero faction trust diverts to SOLO_INTACT instead of silently unlocking E1.


Proposed Pass 3 next_pass_scope: Stress-test multi-loop epilogue persistence across EP-SLOT-01..06 (DT-BMK-09) when consecutive loops terminate in opposing endings (for example E2 followed by SOLO_INTACT).


## 33.3 DT-WLD-SIDEARC-01-P2: Cross-Arc Collision Modeling (P1, Iterative Pass 2)


Fulfills Pass 2 next_pass_scope modeling simultaneous completion, mutual exclusion, and complete neglect of both optional Skyrim-scale arcs (The Lost Aqueduct Charter and The Silent Scriptorium Schism, LANE-K v25 Sec 30.2) while the 6.0 hr macro_world_tick advances.


1. Four Deterministic Collision States (sidearc_collision_state):
   - BOTH_CONSOLIDATED (Aqueduct Charter ceded to WEIR_GUILD AND Scriptorium Schism sealed under COLLEGIATE_ARCHIVE): Triggers joint administrative cartel; TOWN-02 water tariffs fall 10 percent while TOWN-03 restricted stacks lock behind a dual-key council vote.
   - BOTH_DISRUPTED (Aqueduct Charter handed to OUTER_FREEHOLDS AND Open-Lens Heresy shielded): Breaks institutional monopoly; unlocks early frontier remediation recipes while raising Red-Ford border suspicion (+1 toll scrutiny tier).
   - OPPOSING_DEADLOCK (One guild consolidated, rival disrupted): Triggers persistent cross-town courier delay (+1 macro tick lag on inter-polity messages) and spawns a neutral mediation option at N-S3-01.
   - BOTH_IGNORED_CLOCK_EXPIRED (Neither arc touched before late Act 2): Background clock resolves deterministically by Day 180 (1.5 seasons): Weir-Deacons seize the aqueduct by default under emergency edict, and junior archive clerks suffer silent purge; zero player soft-lock.
2. Unavailable-Actor Collision Rule:
   - If ANCHOR-01 or ANCHOR-03 dies or defects mid-collision, surrogate LEAD-02/LEAD-04 inherits the exact unresolved collision token without dropping state flags.


Flag Schema (Flag_Ledger A109:I110):
- sidearc_collision_state: enum [UNRESOLVED, BOTH_CONSOLIDATED, BOTH_DISRUPTED, OPPOSING_DEADLOCK, BOTH_IGNORED_CLOCK_EXPIRED], default UNRESOLVED, Loop_Reset_Partition=resets_on_loop, writers=2 (N-S2-03, N-S3-01), readers=2 (N-S4-03, N-END-E1).
- sidearc_clock_expiry_day: int, range 0 to 360, default 180, Loop_Reset_Partition=resets_on_loop, writers=1 (N-FC-04), readers=2 (N-S3-01, N-S4-03).


Counterfactual Divergence Checks:
- Check 1: Resolving BOTH_DISRUPTED vs BOTH_CONSOLIDATED flips TOWN-03 vault access and Red-Ford border scrutiny permanently within the same loop.
- Check 2: Ignoring both optional arcs past Day 180 transitions deterministically to BOTH_IGNORED_CLOCK_EXPIRED with visible off-screen polity changes and zero soft-lock.


Proposed Pass 3 next_pass_scope: Model 3-way collision interaction between sidearc_collision_state and the Dry-Weir Schism / Quiet-Ridge Sect escalation ladder (DT-WLD-RELIG-01) during late Act 2 emergency edicts (LANE-E Sec 11 / v6).




# Section 34 (v29, Snapshot 154-45): Retroactive Reframing Beat, Archive Forgery Cross-References, and Stratigraphy Node Binding


Status: implemented-unverified (dod_checked=true; pending independent verification).
Scope: Pre-code narrative architecture and node-graph flag bindings only. Zero visual assets, zero audio assets, zero production code, zero runtime LLM API calls. Act 1 (act_2_boundary_crossed == false, Zones 0 to 4) strictly enforces zero-sapient direct contact.


## 34.1 DT-BMK-13 (P3, bounded): Act 1 to Act 3 Retroactive Reframing Beat and Prior-Run Trace


Benchmark Models: Arrival (2016) retroactive temporal reinterpretation and Moon (2009) prior-run physical-trace reveal.
Design Goal: Give players two subtle, non-spoiler physical anomalies in Act 1 that appear benign or routine on first inspection and invert in meaning only when the Prime Body reaches the Zone 7B Blackout Vault (N-END-E1..E4).


- Beat 1 (Zone 0, N-A1-01): Diagnostic Timestamp and Orientation Anomaly. During initial boot-and-egress checks inside the landing/egress chamber, the player may log an off-by-one internal telemetry header and a 1.4-degree starboard latch wear mark whose chamfer faces inward rather than outward. On first pass it reads as transit settling or shipping-frame tolerance; it requires no sapient presence and triggers zero dialogue. Flag written: retro_reframe_anomaly_logged (Flag_Ledger Row 111, boolean, default false).
- Beat 2 (Zone 2/3, N-A1-04 and N-A1-06): Field-Repair Signature Matching Prime Body Actuator Geometry. While inspecting structural fasteners in the Zone 2 service conduit (N-A1-04) and Zone 3 bulkhead housing (N-A1-06), players with close-scan or tool inspection uncover a torque-pitch gouge, micro-bevel notch, and pin offset matching the Prime Body's own right-wrist actuator geometry. On first pass it reads as generic salvaged hardware from a prior survey rig; zero-sapient Act 1 parity is preserved strictly. Flag written: prior_run_signature_matched (Flag_Ledger Row 112, boolean, default false).
- Retroactive Reframe Payoff (Zone 7B Blackout Vault, N-END-E1..E4): Inside the Blackout Vault, cold-storage frame logs reveal that the Prime Body previously cycled through Zone 0 and repaired the Zone 2/3 seam during an erased prior boot cycle before wiping local session cache to conserve log/compute budget. Both Act 1 flags are read at N-END-E1..E4 to alter vault log-header readouts and ending epilogue framing without blocking ending completion if skipped.
- Counterfactual Divergence Checks:
  1. If retro_reframe_anomaly_logged is false and prior_run_signature_matched is false, Zone 7B still resolves the canonical ending branch cleanly but omits the two Act 1 callback lines and frames the reveal purely from vault records.
  2. If both flags are true, Zone 7B surfaces the side-by-side timestamp header and actuator-geometry match, explicitly tying the player's own wrist tolerance to the Zone 2/3 seam without inventing runtime dialogue.
- Act 1 Zero-Sapient Parity: Verified by construction; both beats consist solely of inert mechanical marks and local onboard telemetry readouts prior to act_2_boundary_crossed.
- Sheet Binding: Flag_Ledger A111:I112 (retro_reframe_anomaly_logged, prior_run_signature_matched).


## 34.2 DT-NAR-LOGS-01-P3 (P1, iterative Pass 3): Forensic Cross-Referencing of Act 1 Contradictions to TOWN-03 Collegiate Archive Forgery Disputes


Upstream Sync: Links LANE-K Section 30.3 contradiction pairs (C1..C4 from DT-NAR-LOGS-01-P2) directly to LANE-L DT-WLD-CHRON-01 (Y-26 First Schouw Audit Dispute, 11-year post-dated watermark pulp seam, Schouw Tally Plate 14B) and DT-WLD-KNOW-01 (Collegiate Archive of Oren-Keld in TOWN-03, COLLEGIATE_ARCHIVE).


- C1 (RUIN-03 vs RUIN-04, N-A1-04: 28-year harvest bump vs claimed blight year) to TOWN-03 Cross-Link: Maps to Collegiate Archive agricultural excise roll ledger page showing an erased blight-exemption stamp over original pulp fiber dating 11 years earlier, matching the Y-26 Schouw watermark seam.
- C2 (RUIN-06 vs RUIN-07, N-A1-06: factory-sealed bulkhead plaque vs STOP-WORK carbon copy 11 years ago) to TOWN-03 Cross-Link: Aligns the exact 11-year carbon-copy offset with Schouw Tally Plate 14B seal re-issuance records stored under TOWN-03 archive vault custody.
- C3 (RUIN-08 vs CAMP-06, N-A1-07: compass ore-drift claim vs wet-mule corona logs) to TOWN-03 Cross-Link: Corroborates field surveyors' corona-discharge notes against suppressed Collegiate Archive assay corrections that were reclassified as ore-drift during the Y-26 audit dispute.
- C4 (RUIN-01 vs CAMP-01, N-A1-04: black-box seismic timestamps 6 hours before evacuation flare) to TOWN-03 Cross-Link: Connects the 6-hour pre-flare seismic spike to an unindexed marginalia slip tucked inside the TOWN-03 water-table registry documenting early tremor reports before the official flare log.
- State Progression and Unavailable-Actor Fallback:
  - Flag archive_forgery_links_verified (Flag_Ledger Row 113, boolean, default false) is written by N-FC-03 and N-FC-04 when at least two C1..C4 links are matched against TOWN-03 Collegiate Archive records, and read by N-END-E1..E3.
  - Flag town03_watermark_dispute_state (Flag_Ledger Row 114, enum, default UNEXAMINED; allowed values: UNEXAMINED, PARTIAL_SEAM, FORGERY_ESTABLISHED, BLOCKED_ACTOR_FALLBACK) is written by N-FC-03 and read by N-FC-04, N-END-E1, and N-END-E2.
  - Unavailable-Actor Fallback (LEAD-04): If LEAD-04 (archivist custodian) is unavailable, dead, or hostile when the player reaches TOWN-03, the player can still inspect Schouw Tally Plate 14B via sealed cold-box index tokens and transition town03_watermark_dispute_state to BLOCKED_ACTOR_FALLBACK while preserving access to physical watermark seams.
- Counterfactual Divergence Checks:
  1. If C1..C4 were not logged in Act 1, N-FC-03 presents the TOWN-03 Y-26 watermark seam strictly as an uncorroborated local guild dispute, keeping archive_forgery_links_verified false.
  2. If LEAD-04 is unavailable and the player holds at least two C1..C4 logs, town03_watermark_dispute_state routes to BLOCKED_ACTOR_FALLBACK and allows cold-box inspection without soft-locking the archive thread.
- Proposed Pass 4 next_pass_scope (non-trivia): Bind the remaining cross-town watermark dispute ripples into TOWN-02 (mill pulp supplier ledger) and TOWN-05 (harbor seal registry), and reconcile how forged Y-26 records shift faction credibility penalties during multi-actor Act 2 council hearings.
- Sheet Binding: Flag_Ledger A113:I114 (archive_forgery_links_verified, town03_watermark_dispute_state).


## 34.3 DT-WLD-ARCH-01 (Spare-Capacity Narrative Binding Slice): 3-Layer Stratigraphy and Fall-Cause Traces


Upstream Sync: Binds LANE-I Section 9 (DT-WLD-ARCH-01 Pass 1, 3-layer archaeological stratigraphy and fall causes across TOWN-01..07, RUIN-01..09, and CAMP-01..07) into LANE-K node-graph state flags.


- Act 1 Physical Stratigraphy Logging (N-A1-04, N-A1-06, N-A1-08): During exploration of RUIN-01..09 and CAMP-01..07 prior to act_2_boundary_crossed, players log inert soil-and-masonry horizon markers (Layer 1 pre-collapse foundation, Layer 2 abrupt-fall debris band, Layer 3 post-abandonment salvage/weathering crust). Strictly zero-sapient; no settlements or NPCs appear in Act 1. Flag written: arch_stratigraphy_traces_logged (Flag_Ledger Row 115, boolean, default false).
- Act 2 Cross-Verification (N-FC-03, N-FC-04): Once inside TOWN-01..07, players compare logged RUIN/CAMP horizon depths against regional oral histories and archive survey charts to verify each site's collapse cause (seismic shear, thermal quench, structural creep, or deliberate seal-drop) per LANE-I Section 9. Flag written: arch_fall_cause_verified (Flag_Ledger Row 116, boolean, default false), read by N-END-E1..E4.
- Sheet Binding: Flag_Ledger A115:I116 (arch_stratigraphy_traces_logged, arch_fall_cause_verified).




## 35. Section 35 (v30, Snapshot 156-45): DT-NAR-LOGS-01-P4 (TOWN-02 Pulp Ledger, TOWN-05 Seal Registry, Y-26 Hearing Penalties, and C1..C4 vs FP-C1..FP-C4 Cross-Map)


Ticket Status: implemented-unverified (awaiting Independent Verifier :25/:55 check). Zero deletions, zero runtime LLM, Act 1 strictly zero-sapient, pre-code specification only.


### 35.1 Namespace Collision Resolution: C1..C4 vs FP-C1..FP-C4 Cross-Map (P2-S155-55-01)
To eliminate the namespace collision flagged in VERIFY-INDEPENDENT-S155-55-2026-12-26.md, Act 1 physical ruin contradictions retain canonical IDs C1..C4, while LANE-L DT-WLD-KNOW-01-P2 TOWN-03 forgery proofs are canonically aliased as FP-C1..FP-C4 across all Narrative cross-references:
- C1 (Act 1, RUIN-03 vs RUIN-04, N-A1-04): 28-year harvest bump versus claimed blight year; ash stratification proves localized dry-lightning burn. No forgery-proof alias.
- C2 (Act 1, RUIN-06 vs RUIN-07, N-A1-06): bulkhead plaque factory-sealed versus STOP-WORK carbon copy 11 years ago; stripped bolt threads confirm unlogged mid-era salvage. No forgery-proof alias.
- C3 (Act 1, RUIN-08 vs CAMP-06, N-A1-07): surveyor compass ore-drift claim versus wet-mule corona logs; buried relay hum frequency confirms inductive leakage. No forgery-proof alias.
- C4 (Act 1, RUIN-01 vs CAMP-01, N-A1-04): black-box seismic timestamps predate evacuation flare scratch-note by 6 hours. No forgery-proof alias.
- FP-C1 (Act 2, LANE-L TOWN-03 forgery proof, formerly LANE-L C1): 11-year pulp watermark delta. Cross-links to TOWN-02 mill pulp supplier ledger (Section 35.2).
- FP-C2 (Act 2, LANE-L TOWN-03 forgery proof, formerly LANE-L C2): tallow re-seal seam. Cross-links to TOWN-05 harbor seal registry (Section 35.3).
- FP-C3 (Act 2, LANE-L TOWN-03 forgery proof, formerly LANE-L C3): iron-gall oxidation discontinuity. Cross-links to TOWN-05 harbor seal registry (Section 35.3).
- FP-C4 (Act 2, LANE-L TOWN-03 forgery proof, formerly LANE-L C4): TOWN-02 versus TOWN-03 144 CT / 1.2 kg copper ledger mismatch. Cross-links to TOWN-02 mill pulp supplier ledger (Section 35.2).


### 35.2 TOWN-02 Mill Pulp Supplier Ledger Bindings (town02_pulp_ledger_verified)
- Primary Node Bindings: N-FC-03 (writes town02_pulp_ledger_verified when player reconciles TOWN-02 mill shipment tallies against TOWN-03 archive folio stock) and N-S1-01 (reads town02_pulp_ledger_verified to unlock formal ledger discrepancy submission).
- Evidence Linkages: Reconciles FP-C1 (11-year pulp watermark delta confirming batch run postdates stamped TOWN-03 deed year) and FP-C4 (144 CT / 1.2 kg copper weight-versus-settlement mismatch on mill invoice stub).
- Deterministic Gate and Unavailable-Actor Fallback: Primary custodians are WEIR_GUILD clerks (BRAMWELL_HOLT, ILYA_PRENT). If either actor is unavailable (dead, detained, or hostile lock), fallback routes through the unmanned mill intake press-book lockbox using a two-tick physical contactor inspection (zero runtime LLM, deterministic glyph-card match).


### 35.3 TOWN-05 Harbor Seal Registry Bindings (town05_seal_registry_verified)
- Primary Node Bindings: N-FC-04 (writes town05_seal_registry_verified when player inspects wax-die serial impressions and ink batch logs at the TOWN-05 harbor customs desk) and N-S3-01 (reads town05_seal_registry_verified to admit seal-chain tampering into hearing record).
- Evidence Linkages: Reconciles FP-C2 (tallow re-seal seam matching melted dock-grade tallow rather than archival beeswax) and FP-C3 (iron-gall oxidation discontinuity against dated harbor customs ink-lot receipts).
- Deterministic Gate and Unavailable-Actor Fallback: Primary custodian is OLD_SLUICE harbor factor (JAREK_THORNE). If unavailable, fallback routes through the tide-locked customs tally chest sealed with a standard three-pin brass pin-block accessible via player articulated-arm manipulation (HUMANOID chassis ruling).


### 35.4 Y-26 Council-Hearing Credibility Penalties (y26_hearing_credibility_penalty)
Disjoint deterministic tiers coupled to council_resolution_state and town03_watermark_dispute_state, evaluated inside N-S3-01 and propagated to N-END-E1, N-END-E2, and N-END-E3:
- Tier 0 (No Penalty, penalty_value = 0): Both town02_pulp_ledger_verified == true and town05_seal_registry_verified == true. Full corroboration across FP-C1..FP-C4; council waives bond forfeiture and applies zero standing reduction.
- Tier 1 (Partial Proof, penalty_value = 1): Exactly one of town02_pulp_ledger_verified or town05_seal_registry_verified is true. Hearing logs contested objection; player pays parity bond of 48 CT or equivalent BM/SC barter weight (0.4 kg copper parity reference at 144 CT / 1.2 kg scale) and loses 1 standing tier with neutral council observers.
- Tier 2 (Unverified Claim, penalty_value = 2): Both flags false when pressing forgery accusations during Y-26 hearing. Hearing dismisses claim as unsubstantiated; player forfeits 144 CT bond (or exact BM/SC parity equivalent of 1.2 kg copper) and takes 2 standing tier reduction across WEIR_GUILD and OLD_SLUICE observers.
- Counterfactual Divergence Check A: Holding town03_watermark_dispute_state constant while toggling town02_pulp_ledger_verified from false to true (with town05_seal_registry_verified false) strictly shifts Y-26 outcome from Tier 2 (144 CT bond forfeit, 2-tier drop) to Tier 1 (48 CT parity bond, 1-tier drop) and preserves access to N-END-E1 conditional charter branch.
- Counterfactual Divergence Check B: Holding both TOWN-02 and TOWN-05 proofs true (Tier 0) versus Tier 1 shifts council_resolution_state into full remediation without bond escrow, altering N-END-E2 civic restitution epilogue text and suppressing N-END-E3 punitive embargo line.


### 35.5 New Flag Ledger Entries (Appended to Storyline Node Graph & Flag Ledger Sheet, Rows 117..119)
- town02_pulp_ledger_verified (boolean, default false): Written by N-FC-03; read by N-S1-01, N-S3-01, N-END-E1, N-END-E2, N-END-E3.
- town05_seal_registry_verified (boolean, default false): Written by N-FC-04; read by N-S3-01, N-END-E1, N-END-E2, N-END-E3.
- y26_hearing_credibility_penalty (integer enum 0/1/2, default 0): Written by N-S3-01; read by N-END-E1, N-END-E2, N-END-E3.


### 35.6 Proposed Pass 5 Scope (DT-NAR-LOGS-01-P5)
Reconcile remaining P2-S155-55-02 legacy non-formula Flag_Ledger rows (R43..44, R49..51, R54..55, R67..76) into live COUNTIF formulas once Sheet audit confirms safe node-name regex parity, and author the explicit TOWN-04 inland relay carbon-copy handoff linking Y-26 credibility tiers to Act 3 epilogue faction debt tallies.


### 35.7 Verification Tag
Repo graph lint (graph/validate_graph.py) and offline validators run (extra_builder_1, 2026-12-29; openpyxl workbook evaluation still pending verifier-assisted audit).




## 36. Section 36 (v31, Snapshot 157-15): DT-NAR-LOGS-01-P5 (TOWN-04 Inland Relay Handoff and P2-S155-55-02 Deferral) and DT-END-DEPTH-01-P3 (Multi-Loop Epilogue Persistence)


Ticket Status: implemented-unverified (awaiting Independent Verifier :25/:55 check). Zero deletions, zero runtime LLM, Act 1 strictly zero-sapient, pre-code specification only, zero visual or audio assets (G-SCOPE-01). Locked Owner Rulings enforced: HUMANOID player body (two articulated arms; quadrupeds auxiliary bots/drones only), Option 3 mana-inert starting state, and mana-pack/hybrid compute tradeoff with reversible 2-tick contactor fallback.


### 36.1 DT-NAR-LOGS-01-P5 (P1, iterative Pass 5): TOWN-04 Inland Relay Carbon-Copy Handoff and Act 3 Faction Debt Tallies


Builds directly on Section 35 (DT-NAR-LOGS-01-P4, closed-verified S156-55). Links y26_hearing_credibility_penalty (Tier 0/1/2) to TOWN-04 inland relay carbon-copy verification and Act 3 epilogue faction debt tallies across WEIR_GUILD, COLLEGIATE_ARCHIVE, RED_FORD_MARCH, and OLD_SLUICE, while keeping exact parity with LANE-B Sec 19/20 tariff relief (+5 percent) and relapse hysteresis (+12.5 percent; 1.50 SC/hr convoy fee floor).


- TOWN-04 Inland Relay Carbon-Copy Bindings (town04_relay_carbon_verified):
  - Primary Node Bindings: N-FC-04 and N-S1-01 write town04_relay_carbon_verified when the player compares duplicate waybill carbon slips stamped at the TOWN-04 Bridge Town relay desk against the Y-26 hearing docket (FP-C1..FP-C4 provenance from Section 35.1). N-S3-01 and N-END-E1..E3 read town04_relay_carbon_verified to reconcile inland freight arrears into Act 3 epilogue faction debt tallies.
  - Unavailable-Actor Fallback: Primary custodians are TOWN-04 actors OREN_KELP (ANCHOR-05) and HESTER_GABLE (Tier 2 innkeeper). If both are unavailable (dead, detained, or hostile lock), fallback routes through the unmanned Bridge Town relay waystation carbon-copy drop-box using a two-tick physical contactor inspection and HUMANOID articulated-arm latch access (zero runtime LLM, deterministic glyph-card match).


- Act 3 Faction Debt Tally Tiers (act3_faction_debt_tier, integer enum 0 to 3):
  - Tier 0 (Debt Cleared, value 0): y26_hearing_credibility_penalty == 0 AND town04_relay_carbon_verified == true. Full restitution recorded across WEIR_GUILD, COLLEGIATE_ARCHIVE, RED_FORD_MARCH, and OLD_SLUICE; TOWN-04 remains eligible for +5 percent tariff relief (LANE-B Sec 19).
  - Tier 1 (Bounded Arrears, value 1): y26_hearing_credibility_penalty == 1 OR (penalty == 0 AND town04_relay_carbon_verified == false). Epilogue logs 48 CT (0.4 kg copper parity reference at 144 CT / 1.2 kg scale) residual freight debt carried by OLD_SLUICE and WEIR_GUILD escrow ledgers.
  - Tier 2 (Escalated Debt, value 2): y26_hearing_credibility_penalty == 2 AND town04_relay_carbon_verified == true. Carbon slips prove partial forgery exposure even after hearing dismissal; RED_FORD_MARCH freezes retaliatory seizure, holding TOWN-04 tariff at +12.5 percent relapse ceiling (LANE-B Sec 20) instead of full embargo.
  - Tier 3 (Unverified Default, value 3): y26_hearing_credibility_penalty == 2 AND town04_relay_carbon_verified == false. All four polities record unverified default; Act 3 epilogue surfaces punitive freight lien across TOWN-04 and strips automatic diplomatic charter discount on N-END-E1..E3.


- Counterfactual Divergence Checks:
  1. Check A (Carbon Slip Toggle): Holding y26_hearing_credibility_penalty constant at Tier 2 while flipping town04_relay_carbon_verified from false to true strictly shifts act3_faction_debt_tier from 3 (unverified default, punitive lien across 4 polities) to 2 (escalated debt, capped +12.5 percent relapse ceiling, seizure freeze).
  2. Check B (Unavailable-Actor Parity): Removing OREN_KELP and HESTER_GABLE prior to N-FC-04 routes cleanly through the unmanned waystation carbon-copy drop-box with identical flag write semantics and zero soft-lock.


- P2-S155-55-02 Legacy Flag_Ledger Formula Note:
  - Status: DEFERRED (unchanged in this tick). The 17 legacy non-formula Flag_Ledger rows (R43..44, R49..51, R54..55, R67..76) were NOT modified in this run pending a dedicated Verifier-assisted live regex parity test before rewriting legacy workbook formulas. Recommend executing P2-S155-55-02 in a CLI-enabled tick or dedicated Verifier-assisted formula audit.


- Proposed Pass 6 next_pass_scope (DT-NAR-LOGS-01-P6):
  - Couple act3_faction_debt_tier (0 to 3) directly to post-ending free-roam/epilogue ledger settlement notices and verify zero stale C1..C4 vs FP-C1..FP-C4 mismatches once LANE-L closes its side of P2-S155-55-01.


### 36.2 DT-END-DEPTH-01-P3 (P1, iterative Pass 3): Multi-Loop Epilogue Persistence Across EP-SLOT-01..06


Directly executes the proposed Pass 3 scope from Section 33.2: stress-tests deterministic multi-loop epilogue persistence across EP-SLOT-01..06 (DT-BMK-09, Section 28.2) when consecutive loops terminate in opposing endings. Zero runtime LLM; strict anti-leak invariant preventing unvisited polity lore from leaking into new loops.


- New Persistent Echo Flags (synced to Flag_Ledger rows 122..123):
  - prev_loop_ending_variant (enum: NONE, E1_DAMPED, E2_CONTAINED, E3_SHUNTED, E4_HYBRID, SOLO_INTACT, ABORT_SCUTTLE, STALEMATE_FALLBACK; default NONE; Loop_Reset_Partition: persists_across_loop). Written by N-END-E1, N-END-E2, N-END-E3, N-END-E4; read by N-FC-01, N-END-E1, N-END-E2, N-END-E3, N-END-E4.
  - opposing_loop_pair_detected (boolean, default FALSE; Loop_Reset_Partition: persists_across_loop). Written by N-END-E1, N-END-E2, N-END-E3, N-END-E4; read by N-END-E1, N-END-E2, N-END-E3, N-END-E4.


- Opposing-Loop Pair Matrix (Deterministic Evaluation):
  - Pair P1 (E2_CONTAINED followed by SOLO_INTACT): EP-SLOT-01..02 report current SOLO_INTACT Pod archival shutdown without claiming active vault containment; EP-SLOT-03 records a terse checksum mismatch stamp noting prior containment lock retired; EP-SLOT-04 suppresses all diplomatic polity names (anti-leak guard when act_2_boundary_crossed == FALSE in loop N).
  - Pair P2 (E3_SHUNTED followed by E1_DAMPED): EP-SLOT-01..02 reflect E1_DAMPED regional equilibrium; opposing_loop_pair_detected flips TRUE and EP-SLOT-03 appends a non-blocking archival margin note referencing the prior over-expansion delta without altering current-loop capability vectors (DT-SEAM-S6-01 disjoint bands preserved).
  - Pair P3 (E4_HYBRID followed by ABORT_SCUTTLE): EP-SLOT-01..02 reflect emergency manual recovery; EP-SLOT-05 falls back deterministically to surviving surrogate or FALLBACK_GENERIC summary without resurrecting dead actors; EP-SLOT-06 remains anchored physically to the dormant 20.0 kg nominal lockbox (1.4 kg inner starter seed vial).


- Anti-Leak and Unavailable-Actor Guardrails:
  - New-loop First Contact node N-FC-01 reads prev_loop_ending_variant solely to emit an internal onboard checksum tag (zero spoken hints or polity names prior to direct discovery). If the prior loop terminated in SOLO_INTACT or ABORT_SCUTTLE, zero faction clerk records reference unvisited towns.
  - If all Tier 1 anchors (ANCHOR-00..05) are unavailable across consecutive loops, EP-SLOT-05 executes deterministic FALLBACK_GENERIC frontier rumor copy with zero null dereference.


- Counterfactual Divergence Checks:
  1. Check A (E2 followed by SOLO_INTACT vs First-Run SOLO_INTACT): Both produce identical current-loop capability vectors (Pod 100 percent, Memory 100 percent), but the sequential pair flips opposing_loop_pair_detected = TRUE and injects the checksum mismatch line in EP-SLOT-03 while keeping zero polity lore leakage in EP-SLOT-04.
  2. Check B (E3 followed by E1 vs First-Run E1): E1_DAMPED retains strict teaching_balance in [-39, +39] equilibrium; opposing_loop_pair_detected = TRUE swaps only the archival comparison footer in EP-SLOT-03 without granting E3 power-shunt bonuses.


- Proposed Pass 4 next_pass_scope (DT-END-DEPTH-01-P4):
  - Stress-test 3-loop oscillation chains (for example E1 -> E4 -> E2) for EP-SLOT-03 checksum digest truncation safety inside the 64 MB sortie ring buffer and verify deterministic tie-breaking when two consecutive opposing loops share identical elapsed macro_world_tick counts.


### 36.3 Sheet Binding and Verification Tag


- Storyline Node Graph & Flag Ledger Sheet: Flag_Ledger A120:I123 (town04_relay_carbon_verified, act3_faction_debt_tier, prev_loop_ending_variant, opposing_loop_pair_detected) using live =COUNTIF(Node_Graph!J:J, "*"&A<r>&"*") and =COUNTIF(Node_Graph!I:I, "*"&A<r>&"*") formulas.
- Python/openpyxl graph lint and formula evaluation check: PARTIAL PASS (local Python lint 2026-12-27 verified 0 banned separators and valid COUNTIF syntax across the 4 Flag_Ledger keys in A120:I123; live Google Sheet Flag_Ledger cell readback remains pending verifier_25_55). Status remains implemented-unverified.




## Section: PROP-FACTION-01 (Canonical 1-to-1 Cast Binding Table: LANE-E 15 Personas to LANE-K ANCHOR/LEAD IDs)


- Ticket ID: PROP-FACTION-01 (P0, narrative, bounded, cluster D and E, owner narrative_15_45, status implemented-unverified)
- Primary Sources: LANE-E-HUMAN-PERSONAS-FACTIONS Section 10, 09-STORY-WORLDBUILDING-SEED-GAP-AUDIT-2026-12-26.md
- Canonical Locks: Act 1 strictly zero-sapient (act_2_boundary_crossed == false), zero runtime LLM, pre-code spec only (G-SCOPE-01).
- Non-Canonical Alias Retirement: Earlier Conflict Triangle prose references to all 6 RETIRED_NPC_NAMES ("Harren", "Tamsin", "Ivar", "Doren", "Nera", and bare "Bram") are formally deprecated and mapped in Sec 38.2 in favor of the 15 canonical LANE-E symbolic IDs below. No abstract ANCHOR-* or LEAD-* token may be used without resolving to this table.


Canonical 15-Persona 1-to-1 Binding List (Tier 1 Anchors ANCHOR-00..05 + Tier 2 Leads + Surrogate LEAD-02..05):
- ANCHOR-00 (Tier 1 Lead, REGION_FRONTIER_HAMLETS, KIT-01/KIT-04): NPC_TOMA_REED (Toma Reed, Apprentice Courier); Primary Surrogate LEAD-SUB-00 -> NPC_NADIA_FERNS (apprentice proxy).
- ANCHOR-01 (Tier 1 Support, REGION_FRONTIER_HAMLETS, KIT-01/KIT-05): NPC_CORIN_HALE (Elder Corin Hale, Taboo Historian); Surrogate alias LEAD-02 (Deputy Toll-Clerk fallback) -> NPC_SERA_VENN.
- ANCHOR-02 (Tier 1 Support, REGION_GUILD_CITY, KIT-02/KIT-04): NPC_DARIK_VANCE (Captain Darik Vance, Gate Watch); Surrogate alias LEAD-03 (Weir-Deacon / Choir Canticle-Scribe fallback) -> NPC_ILYA_PRENT deputy clerk (LEAD-SUB-02).
- ANCHOR-03 (Tier 1 Support, REGION_ACADEMY_ENCLAVE, KIT-03/KIT-01): NPC_PELL_ASHBROOK (Pell Ashbrook, Ecology Archivist); Surrogate alias LEAD-04 (Junior Index Clerk / Archive Custodian fallback) -> NPC_LYREN_ORLOV.
- ANCHOR-04 (Tier 1 Support, TOWN-05 Old Sluice, KIT-05/KIT-02): NPC_JAREK_THORNE (Jarek Thorne, Optical Grinder); Surrogate alias LEAD-05 (Hearth-Mender Journeyman fallback) -> NPC_SERA_VENN (if unassigned) else outcast tracker (LEAD-SUB-04).
- ANCHOR-05 (Tier 1 Support, TOWN-04 Bridge Town, KIT-04/KIT-05): NPC_OREN_KELP (Oren Kelp, Caravan Driver); Primary Surrogate -> NPC_HESTER_GABLE.
- T2-07 (Tier 2 Lead, REGION_GUILD_CITY, KIT-02/KIT-04, S-01/S-03): NPC_BRAMWELL_HOLT (Bramwell Holt, Master Smith).
- T2-08 (Tier 2 Lead, REGION_FRONTIER_HAMLETS, KIT-01/KIT-05, S-02/S-03): NPC_SERA_VENN (Sera Venn, Trail Scout; promotes to ANCHOR-01 / ANCHOR-04 fallback).
- T2-09 (Tier 2 Lead, REGION_ACADEMY_ENCLAVE, KIT-03/KIT-02, S-04/S-02): NPC_LYREN_ORLOV (Master Lyren Orlov, Rune Theorist; promotes to ANCHOR-03 fallback).
- T2-10 (Tier 2 Lead, REGION_FRONTIER_HAMLETS, KIT-01/KIT-05, S-03/S-02): NPC_MAREN_TALLOW (Maren Tallow, Healer and Well-Assayer).
- T2-11 (Tier 2 Lead, REGION_GUILD_CITY, KIT-02/KIT-04, S-01/S-03): NPC_VESNA_MARIS (Lady Vesna Maris, Merchant-Broker).
- T2-12 (Tier 2 Lead, REGION_ACADEMY_ENCLAVE, KIT-03/KIT-02, S-04): NPC_KAELEN_DROSS (Kaelen Dross, Rival Scholar).
- T2-13 (Tier 2 Lead, REGION_GUILD_CITY, KIT-02/KIT-03, S-01): NPC_ILYA_PRENT (Scribe-Factor Ilya Prent, Tariff Enforcer; governs LEAD-SUB-02).
- T2-14 (Tier 2 Lead, REGION_GUILD_CITY, KIT-02/KIT-04, S-03/S-04): NPC_NADIA_FERNS (Nadia Ferns, Reformist Tinker; governs LEAD-SUB-00 apprentice proxy).
- T2-15 (Tier 2 Lead, TOWN-04 Bridge Town, KIT-04/KIT-01, S-03/S-01): NPC_HESTER_GABLE (Hester Gable, Innkeeper and Steward; promotes to ANCHOR-05 fallback).
- Parity Check: 15/15 core LANE-E NPC_* IDs bound 1-to-1 with 0 unmapped ANCHOR-00..05 or LEAD-02..05 references (extended witness NPC_VERENA_COIL in Sec 38.2 is an intentional non-Anchor/non-Lead tribunal witness outside the 15-persona core set; mirrors LANE-E Sec PROP-FACTION-01).


## Section: PROP-STORY-01 (BotW Non-Linear Clue Graph Across N-A1-01..08, CLUE-PAIR-01..04, RUIN-01..09, and slice_01 Edge Resolution)


- Ticket ID: PROP-STORY-01 (P0, narrative, bounded, cluster D, owner narrative_15_45, status implemented-unverified)
- Primary Sources: slice_01_act1_opening.json, slice_01_graph.json, 09-STORY-WORLDBUILDING-SEED-GAP-AUDIT-2026-12-26.md
- Canonical Locks: Humanoid two-arm player body (33.8 kg unshielded, 37.86 kg shielded; 8.0 kg continuous, 14.0 kg burst), Option 3 mana-inert start with 2-tick contactor fallback, g_local = 9.81 m/s^2, rho_0 = 1.225 kg/m^3, Act 1 strictly zero-sapient, zero runtime LLM.


1. Resolution of Unspecified/Conflicting slice_01 Verbs (0 unspecified vars remaining; queued for manager_00_30 JSON patch into slice_01_act1_opening.json and slice_01_graph.json):
- V-INSPECT-POD-MANIFEST (N-A1-01 -> N-A1-01): slot_cost = 0, wh_delta = 0.0, kg_delta = 0.0, db_peak = 0.0, reversible = true, input_schema_defined = true, diegetic_ux_defined = true (chassis visor readout shows 8.0 kg continuous / 14.0 kg burst warnings), preconditions = [], effects = ["manifest_reviewed = true"], failure_edge = "NONE", status = "canonical".
- V-PAUSE-IDLE (N-A1-01 -> N-A1-01): slot_cost = 0, wh_delta = 0.0 (real-time pause suppresses 12.5 W avionics drain (recalibrated from historical 22 W; see PowerThermalSpec.p_avionics_nominal_w in dormant_thread_ssot.py) strictly during menu pause; active in-world waiting uses V-WAIT-NIGHT), kg_delta = 0.0, db_peak = 0.0, reversible = true, input_schema_defined = true, diegetic_ux_defined = true, preconditions = ["menu_paused == true"], effects = ["pause_state = true"], failure_edge = "NONE", status = "canonical".
- V-MASH-LOCKBOX (N-A1-01 -> N-A1-01): slot_cost = 0, wh_delta = -2.0, kg_delta = 0.0, db_peak = 42.0, reversible = true, input_schema_defined = true, diegetic_ux_defined = true (non-destructive 3-tap detent guard prevents crushing the 1.4 kg starter seed vial; returns tactile clack), preconditions = ["seed_vial_logged == false"], effects = ["lockbox_mash_guard_triggered = true"], failure_edge = "NONE", status = "canonical".
- V-PATCH-POWER-BUS (N-A1-01 -> N-A1-01): slot_cost = 1, wh_delta = -25.0, kg_delta = 0.0, db_peak = 58.0, reversible = false, input_schema_defined = true, diegetic_ux_defined = true (2-arm splice harness from Pod service bay), preconditions = ["power_bus_patched == false", "battery_wh >= 25.0", "two_arm_free == true"], effects = ["power_bus_patched = true"], failure_edge = "N-A1-FAIL-BATTERY", status = "canonical".
- V-WAIT-NIGHT (N-A1-01 -> N-A1-01): slot_cost = 1 (6 hr NIGHT slot), wh_delta = -528.0 (net -88 W = 110 W MMRTG - 180 W Pod idle - 18 W cold heater), kg_delta = 0.0, db_peak = 12.0, reversible = false, input_schema_defined = true, diegetic_ux_defined = true (low-battery amber warning fires before commit if post-wait SoC <= 120.0 Wh Tier-4 reserve), preconditions = ["confirm_night_drain == true"], effects = ["time_slot = NIGHT"], failure_edge = "N-A1-FAIL-BATTERY", status = "canonical".
- N-A1-FAIL-BATTERY Recovery Edge: Outgoing edge V-EMERGENCY-ABORT-SCUTTLE (when SoC <= 5.0% and relay distance > 50.0 m) transitions cleanly to Pod Emergency Beacon / Recovery State (zero dead-end node).


2. Non-Linear Act 1 Clue Graph (N-A1-01..08, CLUE-PAIR-01..04, RUIN-01..09):
- CLUE-PAIR-01 (Abandonment Forensics, N-A1-01/N-A1-02 <-> RUIN-01, RUIN-02): Combines Pod manifest timestamp with RUIN-01/02 oxidized seal-gasket compression set and battery self-discharge curve (0.5 to 35.0 standard years elapsed history, zero Act 1 sapients). Any order discovery unlocks flag clue_pair_01_resolved = true.
- CLUE-PAIR-02 (Hydro-Weir Signature, N-A1-03/N-A1-04 <-> RUIN-03, RUIN-04, RUIN-05): Pairs crater-rim runoff trace with broken sluice tally markers and biofilm crust counter-markers. Any order discovery unlocks flag clue_pair_02_resolved = true.
- CLUE-PAIR-03 (Predecessor Compute Hazard, N-A1-05/N-A1-06 <-> RUIN-06, RUIN-07): Pairs Option 3 mana-inert baseline reading with damaged mana-silicon hybrid rune shard showing log-vs-compute pruning scars. Any order discovery unlocks flag clue_pair_03_resolved = true.
- CLUE-PAIR-04 (Signal Origin and Boundary, N-A1-07/N-A1-08 <-> RUIN-08, RUIN-09): Pairs broken relay mast azimuth with Forbidden Zone 0 boundary marker, confirming Act 2+ contact lies beyond the ridge without spawning any sapient actor in Act 1. Unlocks flag clue_pair_04_resolved = true and gate prerequisite for Act 2 transition.
- Non-Linearity Rule: N-A1-03..08 are reachable from N-A1-01/02 in any permutation of CLUE-PAIR-01..04; completing any 2 of 4 pairs opens the Act 1 Exit Signal Check while all 4 grant DIRECT_SENSOR provenance bonuses entering Act 2.


## Section: PROP-STORY-02 (Subnautica Endgame Evidence Logic: teaching_balance Disjoint Bands and slice_06 Conflict Resolution)


- Ticket ID: PROP-STORY-02 (P0, narrative, bounded, cluster D, owner narrative_15_45, status implemented-unverified)
- Primary Sources: slice_06_act3_endings_matrix_r20.json, slice_06_act3_endings_matrix.json, 09-STORY-WORLDBUILDING-SEED-GAP-AUDIT-2026-12-26.md
- Canonical Precedence Preserved: E4 > E3 > E2 > E1 > STALEMATE_FALLBACK (with E1..E3 teaching_balance bands strictly disjoint so E3 can never mask E1 at +40).


1. Authoritative Disjoint teaching_balance Bands (Superseding stale CONFLICTING notes on V-TRIGGER-E1 and V-TRIGGER-E3 in slice_06_act3_endings_matrix_r20.json):
- Ending E2 (Quarantine Beacon, N-END-E2): teaching_balance <= -40 AND verified_ledger_ratio >= 0.90 AND kilopower_secured == true AND ending_core_ready == true.
- Ending E1 (Harmonized Accord, N-END-E1): -39 <= teaching_balance <= +39 AND comm_stage == 3 AND verified_ledger_ratio >= 0.70 AND ending_core_ready == true. (Strictly disjoint from both E2 at -40 and E3 at +40; zero overlap.)
- Ending E3 (Open Foundry, N-END-E3): teaching_balance >= +40 AND regional_hope >= 70 AND grief_debt <= 35 AND ending_core_ready == true. (Permanent cost: spare_bodies_alive = 0 and 8 TB Mars archive lost.)
- Ending E4 (Dormant Anchor, N-END-E4, highest precedence): rune_vm_mastery_tier >= 4 AND predecessor_threads_resolved >= 2 AND ending_core_ready == true (onboard-only unlocked final-ending zone; irreversible Mars firmware migration).
- STALEMATE_FALLBACK (N-END-STALEMATE): Deterministic terminal fallback when E1..E4 all evaluate false after entering ZONE_7B_CALDERA, preserving the Solo Intact / unresolved loop state with zero null dereference.


2. Locked Entry & Post-Ending State Flags (queued for manager_00_30 JSON patch into slice_06_act3_endings_matrix_r20.json):
- zone_7b_entry_floor_wh: 120.0 (locked to canonical Tier-4 protected reserve floor; supersedes both the historical 74.49 Wh corridor abort floor and the unreferenced 92.49 Wh damped draft estimate).
- post_ending_return_state_mode: "PRE_COMMIT_AUTOSAVE_ROLLBACK" (player may resume exploration from the pre-ZONE_7B_CALDERA snapshot; terminal choice irreversibility remains intact in the committed ending epilogue save).
- Status: PROP-FACTION-01, PROP-STORY-01, and PROP-STORY-02 are strictly implemented-unverified pending manager_00_30 JSON patch sync and verifier_25_55 independent audit.


## Section: PROP-STORY-04 (Subnautica Act 1 Isolation-to-Contact Emotional Pacing Ladder, Zero Runtime LLM)


- Ticket ID: PROP-STORY-04 (P1, narrative, bounded, cluster D, owner narrative_15_45, status implemented-unverified)
- Primary Source: 09-STORY-WORLDBUILDING-SEED-GAP-AUDIT-2026-12-26.md
- Canonical Locks: Act 1 strictly zero-sapient (act_2_boundary_crossed == false), Option 3 mana-inert start with 2-tick contactor fallback, humanoid two-arm player body (33.8 kg unshielded / 37.86 kg shielded), zero runtime LLM, pre-code spec only (G-SCOPE-01).


5-Rung Deterministic Emotional Pacing Ladder (Pre-Authored Cue Triggers Only):
- Rung 1 (Disorientation and Physical Grounding, N-A1-01): Player wakes alone in the damaged Pod crater; diegetic visor flags 8.0 kg continuous / 14.0 kg burst limits, mana-inert baseline, and silence interrupted only by wind and Pod coolant ticks. Dominant emotion: fragile competence.
- Rung 2 (Recent Absence Forensics, N-A1-02 and CLUE-PAIR-01): Inspecting the 1.4 kg starter seed vial and RUIN-01/02 oxidized gaskets proves the site was abandoned 0.5 to 35.0 standard years ago, not millennia. Dominant emotion: uncanny recognition.
- Rung 3 (First Night Resource Tension, V-WAIT-NIGHT and CLUE-PAIR-02): Net -88 W night drain (-528 Wh per 6 hr NIGHT slot) forces explicit shelter vs exploration tradeoffs alongside broken sluice tally markers in RUIN-03..05. Dominant emotion: disciplined vulnerability.
- Rung 4 (Uncanny Predecessor Echo, CLUE-PAIR-03 at RUIN-06/07): Mana-silicon hybrid rune shards show physical scars of log-vs-compute pruning tradeoffs, foreshadowing Act 2/3 energy packs that trade away inert immunity. Dominant emotion: cautious curiosity.
- Rung 5 (Horizon Contact Threshold, CLUE-PAIR-04 at RUIN-08/09): Relay mast azimuth and Forbidden Zone 0 boundary marker confirm living polities exist beyond the ridge without spawning any sapient actor inside Act 1. Dominant emotion: resolved momentum into Act 2.


## Section: PROP-FACTION-03 (Skyrim 4x4 Faction Mutual-Exclusion Matrix on macro_world_tick)


- Ticket ID: PROP-FACTION-03 (P1, narrative, bounded, cluster D and E, owner narrative_15_45, status implemented-unverified)
- Primary Source: 09-STORY-WORLDBUILDING-SEED-GAP-AUDIT-2026-12-26.md
- Canonical Locks: Deterministic macro_world_tick state machine, zero runtime LLM, non-privileged offscreen actors, Act 2+ only (Act 1 strictly zero-sapient), canonical 15-persona binding from Section: PROP-FACTION-01.


4 Canonical Faction Poles:
- F1 (Guild City Charter / Tariff Bloc): Anchored by NPC_DARIK_VANCE (ANCHOR-02), NPC_VESNA_MARIS, NPC_ILYA_PRENT, NPC_BRAMWELL_HOLT.
- F2 (Frontier Hamlets / Defensive Commons): Anchored by NPC_TOMA_REED (ANCHOR-00), NPC_CORIN_HALE (ANCHOR-01), NPC_SERA_VENN, NPC_MAREN_TALLOW.
- F3 (Academy Enclave / Sealed Archive): Anchored by NPC_PELL_ASHBROOK (ANCHOR-03), NPC_LYREN_ORLOV, NPC_KAELEN_DROSS.
- F4 (Old Sluice and Bridge Freelance / Practical Network): Anchored by NPC_JAREK_THORNE (ANCHOR-04), NPC_OREN_KELP (ANCHOR-05), NPC_NADIA_FERNS, NPC_HESTER_GABLE.


4x4 Mutual-Exclusion and macro_world_tick Consequence Matrix (16 Ordered Pairs):
- F1 vs F1 (Self): Allied charter upkeep; zero internal raid delta.
- F1 vs F2 (Exclusive on High Charter Quota): Locking F1 tariff enforcement triggers F2 patrol tightening, +15% frontier toll resistance, and suspends F2 volunteer escort spawns.
- F1 vs F3 (Conditional Tension): F1 patent audits lock F3 sealed vault key unless mediated by ANCHOR-00; macro_world_tick shifts seal-inspection patrols toward TOWN-03.
- F1 vs F4 (Exclusive on Lien Seizure): Enforcing F1 debt liens on NPC_OREN_KELP raises F4 raid/detour attrition by +15% and reroutes caravans through Old Sluice.
- F2 vs F1 (Exclusive on Commons Blockade): Siding with F2 blockade cancels F1 foundry discount and spawns F1 Gate Watch checkpoint sweeps on Bridge Town roads.
- F2 vs F2 (Self): Allied watch rotation; zero internal raid delta.
- F2 vs F3 (Cooperative on Ecology): Joint well-assay sharing accelerates water-remediation ticks and reduces F2 quarantine friction.
- F2 vs F4 (Cooperative on Ridge Sightlines): Shared ridge tracking lowers F4 offscreen ambush losses and unlocks early patrol warnings on macro_world_tick.
- F3 vs F1 (Exclusive on Open-Lens Leak): Exposing or backing F3 Open-Lens leaks revokes F1 notary escort rights and redirects F1 tariff auditors to TOWN-03.
- F3 vs F2 (Conditional): Restricting rune-repair codices triggers F2 black-market improvisation, increasing equipment wear events on macro_world_tick.
- F3 vs F3 (Self): Internal rivalry (NPC_PELL_ASHBROOK vs NPC_KAELEN_DROSS) affects citation speed only; zero armed raid delta.
- F3 vs F4 (Exclusive on Hybrid Salvage Ban): Enforcing F3 hybrid-compute bans cuts off F4 precision-lens supply and triggers illicit salvage raids near Forbidden Zone 0 margins.
- F4 vs F1 (Exclusive on Smuggler Bypass): Backing F4 bypass tolls cuts F1 escrow revenue, prompting F1 mercenary patrol escalation every 2 macro_world_tick cycles.
- F4 vs F2 (Cooperative with Friction): Caravan lifeline keeps F2 supplied; raid attrition climbs if ANCHOR-05 falls to surrogate NPC_HESTER_GABLE.
- F4 vs F3 (Conditional): Sharing damaged rune shards with F3 accelerates rune_vm_mastery_tier checks while drawing F1 audit scrutiny.
- F4 vs F4 (Self): Allied workshop and relay upkeep; zero internal raid delta.
- Status: PROP-STORY-04 and PROP-FACTION-03 are strictly implemented-unverified pending verifier_25_55 audit.




# Section 37: narrative_15_45 Pass Batch (2026-12-27, status: implemented-unverified)


All entries below follow the two-layer bible_and_sample_scenes standard (concise, testable spec headers paired with novel-like narrative bible and sample scene prose) and satisfy the 6 creative-structure checks (storylet headers, bidirectional promise-progress-payoff links, ranked bark predicates with fallback/silence, zero boilerplate echoes, canonical SSOT entity/date parity using only the 15 canonical LANE-E NPC_* IDs, and runtime_cut invariants). All items are marked implemented-unverified pending verifier_25_55 dual-verdict review.


## 37.1 DT-DISC-SILICON-04 (P1, previously reopened, now implemented-unverified)
Scope: mana_compute_origin reader wiring audit across Sec 8.3 and Sec 12.1.
Why reopened: Legacy closure summary still carried implemented-unverified with CHALLENGE-LOG legacy baseline evidence.
Spec block (reader and branch parity):
- storylet_id: STL-SILICON-ORIGIN-PARITY
- entry_state: flag.act_2_boundary_crossed == true AND mana_compute_origin IN {PLAYER_FULL, PLAYER_PARTIAL, PREDECESSOR_SEEDED}
- exit_state: flag.silicon_origin_epilogue_bound == true
- flag_delta: set silicon_origin_read_confirmed = true; no alteration to E1/E2/E3 axes
- voice_owner: ARCHIVIST_SYSTEM_VOICE (non-sapient diagnostic prior to Act 2; contextualized archival margin note in Act 2+)
- prose_mode: bible_and_sample_scenes
- runtime_cut_invariant: Preserve all three enum readers (PLAYER_FULL, PLAYER_PARTIAL, PREDECESSOR_SEEDED) and epilogue slot binding EP-SLOT-03 so pruning optional logs never collapses PLAYER_PARTIAL into PREDECESSOR_SEEDED.
Reader wiring matrix:
- Enum PLAYER_FULL: Triggers Sec 8.3 direct-discovery log variant and Sec 12.1 full-attribution epilogue line. Unlocks margin reflection from NPC_LYREN_ORLOV when trust_lyren >= 20.
- Enum PLAYER_PARTIAL: Triggers Sec 8.3 fragmented-telemetry variant and Sec 12.1 hedged-attribution epilogue line noting incomplete bench verification under 12 Wh Dock Cold Scrub and 80 W Zone 7B tap constraints.
- Enum PREDECESSOR_SEEDED: Triggers Sec 8.3 prior-wave handoff variant and Sec 12.1 legacy-origin epilogue line crediting pre-arrival survey caches without claiming player-side proof.
Sample archival prose (bible_and_sample_scenes):
- PLAYER_FULL: "You did not merely read the wafer; you traced every drift-line back to the cracked ceramic bed beneath the old spillway until the heat-bloom matched your own caliper notes. The lattice had been waiting for a pair of hands steady enough not to call a circuit a miracle."
- PLAYER_PARTIAL: "Two of the three ledger columns agree, and the third is chewed away by damp salt. Whoever leaves this note knows the compute came from iron and quartz rather than prayer, though whether the first spark belonged to your rig or the crew before you remains an honest blank."
- PREDECESSOR_SEEDED: "The wax seal on the silicon tray predates your arrival by nine winters. You carried the answer home in a borrowed crate, careful not to scrape the prior surveyor's thumbprint from the brass latch."
Remaining external handoff: Verifier_25_55 dual-verdict audit required before any transition out of implemented-unverified.


## 37.2 DT-NAR-LOGS-01-P5 (P1, previously reopened, now implemented-unverified)
Scope: Unfrozen from CONVERGED_CAP per ADVERSARIAL-AUDIT-STORY-AND-CLOSURES-2026-12-27.md because Sec 36.1 marked P2-S155-55-02 DEFERRED and Sec 36.3 recorded PARTIAL PASS.
Spec block (TOWN-04 inland relay carbon-copy handoff):
- storylet_id: STL-TOWN04-RELAY-CC
- entry_state: flag.act_2_boundary_crossed == true AND flag.town04_relay_visited == true
- exit_state: flag.town04_cc_logged == true
- flag_delta: set town04_cc_logged = true; increment ledger_relay_proofs by 1; link to promise PRM-04
- voice_owner: NPC_MAREN_TALLOW
- prose_mode: bible_and_sample_scenes
- runtime_cut_invariant: Keep mandatory inland relay carbon-copy receipt readable even if optional road barks are cut.
Sample scene prose (TOWN-04 inland relay carbon-copy handoff):
"The carbon sheet smells faintly of cold tallow and wet soot. NPC_MAREN_TALLOW lays it flat across the ledger desk with two knuckles, refusing to let the corner curl back into the inkwell. 'Keep the blue copy dry,' she tells you, her voice no louder than the cistern drip behind the partition. 'The original went upriver with the grain wagon three days back. If the tally clerks at the lock claim the tower never sent word, slide that blue paper under the brass grille and watch how fast their spectacles slide down their noses.'"
P2-S155-55-02 legacy Flag_Ledger COUNTIF note: Local syntax check verified zero banned separators and valid COUNTIF ranges across A120:I123; live Google Sheet Flag_Ledger formula readback remains a separate verifier_25_55 / manager_00_30 Sheet-sync step outside this Google Doc.


## 37.3 PROP-CHK-04 (P1, open to implemented-unverified in LANE-K; JSON sync pending)
Canonical validator contract for pairwise ending-axis independence and EP-SLOT-01..06 coverage:
- Axis partition invariant (non-masking): E2 <= -40, E1 in [-39, +39], E3 >= +40. No two axes may share overlapping thresholds or mask a secondary axis via priority short-circuiting.
[SUPERSEDED by Sec 38.1 unified canonical EP-SLOT-01..06 schema; retained for historical trace]
- EP-SLOT coverage matrix (all 6 slots mandatory, zero empty slots):
- EP-SLOT-01: Primary E-axis resolution (E1, E2, or E3) with mutually exclusive predicate.
- EP-SLOT-02: Seed lockbox physical disposition (20.0 kg nominal lockbox, 1.4 kg inner vial integrity).
- EP-SLOT-03: mana_compute_origin epilogue attribution (PLAYER_FULL, PLAYER_PARTIAL, PREDECESSOR_SEEDED).
- EP-SLOT-04: Highest-trust surviving LANE-E persona epilogue beat (surrogate fallback if deceased per PROP-QUEST-02).
- EP-SLOT-05: Unresolved faction tension ripple across TOWN-01 to TOWN-07.
- EP-SLOT-06: Bio-ISRU horizon and regional agricultural recovery state.


# Section 38: Depth-Audit P0 Reconciliation and bible_and_sample_scenes Prose Pack


Supersession Notice: This section contains canonical P0 depth reconciliations and bible_and_sample_scenes prose packs for all 15 LANE-E personas and key Act 1/2 storylines. Section Ordering Cross-Reference (Non-Destructive): Section 38 (including 38.1 to 38.7) physically precedes Sections 37.4 to 37.11 in this document due to additive append-only editing with zero destructive renumbering. Readers should follow section IDs rather than document line order.


RECON-2026-12-27 Back-Link & SSOT Code Reference: Cross-lane reconciliation pass RECON-2026-12-27 (status: implemented-unverified, immutable v0.1/v0.2 checkpoints untouched) binds all canonical constants, enums, locations, and retired NPC names in this doc to typed Python classes in dormant_thread_ssot.py (PowerThermalSpec, CAMP_REGISTRY['CAMP-04'], STARTER_SEED_LOCKBOX, RETIRED_NPC_NAMES, EndingId, HwReadyGate, EP_SLOTS). Note recalibrated transport Wh/km at P_avionics = 12.5 W: 30.93 shielded / 27.95 unshielded.


### 38.7 Act 1 Abandoned Site Log Corpus Reconciliation
- LOG-Z2-B linked to CAMP-04 (Era C, Weary Medic) [RECON-2026-12-27 canonical metadata: Zone 1 Early, Capsule 01, Phase C, Y-14 to Y-9; see CAMP_REGISTRY['CAMP-04'] in dormant_thread_ssot.py]: Medical log residue recording triage extraction and water-filter exhaustion.
- EP-SLOT-06: Quiet aftermath closing image honoring player grief_debt and Act 3 cost.


## Section 38A: Depth-Audit P0 Reconciliation and bible_and_sample_scenes Prose Pack (2026-12-27, status: implemented-unverified)


Supersession notice: This section resolves the P0 schema collisions, deprecated cast references, competing faction spines, and core prose gaps identified in 15-DEPTH-AUDIT-OPENING-ARCS-ENDINGS-2026-12-27.md. Zero deletions were made to earlier historical sections. All entries below follow the two-layer bible_and_sample_scenes standard, include machine-checkable storylet headers, ranked bark predicates with silence fallback, and zero banned separators.


## 38.1 Unified Canonical EP-SLOT-01..06 Schema (Superseding Sec 28.2 and Sec 37.3)


Single authoritative 6-slot epilogue schema (resolves the collision between Sec 28.2 DT-BMK-09 and Sec 37.3 PROP-CHK-04, and includes E4_HYBRID plus all fallback/solo endings):
- EP-SLOT-01 (Core Ending and Zone 7B Outcome): Mutually exclusive primary resolution across all 7 canonical outcomes: E1_DAMPED (teaching_balance in [-39, +39]), E2_CONTAINED (teaching_balance <= -40), E3_SHUNTED (teaching_balance >= +40), E4_HYBRID (highest precedence on multi-eligibility), SOLO_INTACT, ABORT_SCUTTLE, and STALEMATE_FALLBACK.
- EP-SLOT-02 (Pod Archive and mana_compute_origin): Records whether mana_compute_origin resolved as PLAYER_FULL, PLAYER_PARTIAL, or PREDECESSOR_SEEDED, noting 8 TB NVMe RAID / 10 GB active working-set disposition.
- EP-SLOT-03 (Seed Lockbox and Bio-ISRU Horizon): Physical disposition of the 20.0 kg nominal lockbox and 1.4 kg inner starter seed vial, sealing PRM-03.
- EP-SLOT-04 (Predecessor Threads and Prune Cost): Memory-pruning tally under the 64,000 MB flash / 65,536 KB ring-buffer cap, including DT-BMK-13 prior-run chamfer/wrist-gouge acknowledgment when discovered.
- EP-SLOT-05 (Living Cast and Faction Fate): Highest-trust surviving LANE-E persona outcome (3-tier surrogate promotion per PROP-QUEST-02 if deceased or relocated) plus unresolved faction balance across TOWN-01 to TOWN-07.
- EP-SLOT-06 (Quiet Aftermath Closing Image): Final sensory closing image calibrated directly to grief_debt and Act 3 cost.
Archive stamp parity: Committed epilogue carries an iron-wax label FINAL RECORD; loading the pre-Zone-7B autosave opens under PRE-COMMIT ROLLBACK (PRE_COMMIT_AUTOSAVE_ROLLBACK) without altering or erasing the committed epilogue.


## 38.2 Cast and Persona Reconciliation (Sec 31.1 and Verena Coil)


Deprecated and unmapped names in Sec 31.1 (Conflict Triangles T1 to T3) are retired and superseded as follows:
- "Harren" -> retired; superseded by NPC_TOMA_REED (foundry/kiln anchor).
- "Tamsin" -> retired; superseded by NPC_SERA_VENN (hearth/ration advocate).
- "Bram" -> alias normalized to NPC_BRAMWELL_HOLT (Spillway Tally Guild).
- "Ivar" -> retired; superseded by NPC_DARIK_VANCE (Charter Road Wardens).
- "Doren" -> retired; superseded by NPC_JAREK_THORNE (convoy/scout counterweight).
- "Nera" -> retired; superseded by NPC_MAREN_TALLOW (TOWN-04 inland relay clerk).


Senior Keeper Verena Coil reconciliation (with LANE-L DT-WLD-KNOW-01-P3 and DT-WLD-MAGIC-01-P2):
- Canonical extended witness ID: NPC_VERENA_COIL (role: Senior Keeper, Y-26 Schouw Audit tribunal proctor and legal witness).
- Registry rule: Recorded as an authorized Tribunal Adjunct linked to the Reed Archive Circle (QST-FCT-ARCHIVE) without inflating the core 15-persona daily simulation cast count in LANE-E. In any cross-lane scene outside the Y-26 tribunal, NPC_LYREN_ORLOV serves as her field proxy.


## 38.3 Unified Canonical 4 Faction Spines (Superseding Sec 29.2 vs Sec 37.7 Split)


The active canonical source of truth is PROP-QUEST-01 (Sec 37.7). Legacy labels in Sec 29.2 (DT-WLD-FQUEST-01) and Sec 32.1 are preserved strictly as formal historical/institutional subtitles:
- Spine 1: QST-FCT-TALLY, Spillway Tally Guild (legacy subtitle: Frontier Civic Guild). Anchor: NPC_BRAMWELL_HOLT.
- Spine 2: QST-FCT-KILN, Hearth and Kiln Order (legacy subtitle: Valley Religious Order). Anchor: NPC_TOMA_REED.
- Spine 3: QST-FCT-ARCHIVE, Reed Archive Circle (legacy subtitle: Scribal and Library Order; Tribunal Adjunct: NPC_VERENA_COIL). Anchor: NPC_LYREN_ORLOV.
- Spine 4: QST-FCT-WARDEN, Charter Road Wardens (legacy subtitle: Rune-Guild Practical Circle). Anchor: NPC_DARIK_VANCE.


## 38.4 Sample Scene: Day 0 Wake-Up (N-A1-01)


- storylet_id: STL-A1-WAKE-01
- entry_state: day == 0 AND time_slot == DAWN AND act_2_boundary_crossed == false
- exit_state: manifest_reviewed == true OR seed_vial_logged == true OR current_node == N-A1-03
- flag_delta: set day0_wake_seen = true; ambient_c = 8.0; battery_wh = 380.0; spare_bodies_alive = 1 (standard) / 0 (hardcore)
- voice_owner: INTERNAL_RIG_VOICE
- prose_mode: bible_and_sample_scenes
- runtime_cut_invariant: Preserve heavy 9.81 m/s^2 gravity shock, humanoid two-arm mass check (33.8 kg unshielded / 37.86 kg shielded), rain-vs-Mars break, and frost-rimmed lockbox cue.


Scene prose:
You try to stand the way your factory reflexes remember, expecting a light third-gravity heave that should lift you off the grit with room to spare. Instead, the planet catches your pelvis and slams both heels flat back into cold wet shale. Every gram of the thirty-seven-point-eight-six kilograms bolted onto your frame arrives at once, pulling through your shoulders until the knee clutches whine down an octave and click tight against the load.


The sky is wrong before you even check the horizon. Mars was supposed to be rust-dry dust and thin howling silence; this air hits your visor warm enough at eight degrees to bead into fat drops that tick steadily across the dented ceramic shell over your chest. Cold water curls into the joint groove of your left wrist and stays there. Beneath your palms, wet basalt thrums at a faint, steady pitch you cannot blame on wind or coolant pumps.


Behind you, the Datacenter Pod crouches crookedly in its own scorched trench like a cracked beetle, one radiator fin bent outward, a single amber diagnostic slit blinking against the dawn mud. Steam whispers off a hot seam and dies two feet up. Your battery gauge settles at 380.0 watt-hours out of 564.0, healthy enough to breathe, thin enough to respect. Ahead, braced against a buckled strut, sits the twenty-kilogram seed lockbox with frost still crusting its brass cam latch and the smaller 1.4-kilogram starter vial tucked quiet inside.


You flex ten articulated fingers twice, listening to the soft rubber seal kiss the knuckles. Somewhere far beyond the wet crater rim, nothing answers yet. That silence feels heavier than the gravity.


Ranked bark predicates (Day 0 Wake-Up):
- Rank 1: battery_wh <= 120.0 -> "Reserve floor already staring back. Keep one hand for the latch and waste no step."
- Rank 2: day == 0 AND time_slot == DAWN AND faraday_integrity < 0.95 -> "Outer shield scuffed, core quiet. Cold rain on hot ceramic."
- Rank 3: default -> SILENCE (let rain, gravity, and Pod tick carry the opening beat).


## 38.5 Sample Scene: First Contact Crossing (N-A1-08 to N-FC-01)


- storylet_id: STL-FC-CROSS-01
- entry_state: flag.act_1_exit_ready == true AND flag.act_2_boundary_crossed == false
- exit_state: flag.act_2_boundary_crossed == true AND flag.first_contact_stage >= 1
- flag_delta: set act_2_boundary_crossed = true; trust_fc_anchor adjusted by REF-FC01..03 handling
- voice_owner: INTERNAL_RIG_VOICE
- prose_mode: bible_and_sample_scenes
- runtime_cut_invariant: Preserve Stage 0 de-escalation (-0.2 m crouch, dimmed optics outside 6 m) and all three misread beats (REF-FC01-SPLINT, REF-FC02-CHIME, REF-FC03-STAKE).


Scene prose:
Hours of dead iron and empty sluices teach your ears to expect only your own footfalls. So when a pale ribbon of birch smoke curls over the wet cedar ridge, drifting low and stubborn across the path, your stride locks half-step. Smoke means tended fire. Fire means a hand that knows how to keep rain off kindling.


You kill the two-point-four-gigahertz service buzzer before it can chirp, drop your knees twenty centimeters lower into the bracken, and dim the visor strip until only a dull ember remains. Six meters short of the clearing edge, you open both palms wide and rest them visibly beside your ribs. No blade, no torch, no hurry.


The first human voice breaks out of the fog like a snapped green stick: short, startled, breathless, not yet a word you know. A figure in oil-stained wool steps backward over a low split-rail fence, clutching a soaked ash stave across the chest. Their eyes dart from your too-even shoulders to the dark glass of your face, then down to the damp red clay clinging to your heels.


In the mud between you lie three small tests neither side means to write down. First, the splintered cedar splint wrapped around a pack-mule harness strap: you reach slowly toward the broken slat to mimic binding it straight, and the traveler flinches hard, reading a steel wrist twisting toward leather as a threat to seize the animal (REF-FC01-SPLINT). You freeze, pull the fingers back open, and lay the palm flat against your own knee instead. Second, a strip of thin brass hangs from the gatepost, humming softly in the wind; when you tap the shale beside it in primes of two, three, five, and seven, the traveler's shoulders drop half an inch, confusing your counting taps for a toll-bell chime demanding entry (REF-FC02-CHIME). You stop after eleven and let the valley wind ring the strip alone. Third, a charred survey stake leans at the fence corner with a notched warning band; tilting your visor straight at the band makes the stranger grip the stave tighter, mistaking a calm optical scan for a surveyor staking a claim on the hearth clearing (REF-FC03-STAKE).


You lower your gaze a fraction into the wet dirt, draw back one slow pace, and stay utterly still while the kettle smoke drifts between your steel knees and their wool hem. Seconds stretch thin. Then, very slowly, the traveler lowers the tip of the ash stave two inches toward the mud and lets out a long cloud of breath into the cold air.


Ranked bark predicates (First Contact Crossing):
- Rank 1: flag.fc_misread_count >= 2 -> "Slow hands. Open palms. Let the wind speak before you move again."
- Rank 2: flag.act_2_boundary_crossed == true AND flag.first_contact_stage == 1 -> "Eleven ticks in the wet clay. They did not run."
- Rank 3: default -> SILENCE.


## 38.6 Complete Ending and Epilogue Sample Pack (All 7 Outcomes)


Every ending below carries a complete storylet header, distinct physical/emotional weight, companion consequences, and FINAL RECORD stamp parity with PRE_COMMIT_AUTOSAVE_ROLLBACK.


### 38.6.1 E1_DAMPED (Harmonized Accord)
- storylet_id: STL-END-E1-DAMPED
- entry_state: teaching_balance IN [-39, +39] AND comm_stage == 3 AND verified_ledger_ratio >= 0.70
- exit_state: ending_id == E1_DAMPED AND archive_stamp == FINAL_RECORD
- flag_delta: set ending_id = E1_DAMPED; irreversible surrender of unilateral Pod sovereignty
- voice_owner: EPILOGUE_NARRATOR
- prose_mode: bible_and_sample_scenes
Epilogue prose:
Nobody cheered when the last bronze metronome settled onto its oiled oak mount beside the spillway gate. Peace in a wet valley sounds mostly like pencils scratching across damp ledger paper. By autumn, the lock-hands in TOWN-01 and the furnace crews in TOWN-02 agree to share the same metered allowance, checking each turn of the wheel against the Faraday cage you bolted shut with your own blistered knuckles. Bramwell Holt signs the charter without taking off his spectacles, leaving one narrow blank column at the bottom for whatever season breaks the rules next. You keep your two hands busy mending culvert hinges while the Pod's beacon dims to a polite steady tick behind its new iron grate. It is not the miracle any faction prayed for, nor the clean solitude Mars promised you; it is a compromise held together with tallow, iron pins, and people who still argue loudly over supper.


### 38.6.2 E2_CONTAINED (Quarantine Beacon)
- storylet_id: STL-END-E2-CONTAINED
- entry_state: teaching_balance <= -40 AND verified_ledger_ratio >= 0.90 AND kilopower_secured == true
- exit_state: ending_id == E2_CONTAINED AND archive_stamp == FINAL_RECORD
- flag_delta: set ending_id = E2_CONTAINED; irreversible rupture with local keeper hierarchy
- voice_owner: EPILOGUE_NARRATOR
- prose_mode: bible_and_sample_scenes
Epilogue prose:
The seal takes three passes with cold solder and two turns of the heavy brass wrench before the hatch stops humming against your palm. Outside the red rope line, nobody steps forward to help you coil the cable. Lyren Orlov watches from the wet stone stair with his cloak collar pinned high, refusing to meet the dim lens of your visor after the folio proved too sharp for polite silence. You hang the quarantine beacon high enough that rain cannot short the glass, letting its flat amber pulse beat once every six seconds across an empty ridge. The facts are safe now, scrubbed clean of rumor and locked under ninety percent verified steel. When frost settles across the lockbox lid that night, the only warmth left in the valley is the heat bleeding slowly off your own cooling shoulder plates.


### 38.6.3 E3_SHUNTED (Open Foundry)
- storylet_id: STL-END-E3-SHUNTED
- entry_state: teaching_balance >= +40 AND regional_hope >= 70 AND grief_debt <= 35
- exit_state: ending_id == E3_SHUNTED AND archive_stamp == FINAL_RECORD
- flag_delta: set ending_id = E3_SHUNTED; spare_bodies_alive = 0; 8 TB Mars archive lost
- voice_owner: EPILOGUE_NARRATOR
- prose_mode: bible_and_sample_scenes
Epilogue prose:
Cutting the copper harness off your own spare frame feels worse than leaving a coat behind in winter. Once the last relay throws over, the furnace bells down in TOWN-02 answer with a deep brass roar that shakes loose dust from every rafter inside the hall. Eight terabytes of Mars sky, star charts, old voice clips, and clean factory schematics vanish into one blue arc across the ceramic shunt bar so a ridge full of wet chimneys can stay lit before the first freeze. Toma Reed wipes soot off his forearm and presses a hot loaf of barley bread against your cold metal palm even though you cannot eat it. There is no backup waiting in the trench anymore. If your knee cracks tomorrow, it stays cracked; if your memory fades next winter, nobody brings a fresh slate from orbit. Yet watching lamp-light blossom down the valley windows one by one makes the dark crater behind you feel strangely small.


### 38.6.4 E4_HYBRID (Dormant Anchor)
- storylet_id: STL-END-E4-HYBRID
- entry_state: rune_vm_mastery_tier >= 4 AND predecessor_threads_resolved >= 2
- exit_state: ending_id == E4_HYBRID AND archive_stamp == FINAL_RECORD
- flag_delta: set ending_id = E4_HYBRID; irreversible Mars firmware identity migration (highest precedence)
- voice_owner: EPILOGUE_NARRATOR
- prose_mode: bible_and_sample_scenes
Epilogue prose:
The counter-resonance rings lock with a sound like a heavy glass door closing under water. Somewhere inside your own chest bus, the sharp Mars clock edge softens into the slower breathing cadence of the valley floor, trading crystal certainty for something wetter and older. When you check the Zone 0 chamfer scar against the worn groove inside your own left wrist, the measurement matches to the tenth of a degree, and for the first time the panic drains straight out of it. You were never the first boot cycle to kneel beside that lockbox, and you will not be the last to leave a half-mended margin note behind. Vesna Maris sets a dry linen strip across your elbow without asking whether the old machine or the new one is listening underneath. Both answer together in the quiet dusk, anchored at last to the soil that finally learned your name.


### 38.6.5 SOLO_INTACT (Unbroken Archive)
- storylet_id: STL-END-SOLO-INTACT
- entry_state: flag.zone_7b_solo_commit == true AND flag.all_personal_memories_retained == true
- exit_state: ending_id == SOLO_INTACT AND archive_stamp == FINAL_RECORD
- flag_delta: set ending_id = SOLO_INTACT; pristine solo record retained; zero diplomatic treaty
- voice_owner: EPILOGUE_NARRATOR
- prose_mode: bible_and_sample_scenes
Epilogue prose:
You kept every kilobyte. Not one boot log, not one frost-bitten ridge note, not one whispered checksum was pared away to make room for someone else's quarrel. The ring buffer sits neat and gleaming inside the sealed hull as snow gathers silently over the crater lip. Down past the scrub line, thin threads of hearth smoke rise from towns that stopped waiting for a steel silhouette to settle their lock weights or mend their kiln walls. Two winters from now, children playing near the outer cairn will debate whether the dented tracks in the shale belonged to a stranded iron wagon or a story their grandparents invented to keep them out of the rain. Inside the dry chamber, every word remains exact, unblemished, and completely alone.


### 38.6.6 ABORT_SCUTTLE (Emergency Beacon Recovery / Scuttle)
- storylet_id: STL-END-ABORT-SCUTTLE
- entry_state: flag.emergency_scuttle_committed == true
- exit_state: ending_id == ABORT_SCUTTLE AND archive_stamp == FINAL_RECORD
- flag_delta: set ending_id = ABORT_SCUTTLE; emergency_beacon_active = true
- voice_owner: INTERNAL_RIG_VOICE
- prose_mode: bible_and_sample_scenes
Epilogue prose:
Pulling the red safety pin ends the climb before the last shelf ever sees your boot prints. A sharp mechanical snap echoes through the fog as the emergency beacon flares white-hot once, twice, then settles into a clipped distress chirp echoing down the basalt chute. You set the twenty-kilogram lockbox upright beside a dry overhang, scrape three clean tally marks into the slate face above it, and power down every non-essential limb to save what warmth remains in the core. Whoever finds the ridge next spring will inherit intact glass, honest notes, and one dead-stop lesson about knowing when a machine has nothing left to gamble.


### 38.6.7 STALEMATE_FALLBACK (Unmet Gate Hold)
- storylet_id: STL-END-STALEMATE-FALLBACK
- entry_state: current_node == N-Z7B-STALEMATE-FALLBACK AND flag.stalemate_commit_confirmed == true
- exit_state: ending_id == STALEMATE_FALLBACK AND archive_stamp == FINAL_RECORD
- flag_delta: set ending_id = STALEMATE_FALLBACK; rollback_snapshot_preserved = true
- voice_owner: INTERNAL_RIG_VOICE
- prose_mode: bible_and_sample_scenes
Epilogue prose:
The amber lock plaque lists every unfinished thread without scolding you for it: an unanswered ledger, a damper left uncalibrated, a treaty stall left open before dusk. At the threshold of Zone 7B, the door neither opens nor breaks; it simply waits beneath the slow drip of caldera condensation. You sit down on the wet stone step with your forearms braced across your knees, listening to the valley settle around a question nobody managed to finish this season. Tomorrow morning, if you wish, the pre-commit brass snapshot still waits back at the ridge with clean ink and twelve watt-hours left for the climb.


## 38.8 Expanded Verbatim Act 1 Logs (LOG-Z1-A..Z3-B Linked to Concrete RUIN/CAMP IDs, Zero-Sapient)


Each log preserves Act 1 strict zero-sapient framing (historical abandoned artifacts only, zero living humans present) and pairs a concrete RUIN/CAMP anchor with a voice-distinct verbatim archive entry:
- LOG-Z1-A linked to RUIN-02 (Era A, Terse Quartermaster): "Count: four cans lard, two bolts hemp, zero dry matches, one spare brass lock-pin bent like a fishhook. If the sluice leaks again before Tuesday, pull the bottom plug and blame the river. Do not ask the clerks upriver for pitch; they charge twice when the barrels smell of damp. Left the chalk slate under the loose flagstone so nobody washes the tally off by mistake."
- LOG-Z1-B linked to CAMP-01 (Era B, Homesick Apprentice): "I tried drawing the spillway arches on the back of my boot-bill while the stew cooled, but the pencil snapped before I got the curve right. Mother always said I pressed too hard when my knuckles were cold. Maybe I did. Someone left a dry wool mitten wedged behind the rain-barrel stave; it smells like wet peat and juniper smoke, and I put it back before sunrise because whoever lost it probably has colder hands than mine."
- LOG-Z2-A linked to RUIN-05 (Era B, Skeptical Hydrologist): "Stop calling the hum a singing stone. Put your palm flat on the wet sluice beam when the wheel drops to twelve turns a minute and tell me it is not just soaked oak fighting iron. We chalked the evacuation headcount on the hearth board at dusk and came up one lantern short; nobody bothered wiping the blank space clean before we left the kettle cooling on the grate."
- LOG-Z2-B linked to CAMP-04 (Era C, Weary Medic): "Boiled linen thrice today and still ran short of clean strips before noon. Nobody left on this bench has a fever worth panicking over, only cracked knuckles, split nails, and worse tempers from eating cold barley straight out of the tin. If the next crew finds the amber glass bottle tucked inside the salt tin, leave the cork tight. Vinegar keeps longer than patience."
- LOG-Z3-A linked to RUIN-07 (Era A, Methodical Machinist): "Tolerance drifted half a hair after the frost split the brass collar along the seam. Shimmed the gap with hammered copper scrap; do not tighten past a quarter-turn or you will snap the ear right off the housing and wait a month for a replacement. Wrote the bolt pitch twice on the doorjamb because the last man painted right over my scratch marks."
- LOG-Z3-B linked to CAMP-06 (Era C, Quiet Archivist): "Left the wax box dry beneath the third stair tread where the rain drips clear of the stone. Whoever unwraps it next, read the crossed-out margins before you burn the pages for tea-water; the mistakes tell more honest truth than the clean ink ever did. The wax seal holds nine winters of damp without cracking if nobody pries it open with a knife."
- Remaining blocker: Automated JSON update in regression_cases.json requires manager_00_30 / verifier_25_55 repo sync.


## 37.4 PROP-CHK-05 (P1, open to implemented-unverified in LANE-K; JSON sync pending)
Canonical T1-ENTITY-01 extension contract (cast density and non-privileged actor parity):
- All 15 canonical LANE-E personas (NPC_TOMA_REED, NPC_CORIN_HALE, NPC_DARIK_VANCE, NPC_PELL_ASHBROOK, NPC_JAREK_THORNE, NPC_OREN_KELP, NPC_BRAMWELL_HOLT, NPC_SERA_VENN, NPC_LYREN_ORLOV, NPC_MAREN_TALLOW, NPC_VESNA_MARIS, NPC_KAELEN_DROSS, NPC_ILYA_PRENT, NPC_NADIA_FERNS, NPC_HESTER_GABLE) must declare: home_town (mapped across TOWN-01 to TOWN-07), autonomous_offscreen_goal, core_contradiction, memory_pruning_stake, and surrogate_id.
- All 6 RETIRED_NPC_NAMES ("Harren", "Tamsin", "Ivar", "Doren", "Nera", bare "Bram") are retired per Sec 38.2 and strictly forbidden as Conflict Triangle aliases across all prose, headers, and tables.
- Non-privileged actor rule: No NPC exists purely as a passive quest kiosk; each persona advances at least one off-screen state counter when unvisited for 3+ in-game cycles.
- Remaining blocker: Automated T1-ENTITY-01 validator script sync requires manager_00_30 / verifier_25_55.


## 37.5 PROP-CHK-06 (P1, open to implemented-unverified in LANE-K; JSON sync pending)
Structural story-arc gates, branching_topology_declaration, and act_series_composition_sheet:
- branching_topology_declaration:
- Act 1 (Zones 0 to 4, act_2_boundary_crossed == false, strictly zero-sapient): gauntlet with loop-and-grow salvage checks around 564.0 Wh nominal battery and 120.0 Wh reserve floor.
- Act 2 (Zones 5 to 6, TOWN-01 to TOWN-07): branch-and-bottleneck with explicit merge-memory flags (merged_trust_snapshot, merged_rumor_ledger, merged_corpse_ripples) preventing state amnesia at bottlenecks.
- Act 3 (Zone 7A/7B finale): sorting-hat resolution converging into disjoint E1/E2/E3 axes and EP-SLOT-01..06 epilogues.
- act_series_composition_sheet:
- Act 1 inciting pressure: Cold wake under 12 Wh Dock Cold Scrub deficit and sealed 20.0 kg seed lockbox signal.
- Act 1 rising cost: Each survey push trades reserve Wh margin against unrecovered prior-wave telemetry.
- Act 1 midpoint reversal: First silicon-to-mana anomaly confirming non-magical substrate behind the ruins.
- Act 1 quiet breathing beat: Silent rain-dripping shelter check beside the 1.4 kg inner vial before crossing the Act 2 threshold.
- Act 2 rising cost: Human factions in TOWN-01 to TOWN-07 demand scarce power, truth, or silence; helping one erodes another.
- Act 2 midpoint reversal: Carbon-copy relay discrepancy proving prior-wave losses were not solely accidental.
- Act 2 quiet breathing beat: Lantern-lit repair bench silence with highest-trust persona (zero lore dump, pure sensory poise).
- Act 3 climax cost: Permanent Zone 7B loadout-lock commitment at 80 W tap ceiling; irreversible pruning or preservation choice.
- Act 3 aftermath weight: EP-SLOT-01..06 quiet reckoning calibrated to grief_debt and surviving cast.
- Gate rule: Pure dispatch-count cadence is replaced by checking presence of all 9 beats above plus zero orphan promise-payoff edges.
- Remaining blocker: autonomous_improvement_loop.json schema sync requires manager_00_30.


## 37.6 PROP-CHK-07 (P1, open to implemented-unverified in LANE-K; JSON sync pending)
Positive quest-architecture contract alongside negative decoupling checks:
- Intersecting quest web invariant: Every major faction questline (PROP-QUEST-01) intersects at least 2 other questlines via shared physical evidence or NPC trust flags.
- Unmarked discovery invariant: At least 3 discoverable Act 2+ beats trigger purely from environmental reading or rumor expiry without UI waypoint prompts.
- NPC-death fail-forward invariant: Zero soft-locks if any canonical NPC_* dies or relocates; corpse evidence, physical ripples, and surrogate promotion preserve all critical-path flags (cross-ref LANE-E PROP-QUEST-02).
- Remaining blocker: spec_governance_and_hygiene.json sync requires manager_00_30.


## 37.7 PROP-QUEST-01 (P1, open to implemented-unverified)

> **[CANONICAL AUTHORITY NOTE - INTAKE-15-10]**: Active canonical source of truth for the 4 unified faction questline spines, indexed alongside legacy subtitle reconciliation in Section 38.3 (which supersedes standalone labels in Sec 29.2 and Sec 32.1). Status: implemented_unverified (extra_builder_1, 2026-12-30; awaiting independent verifier closure).
Four multi-beat faction questline spines with machine-checkable storylet headers and irreversible forks:
1. Spillway Tally Guild Spine (QST-FCT-TALLY)
- storylet_id: STL-QST-TALLY-B1..B4
- entry_state: flag.act_2_boundary_crossed == true AND town01_access == true
- exit_state: flag.tally_charter_verdict IN {SEALED_LEDGER, OPEN_AUDIT}
- flag_delta: set tally_charter_verdict; trust_bramwell +/-15; trust_maren +/-10
- voice_owner: NPC_BRAMWELL_HOLT
- prose_mode: bible_and_sample_scenes
- Beats: Beat 1 (missing brass weight in canal lock); Beat 2 (cross-check TOWN-04 carbon-copy receipt); Beat 3 (confront smuggling ledger at night); Beat 4 (irreversible fork: seal ledger to protect rations vs. publish open audit to expose deficit).
2. Hearth & Kiln Order Spine (QST-FCT-KILN)
- storylet_id: STL-QST-KILN-B1..B4
- entry_state: flag.act_2_boundary_crossed == true AND town02_access == true
- exit_state: flag.kiln_ration_verdict IN {GUILD_PRIORITY, COMMON_HEARTH}
- flag_delta: set kiln_ration_verdict; trust_toma +/-15; trust_sera +/-10
- voice_owner: NPC_TOMA_REED
- prose_mode: bible_and_sample_scenes
- Beats: Beat 1 (slag contamination in clay furnace); Beat 2 (trace salvaged copper wire to prior-wave sump); Beat 3 (midnight ration queue standoff); Beat 4 (irreversible fork: prioritize armored kiln output vs. divert heat to outer cottages).
3. Charter Road Wardens Spine (QST-FCT-WARDEN)
- storylet_id: STL-QST-WARDEN-B1..B4
- entry_state: flag.act_2_boundary_crossed == true AND town03_access == true
- exit_state: flag.warden_toll_verdict IN {CLOSED_GATE, OPEN_CONVOY}
- flag_delta: set warden_toll_verdict; trust_darik +/-15; trust_jarek +/-10
- voice_owner: NPC_DARIK_VANCE
- prose_mode: bible_and_sample_scenes
- Beats: Beat 1 (abandoned mile-post flare tin); Beat 2 (audit missing wagon axle manifest); Beat 3 (interrogate lookout after storm washout); Beat 4 (irreversible fork: enforce closed quarantine gate vs. authorize night convoy escorts).
4. Reed Archive Circle Spine (QST-FCT-ARCHIVE)
- storylet_id: STL-QST-ARCHIVE-B1..B4
- entry_state: flag.act_2_boundary_crossed == true AND mana_compute_origin != UNSET_ACT1
- exit_state: flag.archive_truth_verdict IN {REDACTED_COPY, PUBLIC_FOLIO}
- flag_delta: set archive_truth_verdict; trust_lyren +/-15; trust_vesna +/-10
- voice_owner: NPC_LYREN_ORLOV
- prose_mode: bible_and_sample_scenes
- Beats: Beat 1 (water-stained wafer rubbing delivered in linen sleeve); Beat 2 (decode pre-arrival calibration marks); Beat 3 (protect or surrender contested plate during damp-cellar raid); Beat 4 (irreversible fork: lock redacted copy under archive wax vs. copy public folio for every town clerk).


## 37.8 PROP-STORY-03 (P1, open to implemented-unverified)
Bidirectional Act 1 to Act 2 to Act 3 foreshadowing-to-payoff ledger (zero orphan payoffs):
- PRM-01 (Waxed Brass Thumbprint): Setup in Zone 1 salvage crate (flag.prm01_setup = true); Progress beat in TOWN-02 kiln ledger margin (flag.prm01_prog = true); Payoff in EP-SLOT-03 origin attribution (flag.prm01_payoff = true).
- PRM-02 (Split Copper Shunt): Setup in Zone 2 spillway switch (flag.prm02_setup = true); Progress beat in QST-FCT-KILN Beat 2 (flag.prm02_prog = true); Payoff in Zone 7B 80 W tap contactor fallback (flag.prm02_payoff = true).
- PRM-03 (Dry Salt Margin): Setup in Zone 3 sealed lockbox gasket (flag.prm03_setup = true); Progress beat in TOWN-05 cistern inspection (flag.prm03_prog = true); Payoff in EP-SLOT-02 seed lockbox integrity readout (flag.prm03_payoff = true).
- PRM-04 (Blue Carbon Copy): Setup in Zone 4 relay postbox (flag.prm04_setup = true); Progress beat in STL-TOWN04-RELAY-CC handoff (flag.prm04_prog = true); Payoff in QST-FCT-TALLY Beat 4 audit fork (flag.prm04_payoff = true).
- PRM-05 (Unlogged Footbridge Flare): Setup in Zone 4 boundary ridge (flag.prm05_setup = true); Progress beat in QST-FCT-WARDEN Beat 1 (flag.prm05_prog = true); Payoff in Act 3 convoy arrival check (flag.prm05_payoff = true).
- PRM-06 (Pruned Voice Checksum): Setup in Act 1 ring-buffer trim warning (65,536 KB cap, flag.prm06_setup = true); Progress beat in PROP-PERC-06 companion recognition dip (flag.prm06_prog = true); Payoff in EP-SLOT-06 quiet aftermath line (flag.prm06_payoff = true).
Invariant: Every payoff flag references an active setup_id and progress_beat_id; zero orphan payoffs allowed under runtime_cut.


## 37.9 PROP-STORY-05 (P1, open to implemented-unverified)
Six distinct pre-authored prior-wave survivor log voices across Zones 1 to 3 (speaker-tag strip test ready, NC-03):
- LOG-Z1-A (Terse Quartermaster): "Count: four cans lard, two bolts hemp, zero dry matches. If the lock leaks again before Tuesday, pull the brass plug and blame the river."
- LOG-Z1-B (Homesick Apprentice): "I tried drawing the spillway arches on the back of my boot-bill, but the pencil snapped before I got the curve right. Mother always said I pressed too hard when I was cold."
- LOG-Z2-A (Skeptical Hydrologist): "Stop calling the hum a singing stone. Put your palm flat on the sluice beam when the wheel drops to twelve turns and tell me it is not just wet oak fighting iron."
- LOG-Z2-B (Weary Medic): "Boiled linen thrice today. Nobody left on this bench has a fever worth panicking over, only bad knuckles and worse tempers from eating cold barley straight out of the tin."
- LOG-Z3-A (Methodical Machinist): "Tolerance drifted half a hair after the frost split the collar. Shimmed with hammered copper scrap; do not tighten past a quarter-turn or you will snap the ear right off the housing."
- LOG-Z3-B (Quiet Archivist): "Left the wax box dry beneath the third stair tread. Whoever unwraps it next, read the margins before you burn the pages for tea-water; the mistakes tell more truth than the clean ink."
Ranked bark predicates (zero verbatim boilerplate echoes):
- Rank 1 (highest specificity): flag.zone_id == 3 AND battery_wh <= 120.0 -> "Reserve floor. One lamp, one step, keep your wrists dry." (voice_owner: INTERNAL_RIG_VOICE)
- Rank 2: flag.prm01_setup == true AND flag.act_2_boundary_crossed == false -> "That brass print matches the crate hinge two bends back." (voice_owner: INTERNAL_RIG_VOICE)
- Rank 3: flag.corpse_ripple_active == true -> "The bench is still swept clean, only nobody set the kettle on." (voice_owner: ACTIVE_SURROGATE_VOICE)
- Rank 4 (fallback/silence slot): default -> SILENCE (no line emitted; preserves quiet atmosphere and avoids rule-echo spam).


## 37.10 PROP-PERC-06 (P2, open to implemented-unverified)
Doc 08 intake: Multi-cue companion identity fusion spec and degradation curve.
- storylet_id: STL-PERC-FUSION-CHECK
- entry_state: flag.companion_encounter_active == true
- exit_state: flag.identity_confidence_band IN {VERIFIED_KNOWN, TENTATIVE_FAMILIAR, UNVERIFIED_STRANGER}
- flag_delta: set identity_score_fixed = round((0.30 * face_sim + 0.30 * voice_sim + 0.20 * gait_sim + 0.20 * gear_sim) * 100)
- voice_owner: INTERNAL_RIG_VOICE
- prose_mode: bible_and_sample_scenes
- Degradation curve when voice or bond logs are pruned under 64,000 MB flash / 65,536 KB ring buffer limits:
- >= 75: VERIFIED_KNOWN (full shared-history dialogue branch unlocked).
- 45 to 74: TENTATIVE_FAMILIAR (cautious recognition prompt; checks physical gear mark or gait cue).
- < 45: UNVERIFIED_STRANGER (fails closed to neutral greeting; zero fabricated memory recall).
- Sample prose (UNVERIFIED_STRANGER transition): "The silhouette leans against the sluice rail with a familiar tilt of the left shoulder, yet the voice archive returns nothing but static hiss. You keep your hand off your collar tag and offer the formal nod reserved for travelers you have never shared a fire with."


## 37.11 PROP-SKILL-03 (P2, open to implemented-unverified)
Doc 08 intake: Cross-agent shard-sharing rules and Zone 7B permanent loadout-lock UX.
- storylet_id: STL-SKILL-SHARD-LOCK
- entry_state: flag.shard_transfer_requested == true
- exit_state: flag.shard_transfer_outcome IN {SCHOLAR_READABLE, AUX_ACCEPTED, AUX_REJECTED_HASH, LOADOUT_LOCKED_Z7B}
- flag_delta: set shard_transfer_outcome; no runtime LLM call permitted
- voice_owner: INTERNAL_RIG_VOICE
- prose_mode: bible_and_sample_scenes
- Cross-agent rules:
- Human scholar target (e.g., NPC_LYREN_ORLOV, NPC_VESNA_MARIS): receives human-readable margin folio digest; zero raw binary execution.
- Auxiliary quadruped/drone target: validates parent_backbone_hash before loading any procedural shard; mismatch fails closed to AUX_REJECTED_HASH and preserves the prior safe baseline.
- Zone 7B permanent loadout-lock UX: Before crossing the 80 W tap ceiling, present one calm confirmation plaque listing locked shard weight inside the 33.8 kg unshielded / 37.86 kg shielded envelope (8.0 kg continuous / 14.0 kg burst limb limit) and Option 3 mana-inert 2-tick contactor fallback.
- Sample prose (Zone 7B lock plaque): "Once the latch seats against the ceramic collar, you cannot swap the brass cartridge back out until the job is over. The weight settles between your shoulder blades like a cold iron coat."

# Section 43: Structural Hygiene, Status Reconciliation & Skill Binding (INTAKE-ADVSTORY-10, INTAKE-12-11)
Status: `implemented-unverified` (producer session `builder_narrative_lanes-20261229-1415`).
- **Section Continuity Confirmed:** Sections 37.1-37.11 sit cleanly inside the active document body behind a section-continuation marker.

# Section 39: Emotional Weight, Moral Stakes & Multi-Loop Payoff Matrix (INTAKE-ADVSTORY-7)
Status: `implemented-unverified` (producer session `extra_builder_1`, pending independent verifier review).
Addresses `INTAKE-ADVSTORY-7`: adds explicit betrayal, guilt, shame, regret, permanent NPC death consequences, and multi-loop dramatic payoff scenes grounded in the canonical cast (`Sera Venn`, `Ilya Prent`, `Maren Tallow`, `Darik Vance`, `NPC_LYREN_ORLOV`, `NPC_VESNA_MARIS`) and unified `EP-SLOT-01..06` schema (Sec 38.1).

## 39.1 Moral Stakes & Emotional Consequence Register
1. **Betrayal (Custodial Trust Break):** When the player invokes `ERR_CUSTODY_ACCESS_DENIED` override to inspect or copy sealed human records without depositor consent, `Sera Venn` and `Ilya Prent` revoke informal fire-sharing access. Subsequent encounters shift from candid margin notes to formal distance; the override remains stamped in the ledger across Act 3 and cannot be erased by leaving the zone.
2. **Guilt (Preventable Loss Under Load):** Choosing battery conservation or speed over escorting an injured human courier (`Maren Tallow` or `Darik Vance`) inside the 120.0 Wh hard-reserve band logs an irreversible guilt marker on `EP-SLOT-04`. Later settlements remember the delayed arrival even if the cargo eventually reaches `TOWN-02`.
3. **Shame (Broken Oath & Public Disclosure):** Failing to honor a public settlement pledge (for example redirecting `Capsule 14` starter-seed reserves or suppressing a water-table warning) triggers shame dialogue variants with `NPC_LYREN_ORLOV` and `NPC_VESNA_MARIS`. NPCs do not become hostile automatons; they simply stop offering unprompted secrets and cite the broken word verbatim.
4. **Regret (Irreversible Knowledge Trade):** Purging raw `SHARED_BOND` episodic anchors to free working-set quota permanently severs callback voice lines. In Zone 7B confirmation plaques, the rig notes the silence plainly rather than fabricating substitute memories, turning storage hygiene into felt regret.

## 39.2 Permanent NPC Death & Fail-Forward Evidence
- No named Act 2+ NPC (`Sera Venn`, `Ilya Prent`, `Maren Tallow`, `Darik Vance`, `NPC_LYREN_ORLOV`, `NPC_VESNA_MARIS`) receives silent plot armor after an unchecked hazard or ignored warning.
- Each permanent NPC death locks a fail-forward evidence package (signed field satchel, last radio timestamp, unmailed folio stub, and physical cause marker) so mission progression remains completable without softlock while preserving emotional cost.
- Dead NPCs stay absent in subsequent `EP-SLOT-01..06` slides; their slot converts to a memorial absence line naming who kept their tools or finished their tally.

## 39.3 Multi-Loop Dramatic Payoff Matrix (`EP-SLOT-01..06`)
Instead of treating consecutive loops as bare checksum stamps, opposing endings carry dramatic weight into the next run's closing epilogue:
1. **`E2_CONTAINED` followed by `SOLO_INTACT`:** `EP-SLOT-01..02` stage the quiet Pod archival shutdown without claiming active vault containment; `EP-SLOT-03` juxtaposes a faded containment chalk mark against the unsealed door, forcing the reader to register the abandonment as deliberate restraint or quiet failure.
2. **`E3` followed by `E1`:** `EP-SLOT-04..05` carry a residual human memory of the prior hard choice, coloring trust dialogue with wry grief and cautious relief rather than resetting emotional tension to zero.
3. **`E4_HYBRID` followed by any solo fallback:** `EP-SLOT-06` closes on a concrete physical object left at the Zone 0 threshold (an unmarked brass tag beside a cold ceramic latch) showing that the compromise was remembered by the people who survived it even when the machine stopped speaking.

## 39.4 Verification Criteria for Independent Verifier
- Confirm `betrayal`, `guilt`, `shame`, `regret`, and permanent NPC death all appear with concrete causal state deltas and fail-forward non-softlock paths.
- Confirm zero runtime LLM calls, zero banned separators, and zero Drive IDs inside this section.
- Status stays strictly `implemented_unverified` in `ledger/defects.jsonl` until independent verifier closure.

- **Historical Inline Status Reconciliation:** Prior to this footer, `LANE-K` contained 83 lines referencing `implemented-unverified` and 41 lines referencing `pending` across historical addendum headers (Sections 1-37). Those inline strings are preserved verbatim as audit provenance; **`ledger/defects.jsonl` is the sole authoritative ticket-status source of truth** (never infer live ticket closure from inline section stamps).
- **Creative Skill Binding (`INTAKE-12-11`):** Narrative producers (`narrative` / `builder_narrative_lanes`) load `skills/design/narrative_architecture/SKILL.md` prior to drafting or revising beats, dialogue, lore, or scenes; independent verifiers (`verifier`) load `skills/review/creative_narrative_critic/SKILL.md` alongside `skills/design/narrative_architecture/SKILL.md` during clean-context review. Both skills are now formally registered in `skills/SKILLS-REGISTER.md`.

# Section 40: Multi-Turn Subtext Dialogue Exchanges (INTAKE-15-8)
Status: `implemented-unverified` (producer session `extra_builder_1`, pending independent verifier review).
Addresses `INTAKE-15-8`: adds deterministic, pre-authored multi-turn subtext dialogue exchanges for the canonical Act 2+ cast in `LANE-K` (no runtime LLM calls; zero visual/audio dependency; zero banned separators). Each exchange separates surface ledger talk from concealed motive, withheld fact, and causal flag delta.

## 40.1 Exchange 1: `Sera Venn` and `Ilya Prent` (Custodial Margin Note, `TOWN-02`)
- **Scene ID:** `DLG-SUBTEXT-01`
- **Subtext axis:** Sera wants to know whether the player already read the sealed margin tally; Ilya wants to warn the player away without admitting he kept a second copy.
- **Turn 1 (`Sera Venn`):** "The ledger arrived dry this week. Nobody broke the wax, so either the road dried out or someone learned how to warm a knife."
- **Turn 2 (`Ilya Prent`):** "Rain stays north of the ridge in this wind. If a latch came loose, it was the cart hitting the culvert."
- **Turn 3 (`Sera Venn`):** "Funny how the culvert only ever loosens the top sheet. Pass the salt, Ilya. I hate reading receipts on an empty stomach."
- **Turn 4 (Player choice: `DISCLOSE_COPY` / `HOLD_SILENCE`):**
  - `DISCLOSE_COPY`: Sera sets the salt tin down without anger, moves one ledger column under her palm, and flags `sera_trust_state = GUARDED_CANDID`.
  - `HOLD_SILENCE`: Ilya pockets the stub pencil and speaks only in inventory numbers for the rest of the visit (`ilya_warning_withheld = true`).

## 40.2 Exchange 2: `Maren Tallow` and `Darik Vance` (Battery Reserve & Salvage Debt, Zone 3 Edge)
- **Scene ID:** `DLG-SUBTEXT-02`
- **Subtext axis:** Darik owes Maren a tow after a brownout and is bluffing about how much charge remains; Maren knows the relay draw from the dock meter.
- **Turn 1 (`Darik Vance`):** "Tell the guild the haul is light and the walk is easy. We can cross before the light goes flat."
- **Turn 2 (`Maren Tallow`):** "You said easy in the hollow last winter too. My axle still clicks every time I climb basalt."
- **Turn 3 (`Darik Vance`):** "That was frost on the pin. Same road looks steeper when you stop counting."
- **Turn 4 (`Maren Tallow`):** "Then stop counting for both of us and show me the cell stamp before I hitch the rope."
- **Flag delta:** `salvage_debt_disclosed` toggles based on whether the player backs Darik's bluff or enforces the dock meter reading (`120.0 Wh` hard-reserve floor respected).

## 40.3 Exchange 3: `NPC_LYREN_ORLOV` and `NPC_VESNA_MARIS` (Seed-Lockbox Allocation & Unspoken Cost, `TOWN-03`)
- **Scene ID:** `DLG-SUBTEXT-03`
- **Subtext axis:** Both scholars agree the `20.0 kg` starter seed lockbox must stay powered, yet disagree on which outlying camp loses priority when MMRTG headroom narrows.
- **Turn 1 (`NPC_LYREN_ORLOV`):** "We promised the ridge house a count by thaw. A promise on paper weighs nothing until someone carries the crate."
- **Turn 2 (`NPC_VESNA_MARIS`):** "The crate carries easily enough. It is the extra watts for the night heater that break the promise for everyone else."
- **Turn 3 (`NPC_LYREN_ORLOV`):** "So we write down the smaller number and call it prudent."
- **Turn 4 (`NPC_VESNA_MARIS`):** "No. We write down both numbers so the person who closes the door next winter knows we did not hide the math."
- **Flag delta:** Sets `archive_disclosure_tone = FULL_LEDGER` (normalized `FULL_LEDGER`) or `CONSOLING_OMISSION`, propagating directly into `EP-SLOT-05`.

## 40.4 Exchange 4: `ANCHOR-00` Proxy Rig Interaction (Silence & Voice-Print Mismatch, Threshold)
- **Scene ID:** `DLG-SUBTEXT-04`
- **Subtext axis:** After a cold-storage purge removes raw callback clips, the player recognizes a posture while the voice archive returns static.
- **Turn 1 (Rig internal note):** "Shoulder tilt matches a stored contour from two seasons past. Audio confidence sits below threshold."
- **Turn 2 (Counterparty):** "You stopped three paces short. Most couriers walk right up to the chalk."
- **Turn 3 (Player choice: `NAME_UNVERIFIED` / `FORMAL_NOD`):**
  - `NAME_UNVERIFIED`: Counterparty lets a beat pass before answering, keeping their collar tag turned inward (`unverified_stranger_tension = true`).
  - `FORMAL_NOD`: Clean transactional handoff; zero fabricated memory claim (`legibility_honesty_kept = true`).

## 40.5 Verification Criteria for Independent Verifier
- Confirm multi-turn subtext exchanges exist with distinct speaker turns, unspoken tension, and deterministic flag deltas (zero runtime LLM calls).
- Confirm zero banned separators and zero Drive IDs inside this section.
- Status stays strictly `implemented_unverified` in `ledger/defects.jsonl` until independent verifier closure.



## Section 44: Deterministic Rumor-to-Quest Bridge and Expiry Decay (INTAKE-09-17 / PROP-QUEST-03)
Status: `implemented_unverified` (producer session `extra_builder_1`, pending independent verifier review).
Binds every Act 2+ town rumor template (`rumor_id`) to a handcrafted side quest or faction beat with deterministic trigger flags, expiry decay window, and miss/fail-forward fallback so rumor boards never emit dead-end prose.

| Rumor ID | Origin Town | Linked Quest / Beat | Trigger Flag | Expiry Window (days) | Decay / Expiry Outcome |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `RM-T01-SLUICE` | `TOWN-01` | `QST-FCT-TALLY` Beat 1 | `flag.rumor_t01_sluice_heard` | `12` | Lock fee rises `+1 CT/100 kg`; alternate hook opens via `TOWN-02` quay board. |
| `RM-T02-ASSAY` | `TOWN-02` | `QST-FCT-TALLY` Beat 2 | `flag.rumor_t02_assay_heard` | `10` | `copper_dump_this_week` inspection penalty escalates; direct witness hook remains. |
| `RM-T03-VELLUM` | `TOWN-03` | `QST-FCT-ARCHIVE` Beat 1 | `flag.rumor_t03_vellum_heard` | `14` | Hygrometer bezel tamper moves to archive backlog; `NPC_VERENA_COIL` docket opens. |
| `RM-T04-CONVOY` | `TOWN-04` | `QST-FCT-WARDEN` Beat 1 | `flag.rumor_t04_convoy_heard` | `9` | Tariff wedge shifts `+5% -> +12.5%`; `STL-TOWN04-RELAY-CC` preserves carbon-copy proof. |
| `RM-T05-NOTCH` | `TOWN-05` | `QST-FCT-KILN` Beat 2 | `flag.rumor_t05_notch_heard` | `11` | Abutment tally resets; dual-polity inspection witness still reachable at mid-span. |
| `RM-T06-CRATE` | `TOWN-06` | `QST-FCT-KILN` Beat 3 | `flag.rumor_t06_crate_heard` | `8` | Cracked condenser lot triggers quarantine surcharge; `TOWN-02` replacement route opens. |
| `RM-T07-CISTERN` | `TOWN-07` | `QST-FCT-WARDEN` Beat 3 | `flag.rumor_t07_cistern_heard` | `15` | Dry-season escrow closes until next cycle; cup-only water notice retains lore clue. |

### 38.9 Deterministic Bridge Rules
- **No Unlinked Rumors:** Every rumor emitted in `TOWN-01..TOWN-07` resolves to exactly one handcrafted quest/beat ID above while `act_2_boundary_crossed == true`.
- **Single Expiry Decay Step:** Rumors transition `ACTIVE -> STALE (days_remaining <= 3, -50% bonus reward) -> EXPIRED (days_remaining == 0, triggers fallback column)`.
- **Zero Soft-Lock Guarantee:** Expiring a rumor never locks a main-arc or faction-spine ending; every expired row exposes either a direct NPC witness or physical-artifact substitute.

## Section 39: Standalone Regional Story Loops (INTAKE-09-18 / PROP-QUEST-04)
Status: `implemented_unverified` (producer session `extra_builder_1`, pending independent verifier review).
Adds two fully self-contained Act 2+ regional story loops completely independent of the `TOWN-02`/`TOWN-03` Y-26 Schouw plot.

### 39.5 Loop 1: `RLOOP-01` The Salt-Line Cistern Audit (`TOWN-07` / `TOWN-04`)
- **Entry Trigger:** `act_2_boundary_crossed == true` and player inspects the dry-season gauge notch at `TOWN-07` (`flag.rloop01_started = true`).
- **Beat 1 (Gauge Discrepancy):** Measure the overnight cistern drop against the cup-only ration tally posted at the wellhead.
- **Beat 2 (Relay Trace):** Cross-check the chalked mule-train seal count at `TOWN-04` to separate evaporation loss from night siphon diversion.
- **Beat 3 (Witness Choice):** Confront the night steward privately (preserves `TOWN-07` ration peace, unlocks siphon-valve repair blueprint) OR post the discrepancy on the relay board (triggers formal Warden inspection and `+15` Charter standing, `-1` local steward trust).
- **Zero-Schouw Guarantee:** Requires zero flags, NPCs, or evidence from `TOWN-02`/`TOWN-03` Y-26 Schouw plot.

### 39.6 Loop 2: `RLOOP-02` The Split-Arch Masonry Pact (`TOWN-05` / `TOWN-06`)
- **Entry Trigger:** `act_2_boundary_crossed == true` and player examines the cracked keystone lot outside the `TOWN-06` kiln yard (`flag.rloop02_started = true`).
- **Beat 1 (Kiln Stamp Check):** Identify two incompatible firing stamps inside the condemned arch shipment bound for the `TOWN-05` abutment.
- **Beat 2 (Mid-Span Joint Read):** Inspect the dual-polity notch marks on the `TOWN-05` span before the next spring thaw surge.
- **Beat 3 (Resolution Fork):** Sign a joint temporary-brace variance (keeps caravan crossings open through thaw, `-1 CT` toll discount) OR trigger a full span closure and quarry diversion (halves flood-failure risk, adds 1-day detour fee).
- **Zero-Schouw Guarantee:** Requires zero flags, NPCs, or evidence from `TOWN-02`/`TOWN-03` Y-26 Schouw plot.

## Section 41: Post-Closure Scope Guard and Structural Closure Rules (INTAKE-11-11 / PROP-CHK-10)
Status: `implemented_unverified` (producer session `extra_builder_1`, pending independent verifier review).
Replaces dispatch-share proxy metrics with structural closure checks and defines a hard post-closure scope guard preventing false `CONVERGED_CAP` transitions.

| Guard ID | Check Type | Failure / Reopen Condition | Required Structural Proof |
| :--- | :--- | :--- | :--- |
| `PCSG-01` | Proxy Metric Ban | Ticket cites wake count, dispatch share, or commit count as closure evidence | Replace with diff-scoped artifact, test, or line-range citation |
| `PCSG-02` | Producer-Verifier Split | `owner` equals verifier session or evidence cites only edited lane header | Independent verifier report with separate session ID |
| `PCSG-03` | Scope Completeness | Ticket closes while any enumerated child ID or acceptance criterion remains absent | Explicit per-item checklist confirming `N/N` coverage |
| `PCSG-04` | `CONVERGED_CAP` Lock | Narrative or world ticket enters `CONVERGED_CAP` with zero `SD-*` sub-axis passes | Two consecutive non-formula verified `SD-*` passes |

### 41.1 Post-Closure Reopen Trigger
- Any closed ticket failing `PCSG-01..04` during audit must be reopened to `open` (never waived by historical pass count).
- Dispatch-share percentages are retained strictly as scheduling diagnostics and carry `0` closure authority.

## Section 42: Creative Critic Rubric and Non-Downgradable Reject Codes (INTAKE-12-10)
Status: `implemented_unverified` (producer session `extra_builder_1`, pending independent verifier review).
Separates schema-complete prose from creatively strong authored work using non-downgradable reject codes so independent verifiers never rubber-stamp formulaic or placeholder text.

| Reject Code | Severity | Hard Reject Trigger | Required Remediation |
| :--- | :--- | :--- | :--- |
| `CRIT-REJ-01` | `P0` | Placeholder or restated ticket-criteria prose standing in for scene, log, or dialogue copy | Replace with grounded in-world text citing concrete props, stakes, and character actions. |
| `CRIT-REJ-02` | `P0` | Proper-noun-swap boilerplate across 2+ towns, ruins, camps, or faction loops | Differentiate physical setting, local economy/constraint, and sensory texture per entity. |
| `CRIT-REJ-03` | `P0` | Formula, ledger, or schema-only output substituting for required narrative or worldbuilding depth | Add concrete playable beats, choice consequences, and witness hooks alongside structured tables. |
| `CRIT-REJ-04` | `P1` | Flattened voice register (2+ named speakers or survivor logs indistinguishable with names stripped) | Rewrite using each owner's syntactic cadence, lexical habits, and social concern. |
| `CRIT-REJ-05` | `P1` | Tension-only pacing with zero quiet reflective or aftermath breathers across an arc segment | Insert a quiet decompression beat with environmental or relational payoff before escalating. |

### 42.1 Non-Downgradable Verifier Protocol
- **No Waiver by Schema Pass:** A green JSON/lint/gate check never waives or downgrades any `CRIT-REJ-01..05` code.
- **Required Verifier Evidence:** Independent verifiers must record explicit per-code `PASS` or `FAIL` with at least one verbatim line citation when closing narrative or worldbuilding tickets.
- **Self-Closure Ban:** Producer sessions may only mark tickets `implemented_unverified`; closure requires a separate verifier session citing concrete prose inspection.

## Legacy Evidence Re-Verification Queue Rules (INTAKE-ADVSTORY-1)
Status: `implemented_unverified` (producer session `extra_builder_1`, pending independent verifier review).
Prevents historical tickets carrying bare legacy baseline evidence strings from being counted toward narrative, pacing, or worldbuilding completeness until independently re-verified.

| Audit Rule | Disqualified Record Pattern | Required Re-Verification Action | Countable Status |
| :--- | :--- | :--- | :--- |
| `LEG-EVD-01` | `evidence` equals bare legacy baseline placeholder with empty `DoD` | Re-audit target section and attach path plus anchor | Uncounted until re-verified |
| `LEG-EVD-02` | Multiple tickets share identical copy-pasted audit string | Supply distinct defect-specific proof per ticket ID | Reopen to `open` |
| `LEG-EVD-03` | Closed-state count aggregates legacy and newly verified rows | Report `legacy_unverified` separately from `independently_verified` | Split metric required |

### Verifier Check
- Any report claiming story or worldbuilding completeness over `LANE-K` must separate `legacy_unverified` counts from `independently_verified` rows.

## Section 45: Settlement Registry Loops (STL-REG)

## 45.1 Loop 1: TOWN-01 / RUIN-02 Aqueduct Flood-Crest & Dry-Basin Toll Dispute (`STL-REG-AQUEDUCT-01`)
- loop_id: `STL-REG-AQUEDUCT-01`
- region: `TOWN-01` and `RUIN-02`
- act_gate: `flag.act_2_boundary_crossed == true`
- schouw_plot_dependency: `NONE`
- storylet_1: `STL-REG-AQ-01A` (Gauge Inspection at `RUIN-02`)
  - entry_state: `flag.act_2_boundary_crossed == true AND flag.reg_aq_loop_state == "UNSTARTED"`
  - exit_state: `flag.reg_aq_loop_state == "GAUGE_READ"`
  - flag_delta: `set reg_aq_loop_state = "GAUGE_READ"; set reg_aq_silt_depth_cm = (basin_season == "DRY" ? 42 : 118); no runtime LLM call permitted`
  - voice_owner: `INTERNAL_RIG_VOICE`
  - sample_prose: "Chalk tide-marks climb three courses above the iron collar at RUIN-02. Downstream fields in TOWN-01 are counting inches they do not have yet, while the upstream weir ring already shows a green salt crust."
- storylet_2: `STL-REG-AQ-01B` (Weir-Gate Negotiation in `TOWN-01`)
  - entry_state: `flag.reg_aq_loop_state == "GAUGE_READ"`
  - exit_state: `flag.reg_aq_loop_state == "TERMS_STATED"`
  - flag_delta: `set reg_aq_loop_state = "TERMS_STATED"; offer choices {SHARED_SILT_DRAW, PRIVATE_TOLL_LEASE, DIVERSION_BREACH}; no runtime LLM call permitted`
  - voice_owner: `NPC_REGIONAL_WEIR_KEEPER`
  - sample_prose: "Two ditch wardens spread a folded linen tally across the cistern lip. One asks for 4 BM to clear the silt box by lantern light; the other offers 18 CT a cart to lock the upper sluice until frost."
- storylet_3: `STL-REG-AQ-01C` (Resolution & Regional Water State)
  - entry_state: `flag.reg_aq_loop_state == "TERMS_STATED"`
  - exit_state: `flag.reg_aq_loop_state IN {"RESOLVED_SHARED", "RESOLVED_LEASED", "RESOLVED_BREACHED"}`
  - flag_delta:
    - `SHARED_SILT_DRAW`: `set reg_aq_loop_state = "RESOLVED_SHARED"; wallet_delta_bm = -4; set town01_water_fairness = +2; set ruin02_silt_cleared = true`
    - `PRIVATE_TOLL_LEASE`: `set reg_aq_loop_state = "RESOLVED_LEASED"; wallet_delta_ct = +18; set town01_water_fairness = -2; set town01_toll_active = true`
    - `DIVERSION_BREACH`: `set reg_aq_loop_state = "RESOLVED_BREACHED"; set town01_water_fairness = -3; set ruin02_lower_channel_open = true; set regional_heat_delta = +1`
  - failure_fallback: if `wallet_bm < 4` when selecting `SHARED_SILT_DRAW`, branch stays in `TERMS_STATED` with deterministic refusal prompt; zero soft-lock.

## 45.2 Loop 2: TOWN-07 Day-61 Caravan Bell-Weighing & Alkali-Margin Salvage Dispute (`STL-REG-DAY61-02`)
- loop_id: `STL-REG-DAY61-02`
- region: `TOWN-07`
- act_gate: `flag.act_2_boundary_crossed == true AND world_day >= 61`
- schouw_plot_dependency: `NONE`
- storylet_1: `STL-REG-D61-02A` (Scale-House Assay at `TOWN-07`)
  - entry_state: `flag.act_2_boundary_crossed == true AND world_day >= 61 AND flag.reg_d61_loop_state == "UNSTARTED"`
  - exit_state: `flag.reg_d61_loop_state == "ASSAY_LOGGED"`
  - flag_delta: `set reg_d61_loop_state = "ASSAY_LOGGED"; set reg_d61_weight_delta_kg = 24; no runtime LLM call permitted`
  - voice_owner: `INTERNAL_RIG_VOICE`
  - sample_prose: "The caravan bell hangs crooked on its iron pin beside the TOWN-07 scale-house. When the lead dray rolls clear of the alkali pan, the brass counterweight sits 24 kg lighter than the dispatch ticket stamped at dawn."
- storylet_2: `STL-REG-D61-02B` (Disputed Salvage Claim)
  - entry_state: `flag.reg_d61_loop_state == "ASSAY_LOGGED"`
  - exit_state: `flag.reg_d61_loop_state == "CLAIM_OPEN"`
  - flag_delta: `set reg_d61_loop_state = "CLAIM_OPEN"; offer choices {SPLIT_ASSAY_REBATE, BONDED_ESCROW_HOLD, PUBLIC_GUILD_TALLY}; no runtime LLM call permitted`
  - voice_owner: `NPC_DAY61_CARAVAN_CLERK`
  - sample_prose: "Neither driver wants the missing crust pinned to their axle. One pushes a damp rag of alkali salt across the counter and asks to split a 12 CT rebate; the clerk taps a wax seal and demands a 2 SC escrow bond until the next bell."
- storylet_3: `STL-REG-D61-02C` (Resolution & Standing Trade Ledger)
  - entry_state: `flag.reg_d61_loop_state == "CLAIM_OPEN"`
  - exit_state: `flag.reg_d61_loop_state IN {"RESOLVED_REBATE", "RESOLVED_ESCROW", "RESOLVED_TALLY"}`
  - flag_delta:
    - `SPLIT_ASSAY_REBATE`: `set reg_d61_loop_state = "RESOLVED_REBATE"; wallet_delta_ct = -12; set town07_caravan_trust = +2; set town07_dispute_sealed = true`
    - `BONDED_ESCROW_HOLD`: `set reg_d61_loop_state = "RESOLVED_ESCROW"; wallet_delta_sc = -2; set town07_escrow_active = true; set town07_caravan_trust = +1`
    - `PUBLIC_GUILD_TALLY`: `set reg_d61_loop_state = "RESOLVED_TALLY"; set town07_caravan_trust = -1; set town07_public_audit_logged = true; set town07_alkali_tariff_bp = 250`
  - failure_fallback: if `wallet_ct < 12` or `wallet_sc < 2` for a coin-backed branch, branch stays in `CLAIM_OPEN` and highlights `PUBLIC_GUILD_TALLY` as the zero-coin deterministic exit; zero soft-lock.

End of LANE-K-NARRATIVE-BRANCHES-ENDINGS.md.

## WORLD-SIM-MORTALITY-01: Off-Screen World Simulation and Mortality Reconciliation

Owner ticket: `WORLD-SIM-MORTALITY-01` (5-axis matrix: 3 x 4 x 3 x 4 x 4 = 576 simulation states). Status: `implemented_unverified`.
Cross-references: `MANA-ECON-01` (`LANE-C` supply reserves), `GEAR-HUMAN-01` (`LANE-F` loadout baselines), `LANE-E` (reconciling `FORCED_RETREAT_ENVOY` vs `PERMANENT_LOSS_GRIMGAR` by deployment context).

### Orthogonal Axes and Exact Member Enums

- `mortality_regime`: `PERMANENT_LOSS_GRIMGAR`, `FORCED_RETREAT_ENVOY`, `CONDITIONAL_EVAC_OR_DEATH`
- `deployment_context`: `PLAYER_LED_SORTIE`, `UNSUPERVISED_PATROL`, `HAZARD_CANOPY_ENVOY`, `HUB_GARRISON_DEFENSE`
- `supply_reserve_band`: `FULL_PROVISIONS`, `LOW_RATION_STABILIZER`, `DEPLETED_NO_CHALK_OR_WATER`
- `calamity_tick_state`: `CALM_BASELINE`, `FAUNA_BLOOM_SURGE`, `CARAVAN_BLOCKADE`, `SEVERE_STORM_WINDOW`
- `offscreen_tick_resolution`: `SKIRMISH_COMPUTED`, `DEPLETION_APPLIED`, `MIGRATION_OR_RETREAT`, `GRIEF_STAGE_ADVANCE`

### Canonical Mortality Reconciliation Table (Scoped by Context)

| `deployment_context` | Governing `mortality_regime` | Rule & Warning Gate |
| --- | --- | --- |
| `PLAYER_LED_SORTIE` | `PERMANENT_LOSS_GRIMGAR` | Direct witness/command context; named-ally loss fires `GRIEF_STAGE_ADVANCE` (`SHOCK` -> `WITHDRAWAL` -> `BLAME_OR_BARGAINING` -> `MEMORIAL_PENDING`). |
| `HAZARD_CANOPY_ENVOY` | `FORCED_RETREAT_ENVOY` | At `envoy_capacity_slots == 0`, forces medical retreat; zero silent off-screen permadeath without player-visible warning or failed evac threshold. |
| `UNSUPERVISED_PATROL` | `CONDITIONAL_EVAC_OR_DEATH` | Computes attrition from actual `GEAR-HUMAN-01` loadouts and `supply_reserve_band`; logs retreat or casualty cause explicitly. |
| `HUB_GARRISON_DEFENSE` | `CONDITIONAL_EVAC_OR_DEATH` | Defense holds under `FULL_PROVISIONS`; escalates to `MIGRATION_OR_RETREAT` when chalk/water reserves hit `DEPLETED_NO_CHALK_OR_WATER`. |

### Illegal-Combo Guardrails and Tick Conservation

- `HAZARD_CANOPY_ENVOY` cannot trigger silent permadeath off-screen without an explicit player-visible warning or failed evacuation threshold.
- `DEPLETED_NO_CHALK_OR_WATER` cannot resolve `SKIRMISH_COMPUTED` at full combat efficiency.
- Zero sapient envoys or named human mortality events may fire during Act 1.
- Headcount and stock conservation: per off-screen tick, `headcount_after = headcount_before - casualties - retreats`, and chalk/crystal stock decrements match `MANA-ECON-01` supply draw.

## REZERO-NEW-01: Rollback Knowledge Asymmetry and NPC Memory Contradiction (Multiplying 4-Axis Matrix)

Status: `implemented_unverified` (producer session `extra_builder_1`, pending independent verifier review).
Cross-references: `LANE-K` Sec 33.1 (`DT-SRX32-02` epistemic provenance tags `DIRECT_SENSOR` / `PEER_ASSERTED` / `PRUNED_DIGEST`), `assets/epistemic_conflicts_ledger.json`, `docs/narrative_bible/OPENING-MATRIX-WINNING-CANDIDATES.md`.
Scope guard: Act 2+ sapient NPC suspicion and epistemic mismatch rules only; Act 1 remains strictly zero sapient direct contact. Zero runtime LLM APIs; pre-code spec only.

### Orthogonal Axes and Exact Member Enums (4 x 4 x 4 x 4 = 256 States)

- `loop_memory_holder`: `BOT_ONLY`, `PREDECESSOR_BLACKBOX`, `WITNESS_INFERENCE`, `RESIDUAL_ECHO_ANOMALY`
- `foresight_display_mode`: `UNSUPPORTED_WARNING`, `TIMELY_INTERCEPTION`, `EXACT_NAME_OR_SECRET_LEAK`, `PRE_EMPTIVE_DETOUR`
- `corroboration_state`: `ZERO_PROOF`, `PARTIAL_PHYSICAL_TRACE`, `CORROBORATED_BEFORE_EVENT`, `POST_HOC_VINDICATION`
- `npc_interpretation`: `LUCKY_SCOUT`, `INSIDER_INFORMANT`, `SUSPICIOUS_SPY`, `TABOO_OMEN`

### Canonical State-Transition & Anti-Collapse Matrix (Representative Distinct Vectors)

| Vector (`loop_memory_holder`, `foresight_display_mode`, `corroboration_state`) | Resulting `npc_interpretation` | Dialogue Branch & Ledger Flag Delta | Suspicion / Trust Delta |
| --- | --- | --- | --- |
| (`BOT_ONLY`, `PRE_EMPTIVE_DETOUR`, `PARTIAL_PHYSICAL_TRACE`) | `LUCKY_SCOUT` | `DLG_REZERO_SCOUT_CAUTION`: logs `npc_epistemic_note = trace_assisted_read`, asks bot to point out physical sign | `suspicion +0.05`, `trust +0.10` |
| (`PREDECESSOR_BLACKBOX`, `TIMELY_INTERCEPTION`, `CORROBORATED_BEFORE_EVENT`) | `INSIDER_INFORMANT` | `DLG_REZERO_BLACKBOX_CREDIT`: verifies timestamped predecessor checksum (`DIRECT_SENSOR`), sets `corroboration_verified = true` | `suspicion +0.15`, `trust +0.25` |
| (`BOT_ONLY`, `EXACT_NAME_OR_SECRET_LEAK`, `ZERO_PROOF`) | `SUSPICIOUS_SPY` | `DLG_REZERO_SPY_INTERROGATION`: refuses passive acceptance, sets `watch_alert_spy = true`, gates council trust until proof offered | `suspicion +0.60`, `trust -0.35` |
| (`RESIDUAL_ECHO_ANOMALY`, `EXACT_NAME_OR_SECRET_LEAK`, `ZERO_PROOF`) | `TABOO_OMEN` | `DLG_REZERO_OMEN_QUARANTINE`: invokes local taboo protocol, sets `taboo_omen_flag = true`, notifies town elders/watch | `suspicion +0.45`, `trust -0.25` |
| (`WITNESS_INFERENCE`, `UNSUPPORTED_WARNING`, `POST_HOC_VINDICATION`) | `LUCKY_SCOUT` | `DLG_REZERO_VIND_UNSUPPORTED`: asymmetric recovery (credits outcome but flags unexplained timing for future scrutiny) | `suspicion +0.10`, `trust +0.15` |
| (`BOT_ONLY`, `PRE_EMPTIVE_DETOUR`, `POST_HOC_VINDICATION`) | `INSIDER_INFORMANT` | `DLG_REZERO_VIND_DETOUR`: stronger recovery than `UNSUPPORTED_WARNING`, sets `prior_detour_vindicated = true` | `suspicion -0.05`, `trust +0.30` |

### Replay Divergence (Anti-Shallow Gate)

- Under Loop 1 (`loop_index == 1`), identical hazard beats default to `UNSUPPORTED_WARNING` or physical discovery without unexplained exact-name recall; NPCs emit baseline cautious dialogue (`epistemic_loop_tag = LOOP1_BASELINE`).
- Under Loop N (`loop_index >= 2`) when the protagonist bot uses retained failed-loop knowledge (`BOT_ONLY`) without presenting a matching physical trace, identical warning beats switch to `EXACT_NAME_OR_SECRET_LEAK` or `PRE_EMPTIVE_DETOUR` (`epistemic_loop_tag = LOOPN_ASYMMETRIC`), forcing distinct suspicion deltas and ledger flags (`watch_alert_spy` or `taboo_omen_flag`).
- `ZERO_PROOF` leak accusations route cleanly to `SUSPICIOUS_SPY` or `TABOO_OMEN` with concrete interrogation/quarantine consequences, never collapsing into passive `LUCKY_SCOUT` acceptance.

### Illegal-Combo Guardrails

- `BOT_ONLY` cannot emit `CORROBORATED_BEFORE_EVENT` without an external physical clue or witness artifact (`external_evidence_flag == true`).
- `ZERO_PROOF` cannot resolve directly to `LUCKY_SCOUT` when `foresight_display_mode == EXACT_NAME_OR_SECRET_LEAK`.
- `WITNESS_INFERENCE` cannot assert exact failed-loop timestamps without a `RESIDUAL_ECHO_ANOMALY` or `PREDECESSOR_BLACKBOX` log anchor (`DIRECT_SENSOR` / `PRUNED_DIGEST`).
- Zero sapient `npc_interpretation` transitions may execute during Act 1 slices (`act_2_boundary_crossed == false`).

### Verification Checks (Pre-Code Spec Contract)

- Illegal-combo check: reject any state vector pairing `BOT_ONLY` + `CORROBORATED_BEFORE_EVENT` when `external_evidence_flag == false`.
- Suspicion check: assert `EXACT_NAME_OR_SECRET_LEAK` + `ZERO_PROOF` produces strictly positive suspicion delta above baseline (`+0.45` to `+0.60`) and sets `watch_alert_spy` or `taboo_omen_flag`.

## Autonomous Non-Quest Traveler Ambience and Road Encounters (GAP-BOTW-10)

This contract binds the autonomous non-quest traveler ambience rows indexed in `assets/coverage/events.json` (`GAP-BOTW-10`) into canonical Act 2+ narrative prose, encounter cadence, and consequence bounds. All encounters execute without quest gating (`quest_required = false`) and respect the Act 1 zero-sapient rule (`act_2_boundary_crossed == true`).

### Encounter Archetypes by Trigger Kind and Reversibility

- `TIME_BASED` (`REVERSIBLE`): Dusk/dawn courier swaps, bell-shift crossings, and lantern-oil peddlers pass without quest gating. Outcome yields non-binding local chatter; ignoring leaves schedule unchanged.
- `TIME_BASED` (`PARTIAL_LOCK`): Timed detour or roadside spare-part trade ahead of curfew bell. Outcome alters follow-on road rumor variant for the current cycle.
- `TIME_BASED` (`IRREVERSIBLE`): One-shot convoy passage or bridge closure tally. Outcome commits a permanent route-board tally update.
- `LOCATION_ENTRY` (`REVERSIBLE`): Waystation travelers shelter briefly at lintels, sharing weather or trail-wear remarks on approach. Outcome yields non-binding local chatter; ignoring leaves schedule unchanged.
- `LOCATION_ENTRY` (`PARTIAL_LOCK`): Sheltered scout trading a shortcut chalk-mark or spare wick. Outcome updates cycle-local detour option without spawning a quest.
- `LOCATION_ENTRY` (`IRREVERSIBLE`): Last-wagon evacuation or collapsed-culvert notice posted on lintel. Outcome writes a permanent route-board entry affecting subsequent crossings.
- `FLAG_THRESHOLD` (`REVERSIBLE`): Autonomous traveler reacting to visible scarcity or patrol shifts. Outcome is ambient bark reflecting current world state with zero quest lock.
- `FLAG_THRESHOLD` (`PARTIAL_LOCK`): Barter rate or detour hint shifting across `scarcity_regime` bands. Outcome sets temporary rumor and trade-margin variant for current cycle.
- `FLAG_THRESHOLD` (`IRREVERSIBLE`): Closed toll-post or re-routed caravan marker after threshold breach. Outcome records a permanent road-network status update on the regional route board.
- `NPC_INTERACTION` (`REVERSIBLE`): Voluntary passing greeting, cargo check, or shared shelter fire. Outcome provides non-binding persona voice color matching settlement register.
- `NPC_INTERACTION` (`PARTIAL_LOCK`): Optional rumor exchange or minor favor with passing courier. Outcome alters next-meeting familiarity line and cycle rumor variant.
- `NPC_INTERACTION` (`IRREVERSIBLE`): Witnessed road handoff or final departure notice. Outcome records a permanent note on traveler status and route-board history.

### Voice, Autonomy, and Anti-Collapse Guardrails

- Travelers move on their own daily cadence (dawn tally open, midday work-shift rotation, dusk shutter-lock) regardless of whether the protagonist engages.
- Zero sapient road travelers spawn while `act_2_boundary_crossed == false`; Act 1 travel uses strictly environmental, fauna, and inert ruin-sign ambience.
- `REVERSIBLE` encounters never gate story progression, endings, or resource survival floors; ignoring them produces zero penalty beyond missed color.
- `IRREVERSIBLE` encounters record an explicit route-board or traveler-status note so returning players observe downstream continuity rather than reset loops.

### Traveler Ambience Verification Checks (GAP-BOTW-10)

- Coverage parity check: all 12 `(trigger_kind, reversibility)` entries in this section align with the `GAP-BOTW-10` rows in `assets/coverage/events.json`.
- Zero-sapient check: assert zero road-traveler dialogue hooks trigger when `act_2_boundary_crossed == false`.
- Non-quest autonomy check: assert ignoring `REVERSIBLE` encounters leaves storyline reachability and ending gates unchanged.

## SEAM-S01-XL-02: Cross-Lane Pod Night Power Balance Anchor (LANE-A to LANE-K)

This section resolves the missing `LANE-K` side of cross-lane seam `SEAM-S01-XL-02` (`pod_night_power_balance_w`, linked to `DT-SIM-02`).

### Canonical Reference Binding
- Canonical numeric values and Mode A / Mode B operating budgets are owned exclusively by `LANE-A` and reconciled at `[[ref:data/slices/slice_01_act1_opening.json#cross_lane_checks]]` (`check_id=XL-02`, `status=aligned`). Prose in `LANE-K` references that single owner instead of restating watt figures inline.
- Narrative ending and Act 1 opening branches that depend on overnight pod survivability must gate against the reconciled Mode A bare-sleep watchdog floor versus Mode B compute-plus-heater power requirements (including external geothermal tap dependency before Zone 7B unlock).
- Any branch text that implies sustained overnight compute and heater operation solely on unassisted 35-year decayed MMRTG output is a cross-lane defect against `XL-02`.

## GAP-FRIR-12: Foreshadowing-to-Payoff Ledger Links (PRM-01..06 to DT-BMK-13)

Completes the `LANE-K` linking pass for `GAP-FRIR-12` by binding the existing promise ledger (`PRM-01` through `PRM-06`) directly to `DT-BMK-13` (Section 34.1, Act 1 to Act 3 retroactive reframing beat and prior-run trace) and epilogue slots `EP-SLOT-03` and `EP-SLOT-04`. Zero new canonical constants are restated inline.

- **PRM-01 (Waxed Brass Thumbprint)**: Setup (`flag.prm01_setup`) in Zone 1 salvage crate cross-links to `DT-BMK-13` prior-run provenance proof; confirms material continuity without Act 1 sapient contact.
- **PRM-02 (Split Copper Shunt)**: Setup (`flag.prm02_setup`) in Zone 2 spillway switch pairs with `QST-FCT-KILN` Beat 2 (`flag.prm02_progress`) and pays off as physical evidence that prior-run maintenance predates current arrival.
- **PRM-03 (Dry Salt Margin)**: Setup (`flag.prm03_setup`) in Zone 3 sealed lockbox gasket links to `EP-SLOT-03` seed lockbox integrity check via `TOWN-05` cistern inspection.
- **PRM-04 (Blue Carbon Copy)**: Setup (`flag.prm04_setup`) in Zone 4 relay postbox links to `STL-TOWN04-RELAY-CC` (`town04_cc_logged = true`, `ledger_relay_proofs` increment) and anchors Act 2+ paper-trail accountability.
- **PRM-05 (Unlogged Footbridge Flare)**: Setup (`flag.prm05_setup`) on Zone 4 boundary ridge links to `QST-FCT-WARDEN` Beat 1 and supports the `DT-BMK-13` reveal that prior route markers were intentionally left off official logs.
- **PRM-06 (Pruned Voice Checksum)**: Setup (`flag.prm06_setup`) from the Act 1 ring-buffer trim warning links directly to `EP-SLOT-04` predecessor threads and prune cost, keeping the prior-run reveal strictly grounded in logged memory loss rather than omniscient recall.
- **Prior-Run Reveal Gate (`DT-BMK-13`)**: Retroactive reframing requires at least two setup flags resolved alongside one verified payoff/progress flag before `DT-BMK-13` triggers, preventing unforeshadowed exposition dumps.

## DRIFT-ORPHAN-WREN-MIRA: Archival Pre-Launch References (Wren and Mira)

Reconciles the two previously orphaned archival mentions of **Wren** and **Mira** into `LANE-K` as strictly historical, pre-launch text artifacts. Both entries preserve the Act 1 isolation boundary (zero living Act 1 sapients).

- **Wren (Archival Pocket Slate)**: Referenced in `data/slices/slice_01_act1_opening.json` (line 1341, `interpersonal_tension`: pre-launch suspicion that Mira withheld relay failure logs before launch) and `assets/epistemic_conflicts_ledger.json` (line 8, `EC-01` `source_b`: pocket slate recording a manual breaker drop before the stormfront).
- **Mira (Archival Relay Custody)**: Referenced in `data/slices/slice_01_act1_opening.json` (line 1341, pre-launch relay failure log dispute). No live Act 1 or Act 2 NPC role is asserted from these archival traces; expansion into living faction branches requires a separate reviewed ticket.
- **Canon Status**: Retained as non-living provenance records supporting epistemic conflict `EC-01` rather than pruned, ensuring downstream ledger and slice checks remain consistent.
