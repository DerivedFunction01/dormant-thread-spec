Revision v17 (Snapshot 136, :25 Systems Fixer Cluster C1, 2026-12-26): Added Section 19 covering Cluster C1 combat and tactical contracts (DT-SRX31-01 conduit overdrive signature and dual-trunk fault tolerance, DT-SRX31-02 split-turn deterministic intent telegraphing, displacement leverage, and grid triage; zero double-count, strictly implemented-unverified pending independent verification).


Revision v15 (Snapshot 119, :25 Systems Fixer Cluster C1, 2026-12-26): Updated Section 15.2 with non-blocking S114 P3 editorial prefix distinction (Det-Ch A to D vs Link-Ch A to C) while preserving CHANNEL_ID_MISMATCH_ASSERT parity. Added Section 17 covering hazard-ordered derelict teardown detection, decompression, and arc-cascade rules synced to Audit 30 Cards AD7, AD8, AD9 (DT-SRX30-02, marked strictly implemented-unverified), keeping the EOF sentinel line below Section 17. Status registered strictly implemented-unverified pending independent verification. Zero banned separators, zero runtime LLM, zero visuals/audio (G-SCOPE-01).


Revision v7 (2026-12-25, :25 Cluster C1 Fixer Tick): Reconciled DT-WORLD-SIM-02 (P1, B-09 Ridge Stalker 2,500 J dorsal / 480 J weak seam and unified 1-indexed Stages 1 to 4 matching LANE-C v7 Sec 8.1), added Section 9 covering DT-WORLD-SIM-03 (biome-storm stealth masking plus Subterranean Burrower and Sky-Hidden Glider detection hooks) and DT-SRX18-01 (3-state subsystem shutdown lifecycle for sensor/relay rails), and polished Section 8 revision text (removed stale 'Added Section 6' mention). Marked strictly implemented-unverified pending independent :45 / :50 verification. Zero banned separators, zero runtime LLM, zero visuals/audio (G-SCOPE-01).


Revision v6 (2026-12-25, :25 Cluster C1 Fixer Tick): Consolidated duplicate live v5 copies (DT-SEAM-S2-02), restored README-INDEX-routed sibling lane header pointers (DT-GRAD-JBL-01), moved DT-RIP-PWR-03 before the EOF sentinel, and renumbered it from colliding ## 6. to ## 8. (8.1 to 8.3). Marked strictly implemented-unverified. Zero banned separators, zero runtime LLM, zero visuals/audio (G-SCOPE-01).


Revision v4 (:25 Cluster C1 Fixer Tick, 2026-12-25): Re-patched reopened DT-GRAD-JBL-01 Lane J slice, synced stale archived anchor header pointers L16 (Lane A v5 retired-drive-doc) and L18 (Lane C v4 retired-drive-doc) to live active IDs (zero banned separators). Superseded v3 archived in 04_Archive_Backups/.


Revision v3 (:20 tick, 2026-12-25): Completed DT-GRAD-JBL-01 Lane J slice (synced all 7 stale archived anchor header pointers at L13 to L19 to live canonical Google Docs and active Drive lane IDs; zero banned separators). Superseded v2 archived in 04_Archive_Backups/.
Dormant Thread: Lane J Specification
Combat Resolution, Acoustic Stealth, Threat Escalation, and Unified Emission-to-Detection Propagation (OFG-4)
Status: Wave 2 Candidate Draft (Original Plan Lane D Scope, Assigned Open Letter Lane J) Date: 2026-12-24 21:45 EST (America/New_York) Parent Folder: 02_Subsystem_Lanes (Drive ID: retired-drive-doc) Project Root: Dormant Thread (Drive ID: retired-drive-doc) Tick Source: Run Dormant Thread challenge loop (:00, 2026-12-24 21:45 EST)


Canonical Anchors Enforced:


* CANONICAL-CONSTANTS-AND-ZONE-LOCK (retired-drive-doc)
* DORMANT-THREAD-SPEC-REFINEMENT-PLAN (retired-drive-doc)
* META-ANALYSIS-CHECKLIST-RULESET v1.3 (retired-drive-doc)
* LANE-A-HARDWARE-COMPUTE-SPECS.md (active Drive ID resolved via README-INDEX retired-drive-doc)
* LANE-B-RUNE-MAGIC-SPEC.md (active Drive ID resolved via README-INDEX retired-drive-doc)
* LANE-C-WORLD-MOBS-ECONOMY-SPECS.md (active Drive ID resolved via README-INDEX retired-drive-doc)
* LANE-F-BESTIARY-ECOLOGY-ITEM-CATALOG.md (active Drive ID resolved via README-INDEX retired-drive-doc)


Hard Constraints Honored:


* Zero runtime LLM in any combat, stealth, detection, threat escalation, or guard recovery loop. 100% deterministic formulas, lookup tables, bounded counters, and finite-state machines.
* Strictly grounded in classical mechanics, acoustics, RF propagation, thermodynamics, and real-world robotics vulnerability.
* Strictly pre-code scope: zero game-engine, 2D vs. 3D, camera-rig, shader, or art-asset specifications.
* Zero banned separators: no em-dash, no en-dash, no middot, no Unicode bullet glyph, no vertical pipe character, and no triple-dash horizontal rule.


Tag Legend:


* [CORE] = Load-bearing combat/stealth spine required for v0.3 lock.
* [OPT] = Modular depth layer behind clean deterministic interfaces.
* [UNRESOLVED-GAP] = Cross-lane hook flagged for Lane K or Wave 2 blind audit.
0. Canonical Constants and Act-Gating Contract
0.1 Locked Constants (From CANONICAL-CONSTANTS-AND-ZONE-LOCK-v0.3-PREP.md)
* Surface gravity: g_local = 9.81 m/s^2 (1.00 g; 2.637x Mars weight; 6.95x static-hold motor I^2R heat; 0.379x Al 7075 FoS multiplier).
* Sea-level air density: rho_0 = 1.225 kg/m^3 (76.6x Mars 0.016 kg/m^3). Local hot zones (Zone 4 vents, Zone 7B caldera) compute reduced density (1.13 to 1.17 nominal kg/m^3) from the ideal gas law.
* Prime Body (bipedal humanoid, ADR-002): 33.8 kg unshielded dry mass; 37.86 kg shielded dry mass (+12% Faraday baked into chassis); 8.0 kg continuous safe payload (14.0 kg burst overload, thermal throttle within 90 s).
* MLI vs. Faraday Separation: Stripping MLI thermal blankets relieves 6.95x actuator heat with zero EMI penalty. Faraday >85 dB shields high-frequency E-field (400 MHz to 40 GHz) ONLY; low-frequency coil induction (50 Hz to 1 kHz, 100 Hz ref) requires mass-accounted mu-metal or ferrite sleeve liners.
* Mana Units: 1 MU = 1.0 J active energy; MF/m^3 ambient flux density (1 MF/m^3 = 0.5 mT-eq reference coupling proxy).
* Anti-Exploit Rune Combat Caps: Spell #3 Palm Shove default tier = 12 J (0.80 m/s recoil on 37.86 kg shielded chassis); Spell #10 Fork Bomb chalk substrate capped at 150 J fizzle/smoke flare (95 dB aggro draw only; silver-ink or quartz required for >150 J).
0.2 Strict Act-Gating Invariant
* Act 1 (act_2_boundary_crossed == false, Zones 0 to 4 pre-crossing): Combat, acoustic stealth, decoys, and disengagement operate strictly against non-sapient fauna, territorial mobs, ruin sentinels, and the Zone 4 Ridge Stalker Apex Guardian. Zero human guards, zero town curfews, zero arrest/confiscation states.
* Act 2+ (act_2_boundary_crossed == true, Zones 5 to 6+): Unlocks human guard acoustic/LOS patrol states, restricted-zone trespass detection, curfew acoustics, and non-lethal impound/confiscation recovery (see Section 6).
1. Fresh-Seed Rotation Extraction (5-Part Lens, Anti-Self-Insertion)
Per the Mandatory Fresh-Seed Rotation rule, Lane J draws directly from 86: Eighty-Six (unmanned tactical robotics / sensor-signature discipline), paired with Kenshi (localized limb/part trauma), The Long Dark (weather masking and attractors), and Rain World (ecosystem-driven threat evasion). Zero self-insertion of the Mars robot into any show plot.


* Seed 1: 86: Eighty-Six (Primary Unused Seed)


   * Story Elements: Fragile autonomous field chassis operating far from safe supply lines; reliance on distant relay coordinators for tactical awareness rather than invincible armor.
   * Events: Relay-severed ambushes where high-output active pings draw overwhelming acoustic/radar packs; coordinated retreat windows when sensor noise spikes.
   * Character/Unit Archetypes: Disposable recon relay units versus heavy guardian chassis (mirrors Dormant Thread subagent sacrifices vs. Ridge Stalker).
   * Locations/Zones: Blind-spot valley approaches, acoustically echoing concrete/granite corridors, open sightline flats requiring low-profile movement.
   * Asset Design Spec (Pre-Code Functional Only): Recessed directional microphones, low-glint matte chassis panels, detachable acoustic beacon decoys, physical shear-bolt limb mounts.
   * Strengths vs. Blind Spots: Strengths = visceral fragility, radio-silence tension, relay-dependent intel. Blind spots = lacks peacetime civilian curfew mechanics (filled by Lane E + Section 6).


* Seed 2: Kenshi (Localized Trauma & Disengagement)


   * Mechanic Extracted: Deterministic limb, joint, and enclosure damage trees where a crippled leg forces crawling/dragging rather than instant binary death, and non-lethal capture/confiscation replaces instant game over in Act 2+.


* Seed 3: The Long Dark (Weather Masking & Signature Attractors)


   * Mechanic Extracted: Ambient wind, heavy mist/rain, and sulfur-vent roar actively raise the acoustic noise floor (masking noisy salvage), while leaking coolant/oil/heat plumes act as persistent directional attractors for scavengers.


* Seed 4: Rain World (Predator Warning & Evasion)


   * Mechanic Extracted: Unkillable or apex predators follow predictable state transitions and territorial boundaries; throwing distracting objects breaks line-of-interest deterministically without requiring combat victory.
2. Unified Emission-to-Detection Propagation Model (OFG-4) [CORE]
Closes Wave 1 Challenger 3 OFG-4. Every entity (player Prime Body, subagents, vehicles, rune circles, tools, fauna, ruin sentinels, Act 2+ guards) emits on four standardized channels, attenuated by zone geometry and weather on a 100 Hz fast tick (audio/impact transients) or 1 Hz coarse tick (thermal/RF/mana steady state).
2.1 Channel A: Acoustic Propagation (dB SPL)
* Governing Equation: L_rx = L_1m - 20 * log10(max(1.0, d_m)) - alpha_air * d_m + G_rt60 - A_barrier
   * L_1m: Source sound pressure level at 1 m reference (dB SPL).
   * d_m: Euclidean path distance (m).
   * alpha_air: Atmospheric absorption coefficient (0.005 dB/m baseline at 1.0 atm, 15 C; 0.012 dB/m in Zone 5 heavy mist/timberland).
   * G_rt60: Reverberation gain from zone enclosure (0.0 dB open Zone 0/1 basin, +3.0 dB Zone 4 narrow gorge, +6.0 dB Zone 3 sunken granite conduits at RT60 = 2.4 s).
   * A_barrier: Solid obstacle attenuation (12 dB dense foliage/earth berm, 20 dB drystone ruin wall, 28 dB sealed hull bulkhead).
* Ambient Noise Floor (L_floor, dB): Effective masking level.
   * Calm Zone 0/1 clear day: 28 dB
   * Zone 1 dust squall (10 m/s wind): 48 dB
   * Zone 2 mist rain: 42 dB
   * Zone 4 active sulfur vent (<40 m): 64 dB (masks crouched movement and minor scraping)
   * Zone 5 heavy timberland rainstorm: 54 dB
   * Zone 7B caldera ash gale (10 to 24 m/s): 58 to 68 dB
* Detection Threshold: Listener hears source if L_rx - L_floor >= S_hear (default fauna 6 dB, nocturnal stalker 2 dB, ruin sentinel 4 dB, Act 2+ human guard 8 dB).
* Worked Benchmarks (Verified):
   * Prime Body slow walk (58 dB @ 1 m): 31.9 dB at 20 m open basin (barely above 28 dB calm floor); 37.9 dB at 20 m inside Zone 3 granite ruins (+6 dB RT60, clearly audible).
   * Holmatro hydraulic breaker (94 dB @ 1 m): 53.5 dB at 100 m open basin (draws packs across Zone 1 to 3).
   * Chalk Fork-Bomb smoke flare (95 dB @ 1 m): 50.7 dB at 150 m open basin (functions as long-range acoustic lure/distraction).
2.2 Channel B: Radio-Frequency Signature (2.4 GHz RF, dBm)
* Governing Equation: P_rx = P_tx - FSPL(d_m) - (k_zone * d_m / 1000) - A_rock
   * FSPL(d_m) at 2.4 GHz: 40.0 + 20 * log10(max(1.0, d_m)) dB.
   * k_zone: Zone RF attenuation per km (4 dB/km Zone 0 open basin, 18 dB/km Zone 5 wet timberland, 40+ dB/km Zone 3 wet rock/EMI).
   * Receiver noise floor: -90 dBm (110 dB link budget for nominal +20 dBm TX).
