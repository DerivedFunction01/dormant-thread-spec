Revision v17 (Snapshot 136, :25 Systems Fixer Cluster C1, 2026-12-26): Added Section 19 (Cluster C1 Mobility Contracts: Cyclic Window Commute Math and Payout Tension Brake for DT-SRX23-02 and DT-SRX31-01; zero self-closure, strictly implemented-unverified pending :45 verification).


Revision v15 (Snapshot 119, 2026-12-26, :25 Systems Fixer Cluster C1; implemented-unverified): Synced to LANE-B v8.8 Section 14.25.1 and LANE-J v14 Section 15.2 for DT-COMP-CMD-02 channel parity. Applies ESC-TICK-60X tick-scaling fix to Section 16.4 neglect_ticks (288,000 -> 17,280,000 base ticks) and appends Section 16.6 census. Adds Section 17 (DT-SRX30-02 economic commons-debris cutoff, persistent multi-shift wreck staging, pre-commit scouting mobility, and DT-RLY-TIER-01 heavy tower haul bounds). Scope: pre-code only, zero runtime LLM, zero visuals/audio (G-SCOPE-01), Act 1 zero-sapient.


Revision v8 (2026-12-25, :25 Cluster C1 Fixer Tick): Added Section 10 reconciling DT-WORLD-SIM-03 (P1, Lane D mobility/traversal multipliers across dynamic biome-storm bands, Subterranean Burrower low-vibration crawl corridor, and Sky-Hidden Glider high-wind roosting windows synced to LANE-C v7 Sec 8.2). Marked strictly implemented-unverified pending independent :45 / :50 verification. Zero banned separators, zero runtime LLM, zero visuals/audio (G-SCOPE-01).


Revision v7 (2026-12-25, :25 Cluster C1 Fixer Tick): Added Section 9 (DT-GF-02, P1 Cluster C1 / Lane D slice: transit conduit backpressure hooks, tow/winch shelter-phase lockdown rules, and fauna conditioning shift modifiers) and renumbered trailing duplicate ## 5. firebreak section to ## 8. for monotonic heading hygiene. Marked strictly implemented-unverified. Zero banned separators, zero runtime LLM, zero visuals/audio (G-SCOPE-01).


Revision v6 (2026-12-25, :25 Cluster C1 Fixer Tick): Completed DT-GRAD-JBL-01 Lane D slice (removed 3 hardcoded stale sibling Drive IDs in header, routing to README-INDEX as sole live Drive-ID registry). Marked strictly implemented-unverified.


Revision v2 (:20 tick, 2026-12-25): Resolved DT-ESC-MATH-02 (Lane D slice: locked 9.81 m/s^2 and 1.225 kg/m^3, scrubbed legacy 9.42/1.18 pending notes), DT-ESC-MATH-03 (Dock Cold Scrub 18 Wh -> locked 12 Wh), and DT-ESC-MATH-04 (Lane D slice: mU/m^3 -> MF/m^3). Superseded v1 archived in 04_Archive_Backups/.
Dormant Thread: Lane D Mobility, Vehicles, Infrastructure, and Grounded Fauna Conditioning Specification (v4: FMEA Wear-Out & Asymmetric Route Multipliers)
Status: Wave 1 Candidate Spec Draft (Lane D: Locomotion, Vehicles, Civil Infrastructure, Thread-Transfer Fast Travel, and Grounded Animal Conditioning) Date: 2026-12-24 Baseline Anchors Read (Canonical filenames; see README-INDEX retired-drive-doc for sole live Drive-ID registry per DT-GRAD-JBL-01 class cure):


* LANE-A-HARDWARE-COMPUTE-SPECS.md (active Drive ID resolved via README-INDEX)
* LANE-C-WORLD-MOBS-ECONOMY-SPECS.md (active Drive ID resolved via README-INDEX)
* LANE-M-MISSION-MANIFEST-ISRU.md (active Drive ID resolved via README-INDEX)
* SEED-GAP-AUDIT-1-OPENWORLD-SANDBOX.md (Drive ID: retired-drive-doc)


Hard Constraints Honored:


* Zero runtime LLM in any gameplay loop, navigation, caravan schedule, or animal conditioning state machine. Every system is 100% deterministic.
* Strictly grounded in real-world classical mechanics, vehicle energy budgets, aerospace data, civil engineering, and animal physiology/ethology.
* Strictly pre-code scope: zero game-engine, 2D vs. 3D, camera, shader, or art-asset references.
* Formatting hygiene: zero em-dashes, zero en-dashes, zero middots, zero Unicode bullet glyphs, and zero vertical pipe characters anywhere in this document.
* Act-gating invariant: Act 1 has ZERO human or sapient contact (strictly mobs, hazards, wrecks, ruins, and survival). Hired carts, guild mounts, teamsters, and commercial caravan services unlock strictly in Act 2+ (post-boundary crossing).


Tag Legend:


* [CORE] = Load-bearing mobility spine required for v0.3 lock.
* [OPT] = Modular plug-in transport or infrastructure layer behind clean physical interfaces.
* [DEFER] = Quarantined outside v0.3 spine.
0. Canonical Constants, Gravity Flag, and Shared Pricing Equations
0.1 Locked Canonical Planetary Constant (g = 9.81 m/s^2, rho_0 = 1.225 kg/m^3)
Cross-lane review confirms an unresolved drift between existing anchor drafts:


* LANE-A and LANE-M specify g = 9.81 m/s^2 (1.00 g, 2.637x Mars 3.72 m/s^2) and rho = 1.225 kg/m^3 (76.6x Mars CO2 0.016 kg/m^3).
* LOCKED DATUM (CANONICAL-CONSTANTS-AND-ZONE-LOCK Section 2.1): g = 9.81 m/s^2 (1.00 g, 2.637x Mars) and rho_0 = 1.225 kg/m^3 (76.56x Mars) across all active lanes (Lane C v3, A v3, M v2, D v2).


Resolution Status: LOCKED (RISK-D0 resolved). All baseline energy and force figures in Lane D compute strictly at g = 9.81 m/s^2 and rho_0 = 1.225 kg/m^3. Legacy 9.42 m/s^2 and 1.18 kg/m^3 comparisons are retired.
0.2 Deterministic Energy Equation (SI and Game-Economy Units)
For wheeled, tracked, towed, and legged ground locomotion:


* E_km (Wh/km) = ((m_total * g * (C_rr * cos(theta) + sin(theta))) / eta_drive) * (1000 / 3600) + (P_avionics / v_ground) * (1000 / 3600)
* Where m_total = dry mass + payload (kg), theta = slope angle (rad), C_rr = terrain rolling or stride resistance coefficient, eta_drive = drivetrain efficiency (wheels 0.78, wheels+trailer 0.75, tracks 0.65, legs 0.52), P_avionics = continuous baseline compute/sensor draw (W), v_ground = speed (m/s).
* Energy per payload unit: E_pay (Wh/km per kg payload) = E_km / m_payload.
* Li-ion UN 38.3 temperature derating (per Lane C): 15 C to 35 C = 100% cap; 0 C = 88% cap (+12% I^2R heat loss); -15 C = 68% cap (+28% loss, charging locked without 18 W pack heater).
* Note on ground-pressure sinkage: soft mud/loam sinkage z_sink scales exponentially with ground pressure p_g = (m_total * g) / A_contact, inflating C_rr sharply for small narrow tires compared to wide tracks, boat hulls, or biological splayed hooves/feet.
0.3 Universal Pricing Schema (Required Metrics per Option)
Every movement option below specifies:


* Energy Cost (Wh/km and Wh/km per kg payload, or kcal/day plus L water/day for fauna)
* Speed (km/h nominal and terrain-limited)
* Payload (kg rated at 1.0 g baseline)
* Build or Salvage Cost (non-fabricable vs. local materials)
* Maintenance and Wear per 100 km
* Terrain Limits (slope deg, surface mu, sinkage mm, water depth m, wind m/s)
* Signature Profile (acoustic dB at 1 m, EM/RF dBm, mana exposure MF/m^3 vulnerability)
* Failure and Recovery Risk
* Act Unlock and Provenance Tag
1. Foot Traversal and Civil Infrastructure (GAP-04, GAP-29)
1.1 Unassisted Walking: Prime Body (Bipedal Humanoid, ADR-002: 33.8 kg unshielded / 37.86 kg shielded) [CORE] (Auxiliary quadruped bots/drones remain separate rigs.)
* Reference Chassis: 34 kg dry, 8 kg payload (42 kg gross) per Lane A at g = 9.81 m/s^2 (locked Prime Body cap: 8.0 kg continuous safe / 14.0 kg short-burst overload cap per CANONICAL-CONSTANTS-AND-ZONE-LOCK Section 2.2; supersedes legacy 20.43 kg).
* Energy Cost (flat, v = 1.1 m/s = 3.96 km/h, P_avionics = 22 W, eta_drive = 0.52):
   * Ungraded basalt scree (Zone 4, C_rr = 0.22): 54.0 Wh/km (6.75 Wh/km/kg_pay).
   * Ungraded basalt scree +15 deg climb (Zone 4, C_rr = 0.22): 109.3 Wh/km (13.66 Wh/km/kg_pay).
   * Ungraded silt/wash (Zone 1, C_rr = 0.16): 40.8 Wh/km (5.10 Wh/km/kg_pay).
   * Ungraded silt/wash +8 deg climb (Zone 1, C_rr = 0.16): 71.1 Wh/km (8.88 Wh/km/kg_pay).
   * Graded compacted dirt road (C_rr = 0.13): 34.2 Wh/km (4.27 Wh/km/kg_pay).
   * Graded dirt road +8 deg climb (C_rr = 0.13): 64.5 Wh/km (8.07 Wh/km/kg_pay).
   * Dressed stone/cobble (Zone 6, C_rr = 0.13): 34.2 Wh/km (4.27 Wh/km/kg_pay).
* Note on C_rr Reduction Value: Grading a loose silt trail (C_rr 0.16 -> 0.13 for legs) saves 6.6 Wh/km (-16% total energy) for the bipedal humanoid Prime Body, but saves a massive 48% to 55% for wheeled rovers (where C_rr drops from 0.09-0.12 down to 0.04).
* Speed: 4.0 km/h flat (2.2 km/h on 20+ deg scree or mud splash).
* Payload: 8.0 kg nominal safe thermal margin (14.0 kg short-burst overload cap; triggers 6.95x+ I^2R thermal throttle within 90 s).
* Build/Salvage Cost: Start hardware (0 kg extra cost; 564 Wh pack).
* Maintenance / Wear per 100 km: Footpad elastomer wear (-4% grip/100 km on sharp scree); ball bearing L10 fatigue accelerated 18.34x vs. Mars (recalibration drift +0.15 mm nominal per 100 km).
* Terrain Limit: Max 22 deg continuous slope (30 deg scramble burst); 300 mm step; IP54 (blocks rain >15 s immersion without shelter).
* Signature: Acoustic 52 to 58 dB walk (quiet); EM negligible inside Faraday (>85 dB); mana safe in electric mode.
* Failure / Recovery Risk: 6.95x I^2R motor heat triggers thermal throttle (>85 C windings) on sustained climbs; drop >0.5 m risks Al 7075 leg buckling.
* Act Unlock: Early Act 1 (Day 0).
1.2 Heavy Quadruped Walking: Unitree B2-class Hauler [CORE]
* Reference Chassis: 60 kg dry, 40 kg payload (100 kg gross), eta_drive = 0.52, P_avionics = 35 W, v = 2.0 m/s (7.2 km/h nominal, 11.5 km/h burst).
* Energy Cost (flat / +10 deg climb, C_rr = 0.16): 88.7 Wh/km flat (2.22 Wh/km/kg_pay); 178.4 Wh/km at +10 deg (4.46 Wh/km/kg_pay).
* Build/Salvage Cost: Restored from Zone 2 Canopy Snag wreck or Zone 3 hull breach (requires harmonic gearbox + bearing pack + 2.25 kWh UN 38.3 battery).
* Maintenance / Wear per 100 km: High joint load; roller bearing L10 fatigue 25.34x Mars; requires 1 grease/shim calibration service per 150 km.
* Terrain Limit: 35 deg slope; IP67 (mud and shallow river wading up to 0.45 m); sinks in soft Zone 5 loam (20 to 50 mm).
* Signature: Acoustic 64 to 70 dB heavy footfalls (detectable by Vent-Stalkers and Silt-Backs via seismic vibration).
* Failure / Recovery Risk: Heavy 60 kg dead mass requires 3:1 winch or heavy rover to recover if wrecked (cannot be dragged uphill by 34 kg Prime Body).
* Act Unlock: Late Act 1 (salvage restoration).
1.3 Anchored Piton, Winch, and Cargo Zipline Rigs [CORE]
* Real-World Physics Check (50 m Vertical Cliff Elevation Gain, 42 kg Prime Body):
   * Ideal Gravitational Potential Energy: m * g * h = 42 * 9.81 * 50 = 20,601 J = 5.72 Wh.
   * Anchored Electric Winch (eta_winch = 0.60, drum + gearbox loss): 9.54 Wh total.
   * Switchback Walk Equivalent (25 deg scree slope, 118 m path length, C_rr = 0.22, eta = 0.52, v = 0.6 m/s): 17.36 Wh total.
   * Net Energy Savings: 7.82 Wh saved per 50 m vertical ascent (-45% Wh vs. switchback scree walk) PLUS eliminates 6.95x sustained leg-hip motor soak.
   * Downhill Cargo Zipline (gravity-fed trolley, friction mu = 0.04, 15 deg tensioned line): 0 Wh propulsion draw (pure brake dissipation, optional regenerative brake capture on heavy loads yields 2.5 nominal Wh/50 m drop per 50 kg load).