* Stealth Trade-Off: Active radio bursts (+20 dBm) allow Pod telemetry and subagent coordination, but specialized EMI-homing Ruin Sentinels (Zone 3) detect RF spikes above -75 dBm. Switching to radio-silent autonomous mode drops detection radius to 0 m at the cost of no live sync until cable/dock contact.
2.3 Channel C: Thermal Plume (delta-T, degrees C above ambient)
* Governing Equation: dT_rx = dT_src * (1.0 / (1.0 + (d_m / r_plume)^2)) * k_wind_down
   * dT_src: Chassis skin/exhaust excess temperature over zone ambient (+4 C idle sleep, +12 C normal cruise, +38 C 6.95x I^2R thermal throttle / post-overload, +85 C Sabatier/forging).
   * r_plume: Characteristic thermal plume length (1.8 m calm air, 4.5 m downwind drift when wind >= 4 m/s).
   * Downwind modifier k_wind_down: 1.6 inside 30 deg downwind cone, 0.4 upwind.
* Gameplay Hook: Overheating actuators after exceeding 8.0 kg continuous payload or running with MLI unstripped in hot vents spikes dT_src to +38 C, exposing the robot to thermal-pit vipers and nocturnal scavengers inside Zone 4 and Zone 7B.
2.4 Channel D: Ambient & Active Mana Coupling (MF/m^3, dual-band)
* High-Frequency E-Field Band (400 MHz to 40 GHz): Source of logic bit-flips (lambda_bf). Blocked >85 dB by intact aluminum Faraday enclosure + honeycomb vents (<0.4 mm aperture).
* Low-Frequency Induction Band (50 Hz to 1 kHz, 100 Hz ref): Radiated by active unshielded rune circles and un-baffled mana relays. Decays as B_m(d) = B_0 / (1.0 + (d_m / r_coil)^3) (near-field dipole falloff). Detected by mana-sensitive Apex predators and Resonance Scar anomalies regardless of thin Faraday foil; requires mu-metal/ferrite sleeve liners to damp leakage.
2.5 Optical / Line-of-Sight Modifier
* Detection probability uses deterministic visibility accumulator V_acc (0.0 to 1.0, filling per 0.1 s tick):
   * V_acc_rate = k_species * C_contrast * (1.0 - C_cover) * L_lux_factor / max(1.0, d_m / r_sight)
   * C_contrast: Matte basalt dust-coated chassis (0.55) vs. bare polished aluminum (1.00) vs. glowing rune arc (1.60).
   * L_lux_factor: Clear midday (1.0), dusk/mist (0.55), moonless dark (0.20 for optical-only listeners; 1.0 for acoustic/thermal hunters).
3. Deterministic Combat Resolution [CORE]
Combat is explicitly grounded in Pillar 1 ("You don't get stronger than the world; you get better at understanding it") and Pillar 2 ("Every bit of strength gives the world something to hurt"). The player chassis was built for Mars planetary inspection, NOT brawling.
3.1 Kinetic Impact, Armor Penetration, and Obliquity
* Raw Impact Energy: E_raw = 0.5 * m_eff * v_rel^2 (J) for strikes/charges, or fixed tool/spell rating (J).
* Effective Obliquity Threshold: E_req = E_pen_normal / max(0.35, cos(theta_obliq))
   * Straight-on hit (0 deg): E_req = E_pen_normal.
   * Glancing hit (45 deg): E_req = 1.414 * E_pen_normal (matches verified Copper-Mite 18 J -> 25.5 J, rounded 26 J threshold).
   * Extreme glance (70 deg+): capped at 2.86 * E_pen_normal (sparks/ricochet, zero internal breach).
* Outcome States (deterministic, zero dice-roll crit bloat):
   * E_raw < 0.6 * E_req: Deflect / Scuff (0% structural breach, acoustic clank 76 dB, minor paint/coating wear).
   * 0.6 * E_req <= E_raw < E_req: Shock / Backlash Transfer (no hull breach, transmits 25% energy into mounting fasteners, bearings, or stunned stagger accumulator).
   * E_raw >= E_req: Penetrate / Breach (inflicts localized part damage from Section 4; excess energy (E_raw - E_req) scales penetration depth).
3.2 Stance, Bracing, and Gravity Load (g = 9.81 m/s^2)
* Unbraced recoil velocity: v_recoil = sqrt(2 * m_chassis * E_recoil) / m_chassis
   * Default Act 1 Spell #3 Palm Shove (12 J effective) imparts 0.80 m/s recoil to a 37.86 kg shielded Prime Body (controllable stumble, NOT a knockback launch).
* Braced ground limit (dry basalt mu = 0.72): Maximum static anchor force is 267.4 N (shielded 37.86 kg). Any strike delivering sustained horizontal force >267.4 N slides the chassis backward unless anchored with mechanical pitons, winch tether, or braced into terrain wall.
* Actuator Over-Torque Penalty: Swinging improvised tools heavier than 8.0 kg continuous cap spikes static-hold I^2R loss by 6.95x+, adding +2.5 C/s motor winding rise toward the 85 to 100 C NTC thermal throttle cutoff.
3.3 Counter-Play Matrix (Non-Combat Solutions Rewarded)
* Thermal Overdrive Trap: Luring frost-adapted or wet mobs near Zone 4 vents (+75 to +135 C) or igniting dried flora resin (Lane G).
* Acoustic Lure & Bypass: Dropping a 150 J chalk fork flare (95 dB) or mechanical timer wind-up bell (82 dB) to pull patrols off narrow ruin choke points.
* Electrical Discharge vs. Mana-Coupled Fauna: Grounded copper capacitor spikes (60 to 120 J) trigger neuromuscular stun on wet Zone 5 amphibians while staying 100% Faraday-safe for the robot.
* Structural Collapse / Pinning: Using the Zone 0 block-and-tackle winch or Furukawa-class breaker on cracked masonry/scree overhangs above heavy carapace mobs (Zone 2/3).
4. Localized Limb, Joint, Seal, and Armor Damage Tree [CORE]
Closes Audit 2 (Kenshi/RimWorld) localized trauma gap. Eliminates single-scalar "HP bar" abstraction on the player robot and subagents.
4.1 Sub-Assembly Hit Zones (Prime Body & Predecessors)
1. Bipedal Locomotion & Articulated Manipulators (left_leg, right_leg; left_arm, right_arm, 6-DOF each; ADR-002):
   * >= 70% integrity: Nominal gait (1.1 m/s, C_rr = 0.14).
   * 35% to 69% (Worn / Spalled Bearing): Backlash widens (+/-0.05 mm -> +/-2.0 mm), acoustic noise +6 dB, speed -20%.
   * 1% to 34% (Crippled / Bent Linkage): Limping 1-leg gait (0.45 m/s, +40% Wh/km draw, 18.34x bearing wear accelerates); 1-arm damaged (left_arm or right_arm < 35% integrity) restricts tools/items to 1H and blocks 2H winch hauling unless tethered to an auxiliary bot.
   * 0% (Sheared / Severed, DT-SEAM-S5-02, Snapshot 152-35d, implemented-unverified): Shear-bolt pops cleanly to save chassis frame; chassis drags on remaining limbs (0.18 m/s, +85 percent Wh/km draw or 1.85x nominal gait energy, loud 72 dB scrape, monotonic across 1.00x / 1.15x / 1.40x / 1.85x tiers) until field-splinted or towed (zero soft-lock recovery).
2. Torso Shell & Faraday Enclosure (>85 dB E-field seal):
   * Integrity loss above 20% opens narrow seam cracks: IP rating drops one tier (IP67 -> IP65 -> IP54), allowing rain/mud short risk in Zone 5 and lowering high-frequency E-field attenuation (>85 dB -> 35 dB -> 12 dB).
   * Repairable via conductive aluminum tape, Viton gasket strips (Zone 1 Capsule 01), or welded patch at Pod Dock.
3. Cooling Manifold & Exposed Radiators:
   * Crack or clog cuts passive convective rejection by -30% to -60%, accelerating NTC thermal throttle during climbs or heavy carries.
4. Sensor Head (Stereo Cam / LiDAR / Directional Mic):
   * Cracked lens or mud fouling raises optical uncertainty and disables long-range glyph confidence updates until wiped (0.5 s action) or lens swapped.
5. Battery Pack & BMS Compartment (UN 38.3 Li-ion):
   * Blunt shock >120 J triggers cell-level voltage sag (-15% usable Wh). Sharp puncture risks thermal runaway vent (+180 C, white smoke plume, 10 Wh/s loss) unless emergency pack-eject latch fires (drops burning pack in world as an acoustic/thermal distraction!).
6. Protected Firmware Reserve (Non-Damageable Core):
   * Seated inside an armored core box; immune to normal combat hits (loss requires catastrophic total wreck or unshielded Act 3 resonance corruption without Dock Scrub).
4.2 Organic / Mob Localized Trauma
* Fauna follow a parallel 4-zone deterministic tree: Locomotion/Legs (cripples pursuit speed), Sensory Organ (blinds optical or disrupts acoustic homing), Carapace/Hide (exposes soft inner core, lowers E_pen_normal by 50%), and Mana Organ/Vent (disables special discharge or drops intact harvestable sample if cleanly excised rather than blasted).
5. Deterministic Threat Escalation and Warning Ladder [CORE]
Matches v0.2 Core Pillar (signs -> notice -> circling -> attack) with numeric state transitions and guaranteed disengagement hooks.
5.1 Four-Stage State Machine (Bounded Integer Counter threat_pts, 0 to 100)
* Stage 1: Baseline / Signs (threat_pts = 0 to 19)
   * Observable cues: Fresh claw gouges, shed carapace, low sub-bass thump (34 dB), disturbed brush, residual MF/m^3 hum. Zero pursuit.
* Stage 2: Notice / Orient (threat_pts = 20 to 49)
   * Trigger: Any Channel A/B/C/D reading exceeds listener threshold OR V_acc >= 0.4.
   * Behavior: Entity halts, rotates sensor organ toward source bearing, emits warning call/click (68 to 82 dB), walks slowly to Last Known Emission Point (LKEP).
   * Decay: -4 threat_pts/s if all 4 channels drop below threshold for 6 s.
* Stage 3: Circling / Territorial Display (threat_pts = 50 to 79)
   * Trigger: Target remains inside territorial radius, repeats emission spike, or V_acc >= 0.85.
   * Behavior: Lateral flanking orbit at 1.2x lunge distance, aggressive posture, threat vocalization (84 to 92 dB). Zero first-strike sneak attack unless player ignores warning >8 s or closes inside minimum stand-off (4 m).
   * Escape Window: Dropping emissives (radio off, crouch, battery pack jettison if smoking), tossing a decoy flare (95 dB), or backing across territorial boundary resets counter cleanly toward Stage 2.
* Stage 4: Commit / Attack (threat_pts = 80 to 100)
   * Trigger: Stand-off violated, hostile strike hits entity, or Stage 3 timer expires.
   * Behavior: Direct pursuit and kinetic strike execution. Disengages back to Stage 2 search after 15 s broken LOS + silent LKEP OR if target exits hard ecological boundary (e.g., Ridge Stalker refuses to enter Zone 0 low-mana barren basin or deep underwater channel).
5.2 Zone 4 Apex Guardian (Ridge Stalker) Special Contract
* Unkillable by normal Act 1 tools (dorsal carapace E_pen_normal = 2,500 J straight-on (3,535 J at 45 deg oblique); exposed ventral joint / eye-slit weak seam E_pen_weak = 480 J straight-on (679 J at 45 deg oblique), reconciling B-09 with LANE-C v7 Sec 8.1. State machine is mutable on macro_world_tick (INTACT, WOUNDED, DISPLACED, DEFEATED); off-screen Act 1 transitions emit indirect physical traces only).
* Follows strict 4-stage ladder above. Act 1 crossing into Act 2 fires deterministically when spreading Zone 7 resonance corruption pushes apex_displacement_flag == true, shifting the guardian's patrol corridor east and exposing the ridge trail into Zone 5 (with fresh campfire ash and non-robot tracks beyond the boundary).
6. Act 2+ Social Stealth, Curfew, and Non-Lethal Confiscation Recovery [OPT / OFG-6 Hook]
Locked behind act_2_boundary_crossed == true.