* Build / Salvage Cost per 50 m Span:
   * Piton Anchor Pair (2x rock bolts + titanium plates): 0.8 kg, fabricated steel/Ti + 10 min hammer drill (15 Wh + 85 dB acoustic spike).
   * Steel Wire Rope (6 mm 7x19 galvanized/stainless, 0.14 nominal kg/m): 7.0 kg per 50 m span (rated 22 kN breaking load, 4.4 kN safe working load at 5:1 factor).
   * Winch / Block-and-Tackle Module (3:1 mechanical advantage sheaves, 10% friction loss per sheave): 3.6 kg portable unit (recoverable).
* Speed: Winch hoist 0.3 to 0.5 m/s (1.1 to 1.8 km/h vertical); gravity zipline 4 to 8 m/s (14 to 29 km/h with eddy-current or friction brake).
* Payload: Up to 150 kg static cargo crate or 100 kg chassis lift (safe working load 4.4 kN).
* Maintenance / Wear per 100 km Equivalent (2,000 cycles): Cable fray inspection every 200 cycles; sheave bushing grease every 500 cycles; anchor corrosion check in Zone 4 acidic air.
* Terrain Limit: Requires solid basalt/granite/hardwood anchor points (fails in loose scree or wet mud without deadman buried beams).
* Signature: Installation creates sharp 85 to 95 dB acoustic burst (hammer/drill); ongoing zipline operation emits 45 nominal dB high-pitched wire hum; zero EM/mana signature.
* Failure / Recovery Risk: Unbraked heavy cargo overspeed (>12 m/s) shatters crates on arrival; frayed cable snap carries recoil hazard; lightning strike risk on exposed ridge spans if ungrounded.
* Act Unlock: Early Act 1 (basic piton + rope) to Late Act 1 (geared electric winch + permanent cargo ziplines).
1.4 Road Grading and Surface-Improvement Effort (Per 100 m Segment, 2.0 m Wide) [CORE]
* Grounded Engineering Basis (Compacting 200 m^2 corridor to lower rolling resistance C_rr):
   * State 0 (Raw Scree / Wash): Wheels C_rr = 0.09 to 0.16, sinkage 15 to 45 mm, abrasion wear +2.5%/km (scree).
   * State 1 (Cleared Trail, brush/boulders <150 mm removed): Wheels C_rr = 0.075, energy cost 120 nominal Wh/100 m manual/Spot-winch boulder dragging + 2.0 hr labor; 0 kg imported material.
   * State 2 (Graded Compacted Dirt Road, RASSOR blade/drum pass): Wheels C_rr = 0.040 to 0.045, sinkage 0 to 5 mm, abrasion wear -75%; cost 680 nominal Wh/100 m (RASSOR excavator at 2.5 kW * 0.27 hr) + 1.5 hr work, OR 450 kg imported gravel ballast if swampy Zone 5 substrate.
   * State 3 (Flagstone / Sintered Brick Paved Road, Zone 6 / Outpost arterial): Wheels C_rr = 0.025 to 0.035, zero mud sinkage; cost 1,200 nominal kg stone/sintered brick + mortar + 4.5 hr labor + 350 Wh mixer/roller draw.
* Acoustic Signature During Construction: State 1 = 62 dB (quiet hand-pry); State 2 = 82 dB (excavator drum/blade); State 3 = 88 dB (ramming/sintering).
* ROI Threshold (Wheeled Rover 125 kg): Upgrading 1 km of Zone 1 wash (C_rr 0.09 -> 0.04) saves 22.0 Wh/km nominal; break-even on a 6.8 kWh State 2 grading investment occurs at 309.1 km of cumulative transit (or 110 km nominal with a 552 kg Warthog-class hauler).
* Act Unlock: State 1 Early Act 1; State 2 Mid/Late Act 1 (after Zone 3 RASSOR salvage); State 3 Act 2 (mason collaboration / sintered brick kiln).
2. Mechanical Vehicles and Haulers (GAP-28, GAP-30)
2.1 Compact Electric Utility Rover: Clearpath Husky A200-class [CORE]
* Real-World Anchor: Clearpath Husky A200 (50 kg base mass, 75 kg max payload / 20 kg all-terrain, 1.0 m/s = 3.6 km/h max speed, 480 Wh SLA baseline upgraded to 960 Wh Li-ion UN 38.3 for Mars-derived hull).
* Energy Cost (P_avionics = 30 W, eta_drive = 0.78, v = 1.0 m/s):
   * Graded dirt / Zone 0 apron (125 kg gross, 75 kg payload, C_rr = 0.04): 25.8 Wh/km (0.34 Wh/km/kg_pay); +10 deg climb: 101.4 Wh/km (1.35 Wh/km/kg_pay).
   * Unimproved basalt wash (70 kg gross, 20 kg payload, C_rr = 0.09): 30.3 Wh/km (1.52 Wh/km/kg_pay); +10 deg climb: 72.5 Wh/km (3.62 Wh/km/kg_pay).
* Speed: 3.6 km/h nominal.
* Payload: 75 kg graded / 20 kg rough all-terrain.
* Build / Salvage Cost: Salvaged frame + 4 hub motors + 960 Wh Li-ion pack + 20 m copper harness (cannot fabricate brushless magnets or hub bearings locally).
* Maintenance / Wear per 100 km: Tire lug wear 1.2%/100 km (graded) vs. 8.5%/100 km (Zone 4 sharp scree); hub seal grit ingress requires cleaning every 60 km.
* Terrain Limit: Ground clearance 130 mm (blocks on rock ledges >150 mm or stairs); max slope 25 deg graded / 18 deg loose wash; sinkage 45 mm loose wash, 90 mm wet mud.
* Signature: Acoustic 48 to 54 dB (very quiet); EM low inside sealed tub; mana shielded if Faraday intact.
* Failure / Recovery Risk: Bogging in soft loam (Zone 5) drains pack rapidly via stall currents; thermal rise manageable on flats, spikes on >15 deg climbs.
* Act Unlock: Early to Mid Act 1 (Zone 1/2 salvage).
2.2 Heavy Electric Utility Rover: Clearpath Warthog-class [CORE]
* Real-World Anchor: Clearpath Warthog UGV (280 kg dry mass, 272 kg max payload = 552 kg gross, 1.52 x 1.38 x 0.83 m, amphibious tub option, 5,040 Wh battery pack per Lane C).
* Energy Cost (P_avionics = 60 W, eta_drive = 0.78, v = 2.5 m/s = 9.0 km/h):
   * Graded dirt road (552 kg gross, 272 kg payload, C_rr = 0.04): 83.8 Wh/km (0.31 Wh/km/kg_pay); +10 deg climb: 417.5 Wh/km (1.53 Wh/km/kg_pay).
* Speed: 9.0 km/h graded (4.5 km/h rough; 2.5 km/h amphibious paddle mode).
* Payload: 272 kg dry land (180 kg safe amphibious margin).
* Build / Salvage Cost: Major salvage recovery (Zone 3 hull bay or Zone 5); requires 5.04 kWh battery vault, 4 high-torque hub gearboxes, heavy Al-6061 tub welding.
* Maintenance / Wear per 100 km: High tire replacement demand (non-fabricable vulcanized rubber/elastomer); hub bearing check every 200 km; amphibious seal repack every 30 km immersed.
* Terrain Limit: Wide 1.38 m track width blocks narrow ruin doors (<1.5 m) and spiral stairs; slope max 25 deg dry / 15 deg wet mud; high ground pressure sinks deeply in saturated peat unless wide balloon tires or tracks fitted.
* Signature: Acoustic 62 to 68 dB gravel crunch + motor whine; moderate RF beacon; large physical silhouette draws Zone 6 civic scrutiny.
* Failure / Recovery Risk: If bogged or disabled in deep mud, 280+ kg dry mass exceeds every Act 1 rescue option except multi-point anchor winching or an ox-team in Act 2+.
* Act Unlock: Late Act 1 / Act 2 (primary outpost-to-outpost road hauler).
2.3 Towed Cargo Sled / Two-Wheel Trailer [CORE]
* Real-World Anchor: Low-mass welded Al-6061 unpowered cargo trailer (35 kg tare + 150 kg payload = 185 kg towed; attached to 110 kg/95 kg Lane A chassis = 355 kg gross train, 225 kg combined payload).
* Energy Cost (P_avionics = 40 W, eta_drive = 0.75, v = 1.5 m/s = 5.4 km/h, graded C_rr = 0.045):
   * Flat graded road: 65.4 Wh/km (0.29 Wh/km/kg_pay) - best dry-land Wh/kg ratio in game!
   * +10 deg climb: 288.5 Wh/km (1.28 Wh/km/kg_pay).
* Speed: 5.4 km/h graded (2.5 km/h rough); zero reversing stability on tight switchbacks.
* Payload: 150 kg trailer cargo (225 kg total train).
* Build / Salvage Cost: Fabricable! Welded Al/steel frame, axle, scavenged wheels/skis (winter snow sled swap drops C_rr to 0.030 on packed snow).
* Maintenance / Wear per 100 km: Wheel bearings and hitch pin wear (low cost, field replaceable); rubber tread wear 2.0%/100 km on graded dirt.
* Terrain Limit: Strictly limited to graded roads/snow flats (<12 deg steady); jackknifes or pushes tow vehicle downhill on >15 deg wet slopes without surge brakes.
* Signature: Acoustic +6 dB rattle over cobbles/gravel; zero EM/mana draw.
* Failure / Recovery Risk: Detached hitches on steep descents; mud suction turns sled into dead anchor.
* Act Unlock: Early to Mid Act 1 (cheap engineering multiplier).
2.4 Tracked Hauler (Skid-Steer Cargo Chassis) [OPT]
* Real-World Anchor: Lane A 110 kg dry / 95 kg payload hull converted to rubber/composite continuous tracks (205 kg gross, eta_drive = 0.65, P_avionics = 45 W).
* Energy Cost (flat / +10 deg climb):
   * Basalt scree (C_rr = 0.13, v = 1.5 m/s = 5.4 km/h): 120.1 Wh/km flat (1.26 Wh/km/kg_pay); 267.6 Wh/km at +10 deg (2.82 Wh/km/kg_pay).
   * Wet mud (Zone 5, C_rr = 0.14, v = 1.2 m/s = 4.3 km/h): 130.7 Wh/km flat (1.38 Wh/km/kg_pay); 278.1 Wh/km at +10 deg (2.93 Wh/km/kg_pay).
* Note on High Traction vs. High C_rr: Continuous tracks distribute ground pressure (sinkage 10 to 40 mm vs. 60 to 120 mm for tires in mud), enabling steady passage across Zone 4 scree and Zone 5 mud at the cost of +18% Wh turning drag and 3 nominalx to 4x higher flat Wh/km than a wheeled rover on a graded road.
* Speed: 4.3 to 5.4 km/h.
* Payload: 95 kg.
* Build / Salvage Cost: High (track belts, bogie rollers, sprocket seals, high-current motor controllers).
* Maintenance / Wear per 100 km: Track pad thermal softening near Zone 4 >55 C vents (+4.0% wear/100 km); rock wedging risks track throw requiring 30 min field lever repair.
* Terrain Limit: Climbs 30 deg scree; fails narrow spiral stairs (<1.4 m radius); damages Zone 6 dressed limestone paving (triggers civic penalty!).
* Signature: Acoustic 70 to 76 dB loud tread clatter (alerts predators and Ruin Sentinels widely); high thermal reject load.
* Failure / Recovery Risk: Thrown track leaves heavy dead hull immobilized; high motor heat soak during long climbs.
* Act Unlock: Late Act 1 (Zone 3/4 heavy terrain kit).
2.5 River Barge, Skiff, and Tethered Underwater ROV [OPT]
* Real-World Anchor (Cargo Barge / Towed Skiff): 300 kg welded displacement hull + 700 kg payload = 1,000 kg total displacement; calm water cruise v = 1.5 m/s (5.4 km/h), low Froude number drag 80 to 120 N, electric trolling thruster efficiency eta_prop = 0.55, P_avionics = 25 W.
* Energy Cost (Buoyancy Efficiency Miracle):
   * Calm flatwater (80 N drag): 243 W -> 45.0 Wh/km (0.064 Wh/km/kg_pay)!!
   * Mild head-current/chop (120 N drag): 352 W -> 65.2 Wh/km (0.093 Wh/km/kg_pay).
   * Solves Lane M RISK-M5 physically: moving 700 kg of Kilopower or Fabrication Bay modules by river barge uses 1/5th nominal (0.20x) the Wh/kg of a wheeled rover on a graded road and 1/20th of a tracked hauler on scree.