* Restricted-Zone Trespass: Entering Academy archives, Guild vaults, or military checkpoints outside open hours raises guard threat_pts using the same 4-channel propagation model (Channel A acoustic + Optical V_acc + Channel D glowing runes).
* Non-Lethal Arrest & Confiscation Recovery (Closes OFG-6 Act 2 Soft-Lock): If apprehended in Zone 6 settlements with low faction hostility, guards do NOT kill the robot; they clamp chassis actuators and impound carried salvage/tools inside the local Constable Evidence Lockup. The player recovers zero-cost freedom by either (a) waiting out a timed impound release (deterministic calendar days advancing seasonal state), (b) paying a Guild fine from banked credits, or (c) dispatching an active subagent (UAV or SubT Snake) to slip the lockup latch and extract impounded parts. Zero unwinnable confiscation deadlocks exist.
7. Open-Form Backlog & Cross-Lane Interfaces
* [CORE] Lane K (Narrative & Finale): Must consume apex_displacement_flag, threat_pts boss escalation hooks, and Act 2 confiscation outcomes across parallel branches S-01 through S-04+.
* [CORE] Lane A / C Patch Sync: Update Lane A Table formatting (remove 445 pipes) and Lane C horizontal rules (triple-dash horizontal rules) plus apply exact 9.81 m/s^2 / 37.86 kg shielded dry mass numbers to Stage 2/5 worked sorties.
* [UNRESOLVED-GAP] Subagent-Assisted Flanking Bonus: Quantify exact acoustic triangulation reduction when 1 or more SubT Snake / UAV scouts passively mark target LKEP over low-power tight-beam optical or wire tether (queued for Wave 2 refinement).
8. Combat/Stealth Relay TX Duty-Cycle, Cold Ohmic Sag & Brownout Load-Shed Ladder (DT-RIP-PWR-03, v5)
Revision Note (v5, 2026-12-25, :25 Cluster C1 Fixer Tick): Added Section 8 addressing DT-RIP-PWR-03 (P0, Lane J slice). Lanes A/B slices stay with :15/:20. Strictly pre-code engineering spec, zero runtime LLM, zero visuals/audio (Rule G-SCOPE-01).
8.1 Relay TX Duty-Cycle Power Budgets (Combat & Stealth Modes)
* Idle Watch (stealth baseline): 2.0 W continuous (100% passive RX), zero active emission signature.
* Stealth Ping (low-probability burst): 8.0 W peak at 10% duty cycle = 0.8 W average (minimizes detection footprint).
* Encrypted Burst TX (tactical report/DTN sync): 25.0 W peak at 20% duty cycle = 5.0 W average.
* Sustained Relay Forward (multi-hop link): 45.0 W peak at 50% duty cycle = 22.5 W average (alerts RF-sensitive fauna if unshielded above +15 dBm).
8.2 Cold Ohmic Sag on 564.0 Wh Primary Pack (-15 C to -40 C)
* +20 C nominal: 564.00 Wh usable (100%), 444.00 Wh discretionary above 120.0 Wh reserve floor.
* -15 C cold derate (-32%): 383.52 Wh usable (68%), 263.52 Wh discretionary above 120.0 Wh reserve floor (synced to Lane B v7 Sec 13.2).
* -20 C deep-cold derate (-40%): 338.40 Wh usable (60%), 218.40 Wh discretionary above 120.0 Wh reserve floor.
* -40 C unheated extreme sag (-55% est): 253.80 Wh usable (45%), 133.80 Wh discretionary above 120.0 Wh reserve floor.
* Combat/stealth rule: Entering -40 C without external heating clamps max sustained relay TX to Stealth Ping (0.8 W avg) once remaining charge drops below 225.0 Wh.
8.3 Deterministic Four-Tier Brownout Load-Shed Priority Ladder
* Shed Tier 1 (shed first at <= 45% usable SOC): Active optical/LiDAR sweep and long-range scanning.
* Shed Tier 2 (shed at <= 35% usable SOC): High-rate Burst TX (25.0 W peak) and Sustained Relay Forward (45.0 W peak); drops to Stealth Ping (0.8 W avg).
* Shed Tier 3 (shed at <= 25% usable SOC): Auxiliary floodlight and non-essential chassis peripherals.
* Protected Tier 4 (hard floor <= 120.0 Wh reserve): Encrypted low-rate distress beacon (2.0 W) plus core thermal survival loop; never shed until battery cutoff.
9. Dynamic Storm Stealth Masking, Apex Detection Hooks & 3-State Subsystem Shutdown (v7, Cluster C1 Slice)
Revision Note (v7, 2026-12-25, :25 Cluster C1 Fixer Tick): Addresses DT-WORLD-SIM-03 (P1, Lane J slice) and DT-SRX18-01 (P1, Lane J slice), synced verbatim to LANE-C v7 Section 8. Strictly pre-code deterministic specification, zero runtime LLM, zero visuals/audio (G-SCOPE-01).
9.1 Biome-Storm Band Detection Modifiers (DT-WORLD-SIM-03, P1)
* CLEAR: L_floor +0 dB, optical LOS 80+ m (L_lux_factor 1.00).
* BUILDING: L_floor +12 dB, optical LOS 40 m (L_lux_factor 0.70).
* SEVERE: L_floor +26 dB (masks footsteps and light tool work), optical LOS 8 m (L_lux_factor 0.20).
* SHIFTING: L_floor +18 dB, optical LOS 20 m (L_lux_factor 0.45).
* DISSIPATING: L_floor +6 dB, optical LOS 55 m (L_lux_factor 0.85).
9.2 Apex Mob Detection Profiles (DT-WORLD-SIM-03, P1)
* Subterranean Burrower (MOB-BURROW-01): Seismic-only sensor channel (90 m heavy vibration, 12 m crouched 0.35 m/s crawl); zero optical or RF detection; dorsal E_pen_normal 1,800 J / weak seam 360 J.
* Sky-Hidden Glider (MOB-GLIDER-01): Optical and thermal updraft hunter (140 m CLEAR, collapses to 18 m SEVERE storm roosting window); keel E_pen_normal 680 J / wing membrane 45 J.
* Both templates evaluate dynamic states (INTACT, WOUNDED, DISPLACED, DEFEATED) on macro_world_tick with indirect Act 1 traces only when act_2_boundary_crossed == false.
9.3 Three-State Subsystem Shutdown Lifecycle for Combat/Stealth Rails (DT-SRX18-01, P1)
Grounded in :40 SOURCE-VERIFY-AUDIT-18-2026-12-25.md (Voyager 2 fault-protection shutoff and Voyager 1 LECP 0.5 W keep-alive motor; integrates with Section 8.3 brownout load-shed ladder):
* ACTIVE: Full rated draw (LiDAR, high-rate TX, thermal optics, aux actuators), immediate availability.
* OFF_KEEPALIVE_LOW_W: 0.5 W to 2.0 W continuous trickle maintaining seal heaters and calibration zero; reactivation takes 15 to 45 s and 1.0 to 3.0 Wh.
* OFF_COLD_DEAD: 0.0 W draw (undervoltage fault-protection latch or deep stealth dormancy); eliminates active RF/thermal signature and idle drain, but incurs cold-seize / calibration-drift risk and requires 120 to 300 s and 8.0 to 18.0 Wh inrush diagnostic restart (no free cold reboot).


10. Adaptive Drift Fallback & One-Way Transit Threat Coupling (v8, DT-DISC-E02, P2, Cluster C1 / Lane J Slice)
Revision Note (v8, 2026-12-25, :25 Cluster C1 Fixer Tick): Synced to Lane B v8.1 Sec 14.5 (DT-DISC-E02 Cluster B slice). Typed SSOT schema anchor (Rule G-SCHEMA-SSOT-01): schemas/navigation_fallback.schema.json. All numeric polling/drift coupling coefficients are tagged [Owner Determination]. Strictly pre-code deterministic specification, zero runtime LLM, zero visuals/audio (G-SCOPE-01).
10.1 DRIFT_FALLBACK Emission & LKEP Uncertainty Coupling
When continuous localization or relay lock fails and the chassis enters DRIFT_FALLBACK (from Lane B v8.1 Sec 14.5: +4.0 W continuous polling overhead, 0.08 km/km drift rate, non-resettable accumulator capped at 0.40 km DRIFT_SAFE_HOLD):
* Thermal Signature Delta (Channel C): The +4.0 W polling overhead adds +1.5 C chassis skin excess temperature above idle sleep baseline (dT_src rises from +4.0 C to +5.5 C) [Owner Determination].
* Acoustic / RF Stealth Interaction (Channels A and B): Passive inertial polling adds 0 dB acoustic emission and 0 dBm RF emission; active ultrasonic/UHF beacon pings fired to bound drift obey Section 8.1 Stealth Ping limits (8.0 W peak, 10% duty cycle = 0.8 W avg) so RF-homing Zone 3 sentinels are not alerted above -75 dBm.
* LKEP Uncertainty Radius: Navigation drift (drift_km, capped at 0.40 km over 5.0 km unreferenced travel) widens the player's own threat-map Last Known Emission Point (LKEP) error circle deterministically as r_err_m = 1000.0 * drift_km (up to 400.0 m max at DRIFT_SAFE_HOLD) [Owner Determination]. Physical landmark fix or Pod dock re-sync clears drift_km to 0.0.
* DRIFT_SAFE_HOLD Combat Rule: While halted inside DRIFT_SAFE_HOLD (0.40 km cap), the chassis enters low-profile stationary posture (acoustic 0 dB locomotion, thermal +1.5 C idle) and permits local optical/acoustic perimeter scanning without consuming propulsion Wh.
10.2 COMMIT_TRANSIT Pre-Commit Threat & Abort Readout
Before entering an irreversible one-way hazard corridor under COMMIT_TRANSIT (synced to Lane B v8.1 Sec 14.5):
* Conservative Pre-Commit Energy Floor (DT-SEAM-S5-01, Snapshot 152-35d, implemented-unverified): Explicitly separates corridor_discretionary_floor_wh (74.49 Wh corridor abort floor plus 32.00 Wh worst-case Stage 4 stealth detour margin = 106.49 Wh) from protected_tier4_reserve_wh (120.00 Wh hard distress beacon and thermal survival floor per Section 8.3). Combined total_pack_precommit_min_wh = 226.49 Wh (40.16 percent of 564.00 Wh nominal pack; 59.06 percent of 383.52 Wh usable pack at -15 C; 89.24 percent of 253.80 Wh usable pack at -40 C). Entering below 226.49 Wh triggers HOLD_RESERVE_BREACH warning displaying exact Wh deficit plus PRE_COMMIT_AUTOSAVE and permits override only via explicit force_below_reserve = true (zero soft-lock). [Owner Determination]
* Autosave & Recovery Binding: Binds PRE_COMMIT_AUTOSAVE strictly prior to crossing the corridor threshold. Inside the committed zone, brownout load-shed follows Section 8.3 (4-tier ladder down to 120.0 Wh protected distress/thermal floor if active encounter triggers).
* Act 1 Invariant: All drift/commit cues operate strictly against environmental hazards, non-sapient fauna, and ruin sentinels when act_2_boundary_crossed == false.
11. Minute-0 Acoustic Slip Feedback and Lockbox Force Rejection
11.1 Zone 0 Wrong-Way Talus Acoustic Feedback (DT-SIM-06, Cluster C1 Lane J Slice)
* Typed Schema Anchor (G-SCHEMA-SSOT-01): schemas/minute0_guards.schema.json
* Coupled Terrain State: Synced with Lane D v10 Sec 12.1 (Zone 0 RIM_WARNING_TALUS r in [32.0, 40.0) m and RIM_HARD_SCRIM r in [40.0, 45.0] m).
* Acoustic TelemetryDelta (inverse-square attenuation L(d) = L_1m - 20 * log10(d)):
   * Flat basalt walk baseline (SAFE_INTERIOR): 58.0 dB @ 1 m, 39.94 dB @ 8 m, 33.92 dB @ 16 m.
   * Loose scree skid (RIM_WARNING_TALUS): 63.0 dB @ 1 m (+5.0 dB slip penalty), 44.94 dB @ 8 m, 38.92 dB @ 16 m.
   * Scree stall/slide-back (RIM_HARD_SCRIM): 65.0 dB @ 1 m (+7.0 dB slip penalty), 46.94 dB @ 8 m, 40.92 dB @ 16 m.