* Speed: 5.4 km/h calm (subtract river current speed 1 to 4 km/h upstream).
* Payload: 700 kg (barge) / 120 kg (skiff) / 2 kg sensor tip (tethered ROV, 100 m fiber/power umbilical, 0.8 m/s, 45 W).
* Build / Salvage Cost: Salvaged stainless sheet/transHab pontoon framing + sealed thruster/prop + marine sealant (non-fabricable Viton shaft seal).
* Maintenance / Wear per 100 km: Hull biofilm/algae scraping; prop shear pin swaps; shaft seal leak check every 25 km.
* Terrain Limit: Requires navigable depth >=0.45 m (barge) or >=0.20 m (skiff); seasonal winter river freeze halts hulls (converting river into low-C_rr ice sled corridor!).
* Signature: Acoustic 55 to 60 dB underwater prop cavitations (alerts Bog Leeches inside 14 m); silent on shore.
* Failure / Recovery Risk: Submerged log puncture sinks unrecoverable cargo unless sealed compartments exist; strong rapids capsize skiffs.
* Act Unlock: Late Act 1 (tethered ROV for flooded Zone 3 cellars) to Act 2 (river cargo barge between Zone 5 and Zone 6).
2.6 Heavy-Lift Cargo UAV: DJI FlyCart 30-class [OPT]
* Real-World Anchor: DJI FlyCart 30 (42.5 kg dry, 65 kg with dual DB2000 1,984.4 Wh batteries = 3,968.8 Wh total, 95 kg MTOW).
* Energy Cost (15 m/s = 54 km/h cruise in windless 1.0 atm air):
   * Dual battery (30 kg payload, 16 km max range, 18 min flight): 248.1 Wh/km (8.27 Wh/km/kg_pay).
   * Dual battery empty (0 kg payload, 28 km max range): 141.7 Wh/km.
   * Single battery emergency (40 kg payload, 8 km max range, 9 min flight): 248.1 Wh/km (6.20 Wh/km/kg_pay).
* Note on Power Density: 25.0x nominal worse Wh/km/kg_pay than a wheeled rover on a graded road and 100.0x nominal worse than a river barge, yet completely ignores mud, scree, walls, river chasms, and steep cliffs!
* Speed: 54 km/h auto-cruise (72 km/h manual burst).
* Payload: 30 kg standard (dual battery) / 40 kg short burst (single battery); includes 20 m winch lowering mode (0.8 m/s) for canopy/cliff drops.
* Build / Salvage Cost: High-end salvage ONLY (carbon props, 8x 4 kW brushless motors, DB2000 packs, dual active phased array radar). Cannot be fabricated locally.
* Maintenance / Wear per 100 km: Prop leading-edge dust/rain erosion; DB2000 battery cycle life 1,500 nominal cycles (5.7 kW fast-charge demands large solar/Kilopower bank).
* Terrain Limit: IP55 rated; wind limit 12 m/s (43 km/h) - grounded by Zone 4 updrafts and Zone 7 ash gales; max altitude with 30 kg load = 3,000 m; -20 C to +45 C operating range.
* Signature: Acoustic 85 to 92 dB extreme rotor wash (alerts predators, Vent-Stalkers, and town guards within 180+ m!); 2.4/5.8 GHz O3 RF link (<33 dBm).
* Failure / Recovery Risk: Branch/twig strike (>5 J) snaps blades cleanly (integrated parachute deploys >60 m AGL, 6 m/s descent); high thermal discharge load.
* Act Unlock: Act 2 (requires Kilopower/high-capacity battery vault to recharge 3.97 kWh packs in 37 min).
3. Thread-Transfer Fast Travel (GAP-33, Valheim Cargo-Stays-Behind Rule)
3.1 Physical Architecture and Core Rule [CORE]
* Mechanism: The player does NOT teleport physical matter or mass. Instead, the active AI execution state (thread weights, working memory snapshot, current map delta, 250 nominal MB to 1.2 GB compressed delta state) transmits over an intact relay chain from the origin chassis dock to a powered, intact spare chassis docked at a destination outpost.
* Valheim Cargo-Stays-Behind Law: Physical tools, ore, copper wire, harmonic gearboxes, UN 38.3 battery modules, and salvage remain strictly at the origin site. Thread transfer solves repetitive empty backtracking while preserving rover/barge/caravan logistics as mandatory.
3.2 Real Build Cost per Relay Station (Electric vs. Mana Modes)
* Electric-Safe Relay Node (per Lane A spec):
   * Hardware: 12 kg mast/box + 42 kg 10 m^2 ROSA solar wing (or 45 kg MMRTG for 24/7 polar/underground reliability) + 12 kWh Li-ion vault (90 kg) + directional UHF/optical antenna (28 kg) + copper ground rod.
   * Link Spec: 50 kbit/s encrypted text telemetry (1 km LOS base, 2.5 to 5 km elevated mast); 1 GB state dump over 50 kbit/s requires 44 nominal hours (impractical!) -> requires close-range optical/laser crosslink (10 Mbps LOS clear air -> 13 nominal min transfer) OR staged pre-cached base weights (only transmitting a 2 to 5 nominal MB delta state -> 5 to 13 min over 50 kbit/s electric!).
   * Mana Exposure / Bit-Flip Risk: 0.000/s (Faraday >85 dB intact).
   * Power Draw: 15 to 45 W transmit (360 to 1,080 Wh/day continuous).
* Mana-Boosted Relay Node (High-Bandwidth Shortcut):
   * Link Spec: 2 Mbps noisy throughput (100 nominal s for 25 MB delta; 16 nominal min for 250 MB full snapshot) piercing rock/canopy/fog where 2.4 GHz electric fails.
   * Mana Exposure / Quarantine Risk: Breaks Faraday >85 dB isolation. Triggers 0.002 to 0.04 bit-flips/s (per Lane C).
   * Deterministic Quarantine Rule: Upon arrival via mana relay, the receiving pod runs an automatic CRC/checksum audit. Any corrupted delta packet quarantines affected memory indices (e.g., temporarily scrambling glyph confidence tags, flagging false map beacons, or forcing a 30 min dock CRC scrub draining -12 Wh compute, locked 120 s at 360 W peak pod scrub load per CANONICAL-CONSTANTS-AND-ZONE-LOCK Section 2.3) rather than silently retconning world state.
* Failure / Recovery Risk: If a relay hop is severed mid-transfer (Copper-Mite cable chew, thunderstorm lightning strike on ungrounded mast, Harmonic Weaver spoof ping), the destination body boots from the last verified sync checkpoint while the origin body remains parked locally in sleep mode.
* Why It Complements Rather Than Replaces Haulers: Thread transfer moves attention and diagnostic presence instantaneously across outposts (e.g., flipping from Zone 0 maintenance to checking a Zone 3 pump valve), yet zero physical kilograms cross the gap. Every spare battery, copper spool, steel plate, and wrecked frame still demands rovers, trailers, barges, winches, or Act 2+ pack beasts.
* Act Unlock: Mid Act 1 (between Zone 0 Pod and salvaged Zone 2/3 outpost node once pre-cached weights are docked via physical cable first).
4. Grounded Fauna Conditioning and Pack Beasts (GAP-31)
Inspired by the grounded physical feel of BotW/TotK (approach, calm, lead), Kenshi (fragile vulnerable pack animals requiring food and protection), and RDR2 (trust buildup, spook radius, stamina, saddle maintenance) - strictly zero magic taming, zero instant berry friendship, zero runtime LLM.
4.1 Real Draft-Animal Physics and Daily Upkeep
Sustained pulling force follows FAO / CEEMAT draft animal benchmarks: 10% to 15% of body mass sustained over 4 to 6 hr working day (peak short pull up to 25% to 35% body mass for obstacles). Pulling a wheeled cart multiplies hauling capacity sharply vs. dead-lifting on a pack saddle.


* Pack / Draft Mule (Equid-equivalent, 400 nominal kg body mass):
   * Sustained Pull Force: 392 to 589 N (10% to 15% BM). On graded dirt road (C_rr = 0.04), pulls a 1,000 to 1,500 kg gross wheeled cart! Back-carry pack limit: 60 to 80 kg (15% to 20% BM).
   * Speed: 5.0 km/h (loaded walk; 3.5 km/h steep rocky trail).
   * Daily Upkeep: 16,500 nominal kcal/day (6.5 nominal kg dry hay/forage or 22 nominal kg fresh pasture) + 30 L water/day (doubles to 60 L above 30 C!).
   * Rest Cycle: Max 5 to 6 hr continuous haul; mandatory 1 hr midday shade/water break + overnight sleep.
   * Harness / Saddle Mass: 14 to 22 kg (collar/packsaddle/leather pads).
   * Acoustic / EM / Mana Signature: 40 to 50 dB quiet hoof walk (65 dB bray if spooked); ZERO EM/RF/mana signature (completely invisible to Harmonic Weavers and Arc-Horn mana agitation!).
* Draft Ox (Bovid-equivalent, 600 nominal kg body mass):
   * Sustained Pull Force: 589 to 706 N (10% to 12% BM). Reliable low-speed torque pulling 1,500 to 1,800 kg heavy timber/metal wagons on mud or soft tracks where wheels slip.
   * Speed: 3.2 km/h steady (never rushes; lower heat-stress panic).
   * Daily Upkeep: 21,000 nominal kcal/day (10 nominal kg rough fodder) + 50 L water/day (up to 90 L in heat).
   * Rest Cycle: 5 hr morning/evening split work; mandatory chewing-cud rest cycles.
   * Harness / Yoke Mass: 18 to 26 kg hardwood neck yoke.
* Draft Horse (Equid-equivalent, 750 nominal kg body mass):
   * Sustained Pull Force: 736 to 1,104 N (10% to 15% BM). High highway throughput for courier/light freight.
   * Speed: 6.0 km/h work walk (up to 12 km/h light cart trot on Zone 6 cobble).
   * Daily Upkeep: 30,000 nominal kcal/day (12 nominal kg hay + grain concentrates) + 65 L water/day (100+ L in heavy summer heat).
   * Rest Cycle: Strict fatigue monitoring (heart rate >150 bpm or rectal temp >39.5 C risks colic/lameness; 1 day rest per 4 hard haul days).
   * Harness / Collar Mass: 22 to 32 kg padded leather collar.
4.2 Realistic Classical Conditioning and Habituation Loop (Zero LLM, Non-Magic)
Deterministic ethology state machine governing any habitable-zone fauna (wild pack herbivore in Zone 2/5, or domestic draft animal in Act 2+):


* Internal Animal State Variables (per individual animal_id):
   * habituation_level (float 0.0 to 1.0): Decays slowly (-0.02/day) without calm contact; rises via repeated neutral-to-positive pairings.
   * flight_distance_m (float): Starts at 28 m (wild) or 4 m (domestic unfamiliar); shrinks linearly as habituation_level climbs toward 0.8 (allow harness touch at <1.5 m).
   * acoustic_cue_association (float 0.0 to 1.0): Pavlovian pairing linking a consistent quiet piezo clicker/chime (55 dB, 1.8 kHz) with feed dispenser drop (+0.08 per spaced daily pairing; saturated if spammed).
   * stress_arousal (float 0.0 to 1.0): Spikes immediately on sudden movement >1.5 m/s, loud tools >85 dB, flashing strobes, blood/predator scent, or hot exhaust (>40 C) within 6 m. Crossing 0.75 triggers bolt/spook!
   * trust_bond (float 0.0 to 1.0): Unlocks reliable leading, tether acceptance, and calm standing during gentle loading only after sustained low-stress cycles (typically 7 to 14 in-game days for wild-habituated herbs; 2 to 4 days to calm a rented Act 2 caravan mule).
* Dispenser and Conditioning Loop:
   1. Stage quiet stationary solar/gravity bait feeder + water trough along habitual animal trail (Zone 2/5 fringe).
   2. Emit uniform 1.8 kHz chime 3 seconds prior to each ration drop (consistent inter-stimulus interval).
   3. Park robot stationary >flight_distance_m with motors powered down (zero thermal/servo whine).
   4. Gradually reduce standoff distance by 2 m per successful feeding session (minimum 1 day spacing; crowding resets stress_arousal +0.4 and sets back habituation_level -0.15).
   5. Introduce unloaded harness strap scent/touch before ever attempting cargo weight.
4.3 Where Pack Beasts BEAT Wheeled Rovers (and Where They LOSE)
Where Pack Beasts Win:


* Soft Loam, Flooded Trails, and Root Tangles (Zone 5): Articulated biological hooves step cleanly over mud sinkholes and roots where narrow wheeled rovers sink 60 to 120 mm and stall hub motors.
* High-Mana EMI Zones (Zone 3 fringe, Zone 7 perimeter): Zero silicon, zero RAM, zero Faraday dependence. Immune to mana-induced bit-flips and invisible to Harmonic Weavers hunting >15 dBm RF signals.
* Self-Repairing Tissue vs. Non-Fabricable Bearings/Seals: Minor scrapes, chafed skin, and bruised muscles heal naturally with rest, clean water, and forage (zero Bookworm/Dr. Stone rare-earth magnets, harmonic flexsplines, or Viton O-rings consumed!).
* Zero Li-Ion Wh Draw: Saves battery packs exclusively for compute, lighting, winch bursts, and precision tools.


Where Pack Beasts Lose:


* Spook Threshold and Acoustic Fragility: Pneumatic breakers (>100 dB), UAV rotors (90 dB), or electric arcs trigger instant bolt/kick risk (150 to 400 J hoof kick can shatter Spot hip optics!).
* Predators and Scent: Vent-Stalkers actively stalk warm-blooded metabolic heat (38 C body temp) and pack-blood scent.
* Feed and Water Logistics: 30 to 65 L/day water + 6.5 to 12 kg/day fodder dominates payload mass on arid Zone 1/4 routes where forage is absent.
* Highway Speed and Slope Thermal Load: 3.2 to 6.0 km/h (vs. 9.0 km/h Warthog or 54 km/h FlyCart); extreme heat (>35 C) forces 50% rest cuts.
* Zone 0 Barrenness: Zone 0's barren landing bowl has ZERO natural forage and minimal rainwater (0.4 L/day); keeping a pack beast at Zone 0 forces hauling fodder/water uphill continuously!
4.4 Non-Mount Conditioning: Scavenger Deterrence
Applies the exact same zero-LLM classical conditioning engine to Zone 0/1/2 nuisance Copper-Mites and wild scavengers around camp cables and food caches:


* Pairing A (Aversive Cable Protection): Pair exposed decoy insulated cable with non-lethal bitter resin coating + localized 40 kHz piezo chirp burst when bitten. Tracks aversion_strength (0.0 to 1.0); reduces chew events by 70% over 3 days (cross-reference Lane C counter-adaptation: repeated spam without physical bitter taste causes desensitization!).
* Pairing B (Cache Redirection): Automated quiet feeder drops low-value scrap copper dust / organic peelings 15 m downwind of pod solar bus, redirecting foraging routes away from primary umbilical cables.
4.5 Explicit Justified Exclusions (Fauna)
* Instant Berry Taming / Immediate Mount Friendship: Excluded. Violates real ethology, habituation timing, and Kenshi/RDR2 physical groundedness.
* Telepathic / Direct Neural Animal Control: Excluded. Violates deterministic robotics realism and non-magic conditioning boundary.
* Riding Apex Combat Predators (e.g., Vent-Stalkers, Ridge Stalker) Without Multi-Week High-Risk Conditioning: Excluded. A 3,400 kg territorial apex predator or warm-blooded thermal pack hunter cannot be converted into a safe saddle mount overnight.
5. Decision Matrix, Act-Gating, Provenance, and Open Critic Risks
5.1 Option-by-Act Decision Matrix
* Early Act 1 (Zones 0 to 1, ZERO humans/sapients):
   * Primary: Prime Body on foot (40.8 Wh/km wash) + Piton/Rope anchors + Passive Trail Clearing (State 1) + Towed Cargo Sled (light) + Scavenger deterrence.
   * Secondary: Salvaged Husky-class rover (25.8 Wh/km graded, 30.3 Wh/km wash).
   * Blocked: Hired carts, guild mounts, caravan routes, domestic mules/oxen (strictly Act 2+!).
* Late Act 1 (Zones 2 to 4, ZERO humans/sapients):
   * Primary: Restored Heavy Quadruped B2 (88.7 Wh/km) OR Tracked Hauler (120.1 Wh/km scree) + Geared Electric Winch / Ziplines (-45% cliff Wh) + RASSOR Road Grading (State 2, C_rr -> 0.04) + Tethered ROV (flooded Zone 3 cellars) + Electric Thread-Transfer Relay Network (pre-cached weights).
   * Optional: Early wild-fauna habituation research at Zone 2 fringe (bait dispenser + chime logging ONLY; slow multi-week payoff, zero instant saddle).
* Act 2 (Zones 5 to 6, First Contact UNLOCKED):
   * Primary: Warthog-class heavy rover (83.8 Wh/km, 0.31 Wh/km/kg_pay) + Wheeled Trailer train (0.29 Wh/km/kg_pay) + River Cargo Barge (0.064 Wh/km/kg_pay between Zone 5 and 6) + Hired Pack Mules/Ox-Carts & Guild Caravans (paid currency/barter via Zone 6 merchants!).
   * Support: DJI FlyCart 30 UAV (urgent cliff/canopy priority payloads, 248.1 Wh/km) + Mana-Relay Fast Travel (quarantine risk accepted for urgent cross-map checks).
* Act 3 (Zone 7 Caldera):
   * Primary: Dual-pack B2/Warthog + Pre-staged Electric Relay Chain + Faraday Crawl (zero RF). Draft animals are severely penalized by Zone 7 ash gales, sulfur toxicity, and lack of forage/water (only viable up to Zone 6/7 border staging depot!).
5.2 Core vs. Optional Feature Tags
* [CORE]: Bipedal/auxiliary-quadruped energy curves, Piton/Winch/Ziplines, Road Grading States 0 to 2, Husky/Warthog rovers, Towed Cargo Sled/Trailer, Electric vs. Mana Thread-Transfer (Valheim rule), Act 2+ Draft Animal Pull/Upkeep & Habituation Loop, Justified Exclusions.
* [OPT]: Tracked Hauler conversion, River Barge/Skiff & Tethered ROV, FlyCart 30 heavy UAV, State 3 Paved Road, Non-mount Scavenger Redirection feeders.
* [DEFER]: Seasonal ice-road sled dynamic friction curves beyond basic winter snow C_rr = 0.030 swap.
5.3 Seed-Provenance Matrix (Lane D)
* Locomotion Wh/km equation, temperature derating, C_rr biome values: LANE-C (retired-drive-doc).
* Chassis dry mass, 1.0 g gravity thermal/bearing penalties, Faraday >85 dB, 110 W MMRTG: LANE-A (retired-drive-doc).
* RASSOR dozer, multi-ton Kilopower hauling bottleneck (RISK-M5), TransHab/Sabatier cargo: LANE-M (retired-drive-doc).
* Road grading (GAP-04), Watercraft (GAP-28), Winches/Ziplines (GAP-29), Cargo Sleds (GAP-30), Pack Animals (GAP-31), Valheim Thread Transfer (GAP-33): SEED-GAP-AUDIT-1 (retired-drive-doc).
* Husky A200 / Warthog UGV specs: Clearpath Robotics datasheets (50/75 kg Husky, 280/272 kg Warthog).
* Heavy-lift cargo UAV specs: DJI FlyCart 30 official specs (42.5 kg dry, 2x 1,984.4 Wh DB2000, 30 kg / 16 km dual, 40 kg / 8 km single, 12 m/s wind limit, IP55).
* Draft animal pull & upkeep physics: FAO / CEEMAT animal traction references (10% to 15% BM sustained pull, 3.2 to 6.0 km/h) & NRC 2007 equine water/calorie guidelines.
* Rolling resistance C_rr values: Engineering ToolBox / x-engineer.org / Caterpillar Rolling Resistance Factors.
* Grounded feel references: BotW/TotK (approach/calm/infrastructure), Kenshi (fragile pack logistics), RDR2 (habituation/spook/upkeep), Valheim (cargo-stays-behind fast travel).
5.4 Open Critic Risks for Devil's Advocate Review
1. RISK-D0 (Canonical Constant Conflict, RESOLVED in v2): Locked g = 9.81 m/s^2 and rho_0 = 1.225 kg/m^3 across all lanes per CANONICAL-CONSTANTS-AND-ZONE-LOCK Section 2.1.
2. RISK-D1 (Fauna Trivializing Zone 0 Scarcity or Rover Engineering, P0 watch): If players can cheaply feed wild pack animals near Zone 0 or never hit spook penalties around pneumatic breakers/predators, wheeled rovers lose their engineering payoff. Mitigation invariant: Zone 0 has zero natural forage/sufficient water (0.4 L/day rain), wild habituation requires 7 to 14 spaced days, and hired mules/carts unlock strictly in Act 2+.
3. RISK-D2 (River Barge Op-ness, P1 watch): At 0.064 Wh/km/kg_pay, barges dominate bulk haulage by 5x over rovers. Ensure river topology deliberately forces portage/road transfers between Zone 3/4/7 inland sites and Zone 5/6 waterways.
4. RISK-D3 (Thread-Transfer Bandwidth Math, P1 watch): Confirm pre-cached base-weight rule (transmitting 2 to 5 MB delta over 50 kbit/s electric = 5 to 13 min) rather than accidentally claiming 1 GB dumps finish instantly over narrow UHF.
5. RISK-D4 (Act 1 Boundary Purity Audit, P0 watch): Verify zero NPC teamsters, hired carts, town stables, or guild caravan hooks accidentally leak into Zone 0 to Zone 4 Act 1 loot/event tables.
6. RISK-D5 (FlyCart 30 Recharge Bottleneck, P2 watch): Dual DB2000 packs hold 3.97 kWh (1.5 nominal days of Zone 0 pure 110 W MMRTG output). Confirm players cannot soft-lock UAV utility by expecting fast recharges before unlocking Kilopower or multiple ROSA solar wings.
6. Finite Gravity-Lock Canal Crossings, Draft-Limit Shedding, and Partial-Recycle Basins (v3, DT-DISC-K01)
Pre-code engineering specification only (zero runtime LLM). Grounded in Audit 11 Cards K1, K2, and K3 (secondary maritime/engineering commentary verified via SOURCE-VERIFY-AUDIT-11-2026-12-25.md, C1, C2, C3). Applies strictly to Zone 5 and Zone 6 barge/canal causeways ([ACT 2+ ONLY] for faction-operated slots and tolls).
6.1 Finite Working-Fluid Lock Budget & Closed Watershed Flow
* Closed Watershed Pool (W_headwater, unit m^3): Upstream impoundment reservoir feeds gravity-only lock chambers (zero mechanical lift pumps).
   * Sources: Seasonal rainfall / snowmelt inflow (I_wet = 180 m^3/hr temperate wet season; I_dry = 45 m^3/hr dry season / drought [Owner Determination]).
   * Sinks: Gravity lockage discharge (Q_lock = 90 m^3 per single standard chamber cycle at 12 m x 3 m x 2.5 m lift geometry) plus downstream town drinking-water reserve (D_civic = 20 m^3/hr, hard floor protecting settlement potability).
   * Net Drought Deficit Check (Python-Verified): Running 1 standard lockage per hour during dry season draws 90 + 20 = 110 m^3/hr against 45 m^3/hr inflow = -65 m^3/hr net drawdown. Uncapped lock spam drains the impoundment, forcing deterministic conservation rules below.
6.2 Dynamic Draft-Limit Shedding, Tandem Lockages & Scarce Slot Queues
* Draft-Limit Payload Shedding: When W_headwater drops below 40% fill, safe lock depth steps down from 0.60 m (wet baseline) to 0.45 m (caution) and 0.35 m (severe drought). Standard 700 kg river cargo barge payload must shed proportionally (700 kg -> 525 kg -> 400 kg [Owner Determination]), forcing overland rover portage or split trips.
* Tandem Lockage Consolidation: Bundling 2 smaller skiffs (<= 4.0 m each) into a single Q_lock cycle cuts water consumption per hull by 50% (45 m^3 effective per craft) at the cost of +10 min mooring/fendering delay.
* Auctioned / Reserved Transit Slots: In Act 2+, guild authorities ration scarce dry-season cycles (<= 4 daily transits below 40% fill); unreserved barges wait at anchor until a reserved slot or tandem pairing opens.
6.3 Partial-Recycle Side Basins (Permanent Capital Upgrade)
* Adding 3 tiered gravity side basins per lock chamber (matching Audit 11 C2 counter-reading precision: basins are per chamber, not per entire complex) recycles 60% of chamber lift volume (Q_lock_net = 90 * 0.40 = 36 m^3 net drawdown per cycle).
* Net Dry-Season Flow Check (Python-Verified): With 3 side basins installed, 1 lockage per hour draws 36 + 20 = 56 m^3/hr against 45 m^3/hr inflow (-11 m^3/hr deficit, cutting drawdown rate by 83.1% compared to unbasined -65 m^3/hr!).
* Capital Cost & Counter-Tradeoff: Requires State 3 masonry/concrete embankment excavation (2,400 kg dressed stone/brick, 18 hr labor, 12 kWh pump/winch site work) plus +12 min slower cycle fill/drain time per transit. (Note from Audit 11 C2: if chamber dimensions expand significantly relative to legacy locks, absolute watershed savings compress compared to raw 60% chamber reuse.)


Revision Note (v3, 2026-12-25, :20 Fixer Tick): Patched DT-GRAD-D01 (locked 8.0 kg continuous / 14.0 kg burst Prime Body payload cap, scrubbed L59 to L64 duplicate Wh/km suffix artifacts, updated L27 heading) and added Section 6 (DT-DISC-K01: finite gravity-lock budgets, draft-limit shedding, tandem lockages, and partial-recycle side basins). Both rows marked strictly implemented-unverified pending independent :50 verification.
7. Mechanical Wear-Out FMEA Table & Asymmetric Directional Route Multipliers (v4, DT-REQ-03, DT-DISC-M01)
7.1 Mechanical Wear-Out FMEA Table at Locked g_local = 9.81 m/s^2 (DT-REQ-03)
All rolling-element bearings experience the exact locked Earth-gravity fatigue acceleration relative to Mars (g_local / g_mars = 2.637x, ball bearing L10 wear 18.34x, roller bearing L10 wear 25.34x). Burst-overload hauling accelerates ball-bearing L10 fatigue further by (m_burst / m_safe)^3: Prime Body shielded 1.45x (51.86 vs 45.86 kg), Husky A200-class 1.73x (150.0 vs 125.0 kg), Warthog-class 1.28x (600.0 vs 552.0 kg).


Subsystem / Wear Part
	Dominant Failure Mode
	Wear Rate Basis (at 9.81 m/s^2)
	Threshold Warning / Hard Failure
	Supply Line & Repair Path (Lanes A / H / M)
	Prime Body leg pads / Rover tread
	Abrasion, delamination, cleat shear
	Per 100 km basalt/scree (1.6x faster on Zone 4 volcanic scree)
	70% wear: -10% traction mu; 100%: slip/immobilize
	R-01 fairing patch / R-06 rubber sleeve (Lane H); Zone 1/3 spares (Lane M)
	Winch cable (6 mm UHMWPE / wire rope)
	Strand fraying, core crushing at sharp basalt edges
	Per 200 rated pulls (1.45x derate above 8.0 kg / 267 N anchor load)
	150 pulls: visual burr flag; 200+: snap risk on burst tow
	Zone 0 baseline winch kit (Lane A/M); splice kit (MAT-04 + resin, Lane H)
	Gearbox / harmonic-drive ball bearings
	Spalling, raceway pitting (18.34x vs Mars)
	Per 100 km laden (1.45x Prime / 1.73x Husky / 1.28x Warthog under burst)
	80% L10: +6 dB acoustic whine + +12% drag; 100%: seize
	Guaranteed Zone 1 Capsule 01 cache (Lane M); SAL-02 non-fabricable (Lane H); R-07/R-08 grease slows slope wear
	Suspension bushings & seal boots
	Elastomer cracking, grit ingress (IP54 to IP65 breach)
	Per 100 km or 10 wet/sulfur crossings (+2.0x acid Zone 4)
	75% wear: +1.0 mm play / grit warning; 100%: housing bind
	R-10 IP-Patch Sealant (Lane H, temporary); SAL-05 Viton seals (Lane M)
	