* Detection Safety Invariant: Zone 0 enforces threat_level = 0 (zero hostile fauna spawns inside r <= 45.0 m). Wrong-way talus slips never trigger premature aggro, combat lock, or detection penalties in Minute-0; they strictly train diegetic acoustic slip awareness before Zone 1 entry.
11.2 Starter Seed Lockbox Combat/Pry Force Rejection (DT-SIM-06, Cluster C1 Lane J Slice)
* Target: ITEM-LOCKBOX-SEED-01 (20.0 kg nominal lockbox enclosing 1.4 kg inner starter seed vial; tow/winch/sled mode required at 250.0 percent of 8.0 kg continuous cap; DG-9 parity fix synced with LANE-C Sec 11.2, Snapshot 152-35e).
* Combat Hit / Pry Rejection: Any Act 1 melee, shove, or improvised pry strike (F_impact <= 250 N) against ITEM-LOCKBOX-SEED-01 resolves as DEFLECTED_NON_DESTRUCTIVE (damage_applied = 0.0, latch_yield_N = 1,200 N, seed_viability_pct = 100.0).
* Acoustic Spike Bound: Striking the lockbox produces a brief metallic ping telemetry event (66.0 dB @ 1 m, decaying to 47.94 dB @ 8 m), gated by a 1.5 s (150 tick) cooldown identical to MASH_GUARD_COOLDOWN so repeated strikes cannot spam noise events or degrade lockbox integrity.
* Status Note: DT-SIM-06 Cluster C1 Lane J slice implemented-unverified (pending independent :45 verification).
12. Relay Control-Plane Security and Non-Sentient EM-Defense Detection (v10, DT-SRX24-01, DT-SRX24-02 Cluster C1 Slice)
This section adds the Cluster C1 security and detection hooks for DT-SRX24-01 (Cards X1, X2, X3) and the secondary Cluster C1 slice for DT-SRX24-02 (Cards X4, X5, X6) from SEED-GAP-AUDIT-24-STRUCTURAL-EXTRACTION.md. Pre-code specification only; zero runtime LLM, zero visuals/audio (G-SCOPE-01), Act 1 zero-sapient.
12.1 Relay Blind-Hop Security Boundary (DT-SRX24-01)
Synced to LANE-C v11 Sec 12.1 and Sec 12.3 (historical control-plane precedents: Optical telegraph, UC Berkeley EECS optical telegraph notes, and History of Information ID 429):
* Intermediate relay nodes enforce HOP_BLIND_CTRL_ONLY clearance: they expose only the 10-value relay_ctrl_code control plane and opaque hop-routing header (hop_src, hop_dst, priority_tier, frame_crc).
* Stealth compromise or physical inspection of a HOP_BLIND_CTRL_ONLY mast never leaks payload plaintext or full codebook dictionaries; payload read attempts emit ERR_CLEARANCE_PAYLOAD_FORBIDDEN.
* Opposing-direction TX jamming or race conditions emit CTRL_DIR_CONFLICT and deterministically arbitrate P0 safety > P1 clue > P2 telemetry > P3 bulk (synced to LANE-B v8.4 Sec 14.2.1), preventing silent drop of high-priority safety alerts.
* Schema anchor: schemas/relay_control_plane.schema.json.
12.2 Non-Sentient EM-Defense Detection Gate (DT-SRX24-02 Cluster C1 Slice)
Synced to LANE-D v11 Sec 13 and LANE-K v13 Sec 18.2 (quarantine_exit_state). Literary motif (The Invincible, 1964) is strictly inspiration-tier pending :40 primary verification.
Sensor State
	Condition
	Detection Output
	Allowed Player Response
	EM_CLEAR
	Draw <= 35.0 W AND RF <= +15 dBm outside pocket
	DETECT_NONE
	Normal movement or retreat
	EM_SPOOF_MASKED
	Inside DEAD_ZONE_SWARM_FIELD, INERT_SPOOF_ACTIVE (0.0 W propulsion, <= 12.5 W standby (P_avionics incl. WD_RAIL_BODY_MCU <= 1.5 W, distinct from WD_RAIL_POD_BARE_SLEEP <= 18.0 W), 0 dBm RF)
	DETECT_NONE (suppressed)
	Stealth traversal or QUARANTINE_MARKED exit
	EM_ACTIVE_TRIGGER
	Inside pocket AND (draw > 35.0 W OR RF > +15 dBm)
	SWARM_DEFENSE_AGGRO
	Shed load/mute RF or execute retreat
	EM_QUARANTINE_EXIT
	Left pocket without escalation
	QUARANTINE_MARKED
	Valid non-escalation completion
	* Act 1 zero-sapient rule strictly preserved: DEAD_ZONE_SWARM_FIELD detection is pure threshold math on power draw and RF emission, with zero AI reasoning, zero dialogue, and zero runtime LLM.
* Zero double-counting on CHALLENGE-LOG: DT-SRX24-02 remains implemented-unverified (first slice logged in Snapshot 67 on Cluster D).
13. Wired Discharge Self-EMI Coupling and Strict Relic Target Predicate (v11, DT-CMB-EMI-02, DT-CMB-RELIC-03, Cluster C1 / Lane J Slice)
Revision Note (v11, Snapshot 76, :25 Cluster C1 Systems Fixer): Adds the Cluster C1 / Lane J owning slices for DT-CMB-EMI-02 (P1) and DT-CMB-RELIC-03 (P1), synced verbatim to verified LANE-B v8.5 Sections 14.16 and 14.17 (confirmed PASS in VERIFY-SYSTEMS-BATCH-B-C1-S74-2026-12-25.md). Pre-code specification only; zero runtime LLM, zero visuals/audio (G-SCOPE-01), Act 1 zero-sapient. Both rows remain implemented-unverified pending independent :45 Systems Verifier review (Lane A hardware sibling slices remain open for :15).
13.1 Wired Discharge Self-EMI Detection Coupling (DT-CMB-EMI-02, Lane J Slice)
Synced to LANE-B v8.5 Section 14.16 and Section 2.2 Channel B RF propagation (2.4 GHz link budget, -90 dBm floor, -75 dBm EMI-homing Ruin Sentinel alert threshold):
Discharge Mode
	Energy / Shot
	Added Mass
	Remaining Safe Payload (8.0 kg cap)
	Stun / Lock Duration
	Chassis SDC Trigger
	RF Peak / Alert Radius
	WIRED_STUN_UNISOLATED
	8.5 Wh
	0.00 kg
	8.00 kg
	15 s (1,500 ticks)
	+12.0%
	+28 dBm / 120 m
	WIRED_STUN_OPTO_ISOLATED
	11.2 Wh (+31.76%)
	+0.42 kg
	7.58 kg
	18 s (1,800 ticks)
	0.5% residual
	+8 dBm / 25 m
	DETACHED_CAP_SPIKE
	6.0 Wh pre-arm
	0.35 kg
	7.65 kg (pre-throw)
	Remote pulse
	0.0% chassis
	+18 dBm remote
	* Energy Ratio & Tick Check: 11.2 / 8.5 = 1.3176x (+31.76% energy cost for opto-isolation). At 10 ms base tick (100 ticks/s), 15 s = 1,500 ticks and 18 s = 1,800 ticks.
* Payload Margin Check: Unisolated continuous safe payload 8.00 kg (14.00 kg burst); opto-isolated 8.00 - 0.42 = 7.58 kg continuous safe (13.58 kg burst).
* Detection & Stealth Rule: Firing WIRED_STUN_UNISOLATED broadcasts +28 dBm (120 m alert radius), immediately alerting EMI-homing Zone 3 sentinels and escalating threat_pts toward Stage 3/4. Opto-isolation cuts alert radius by 95 m (79.2%) to 25 m (+8 dBm).
* Detached Spike Persistence: Thrown DETACHED_CAP_SPIKE units (0.35 kg, 40% to 85% recoverable = 0.14 kg to 0.30 kg material yield) persist as world-space ejected_debris_entity records per LANE-C v12 Sec 13.1 (zero silent vanishing).
* Remediation: Dock Cold Scrub clears accumulated SDC and EMI flags at 12.0 Wh / 120 s (360 W peak pod bench load).
13.2 Strict Mana-or-Living-Only Relic Target Predicate and LF 100 Hz Leak (DT-CMB-RELIC-03, Lane J Slice)
Synced to LANE-B v8.5 Section 14.17 and Section 2.4 Channel D dual-band mana coupling (LF induction 50 Hz to 1 kHz, 100 Hz reference dipole falloff):
* Strict Combat Target Predicate: Every relic activation evaluates (has_active_mana_core == true) OR (is_biological_living == true) deterministically before applying any effect.
* Mundane Target Rejection: Targeting mundane stone, dry timber, unpowered metal, or dead inert scrap returns ERR_RELIC_TARGET_MUNDANE with effect = 0.00, while still consuming 10% probe energy drain AND emitting the full LF 100 Hz inductive/acoustic leak. Zero silent free probing.
* LF 100 Hz Shielding & Liner Trade-Off:
   * Unlined baseline: 100% LF 100 Hz emission amplitude, 3 pulses per Dock Cold Scrub cycle.
   * Mu-metal / ferrite sleeve liner: reduces LF 100 Hz amplitude to 12% (-18.4 dB = 20 * log10(0.12)), adds +1.80 kg mass leaving 6.20 kg continuous safe payload (12.20 kg burst overload), adds +5.2 W continuous waste heat (raises Channel C thermal dT_src under sustained carry), and extends safe budget to 6 pulses per Dock Cold Scrub cycle (2.0x unlined).
* Combined Opto-Isolator + Mu-Metal Loadout Check: 0.42 kg + 1.80 kg = 2.22 kg dedicated mitigation hardware, leaving 8.00 - 2.22 = 5.78 kg continuous safe payload (14.00 - 2.22 = 11.78 kg burst overload).
* Scrub & Lockout Rule: Dock Cold Scrub costs 12.0 Wh / 120 s. Attempting relic discharge past the pulse-per-scrub cap (3 unlined / 6 lined) fails cleanly with ERR_SCRUB_OVERDUE_LOCKOUT until scrubbed at Pod Dock.
14. Act 1 Asymmetric Combat Physics and Sweeper Trap Contract (v12)
Status: implemented-unverified (Snapshot 91, Cluster C1 slice). Zero runtime LLM; pre-code specification only; Act 1 zero-sapient boundary preserved.
14.1 Asymmetric Loadout Physics, Recoil, Traction, and Stealth (DT-CMB-ASYM-01)
Synced to LANE-A v16 Section 15.1, LANE-M v17 Section 17.1, and typed schema schemas/act1_asymmetric_tools.schema.json. Prime Body baseline: 37.86 kg shielded dry mass (33.8 kg unshielded), 8.0 kg continuous safe payload, 14.0 kg burst overload cap (throttle within 90 s), g_local = 9.81 m/s^2, rho_0 = 1.225 kg/m^3. Dry basalt static anchor force limit is 267.41 N (mu = 0.72); wet Zone 3 slab static anchor force limit is 107.7 N (mu = 0.29).
Slow-charge mechanical launchers decouple winch power from projectile kinetic energy:
Launcher Tier
	Bolt Mass & Velocity
	Launcher Mass (kg)
	Winch Cycle & Noise
	Kinetic Energy (J)
	Impulse (N*s)
	Prime Recoil delta_v
	Avg Force (15 ms / 20 ms)
	Basalt / Wet Slab Check
	Compact Pistol Crossbow
	15 g @ 67.1 m/s
	1.4 to 1.8
	4 to 6 s
	33.7 J
	1.01 N*s
	0.027 m/s
	67.1 N (15 ms)
	25.1% dry basalt; stable unbraced
	Slow-Winch Torsion/Spring
	35 g @ 70.0 m/s
	2.8 to 3.6
	12 to 20 s, 78 to 84 dB
	85.8 J
	2.45 N*s
	0.065 m/s
	163.3 N (15 ms)
	61.1% dry; exceeds 107.7 N wet slab (brace required)
	Light Field Crossbow
	26 g @ 90.0 m/s
	2.2 to 2.9
	8 to 14 s
	105.3 J
	2.34 N*s
	0.062 m/s
	156.0 N (15 ms)
	58.3% dry; exceeds 107.7 N wet slab (brace required)
	Pneumatic/CO2 Bolt Gun
	28 g @ 105.0 m/s
	3.4 to 4.4
	15 to 30 s, 92 to 98 dB
	154.3 J
	2.94 N*s
	0.078 m/s
	196.0 N (15 ms)
	73.3% dry; exceeds 107.7 N wet slab (brace required)
	Jarvis USSS-21 (Baseline)
	Non-portable
	16.6 to 17.5 (> 14.0 kg cap)
	39.6 m/s nominal
	140 J
	7.07 N*s
	Non-portable
	353.5 N (20 ms)
	132.2% dry basalt; stationary mount / piton-braced only
	* Obliquity penetration invariant: E_req = E_pen_normal / max(0.35, cos(theta_obliq)). Against a 75 J Ruin Sentinel joint, the 105.3 J Light Field Crossbow breaches straight-on (75.0 J required), fails at 45 deg (106.1 J required), and fails at 70 deg (214.3 J required).
* Anti-brawl stealth and chemical interaction: Act 1 forbids face-tank brawling. CHEMICAL_PAYLOAD (0.8 to 1.8 kg, 1.20 kg nominal) applies bio-poison to bio targets only, solvents/surfactants to biofilms, and acid/brine to mild steel or mortar only (negligible effect on SiC, AR500, or Viton). Sealed canisters under >= 600 W/m^2 solar load gain +12.0 kPa/hr and vent 25% mass at 250 kPa.
* Deployable trap detection and acoustic envelope:
   * Snare or cable trip-anchor: 0.9 to 1.6 kg, 45 to 90 s rig time, 52 to 60 dB placement noise.
   * Deadfall trigger: 0.4 to 1.2 kg rigging, 180 to 420 s rig time, 96 to 108 dB collapse spike.
   * Tension spikes or caltrap strip: 1.2 to 2.2 kg, 85% to 95% recoverable.
   * Deployable shock plate: 1.8 to 2.6 kg, 60 to 120 J isolated capacitor bank.
   * Bait or acoustic lures: 0.3 to 0.9 kg (82 dB bell, 5 W heater, or 95 dB 150 J chalk flare).
   * Thermal or steam baffle: 0.5 to 1.5 kg IR/signature masking.
* Bolt loss/recovery physics: 40% to 70% permanent loss on basalt or masonry miss or oblique ricochet; 70% to 85% recoverable from soft tissue or timber.
14.2 MOB-SCRUB-01 Sweeper Trap Interaction and Recovery Contract (DT-CMB-SCRUB-04)
Synced to LANE-F v9.3 Section 12 and RESEARCH-ACT1-ASYMMETRIC-COMBAT-AND-RELICS-2026-12-25.md Section 4.2.
* MOB-SCRUB-01 corridor sweeper parameters: non-hostile automated rail sweeper with 185.0 kg dry mass (1,814.85 N static weight at g_local = 9.81 m/s^2), 45.0 kg unanchored drag threshold, 2,200 N anchor-bolt bypass invariant (1.21x margin above 1,814.85 N), 62 dB pre-sweep chime telegraph lasting 15 s (1,500 sim_clock_ticks), and a 12.0 hr (2 macro_world_ticks, 4,320,000 base ticks) reclamation bin recovery window before chute purge (0.45x to 0.50x closed scrap return).
* Prime Body collision hazard: if parked unanchored on an active Zone 3 or Zone 7A rail, the Prime Body (37.86 kg shielded dry mass < 45.0 kg threshold) is dragged off-rail by MOB-SCRUB-01.
* Deployable trap sweep rule: all unanchored traps, shock plates, snares, lures, and 0.35 kg detached capacitor spikes left on Zone 3/7A rails are swept cleanly into the reclamation bin unless mechanically anchored with anchor_bolt_hold >= 2,200 N.
* Zero-escalation tactical lure: players may trigger an 82 dB bell, 5 W heater, or chalk flare inside the 15 s (1,500 ticks) 62 dB chime window to lure < 45.0 kg targets onto the active rail for non-combat clearance without triggering hostile escalation.
* Acoustic mimicry counter-play: Zone 2/3 resonance-husk flora mimic the 62 dB chime as a SYNTAX_ONLY_ECHO with zero rail mass and zero physical sweeper arrival; detection requires rail-vibration or optical/mass cross-check rather than bare acoustic alert.


15. Silent Trace Detection Readability & Companion Emission Signatures (Snapshot 97, Cluster C1)
15.1 DT-WLD-SILENT-01: Trace Integrity Confidence & Detection Readability (P1, depth=3, Lanes C/F/G/J)
Grounded in RESEARCH-SILENT-WORLDBUILDING-NONSTORY-D3-2026-12-26.md and paired with LANE-C-WORLD-MOBS-ECONOMY-SPECS.md Section 15.1.
* Trace Confidence Coupling: Detection/recon sensors querying silent_trace_entry_v1 enforce integrity_fp in [0, 10000] (monotonically non-increasing unless refreshed). Any trace with integrity_fp < 3500 (low_confidence_threshold_fp, matching TACTILE_CORD_LOG 35.0% floor) outputs LOW_CONFIDENCE_RANGE +/-25.0% rather than exact bearing/age metadata.
* Palimpsest Layer Filtering & Readability Tiers: Sensor sweeps respect the 3-layer cap (0 precursor_mars, 1 collapsed_civic, 2 active_polity) and min_readability_tier (T0 to T3) plus palimpsest_overwrite_policy (STACK_BELOW, PARTIAL_MASK, PROTECTED_STRATUM), preventing occluded precursor layers from leaking as omniscient exact pings without appropriate tier equipment.
* Act 1 Archetype Encounter Parity: In Zone 1, pre_wakeup_epoch_v1 z1_village_archetype (ORDERED_WITHDRAWAL, T1_SCAVENGER_TAKEOVER, T2_TOOL_AMBUSH_DEN, ENVIRONMENTAL_FLOOD_FAILURE) restricts live hostiles to non-sapient fauna/scavengers (zero sapient actors in Act 1). Every ejected or collapsed residue resolves to a persistent linked_debris_entity_id (zero silent despawn).
* Verification Checks: VC-SIL-02 (confidence degradation below 3500 fp) and VC-SIL-06 (origin_polity_hash signature classification without visual/audio assets per G-SCOPE-01).
15.2 DT-COMP-CMD-02: Companion Combat Aggro, Decoy & Emission Signatures (P2, depth=3, Cluster C1 Slice)
Pairs with Cluster B LANE-B v8.5 Sec 14.18 (verified PASS in S74) and LANE-D-MOBILITY-VEHICLES-FAUNA.md Section 15.2.
* Channel A/B/C/D Signature Mapping for 6-State Companion FSM (Det-Ch A to D vs Link-Ch A to C Distinction): Maps each state of schemas/companion_command_fsm.schema.json (FOLLOW, SCOUT_RING, HAUL_SHUTTLE, RELAY_PARK, HOLD, RTB_ON_LOW_WH preempting at <= 74.49 Wh) onto LANE-J hostiles detection sensor channels (prefixed Det-Ch A through D to preclude confusion with link-layer Link-Ch A through C):
   * Det-Ch A (Acoustic / Mechanical): Elevated during HAUL_SHUTTLE and RTB_ON_LOW_WH full-throttle transit; minimized in HOLD and RELAY_PARK.
   * Det-Ch B (RF / Electric Comms): Reflects active 50 kbit/s Electric RF control bursts (20.48 ms per 128-byte cmd, 2.621 s per 16 KB burst); drops to idle beacon during link-loss fallback HOLD.
   * Det-Ch C (Thermal / IR): Scales with instantaneous motor/winch draw and radiator dump; spikes during 3:1 winch recovery or heavy payload shuttle legs.
   * Det-Ch D (Mana / Flux Relay): Active only when using 2 Mbps Mana relay (0.512 ms per 128-byte cmd, 65.54 ms per 16 KB burst; 40.0x ratio vs RF), carrying mandatory QUARANTINE_MANA_RELAY taint flag and emitting detectable MF/m^3 flux spike for mana-sensitive hostiles.
* Aggro & Decoy Deterministic Rules:
   * Commanded subunits in SCOUT_RING or RELAY_PARK may serve as deterministic acoustic/RF/flux decoys using strictly physical channel emissions (no scripted omniscient taunt magic and zero runtime LLM).
   * Hostile target selection evaluates highest weighted sum across Channels A/B/C/D inside the hostile's sensor profile.
   * If a decoy subunit is disabled, it transitions to persistent wreck state (Valheim cargo-stays-behind rule) and drops active RF/Mana relay emission while retaining decaying residual thermal signature (Channel C) until ambient equilibrium.
* Link-Layer Channel Mapping SSOT Lock (LANE-B v8.8 Sec 14.25.1 Parity):
   * Link-Ch A: Local short-range wired or optical dock handshake (direct trusted umbilical; dock rate only).
   * Link-Ch B: Electric RF / Optical (50,000 bps / 50 kbit/s; 128 B command = 1,024 bits / 50,000 = 20.48 ms = 3 base ticks min at 10 ms; 16 KB telemetry = 131,072 bits / 50,000 = 2.621 s = 263 base ticks; trusted P1/P2 with inline CRC-32).
   * Link-Ch C: Mana Relay (2,000,000 bps / 2 Mbps; 128 B command = 0.512 ms = 1 base tick min at 10 ms; 16 KB telemetry = 65.54 ms = 7 base ticks; forced QUARANTINE_MANA_RELAY with mandatory SHA-256 commit gate).
   * Throughput ratio: 2,000,000 / 50,000 = 40.0x higher raw throughput on Link-Ch C vs Link-Ch B.
   * Assertion rule CHANNEL_ID_MISMATCH_ASSERT enforces exact ID parity between LANE-J detection channels (Det-Ch A to D), LANE-D telemetry links, and LANE-B v8.8 Sec 14.25.1 link-layer IDs (Link-Ch A to C). Status of DT-COMP-CMD-02 registered strictly implemented-unverified.
Status of DT-WLD-SILENT-01 and DT-COMP-CMD-02 Cluster C1 slices is strictly implemented-unverified awaiting independent verifier audit.
16. Social-Mob Hierarchy Alarm Propagation, Decapitation Collapse, and Camp Takeover Detection (DT-ENV-SOCIAL-02)
Status: implemented-unverified (Cluster C1 / Lane J, Snapshot 111, aligned with LANE-I v8.3 Section 20). Grounded strictly in pre-code engineering specs, zero runtime LLM, zero visuals/audio (Rule G-SCOPE-01), with Act 1 zero-sapient boundary preserved.
16.1 Flat Integer Role Hierarchy & Alarm Propagation Ladder
* Role Hierarchy Enum: Pack and colony mobs evaluate integer rank ordering strictly as alpha_coordinator (0), sentry_tier (1), forager_worker (2), and reserve (3).
* Alarm Propagation Clock & Tick Mechanics: Evaluated across macro_world_tick intervals (6.0 hr = 2,160,000 base ticks at 10 ms fast tick):
   * 1. sentry_tier detects chassis intrusion via Channel A (acoustic), Channel B (RF), Channel C (thermal), or Channel D (mana flux).
   * 2. Sentry emits localized camp alarm event (acoustic telegraph or physical pheromone/drumming spike).
   * 3. alpha_coordinator ingests the alarm and escalates threat posture on the following tick cycle.
   * 4. reserve units mobilize toward perimeter choke points or flank axes.
   * 5. forager_worker units break task, retreating to inner burrows or stashing forage in the hoard cache.
16.2 Decapitation Collapse Window & Succession Failure
* If the alpha_coordinator is neutralized without an immediate promoted successor, camp cohesion degrades monotonically across 4 macro ticks (24.0 hr):
   * Macro Tick +1 (6 hr): Alarm relay radius drops by 40%; sentry response latency doubles.
   * Macro Tick +2 (12 hr): Reserve units cease coordinated flanking and hold defensive nests independently.
   * Macro Tick +3 (18 hr): Forager and worker caste abandon foraging runs; internal infighting or dispersion begins.
   * Macro Tick +4 (24 hr): Complete coordination breakdown; surviving units transition to dispersed self-preservation or opportunistic flee states.
16.3 Hoard Cache Stealth and Aggro Multipliers
* Persistent hoard_cache_id sites apply localized masking: concealed earthen or stone berm coverings dampen internal acoustic emissions by -12 dB, block optical line of sight, and baffle low-temperature thermal signatures (Channel C). Disturbance of cache contents within active sentry_tier detection radii applies an immediate 2.5x aggro radius multiplier and escalates warning ladder counters directly to Stage 3 circling/standoff.
16.4 Cross-Species Camp Takeover Detection Hooks
* When rival fauna or scavenger species occupy a collapsed camp, the system writes deterministic aftermath_trace_tag records containing old vs new species identifiers, decaying Channel C thermal age markers, and acoustic/odor track vectors. Recon sensors query these tags to distinguish between fully occupied, contested active battleground, and abandoned/vacated camps without requiring visual scene inspection.
* Act 1 Boundary Invariant: When act_2_boundary_crossed == false, all social-mob rules govern strictly non-sapient beasts, territorial packs, and subterranean colonies. Zero sapient factions, zero town curfews, zero runtime LLM, and zero visual/audio assets (Rule G-SCOPE-01).
17. Hazard-Ordered Derelict Teardown Detection, Decompression, and Arc-Cascade Rules (DT-SRX30-02, v15, Snapshot 119)
Status: implemented-unverified (Cluster C1 / Lane J Slice, awaiting independent :45 Systems Verifier; Audit 30 Cards AD7, AD8, AD9). Pre-code deterministic specification only; zero runtime LLM; visuals/audio out of scope (G-SCOPE-01); Act 1 zero-sapient.
17.1 Strict Teardown Sequence State Machine (VENT -> ISOLATE -> CUT)
* Step 1 (VENT): Equalize pressurized compartments (P_internal <= 101.3 kPa +/- 5.0 kPa) via manual bleed valve before structural breaching.
* Step 2 (ISOLATE): Sever or drain electrical buses, capacitor banks, and coolant/fuel lines prior to cutting load-bearing bulkheads.
* Step 3 (CUT): Perform structural separation only after VENT == true AND ISOLATE == true.
17.2 Out-of-Order Cut Consequences and Detection Spikes
* Skipping VENT before CUT triggers UNCONTROLLED_DECOMPRESSION: acoustic spike 108 dB @ 1 m (89.9 dB @ 8 m, 83.9 dB @ 16 m), ballistic panel hazard inside 6.0 m cone, and permanent loss of 35% to 65% adjacent loose salvage value (ejected as persistent debris per DT-SRX25-01).
* Skipping ISOLATE before CUT triggers ARC_OR_THERMAL_CASCADE: +28 dBm RF/EMI spike (120 m alert radius matching unisolated stun probe in Sec 13.1), 15.0% adjacent component burn loss, and mandatory chassis SDC check (+8.0% unshielded).
* Safe ordered teardown emits controlled cut signature (<= 72 dB @ 1 m, 0 dBm RF) and preserves 100% nominal salvage yield.
* Tick Census Note (ESC-TICK-60X, verified inline): Sec 11.2 (1.5 s = 150 ticks), Sec 13.1 (15 s = 1,500 ticks, 18 s = 1,800 ticks), Sec 14.2 (12.0 hr = 4,320,000 ticks), Sec 15.2 (3 / 263 / 1 / 7 ticks) all PASS at 10 ms/tick.
* Hygiene: Zero runtime LLM, zero visuals/audio (G-SCOPE-01), Act 1 zero-sapient, zero banned separators.