Coupled Failure Rule: Ignored bearing whine (+6 dB) raises both acoustic detection distance (Lane J) and rolling power draw (+12% Wh/km), forcing an explicit tradeoff between pushing a laden convoy to finish a haul versus stopping to swap a guaranteed Capsule 01 cache part or apply R-07 grease.
7.2 Asymmetric Outbound-vs-Return Route Duration & Energy Multipliers (DT-DISC-M01)
Inspired by the South Pole Overland Traverse (SPoT, 2.5:1 laden-climb outbound vs. empty-return duration asymmetry recorded in SEED-GAP-AUDIT-13-STRUCTURAL-EXTRACTION.md), route planners MUST NEVER assume symmetric outbound and return time or energy budgets. Legged non-regenerative locomotion applies the locked CANONICAL-CONSTANTS-AND-ZONE-LOCK Section 2.4 eccentric braking rule (C_rr = 0.14, C_rr_brake = 0.08, eta_drive = 0.52, P_avionics = 22 W, g = 9.81 m/s^2).


Slope Regime (Prime Body shielded 37.86 kg, +8.0 kg laden outbound)
	Outbound Laden (45.86 kg)
	Return Empty (37.86 kg)
	Energy Asymmetry (Out / Ret)
	Duration Asymmetry (Out / Ret)
	Moderate climb (+8 deg out at 0.85 m/s vs -8 deg ret at 1.10 m/s)
	74.28 Wh/km
	35.23 Wh/km
	2.11:1
	1.29:1
	Steep climb (+12 deg out at 0.70 m/s vs -12 deg ret at 1.05 m/s)
	92.34 Wh/km
	42.32 Wh/km
	2.18:1
	1.50:1
	

Planner Rule: Surface route UI and autonomous caravan scheduling cards must compute outbound and return legs independently using directional (m_total, theta_deg, v_ground). Any fuel or battery estimate quoting 2 * flat_cost is invalid and flagged by the route validator.
8. Settlement Firebreak-Corridor Zoning & Differential Material-Risk Rates (DT-DISC-L01, P2)
Revision v5 (:25 Cluster C1 Fixer Tick, 2026-12-25): Added Section 5 closing DT-DISC-L01 (settlement firebreak-corridor zoning and differential material-risk protection rates; implemented-unverified pending independent :45 / :50 verification). Strictly Act 2+ for active enforcement (Act 1 shows only abandoned burnt-out timber scars vs. intact stone alleys). Zero banned separators, zero runtime LLM.


Grounded in urban fire-rebuilding zoning invariants (Lane D civil infrastructure scope), settled Act 2+ towns (REGION_FRONTIER_HAMLETS, REGION_GUILD_CITY, REGION_ACADEMY_ENCLAVE) enforce deterministic corridor geometry and differential assessment rates tied directly to structural flammability and vehicle clearance.
8.1 Firebreak-Corridor Zoning Table [CORE]
Zone Class
	Corridor Width Floor
	Overhang / Material Rule
	Vehicle / Wagon Clearance
	Violation Consequence
	Primary Firebreak Arterial
	>= 6.0 m clear
	Zero timber jetties, cloth awnings, or combustible eaves
	Permits 2-lane handcart / draft-wagon bypass without snag
	Mandatory teardown order or 2.0x levy surcharge
	Secondary Service Alley
	>= 3.0 m clear
	Non-combustible stone/slate party walls between blocks
	Single-file wheeled/legged rescue access
	Blocked permit renewal until cleared
	High-Risk Workshop Block
	>= 4.5 m setback
	Forge/furnace roofs require tile, slate, or sheet metal
	Direct water-cart / bucket-line staging bay
	Fire-spread multiplier drops from 1.8x to 0.5x
	8.2 Differential Material-Risk Protection Rate Table [CORE]
Structure Material Class
	Base Fire-Spread Factor
	Annual / Seasonal Protection Rate
	Refund / Salvage Coupling
	Brick / Carved Basalt / Slate
	0.35x
	1.0x baseline assessment (10 scrip/plot/season)
	Lowest upkeep; highest upfront haul mass (coupled to Lane D wagon/draft pricing)
	Mixed Timber-and-Masonry
	0.85x
	1.4x baseline (14 scrip/plot/season)
	Moderate haul cost; standard guild-district default
	Untreated Timber / Thatch
	1.80x
	2.0x baseline (20 scrip/plot/season)
	Doubles protection/insurance cost; banned inside Primary Firebreak Arterials
	

* Act-Gating Invariant: In Act 1 (act_2_boundary_crossed == false), no living guilds or levies exist; Zone 2's abandoned fungal hamlet presents only passive forensic evidence (collapsed timber overhangs that burned vs. surviving basalt party walls).
* Coupled Mobility Tradeoff: Enforcing stone/slate construction raises bulk freight demand (kg/plot), directly coupling civil zoning back to Lane D cart, draft-animal, and road-grade energy budgets rather than acting as an isolated cosmetic rule.
9. Transit Conduit Backpressure & Shelter-Phase Mobility Shift Table (DT-GF-02, P1, Cluster C1 / Lane D Slice, v7)
Revision Note (v7, 2026-12-25, :25 Cluster C1 Fixer Tick): Added Section 9 addressing DT-GF-02 (P1, Lane D slice), coupled directly to LANE-C v6 Section 7. Strictly pre-code engineering spec, zero runtime LLM, zero visuals/audio (G-SCOPE-01).
9.1 Cargo Zipline, Winch & Tow-Sled Conduit Integration
* Node-Buffer Coupling: Cargo ziplines, powered rail/sled ferries, and gravity-lock canal queues (Section 6) register as directed conduit edges under the LANE-C v6 Section 7.1 DAG contract (max_rate, buffer_cap, backpressure_state).
* Backpressure Rule: When a landing pad, dock hopper, or canal lock holding basin reaches buffer_cap, incoming sleds/crates hold at the upstream release brake (BLOCKED) rather than spilling cargo off-map or silently deleting weight.
* No Free Throughput: Multi-leg transfer merges obey fixed priority (1 = life-support/medical, 2 = critical power cells, 3 = bulk salvage) capped by the bottleneck winch/vehicle payload limit.
9.2 Mobility & Pack-Beast Coupling to Global Shelter-Seal Clock
Synchronized verbatim to LANE-C v6 Section 7.2 shelter_cycle_tick:


Cycle Phase
	Wheeled / Legged Rover Rule
	Pack Beast / Fauna Conditioning Effect
	Transit Lock / Winch Rule
	OPEN_EXPLORE
	Nominal speed and energy multipliers (Section 7.2)
	Normal habituation decay and lead obedience
	All canal locks, ziplines, and exterior docks open
	WARNING_DUSK
	Route ETA advisory flags if remaining travel exceeds warning window
	Draft beasts show +15% balking risk away from sheltered stalls
	Last-launch cutoff blocks new long-haul departures exceeding WARNING_DUSK
	SEAL_STORM
	Exterior unshielded chassis suffer 2.0x abrasive/seal wear; UAVs grounded
	Beasts require covered stall/berm; exposed stress spikes halt obedience
	Outer airlocks and automated cargo ziplines locked down (BLOCKED)
	POST_STORM_VENT
	Fouling reset/purge priority; high traction slip (-0.08 mu)
	Scavengers active along causeways; heightened guard-beast alert
	Gradual lock release in priority order after 15 min pressure equalization
	