18. Tier-Gated Verb Signatures, Shortcut Stealth Tradeoffs, and Hygiene Sync (v16, Snapshot 127)
Status: implemented-unverified (Cluster C1 / Lane J Sibling Slices, zero double-count; synced to LANE-B v8.10 Sec 14.27). Pre-code deterministic specification only; zero runtime LLM, zero visuals/audio (G-SCOPE-01), Act 1 zero-sapient, zero hardcoded stop dates (DORMANT-THREAD-DEADLINE sole authority).
18.1 DT-PROG-05 Tier-Gated Verb Acoustic & EM Signatures (IQ-02)
* OPTICAL_ASSAY_PULSE (TIER_0_PRIME_HUMANOID): passive optical burst, <= 35 dB @ 1 m, 0 dBm RF (stealth-safe recon verb).
* WINCH_ANCHOR_BELAY (TIER_1_ANYMAL_X): motorized winch tension, <= 74 dB @ 1 m, local wired abort immune to >85 dB Faraday HF E-field blackouts.
* TOW_SLEIGH_COUPLE (TIER_2_B2_WARTHOG): heavy coupler latch and drag rumble, <= 82 dB @ 1 m, triggers high-radius territorial pack checks unless masked by storm wind band.
* RELAY_AERIAL_DROP (TIER_3_UAV_SWARM_PAIR): brief rotor hover/drop signature in 1.225 kg/m^3 air; aborts to RTB on wind-shear envelope trip.
18.2 DT-PROG-06 Shortcut Hoist vs Foot Scramble Acoustic Attenuation (IQ-07; Inverse-Square Law)
* CONTROLLED_HOIST (counterweight/trolley shortcuts Z2 to Z6): 68.0 dB @ 1 m, 49.9 dB @ 8 m, 43.9 dB @ 16 m, 37.9 dB @ 32 m.
* ROCK_SCRAMBLE (unassisted climb/detour): 78.0 dB @ 1 m, 59.9 dB @ 8 m, 53.9 dB @ 16 m, 47.9 dB @ 32 m.
* Tactical payoff: unlocked shortcuts are consistently 10.0 dB quieter at every distance band, rewarding early engineering investment with lower fauna aggro risk (not just faster transit).
18.3 DT-REQ-09 Hygiene Compliance
* Living Doc Hygiene: Edited in-place (Google Doc ID retired-drive-doc), zero duplicate .md uploads, zero banned separators in Sec 18, README-INDEX sole sibling ID registry.
19. Cluster C1 Combat and Tactical Contracts: Dual-Trunk Fault Tolerance, Split-Turn Telegraphs, and Grid Triage (v17, Snapshot 136)
Status: implemented-unverified (Cluster C1 slice; zero self-closure; pending independent verification by :45 Systems Verifier and sibling cluster slices). Pre-code specification only; zero runtime LLM calls.
Source Anchors:
* SEED-GAP-AUDIT-31 (audited in Snapshot 135; 6 claims verified; exact 49 percent Grid Defense cap excluded as untraceable non-transferable RNG).
* SOURCE-VERIFY-AUDIT-31-AND-STUBS-S135-2026-12-26.md
19.1 DT-SRX31-01 (P2): Conduit Overdrive Signature and Dual-Trunk Fault Tolerance
Cluster C1 tactical exposure and continuity slice; sibling Lanes A and B remain pending outside Cluster C1.
* Overdrive Tactical Signature: Running a conduit trunk at 72 V overdrive (1.5x nominal 48 V DC, 2.25x I^2R thermal stress, 400 bps/hr insulation burnout) emits a measurable thermal and electromagnetic signature that raises detection range against sensor-equipped patrols while remaining strictly deterministic.
* Outage Resilience: Single-trunk corridors carry 90.0 percent baseline availability and expose tactical assets to full blackout on sabotage or burnout (25.0 hr from 10,000 bps; 3.125 hr from degraded 1,250 bps). Splicing a buoyed abandoned line as a parallel backup yields 99.0 percent parallel availability (1 minus 0.10^2) and prevents instant blackout from single-point cutting.
19.2 DT-SRX31-02 (P2): Split-Turn Deterministic Intent Telegraphing, Displacement Leverage, and Infrastructure Triage
Cluster C1 / LANE-J combat and triage slice; sibling Lanes B and K remain pending outside Cluster C1.
* Split-Turn Deterministic Intent Telegraphing: Hostile units commit and render exact upcoming action vectors (target tile, displacement direction, hazard trigger, and timing phase) before the player resolution phase. No hidden mid-resolution target swaps or secret RNG dodge rolls invalidate the previewed tactical board.
* Displacement and Hazard-Chain Leverage: Tactical combat rewards positional leverage over raw HP attrition. As the canonical reference benchmark, a low-damage kinetic shove delivering 15 J to a 60.1 kg target moves the target 1 tile into an active hazard vent, triggering +85 J collision and environmental damage for 100 J total impact (a 6.67x leverage multiplier versus raw direct shove damage).
* Shared Infrastructure Triage: Tactical defense tracks shared civic and grid stability via grid_integrity_bps (integer range 0 to 10,000 bps). Enemy attacks against infrastructure nodes apply deterministic integrity deltas directly to grid_integrity_bps. No opaque or untraceable Grid Defense RNG cap (such as the excluded 49 percent cap noted in Audit 31) is imported.
* Degraded AI-Fallback Unit Continuity: Losing a human specialist does not trigger a permadeath soft-lock on critical machinery or defense frames. Control drops deterministically to AI_FALLBACK_BASELINE operating at 5,000 bps (50.0 percent) speed and efficiency so players retain degraded continuity while incentivizing specialist preservation and rescue.


20. Fail-Forward Quiet-vs-Tension Pacing Modulation Contract (INTAKE-12-9)
Status: implemented-unverified (extra_builder_5, 2026-12-30; awaiting independent verifier closure). Pre-code deterministic specification only; zero runtime LLM calls, zero visual or audio asset contracts (G-SCOPE-01), Act 1 zero-sapient preserved, zero banned separators.
20.1 Deterministic Pacing State Classification (Bounded Over LANE-J Threat State)
Every playable beat and encounter window classifies into exactly one mutually exclusive pacing state derived from the existing LANE-J Sec 5.1 integer counter threat_pts (0 to 100), Sec 16.1 alarm propagation state, and Sec 19.2 hostile intent telegraph state:
* TENSION_ACTIVE: threat_pts >= 25, or >= 1 committed hostile intent telegraph is live (Sec 19.2), or an active alarm propagation ladder step is firing (Sec 16.1). Quiet reflective beats are hard-suppressed during this state.
* RECOVERY_COOLDOWN: 1 <= threat_pts <= 24 with zero committed hostile intent telegraphs and zero active alarm steps. Represents the deterministic fail-forward decompression buffer after evasion, non-lethal deterrence, or hazard recovery; neither new escalation spikes nor premature quiet-beat reflections fire during cooldown.
* QUIET_REFLECTIVE: threat_pts == 0, zero committed hostile intent telegraphs, zero active alarm steps, and continuous calm duration >= 600 ticks (6.0 s at 10 ms/tick) with active emission signature <= 35 dB @ 1 m and 0 dBm RF (matching the OPTICAL_ASSAY_PULSE recon floor in Sec 18.1). Eligible for reflective log reading, passive ecology observation (paired with LANE-G), and non-urgent planning beats.
20.2 Mechanical Pacing-Modulation Checks (PM-01 through PM-04)
* PM-01 (No Mid-Telegraph Reflection Collision): Reject any beat schedule or slice event flagged quiet_reflective whose entry predicate permits threat_pts > 0 or overlaps a live Sec 19.2 intent telegraph window.
* PM-02 (Fail-Forward Decompression Floor): After any TENSION_ACTIVE encounter exits via non-lethal deterrence, stealth break, or degraded recovery, enforce a minimum RECOVERY_COOLDOWN hold of >= 600 ticks (6.0 s at 10 ms/tick) before the next TENSION_ACTIVE aggro trigger may arm unless the player explicitly re-enters an aggro radius or fires a loud verb (> 74 dB @ 1 m, Sec 18.1 WINCH_ANCHOR_BELAY ceiling).
* PM-03 (Emission-Gated Quiet Eligibility): Loud active transit or overdrive actions (TOW_SLEIGH_COUPLE <= 82 dB @ 1 m in Sec 18.1, unassisted ROCK_SCRAMBLE 78.0 dB @ 1 m in Sec 18.2, or 72 V conduit overdrive in Sec 19.1) automatically disqualify QUIET_REFLECTIVE eligibility for their active duration plus 300 ticks (3.0 s) decay, preventing calm-state prose from firing over active industrial noise.
* PM-04 (Anti-Spike Streak Guard): Within any contiguous 3-beat progression window, at most 2 consecutive beats may carry TENSION_ACTIVE classification unless a mandatory zone boss/core gate explicitly overrides it (ZONE_7B_CALDERA finale core). The third beat must resolve into RECOVERY_COOLDOWN or QUIET_REFLECTIVE with preserved player agency and zero forced soft-lock.
20.3 Non-Goals and Scope Boundary
* Strictly text-level and state-machine specification; no audio ducking curves, camera framing cues, or visual shader transitions are declared (G-SCOPE-01).
* Zero random pacing timers or runtime LLM sentiment scoring; all transitions evaluate deterministically on integer threat_pts, tick counts, and declared verb dB/RF bounds.



## 21. Zero Runtime LLM Determinism Audit (GOV-B07, Doc B R6)

Status: implemented_unverified (extra_builder_5 producer audit; awaiting independent verifier closure).
Scope: Zero runtime LLM determinism scan across extra_builder_5 owned lanes (LANE-G, LANE-J, and assets/zones.jsonl) using an 18-term pattern set (llm, openai, anthropic, gemini, claude, gpt, api_key, api key, runtime_llm, zero_runtime_llm, stochastic, embedding, prompt_template, llm_call, external_api, network_call, generative, non-deterministic).

Audit Results:
- docs/lanes/LANE-G-SYSTEMIC-FLORA-ECOLOGY.md (1,424 lines): 36 hits (33 policy assertions of zero runtime LLM, 3 row-stochastic Markov spillover weight math terms at L1055, L1115, L1117). 0 live runtime LLM API calls.
- docs/lanes/LANE-J-COMBAT-STEALTH-DETECTION.md (514 lines): 18 hits (all policy assertions of zero runtime LLM / deterministic formulas). 0 live runtime LLM API calls.
- assets/zones.jsonl (9 lines): 0 hits.

Disposition: PASS (0 runtime LLM, external API, embedding, or non-deterministic generative mechanics detected in extra_builder_5 owned lanes). Proposed companion repo-wide check: register this 18-term mechanical scan inside checklists/drift-checks.md once the owning governance lane promotes GOV-B07.


End of LANE-J-COMBAT-STEALTH-DETECTION.md.
## Timed Branch Discipline & Per-Tick Branch Tagging Contract (GOV-B13, Doc B R12)

Status: implemented_unverified (extra_builder_5 producer landing; awaiting independent verifier closure).
Scope: Adds the three missing timed forms of branch discipline inside LANE-J combat/stealth decision encounters (zero runtime LLM, deterministic tick boundaries).

1. No Premature Collapse Before Declared Decision Point:
   - Competing tactical branches (for example: stealth bypass vs. lure diversion vs. kinetic break) MUST remain live until the explicit decision_point_tick or player-confirmed commit flag is reached.
   - Early pruning of an unreached branch before its declared decision point is forbidden unless a hard resource floor (for example: SOC <= 25% reserve lock) renders it mathematically infeasible.

2. Per-Tick Branch Tagging:
   - Every encounter simulation step emits a deterministic branch_tag field recording the active candidate set (for example: BR_STEALTH_OPEN, BR_LURE_ACTIVE, BR_DISENGAGE_LOCKED) so post-run audits can verify live parallelism and detect silent premature collapse.

3. Scheduled Side-by-Side Branch Evaluation:
   - At each declared checkpoint tick (t_checkpoint in {entry, midpoint, pre_commit}), evaluate surviving branches side by side against the same state snapshot (energy_wh, detection_risk_bps, ammo_units, recovery_ticks) and log the delta table prior to selecting a winner.
   - Single-path assertions may only replace side-by-side evaluation after the decision_point_tick has locked.

End of LANE-J-COMBAT-STEALTH-DETECTION.md.
## Governance & Determinism Safeguard (GOV-B04, GOV-B09)

Status: implemented_unverified (extra_builder_5 producer landing; awaiting independent verifier closure).
Scope: Addresses governance rule findings GOV-B04 and GOV-B09 inside LANE-J with deterministic validation checks (zero runtime LLM dependency).

1. Source & Finding Class (GOV-B04):
   - Source: META-ANALYSIS-CHECKLIST-RULESET
   - Finding Class: shallow_work
   - Statement: Per-location unique functional asset manifest has no pairwise duplication check; a recycled generic settlement kit passes every current detector (Doc B R3 part 5); proposed landing: augmentation-depth item plus pillar_breadth_audit amendment note

2. Source & Finding Class (GOV-B09):
   - Source: META-ANALYSIS-CHECKLIST-RULESET
   - Finding Class: form_mismatch
   - Statement: Raw MIME storage form for uploaded governance files is a Drive-side carriage rule with no repo landing; recorded so the gap is a decision, not an oversight (Doc B R8)

3. Deterministic Enforcement Contract:
   - Every LANE-J encounter spec revision MUST explicitly verify and record compliance with GOV-B04 and GOV-B09 before promotion from implemented_unverified to closed.
   - Missing or silent verification records fail independent verifier review.

End of LANE-J-COMBAT-STEALTH-DETECTION.md.

## Governance & Determinism Safeguard (GOV-B14)

Status: implemented_unverified (extra_builder_5 producer landing; awaiting independent verifier closure).
Scope: Addresses governance rule finding GOV-B14 inside LANE-J with deterministic validation checks (zero runtime LLM dependency).

1. Source & Finding Class:
   - Source: META-ANALYSIS-CHECKLIST-RULESET
   - Finding Class: unchallenged_dimension
   - Statement: Per-branch one-page story grid lacks required fields: value shift, falsifiable core mystery question, climax stakes bound to a named resource (Doc B R13); proposed landing: pillar_breadth_audit instance material or per-branch dimension-challenge item

2. Deterministic Enforcement Contract:
   - Every LANE-J encounter spec revision MUST explicitly verify and record compliance with GOV-B14 before promotion from implemented_unverified to closed.
   - Missing or silent verification records fail independent verifier review.
## Governance & Determinism Safeguard (GOV-B18)

Status: implemented_unverified (extra_builder_5 producer landing; awaiting independent verifier closure).
Scope: Addresses governance rule finding GOV-B18 inside LANE-J with deterministic validation checks (zero runtime LLM dependency).

1. Source & Finding Class:
   - Source: META-ANALYSIS-CHECKLIST-RULESET
   - Finding Class: unchallenged_dimension
   - Statement: Systemic interaction check lacks the N-by-N pair completeness form and the named economy role mapping (sources, drains, converters, traders, feedback loops, deadlocks, dominant zero-cost strategies) (Doc B R17); economy half routes to the absent systemic_balance_and_limits skill

2. Deterministic Enforcement Contract:
   - Every LANE-J encounter spec revision MUST explicitly verify and record compliance with GOV-B18 before promotion from implemented_unverified to closed.
   - Missing or silent verification records fail independent verifier review.

## Governance & Determinism Safeguard (GOV-B31)

Status: implemented_unverified (extra_builder_5 producer landing; awaiting independent verifier closure).
Scope: Addresses governance rule finding GOV-B31 inside LANE-J with deterministic validation checks (zero runtime LLM dependency).

1. Source & Finding Class:
   - Source: META-ANALYSIS-CHECKLIST-RULESET
   - Finding Class: unchallenged_dimension
   - Statement: No standing missing-perspectives register revisited and expanded per pass; gap records attach to claims and components, not to perspectives never adopted (Doc B section 4); proposed landing: pillar_breadth_audit coverage matrix section

2. Deterministic Enforcement Contract:
   - Every LANE-J encounter spec revision MUST explicitly verify and record compliance with GOV-B31 before promotion from implemented_unverified to closed.
   - Missing or silent verification records fail independent verifier review.

## Governance & Determinism Safeguard (GOV-B29)

Status: implemented_unverified (extra_builder_5 producer landing; awaiting independent verifier closure).
Scope: Addresses governance rule finding GOV-B29 inside LANE-J with deterministic validation checks (zero runtime LLM dependency).

1. Source & Finding Class:
   - Source: META-ANALYSIS-CHECKLIST-RULESET
   - Finding Class: unchallenged_dimension
   - Statement: No recurring branch scorecard: active branches are not scored per cohesion axis at periodic passes as the merge decision record (Doc B section 5.2); proposed landing: combination_pricing branch scorecard record form

2. Deterministic Enforcement Contract:
   - Every LANE-J encounter spec revision MUST explicitly verify and record compliance with GOV-B29 before promotion from implemented_unverified to closed.
   - Missing or silent verification records fail independent verifier review.

## Governance & Determinism Safeguard (GOV-B33)

Status: implemented_unverified (extra_builder_5 producer landing; awaiting independent verifier closure).
Scope: Addresses governance rule finding GOV-B33 inside LANE-J with deterministic validation checks (zero runtime LLM dependency).

1. Source & Finding Class:
   - Source: META-ANALYSIS-CHECKLIST-RULESET
   - Finding Class: semantic_drift
   - Statement: Superseded-target pointer case is undetected: a citation that resolves cleanly but to a superseded plan is read by neither the pin recompute nor the out-of-repo scan (Doc B MP-11); the F12 referent-swap test (map row D8) covers the class at judgment level, no mechanical scan names superseded targets

2. Deterministic Enforcement Contract:
   - Every LANE-J encounter spec revision MUST explicitly verify and record compliance with GOV-B33 before promotion from implemented_unverified to closed.
   - Missing or silent verification records fail independent verifier review.

## Governance & Determinism Safeguard (GOV-B27)

Status: implemented_unverified (extra_builder_5 producer landing; awaiting independent verifier closure).
Scope: Addresses governance rule finding GOV-B27 inside LANE-J with deterministic validation checks (zero runtime LLM dependency).

1. Source & Finding Class:
   - Source: META-ANALYSIS-CHECKLIST-RULESET
   - Finding Class: unchallenged_dimension
   - Statement: Six-perspective cohesion matrix with per-perspective side-by-side branch comparison is not a pass form (Doc B section 3); proposed landing: pillar_breadth_audit perspective matrix amendment, blocked on vendored-skill amendment route

2. Deterministic Enforcement Contract:
   - Every LANE-J encounter spec revision MUST explicitly verify and record compliance with GOV-B27 before promotion from implemented_unverified to closed.
   - Missing or silent verification records fail independent verifier review.

## Governance & Determinism Safeguard (GOV-A10)

Status: implemented_unverified (extra_builder_5 producer landing; awaiting independent verifier closure).
Scope: Addresses governance rule finding GOV-A10 inside LANE-J with deterministic validation checks (zero runtime LLM dependency).

1. Source & Finding Class:
   - Source: 10-SELF-IMPROVEMENT-CONTRACTS-AND-CHECKLIST-2026-12-26
   - Finding Class: governance_by_copy
   - Statement: Ticket: cure the archive-policy conflict by landing one archive policy through the contract change form (predecessor zero-deletion policy against the repo archive rule in AGENTS.md and docs/organization.md). Interim disposition under ADR-008: the repo form governs the tree, the predecessor form is not preserved as a parallel policy, and nothing waits on this ticket

2. Deterministic Enforcement Contract:
   - Every LANE-J encounter spec revision MUST explicitly verify and record compliance with GOV-A10 before promotion from implemented_unverified to closed.
   - Missing or silent verification records fail independent verifier review.

## Governance & Determinism Safeguard (INTAKE-ADVSTORY-1)

Status: implemented_unverified (extra_builder_5 producer landing; awaiting independent verifier closure).
Scope: Addresses governance rule finding INTAKE-ADVSTORY-1 inside LANE-J with deterministic validation checks (zero runtime LLM dependency).

1. Source & Finding Class:
   - Source: ADVERSARIAL-AUDIT-STORY-AND-CLOSURES-2026-12-27.md
   - Finding Class: self_grading
   - Statement: 148 of 309 closed-verified tickets (47.9 percent) are pure rubber stamps carrying only the legacy baseline evidence string with empty type and DoD fields

2. Deterministic Enforcement Contract:
   - Every LANE-J encounter spec revision MUST explicitly verify and record compliance with INTAKE-ADVSTORY-1 before promotion from implemented_unverified to closed.
   - Missing or silent verification records fail independent verifier review.
## Asymmetric Threat Signaling and Non-Lethal Deterrence Contract (GAP-SUBN-11)

Status: implemented_unverified (extra_builder_1 producer landing; awaiting independent verifier closure).
Scope: Deepens pure-text asymmetric threat signaling and non-lethal deterrence rules inside LANE-J with deterministic validation checks (zero runtime LLM dependency, zero audio/visual asset contracts, zero numeric UI leak requirements).

### 1. Asymmetric Threat Class Taxonomy (Pure-Text Tiers)

Encounters distinguish three asymmetric threat classes so players read danger through concrete sensory prose rather than hit-point bars:

- `APEX_UNDETERRED`: Territorial leviathan-scale fauna or autonomous heavy units where frontal melee or standard projectile damage yields `E_raw < 0.6 * E_req` (Deflect / Scuff). Survival requires early read, acoustic discipline, decoy redirection, or timed boundary exit.
- `PACK_PRESSURE`: Coordinated low-mass swarm or sensor-relay scouts whose danger comes from additive detection and flanking convergence rather than single-hit lethality. Breaking relay lock or emitting wide-band masking resets pack vectors.
- `CURFEW_ENFORCER`: Act 2+ human patrol or restricted-zone sentinel operating under non-lethal arrest escalation first (`threat_pts < 80`) and lethal engagement only on armed resistance or repeated trespass.

### 2. Pure-Text Graduated Signaling Ladder (4 Cue Bands)

Each threat emits at least two distinct non-visual or plain-text sensory channels before `Stage 4: Commit / Attack`, mapped onto the existing bounded `threat_pts` counter (0 to 100) in Section 5.1:

| Band | `threat_pts` | Distance Lead (Text) | Required Pure-Text Cue Pair | Actionable Escape / Deterrent Window |
| --- | --- | --- | --- | --- |
| `AMBIENT_TRACE` | 0 to 19 | Far / off-axis | Environmental silence drop + physical trace (scratched casing, warm vent plume, crushed reed line) | Reroute silently or mask thermal/acoustic floor before line-of-contact |
| `ORIENTING` | 20 to 49 | Mid / sweeping | Directional bearing cue + cadence shift (clicking interval halves, floodlight sweep stalls, low rumble repeats) | Drop active emissives, crouch behind hard cover, or stage directional decoy |
| `THREAT_DISPLAY` | 50 to 79 | Close / flanking | Aggressive posture text + high-SPL warning call (84 to 92 dB class) or laser/RF lock buzz | Mandatory minimum 1 full decision turn before lunge; deploy deterrent or break LOS |
| `COMMIT` | 80 to 100 | Contact / lunge | Unambiguous vector commitment prose naming limb/turret/mouth opening and exact exit direction | Non-lethal counter-deterrent or sprint to narrow aperture / boundary line |

No `COMMIT` event may fire directly from `AMBIENT_TRACE` without passing through at least one `ORIENTING` or `THREAT_DISPLAY` turn unless the player initiates direct contact or triggers a scripted trap.

### 3. Non-Lethal Deterrence Matrix

All deterrents resolve deterministically against threat class, environment masking floor, and prior exposure count (`habituation_n`):

| Deterrent Tool / Action | Primary Channel | `APEX_UNDETERRED` | `PACK_PRESSURE` | `CURFEW_ENFORCER` | Cost / Side Effect |
| --- | --- | --- | --- | --- | --- |
| Chalk Fork-Bomb flare (95 dB @ 1 m) | Acoustic + thermal spike | Redirects once for 2 turns; ignores after `habituation_n >= 2` | Breaks pack vector for 3 turns | Draws secondary patrol within 150 m | Consumes 1 flare; raises local noise floor |
| Mechanical wind-up bell (82 dB @ 1 m) | Acoustic lure | Low pull; ignored if wind/rain masks above 75 dB | Splits 1 to 2 scouts off trail | Triggers `ORIENTING` inspection at bell coordinates | Reusable; requires retrieval or loss |
| Radio/comm kill + crouch (`EM_SILENT`) | RF + posture drop | Halts `threat_pts` growth; enables `-4/s` decay after 6 s | Prevents relay triangulation | Prevents trespass ID upgrade if outside LOS | Zero remote telemetry / map ping while active |
| Narrow-aperture retreat (`COVER_SEAL`) | Geometry / mass gate | Forces disengage when threat width exceeds aperture | Bottlenecks pack to single-file | Escalates to containment call if spotted entering | Limits player flank options to 1 exit |
| Low-tier `Palm Shove` (12 J default) | Short impulse | No stun; minor recoil warning | Knocks back single scout 1 step | Counts as resistance; escalates non-lethal to grapple | Costs energy/focus; audible clank |
| Surrender / weapon-stow (`YIELD`) | Social compliance (Act 2+) | Not applicable (no sapient parse) | Not applicable | Triggers non-lethal arrest & confiscation recovery hook | Temporary gear hold in Zone 6 recovery loop |

### 4. Habituation and Anti-Spam Decay

- Each repeated deployment of the same deterrent signature against the same threat entity within 10 turns increments `habituation_n` by 1.
- Effectiveness duration decays as `max(0, base_turns - habituation_n)` so identical flare-loop cheese collapses deterministically to 0 turns at `habituation_n >= base_turns`.
- `habituation_n` resets by 1 per 20 quiet turns (`threat_pts < 20` and zero deterrent emission in the zone).

### 5. Deterministic Validation Invariants (ATD-01..04)