10. Dynamic Biome-Storm Mobility Multipliers & Apex-Predator Traversal Rules (v8, DT-WORLD-SIM-03, P1, Cluster C1 / Lane D Slice)
Revision Note (v8, 2026-12-25, :25 Cluster C1 Fixer Tick): Synced verbatim to LANE-C v7 Section 8.2. Strictly pre-code deterministic specification, zero runtime LLM, zero visuals/audio (G-SCOPE-01).
10.1 Outer-Perimeter Biome-Storm Band Mobility Multipliers
Route planners evaluate live storm state on macro_world_tick rather than treating outer passes as static walls:
* CLEAR: energy/cost multiplier 1.00x, solar recharge 1.00x, UAV/rover open, nominal speed.
* BUILDING: cost_mult 1.25x, solar_mult 0.65x, UAV restricted above 10 m/s gusts, warning ETA flag active.
* SEVERE: cost_mult 1.85x, solar_mult 0.25x, IP54 rigs and UAVs grounded (pass_open = false); IP67/Ex-proof rigs permitted at 0.55x crawl speed with 2.0x seal/abrasive wear.
* SHIFTING: cost_mult 1.40x, solar_mult 0.45x; rotates blocked corridor index dynamically so alternate flank ridges reopen.
* DISSIPATING: cost_mult 1.10x, solar_mult 0.75x, wet/loose traction slip (-0.06 mu until surface dries).
10.2 Dynamic Apex-Boundary Traversal Interfaces
* Subterranean Burrower (MOB-BURROW-01): Heavy wheeled/tracked rovers (> 60 dB ground coupling) trigger detection out to 90 m. Switching Prime Body to low-vibration stealth crawl (0.35 m/s, <= 12 m trigger radius) or traversing after off-screen DISPLACED/DEFEATED state opens the corridor without permanent lock.
* Sky-Hidden Glider (MOB-GLIDER-01): Exposed ridge routes are actively hunted in CLEAR/BUILDING visibility (140 m detection). Entering SEVERE gusts (>= 18 m/s) grounds the glider (detection drops to 18 m), creating a deterministic high-risk, IP67-gated storm crossing window synced to LANE-C v7 Sec 8.2.
11. Snapshot 48 Additions (Cluster C1 Slice, implemented-unverified)
11.1 Mobility and Corridor Maintenance Coupling (DT-SRX20-02, Cluster C1 Slice)
* Syncs directly to LANE-C v9 Section 10.1 corridor_debris_tier (CLEAR 0% to 34%, ELEVATED 35% to 74%, CRITICAL_LOCK >= 75%) evaluated on macro_world_tick (6.0 hr = 2,160,000 base ticks).
* CLEAR: baseline transit speed (1.00x), baseline wheel/skid wear (1.00x).
* ELEVATED: elevated rolling drag and abrasive wear penalties applied deterministically per traversed corridor segment until cleared by a FUNDED maintenance unit.
* CRITICAL_LOCK (>= 75% obstruction): hard transit block for wheeled/sledded rigs until manual clearance or corridor bypass; prevents soft-locking by retaining foot/unencumbered retreat capability at degraded pace.
* Maintenance funding clock coupling: When maint_unit_status transitions to DEFUNDED_SHUTDOWN (evaluated every 4 macro_world_ticks = 24.0 hr = 8,640,000 base ticks), autonomous debris clearing halts.
* Status: implemented-unverified (Cluster C1 slice queued for :45 Systems Verifier).
11.2 Opposing-Drift Return Budget and Retractable Mast Stow (DT-SRX21-01, Cluster C1 Slice)
* Shielded opposing-drift return distance budget: 1.90 km = 58.77 Wh (derived from [[ref:assets/constants.json#power_thermal_spec.transport_wh_per_km_shielded]] 30.93 Wh/km baseline shielded draw; historical_pre_s62: 33.33 Wh/km).
* Abort threshold formula: E_abort_drift = max(70.00, d_gross_return * Wh/km * 1.15), ensuring at least a 1.15x safety margin above gross return energy (70.00 Wh floor corresponds to 60.87 Wh gross * 1.15; historical_pre_s62: 74.49 Wh).
* Retractable mast stow actuation: 0.25 Wh discrete energy cost per stow/deploy cycle when transitioning into storm-shielded geometry (paired with LANE-C v9 Section 10.2 pressure-adaptive shelter geometry: 1.00x / 12.0 kPa flat-wall vs. 1.85x / 22.2 kPa sloped/rounded, cold-sill condensation lock 0.65x loss, and 0.6 m sill ruled non-blocking per G-OWNER-FILTER-01).
* Status: implemented-unverified (Cluster C1 slice queued for :45 Systems Verifier).
12. Zone 0 Rim Signifiers and Act 2+ Civic Reconstruction Levy Queue (v10, :25 Cluster C1)
12.1 Zone 0 Physical Rim Signifiers and Wrong-Way Traction Progression (DT-SIM-06, Cluster C1 Lane D Slice)
* Typed Schema Anchor (G-SCHEMA-SSOT-01): schemas/zone0_rim_bounds.schema.json
* Geometry: Zone 0 safe basin centered at Dock Pod (0, 0) with playable radius R_rim = 45.0 m. Wrong-way heading is defined as moving radially outward away from Zone 1 basalt trail azimuth (delta_heading > 110 deg for >= 4.0 s / 400 ticks while r >= 32.0 m).
* Three-Band Deterministic Terrain Progression (zero floating HUD arrows, strictly diegetic traction and telemetry state):
   * SAFE_INTERIOR (r in [0.0, 32.0) m): C_rr = 0.14, v = 1.10 m/s nominal, shielded flat basalt cost [[ref:assets/constants.json#power_thermal_spec.transport_wh_per_km_shielded]] 30.93 Wh/km (unshielded 27.95 Wh/km; historical_pre_s62: 33.33 Wh/km).
   * RIM_WARNING_TALUS (r in [32.0, 40.0) m): slope 14 deg, C_rr = 0.22, traction slip factor 0.85x, instantaneous energy 43.7 Wh/km nominal shielded (+31% vs flat baseline). Emits rim_band = WARNING telemetry state.
   * RIM_HARD_SCRIM (r in [40.0, 45.0] m): slope 24 deg, C_rr = 0.34, v clamped to 0.55 m/s, radial inward slide-back torque nudges chassis back toward r < 40.0 m. Hard boundary prevents exiting playable Zone 0 geometry without an Act 2+ anchored winch or climb kit.
* Coupled Telemetry: Walking wrong-way on RIM_WARNING_TALUS raises loose-scree skid acoustic state per Lane J v9 Sec 10.1 without triggering premature hostile spawns (Zone 0 threat_level = 0).
12.2 Act 2+ Civic Reconstruction Levy and Dispute-Court Queue (DT-DISC-L02, Cluster C1 Lane D Primary Slice)
* Typed Schema Anchor (G-SCHEMA-SSOT-01): schemas/civic_reconstruction_levy.schema.json
* Act Gate: Strictly Act 2+ only. Invoking levy or dispute-court actions in Act 1 returns ERR_ACT1_CIVIC_LEVY_FORBIDDEN (Act 1 zero-sapient invariant preserved).
* Tag: [Owner Determination] on exact levy rates (4.0% / 6.0% / 12.0%), queue capacity (20), and court throughput (3 cases per session).
* Deterministic Levy Milestone Escalation (1:3 Ratio Analog, 30-day audit cycle checked at Day 15 and Day 30):
   * receipt_ratio = cumulative_receipts / milestone_forecast.
   * receipt_ratio >= 0.80: NORMAL (rate_mult = 1.00x, effective rate 4.0% of assessed parcel output).
   * 0.50 <= receipt_ratio < 0.80: WATCH_SURCHARGE (rate_mult = 1.50x, effective rate 6.0%).
   * receipt_ratio < 0.50: ESCALATED_LEVY (1:3 escalation analog, rate_mult = 3.00x, effective rate 12.0%, hard capped at max_levy_rate = 12.0% to prevent insolvency spiral softlock).
* Worked Check (1,000 credit milestone forecast): 850 collected (0.85) stays NORMAL (4.0%); 650 collected (0.65) triggers WATCH_SURCHARGE (6.0%); 400 collected (0.40) triggers ESCALATED_LEVY (12.0% cap).
* Recovery Hysteresis: Returns from WATCH_SURCHARGE or ESCALATED_LEVY to NORMAL only after 2 consecutive cycles with receipt_ratio >= 0.85.
* Arrears Cap Valve: Cumulative unpaid arrears cap at 2.0x annual base levy (24.0% equivalent). Beyond the cap, the parcel transitions to STALLED_PARCEL_CONTESTED and enters dispute_court_queue rather than deleting settlement structures.
* Scheduled Dispute-Court Queue (dispute_court_queue):
   * Runs deterministically once every 7 days (10,080 min / 60,480,000 ticks at sim_clock_ticks = 10 ms) in Act 2+ Settlement Hub.
   * Capacity Q_cap = 20 parcels (FIFO oldest-first, tie-break by ascending parcel_id); resolves 3 cases per session.
   * Outcomes (parcel_rebuild_flag): OWNER_CONFIRMED (rebuilds resume within 14 days), LIEN_DEFERRED (levy paused 1 cycle pending repair proof), CONSERVATOR_REALLOC (transfers rebuild license to guild consortium after 2 consecutive ignored summons). Zero permanent orphan lockouts.
* Status Note: DT-SIM-06 and DT-DISC-L02 Cluster C1 Lane D slices implemented-unverified (pending independent :45 verification).
13. Non-Sentient EM-Defense Hazard Mobility and Inert-Spoof Scouting (v11, DT-SRX24-02 Cluster C1 Slice)
This section adds the Cluster C1 mobility slice for DT-SRX24-02 (Cards X4, X5, X6 from SEED-GAP-AUDIT-24-STRUCTURAL-EXTRACTION.md). This secondary slice complements the Cluster D narrative slice already logged on LANE-K v13 Sec 18.2 (Snapshot 67) and does not double-count the register row. The literary motif (The Invincible, 1964) is tagged strictly inspiration-tier pending :40 primary verification; zero factual or numeric claims are attributed to secondary summaries. Pre-code specification only; zero runtime LLM, zero visuals/audio (G-SCOPE-01), Act 1 zero-sapient.
13.1 Hazard Pocket Definition (DEAD_ZONE_SWARM_FIELD)
A DEAD_ZONE_SWARM_FIELD is a non-sentient, deterministic, reactive electromagnetic-defense hazard pocket present in Act 1 terrain. It possesses zero sapience, zero dialogue, zero negotiation state, and zero runtime LLM hooks. Entry triggers only on active measurable power or RF emission thresholds:
Mobility Profile
	Active Propulsion / Bus Draw
	RF TX Power
	Field Trigger Outcome
	Heavy powered vehicle (rover / hauler)
	> 35.0 W draw
	> +15 dBm TX
	Triggers SWARM_DEFENSE_AGGRO
	Standard powered rig (unthrottled)
	> 35.0 W draw
	<= +15 dBm TX
	Triggers SWARM_DEFENSE_AGGRO
	Solo foot scout (active comms)
	<= 35.0 W draw
	> +15 dBm TX
	Triggers SWARM_DEFENSE_AGGRO
	Solo foot scout (INERT_SPOOF_ACTIVE)
	0.0 W propulsion, <= 12.5 W standby (P_avionics incl. WD_RAIL_BODY_MCU <= 1.5 W)
	0 dBm RF (TX muted)
	Remains non-triggered; valid traversal
	13.2 Inert-Spoof Posture and Non-Escalation Retreat Contract
* Inert-Spoof Entry: When approaching a mapped or sensed DEAD_ZONE_SWARM_FIELD, the player may engage INERT_SPOOF_ACTIVE (0.0 W propulsion draw, <= 12.5 W standby floor (P_avionics incl. WD_RAIL_BODY_MCU <= 1.5 W, distinct from WD_RAIL_POD_BARE_SLEEP <= 18.0 W), 0 dBm RF TX). Powered vehicles exceeding 35.0 W cannot enter INERT_SPOOF_ACTIVE while rolling and emit ERR_SPOOF_DRAW_EXCEEDED.
* Safe Boundary Retreat (QUARANTINE_MARKED): Exiting the perimeter without firing, pulsing, or exceeding signature thresholds transitions the sector state to QUARANTINE_MARKED (synced to LANE-K v13 Sec 18.2 quarantine_exit_state), awarding full valid non-escalation completion without combat penalty.
* No Brute-Force Guarantee: Heavy vehicle escalation does not unlock additional Act 1 rewards; it degrades mobility components deterministically and forces retreat or field repair.
13.3 Analytical Check
* Propulsion cutoff in INERT_SPOOF_ACTIVE: 0.0 W (strictly below 35.0 W trigger floor).
* Standby draw ceiling in INERT_SPOOF_ACTIVE: <= 12.5 W (P_avionics incl. WD_RAIL_BODY_MCU <= 1.5 W) (at least 22.5 W headroom below the 35.0 W active draw trigger).
* RF emission ceiling in INERT_SPOOF_ACTIVE: 0 dBm (15 dB margin below the +15 dBm RF trigger threshold).
* Act 1 zero-sapient, zero runtime LLM, zero visuals/audio (G-SCOPE-01) verified.
14. Precursor Fleet Mobility Integration and Active Subunit Caps (DT-COMP-FLEET-01, v12)
Status: implemented-unverified (Snapshot 91, Cluster C1 slice). Synced to LANE-A v16 Section 15.2 and LANE-M v17 Section 17.2. Zero runtime LLM; pre-code specification only; Act 1 solo-assistant non-sapient boundary preserved (act_2_boundary_crossed == false).
14.1 Exact 13-Chassis Integer Fleet Manifest
The precursor fleet consists strictly of 13 integer chassis total: 1 active Prime Body plus 12 non-Prime hulls (2 + 2 + 2 + 2 + 3 + 1 + 1 = 13). No partial, virtual, or sapient crew hulls are permitted in Act 1.
Chassis Category
	Count
	Role in Lane D Mobility & Transport
	Prime Body (bipedal humanoid, ADR-002; auxiliary quadruped bots/drones are separate)
	2
	Scout/primary chassis; 8.0 kg continuous safe payload, 14.0 kg burst overload cap (90 s throttle); dry basalt static anchor 267.41 N (mu = 0.72), wet Zone 3 slab 107.7 N (mu = 0.29)
	B2 (heavy quadruped)
	2
	Medium mule/haul chassis; 40 kg payload class for rugged ruin transit
	Rover (wheeled platform: Husky / Warthog class)
	2
	Corridor/overland convoy haul; 75/20 kg Husky class or 272 kg Warthog class
	Arm (manipulator unit)
	2
	Fixed/mounted gantry or dock transfer unit; zero independent overland travel
	UAV (aerial scout)
	3
	Short-range telemetry and relay extension; zero heavy cargo haul
	Crawler (tracked chassis)
	1
	High-traction unstable-substrate recovery and heavy rigging
	Ex-Proof (explosion-proof platform)
	1
	Hazardous atmosphere, volatile chemical, and sealed-vault entry
	Total Precursor Fleet
	13
	1 active Prime Body + 12 non-Prime hulls (2+2+2+2+3+1+1 = 13)
	14.2 Progressive Active Subunit Caps (max_active_subunits)
Concurrent active hulls moving or operating outside dormant berth storage are strictly capped by progression tier:
Progression Tier
	max_active_subunits
	Operational Scope
	Tier 0
	1
	Prime Body solo operation only (initial Act 1 baseline)
	Tier 1
	2
	Prime Body plus 1 companion/relay hull
	Tier 2
	4
	Small multi-hull survey or mule convoy
	Tier 3
	6
	Full permitted active field column (remaining 7 hulls stay docked or dormant)
	14.3 Convoy, Thread-Transfer, and Relay Constraints
* Thread-transfer cargo law (Valheim cargo-stays-behind invariant): bulk cargo carried by Spot, B2, Rover, Crawler, or Ex-Proof hulls cannot bypass transit legs via remote thread transfer; non-portable cargo remains physically staged at the origin node until hauled along valid mobility corridors.
* Slot-gated RF relays: active multi-hull telemetry links operate at 50 kbit/s on standard electric RF relays versus 2 Mbps on mana-coupled relays, with mandatory quarantine isolation on mana relay channels to prevent cross-domain contamination.
* Act 1 solo-assistant boundary: act_2_boundary_crossed == false. Zero sapient crew, zero tavern or guild teamsters, zero hired pack-train NPCs, and zero runtime LLM autonomy are active across the entire 13-chassis manifest.
* Non-portable loadout cross-check: any emplacement exceeding the Prime Body 14.0 kg burst cap (such as the 16.6 to 17.5 kg Jarvis USSS-21 baseline) must be transported via B2 (40 kg), Rover (75/20 kg or 272 kg), or Crawler sled and deployed strictly as a stationary mount.
15. Non-Story Cycle Mobility Couplings & Companion Command FSM (Snapshot 97, Cluster C1)
15.1 DT-WLD-CYCLE-01: Mobility, Hydrology & Supply-Line Couplings (P2, depth=3, Lanes C/E/F/G)
Grounded in RESEARCH-SILENT-WORLDBUILDING-NONSTORY-D3-2026-12-26.md and paired with LANE-C-WORLD-MOBS-ECONOMY-SPECS.md Section 15.2.
* Macro-Tick Mobility Consumption: Reads nonstory_world_cycle_v1 at macro_world_tick (6.0 hr = 2,160,000 base ticks at 10 ms/tick) with mid-phase start (phase_elapsed_macro_ticks > 0):
   * SEASON_HYDROLOGY: Scales shallow-ford water depth, mud rolling resistance, and vehicle bridge passability without spawning quest gates.
   * SUPPLY_LINE_WEAR and INFRA_MAINTENANCE: Links road/ramp traction and charging-spur availability directly to maint_unit_status (FUNDED, AUDIT_PROBATION, DEFUNDED_SHUTDOWN, refreshed every 4 macro ticks = 24.0 hr). Under DEFUNDED_SHUTDOWN, traction and spur repair halt while offline attrition stays clamped to <= 5.0% per 30 days.
   * FAUNA_MIGRATION: Rotates herd/scavenger corridor occupancy across eco_recovery_binding (B_min = 0.15 * K to 0.65 * K over 90 days, +0.56%/day) independent of player proximity.
   * MANA_FLUX_WEATHER: Applies atmospheric flux drag/drift caps bounded by stacking_ceiling_fp = 30000 (3.00x).
* Verification Check: VC-SIL-03 mobility-side assertion verifies bounded drag/resistance multipliers under concurrent weather and DEFUNDED_SHUTDOWN states with zero unbounded lockouts or silent asset deletion.
15.2 DT-COMP-CMD-02: Companion Command FSM, Link Latency & Chassis Payload Bounds (P2, depth=3, Cluster C1 Slice)
Pairs with Cluster B LANE-B v8.5 Sec 14.18 (verified PASS in S74) and LANE-J-COMBAT-STEALTH-DETECTION.md Section 15.2.
* Schema schemas/companion_command_fsm.schema.json (6-State Deterministic FSM): Zero runtime LLM; transitions execute purely on validated command packets and energy telemetry.
   1. FOLLOW (escort formation within active chassis leash radius).
   2. SCOUT_RING (bounded perimeter sweep reporting passive contact markers).
   3. HAUL_SHUTTLE (point-to-point cargo loop between persistent Waypoints/depots).
   4. RELAY_PARK (stationary antenna/mana-relay anchor maximizing link margin).
   5. HOLD (zero-translation station-keeping awaiting next validated command or preemption).
   6. RTB_ON_LOW_WH (mandatory safety preemption triggered at <= 74.49 Wh remaining reserve; overrides FOLLOW, SCOUT_RING, HAUL_SHUTTLE, RELAY_PARK, and HOLD).
* Link Throughput & Latency Contracts:
   * Electric RF link: 50 kbit/s (50,000 bit/s) -> 20.48 ms per 128-byte command packet (1,024 bits) and 2.621 s per 16 KB (131,072 bits) telemetry/map burst.
   * Mana relay link: 2 Mbps (2,000,000 bit/s) -> 0.512 ms per 128-byte command packet and 65.54 ms per 16 KB burst (exact 40.0x throughput ratio vs Electric RF). Any packet traversing a Mana relay MUST carry mandatory QUARANTINE_MANA_RELAY taint flag prior to local actuation.
   * CHANNEL_ID_MISMATCH_ASSERT Parity Line (DT-COMP-CMD-02): Link-layer channel IDs match LANE-B v8.8 Section 14.25.1 and LANE-J v14 Section 15.2 verbatim: Ch A (local dock handshake), Ch B (Electric RF / Optical, 50,000 bps / 50 kbit/s, trusted P1/P2 with CRC-32), Ch C (Mana Relay, 2,000,000 bps / 2 Mbps, forced QUARANTINE_MANA_RELAY with SHA-256 commit gate), confirming exact 40.0x raw throughput ratio (Ch C vs Ch B).
* Link-Loss Fallback & Persistent Wreck Recovery:
   * On link timeout beyond chassis watchdog window, subunit enters deterministic HOLD (or RTB_ON_LOW_WH if <= 74.49 Wh), never executing autonomous LLM improvisation.
   * Disabled/immobilized subunits remain as persistent physical wrecks (zero silent despawn) recoverable via 3:1 mechanical winch ratio, field strip (salvaging modules to inventory), or B2-Warthog tow hitch. Enforces Valheim cargo-stays-behind rule: cargo container drops/remains on chassis or wreck site rather than teleporting on player respawn or recall.
* 13-Chassis Payload & Subunit Allocation Sync: Synced directly to LANE-D v12 13-chassis manifest using discrete max_active_subunits tiers (1, 2, 4, or 6 active commanded subunits per carrier class, bounded by deck mass and RF/relay budget).
Status of DT-WLD-CYCLE-01 and DT-COMP-CMD-02 Cluster C1 slices is strictly implemented-unverified awaiting independent verifier audit.
16. Grounded Non-Draft Utility Bio-Companions and Wild Herbivore Conditioning (DT-COMP-BIO-03)
Status: implemented-unverified (Cluster C1 / Lane D, Snapshot 119; 60x tick-scaling fix applied after S114 reopen). Pre-code engineering and ethology specification only (zero runtime LLM, zero visuals/audio, G-SCOPE-01 compliant). Adds 2 grounded non-draft utility bio-companion species plus wild herbivore conditioning depth = 3, strictly complementing rather than replacing Section 4.1 draft animals.
16.1 Grounded Non-Draft Utility Bio-Companion Species
* Species 1: Scent-Tracker Hound Analog (Low-Mass Ground Utility Companion):
   * Body Mass: 28 to 35 kg.
   * Daily Upkeep: 1,800 to 2,200 kcal/day dry rations or meat scraps + 2.5 to 3.5 L/day fresh water.
   * Role: Short-range trail tracking, buried cache scenting, and passive camp perimeter early warning (vocal alert on approaching entities within 35 m downwind).
   * Combat Limitation: Strictly non-combat; lacks armor or lethal bite force; automatically disengages and flees to designated shelter when facing sustained hostility.
* Species 2: Carrier Avian Analog (Ultra-Light Relay and Scout Bird):
   * Body Mass: 0.8 to 1.4 kg.
   * Daily Upkeep: 220 to 320 kcal/day grain or insect mix + 0.15 to 0.25 L/day water.
   * Role: Point-to-point micro-capsule courier flight (<= 25 g capsule payload) or line-of-sight visual-beacon orientation between established home roosts.
   * Telemetry Limitation: Zero live telemetry streaming, zero digital video feeds, and zero real-time sensor proxy capabilities; communication strictly physical via roost dispatch.
16.2 Wild Herbivore Conditioning Progression (Depth = 3)
* Stage 1 (Habituation): Baseline flight distance (flight_distance_m) starts at 28.0 m. Repeated non-threatening proximity passes without sudden motion (<= 1.1 m/s) shrink flight distance toward 12.0 m while lifting baseline habituation_level from 0.0 to 0.40.
* Stage 2 (Cue Association): Staged acoustic cue pairings using a calm 55 dB / 1.8 kHz chime prior to feed dispensation increment acoustic_cue_association by +0.08 per reinforced event (maximum 1 valid pairing per in-game day; over-frequency spam saturates cue response).
* Stage 3 (Utility Trust Bond): Sustained low-stress interaction builds trust_bond to unlock leading, stall rest, and basic cargo tether acceptance over 7 to 14 in-game days for wild herbivores (2 to 4 days for domestic stocks). Natural neglect decay reduces habituation_level by -0.02 per day if human or robot interaction lapses.
16.3 Deterministic Injury and Recovery Timers
* Minor Sprain or Superficial Laceration: Imposes 0.70x movement speed penalty. Recovers deterministically in 2 to 4 in-game days under stall rest and standard feeding (+20% caloric ration bonus accelerates recovery to 2 days).
* Moderate Skeletal or Muscular Trauma: Renders companion completely non-deployable (movement disabled). Recovers across 7 to 14 in-game days with splints and mandatory shelter rest.
* Severe / Crushing Wound: Requires specialized veterinary treatment supplies and strict quarantine isolation; untreated cases impose permanent 0.60x max speed handicap or risk irreversible loss.
16.4 Stress Bounds and Deterministic Desertion
* Stress Spikes: Reuses the Section 4.2 stress_arousal threshold where values exceeding 0.75 trigger an immediate spook, panic bolt, or defensive posturing.
* Neglect and Desertion Counter: Cumulative food or water deprivation and repeated panic episodes increment an integer neglect_ticks accumulator. If neglect_ticks exceeds 17,280,000 base ticks (48.0 in-game hours = 8 macro_world_ticks at 10 ms/tick; corrected from 288,000 which equals 48.0 minutes, resolving ESC-TICK-60X), the companion deserts permanently, returning to the wild habitat pool or nearest autonomous shelter roost.
16.5 Hard Invariants and Exclusions (Zero-Magic Realism)
* No Instant Berry Taming: Feeding an animal a food item never grants instantaneous ownership or obedience; conditioning is strictly paced across multi-day habituation cycles.
* No Neural or Telepathic Control: Biological companions respond strictly to acoustic, visual, and spatial conditioning without wireless, mental, or magical implants.
* No Mana-Enhanced Obedience: Mana relays and flux exposures cannot bypass natural ethology curves or force compliance.
* No Apex Predator Mounts: S-tier and A-tier predatory mobs cannot be ridden or turned into utility companions.
* No Combat DPS Power-Creep: Non-draft utility companions provide scouting and messaging support only and never act as offensive combat units.
16.6 ESC-TICK-60X Tick-Scaling Class Census (LANE-D v15, Verified Inline)
* Base tick rate: 10 ms/tick = 100 ticks/s = 6,000 ticks/min = 360,000 ticks/hr = 2,160,000 ticks per 6.0 hr macro_world_tick.
* Sec 11.1 macro_world_tick (6.0 hr = 2,160,000 base ticks): PASS.
* Sec 11.1 4 macro_world_ticks (24.0 hr = 8,640,000 base ticks): PASS.
* Sec 12.1 wrong-way dwell (4.0 s = 400 base ticks): PASS.
* Sec 12.2 dispute-court cycle (7 days = 168.0 hr = 60,480,000 base ticks): PASS.
* Sec 16.4 neglect_ticks (48.0 hr): FIXED 288,000 -> 17,280,000 base ticks (60x correction).
17. Economic Commons-Debris Cutoff, Hazard-Ordered Teardown Mobility, and Heavy Tower Haul Bounds (v15, Snapshot 119)
17.1 DT-SRX30-02 (P2, implemented-unverified, Cluster C1 / Lane D Slice; Audit 30 Cards AD4, AD7, AD8, AD9)
* Economic vs Physical Corridor Cutoff: Route planners track economic_viability_bps and physical_blockage_bps independently. When unpriced corridor debris raises transit + repair overhead above expected salvage yield (economic_viability_bps < 0), the corridor is marked ECONOMIC_LOCKOUT before reaching physical impassability (CRITICAL_LOCK >= 75% obstruction from Sec 11.1).
* Persistent Multi-Shift Wreck Staging: Large derelicts remain serialized across bounded sorties (severed_joints, depressurized_cells, residual_fuel_kpa). Zero silent despawn between sorties.
* Pre-Commit Scouting Mobility: Zero-penalty recon/inspect sweeps (sensor pass only, zero tether/cut commit) allow aborting high-risk wrecks before committing haul rigs or Act 2+ bay lease fees.
17.2 DT-RLY-TIER-01 Heavy Tower Haul-Limit Parity (Sibling Cluster C1 Note, Zero Double-Count; already implemented-unverified in S117 Cluster C2)
* Reconciled LANE-F v9.5 Sec 22.2 heavy tower specs against chassis payload caps: HEAVY_COMMS_TOWER_6M (28.0 kg total, 18.0 m/s guyed loam) and HEAVY_COMMS_TOWER_HM10 (24.0 kg total, 20.0 m/s basalt-bolted, 4x 2,200 N anchors) both exceed Prime Body 14.0 kg burst cap. Field transport strictly requires B2 (40.0 kg), Husky-class Rover (75.0 kg), or Warthog-class Rover (272.0 kg). ERR_TOWER_SUBSTRATE_UNBOLTED blocks unguyed HM10 deployment on loam/sand.
* Hygiene: Zero runtime LLM, zero visuals/audio (G-SCOPE-01), Act 1 zero-sapient, zero banned separators.
18. Tier-Gated Mobility Traction, Braking Margins, and Shortcut Transit Parity (v16, Snapshot 127)
Status: implemented-unverified (Cluster C1 / Lane D Sibling Slices, zero double-count; synced to LANE-B v8.10 Sec 14.27). Pre-code deterministic specification only; zero runtime LLM, zero visuals/audio (G-SCOPE-01), Act 1 zero-sapient, zero hardcoded stop dates (DORMANT-THREAD-DEADLINE sole authority).
18.1 DT-PROG-05 Chassis Traction, Energy, and Verb Physics (IQ-02; g_local = 9.81 m/s^2, mu = 0.72, C_rr = 0.14, eta_drive = 0.52, P_avionics = 12.5 W, v_ground = 1.1 m/s)
* TIER_0_PRIME_HUMANOID Unshielded (33.80 kg): F_max = 238.7 N, E_flat = 27.95 Wh/km.
* TIER_0_PRIME_HUMANOID Shielded (37.86 kg): F_max = 267.4 N, E_flat = 30.93 Wh/km.
* TIER_0_PRIME_HUMANOID Max Continuous Payload (37.86 + 8.0 = 45.86 kg): F_max = 323.9 N, E_flat = 36.80 Wh/km.
* TIER_1_ANYMAL_X (60.10 kg): F_max = 424.5 N, E_flat = 47.25 Wh/km. Downed 60.1 kg ANYmal X on 20 deg dry basalt slope exerts F_grav_down = 201.6 N vs Prime shielded F_max = 267.4 N (static margin = +65.8 N; requires WINCH_ANCHOR_BELAY for wet/loose regolith recovery).
* TIER_2_WARTHOG_110 Hauling HEAVY_COMMS_TOWER_6M (110.0 + 28.0 = 138.00 kg): F_max = 974.7 N, E_flat = 104.40 Wh/km. Requires TOW_SLEIGH_COUPLE (exceeds Prime 14.0 kg burst cap).
* TIER_3_UAV_SWARM_PAIR (ISA rho_0 = 1.225 kg/m^3): RELAY_AERIAL_DROP consumes 85.0 W for 90 s (9,000 ticks = 2.125 Wh <= 10.0 Wh cap); aborts to RTB above wind envelope.
18.2 DT-PROG-06 Shortcut Transit Tick & Energy Parity (IQ-07; SSOT 10 ms/tick)
* Z3_RUIN07_CAGE: 21,000 -> 7,000 ticks (66.7% saved), 12.0 -> 2.5 Wh (2,083 bps).
* Z2_TERRACE_WINCH: 18,000 -> 6,000 ticks (66.7% saved), 10.0 -> 1.8 Wh (1,800 bps).
* Z4_GORGE_ZIPTETHER: 30,000 -> 9,000 ticks (70.0% saved), 18.0 -> 4.2 Wh (2,333 bps).
* Z5_CAUSEWAY_SLUICE: 24,000 -> 8,000 ticks (66.7% saved), 14.0 -> 3.0 Wh (2,143 bps).
* Z6_LIMESTONE_HOIST: 15,000 -> 5,000 ticks (66.7% saved), 8.0 -> 1.5 Wh (1,875 bps).
* Eccentric braking invariant preserved on non-hoist sloped descents; mastered horizontal haul automation capped at 3500 bps floor (40.0 Wh -> 14.00 Wh) plus mandatory 10-cycle wear/lubrication sink.
18.3 DT-REQ-09 Hygiene & DT-SRX23-02 Hold Notice
* Living Doc Hygiene: Edited in-place (Google Doc ID retired-drive-doc), zero duplicate .md uploads, zero banned separators in Sec 18, README-INDEX sole sibling ID registry.
* DT-SRX23-02 (P2, Lanes C/D/K): Remains explicitly OPEN / HOLD pending DT-SV40-01 restoration of truncated SEED-GAP-AUDIT-23 (2,830 bytes, owned by :00). Zero truncated claims cited.
19. Cluster C1 Mobility Contracts: Cyclic Window Commute Math and Payout Tension Brake (v17, Snapshot 136)
Status: implemented-unverified (Cluster C1 slice; zero self-closure; pending independent verification by :45 Systems Verifier and sibling cluster slices). Pre-code specification only; zero runtime LLM calls.
Source Anchors:
* SEED-GAP-AUDIT-23 (verified in Snapshot 135; John Rennie vs. Robert Stevenson engineering attribution and 1988 vs. 1998 Bell Rock automation nuance preserved).
* SEED-GAP-AUDIT-31 (audited in Snapshot 135; 6 claims verified; exact 49 percent Grid Defense cap excluded as untraceable non-transferable RNG).
* SOURCE-VERIFY-AUDIT-31-AND-STUBS-S135-2026-12-26.md
19.1 DT-SRX23-02 (P2): Cyclic Access-Window Commute and Onsite Refuge Mobility
Re-opened from HOLD following Snapshot 135 closure of DT-SV40-01. Sibling Cluster D (LANE-K) and Storyline Node Graph archive discrepancy tagging remain pending outside Cluster C1.
* Timebase Binding: macro_world_tick equals 6.0 hr (2,160,000 base ticks at 10 ms per base tick). Tidal and hazard access windows run on a 12.0 hr cycle (4,320,000 base ticks): 8.0 hr CLOSED (2,880,000 base ticks) and 4.0 hr OPEN (1,440,000 base ticks).
* Pre-Shelter Commute Budget: Prior to commissioning the onsite refuge shelter, round-trip transit consumes 2.5 hr (1.25 hr outbound plus 1.25 hr return), leaving 1.50 hr of productive work time inside each 4.0 hr OPEN window.
* Post-Shelter Egress/Ingress Budget: Once the onsite refuge shelter is commissioned, workers bypass the overland/water commute and incur only 0.25 hr of egress/ingress preparation per window, yielding 3.75 hr of productive work per 4.0 hr OPEN window (a 2.50x gain in usable window time).
* Safety Cutoff Rule: Route planners enforce a hard return-departure timestamp computed deterministically from current transit load, vessel/rig speed class, and remaining OPEN window ticks so loaded returns never strand silently beyond window closure.
19.2 DT-SRX31-01 (P2): Calibrated Self-Releasing Payout Tension Brake and Cable Handling
Cluster C1 mobility and towing/rigging slice; sibling Lanes A and B remain pending outside Cluster C1.
* Snap-Force Envelope: Standard recoverable conduit/hawser line has a rated mechanical snap threshold of 1,800 N.
* Calibrated Slip Threshold: Winch and vehicle payout drums implement a self-releasing tension brake calibrated to slip at 1,350 N (75.0 percent of the 1,800 N snap limit), preserving a +450 N deterministic safety margin against sudden snags, seabed fouls, or chassis surge loads.
* Slip State Behavior: When measured line tension exceeds 1,350 N, the brake disengages into controlled payout slip rather than transmitting destructive shock load into the frame or snapping the trunk. Payout speed clamps safely until operator input or tension drops below the re-engage band.
* Grapple and Recovery Integration: Buoyed abandoned-line grappling uses the same tension-limited drum contract during raise-and-splice operations so salvage rigs can recover legacy trunks into dual-trunk redundant corridors without risking catastrophic cable loss during transient pull spikes.
* Determinism: Force checks, brake slip state, and safety margin calculations execute strictly in deterministic fixed-point physics with zero random cable-snap rolls.

## 20. Hauling-Loop Friction and Breadcrumb-Starvation Quit-Trigger Defenses (GAP-SUBN-10)

Status: implemented_unverified (extra_builder_2 producer landing; awaiting independent verifier closure).
Scope: Tunes deterministic quit-trigger defenses for hauling-loop inventory friction and breadcrumb starvation along mobility/transit corridors inside `LANE-D` (zero runtime LLM dependency, zero visual/audio asset contracts, preserves calibrated 1,350 N payout slip threshold and OPEN-window safety cutoffs).

### 20.1 Hauling-Loop Inventory Friction Caps

Repeated back-and-forth hauling without visible progress is a primary mid-run quit trigger. Mobility rigs, sleds, and pack frames enforce bounded friction caps:

| Friction Vector | Failure Mode | Deterministic Defense / Cap | Required Player-Readable Cue |
| --- | --- | --- | --- |
| `OVERLOAD_CRAWL` | Small over-capacity trips double commute duration | Step-function load bands (`LIGHT <= 60%`, `NOMINAL 61%..90%`, `HEAVY 91%..100%`, `LOCKED > 100%`); single-item drop prompt at `LOCKED` without unpacking whole rig | Exact mass delta (`kg over cap`) + projected ETA shift before departure |
| `SHORT_TRIP_CHURN` | Leaving 1 to 2 critical units forces a full extra round trip | `CACHE_STASH_PIN`: player may drop a tagged waterproof bundle at any cleared waymark (`LANE-I`) with zero decay for 7 in-game days and auto-mark on corridor log | Confirmed stash tag + remaining safe retrieval days |
| `EMPTY_RETURN_DEAD_TIME` | Inbound return leg yields zero agency or reward | Return legs expose 1 optional low-mass salvage or assay pickup (`<= 2.0 kg`) on existing cleared edge without delaying OPEN-window return cutoff | Single optional stop line; zero forced detour |
| `BREAKDOWN_STRANDING` | Single snapped line or drained pack forces restart | Calibrated `1,350 N` slip brake (Section 19.2) plus `EMERGENCY_LIGHTEN` jettison preserving tools/logs before losing bulk ore | Non-punitive recovery path back to last commissioned shelter |

### 20.2 Breadcrumb-Starvation Defenses (Dead-Zone Anti-Stall)

Any transit corridor longer than 3 traversal steps without a confirmed objective update triggers deterministic breadcrumb pacing:

1. **Guaranteed Spacing Ceiling:** No playable route edge between hubs may span more than `2` consecutive silent nodes without emitting at least 1 grounded physical trace (drag mark, dropped fastener, cold-chisel tally, heat vent shift, or weathered cairn).
2. **Stall-Timer Hint Escalation (Zero Hand-Holding):** If the player completes `4` consecutive transit steps inside the same zone with zero new discovery flags or inventory progress, the next node surfaces one directional diegetic sign (`bearing` + `distance band`) tied to an unresolved physical trace rather than a glowing waypoint arrow.
3. **False-Positive Pruning:** Exhausted caches and already-looted nodes explicitly record `DEPLETED` state text on revisit so players never re-run a dry hauling corridor expecting fresh yield.

### 20.3 Deterministic Validation Invariants (QTD-01..04)

- `QTD-01` (Bounded Load Bands): Every rig and pack spec must map mass utilization onto discrete deterministic speed bands with pre-departure ETA delta reporting.
- `QTD-02` (Zero Silent Long Corridors): Any corridor spanning `>= 3` transit steps must place at least 1 grounded physical breadcrumb every `<= 2` nodes.
- `QTD-03` (Stash Persistence Floor): `CACHE_STASH_PIN` bundles placed at cleared waymarks must remain retrievable for at least `7` in-game days without silent despawn.
- `QTD-04` (Pure-State Anti-Stall): Stall-timer hints, load bands, and `DEPLETED` tags execute purely from bounded integer counters and node flags with zero runtime LLM calls and zero mandatory graphical/audio assets.

## OPEN-PREOP-01: Pre-Opener Forced Shutdown and Mid-Diagnosis Countdown

Owner ticket: `OPEN-PREOP-01` (5-axis matrix: 5 x 6 x 3 x 4 x 4 = 1440 states). Status: `implemented_unverified`.
Transition target: playable `<= 60` second Mars-approach beat cutting directly into the branched Day-0 wakeup (`STL-A1-WAKE-01` baseline seed: `380.0 / 564.0 Wh`, `8.0 C`, `9.81 m/s^2`, `8.0 / 14.0 kg` payload, `tilted_damaged`, `none_alone`, wet shale rain). Non-default vectors branch starting state, spawn energy/weather, Pod condition, wakeup presence, and opening clues without collapsing back to the baseline seed. Zero runtime LLM APIs; zero live human contact.

### Orthogonal Axes and Exact Member Enums

- `shutdown_trigger`: `POWER_SAVE`, `FAULT_CLEAR`, `EDL_WATCHDOG`, `THERMAL_THROTTLE`, `REMOTE_KILL_COMMAND`
- `last_anomaly_seen`: `BAROMETRIC_SPIKE`, `GRAVITY_DELTA`, `ACOUSTIC_HUM`, `THERMAL_FLOOR`, `RELAY_SILENCE`, `PHANTOM_MASS_ECHO`
- `diagnosis_state`: `ABORTED_BLIND`, `PARTIAL_FLAG_SAVED`, `CHECKSUM_MISMATCH_LOGGED`
- `override_outcome`: `HARD_DENIED`, `DEFERRED_COUNTDOWN`, `PARTIAL_FLAG_SAVED`, `EMERGENCY_DUMP_SENT`
- `log_trust_state`: `NOMINAL_WASHED`, `TRUNCATED_TAIL`, `CORRUPTED_STAMP`, `CONFLICTING_DUAL_LOGS`

### Telemetry and Day-0 Opening State Predicates (Anti-Collapse)

| `log_trust_state` | Telemetry / Log Artifact Written | Day-0 Opening Clue / Flag |
| --- | --- | --- |
| `NOMINAL_WASHED` | Clean synthetic nominal summary | `flag_nominal_mismatch = True` (seeds distrust on first wet-shale sensor mismatch) |
| `TRUNCATED_TAIL` | Missing final `N` EDL frames | `flag_edl_tail_gap = True` (blocks unverified landing-vector claim) |
| `CORRUPTED_STAMP` | Non-monotonic epoch header | `flag_clock_drift_suspect = True` (forces independent elapsed-burn-in check) |
| `CONFLICTING_DUAL_LOGS` | Primary vs watchdog hash mismatch | `flag_dual_log_conflict = True` (unlocks forensic diff verb on Day-0 wakeup) |

### Override Outcome Matrix

| `override_outcome` | Pre-Opener Action Result | Carried Day-0 State Delta |
| --- | --- | --- |
| `HARD_DENIED` | Autonomy locks command bus immediately | `preop_override_denied = True`, zero saved register |
| `DEFERRED_COUNTDOWN` | Countdown extends `<= 15` s before hard cut | `preop_extra_frame_captured = True` |
| `PARTIAL_FLAG_SAVED` | Single anomaly tag persists in NVRAM | `preop_anomaly_tag = last_anomaly_seen` |
| `EMERGENCY_DUMP_SENT` | Burst packet queued before shutdown | `preop_dump_emitted = True` (seeds future relay clue) |

## BOTW-NEW-02: Weather-Coupled Climbing Slip, Anchor Pitons and Rope-Bail Economy (4 x 4 x 4 x 4 = 256 States)

This specification couples slope grade, rock moisture, and grip mitigations (pitons, chalk, rope bail) to deterministic slip chance and fall energy loss so rain and ice materially alter climbability without soft-locking alternate dry or detour paths.

### Climbing Slip and Rope-Bail Axes (BOTW-NEW-02)

- `grade_class`: `GENTLE_SCRAMBLE`, `STEEP_FACE`, `VERTICAL_CHIMNEY`, `OVERHANG_CEILING`
- `rock_moisture_state`: `DRY_HIGH_GRIP`, `DEW_PATCHY`, `WET_SLICK`, `ICE_GLAZED`
- `grip_mitigation_mode`: `BARE_HANDS`, `CHALK_OR_TACK`, `PITON_ANCHOR_LINE`, `ROPE_BAIL_ABORT`
- `slip_resolution`: `CLEAN_HOLD`, `MICRO_SLIDE_STAMINA`, `ARRESTED_ANCHOR_CATCH`, `UNCONTROLLED_FALL`

### Slip Interval and Anchor Conservation Rules (BOTW-NEW-02)

- `grade_class` x `rock_moisture_state` scales stamina drain and slip interval deterministically: `DRY_HIGH_GRIP` (`0.00` base slip), `DEW_PATCHY` (`0.12`), `WET_SLICK` (`0.38`), `ICE_GLAZED` (`0.52`).
- `PITON_ANCHOR_LINE` converts `UNCONTROLLED_FALL` into `ARRESTED_ANCHOR_CATCH` while consuming finite piton stock by 1 per anchor placement; `CHALK_OR_TACK` consumes finite chalk charges to offset `DEW_PATCHY` and `WET_SLICK` stamina ticks.
- `ROPE_BAIL_ABORT` executes a downward-only rappel preserving `target_elevation <= current_anchor_elevation`.

### Illegal-Combo Guardrails (BOTW-NEW-02)

- `OVERHANG_CEILING` + `ICE_GLAZED` + `BARE_HANDS` cannot yield guaranteed `CLEAN_HOLD` across extended climbs.
- `ROPE_BAIL_ABORT` cannot deposit the actor higher than their current anchor elevation.

### Climbing Verification Checks (BOTW-NEW-02)

- Moisture check: confirms `WET_SLICK` strictly increases slip rate over `DRY_HIGH_GRIP` on `STEEP_FACE`.
- Elevation check: verifies `ROPE_BAIL_ABORT` preserves the downward-only elevation invariant.