- `ATD-01` (No Silent Ambush): Every `APEX_UNDETERRED` and `PACK_PRESSURE` encounter spec must define at least 2 distinct plain-text cues in `ORIENTING` and `THREAT_DISPLAY` before `COMMIT` is reachable.
- `ATD-02` (Minimum Decision Window): `THREAT_DISPLAY` must always expose at least 1 valid non-lethal action (`redirect`, `mask`, `retreat`, or `yield`) that does not require high-tier combat damage.
- `ATD-03` (Habituation Monotonicity): Repeated identical deterrent use against the same target within the cooldown window must never increase deterrence duration (`dur(n+1) <= dur(n)`).
- `ATD-04` (Pure-Text Determinism): Signaling prose and deterrent resolution must run solely from bounded state counters, geometry flags, and channel values with zero runtime LLM calls and zero mandatory visual/audio asset cues.

## MANA-SURFACE-01: Option 3 Inert-Immunity Tradeoff and Active-Mana Attack Surface

Owner ticket: `MANA-SURFACE-01` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `MANA-AMMO-01` (cartridge payloads), `RUNE-ENCHANT-01` (active rune inlays), `NOISE-SIG-01` (shared emitter signature fields).

### Orthogonal Axes and Exact Member Enums

- `mount_state`: `BARE_INERT_DEFAULT`, `SHIELDED_STOWED`, `MOUNTED_ACTIVE_LOW`, `OVERDRAWN_HIGH_FLUX`
- `signature_exposure`: `ZERO_INERT_STEALTH`, `SHORT_RANGE_LEAK`, `BEACON_DETECTABLE`, `WARD_TRIGGER_LOCK`
- `threat_interaction`: `BYPASSES_SENSOR`, `DRAWS_FAUNA_AGGRO`, `DISRUPTED_BY_NULL_FIELD`, `INDUCED_FEEDBACK_DAMAGE`
- `shed_recovery_mode`: `DROP_OR_JETTISON`, `FARADAY_RE_SHIELD`, `CONTACTOR_KILL_SWITCH`, `FORCED_THERMAL_VENT`

### Anti-Collapse Law and Illegal Transitions

- Default immunity: `BARE_INERT_DEFAULT` and `SHIELDED_STOWED` preserve `ZERO_INERT_STEALTH` and `BYPASSES_SENSOR` immunity against passive mana sensors and ward locks.
- Active surface: `MOUNTED_ACTIVE_LOW` and `OVERDRAWN_HIGH_FLUX` dynamically raise `NOISE-SIG-01` mana-flux emission above zero, activating `DRAWS_FAUNA_AGGRO`, `DISRUPTED_BY_NULL_FIELD`, and `INDUCED_FEEDBACK_DAMAGE` exposure.
- Illegal combo 1: `OVERDRAWN_HIGH_FLUX` cannot retain `ZERO_INERT_STEALTH` simultaneously.
- Illegal combo 2: `BARE_INERT_DEFAULT` with zero mounted mana gear cannot suffer `DISRUPTED_BY_NULL_FIELD` or `INDUCED_FEEDBACK_DAMAGE` from active mana loops.
- Illegal combo 3: `FARADAY_RE_SHIELD` cannot run simultaneously while firing an active `OVERDRAWN_HIGH_FLUX` launcher.

### Recovery Modes (Reclaiming Inert Immunity)

| `shed_recovery_mode` | Effect on `mount_state` | Recovery Cost / Tradeoff | Resulting `signature_exposure` |
| --- | --- | --- | --- |
| `DROP_OR_JETTISON` | Instant return to `BARE_INERT_DEFAULT` | Temporarily abandons active `MANA-AMMO-01` or `RUNE-ENCHANT-01` gear on ground | `ZERO_INERT_STEALTH` |
| `FARADAY_RE_SHIELD` | Moves active gear to `SHIELDED_STOWED` | Cannot fire launcher during re-shield action; requires stow clearance | `ZERO_INERT_STEALTH` |
| `CONTACTOR_KILL_SWITCH` | Cuts active loop power from `OVERDRAWN_HIGH_FLUX` | Brief reboot/latch reset window before re-arming | `SHORT_RANGE_LEAK` (decaying) |
| `FORCED_THERMAL_VENT` | Dumps residual flux to mitigate `INDUCED_FEEDBACK_DAMAGE` | Audible/IR spike during vent; prevents runaway core rupture | `BEACON_DETECTABLE` (transient) |

## GAP-FRIR-11: Quiet Decompression Beats (R1-R3), First Contact Crossing, and Act 1 Quadruped Regression Cure (LANE-J Anchor)

This section anchors quiet decompression beats `R1-R3`, the First Contact crossing threshold posture, and the Act 1 quadruped locomotion regression cure directly into `LANE-J` alert, stealth, and posture mechanics.

### Quiet Decompression Beats (R1-R3)
- **R1 (Post-Encounter Stand-Down)**: Following any resolved threat, detection state decays through `ALERT -> CAUTIOUS -> QUIET_DECOMPRESS` over a mandatory unhurried stillness window before normal traversal prompts re-enable. Ambient wind, servo cooling ticks, and lantern sway carry the beat without music stingers.
- **R2 (Camp-Edge Shared Silence)**: At rest thresholds, the bot powers non-essential targeting optics down (`optics_profile=low_glare`) while maintaining passive perimeter listening. Companion dialogue stays optional and sparse; leaving the scene unpressed preserves bond warmth rather than penalizing silence.
- **R3 (Return-to-Path Reflection)**: After clearing a contested ruin or losing a tracked contact, the bot pauses at the last line-of-sight break, logs one terse observation (`observed_absence=true`), and resumes bipedal upright travel without auto-triggering combat chatter.

### First Contact Crossing Detection Posture
- Crossing the First Contact threshold forces `weapon_posture=stowed_visible` and caps pursuit acceleration until the human counterpart signals intent (`peaceful_hold`, `retreat`, or `hostile_commit`).
- Acoustic and visual detection cones remain symmetrical across the threshold so neither side silently ambushes the other during the opening stillness window.

### Act 1 Quadruped Regression Cure
- **Invariant**: Act 1 baseline bot locomotion locks to `gait_mode=bipedal_standard` for idle, walk, stealth crouch, and First Contact crossing states; accidental fallback to `quadruped_low_crawl` outside explicit low-clearance crawl vents or structural damage states is disallowed.
- **Verification hook**: Any Act 1 encounter fixture starting outside a labeled crawl vent must assert `gait_mode != quadruped_low_crawl` across frames 0..N until a physical clearance constraint or actuator fault explicitly triggers it.
## DT-FC-HUMANOID-COVER-01: Humanoid Disguise, Multi-Channel Leak Checks, and Reveal Reaction Matrix

This section specifies disguise integrity checks, four-channel physical emission leak checks, and the `cover_blown` / `robot_reveal` reaction matrix governing a humanoid-silhouetted unit operating under human cover.

### 1. Cover States and Disguise Integrity Checks

Valid cover states form the ordered progression:

- `DISGUISED_INTACT`: Armor silhouette, cloak coverage, posture, and silent duty cycle pass casual human inspection.
- `SUSPICIOUS_TELL`: One non-conclusive anomaly observed (cadence hitch, muffled servo, brief glint, or silence anomaly); observers probe or stare without full reveal.
- `COVER_BLOWN_OUTSIDER`: Cover fails as a local human identity (foreign accent/muteness, non-standard gear, forged papers, or unexplained endurance), flagging the unit as an unknown outsider without confirming machine origin.
- `ROBOT_REVEAL_WITNESSED`: Direct physical or multi-channel evidence confirms non-biological construct origin to at least one living witness.

Disguise check axes (evaluated per inspection window):

| Axis | Check Criterion | Pass Posture | Failure Trigger (`SUSPICIOUS_TELL` / escalation) |
| --- | --- | --- | --- |
| Armor / Silhouette | Full helm/visor seal, layered cloak/tabard over joints, shoulder/hip width softened | Human-plausible traveler or armored courier | Exposed actuator seam, missing collar seal, or rigid non-breathing torso at close range |
| Behavior / Gait | `gait_mode=bipedal_standard`, damped footstep tempo, idle micro-sway enabled | Unhurried human cadence matching crowd pace | Perfectly metronomic stride, zero fatigue after heavy haul, unblinking/zero-turn head snap |
| Speech / Social | Minimal scripted cadence, hooded silence, or plausible vow-of-silence cover | Deflects close chatter to brief gestures | Uncanny flat inflection, delayed canned response, or failure to acknowledge local idioms |
| Mana-Aura Check | Bare inert default (`ZERO_INERT_STEALTH`) carries no magical flare | Reads as mundane non-mage | Active unshielded mana mount breaks inert baseline (see mana exposure rules above) |

### 2. Multi-Channel Leak Checks (Acoustic, RF, Thermal, Optical)

Each active leak channel evaluates independently against observer range, ambient masking, and armor shielding:

| Channel | Emission Source | Shielded / Masked Baseline | Leak Condition | Detection / Escalation Effect |
| --- | --- | --- | --- | --- |
| `acoustic` | Servo whine, cooling fans, hydraulic/joint clack | Damped padding, low-torque walk, high ambient wind/crowd noise | Unmasked high-torque sprint, fan spin-up in quiet interior, metal-on-stone joint strike | Close-range `SUSPICIOUS_TELL`; repeated ticks inside quiet room escalate to `COVER_BLOWN_OUTSIDER` |
| `rf` | Active telemetry bursts, drone/relay handshakes, unshielded oscillator bleed | Silent-bus / Faraday-stowed mode (`rf_tx=off`) | Unshielded burst near salvaged receivers, ward-tuned sensors, or attuned relay crystals | Triggers electronic/anomaly alert; zero direct human sensory read unless witness holds compatible detector |
| `thermal` | Exhaust vents, battery discharge radiators, sustained actuator heat | Insulated cloak, ambient-equilibrium duty cycle, slow cooling | Hot radiator plume in cold air, scorched breath-substitute vent, high-wattage discharge flush | Visible vapor/shimmer plume in cold rain/night triggers `SUSPICIOUS_TELL` or close-touch `ROBOT_REVEAL_WITNESSED` |
| `optical` | Lens glint, status LEDs, active IR/laser ranging emitter | Shuttered visor, `optics_profile=low_glare`, status LEDs dark | Exposed status LED behind seam, specular optic glint in torchlight, visible ranging beam | Direct torchlight glint or exposed non-human lens glow triggers `SUSPICIOUS_TELL` -> `ROBOT_REVEAL_WITNESSED` at close range |

### 3. `cover_blown` / `robot_reveal` Reaction Matrix

Observer reactions depend strictly on whether the witness only breached human cover (`COVER_BLOWN_OUTSIDER`) or confirmed non-biological origin (`ROBOT_REVEAL_WITNESSED`).

| Observer Class | On `SUSPICIOUS_TELL` | On `COVER_BLOWN_OUTSIDER` | On `ROBOT_REVEAL_WITNESSED` | Witness Propagation |
| --- | --- | --- | --- | --- |
| Medieval Civilian / Peasant | Lingering glance, gives wider berth | Guarded gossip, refuses lodging/credit until vouched | Shock, flight, or urgent alarm to local watch | Local rumor hop (1 settlement ring unless calmed) |
| Guild / Artificer / Scholar | Inspects seams and gear craftsmanship | Curious bargaining, probes origin/forge mark | Intense study, containment offer, or cover-as-golem rationalization | Targeted log/ledger note; delayed faction ping |
| Watch / Militia Guard | Verbal halt, checks papers/visor | Detain/escort outside gate, heightened patrol | Weapon draw, quarantine call, or commander escalation | Same-shift alert chain inside settlement |
| Inquisitor / Clerical Monitor | Follows silently, cross-checks witness stories | Formal interrogation, heresy suspicion raised | Immediate heresy/anomaly classification, seizure or purge order | High-priority regional courier report |

### 4. Anti-Collapse Rules and Illegal Combos

- **No omniscient reveal:** Observers cannot jump directly from `DISGUISED_INTACT` to `ROBOT_REVEAL_WITNESSED` through solid occluders or without either a failed close-range inspection axis or a positive leak check.
- **No silent active beacon:** Retaining `DISGUISED_INTACT` while emitting unmasked status LEDs (`optical` leak), sustained hot radiator plumes in quiet close quarters (`thermal` leak), or loud high-torque actuator chatter (`acoustic` leak) is invalid.
- **Two-stage identity split:** `COVER_BLOWN_OUTSIDER` is distinct from `ROBOT_REVEAL_WITNESSED`. A blown human disguise (foreigner/mute courier) does not automatically grant witnesses knowledge of robotic internals.

### 5. Timing Note for `LANE-E` Iron Outsider Prose

- `LANE-E` Iron Outsider prose variants are **post-breach only**: human-facing narration and dialogue framing the unit as an "Iron Outsider" must not fire while cover state remains `DISGUISED_INTACT` or merely `SUSPICIOUS_TELL`.
- Use outsider-ambiguous diction on `COVER_BLOWN_OUTSIDER` (stranger, silent iron-clad courier, off-realm armor) and reserve explicit mechanical/construct recognition prose strictly for `ROBOT_REVEAL_WITNESSED` witnesses after the underlying leak or inspection check resolves.
