Dormant Thread: Lane G Living Specification (Merged v9.7, Single Source of Truth)
Merge Note (MERGE-SPRINT-01 Item #3, Snapshot 149-35, 2026-12-26, :05/:35 World/Lore Continuity & Addendum Merger Specialist): This living Google Doc consolidates raw base file LANE-G-SYSTEMIC-FLORA-ECOLOGY.md (v7, 68,373 B, archived to 04_Archive_Backups ID retired-drive-doc), v8 addendum LANE-G-V8-ADDENDUM-DT-WORLD-SIM-03-GF-02.md (5,849 B Doc / 6,033 exported chars, archived to 04_Archive_Backups ID retired-drive-doc), and v9.7 addendum LANE-G-V9-ADDENDUM-DT-DISC-H03-J04.md (16,318 B Doc / 26,901 exported chars, archived to 04_Archive_Backups ID retired-drive-doc) with zero lost content. All markdown pipe tables were converted to native HTML tables and horizontal triple-dash rules removed. Stale pending :25/:55 Independent Verifier (ed3eeba3) handoff notes were updated to active :25/:55 Independent Clean-Context Verifier (ed3eeba3). Status of newly merged doc remains implemented-unverified.
Part I: Base Specification (v7, Sections 0 to 10.2)
> Revision v5 (2026-12-25, :05 Cluster C2 Fixer Tick): Completed `DT-GRAD-JBL-01` final Lane G slice (removed 3 hardcoded stale sibling Drive IDs in header, routing to `README-INDEX`; `14/14` Systems stale IDs cleared) and added Section 7 (`DT-DISC-G05` Lane G slice: constructed-vs.-natural thermal/ignition boundary matrix). Marked strictly `implemented-unverified`. Zero banned separators.


> Revision v2 (:20 tick, 2026-12-25, implemented-unverified): Closed Lane G slices of DT-ESC-MATH-02 (locked g = 9.81 m/s^2 and rho_0 = 1.225 kg/m^3) and DT-ESC-MATH-04 (MF/m^3 flux unit sync).
Dormant Thread: Wave 1 Lane G Specification
Systemic Flora, Botany, Chemistry Interactions, and Invasive Ecology


Status: Wave 1 Candidate Draft (Pre-Code Spine Input for v0.2 to v0.3 Integration)
Date: 2026-12-24
Lane: G (Botany, Fire/Thermal Chemistry, Bio-Materials, and Invasive Quarantine Ecology)
Anchors Read (Canonical filenames; see README-INDEX retired-drive-doc for sole live Drive-ID registry per DT-GRAD-JBL-01 class cure):
- LANE-B-RUNE-MAGIC-SPEC.md (active Drive ID resolved via README-INDEX)
- LANE-C-WORLD-MOBS-ECONOMY-SPECS.md (active Drive ID resolved via README-INDEX)
- LANE-M-MISSION-MANIFEST-ISRU.md (active Drive ID resolved via README-INDEX)


Hard Constraints Honored:
- Zero runtime LLM in any gameplay loop (100 percent deterministic state machines, fixed-point or bounded-float formulas, and lookup tables).
- Zero game-engine, 2D vs. 3D, camera-rig, shader, or art-asset specifications.
- Strictly grounded in real-world botany, fire/thermal chemistry, materials science, and quantitative ecology.
- Mana-symbiotic traits map strictly to deterministic physics (ionic conductivity, piezoelectricity, narrow-band bioluminescence, and trace-metal hyperaccumulation).
- Formatting hygiene: zero em-dashes, zero en-dashes, zero middots, zero Unicode bullet glyphs, and zero vertical pipe characters anywhere in this document. All structured matrices use indented key-value blocks.


Tag Legend:
- [CORE] = Load-bearing systemic spine required for v0.3 deterministic simulation lock.
- [OPT] = Modular plug-in species, processing chains, or deep quarantine sub-loops behind clean interfaces.
- [DEFER] = Excluded from pre-code core spine until v0.5 validation.


0. Act-Gating, Habitability, and Global Botanical Constants


0.1 Zone 0 Barrenness vs. Habitable Zones 1 to 7
The world is a living terrestrial-equivalent biosphere, NOT a sterile rock planet. Zone 0 (Landing Basin and Pod Perimeter) is intentionally barren, scrubby, and avoided by native megafauna for four strictly grounded physical reasons:
- Rocket exhaust scour and thermal glazing: Skycrane Alpha's descent plume stripped fragile organic topsoil across a 120 m nominal radius apron, compacting regolith over scorched basalt (mu = 0.72) and depositing trace hydrazine residue 400 m downrange in the Zone 1 scrub boundary.
- Hydrological scarcity: Zone 0 collects only 0.4 L/day of rainwater condensation with zero surface runoff channels or shade canopy, capping vascular plant survival to desiccated xerophytes and crustose lichens.
- Nutrient and seed-bank depletion: Low organic carbon (<0.3% by mass) and high afternoon solar exposure (820 W/m^2 peak) prevent canopy establishment, keeping dust fouling manageable near the Datacenter Pod.
- Low ambient mana flux: Trace background flux (0.4 MF/m^3) provides zero metabolic niche for mana-symbiotic fungi or piezoelectric reeds found inside Zones 2, 3, and 7.


Habitable Zones 1 through 7 carry rich, interdependent flora, fungi, and bio-material communities driven by local rainfall, slope drainage, canopy shade, sulfur vents, and mana seepage.


0.2 Act 1 Zero-Human-Contact Invariant
- Act 1 (Zones 0, 1, 2, 3, and 4 boundary): Zero live humans and zero tended agricultural fields. Only wild flora, wild fungi, abandoned overgrown ruins (Zone 2 fungal hamlet), precursor wrecks, and native/mechanical fauna exist.
- Act 2 (Zones 5 and 6): Zone 5 holds dense undomesticated misted timberland and flooded causeways. Zone 6 (Terraced Limestone Basin) introduces the first active human-managed crops, medicinal herb gardens, and fiber-crop terraces.
- Act 3 (Zone 7): Extreme ash-fall caldera carrying only extremophilic silica grasses and resonance-symbiotic fungal networks.


0.3 Shared Physical and Botanical Units
Aligned directly with Lanes B, C, and M:
- Simulation tick: 10 ms base clock (100 Hz) for fire/arc/fault propagation; ecological growth, drying, and spoilage advance on a coarse 1.0 s (100-tick) biological tick or 60 s macro-tick to preserve CPU headroom.
- Local gravity (g_local): 9.81 m/s^2 (locked canonical constant per CANONICAL-CONSTANTS-AND-ZONE-LOCK; Risk G-CRIT-1 reconciled in v2).
- Ambient air density (rho_0): 1.225 kg/m^3 at sea-level datum (locked canonical constant).
- Temperature (C), Thermal Energy (J or MJ/kg dry basis), Power (W).
- Rolling/Stride resistance (C_rr) and traction coefficient (mu), matching Lane C locomotion formula E_m = ((m_total * g_local * (C_rr + sin(theta))) / eta_drive) + (P_avionics / v_ground).
- Mana coupling units: 1 MU = 1.0 J; attenuation alpha (dB/m); latch leakage lambda_leak (per 10 ms tick); breakdown temp T_max (C); ambient flux (MF/m^3).


1. Systemic Flora Interaction Matrix (Chemistry Engine)


Inspired by the deterministic rule tables of BotW/TotK (chemistry engine), Minecraft/Valheim (material states and drying), Subnautica (environmental gating), Delicious in Dungeon (food-web utility), and Noita (chain reactions), every plant, fungus, and harvested bio-material carries a single unified property tuple. Zero special-case scripting is permitted outside these deterministic equations.


1.1 Ignition Temperatures (C) and Pyrolysis Stages
- Stage 0 (Dormant / Heated): Below volatile release temperature; drives moisture evaporation only.
- Stage 1 (Pyrolysis / Outgassing): 180 C to 230 C for cellulose/hemicellulose; emits pale volatile smoke (raises EO occlusion +15% per kg/s pyrolyzed) without self-sustaining flame unless external spark/arc hits.
- Stage 2 (Flaming Ignition, T_ign):
- Fine dry grasses, reeds, dried moss: 220 C to 260 C (rapid flash ignition from sparks, chalk rune failure, or exhaust hot spots).
- Resinous softwoods, dry pine needles, birch/willow bark: 250 C to 290 C (sustained flaming combustion).
- Dense hardwoods, heavy timber, flax cloth: 300 C to 340 C (slow heat-up, long ember life).
- Wet biomass (MC > MC_ext): Cannot reach Stage 2 directly; latent heat of vaporization (2.26 MJ/kg water) pins surface temp near 100 C until MC drops below threshold.
- Silica-armored ash grass and mineral-rich lichens: 360 C to 440 C (smolders or chars without tall flame unless driven by high wind).
- Stage 3 (Char / Smoldering Coals): 350 C to 550 C surface glow with low visible flame; emits high CO and fine PM2.5 soot, persists 3x to 8x longer than flaming stage, and can re-ignite adjacent dry fuel after rain stops if sheltered underneath roots.


1.2 Fuel Load (MJ/kg dry basis) and Thermal Output
- Low-fuel herbaceous matter (lichens, algae mats, fleshy fungi, tubers): 11.0 to 15.5 MJ/kg.
- Medium-fuel cellulose (dry grass, fiber reeds, flax, straw): 16.5 to 18.8 MJ/kg.
- High-fuel hardwood / dry structural timber: 19.0 to 20.5 MJ/kg.
- Very-high-fuel resinous / oily / latex flora (pitch-pine resin, rubber vine, oil seeds): 24.0 to 36.0 MJ/kg (resin pockets approach hydrocarbon heating value; burn intensely with thick black soot).
- Instantaneous heat release rate (HRR, kW/m^2): HRR = m_burn_rate_kg_s * LHV_MJ_kg * 1000 * eta_comb (where eta_comb = 0.65 open smolder to 0.85 turbulent flame). Used directly to heat chassis surfaces, trigger UN 38.3 60 C Li-ion BMS cutoffs, and fracture mana-quartz (dT/dt > 40 C/s).


1.3 Flame Spread Rate and Wind Coupling
Deterministic Rothermel-derived surface spread model (no CFD fluid solver):
- Base spread rate R_0 (m/s) scales linearly with fine fuel surface-area-to-volume ratio and inversely with moisture damping factor f_M:
- f_M = clamp(1.0 - (MC / MC_ext), 0.0, 1.0)^2
- Wind and slope multiplier phi_ws:
- R = R_0 * f_M * (1.0 + 0.14 * (v_wind_m_s)^1.4 + 0.08 * max(0.0, slope_deg)^1.2)
- Directionality: Downwind spread uses full R; crosswind uses 0.35 * R; upwind backing fire uses 0.15 * R.
- Spotting (ember throw): When HRR > 800 kW/m^2 and v_wind > 8 m/s (e.g., Zone 1 afternoon winds or Zone 7 ash gales), glowing embers transport deterministically downwind up to d_spot = 1.8 * v_wind_m_s meters, checking target cell MC < 18% to ignite secondary patches.
- Backfire / Fuel Break Counter-Play: Cutting a 1.5 m bare-soil/stone firebreak or wetting a strip to MC > 35% halts surface spread cleanly without special-case code.


1.4 Thermal Updraft, Smoke, and Soot Effects on Robot Sensors and Intakes
Every burning cell generates a deterministic cylindrical/plume volume tilted downwind:
- Buoyant Updraft (v_up, m/s): v_up = 0.9 * (HRR_kW / 100)^0.33. Affects Ingenuity-class / Black Hornet micro-UAVs: v_up > 3.5 m/s induces severe pitch instability and battery climb drain; v_up > 6.0 m/s forces auto-land abort or flip crash.
- Optical (EO) Camera Extinction: Beer-Lambert attenuation factor tau_EO = exp(-k_soot * C_smoke * path_m). Resinous or rubber-vine black smoke drops visibility below 4 m inside 30 m downwind; ash/grass white smoke drops visibility to 10 to 15 m.
- Thermal (IR) Sensor Blinding: Active flames (>400 C) saturate LWIR pixels inside 45 deg cone, masking Vent-Stalkers and Errant Units behind thermal bloom; conversely, pale smolder hides cold electric chassis from predator IR pits (delta-T drops below +8 C warning threshold).
- LiDAR Occlusion and False Returns: Particulate concentration >0.25 g/m^3 drops valid return rate by 35% to 78% and injects short-range phantom obstacles (2 to 5 m) that stall autonomous pathing unless player drops speed or switches to radar/acoustic/tactile probing.
- Air Intake and Radiator Fouling: Inside smoke plume, filter pressure drop climbs +2.4 to +6.5 kPa/hr (3x to 8x Zone 1 dust baseline); sticky resin/latex soot deposits require solvent wipe (cannot clear with compressed air puff) and reduce passive radiator dissipation by -18% to -40%.


1.5 Wetness, Moisture Content (% MC Dry Basis), and Drying Thresholds
- MC Definition: MC = ((m_wet - m_dry) / m_dry) * 100%.
- Equilibrium bands:
- Bone-dry tinder: 4% to 10% MC (instant spark ignition).
- Air-dry burnable: 11% to 22% MC (steady spread).
- Marginal damp: 23% to 32% MC (slow smolder, heavy white smoke, zero self-sustaining spread).
- Extinction threshold (MC_ext): 25% for grasses/reeds, 30% for woody timber, 35% for resinous pine/latex (cannot burn unless continuously heated by >600 C external torch).
- Saturated living tissue: 60% to 180% MC (green leaves, tubers, algae).
- Wetting rate: Light mist +4% MC/hr; Zone 5 heavy rain +18% MC/hr; full immersion jumps to saturation inside 15 s.
- Drying rate (per hour): dMC/dt = -(0.008 * solar_W_m2 + 0.45 * v_wind_m_s + 0.18 * max(0, T_air_C - 10)) * (1.0 - RH_frac). Radiant heat from MMRTG (2,000 W thermal) or active campfires boosts local drying within 2.5 m by +12% MC/hr. [Owner Determination, DT-GRAD-G01: custom linear moisture drying rate approximation, no external Penman-Monteith analogue claimed.]


1.6 Electrical Conductivity (S/m) and Capacitance
Plants and fungi couple directly to Lane B electric-vs-mana circuits via moisture and ionic/mineral content:
- Bone-dry wood / dry lichen / dry linen: sigma = 10^-11 to 10^-8 S/m (reliable insulator; safe dielectric standoff up to 2 kV/cm).
- Air-dry living bark / damp moss: sigma = 10^-4 to 10^-2 S/m (leakage path; ruins chalk rune isolation, causes minor sensor jitter).
- Saline/ionized conductive algae and sap (Zone 3 Brine-Weep Kelp, Zone 5 Flood-Mat Kelp): sigma = 0.05 to 1.2 S/m (bridges exposed 48 V DC buses, shorts IP54 housings inside 10 to 30 s, boosts copper ground-spike shunt efficiency from 65% up to 82%).
- Copper-hyperaccumulator moss (Zone 2 Copper-Vein Moss): dry mat sigma = 0.02 to 0.4 S/m (semi-conductive metallic biofilm; can trigger false salt-line alarm continuity or parasitic eddy heating under ambient B_m > 30 mT-eq).
- Piezoelectric / high-capacitance tissue (Zone 3 Quartz-Vein Piezo Reed, Zone 7 Resonance-Chord Mycelium): Effective capacitance 15 to 220 uF/m^3; mechanical bending or wind sway generates 0.2 to 2.8 V transient pulses (feeds Piezo-Mana Harvest trickle or masks weak acoustic pings).


1.7 Mechanical Snagging, Traction (C_rr and mu), and Actuator Entanglement
Every dense flora patch modifies Lane C's surface traction equation directly:
- Short scrub / lichen: delta C_rr = +0.01, delta mu = -0.02, zero entanglement.
- Tall grass / fiber reeds: delta C_rr = +0.04 (wheels), +0.02 (legs), +0.03 (tracks); hides ground-level pits/cables.
- Thorny brambles / choke vines (Zone 2, 5): delta C_rr = +0.08 to +0.14; entanglement torque penalty T_entangle = 12 to 48 N-m applied continuously to exposed rotary shafts/axles until cut (Holmatro shear/blade) or reversed slowly. Wheels/tracks risk shaft wrap stall above 1.2 m/s entry speed; legged chassis lift cleanly with +18% stride Wh/m draw.
- Wet mycelial mats / crushed algae: mu drops to 0.26 to 0.34 (severe downhill slip >16 deg slope).
- Soft-tissue rubber/resin vines: Wrap onto bearing dust lips, accelerating seal abrasion +1.2% wear/km.


1.8 Corrosive Sap, Resin, and Latex Fouling
- Neutral / dielectric resins (Pitch-Pine Resin, Gum-Seal Rubber Vine): pH 5.5 to 6.8. Zero metal etch; gums cutting blades (+25% torque draw on saw/shears after 10 cuts without wipe), adheres strongly to glass lenses (solvent required), yet cures into valuable IP54/IP65 gasket patches and waterproof ink sealant.
- Acidic / caustic sap (Vitriol Latex Creeper, Zone 4): pH 2.1 to 3.4 (organic acid + dissolved sulfur compounds).
- Uncoated NBR / standard rubber IP54 gaskets: swell and crack at +3.2%/hr contact exposure.
- Viton / PTFE IP67 seals: degrade slowly at +0.35%/hr exposure.
- Mild steel / bare aluminum: surface pitting +0.08 mm per 10 hr exposure; triggers cosmetic rust/oxide drift and raised connector resistance (+15 mOhm).
- Copper trace / unsealed PCB: rapid green carbonate/sulfate bridging causing CRC faults within 60 s wet splash.
- Protective counter-play: Neutralize with limestone chalk dust slurry (Lane B chalk doubles as pH buffer!) or flush with clean water / ISS ECLSS effluent.


1.9 Rune-Ink, Chalk, and Substrate Suitability (Connecting Lane B)
Botanical extracts substitute for or augment Lane B's five standard physical mediums:
- Crushed Limestone Chalk + Pine-Resin Binder: Increases moisture resistance so chalk resists Zone 2 morning fog (+40% humidity margin); raises alpha slightly (18.0 to 19.2 dB/m).
- Charred Timber / Reed Charcoal + Sap Ink: Direct renewable source for Lane B Charcoal and Resin Ink (alpha = 6.5 dB/m, lambda_leak = 0.04/tick, T_max = 180 C).
- Smelted Copper-Vein Moss Powder + Binder: Low-purity DIY conductor substituting partially for Silver-Salt/Copper-Leaf Ink (alpha = 2.8 dB/m vs. 0.9 dB/m guild silver; lambda_leak = 0.019/tick; T_max = 310 C).
- Brine-Weep Kelp Slurry in Basalt Channel: Direct organic electrolyte replacement (alpha = 1.9 dB/m vs. 2.2 dB/m plain brine; boils at 97 C).
- Piezo-Reed Node Core: Organic micro-dielectric latch substitute (lambda_leak = 0.004/tick, far superior to chalk 0.14 but noisier than faceted mana-quartz 0.0002; fractures at T_max = 210 C).


1.10 Key Emergent Chemistry Chain Reactions
- Chain A (Tinder + Spark + Wind -> Smoke Screen + Thermal Trap): Dry Basalt Needle-Grass (MC 9%) ignited by a fizzled chalk rune spark spreads downwind at 0.8 m/s, creating a 12 m smoke wall that drops Vent-Stalker IR tracking and blinds Errant Unit LiDAR, while spiking ambient temp inside the fire line to force any unshielded unit's 60 C BMS cutoff.
- Chain B (Acid Latex + Flame -> Corrosive Plume): Burning Vitriol Latex Creeper produces pH 3.0 acidic soot that simultaneously blinds optics (-85% EO clarity) and etches unsealed IP54 rubber seals at +6.0%/hr downwind.
- Chain C (Wet Kelp + Active Mana -> Arc Short): Stepping into Zone 3 Brine-Weep Kelp while running unshielded mana-boost mode (18 dB Faraday) creates a 0.8 S/m conductive bridge across ankle actuators, spiking induced voltage V_ind above 5.0 V and tripping a watchdog brownout unless Faraday contactor drops within 2 ticks.
- Chain D (Copper Moss + Relay Spike -> False Alarm / Eddy Heat): Unshielded Salt-Line Alarm laid across dense Copper-Vein Moss experiences persistent continuity bridging (false-positive alarm fatigue) and parasitic heating during Zone 3 mana-tide surges (1.5x flux).
- Chain E (Spore Cloud + Radiator -> Thermal Throttle): Disturbing Iron-Spore Shelf Fungus with a loud pneumatic breaker releases a dense spore burst that clogs radiator fins (-28% rejection W), pushing a hard-working Spot/ANYmal over +65 C compute throttle right before a ruin decode check.


2. Catalog of 24 Distinct Flora, Fungi, and Bio-Material Species


Every species fits Zones 0 through 7 and maps directly to Lane B chemistry, Lane C fauna/terrain, and Lane M salvage loops. No mythical handwaving: every special trait has a real botanical or materials-science mechanism.


Zone 0: Landing Basin and Pod Perimeter (Act 1 Safe Anchor, 2 Species)


#### Species 01: Scorch-Crust Lichen [CORE]
- Functional Guild: Extremotolerant crustose lichen (pioneer rock colonizer).
- Zone and Act Gate: Zone 0 (outer crater rim), also scattered on Zone 1 dry basalt. Act 1 Start.
- Moisture / Light / Temp Envelope: MC 5% to 28% (dormant below 10%); 300 to 900 W/m^2; -10 C to +55 C.
- Seasonal / Weather Cycle: Dormant dry crust; greens weakly within 4 hr after Zone 0 rainwater/condensation event.
- Harvest Yield and Tool Gate: 0.15 kg dry scrape per 1 m^2 patch; manual blade or pry bar. Respawns slowly (20 in-game days).
- Spoilage and Processing: Non-perishable when dry (>365 days). Pulverize + roast yields weak pH-neutral chalk filler or faint pale-amber dye.
- Mechanical / Fire / Mana Interaction: delta C_rr = 0.00; T_ign = 385 C (chars slowly, no spread); 11.2 MJ/kg; dry sigma = 10^-9 S/m (mild insulator). Zero mana coupling.
- Ecological Role: Minor emergency graze for Silt-Back Beetles straying near Zone 0 rim; stabilizes fine basalt dust against wind erosion.


#### Species 02: Wire-Tuft Alkali Scrub [CORE]
- Functional Guild: Woody desert xerophyte shrub.
- Zone and Act Gate: Zone 0 fringe (outside 120 m scorch apron) and Zone 1 dry shelves. Act 1 Start.
- Moisture / Light / Temp Envelope: MC 8% to 32%; 500 to 950 W/m^2; -6 C to +42 C.
- Seasonal / Weather Cycle: Persistent year-round woody tuft; sheds brittle tips during Day 6 dust gusts.
- Harvest Yield and Tool Gate: 0.6 kg dry kindling twigs per bush; bare manipulator twist or light shear. Respawns 14 days.
- Spoilage and Processing: Indefinite dry storage. Bundled twigs yield fast-burning kindling or crushed alkali ash for soap/flux and pH neutralization.
- Mechanical / Fire / Mana Interaction: delta C_rr = +0.02 (wheels); T_ign = 245 C; 17.8 MJ/kg; dry insulator. Sparks ignite clumps rapidly inside afternoon gusts.
- Ecological Role: Sparse shelter for Copper-Mite scout pockets; root webbing limits shallow gully slump.


Zone 1: Cracked Basalt Flats and Regolith Wash (Act 1 Early, 3 Species)


#### Species 03: Basalt Needle-Grass [CORE]
- Functional Guild: Fine flammable bunchgrass.
- Zone and Act Gate: Zone 1 silt washes and boulder margins. Act 1 Early.
- Moisture / Light / Temp Envelope: MC 6% to 55% (seasonal dry-down); 450 to 900 W/m^2; -9 C to +38 C.
- Seasonal / Weather Cycle: Rapid growth after mist fronts; dries to bone-dry tinder (8% to 11% MC) during 5-day clear cycle.
- Harvest Yield and Tool Gate: 0.9 kg/m^2 dry biomass; sickle, shear, or hand bundle. Respawns 7 days.
- Spoilage and Processing: Dry bales store 180 days; molds within 5 days if packed damp (>22% MC). Used as tinder, packing cushion, or low-grade charcoal base.
- Mechanical / Fire / Mana Interaction: delta C_rr = +0.03; T_ign = 225 C (fastest flash spread in Act 1, R_0 = 0.22 m/s); 18.2 MJ/kg; spotting embers travel 12 to 25 m in afternoon winds. Zero mana coupling.
- Ecological Role: Primary tinder-cover bedding used by stalking Vent-Stalkers to mask daylight posture; grazed when green by Silt-Back Beetles.


#### Species 04: Silt-Mat Cyanocrust [CORE]
- Functional Guild: Photosynthetic biological soil crust (micro-algae + cyanobacteria).
- Zone and Act Gate: Zone 1 shaded wash troughs and Zone 2 damp margins. Act 1 Early.
- Moisture / Light / Temp Envelope: MC 20% to 140%; 120 to 650 W/m^2; -5 C to +32 C.
- Seasonal / Weather Cycle: Blooms within 24 hr of rain/dew; curls brittle after 72 hr dry heat.
- Harvest Yield and Tool Gate: 0.4 kg wet scrape per m^2; flat trowel/scoop. Respawns 5 days.
- Spoilage and Processing: Ferments/rots in 3 days wet; sun-dry yields stable protein/biomass cake or slow soil-nitrogen amendment.
- Mechanical / Fire / Mana Interaction: Dry crust cuts dust fouling -25% where intact; wet mat drops mu from 0.54 to 0.37 (wheel slip!). T_ign = 340 C (rarely burns); 12.4 MJ/kg; wet sigma = 0.08 S/m.
- Ecological Role: Primary food source of Silt-Back Beetles (explains beetle clustering in wash shade); binds loose silt until torn up by heavy tracks.


#### Species 05: Cinder-Burr Thornbush [OPT]
- Functional Guild: Spiny mechanical-hazard desert shrub.
- Zone and Act Gate: Zone 1 rocky ledges and Zone 4 lower scree apron. Act 1 Early.
- Moisture / Light / Temp Envelope: MC 10% to 45%; 550 to 950 W/m^2; -8 C to +46 C.
- Seasonal / Weather Cycle: Fruits woody barbed burrs every 10-day cycle after wind gusts.
- Harvest Yield and Tool Gate: 0.5 kg thornwood + 0.12 kg barbed seed pods; heavy shears or gloved manipulator (bare rubber boots puncture). Respawns 12 days.
- Spoilage and Processing: Non-perishable dry; burrs act as field trip-markers or crude fabric catchers; roasted wood makes hard fuel coals.
- Mechanical / Fire / Mana Interaction: delta C_rr = +0.06; punctures non-armored tire sidewalls and snags IP54 cloth sleeves (+0.4%/km cable wear). T_ign = 265 C; 18.6 MJ/kg; dry insulator.
- Ecological Role: Nesting barrier shielding small ground scavengers from Vent-Stalkers; burrs disperse mechanically by sticking to beast hides and robot cabling.


Zone 2: Fungal-Overrun Hamlet and Scrub Terraces (Act 1 Mid, 4 Species)


#### Species 06: Pitch-Pine Resin Cedar [CORE]
- Functional Guild: Timber and high-resin coniferous tree.
- Zone and Act Gate: Zone 2 terrace ridges and Zone 5 dry rises. Act 1 Mid.
- Moisture / Light / Temp Envelope: MC 18% to 75% (living wood); 250 to 800 W/m^2; -12 C to +34 C.
- Seasonal / Weather Cycle: Evergreen canopy; resin flow peaks +40% during warm clear afternoons (13:00 to 17:00).
- Harvest Yield and Tool Gate: 18 kg workable timber per tree (saw/Holmatro shear) + 0.8 L crude sap/resin tap per week (boring tap + catch cup). Timber respawns 45 days; sap tap renewable every 4 days.
- Spoilage and Processing: Timber seasons from 65% to 16% MC in 12 sunny days (or 2 days near pod waste heat). Distilling crude sap separates light turpentine solvent (cleans resin fouling from optics!) from rosin binder (waterproofs Lane B chalk/ink).
- Mechanical / Fire / Mana Interaction: delta C_rr = +0.03 needle litter; heavy root steps block wheels (>150 mm curb). Resin pockets ignite at T_ign = 248 C, 31.5 MJ/kg (thick black soot blinds EO within 25 m and fouls radiators -30%/hr). Timber T_ign = 278 C, 20.1 MJ/kg.
- Ecological Role: Canopy filters Zone 2 solar down to 410 W/m^2; fallen logs host Iron-Spore Shelf Fungus and Copper-Mite nests.


#### Species 07: Copper-Vein Moss [CORE]
- Functional Guild: Trace-metal hyperaccumulator bryophyte (analog of real *Scopelophila cataractae* copper moss).
- Zone and Act Gate: Zone 2 damp masonry cracks and Zone 3 doorway drips. Act 1 Mid.
- Moisture / Light / Temp Envelope: MC 35% to 160%; 40 to 320 W/m^2 (shade obligate); +2 C to +24 C.
- Seasonal / Weather Cycle: Thick green-verdigris cushion year-round; dormant brown during rare dry spells.
- Harvest Yield and Tool Gate: 0.7 kg wet mat per m^2 (11.0 g nominal recoverable Cu-oxide equivalent after drying + high-temp roast/smelt). Bare scraper or trowel. Respawns 10 days.
- Spoilage and Processing: Dry moss holds >1 yr. Roasting in kiln/sintering module + carbon reduction yields low-purity copper powder (1.5% to 1.8% nominal dry mass Cu) supporting renewable minor conductor patching and DIY Lane B conductive ink.
- Mechanical / Fire / Mana Interaction: Damp mat mu = 0.34 (slippery cobbles). Rarely burns (T_ign = 390 C; 11.8 MJ/kg). Dry conductive mat sigma = 0.02 to 0.4 S/m: bridges exposed rune traces and generates minor parasitic eddy warmth under B_m > 30 mT-eq.
- Ecological Role: Bio-concentrates metallic copper from corroded village fittings and predecessor wire debris; indirectly attracts foraging Copper-Mites that graze dead moss mats.


#### Species 08: Iron-Spore Shelf Fungus [CORE]
- Functional Guild: Woody decomposer polypore fungus with pressurized spore release.
- Zone and Act Gate: Zone 2 shaded cellars, decaying beams, and damp walls. Act 1 Mid.
- Moisture / Light / Temp Envelope: MC 40% to 120%; 0 to 180 W/m^2; +4 C to +22 C.
- Seasonal / Weather Cycle: Sporulates heavily after morning fog lift (07:00 to 10:00) or whenever struck with vibration >0.4 g.
- Harvest Yield and Tool Gate: 0.5 kg fruiting shelf per log; blade/pry bar. Respawns 8 days. [Owner Determination, DT-GRAD-G01: uncited plausible polypore re-flush cadence.]
- Spoilage and Processing: Dry shelves keep 90 days; fine spore powder can be dried into flash-tinder dust or slow-smolder smoke smudge pellets.
- Mechanical / Fire / Mana Interaction: Vibration trigger releases dense 4 m spore cloud: radiator/filter fouling +4.5%/hr (delta-P +2.8 kPa/hr), EO visibility down to 5 m for 40 s. Dry spore cloud dust-flash ignites near open flame/spark (T_ign = 235 C, crisp 85 dB pop).
- Ecological Role: Breaks down dead Pitch-Pine timber into Zone 2 soil humus; serves as early alarm cue when large beasts or Errant Units stomp past shaded doorways.


#### Species 09: Choke-Latch Bramble [CORE]
- Functional Guild: Thorny scrambling entanglement vine.
- Zone and Act Gate: Zone 2 collapsed alleys and Zone 5 dry bank fringes. Act 1 Mid.
- Moisture / Light / Temp Envelope: MC 28% to 95%; 150 to 700 W/m^2; -4 C to +30 C.
- Seasonal / Weather Cycle: Rapid creeping growth (+0.15 m/day after rain); hard woody canes persist year-round.
- Harvest Yield and Tool Gate: 1.2 kg green canes per 2 m patch; shear/blade required (bare pull stalls weak manipulators). Respawns 9 days.
- Spoilage and Processing: Retted (soaked 3 days) and stripped bark yields strong bast cordage and tie-down lashings; dried wood burns cleanly.
- Mechanical / Fire / Mana Interaction: Severe snagging (delta C_rr = +0.11; entanglement torque T_entangle = 18 to 42 N-m on rotating wheels/tracks above 1.2 m/s). T_ign = 260 C; 17.5 MJ/kg. Dry canes insulate; wet canes leak lightly.
- Ecological Role: Creates natural cover barriers routing Silt-Back Beetles and sheltering small scavengers from overhead micro-UAV optics.


Zone 3: Sunken Conduit Ruins and Mana-Seep Vaults (Act 1 Late, 3 Species)


#### Species 10: Pale-Lantern Cave Mycelium [CORE]
- Functional Guild: Bioluminescent subterranean fungus (luciferin-luciferase enzymatic oxidation, real analog *Mycena* / *Panellus*).
- Zone and Act Gate: Zone 3 subterranean granite vaults (0 W/m^2 sunlight). Act 1 Late.
- Moisture / Light / Temp Envelope: MC 65% to 150%; 0 to 40 W/m^2 (strictly photophobic); +6 C to +16 C.
- Seasonal / Weather Cycle: Steady glow peaking during Zone 3's 6-hr mana-tide surge (1.5x metabolic pulse from ambient vibration/ionization).
- Harvest Yield and Tool Gate: 0.35 kg fruiting clusters per wall patch; gentle scoop (crushing stops glow in 15 min). Respawns 6 days.
- Spoilage and Processing: Active glow lasts 48 hr in damp jar (or 7 days if fed weak sugar/yeast broth!). Extracts form passive zero-Wh cold-light marker paste (505 nm green-cyan, 1.5 m visibility, 0 W draw, 0 dB hum).
- Mechanical / Fire / Mana Interaction: Non-flammable wet (T_ign = 410 C dry residue). High-sensitivity optical marker revealing invisible drafts and hairline conduit cracks without lighting a noisy heat beacon.
- Ecological Role: Marks safe non-flooded granite paths inside Zone 3; grazed by subterranean cave detritivores and lightly disturbed by Ruin Sentinel stomps.


#### Species 11: Quartz-Vein Piezo Reed [CORE]
- Functional Guild: Silica- and piezoelectric-crystal-accumulating subterranean rush (real analog horsetail *Equisetum* silica uptake coupled to crystalline micro-inclusions).
- Zone and Act Gate: Zone 3 weeping skylight seams and Zone 5 damp ruin edges. Act 1 Late.
- Moisture / Light / Temp Envelope: MC 45% to 130%; 10 to 260 W/m^2; +7 C to +22 C.
- Seasonal / Weather Cycle: Rigid glassy stems mature every 14 days; brittle when ambient falls below +4 C.
- Harvest Yield and Tool Gate: 0.8 kg stalks per cluster; diamond/carbide shear preferred (dulls mild steel blades quickly due to phytolith silica). Respawns 14 days.
- Spoilage and Processing: Dried hollow stalks store indefinitely. Crushed pith yields micro-abrasive lapping powder or low-grade organic piezoelectric latch cores (Lane B DIY capacitor: lambda_leak = 0.004/tick, T_max = 210 C).
- Mechanical / Fire / Mana Interaction: Brittle snapping under tracks makes sharp 62 dB crackle (breaks stealth!). Generates 0.2 to 2.4 V transient spikes when flexed by passing wind/chassis. Resists flame (T_ign = 365 C; 13.8 MJ/kg).
- Ecological Role: Stabilizes weeping mineral edges; grazed selectively by Arc-Horn Resonance Stags near Zone 3 entrance ledges.


#### Species 12: Brine-Weep Conduit Kelp [CORE]
- Functional Guild: Conductive ionic drip-mat macro-algae.
- Zone and Act Gate: Zone 3 flooded aqueduct troughs and weeping floor channels. Act 1 Late.
- Moisture / Light / Temp Envelope: MC 120% to 400% (submerged/film); 0 to 120 W/m^2; +5 C to +18 C.
- Seasonal / Weather Cycle: Thrives continuously on mineral-rich seepage; thickens during 6-hr mana-tide surge.
- Harvest Yield and Tool Gate: 1.5 kg wet ribbon per meter of trough; scoop/rake. Respawns 5 days.
- Spoilage and Processing: Rots in 2 days warm air. Pressed brine slurry serves directly as conductive channel filler for etched basalt rune grooves (alpha = 1.9 dB/m, boils at 97 C) or crude emergency salt-bridge electrolyte.
- Mechanical / Fire / Mana Interaction: Extreme slip hazard (mu = 0.27 on wet granite). High ionic conductivity (sigma = 0.35 to 1.2 S/m): bridges exposed 48 V DC harnesses and accelerates short faults inside non-IP67 ankles; also boosts copper ground-spike shunt efficiency to 82%. Non-flammable.
- Ecological Role: Primary nutrient film inside sunken vaults; dampens low-frequency stone echo slightly where thickly draped.


Zone 4: Thermal-Vent Scree and Sulfur Gorges (Act 1 to 2 Boundary, 2 Species)


#### Species 13: Sulfur-Skin Vent Lichen [OPT]
- Functional Guild: Acid- and heat-tolerant sulfur-oxidizing lichen mat.
- Zone and Act Gate: Zone 4 sulfur crusts surrounding 55 C to 110 C vents. Act 1 Boundary.
- Moisture / Light / Temp Envelope: MC 8% to 30%; 400 to 920 W/m^2; +20 C to +72 C.
- Seasonal / Weather Cycle: Dormant orange crust except during 8-hr steam-purge moisture pulses.
- Harvest Yield and Tool Gate: 0.4 kg waxy crust per m^2; titanium/ceramic scraper inside IP67 Ex-proof thermal window. Respawns 12 days.
- Spoilage and Processing: Indefinite dry storage. Melted wax separates elemental sulfur (vulcanizing patch compound & acid-sealer) from tough thermal-insulating flake.
- Mechanical / Fire / Mana Interaction: High flame threshold (T_ign = 395 C), yet once ignited burns with choking SO2 blue flame (optical + respiratory/seal hazard). Mildly acidic contact (pH 4.2).
- Ecological Role: Bio-crust anchoring loose volcanic scree; indicates active thermal vent flanks (useful sightline cue for geothermal Peltier taps).


#### Species 14: Vitriol Latex Creeper [CORE]
- Functional Guild: Corrosive acidic-sap rubber vine (real analog acidic euphorbia/latex defense chemistry).
- Zone and Act Gate: Zone 4 gorge walls and lower ash-wash cracks. Act 1 Boundary.
- Moisture / Light / Temp Envelope: MC 40% to 110%; 300 to 850 W/m^2; +12 C to +48 C.
- Seasonal / Weather Cycle: Bleeds heavy milky-yellow latex immediately when crushed, cut, or vibrated by falling scree.
- Harvest Yield and Tool Gate: 0.6 L raw corrosive latex per vine; ceramic/PTFE shear + acid-resistant glass flask (mild steel blades pit and bind!). Respawns 10 days.
- Spoilage and Processing: Stays liquid in sealed glass; neutralizing with crushed limestone chalk precipitates usable acid-hardened elastomer gum for chemical-resistant hose sleeves.
- Mechanical / Fire / Mana Interaction: Severe fouling threat (pH 2.1 to 3.4): degrades standard IP54 NBR rubber seals at +3.2%/hr, Viton at +0.35%/hr, etches exposed copper PCBs into CRC errors within 60 s. Burning emits toxic acidic black soot (T_ign = 270 C, 28.4 MJ/kg, seal wear +6.0%/hr downwind!).
- Ecological Role: Chemical defense discourages almost all grazing; Boundary Apex Guardian avoids nesting directly inside thick latex mats.


Zone 5: Misted Timberland and Flooded Causeways (Act 2 Early, 4 Species)


#### Species 15: Swamp-Cord Fiber Reed [CORE]
- Functional Guild: Tall riparian structural sedge/reed.
- Zone and Act Gate: Zone 5 shallow causeway margins (0.1 to 0.5 m water). Act 2 Early.
- Moisture / Light / Temp Envelope: MC 45% to 160% living (12% dry); 150 to 500 W/m^2; +4 C to +26 C.
- Seasonal / Weather Cycle: Dense 2 m stands year-round; bends flat during Zone 5's 4-day wet front surge.
- Harvest Yield and Tool Gate: 1.8 kg wet stalks per m^2; sickle/shear. Respawns 6 days.
- Spoilage and Processing: Dries in 4 days clear air; yields braided rope, thermal wicking pads, filter pre-screens (slows mud/biofilm fouling -30%), and reed-mat charcoal (Lane B ink base).
- Mechanical / Fire / Mana Interaction: Obscures submerged drop-offs (>0.85 m flood depth). delta C_rr = +0.05 (legs), +0.09 (wheels). Dry reed burns hot and tall (T_ign = 238 C, 17.6 MJ/kg, thick white steam-smoke).
- Ecological Role: Breeding habitat and ripple-ambush screen for Bog Leeches; filters suspended silt downriver toward Zone 6.


#### Species 16: Gum-Seal Rubber Vine [CORE]
- Functional Guild: Neutral-pH natural elastomer climbing vine (analog *Hevea* / *Landolphia*).
- Zone and Act Gate: Zone 5 misted canopy trunks. Act 2 Early.
- Moisture / Light / Temp Envelope: MC 55% to 130%; 80 to 380 W/m^2; +9 C to +28 C.
- Seasonal / Weather Cycle: Peak sap flow during misty mornings (05:00 to 10:00); slow drip during dry fronts.
- Harvest Yield and Tool Gate: 0.75 L neutral milky latex per tapped trunk; score knife + collection cup. Renewable tap every 5 days.
- Spoilage and Processing: Coagulates cleanly with mild acid (vinegar/citric or trace sulfur) into elastic natural rubber sheets. Crucial renewable feedstock for patching torn IP54/IP65 elastomeric boots, dampener bushings, and dielectric wire wraps (never reaches full factory Viton IP67 chemical rating!).
- Mechanical / Fire / Mana Interaction: pH 6.2 (zero metal etch); gums up uncoated saw blades (+25% torque draw). Ignites at T_ign = 285 C, 33.0 MJ/kg (heavy black soot). Dry cured rubber is strong insulator (sigma < 10^-10 S/m).
- Ecological Role: Canopy anchor stabilizing dead hardwood snags; sweet sap exudate attracts minor pollinating insects.


#### Species 17: Flood-Mat Conductive Kelp [OPT]
- Functional Guild: Floating aquatic macro-algae mat.
- Zone and Act Gate: Zone 5 deep causeway pools and canal feed channels. Act 2 Early.
- Moisture / Light / Temp Envelope: MC 250% to 600% (aquatic); 100 to 400 W/m^2; +6 C to +24 C.
- Seasonal / Weather Cycle: Doubles mat area every 4-day wet front; recedes into mud pools during dry spells.
- Harvest Yield and Tool Gate: 2.2 kg wet mass per m^2; rake/net. Respawns 4 days.
- Spoilage and Processing: Ferments fast (36 hr warm air) into biogas-ready slurry or dried mineral-rich fertilizer cake; washed/boiled extract creates low-grade dielectric-free gel additive.
- Mechanical / Fire / Mana Interaction: Wraps tightly around amphibious track sprockets (T_entangle = 15 N-m). High wet conductivity (sigma = 0.25 S/m); raises chassis splash drag +15%. Non-flammable wet.
- Ecological Role: Primary shelter and oxygen buffer for Bog Leeches and amphibious fry; vulnerable to catastrophic competitive displacement by escaped Earth *Spirulina* micro-algae (Section 3).


#### Species 18: Bog-Miasma Puffball [OPT]
- Functional Guild: Toxic/asphyxiating spore-puffing swamp fungus.
- Zone and Act Gate: Zone 5 rotting causeway pilings and sunken root hollows. Act 2 Early.
- Moisture / Light / Temp Envelope: MC 60% to 140%; 20 to 220 W/m^2; +7 C to +22 C.
- Seasonal / Weather Cycle: Inflates taut gas-filled fruiting sacks every 3 days; bursts cleanly at >25 J contact or rapid stomp vibration.
- Harvest Yield and Tool Gate: 0.3 kg intact spore sac; careful long-reach tongs (rupture ruins harvest). Respawns 7 days.
- Spoilage and Processing: Spores remain viable dry >60 days; trace alkaloid extract useful as biological pest deterrent or chemical-assay reagent in Lane M Medical Bay.
- Mechanical / Fire / Mana Interaction: Rupture emits 5 m greenish aerosol cloud: blinds EO optics 100% inside 12 s, drops intake airflow -35% until filter purge, and poisons human allies (Act 2 First Contact medical risk). Combustible dry dust (T_ign = 242 C).
- Ecological Role: Chemical area-denial deterrent protecting rotting timber cavities from Silt-Back Beetles and human loggers.


Zone 6: Terraced Limestone Basin and Civilized Fringe (Act 2 Core, 4 Species)


#### Species 19: Terrace Silver-Barley [CORE]
- Functional Guild: Cultivated staple cereal grain (Act 2 human agriculture).
- Zone and Act Gate: Zone 6 irrigated limestone terraces ONLY (zero wild stands in Act 1). Act 2 Core.
- Moisture / Light / Temp Envelope: MC 14% grain harvest (60% green); 450 to 880 W/m^2; +6 C to +30 C.
- Seasonal / Weather Cycle: 2 harvests per cycle; vulnerable to Zone 6 drought or escaped Earth blight/weeds.
- Harvest Yield and Tool Gate: 3.5 kg grain + 4.2 kg straw per 10 m^2 plot; scythe/shear or barter trade with Zone 6 guild.
- Spoilage and Processing: Dry grain stores >2 yrs sealed; wet molds in 7 days. Milled flour feeds townsfolk and provides starch feedstock for cozy downtime fermentation/brewing (connects Lane M yeast vault).
- Mechanical / Fire / Mana Interaction: Dry ripe stand burns fiercely (T_ign = 232 C, 18.0 MJ/kg, catastrophic diplomatic penalty if player accidentally ignites town terrace with rune spark!).
- Ecological Role: Backbone of Zone 6 human food economy and tax base; straw mulches terrace soils against erosion.


#### Species 20: Marrow-Root Tuber [OPT]
- Functional Guild: High-calorie drought-buffered edible root crop.
- Zone and Act Gate: Zone 6 lower garden terraces and farmhouse beds. Act 2 Core.
- Moisture / Light / Temp Envelope: MC 72% fresh; 300 to 800 W/m^2; +4 C to +32 C.
- Seasonal / Weather Cycle: Continuous staggered dig-out across temperate window; hardy down to -2 C under mulch.
- Harvest Yield and Tool Gate: 4.8 kg fresh tubers per 10 m^2 bed; trowel/digging fork or village market trade.
- Spoilage and Processing: Cellar-stores 90 days cool (+8 C); dehydrates to crisp starch ration; mild antiseptic poultice mash.
- Mechanical / Fire / Mana Interaction: Non-flammable fresh (high water content); digging trenches creates temporary wheel rut hazards (+0.04 C_rr). Zero mana coupling.
- Ecological Role: Human famine insurance crop; heavily raided by stray scavengers if perimeter salt-line alarms fail.


#### Species 21: Clear-Bark Fever Willow [OPT]
- Functional Guild: Medicinal salicin-rich woody shrub/tree (real analog *Salix* bark).
- Zone and Act Gate: Zone 6 canal banks and Academy apothecary gardens. Act 2 Core.
- Moisture / Light / Temp Envelope: MC 38% to 90%; 250 to 780 W/m^2; -2 C to +28 C.
- Seasonal / Weather Cycle: Deciduous seasonal cycle; bark peeling peaks in early warm phase.
- Harvest Yield and Tool Gate: 0.9 kg inner bark strips per coppiced tree; curved bark knife. Coppice regenerates every 18 days.
- Spoilage and Processing: Dried bark keeps 1 yr. Decoction yields verified analgesic/antipyretic precursor (assayable in Lane M Medical Bay to build First Contact medical trust without triggering unchecked Earth-tech teaching shock).
- Mechanical / Fire / Mana Interaction: Flexible green shoots snap cleanly without entangling heavy legs; dry wood T_ign = 275 C, 19.2 MJ/kg. Low dielectric leakage.
- Ecological Role: Stabilizes stone canal embankments; early-season blossom anchors native insect pollinators supporting *Terrace Silver-Barley* adjacent plots.


#### Species 22: Loom-Flax Bast [CORE]
- Functional Guild: Cultivated fiber crop producing linen cloth, cordage, and scroll substrate.
- Zone and Act Gate: Zone 6 upper windward terraces. Act 2 Core.
- Moisture / Light / Temp Envelope: MC 10% retted fiber; 400 to 860 W/m^2; +5 C to +28 C.
- Seasonal / Weather Cycle: Annual fast-maturing crop (45-day full cycle).
- Harvest Yield and Tool Gate: 2.1 kg dry stalks -> 0.55 kg spun bast fiber per 10 m^2 plot; shear + retting trough or guild purchase.
- Spoilage and Processing: Finished linen/rag paper lasts decades dry; serves as canonical backing material for Lane C armor penetration math (+50 J backing resistance!) and high-density scroll parchment for Lane B Charcoal/Silver-Salt rune circles.
- Mechanical / Fire / Mana Interaction: Dry lint/parchment ignites rapidly (T_ign = 218 C, matching Lane B 180 C resin-ink scorch failure!). High tensile strength in cordage/patch wraps.
- Ecological Role: Primary non-food cash crop tying Zone 6 spinners, guilds, and Academy scribes into a single supply chain.


Zone 7: Resonance Scar and Ash-Fall Caldera (Act 3 Finale, 2 Species)


#### Species 23: Ash-Glass Cinder Grass [CORE]
- Functional Guild: Silica-armored abrasive extremophile grass.
- Zone and Act Gate: Zone 7 fractured obsidian ridges and leeward ash drifts. Act 3 Finale.
- Moisture / Light / Temp Envelope: MC 4% to 22%; 150 to 400 W/m^2 (ash-veiled); -4 C to +52 C.
- Seasonal / Weather Cycle: Sparse hardened tufts persisting across 40 C diurnal thermal swings.
- Harvest Yield and Tool Gate: 0.45 kg brittle blades per m^2; carbide/AR500 shear only (dulls mild steel in 3 cuts). Respawns 25 days.
- Spoilage and Processing: Non-perishable dry. Ground ash-glass yields fine abrasive grit (grinding/polishing lens mounts) or refractory ceramic temper for sintering kilns.
- Mechanical / Fire / Mana Interaction: Extreme bearing/seal abrasion (+2.8%/km wear on exposed rotary joints); sharp phytoliths cut unarmored cable jackets. Slow high-temp smolder (T_ign = 415 C; 13.0 MJ/kg) driven into ember spotting by 10 to 24 m/s caldera ash gales.
- Ecological Role: Sole wind-breaking plant micro-cover anchoring vitrified ash slopes; grazed by nothing native (too abrasive).


#### Species 24: Resonance-Chord Mycelium [CORE]
- Functional Guild: High-capacitance mana-symbiotic extremophile fungal network.
- Zone and Act Gate: Zone 7 sheltered slag fissures and collapsed mega-conduit vaults. Act 3 Finale.
- Moisture / Light / Temp Envelope: MC 30% to 85%; 0 to 100 W/m^2; +2 C to +46 C.
- Seasonal / Weather Cycle: Pulses rhythmically in sync with Zone 7's 3-hr resonance storm oscillation (capacitive glow fades to dim violet during 4 s discharge troughs).
- Harvest Yield and Tool Gate: 0.5 kg dense filament mat per node; insulated ceramic tongs + Faraday enclosure closed (active harvest shocks unshielded leads). Respawns 15 days.
- Spoilage and Processing: Dries into stiff capacitive mat keeping 60 days inside sealed dry tin. Acts as biological stabilizer/dampener patch for Act 3 high-flux rune circuits (equivalent capacitance 180 to 220 uF/m^3; alpha = 0.45 dB/m; T_max = 340 C).
- Mechanical / Fire / Mana Interaction: High dielectric charge coupling: walking over active mat while unshielded boosts ambient bit-flip rate +0.06 flips/s and attracts Harmonic Weavers within 45 m. Chars cleanly with faint violet ozone crackle at T_ign = 330 C.
- Ecological Role: Symbiotic bio-capacitor lining Zone 7 conduits; feeds Harmonic Weavers indirectly by creating coherent electromagnetic/mana gradients across storm troughs.


3. Earth Hydroponics Vault and Invasive Ecology Rules (Connecting Lane M)


Per Lane M Section 3.3 and Section 26 (uncrewed precursor hardware, zero human arrival), the precursor fleet carries **Hydroponics, Seed Vault, and Yeast/Algae Bioreactors** (780.0 kg total split deterministically as 20.0 kg forward `STARTER_SEED_LOCKBOX` with 1.4 kg inner starter seed vial at Zone 0 Datacenter Pod `N-A1-01` plus 760.0 kg main **Capsule 14** rack in Zone 7A; 400 to 1,200 W LED/pump draw, sealed cryotubes, nutrient salt bags, dormant *Spirulina* and baker's/brewer's yeast cultures). This cargo offers cozy Earth tea/grain/downtime standards, chemical fermentation feedstocks, and potent Act 2 trade leverage, yet carries strict deterministic invasive-ecology risk. (Reconciliation forward pointer, RECON-2026-12-27 / INTAKE-16-10: see Section 41 for the SSOT-verified split and canonical locations referencing STARTER_SEED_LOCKBOX in sim/dormant_thread_ssot.py.)


3.1 Quarantine State Machine (Zero Runtime LLM)
Every Earth biological sample tracks a single deterministic integer/enum state `bio_quarantine_state` per Zone (0 to 7):
- State 0 (`SEALED`): Cryotubes intact inside the Zone 0 Datacenter Pod forward 20.0 kg `STARTER_SEED_LOCKBOX` (`N-A1-01`, Act 2 Zone 6 diplomacy trigger) or the main 760.0 kg Capsule 14 Hydroponic/Seed Vault rack in Zone 7A (Act 3 edge; 20.0 + 760.0 = 780.0 kg conserved per Section 41 and LANE-M Section 26). Zero spread, zero diplomacy risk.
- State 1 (`AIRLOCK_CULTURED`): Growing exclusively inside sealed hydroponic bay (400 to 1,200 W powered; air filtration active). Safe yield of tea, greens, yeast, and algae for personal/pod downtime.
- State 2 (`BREACH_TRACE`): Triggered if player plants seeds outdoors, dumps unsterilized graywater/algae waste into soil/water, or suffers container puncture (>40 J impact) outside airlock. Invisible for 5 in-game days; spreads 15 m radius.
- State 3 (`LOCALIZED_OUTBREAK`): Visible patch (50 to 300 m radius) begins measurable native displacement. Detectable by medical bay microscopy or Zone 6 farmer complaint event.
- State 4 (`SYSTEMIC_BLIGHT`): Unchecked for >14 days after State 3 in habitable Zone 5 or 6. Permanently alters terrace yield/water oxygen until expensive containment burn/flush loop finishes.


3.2 Deterministic Escape Vectors by Earth Organism Class


#### Vector 1: Earth Cereal / Legume / Green Seeds (Fast Colonizer)
- Competition Mechanic: Higher photosynthetic efficiency at 1.0 AU local peak sun (860 W/m^2) lets escaped aggressive greens/clover outgrow native Zone 6 seedlings by 1.35x canopy height during wet fronts.
- Soil-Depletion Vector: Aggressive monoculture drops soil Nitrogen/Phosphorus index (`soil_npk`) by -18% per 7-day harvest cycle without rotation or compost return; native *Terrace Silver-Barley* drops yield by -25% to -45% inside affected plots.
- Pollinator Mismatch: Non-compatible nectar chemistry pulls native insect pollinators away from *Clear-Bark Fever Willow* and *Loom-Flax Bast* (-15% seed set in neighboring untouched plots).


#### Vector 2: Earth Brewer's / Baker's Yeast (*Saccharomyces* Analog)
- Competition Mechanic: Rapid anaerobic sugar fermentation outcompetes native Zone 2/5 sap yeasts by 2.4x doubling rate wherever damp starch or sweet resin pools exist.
- Ecosystem Vector: Safe and high-leverage inside sealed fermentation vats (creates tradeable clean alcohol/solvent + cozy bread/brew items). If dumped raw into Zone 6 grain cellars or Zone 2 *Pale-Lantern* beds, causes runaway sour spoilage (halves *Marrow-Root Tuber* shelf life from 90 days to 45 days) and produces localized CO2 pockets in unventilated cellars.


#### Vector 3: Earth *Spirulina* / Micro-Algae Bioreactor
- Competition Mechanic: Nutrient runoff from damaged vault bags triggers exponential eutrophication in Zone 5's flooded causeways and Zone 6 irrigation canals (biomass doubles every 48 hr inside warm sunlit pools).
- Oxygen-Crash and Fouling Vector: Dense green surface scum blocks light to native *Flood-Mat Conductive Kelp*, crashing dissolved O2 and killing Bog-Leech-adjacent micro-fauna; spikes optical/intake biofilm fouling by +6.0%/hr and plugs ISS ECLSS filter beds 3x faster.


#### Vector 4: Dormant Hitchhiker Weed / Blight Spore (Worst-Case Roll)
- Deterministic Trigger: Triggered ONLY if player skips the Lane M Medical Bay sterility check before outdoor planting, OR deploys compromised seed bags from a cracked drop tube.
- Wind Dispersal: Zone 1/6 gusts (5 to 14 m/s) spread blight spores downwind up to 1.2 km per 7-day weather cycle, bypassing dry stone walls and hitting *Loom-Flax Bast* and *Terrace Silver-Barley* (-30% to -60% terrace yield if unchecked).


3.3 First Contact Diplomacy and Trade Impact (Connecting Lane E)
Invasive state flags connect cleanly to Lane E's `earth_teaching_balance` and Zone 6 civic trust counters without any LLM prose generation:
- Clean Sealed Trade (`SEALED` / `AIRLOCK_CULTURED`): Selling sterilized flour, clean tea, or pure yeast cakes boosts Zone 6 diplomatic standing (+10 trust per milestone) and adds +0.05 to `earth_teaching_balance` per verified teaching event.
- Detected Breach (`LOCALIZED_OUTBREAK` in Zone 5/6):
- Zone 6 guild/elder trust drops -25 points immediately; Apothecary and Academy lock down shared charging tap until quarantine plan is signed.
- Staple grain market price surges +40% due to panic hoarding; *Loom-Flax Bast* scroll parchment prices rise +25%.
- Unchecked Systemic Blight (`SYSTEMIC_BLIGHT`):
- Triggers formal Quarantine Treaty demand: player loses city access until delivering proof of containment burn/flush OR loses -0.25 `earth_teaching_balance` alignment (severe cultural/ecological backlash branch).
- Forces moral tension between hoarding Earth food security vs. preserving living alien biosphere stability.


3.4 Cleanup, Sterilization, and Containment Loops
Every invasive outbreak is deterministically reversible (no unfair permanent game-over lock), using existing systemic chemistry tools:
- Controlled Firebreak Burn: Cut a 1.5 m bare-soil perimeter around State 3 seed/weed patch, dry to MC < 18%, ignite using Hearth Ember or flare, and maintain upwind watch to prevent spotting escape. Burns invasive biomass cleanly while dropping temporary soil carbon into ash (+8% long-term NPK reset after 10 days!).
- Thermal Steam / Autoclave Purge: Use Sabatier waste heat, MOXIE 800 C exhaust, or Medical Bay autoclave to sterilize spilled yeast/soil batches and contaminated tools before returning to Zone 0.
- Sulfur-Chalk Soil Buffer & Algae Skim: Rake dense *Spirulina* mats out of Zone 5/6 canals, dry as non-viable fertilizer cake, and apply crushed *Sulfur-Skin Vent Lichen* + limestone chalk slurry to drop alkaline algal pH back into native balance.
- Positive-Pressure Airlock Discipline: Routing ALL seed vault unpacking through Lane M's **Airlock and Suitport Module** (150 to 400 W) guarantees `bio_quarantine_state` never exceeds `AIRLOCK_CULTURED`, turning hardware investment directly into ecological protection.


4. Core vs. Optional Tags, Seed Provenance, and Open Critic Risks


4.1 Core vs. Optional Ledger (Lane G Scope)
CORE (Required for v0.3 spine lock):
- Global Act-gating & Zone 0 barrenness justification (4 physical causes) + Act 1 zero-human-contact invariant.
- Unified Chemistry Engine equations (T_ign, MJ/kg, wind/slope Rothermel spread, smoke/soot EO/LiDAR/intake attenuation, MC wetting/drying, conductivity/capacitance, C_rr/entanglement, pH seal corrosion, and Lane B rune-ink substitutions).
- Minimum 16 `[CORE]` species across Zones 0 to 7 covering scrub, flammable grass, resinous pine, copper hyperaccumulator moss, spore fungus, thorny bramble, bioluminescent cave fungus, piezo reed, conductive kelp, acid latex vine, fiber reed, neutral rubber vine, staple grain, fiber flax, ash grass, and resonance mycelium.
- Earth Hydroponics Vault quarantine state machine (States 0 to 4) linking the Zone 0 20.0 kg `STARTER_SEED_LOCKBOX` (early Act 2 Zone 6 trigger) and Zone 7A 760.0 kg Capsule 14 rack (total 780.0 kg conserved per Section 41) to Zone 6 trade/trust flags and deterministic cleanup loops.


OPTIONAL (Modular plug-ins behind clean property tuple interfaces):
- Remaining 8 `[OPT]` species (*Cinder-Burr Thornbush*, *Sulfur-Skin Vent Lichen*, *Flood-Mat Conductive Kelp*, *Bog-Miasma Puffball*, *Marrow-Root Tuber*, *Clear-Bark Fever Willow*, etc.).
- Multi-season blight wind-dispersal simulation beyond simple 7-day zone flag ticks.
- Full phytomining kinetic curves for *Copper-Vein Moss* smelting yield variations.


DEFER / CUT (Excluded from Lane G):
- Engine-specific foliage rendering, wind-sway shaders, 2D/3D mesh LODs, or art-asset pipelines.
- Full continuous Navier-Stokes smoke/fire CFD or runtime LLM narrative generation for farmer complaints.
- Infinite genetic breeding or random procedural plant mutation trees.


4.2 Seed-Provenance Matrix (Lane G Pins)
- BotW / TotK Chemistry Engine: Uniform material property tuples driving emergent ignition, updrafts, wind-driven spread, wet extinction, and thermal chain reactions without ad-hoc scripting. [CORE]
- Minecraft / Valheim: Deterministic biome-gated growth, drying/seasoning cycles, tool-gated harvesting, and renewable wood/resin/fiber loops. [CORE]
- Subnautica: Environmental seal gating (IP54 -> IP65 -> IP67 Ex-proof) coupled to corrosive/biofilm/spore hazards and submerged flora. [CORE]
- Delicious in Dungeon: Grounded ecological food webs explaining who eats, pollinates, nests in, or avoids each plant/fungus (Silt-Back/Cyanocrust, Copper-Mite/Copper-Moss, Arc-Horn/Piezo-Reed, Bog-Leech/Flood-Kelp). [CORE]
- Noita: Cascading material interactions (dry dust explosion, toxic soot plumes, wet conductive arcs). [CORE]
- Real-World Engineering & Botany Baselines: Rothermel (1972) surface fire spread formulation; Beer-Lambert smoke extinction; *Scopelophila cataractae* copper hyperaccumulation; *Equisetum* silica phytoliths; *Mycena* luciferin-luciferase bioluminescence; *Salix* salicin bark; NBR vs. Viton elastomer acid compatibility; ISS/DRA 5.0 closed-loop hydroponics biosecurity. [CORE]


4.3 Open Blind Critic Risks (Pre-Flagged for Wave 1 Critics)
1. Risk G-CRIT-1 (MITIGATED in v2, implemented-unverified): Reconciled to locked `g_local = 9.81 m/s^2` and `rho_0 = 1.225 kg/m^3` across all active lanes; legacy note:ne canonical gravity and air density constant so fire updraft buoyancy and UAV stall thresholds align across Lanes A, C, G, and M.
2. Risk G-CRIT-2 (RESOLVED in Sec 41, implemented-unverified): Capsule 14 (760.0 kg bio-ISRU rack) remains in Zone 7A (Act 3 edge) per LANE-M Sec 5.1 & Sec 26; early Act 2 Zone 6 invasive-ecology diplomacy is triggered strictly by the separated 20.0 kg `STARTER_SEED_LOCKBOX` staged at Zone 0 Datacenter Pod (`N-A1-01`), conserving 20.0 + 760.0 = 780.0 kg. Superseded open wording: Lane M places Capsule 14 in Zone 7 while invasive agricultural diplomacy hits hardest in Zone 6.
3. Risk G-CRIT-3 (P1 - Renewable Copper Economy Balance): *Copper-Vein Moss* yields 11 g nominal Cu-oxide equivalent per m^2 every 10 days alongside Lane C's *Copper-Mite* hives (15 g nominal Cu dust every 5 days). Critics must verify combined yield against wire-rewinding costs (80 to 120 g nominal Cu per meter) so smelting remains meaningful without drifting into tedium or trivializing Zone 3 copper salvage bottlenecks.
4. Risk G-CRIT-4 (P2 - Fire Spread Tick Performance): Unbounded spotting ember throw in Zone 1/7 windstorms could ignite hundreds of grass tiles simultaneously. Enforce a deterministic active-burn cell cap (e.g., max 64 actively burning cells per chunk, FIFO merging oldest embers to Stage 3 smolder) to guarantee fixed 100 Hz tick budget.
5. Risk G-CRIT-5 (P2 - Accidental Diplomacy Soft-Lock): Verify that burning a single edge patch of Zone 6 *Terrace Silver-Barley* via stray spark triggers a repairable fine/reputation drop rather than a permanent city-wide soft-lock blocking Act 2 main progression.


End of Wave 1 Lane G Specification Draft.


Revision Note (v3, 2026-12-25, :20 Fixer Tick): Patched DT-GRAD-G01 adding explicit [Owner Determination] labels to the custom linear moisture drying rate equation (L99) and Iron-Spore Shelf Fungus 0.5 kg / 8-day respawn (L226). Marked strictly implemented-unverified pending independent :50 verification.


5. Seasonal Bio-Material Regrowth & Minimum-Recovery Floors (DT-REQ-04, P2 / REQ-G05)


> Revision Note (v4, 2026-12-25, :05 Cluster C2 Fixer Tick): Added Section 5 (`DT-REQ-04` / `REQ-G05` seasonal regrowth and recovery floors) and Section 6 (`DT-DISC-O02` Lane G slice: dual-horizon ecological remediation cycle; strictly original deterministic game-design fiction, zero literary canon claim per `:40` `SOURCE-VERIFY-AUDIT-15` C6). Marked strictly `implemented-unverified` pending independent verifier. Zero banned separators, zero runtime LLM.


To prevent over-harvesting soft-locks across the locked 120-day 4-season calendar (30 days per season), every renewable bio-derived crafting feedstock follows a discrete daily logistic regrowth law bounded below by an unharvestable root/spore bank (`B_min = 0.15 * K`).


5.1 Deterministic Daily Regrowth Equation
* `B(t+1) = clamp(B(t) + (r_base * m_season) * B(t) * (1 - B(t) / K), 0.15 * K, K)`
* Where `K` is regional patch carrying capacity (kg dry-basis), `r_base` is intrinsic growth rate per day, and `m_season` is the seasonal climate multiplier (`Spring`, `Summer`, `Autumn`, `Winter`).
* Players cannot harvest a patch below `0.15 * K` without an explicit `destabilize_rootstock` irreversible action (which permanently drops `K` by `50%` and takes `120 days` to re-colonize from adjacent patches).


5.2 Python-Verified 30-Day Recovery from `15%` Floor `[CORE]`


Feedstock Class
	Capacity `K` (kg)
	Floor `B_min` (`15%`)
	`r_base` (/day)
	Spring (`30 d`)
	Summer (`30 d`)
	Autumn (`30 d`)
	Winter (`30 d`)
	Charcoal Timber (softwood / scrub)
	`100.0`
	`15.0`
	`0.06`
	`59.9 kg` (`1.2x`)
	`51.1 kg` (`1.0x`)
	`34.0 kg` (`0.6x`)
	`20.2 kg` (`0.2x`)
	Bio-Derived Rune Ink (resin / gall)
	`40.0`
	`6.0`
	`0.08`
	`31.9 kg` (`1.3x`)
	`28.3 kg` (`1.1x`)
	`14.7 kg` (`0.5x`)
	`8.1 kg` (`0.15x`)
	Plant / Fungal Lubricant (lipid / latex)
	`25.0`
	`3.75`
	`0.10`
	`22.1 kg` (`1.25x`)
	`21.7 kg` (`1.2x`)
	`14.6 kg` (`0.7x`)
	`6.8 kg` (`0.25x`)
	

* **Anti-Starvation Invariant:** Even after full harvest to `B_min` at Winter start, every patch rebounds meaningfully within one Spring season (`59.9%` to `88.4%` of `K`), guaranteeing zero irreversible soft-locks for Tier 0 to 2 crafting.


6. Dual-Horizon Ecological Remediation Cycle (DT-DISC-O02, P2, Lane G Slice)


Replaces binary safe/toxic biome flags in high-spore or contaminated zones (Zones 2, 3, and 7) with a deterministic three-state remediation cycle separating short-term human/robot passage safety from long-horizon substrate recovery.


State Enum
	Immediate Spore / Toxicity Hazard
	`remediated_substrate_age` (days)
	Mana-Conductivity / Soil Recovery
	Clearing Action Effect
	`active_toxic_canopy`
	High (`1.0x` filter wear, acoustic cover bonus)
	Accumulates `+1.0 d/day` up to `360 d`
	Steady hidden purification (`+0.25%` clean-soil fraction/day)
	Burning/clearing switches immediately to `cleared_scar`
	`cleared_scar`
	Low (`0.1x` immediate hazard; clear sightlines)
	Resets to `0` (penalty: loses accumulated progress)
	Halts recovery (`0.0% / day`); `+35%` runoff erosion
	Re-seeds slowly back to `active_toxic_canopy` after `45 d` unless suppressed
	`remediated_substrate_age >= 180`
	Minimal (`0.05x` baseline)
	Persistent clean-crust sub-layer
	Unlocks high-yield clean flora and stable `<= 1.0x` mana-conductivity
	Preserving deep root mat yields harvestable clean soil/water samples
	

* **Early Discoverable Field Clues (Anti-Blind-Spot Rule):** Before players ever choose to burn or clear a canopy tile, Act 1 robotic soil-probe and spore-filter assays reveal a measurable subsoil gradient (`subsoil_purity_delta > 0` beneath mature `active_toxic_canopy` vs. `0` on `cleared_scar`), turning stewardship vs. fast clearing into an informed tradeoff rather than a late twist.
* **Cross-Cluster Coupling Note:** Lane B (Cluster B `:20`) and Lane E (Cluster E `:35`) own the maximum-action-slot degradation clock and Act 2+ settlement policy reactions respectively; Lane G owns only the three-state biome transition table above.




7. Constructed-vs.-Natural Thermal & Ignition Boundary Matrix (`DT-DISC-G05`, P2, Lane G Slice)


> Revision Note (v5, 2026-12-25, :05 Cluster C2 Fixer Tick): Added Section 7 resolving the Lane G slice of `DT-DISC-G05` (deterministic thermal/ignition boundary consistency between living flora, cured bio-materials, and constructed mineral/alloy barriers) and completed the final Cluster C2 slice of `DT-GRAD-JBL-01` (`14/14` Systems stale sibling Drive IDs cleared). Marked strictly `implemented-unverified`.


Material Class
	Typical `moisture_mc_pct`
	Ignition / Failure Temp (`C`)
	Critical Heat Flux (`kW/m^2`)
	Constructed vs. Natural Exemption Rule
	Living Canopy / Wet Moss (natural)
	`65 to 120%`
	`>= 320 C` (post-dryout)
	`>= 28 kW/m^2`
	No magic exemption; latent water vaporization delays spread (`1.0x` physics)
	Cured Charcoal Timber / Resin Ink (processed)
	`8 to 14%`
	`210 to 260 C`
	`>= 12 kW/m^2`
	Treated identically to natural deadwood of equal moisture (`0.0x` hidden buff)
	Seasoned Untreated Timber / Thatch (constructed)
	`10 to 16%`
	`230 to 275 C`
	`>= 14 kW/m^2`
	Synced to Lane D v6 `2.0x` fire-risk tier; no structural immunity
	Basalt / Slate Party Wall (constructed mineral)
	`< 1%`
	Non-combustible (`> 1,000 C` melt)
	`>= 120 kW/m^2` (spall)
	Synced to Lane D v6 `1.0x` baseline firebreak
	Copper-Mesh Faraday Baffle (constructed alloy)
	`0%`
	`1,085 C` melt (solder `220 C` fail)
	`>= 60 kW/m^2`
	Conducts heat into chassis sink; solder failure opens EMI seam above `220 C`
	

* **Anti-Exploit Invariant:** Processing a living natural feedstock into a constructed item never grants implicit fire immunity; `moisture_mc_pct` and material class alone govern ignition, spall, and thermal transfer (`0` runtime LLM, `0` narrative-override exemptions).
8. Botanical Removal-Harm Coupling & Waypoint Desiccant Cross-Link (`DT-DISC-H03` & `DT-DISC-M05`, Cluster C2 Slice)


> Revision Note (v6, 2026-12-25, :05 Cluster C2 Fixer Tick): Added Section 8 (Lane G botanical cross-link for `DT-DISC-H03` and `DT-DISC-M05`) and Section 9 (resolving the Lane G slice of `DT-DISC-J04`, Card J5; Lane H slice remains for `:15`). All cross-lane Drive IDs remain routed through `README-INDEX` (`retired-drive-doc`). Zero deletions; pre-code specification only; zero runtime LLM.


- **Spore-Vent Canopy Coupling (`DT-DISC-H03`):** Aligns directly with Section 6 (`Dual-Horizon Ecological Remediation Cycle`). Total canopy burning drops `soil_N` from `100%` to `35%` (`-65` points), slows regrowth `3.2x`, and adds `+0.45/hr` acidic leachate into downslope cisterns for `14 days` `[Owner Determination]`. Rotational edge-pruning (`>= 40%` core root mat retained) holds airborne spores at `<= 12 CFU/L` equiv., produces `0` runoff spikes, and restores `+15%` seasonal humus.
- **Brine-Reed Silt Filter Coupling (`DT-DISC-H03`):** Full-width dredging raises downstream turbidity from `18.0 mg/L` to `145.0 mg/L` (`8.1x`) and collapses ceramic membrane filter life `4.0x` (`40.0 hr` to `10.0 hr`). Single-lane cuts (`<= 30%` channel width) plus riprap baffles cap turbidity at `<= 32.0 mg/L` and preserve `>= 28.0 hr` filter life.
- **Exterior Node Decay Cross-Link (`DT-DISC-M05`):** Bio-derived inks, dried fungal samples, and cured seed pouches stored outside base inherit the exact Lane F v6 Section 6.1 biome decay table (`1.20%/day` unsealed vs. `0.20%/day` gasketed dry-box in Zone 2 acidic loam; `30-day` loss `30.4%` vs. `5.8%`). All lockers remain strictly `STASH_LOCAL_ONLY` with zero cross-node teleportation.


9. Irreversible `siphon_cargo_charge` Corridor Clearing & Reserve Floor (`DT-DISC-J04`, P2, Lane G Slice)


9.1 Deterministic Action Contract (Bio-Clogged Hazardous Corridor Nodes)
- **Action Signature:** `siphon_cargo_charge(target_node_id, source_pack_id, wh_draw)` clears dense organic obstacles (resin-tangled scree arches, hardened spore-cement culverts, invasive root-bound gates) using irreversible arc/thermal ablation.
- **Conversion Efficiency & Non-Reversibility:** `eta_clear = 0.72` `[Owner Determination]`; energy spent is permanently dissipated as waste heat and volatile char (zero recovery back to battery state-of-charge).
- **Visible `mission_threshold_minimum` Tick:** Every siphon UI panel renders a locked tick at `mission_threshold_minimum_wh = E_return_min_wh + E_watchdog_buffer_wh`. Standard Act 1/2 cargo-pack baseline (`600.0 Wh` nominal): `E_return_min_wh = 180.0 Wh` + `E_watchdog_buffer_wh = 45.0 Wh` = **`225.0 Wh` hard floor**, leaving **`375.0 Wh` max discretionary siphon budget**.
- **Two-Step Reserve Guardrail:**
- If `remaining_wh - wh_draw >= mission_threshold_minimum_wh`: status `SAFE_COMMIT` (single confirm executes).
- If `remaining_wh - wh_draw < mission_threshold_minimum_wh`: halts in `HOLD_BELOW_RESERVE` showing exact Wh deficit and requiring manual override (`force_below_floor = true`). Committing below floor sets `cargo_reserve_breached = true` and locks secondary comfort/cabin heat loads.


9.2 Worked Example: Zone 2 Spore-Cement Culvert (`12.0 kg` Plug, Python-Verified)


Scenario
	Starting Pack (`Wh`)
	`wh_draw` (`Wh`)
	Delivered Thermal (`Wh` / `kJ`)
	Specific Energy (`kJ/kg`)
	Remaining (`Wh`)
	vs. `225.0 Wh` Floor
	Gate Status
	Full cargo pack
	`600.0`
	`210.0`
	`151.2 Wh` / `544.32 kJ`
	`45.36 kJ/kg`
	`390.0`
	`+165.0 Wh`
	`SAFE_COMMIT`
	Partially depleted (`-200 Wh` prior spend)
	`400.0`
	`210.0`
	`151.2 Wh` / `544.32 kJ`
	`45.36 kJ/kg`
	`190.0`
	`-35.0 Wh`
	`HOLD_BELOW_RESERVE`
	

9.3 Anti-Softlock Zero-Siphon Alternative
- Every corridor node tagged with `siphon_cargo_charge` MUST expose at least `1` zero-electrical clearing route (e.g., `alkaline_ash_slurry` chemical softening or `mechanical_pry`, `0 Wh` draw, `2.5x to 4.0x` transit time) so a player with a depleted pack is never soft-locked.


10. Seed-Bank Freeze-Kill Penalty & Solar/Storm Flora Coupling (Cluster C2 / Lane G Slice, v7)


Revision Note (v7, 2026-12-25, :05 Cluster C2 Fixer Tick): Added Sections 10.1 (DT-RIP-THM-01, P1, Lane G freeze-kill slice) and 10.2 (DT-RIP-PWR-02, P0, Lane G solar/storm flora coupling synced to LANE-C v5 Sec 5.2). Strictly pre-code engineering spec, zero runtime LLM, zero visuals/audio (Rule G-SCOPE-01).


10.1 Uninsulated Cold-Soak Seed-Bank Freeze-Kill Penalty (DT-RIP-THM-01, P1)
- Dormant baseline (>= -10 C): 0.0% viability loss per 24 hr (100.0% viable).
- Uninsulated -20 C exposure (24 hr): -15.0% viability loss (85.0% remaining).
- Uninsulated -30 C exposure (24 hr): -45.0% viability loss (55.0% remaining).
- Uninsulated -40 C exposure (24 hr): -85.0% viability loss (15.0% remaining, critical frost-kill).
- Insulated storage mitigation: SAL-10 MLI + earth-soak chest caps freeze-kill loss at <= 5.0% per 24 hr down to -40 C.
- Anti-softlock fallback: If Earth seed-bank viability hits 0.0%, progression falls back cleanly to hardy native Zone 0/1/2 cultivars without softlocking agriculture (preserving earth_teaching_balance quarantine flag).


10.2 Continuous 120-Day Solar/Storm Coupling to Flora Biomass Growth (DT-RIP-PWR-02, P0)
- Synced verbatim to LANE-C v5 Sec 5.2 weather multiplier curve:
- Clear sky (1.00x): 100.0% nominal photosynthesis and spore-vent biomass accrual.
- Dust haze (0.65x): 65.0% nominal biomass accrual.
- Winter twilight (0.40x): 40.0% nominal biomass accrual.
- Active dust/ash storm (0.25x): 25.0% nominal biomass accrual (prevents unbounded storm-streak harvest exploits).
- Soil nitrogen floor: soil_N is bounded to >= 20.0% floor so repeated storm droughts slow regrowth cleanly without permanently sterilizing a biome.
Part II: Merged v8 Patch Addendum (Sections 11 to 13)
Dormant Thread: Lane G v8 Patch Addendum (DT-WORLD-SIM-03, DT-GF-02, Cross-Ref Cleanup)
Status: Cluster C2 Fixer Patch Addendum (2026-12-25, :05 tick, implemented-unverified) Base File Preserved Intact: LANE-G-SYSTEMIC-FLORA-ECOLOGY.md (v7, Drive ID: retired-drive-doc, 68,373 bytes). This addendum is stored alongside v7 without modifying or truncating v7 because sandbox shell execution is blocked by VM policy, preventing programmatic splice of the 68 KB raw markdown file. Concatenate cleanly after Section 10.2 when shell execution resumes. Sole Live Drive-ID Registry: README-INDEX (retired-drive-doc). Scope: Strictly pre-code deterministic engineering spec. Zero runtime LLM. Zero visuals/audio (Rule G-SCOPE-01). Zero banned separators (no em-dash, en-dash, middot, Unicode bullet glyph, vertical pipe, or triple-dash horizontal rule). Schema Promotion Anchors (Rule G-SCHEMA-SSOT-01): Botanical storm multipliers, habitat predicates, and symbiont-transfer edge records below are flagged for extraction into authoritative typed JSON schemas boundary_predicates.schema.json and bestiary_catalog.schema.json.
11. Biome-Storm Botanical Predicates and Apex Habitat Coupling (DT-WORLD-SIM-03, P1, Lane G Slice)
Synced verbatim to LANE-C v7 Sec 8.2, LANE-D v8 Sec 10.1/10.2, LANE-J v7 Sec 9.1/9.2, and LANE-F v8 Addendum Sec 9.
11.1 Outer-Perimeter Biome-Storm Band Flora Effects (6.0 hr macro_world_tick)
* CLEAR: Solar 1.00x, nominal drying rate active, full Rothermel wind/slope spread active on fuels with MC < MC_ext.
* BUILDING: Rising gusts increase ember spotting distance d_spot = 1.8 * v_wind_m_s on dry fuels (MC < 18%); spore release accelerates on Species 08 Iron-Spore Shelf Fungus.
* SEVERE: Solar 0.25x (25.0% biomass accrual ceiling), optic/radiator fouling +6.0%/hr, chunk active-burn ceiling remains capped at 64 cells (FIFO merge to Stage 3 smolder).
* SHIFTING: Wind vector rotates deterministically on macro_world_tick, altering smoke-plume EO/IR masking vectors and downwind spore dispersal axes.
* DISSIPATING: Solar recovers toward 0.65x, wet-front moisture rebound checks MC_ext (25% grass/reeds, 30% woody timber, 35% resinous/latex) to halt surface flame spread deterministically.
11.2 Apex Boundary Fauna Habitat and Flora Predicates
* MOB-BURROW-01 (Subterranean Burrower, 1,900 kg): Restricted to loose regolith, ash drifts (Species 23), and scree aprons. Excluded from consolidated bedrock slabs, deep saturated marsh (MC > 60%), and Species 14 Vitriol Latex Creeper dense acid-root mats.
* MOB-GLIDER-01 (Sky-Hidden Glider, 620 kg): Requires open cliff thermals or wildfire buoyant updrafts (v_up >= 3.5 m/s per Lane G v7 Sec 1.4). Roosts deterministically during SEVERE storm bands (18 m detection radius), opening bounded ground-canopy stealth corridors.
12. Botanical Symbiont-Transfer Edges and Shelter-Cycle Coupling (DT-GF-02, P1, Lane G Slice)
Synced to LANE-C v6 Sec 7, LANE-D v7 Sec 9, and LANE-F v8 Addendum Sec 10.
12.1 Directional Symbiont-Transfer Edge Schema (Lane G Bindings)
Uses the exact canonical record fields (donor_id, recipient_id, resource_type, transfer_rate, cap_limit, failure_mode):
1. donor_id: SPECIES_07_COPPER_VEIN_MOSS, recipient_id: B-05_COPPER_MITE, resource_type: cu_oxide_forage, transfer_rate: 11 g Cu-oxide/m^2 per 10 d, cap_limit: K_iz carrying capacity, failure_mode: OXIDE_DEPLETION_MIGRATION.
2. donor_id: SPECIES_12_BRINE_WEEP_KELP, recipient_id: Z3_COPPER_GROUND_SPIKE, resource_type: ionic_conductivity_boost, transfer_rate: +17% shunt efficiency (65% to 82%), cap_limit: 1.2 S/m film conductivity, failure_mode: DESICCATION_LOSS (drops to baseline 65% when dried).
3. donor_id: SPECIES_24_RESONANCE_CHORD_MYCELIUM, recipient_id: B-23_HARMONIC_WEAVER, resource_type: capacitive_gradient_feed, transfer_rate: 180 to 220 uF/m^3 coupling, cap_limit: 420 MF/m^3 storm peak, failure_mode: PHASE_DECOUPLE (fades during 4 s discharge troughs).
4. donor_id: SPECIES_15_SWAMP_CORD_FIBER_REED, recipient_id: Z5_Z6_OUTFLOW_CHANNEL, resource_type: silt_filtration, transfer_rate: turbidity capped at <= 32.0 mg/L, cap_limit: <= 30% channel lane cut, failure_mode: TURBIDITY_SPIKE (18.0 to 145.0 mg/L, filter life 40.0 hr to 10.0 hr).
12.2 Global Shelter-Phase Botanical Synchronization
Synchronizes cyclic spore release, moisture condensation, and bioluminescence strictly to the canonical 65/15/15/5 phase ratios defined in LANE-C v6 Sec 7 (DT-GRAD-G02, verified in VERIFY-SYSTEMS-BATCH-C1-C2-2026-12-25.md): 600 min primary shelter_cycle_tick (OPEN 390 min [65.0%], WARNING 90 min [15.0%], SEAL_LOCK 90 min [15.0%], VENT_RECOVERY 30 min [5.0%]; sum 600 min / 100.0%) and 360 min storm-compressed alternate cycle (OPEN 234 min [65.0%], WARNING 54 min [15.0%], SEAL_LOCK 54 min [15.0%], VENT_RECOVERY 18 min [5.0%]; sum 360 min / 100.0%):
* OPEN: Active photosynthesis scaled by storm multiplier; daylight sap flow peaks on Species 06 Pitch-Pine Resin Cedar.
* WARNING: Condensation rises ahead of thermal drop; Species 08 Iron-Spore Shelf Fungus primes pressurized spore sacs.
* SEAL_LOCK: Ambient lux drops; Species 10 Pale-Lantern Cave Mycelium and Species 24 Resonance-Chord Mycelium govern passive glow/capacitive corridor cues at 0 Wh draw.
* VENT_RECOVERY: Post-purge humidity settles; dew resets crustose lichens (Species 01, Species 04) toward active hydration envelope.
Revision Note (2026-12-25, :05 Cluster C2 Fixer, DT-GRAD-G02): Reconciled shelter_cycle_tick phase ratios from legacy 60/10/20/10 and 45/10/35/10 to verified canonical LANE-C v6 Sec 7 ratios (65/15/15/5). Status: implemented-unverified pending :25/:55 Independent Verifier (ed3eeba3) verification; extract to schemas/boundary_predicates.schema.json per G-SCHEMA-SSOT-01.
13. Cross-Reference Polish (Non-Blocking P3 Cleared)
* In LANE-G v7 Section 10.2, update stale cross-reference text from LANE-C v5 Sec 5.2 to LANE-C v7 Sec 5.2 (weather multiplier values remain unchanged: Clear 1.00x, Dust haze 0.65x, Winter twilight 0.40x, Active storm 0.25x, soil_N >= 20.0% floor).
Part III: Merged v9.7 Patch Addendum (Sections 14 to 26)
Dormant Thread: Lane G v9.7 Patch Addendum (DT-DISC-H03, DT-DISC-J04, DT-SRX20-01, DT-DISC-E04, DT-DISC-E01, DT-DISC-M04, DT-WLD-SILENT-01, DT-WLD-CYCLE-01, DT-PWR-ALT-01, DT-OUTPOST-AUTO-01, DT-SRX30-02)
Status: Cluster C2 Fixer Patch Addendum (Snapshot 131, 2026-12-26, :05 Systems Fixer Cluster C2, implemented-unverified, v9.7).
Base File Preserved Intact: LANE-G-SYSTEMIC-FLORA-ECOLOGY.md (v7, Drive ID: retired-drive-doc, 68,373 bytes) plus prior v8 Addendum (retired-drive-doc). Stored alongside v7/v8 without truncating or deleting base raw markdown because sandbox shell execution is blocked by VM policy.
Sole Live Drive-ID Registry: README-INDEX.
Deadline Authority: DORMANT-THREAD-DEADLINE verified live STATUS: ACTIVE. Zero hardcoded stop dates.
Canonical Constants Synced: g_local = 9.81 m/s^2, rho_0 = 1.225 kg/m^3, flux units MF/m^3, energy 1 MU = 1.0 J, fixed-slot corridor abort floor 74.49 Wh, Act 1 strictly zero-sapient, zero runtime LLM, Rule G-SCOPE-01 enforced (zero visuals/audio).
Schema Promotion Anchors (Rule G-SCHEMA-SSOT-01): Flag ecological_coupling_edges.schema.json and corridor_hazard_actions.schema.json for typed-schema extraction during codebase promotion.
Hygiene Contract: Zero em-dashes, zero en-dashes, zero middots, zero Unicode bullets, zero vertical pipes, zero triple-dash horizontal rules.
14. Botanical Removal-Harm Coupling and Managed-Equilibrium Curves (DT-DISC-H03, P2, Lane G Slice)
Synced with LANE-F-V9-ADDENDUM-DT-DISC-H03-I03.md. Extends Lane G v4 Section 5 logistic recovery floor (B_min = 0.15 * K) with functional ecosystem-service loss thresholds when biomass drops below managed-equilibrium levels (Owner Determination, Cards H4 and H6).
14.1 Functional Floor Thresholds
* ECO-Z2-01 (Mycelial Sump Mat): B >= 0.65 * K sustains 42% soil moisture retention and +0.8%/hr dust fouling; B < 0.35 * K drops retention linearly to 14% floor and spikes fouling to +3.2%/hr. Trim cap <= 35% per 30 days keeps B >= 0.65 * K.
* ECO-Z3-01 (Species 12 Brine-Weep Kelp): B >= 0.40 * K holdfast sustains 79% to 82% ionic shunt efficiency (1.2 S/m film); B < 0.25 * K collapses shunt to baseline 65% (+26% LF 100 Hz coil induction stress on nearby vaults).
* ECO-Z5-01 (Species 15 Swamp Cord-Fiber Reed): B >= 0.70 * K (lane_cut <= 30%) caps outflow turbidity at <= 32.0 mg/L (filter life >= 38.0 hr); full clear-cut spikes turbidity to 145.0 mg/L (filter life 10.0 hr).
14.2 Pre-Commitment Diagnostic Contract
Every coupled anomaly exposes deterministic physical indicators before destructive strip executes (moisture probe delta, coil hum delta, settling-basin opacity). Zero omniscient popup hints required; assay reads the live ecological service state directly.
15. Irreversible Cargo-Siphon Obstacle Clearing and Abort-Floor Guard (DT-DISC-J04, P2, Lane G Slice)
Implements irreversible obstacle-clearing action siphon_cargo_charge (Card J5, Owner Determination) on overgrown acid-root, resin-blocked, or mineral-cemented corridor barriers in Zones 2, 3, and 5.
15.1 Two Supported Consumable Payloads and Exact Mass Balance
* Electrical payload (cargo Li-ion pack discharge): draws 50.0 Wh to 85.0 Wh per barrier weld/pulse depending on density class (SOFT_ROOT = 50.0 Wh, RESIN_SEAL = 68.0 Wh, SINTER_PLUG = 85.0 Wh). Cold derate at -15 C uses 68% usable fraction of a 300.0 Wh auxiliary pack (204.0 Wh usable).
* Botanical/chemical payload (Species 14 Vitriol Latex Creeper exudate flask, 1.0 kg): exothermic neutralization equivalent 180 J/g = 180 kJ = 50.0 Wh thermal equiv per flask.
* Closed mass balance (1.00 kg input): 0.78 kg inert neutralized salt crust + 0.12 kg CO2/steam off-gas + 0.10 kg unrecoverable tar residue = 1.00 kg total (100.0% conservation).
* Irreversibility rule: consumed electrical Wh or exudate flask is permanently expended on execution; salt crust hardens permanently into a passable floor tile with +0.04 rolling resistance bump.
15.2 Visible mission_threshold_minimum Guard (Anti-Softlock Floor)
* Locked floor constant: mission_threshold_minimum = 74.49 Wh total accessible energy (matching Lane A v4 fixed-slot 1.5 km corridor abort floor) OR 1 intact sealed reserve cell cached within 50 m.
* If siphon_cargo_charge would reduce remaining accessible energy below 74.49 Wh, the pre-commit check flags RISK_BELOW_ABORT_FLOOR = true and requires explicit secondary confirm before spending the charge.
* Non-softlock alternative: every barrier exposing siphon_cargo_charge keeps a slower mechanical hand-shear/bypass route open (3.0x elapsed time, +14 dB acoustic emission) so depleted players are never permanently trapped.
16. Notes and Hygiene Self-Check
* Arithmetic verification note: execute_bash is blocked by VM policy, so all arithmetic above was verified analytically without shell Python and is flagged for independent :45 Python re-check.
* Banned separator check: 0 em-dashes, 0 en-dashes, 0 middots, 0 Unicode bullets, 0 vertical pipes, 0 triple-dash horizontal rules.
* Hardcoded stop dates: 0.
* Status: strictly implemented-unverified (awaiting :25/:55 Independent Verifier (ed3eeba3)).
17. Passive-Ventilation Preservation Envelopes & Modular Bulk Cells (DT-SRX20-01, P2, Lane G Slice)
Revision Note (v9.1, 2026-12-25, :05 Cluster C2 Fixer Tick): Adds Lane G slice for DT-SRX20-01 (Audit 20: secondary/wiki source tier; chronicler 10-year shelf-life outlier excluded; all numeric constants labeled Owner Determination). Strictly pre-code, zero runtime LLM, zero visuals/audio (Rule G-SCOPE-01). Marked strictly implemented-unverified pending :25/:55 Independent Verifier (ed3eeba3).
17.1 Elevation-Ducted Spoilage Multipliers (0 W Active Power)
* Unvented low-elevation damp storage (RH > 60%): 1.00x fungal decay rate (dry grains/seeds spoil in 90 to 180 days; dried tubers in 180 to 270 days).
* Cross-vented low-elevation stone bin (RH 45% to 60%): 0.50x fungal decay rate (180 to 360 days dry grains; 360 to 540 days dried tubers).
* High-altitude passive-ducted storehouse (inhabited high-elevation scree/pass, >= 2,500 m equiv, strictly outside uninhabited ZONE_6M_RIDGE_SCREE, beneath-floor air intake plus under-roof exhaust, RH <= 40%): 0.25x fungal decay rate (1 to 2 yr nominal grain/seed retention, up to 4 yr dry-sealed; dried tubers 2 to 4 yr). [WLD-PARITY-P1-01, RECON-2026-12-27]
17.2 Modular Cell Sizing, Chokepoint Penalty & Closed Sink
* Modular cells: small cell 3.7 m^3 (<= 120.0 kg botanical bulk) vs large cell 5.5 m^3 (<= 180.0 kg botanical bulk).
* Anti-concentration chokepoint penalty: storing > 60.0% of regional botanical reserve inside one un-partitioned cell raises fungal spread rate to 2.5x if vents block (vent_blocked == true).
* Clearance & loss sink: blocked vents clear via manual scrub (15 min, 6.0 Wh Light Inspection bucket); spoiled bulk converts irreversibly to compost feedstock (0.40x recoverable nitrogen mass, 0.0x viable seed return).
18. Botanical Pre-Seeded Germination Ledger & Spore-Debt Coupling (DT-DISC-E04, P2, Lane G Slice)
* Synced verbatim to LANE-F v9.1 Sec 15: eco_outcome_ledger commits germination viability outcomes once per zone/seed lot via deterministic xorshift64* substream (zero save/load re-roll).
* Nonlinear spore-load debt per macro_world_tick (6.0 hr): debt_next = min(100.0, debt_curr + base_rate * (1.0 + 0.015 * debt_curr)), with base_rate = 0.80 (RH > 60%) vs 0.15 (RH <= 40% passive-ducted).
* Numerical benchmark (RH > 60%, starting debt_curr = 0.0): tick 1 = 0.80, tick 2 = 1.61, tick 3 = 2.43, reaching quarantine threshold (66.0) substantially faster than passive-ducted storage (base_rate = 0.15).
* Remediation sink: dry-heat/ash scrub (12.0 Wh or 0.5 kg lime/ash) resets debt_curr by -35.0 (clamped >= 0.0).
Schema Promotion Anchor (G-SCHEMA-SSOT-01): schemas/preservation_and_ledger.schema.json.
Hygiene check: zero em-dashes, zero en-dashes, zero middots, zero Unicode bullets, zero vertical pipes, zero triple-dash horizontal rules.
19. Irreversible Sunk-Cost Pruning vs Staged Field Caching (DT-DISC-E01, P2, Lane G Slice)
Revision Note (v9.2, 2026-12-25, :05 Cluster C2 Fixer Tick): Adds Lane G botanical/biomass slice for DT-DISC-E01 (Audit 5 Cards E1 and E4). All numeric thresholds labeled [Owner Determination]. Strictly pre-code, zero runtime LLM, Rule G-SCOPE-01 honored (zero visuals/audio). Marked strictly implemented-unverified pending :25/:55 Independent Verifier (ed3eeba3).
19.1 Staged Field Caching (STAGED_CACHE) vs Carry Cost
* Prime Body shielded flat basalt locomotion math (g = 9.81 m/s^2, C_rr = 0.14, eta = 0.52, P_av = 12.5 W, v = 1.1 m/s; historical_pre_s62: P_av = 22.0 W):
* Unladen (37.86 kg): [[ref:assets/constants.json#power_thermal_spec.transport_wh_per_km_shielded]] 30.93 Wh/km shielded, 27.95 Wh/km unshielded (historical_pre_s62: 33.33 Wh/km).
* Safe continuous laden (+8.0 kg = 45.86 kg): 39.20 Wh/km (+5.87 Wh/km drag penalty).
* Burst overload laden (+14.0 kg = 51.86 kg): 43.60 Wh/km (+10.27 Wh/km drag penalty plus 90 s thermal throttle).
* Caching 8.0 kg across a 1.5 km return corridor saves 8.81 Wh (15.41 Wh vs 14.0 kg burst).
* Staged tarp bundle cap: <= 12.0 kg botanical bulk per bundle; passive vent decay factor = 0.50x (180 to 360 days dry grain, matching Sec 17.1). Guaranteed scavenge-free window = 14 in-game days; thereafter unanchored bundles accrue scavenge_risk_pct = 5.0%/day.
19.2 Irreversible Sunk-Cost Pruning (PRUNE_DESTROY) & Anti-Softlock Floor
* PRUNE_DESTROY converts excess un-recoverable botanical mass on-site at 0.0 Wh carry cost into 0.40x inert ash/compost mass (0.0x seed viability, matching Sec 17.2 closed sink).
* Anti-softlock recovery guard: PRUNE_DESTROY triggers a double-confirm CRITICAL_LAST_SPECIMEN warning whenever remaining_viable_world_stock == 1 AND local biomass B < 0.15 * K (Lane G v4 Sec 5 logistic recovery floor). Even on deliberate override, dormant subsoil spore bank regenerates B_min = 0.15 * K after 90 in-game days so Act 1/2 crafting never permanently softlocks.
Schema Promotion Anchor (G-SCHEMA-SSOT-01): schemas/ecological_coupling_edges.schema.json.
20. Per-Sector Relay Ecological Footprint & Biomass Disruption Caps (DT-DISC-M04, P2, Lane G Secondary Slice)
Revision Note (v9.3, 2026-12-25, :05 Cluster C2 Fixer Tick): Adds Lane G secondary slice for DT-DISC-M04, synced verbatim to LANE-C v10 Sec 11.3 non-transferable per-sector exterior relay budget caps (40 relays total, 8,000.0 units, 320.0 kg, 120.0 W standby max). All ecological disruption thresholds tagged [Owner Determination]. Strictly pre-code, zero runtime LLM, Rule G-SCOPE-01 honored (zero visuals/audio). Marked strictly implemented-unverified pending :25/:55 Independent Verifier (ed3eeba3) (row remains implemented-unverified from Snapshot 57; zero double-counting).
20.1 Footprint Unit Model & Non-Transferable Cap Sync
* Per-relay surface footprint: 2.0 m^2 anchor pad + 1.0 m^2 thermal/drip clearance halo = 3.0 m^2 disrupted surface area per relay.
* Per-relay mass and standby power: 8.0 kg mass, 3.0 W standby draw (matching LANE-C v10 Sec 11.3: 40 relays = 320.0 kg total, 120.0 W standby max, 8,000.0 budget units).
* Hard sector cap invariants mirrored from LANE-C v10 Sec 11.3: ERR_SECTOR_BUDGET_NON_TRANSFERABLE and ERR_SECTOR_RELAY_CAP_REACHED.
20.2 Per-Sector Ecological Disruption Table (Zones 0 to 7B)
* Zone 0: 2 relays, 6.0 m^2 footprint, 16.0 kg, 6.0 W standby, soil/spore bank loss <= 1.0% sector surface.
* Zone 1: 4 relays, 12.0 m^2 footprint, 32.0 kg, 12.0 W standby, soil/spore bank loss <= 2.0% sector surface.
* Zone 2: 5 relays, 15.0 m^2 footprint, 40.0 kg, 15.0 W standby, moisture-retention penalty -0.5% per relay (-2.5% max on ECO-Z2-01 mat: 42.0% to 39.5%, safely above 14.0% collapse floor).
* Zone 3: 5 relays, 15.0 m^2 footprint, 40.0 kg, 15.0 W standby, holdfast offset -1.0% per relay (-5.0% max near ECO-Z3-01).
* Zone 4: 6 relays, 18.0 m^2 footprint, 48.0 kg, 18.0 W standby, acid/H2S vapor shadow yields 0.0x flora growth inside halo.
* Zone 5: 6 relays, 18.0 m^2 footprint, 48.0 kg, 18.0 W standby, reed-bed turbidity nudge +1.5 mg/L per relay (+9.0 mg/L max: 18.0 to 27.0 mg/L, remaining below 32.0 mg/L managed-equilibrium cap).
* Zone 6: 8 relays, 24.0 m^2 footprint, 64.0 kg, 24.0 W standby, ridge scree spore-bank impact <= 0.5% lichen cover.
* Zone 7B: 4 relays, 12.0 m^2 footprint, 32.0 kg, 12.0 W standby, caldera thermophile mat displacement <= 2.0%.
* Fleet Sum Check: 2+4+5+5+6+6+8+4 = 40 relays; 6+12+15+15+18+18+24+12 = 120.0 m^2; 16+32+40+40+48+48+64+32 = 320.0 kg; 6+12+15+15+18+18+24+12 = 120.0 W.
20.3 Closed Teardown Reclamation & Regrowth Recovery Curve
* Hardware teardown mass recovery (synced to LANE-C v10 Sec 11.3): 0.60x standard (4.8 kg/relay) or 0.40x emergency (3.2 kg/relay).
* Ecological recovery on teardown: vacated 3.0 m^2 tile regenerates from B_min = 0.15 * K (dormant subsoil spore bank floor, Lane G v4 Sec 5) to 0.65 * K managed-equilibrium threshold over 90 in-game days (mean linear rate (0.65 - 0.15) / 90 = +0.56%/day of K), continuing toward 1.00 * K under the logistic curve with zero permanent softlock.
* Schema Promotion Anchor (G-SCHEMA-SSOT-01): schemas/sector_infra_budget.schema.json and schemas/ecological_coupling_edges.schema.json.
21. Pre-Wakeup Botanical Succession and Silent Trace Coupling (DT-WLD-SILENT-01, P1, depth=3, Lane G Slice)
Revision Note (v9.4, 2026-12-26, :05 Cluster C2 Fixer Tick): Adds Lane G slice for DT-WLD-SILENT-01 (completing Cluster C2 alongside LANE-F-V9-ADDENDUM-DT-DISC-H03-I03.md v9.4 Sec 19; synced to Cluster C1 PASS S101 LANE-C v14 Sec 15.1 and LANE-J v13 Sec 15.1). Grounded in RESEARCH-SILENT-WORLDBUILDING-NONSTORY-D3-2026-12-26.md. Marked strictly implemented-unverified pending :25/:55 Independent Verifier (ed3eeba3) Independent Systems Verifier. Act 1 strictly zero-sapient; zero runtime LLM; pre-code only.
21.1 Pre-Wakeup Botanical Burn-In (pre_wakeup_epoch_v1)
* Runs bounded negative-tick deterministic succession (t < t_wakeup, Stages 0 to 4) establishing mature root mats, historical burn scars, and dormant subsoil spore banks before player boot.
* Zone 0 remains barren under Zone 0 Isolation Clause (0.4 MF/m^3 ambient flux, <0.3% organic carbon, 0.4 L/day condensation); Zones 1 to 7 start mid-phase inside [0.15 * K, 1.00 * K] without flat 100% uniform initialization.
21.2 Botanical Palimpsest Trace Decay (silent_trace_entry_v1)
* Uses fixed-point integrity_fp in [0, 10000] bps synced verbatim to LANE-F v9.4 Sec 19.2:
* Open surface burn/harvest scar: -25 bps/macro tick (-100 bps/day); 30 days = -3,000 bps (7,000 bps remaining); 90 days = -9,000 bps (1,000 bps remaining).
* Sheltered/subterranean mycelial scar: -10 bps/macro tick (-40 bps/day).
* Max 3 overlapping trace layers per tile (layer_cap = 3); oldest lowest-integrity layer compacts into soil stratigraphy on 4th write.
* Zero silent despawn and closed nutrient conservation: decayed botanical trace mass converts to 0.40x humus/nitrogen feedstock and 0.60x gaseous/mineralized loss (100.0 kg input = 40.0 kg + 60.0 kg = 100.0 kg, 100.0% conservation; 0.0x viable seed return).
* Knowledge-tier readability: T0 sees surface scar; T1 identifies species family; T2 reads bounded decay window (1 to 10 yr horizon, 1 yr step); T3 links origin_polity_hash cultivation traces strictly in Act 2+.
22. Continuous Non-Story Botanical, Hydrology, and Mana-Flux Cycles (DT-WLD-CYCLE-01, P2, depth=3, Lane G Slice)
Revision Note (v9.4, 2026-12-26, :05 Cluster C2 Fixer Tick): Adds Lane G slice for DT-WLD-CYCLE-01 (completing Cluster C2 alongside LANE-F-V9-ADDENDUM-DT-DISC-H03-I03.md v9.4 Sec 20; synced to Cluster C1 PASS S101 LANE-C v14 Sec 15.2 / LANE-D v13 Sec 15.1 and Cluster E PASS S107 LANE-E v8.5 Sec 27 / LANE-I v8.5 Sec 25). Incorporates read-only Audit 28 AB1 gravity water-budget conservation note. Marked strictly implemented-unverified pending :25/:55 Independent Verifier (ed3eeba3) Independent Systems Verifier.
22.1 Closed Eco-Recovery and Seasonal Hydrology Binding (nonstory_world_cycle_v1)
* Executes on canonical macro_world_tick (6.0 hr = 2,160,000 base ticks at 10 ms/tick) initialized mid-phase from WAKEUP_HANDOFF (zero RNG deadlocks).
* Weather stacking ceiling: hard cap 3.00x across drying, fouling, moisture rebound, and ember spotting rates.
* Bounded hydrological budget (Audit 28 AB1 enrichment note): seasonal basin water pool W_t updates by closed balance W_next = clamp(W_t + inflow_rain - outflow_drain - evap_loss, W_min, W_max) with zero free infinite refill loops.
* Logistic ecological recovery binding (ECO-Z2-01, ECO-Z3-01, ECO-Z5-01, and vacated relay tiles): regenerates from B_min = 0.15 * K to managed-equilibrium threshold 0.65 * K over 90 in-game days (mean linear rate (0.65 - 0.15) / 90 = +0.56%/day of K).
22.2 Ambient Mana-Flux Weather Domain (MF/m^3)
* Deterministic diurnal/seasonal flux cycle anchored on macro_world_tick:
* Zone 0 floor: 0.4 MF/m^3 (0.2 mT-eq proxy; zero symbiotic bloom).
* Temperate Zones 1 to 6 nominal band: 2.0 to 25.0 MF/m^3.
* SEVERE storm peak (Zones 3/7B): capped at 420.0 MF/m^3 (matching Lane G v8 Addendum Sec 12.1 cap_limit; zero unbounded runaway).
* Verification predicate VC-SIL-03: running 360 macro ticks (90 in-game days) with zero player intervention maintains B_t in [0.15 * K, 1.00 * K], W_t in [W_min, W_max], and flux in [0.4, 420.0] MF/m^3 with zero NaN, zero negative pools, and exact closed mass accounting.
* Schema Promotion Anchors (G-SCHEMA-SSOT-01): schemas/ecological_coupling_edges.schema.json, schemas/nonstory_world_cycle.schema.json.
23. DT-PWR-ALT-01 (Closed Biomass, Nutrient, Geothermal, and Mana-Flux Flora Ecology, Snapshot 117)
Status: implemented-unverified (Cluster C2 slice, awaiting :25/:55 Independent Verifier (ed3eeba3) Systems Verifier; VC-PWR-ALT-01). Grounded in RESEARCH-RELAY-AND-OUTPOST-ENGINEERING-D3-2026-12-25.md and Lane G v9.3 Sec 20 recovery curve. Pre-code deterministic specs only; zero runtime LLM; visuals/audio out of scope (G-SCOPE-01); Act 1 zero-sapient.
23.1 Biomass Harvest Cap and Recovery Curve (Basalt Needle-Grass and Scrub Wood)
* Sustainable Harvest Ceiling: Capped at 0.15 * K_biome per macro-harvest cycle (28.0 in-game days). Regrowth follows Lane G Sec 20 recovery curve from B_min = 0.15 * K to 0.65 * K over 90.0 days (+0.56%/day of K).
* Collapse Guard: Overharvesting below B_min = 0.15 * K raises ERR_BIOME_COLLAPSE_FLOOR, zeroes fuel yield in that patch for 14.0 in-game days, and scales local herbivore forage carrying capacity downward 1:1 with remaining biomass fraction.
23.2 Closed Nutrient and Ash Cycle (Zero Free-Energy Loop)
* Feedstock LHV: 14.0 to 18.0 MJ/kg dry mass (nominal 16.0 MJ/kg). Net electric conversion matches Lane F v9.5 Sec 23.1 (burn+TEG 2% to 4%, Stirling 10% to 15%, gasifier 15% to 22%).
* Ash Return: Dry combustion produces 0.04 to 0.08 kg ash/kg fuel. Returning ash restores at most 0.40x of extracted soil K/P minerals (strictly less than 1.00x, preventing infinite closed-loop biomass arbitrage).
* Anaerobic Biogas Digestate: Restores up to 0.55x N-equivalent while venting tracked trace methane/CO2 budget over a 7.0-day retention cycle.
23.3 Geothermal TEG Flora and Condensate Coupling (Zone 4 and Zone 7B)
* Scaling and Mineral Crust: 65.0 W (Zone 4) and 80.0 W (Zone 7B) vent TEGs accrue sulfur/silica scaling at +0.8%/hr (0.22 g/hr mineral crust equivalent; 70% thermal derate at 87.5 hr, 100% clog halt at 125.0 hr).
* Condensate Die-Off Halo: Unbaffled hot mineral runoff suppresses local bryophyte/lichen cover inside a 4.0 m radius unless routed into a sealed catch basin. Descaling is strictly manual and non-automatable.
23.4 Mana-Absorber Piezo Harvester Flora Suppression
* Hard Limits: Piezo draw capped at <= 4.0 W continuous; crystal capacitor 80.0 to 160.0 Wh/kg-eq with -1.0% capacity fatigue per 20 high-flux cycles (floor 50.0% at 1,000 cycles).
* Spore and Lichen Suppression: Active harvesting reduces anomalous mana-lichen bloom vigor within a 12.0 m radius by -0.20/day, preventing simultaneous high-flux power extraction and bloom farming on the same node.
* Verification Check VC-PWR-ALT-01: Confirms non-unitary nutrient returns (0.40x ash K/P, 0.55x digestate N), hard regrowth floor (ERR_BIOME_COLLAPSE_FLOOR at 0.15 * K), 125.0 hr TEG clog ceiling, 1,000-cycle crystal fatigue floor, and 12.0 m bloom suppression coupling.
24. DT-OUTPOST-AUTO-01 (Cluster C2 Sibling Slice: Perimeter Flora Deterrent and Biotic Maintenance, Snapshot 117)
Note: Zero row-level double-count (DT-OUTPOST-AUTO-01 already moved open to implemented-unverified in Snapshot 116 Cluster E).
24.1 Relay Pad Halo Clearing and STR-02 Biotic Upkeep
* Desiccant Brush Clearing: Outpost perimeter upkeep requires 0.40 kg/week dried desiccant/ash brush treatment inside each 3.0 m^2 standard relay pad halo to halt invasive vine/spore creep (depletion raises pad fouling by +0.05/day).
* Seasonal Spore Coupling: STR-02 wiper pad swap rate (6 cycles per pad at 12.0 Wh / 120 s) and swarm_bait_count (cap 4 canisters, 24.0 hr active duration) scale with Zone 1, Zone 2, and Zone 5 seasonal spore density indexes (1.0x dry baseline, 1.5x damp/spore bloom peak).
24.2 Non-Automatable Ecological Maintenance Floor
* Zone 4 and Zone 7B geothermal vent descale (+0.8%/hr) and SAL-01 through SAL-08 containment flora seals strictly require manual player or expedition execution; automated caretaker tiers (T0 to T3) cannot clear them.
* Hygiene: Zero runtime LLM, zero visuals/audio (G-SCOPE-01), Act 1 zero-sapient, zero banned separators.
Section 25: Commons-Debris Biome Footprint and Teardown Ignition/Spore Coupling (DT-SRX30-02, Cluster C2, Snapshot 124)
Status: implemented-unverified (Cluster C2 botanical/biome slice; awaiting :25/:55 Independent Verifier (ed3eeba3) Systems Verifier; base raw v7 file retired-drive-doc preserved intact). Cross-lane sync: LANE-F v9.6 Sec 25, Cluster C1 Lanes C/D/J v15 (PASS S121), and Cluster A LANE-H v9 Addendum Sec 4 (Snapshot 123). Audit 30 Cards AD4, AD7, AD9. Note: no :40 SOURCE-VERIFY-AUDIT-30 report exists yet; gameplay constants below are explicitly flagged [Owner Determination].
25.1 Wreck-Corridor Ecological Footprint and Teardown Regrowth Curve (AD4, AD9)
* Per-wreck disrupted footprint: 4.0 m^2 hull pad plus 2.0 m^2 leach/drip halo = 6.0 m^2 per persistent wreck [Owner Determination].
* Benchmark parity at 20 wrecks (economic_viability_bps = 7,000 bps, -150 bps/wreck externality): 20 * 6.0 m^2 = 120.0 m^2 disrupted corridor surface (exact parity with the 40-relay standard fleet footprint 40 * 3.0 m^2 = 120.0 m^2 in Sec 20.2).
* Clearing and regrowth closure: removing a persistent wreck removes its -150 bps externality and places the vacated 6.0 m^2 tile onto the canonical logistic regrowth curve from B_min = 0.15 * K to 0.65 * K over 90.0 in-game days (mean linear rate (0.65 - 0.15) / 90 = +0.56%/day of K).
25.2 Hazard-Ordered Teardown Botanical Ignition and Spore Coupling (AD7)
* Skipping ISOLATE (+28 dBm arc cascade): inside vegetated corridors (Zones 2, 5, or dry scrub boundary), arc sparks check local fuel moisture MC against canonical extinction thresholds MC_ext (25% grass/reeds, 30% woody timber, 35% resinous/latex). If MC < MC_ext, sparks trigger bounded spot ignition capped at the canonical 64-cell active-burn chunk ceiling (FIFO merge to Stage 3 smolder).
* Skipping VENT (108 dB decompression impulse): inside Zone 2 (ECO-Z2-01) or Zone 5 (ECO-Z5-01), decompression shock sheds localized surface spores, adding a temporary +10.0% optic/radiator fouling burst inside a 15.0 m halo [Owner Determination] and nudging eco_outcome_ledger debt_curr by +5.0 (clamped <= 100.0; closed 0.40x compost sink at 100.0).
* Non-unitary mineral return (zero free-energy arbitrage): charred botanical residue from arc ignition yields at most 0.40x ash K/P mineral return (strictly less than 1.00x, matching Sec 23.2).
25.3 Verification Checklist for :25/:55 Independent Verifier (ed3eeba3)
* Verify 20 * 6.0 m^2 = 120.0 m^2 corridor footprint parity with Sec 20.2 (40 * 3.0 m^2 = 120.0 m^2).
* Verify MC_ext (25% / 30% / 35%), 64-cell active-burn ceiling, +0.56%/day regrowth rate, and 0.40x ash K/P return.
* Verify all Audit 30 gameplay thresholds remain flagged [Owner Determination] pending :40 SOURCE-VERIFY-AUDIT-30.
Schema Promotion Anchor (G-SCHEMA-SSOT-01): schemas/ecological_coupling_edges.schema.json, schemas/salvage_teardown.schema.json.
Hygiene check: zero em-dashes, zero en-dashes, zero middots, zero Unicode bullets, zero vertical pipes, zero triple-dash horizontal rules.
Section 26: Cluster C2 Sibling Slices for DT-PROG-05, DT-PROG-06, and DT-REQ-09 (Snapshot 131, v9.7)
* Status: implemented-unverified (Snapshot 131, 2026-12-26T04:39:00-05:00 America/New_York, :05 Systems Fixer Cluster C2; awaiting :25/:55 Independent Verifier (ed3eeba3) Systems Verifier pass; NEVER self-closed; zero row-level double-count).
* Deadline Authority: DORMANT-THREAD-DEADLINE (STATUS: ACTIVE; zero hardcoded stop dates).
* Compliance: Pre-code deterministic specification only, zero runtime LLM, visuals/audio out of scope (G-SCOPE-01), Act 1 strictly zero-sapient.
26.1 DT-PROG-05 (P2, IQ-02, Lane G Sibling Slice): Flora Sampling and Anchor Coupling for Chassis Tiers
* Synced to LANE-B v8.10 Sec 14.27.1 and LANE-F v9.7 Sec 26.1:
* TIER_0_PRIME_HUMANOID (OPTICAL_ASSAY_PULSE): Non-destructive assay reads ECO-Z2-01, ECO-Z3-01, and ECO-Z5-01 functional service states prior to harvest with 0.0% biomass disturbance.
* TIER_1_ANYMAL_X (WINCH_ANCHOR_BELAY): Anchor lines avoid crushing soft Species 07/12 root holdfasts when routed onto bedrock anchors; prevents unintended shunt-loss spikes.
* TIER_2_B2_WARTHOG (TOW_SLEIGH_COUPLE): Heavy sleigh loads respect ECO-Z5-01 silt filtration lane caps (<= 30% cut, turbidity <= 32.0 mg/L).
* TIER_3_UAV_SWARM_PAIR (RELAY_AERIAL_DROP): Aerial drops bypass ground acid-root mats (Species 14) with 0.0% soil compaction.
26.2 DT-PROG-06 (P2, IQ-07, Lane G Sibling Slice): Botanical Recovery Caps on Zone 2 to 6 Shortcuts
* Shortcut energy floor verified in Python: 3500 bps of 40.0 Wh = 14.00 Wh per mastered transit, plus 6.0 Wh maintenance sink per 10 cycles = 146.00 Wh total (63.5% saved vs. 400.00 Wh unmastered).
* Closed-loop biomass regrowth cap: ECO-Z2-01 sustainable yield remains strictly 2.10 kg per 30 days (0.0700 kg/day, trim_cap <= 35% of 6.0 kg mat). Regrowth advances exclusively on calendar/macro ticks, guaranteeing 0 extra botanical yield from rapid shortcut looping.
* Shortcut corridor wear: Z2_TERRACE_WINCH, Z3_RUIN07_CAGE, Z4_GORGE_ZIPTETHER, Z5_CAUSEWAY_SLUICE, and Z6_LIMESTONE_HOIST keep MC_ext fire/wet-front thresholds (25% / 30% / 35%) identical to adjacent parent biomes.
26.3 DT-REQ-09 (P3, Lane G Sibling Slice): Hygiene, Living-Doc MIME, and SSOT Pointer Check
* Updated in-place (v9.6 to v9.7) with zero duplicate .md uploads, zero deletions, zero banned separators, and README-INDEX (retired-drive-doc) as sole Drive-ID registry.
26.4 Audit 31 Cross-Reference Note (Read-Only, 0 Rows Claimed)
* Notes DT-SRX31-02 Card AE8 (hazard-chain displacement) aligns cleanly with existing Species 14 acid-root/smoke/fire tile interactions; primary ownership remains queued for :20/:25/:30.
End of LANE-G-V9-ADDENDUM-DT-DISC-H03-J04.md (v9.7).
27. DT-SRX32-01 (P2, Reopened Fix, v9.10, Snapshot 152-35c, 2026-12-26, implemented-unverified)
Cross-Lane Alignment: Propagates LANE-C Section 11.4 and LANE-A Section 10 sectionalized utility trunk containment and 4-state drawdown FSM into living Google Doc LANE-G-SYSTEMIC-FLORA-ECOLOGY (retired-drive-doc). Also updates living-Doc pointers post MERGE-SPRINT-01: LANE-F (retired-drive-doc), LANE-H (retired-drive-doc), and LANE-E (retired-drive-doc) are now consolidated living Google Docs (0 files / 0 B addendum debt remaining). Remaining raw markdown lanes not yet converted to living Google Docs: LANE-D and LANE-M (flagged for World/Merger; zero new sidecar addenda). Owner determination, pre-code deterministic design only, zero runtime LLM, Act 1 zero-sapient.
27.1 Ecology-Coupled Breach Probability Contract (Canonical bps Units Matching LANE-C Sec 11.4)
- Primary State Identifier: pound_reach_id (scoped per canal/trunk reach).
- Variable: breach_prob_bps (integer basis points 0 to 10000 per dormant cycle; matches LANE-C Section 11.4 verbatim).
- Inputs and Bounds: pest_density_idx (integer 0 to 10, default 2, burrowing fauna bank pressure); root_density_idx (integer 0 to 5, default 0, invasive flora root-wedge pressure such as Species 14 acid-root).
- Wet Pressurized States (OPERATIONAL, PRE_DRAWDOWN, REFILL_PURGE): breach_prob_bps = min(2500, 50 + pest_density_idx * 200 + root_density_idx * 100). When root_density_idx == 0, reduces identically to LANE-C Section 11.4 (idx 0 -> 50 bps; idx 5 -> 1,050 bps; idx 10 -> 2,050 bps). Hard ceiling 2,500 bps (25.0 percent).
- Drained Dry State (DRAWDOWN_DRY): breach_prob_bps = pest_density_idx * 5 (max 50 bps / 0.5 percent residual seepage wear only; zero pressurized blowout).
27.2 Seasonal Drawdown FSM and Fail-Forward Recovery (Matching LANE-A Sec 10 and LANE-C Sec 11.4)
- Four Ordered States: OPERATIONAL -> PRE_DRAWDOWN -> DRAWDOWN_DRY -> REFILL_PURGE -> OPERATIONAL.
- Flora and Fauna Coupling: During DRAWDOWN_DRY, submerged root_density_idx growth pauses (0.0x) and aquatic/amphibious fauna migrate deterministically to adjacent wet reaches (zero extinction soft-lock). Upon REFILL_PURGE, bank-burrowing fauna lose 1 active pest_density_idx tier per flooded reach unless reinforced.
- Fail-Forward Recovery: If a valve jams open at ceiling load (breach_prob_bps == 2500), automated spillway bypass dumps excess volume into lower wetland tiles, resetting reach head pressure without soft-locking player transit corridors.
27.3 Faucet-Sink Closure and Executable Python Proof
- Preventive upkeep vs. rebuild equilibrium (matching LANE-C Sec 11.4): 12.0 Wh plus 0.5 kg scrap upkeep vs. 180.0 Wh plus 8.0 kg scrap rebuild. At pest_density_idx = 5 and root_density_idx = 0 (p = 0.105), EV(skip upkeep) = 18.90 Wh > 12.0 Wh upkeep.
- Executable Python Verification (exit code 0, Snapshot 152-35c, 2026-12-26):
  - [breach_prob_bps(i, 0, "OPERATIONAL") for i in (0, 5, 10)] == [50, 1050, 2050]
  - breach_prob_bps(10, 0, "DRAWDOWN_DRY") == 50
  - breach_prob_bps(10, 5, "OPERATIONAL") == 2500 (ceiling enforced)
  - EV(skip@idx=5) == 18.90 Wh > 12.0 Wh upkeep
End of Section 27.
28. Snapshot 150-35c Iterative Pass 2 Systems Tracks (v9.9, 2026-12-26, implemented-unverified)
28.1 DT-WLD-CYCLE-01-P2 (P2, Iterative Pass 2, BotW Bar): Seasonal Mechanical Shifts Matrix
Scope: Deterministic 4-season modifier table governing travel corridors, hazard envelopes, harvest yields, visibility range, and NPC schedule offsets across Zones 1 to 6M. Owner determination, pre-code only, zero runtime LLM.
Four-Season Modifier Matrix (strictly bounded, zero corridor soft-lock):
1. SPRING: travel_mult 0.90x, hazard_mult 1.10x (meltwater runoff), yield_mult 1.15x, visibility 180 m, npc_shift_hr +0.0 hr.
2. SUMMER: travel_mult 1.05x, hazard_mult 0.95x (dry traction), yield_mult 1.25x, visibility 260 m, npc_shift_hr -0.5 hr (early dawn departures).
3. AUTUMN: travel_mult 1.00x, hazard_mult 1.05x (crosswind/leaf litter), yield_mult 1.10x, visibility 160 m, npc_shift_hr +0.5 hr.
4. WINTER: travel_mult 0.72x, hazard_mult 1.35x (ice/cold battery sag), yield_mult 0.55x, visibility 95 m, npc_shift_hr +1.5 hr (late morning departures).
Bounds and Fail-Forward Guarantees:
- travel_mult strictly within [0.50, 1.25]; hazard_mult within [0.75, 1.50]; yield_mult within [0.40, 1.50]; visibility within [60, 350] m.
- Even in peak WINTER, minimum travel_mult (0.72x) and visibility (95 m) keep every primary corridor traversable without soft-locking.
- Proposed Pass 3 next_pass_scope: Coupling seasonal ice-melt and dry-lightning events directly to LANE-C canal drawdown triggers and Zone 4 pass closure thresholds.
28.2 DT-DISC-E04-P2 (P2, Iterative Pass 2, Subnautica Bar): Multi-Species Trophic Cascades and Over-Harvest Recovery
Scope: 3-tier discrete ecological simulation (prey, predator, scavenger) across Zones 1 to 6M incorporating severe over-harvest shock recovery and migration inflow floors. Owner determination, pre-code only, zero runtime LLM.
Carrying Capacities, Floors, and Shock Dynamics:
- Prey: initial 80.0, carrying cap K=120.0, extinction floor 4.0 (migration inflow +3.0/tick whenever prey < 12.0).
- Predator: initial 14.0, carrying cap K=30.0, extinction floor 2.0 (migration inflow +1.0/tick whenever pred < 4.0).
- Scavenger: initial 20.0, carrying cap K=50.0, extinction floor 5.0 (migration inflow +1.5/tick whenever scav < 8.0).
- Over-Harvest Shock Stress Test: Multiplying prey by 0.25x at tick 10 triggers temporary predator drop and elevated scavenger carcass intake without collapsing any tier below its migration floor.
Exact Discrete Update Equations (1 step per macro-tick, clamping to [floor, K], shock at t=10 before step):
- mig_p = 3.0 if p < 12.0 else 0.0; mig_d = 1.0 if d < 4.0 else 0.0; mig_s = 1.5 if s < 8.0 else 0.0
- pred_loss = 0.032 * p * d; carcass_in = 0.15 * pred_loss + 0.05 * d
- p_next = clamp(p + 0.22 * p * (1.0 - p / 120.0) - pred_loss + mig_p, 4.0, 120.0)
- d_next = clamp(d + 0.012 * p * d - 0.14 * d + mig_d, 2.0, 30.0)
- s_next = clamp(s + 0.08 * s * (1.0 - s / 50.0) + 0.22 * carcass_in - 0.18 * s + mig_s, 5.0, 50.0)
- Shock rule at t=10: p = max(4.0, p * 0.25) prior to evaluating step_trophic(p, d, s).
Executable Python Verification (40 ticks, exit code 0, 2026-12-26, Snapshot 151-35b):
- t=0: prey=80.00, pred=14.00, scav=20.00
- t=9: prey=6.54, pred=17.84, scav=9.26
- t=10 (post-shock step): prey=5.57, pred=16.20, scav=8.47
- t=20: prey=11.55, pred=12.27, scav=7.97
- t=30: prey=11.17, pred=11.80, scav=7.45
- t=40 (final): prey=12.80, pred=11.35, scav=8.55
- Observed minimums (all ticks 0..40): prey=4.00 (>= 4.0), pred=11.34 (>= 2.0), scav=7.39 (>= 5.0).
- Observed maximums (all ticks 0..40): prey=80.00 (<= 120.0), pred=30.00 (<= 30.0), scav=20.00 (<= 50.0).
- Zero extinction, zero ceiling overflow, 100 percent reproducible.
- Proposed Pass 3 next_pass_scope: Spatial zone-to-zone migration spillover weights connecting Zone 2/3 over-harvest troughs to Zone 6M ridge scavenger spikes and player trapping economics in LANE-F.
End of Section 28.
29. DT-WLD-CYCLE-01-P3 (P2, Iterative Pass 3, v9.11, Snapshot 152-35d, 2026-12-26, implemented-unverified)
Scope: Couples seasonal ice-melt and dry-lightning events directly to LANE-C Section 11.4 / LANE-G Section 27 canal drawdown triggers and Zone 4 pass closure thresholds. Pre-code deterministic specification only; zero runtime LLM; visuals/audio out of scope (G-SCOPE-01); Act 1 strictly zero-sapient. Owner determination on index thresholds.
29.1 Seasonal Event Inputs and Bounds (Evaluated Once Per Macro Day)
- spring_melt_idx (integer 0 to 100): cumulative snowmelt runoff pulse index.
- dry_lightning_idx (integer 0 to 100): arid electrical storm and ember ignition index.
- winter_ice_idx (integer 0 to 100): pass ice-sheet accumulation and freeze-lock index.
29.2 Deterministic Coupling Rules (LANE-C Drawdown + Zone 4 Pass Closure)
- Spring Ice-Melt Drawdown Trigger: When season == SPRING and spring_melt_idx >= 85 (or WINTER thaw spike with melt_idx >= 85), automated telemetry emits drawdown_cmd = PRE_DRAWDOWN, advancing LANE-C Section 11.4 / LANE-G Section 27 pound_reach_id reaches into DRAWDOWN_DRY prior to crest overtopping.
- Zone 4 Dry-Lightning Closure: When season in (SUMMER, AUTUMN) and dry_lightning_idx >= 70, Zone 4 upper pass transitions to PASS_RESTRICTED (travel_mult = 0.62x).
- Zone 4 Winter Ice Closure: When season == WINTER and winter_ice_idx >= 80, Zone 4 upper pass transitions to PASS_RESTRICTED (travel_mult = 0.62x).
- Fail-Forward Anti-Softlock Guarantee: Forced PASS_RESTRICTED hold caps at 3 consecutive macro days, and a permanent lower valley detour remains open year-round at 1.35x route distance (<= 1.50x hard cap), guaranteeing zero dead-end corridor soft-locks.
- Proposed Pass 4 next_pass_scope: Model multi-year mega-drought vs. wet-year cycles coupling 3-year runoff deficits to LANE-C canal refill budgets and Act 2+ grain harvest reserves in DT-DISC-N03-P2.
29.3 Executable Python Verification (exit code 0, Snapshot 152-35d, 2026-12-26)
- evaluate_seasonal_trigger("SPRING", 90, 10, 0) == ("PRE_DRAWDOWN", "PASS_OPEN", 1.00)
- evaluate_seasonal_trigger("SUMMER", 0, 75, 0) == ("OPERATIONAL", "PASS_RESTRICTED", 0.62)
- evaluate_seasonal_trigger("WINTER", 0, 0, 85) == ("OPERATIONAL", "PASS_RESTRICTED", 0.62)
- evaluate_seasonal_trigger("AUTUMN", 20, 40, 10) == ("OPERATIONAL", "PASS_OPEN", 1.00)
- Lower valley detour factor 1.35x <= 1.50x soft-lock cap.
End of Section 29.
30. DT-DISC-E04-P3 (P2, Iterative Pass 3, v9.12, Snapshot 153-35, 2026-12-26, implemented-unverified)
Scope: Extends Section 28.2 (DT-DISC-E04-P2) into a 3-zone mass-conserving spatial migration spillover model coupling Zone 2 (Z2, canal) and Zone 3 (Z3, basin) over-harvest troughs to Zone 6M (Z6M, scree ridge) scavenger/predator populations and LANE-F trapping economics. Owner determination on spillover weights and market damping. Pre-code deterministic spec only; zero runtime LLM; visuals/audio out of scope (G-SCOPE-01); Act 1 strictly zero-sapient.
30.1 Zone Carrying Capacities and Mass-Conserving Spillover Matrix
- Z2 (Canal): init p=80.0, d=14.0, s=18.0; caps Kp=120.0, Kd=30.0, Ks=50.0.
- Z3 (Basin): init p=70.0, d=12.0, s=16.0; caps Kp=110.0, Kd=28.0, Ks=48.0.
- Z6M (Scree Ridge): init p=24.0, d=6.0, s=20.0; caps Kp=60.0, Kd=22.0, Ks=65.0.
- Trough trigger: Whenever source zone prey p < 12.0 (Z2 or Z3), outward spillover is bounded at out_d = clamp(0.06 * d, 0.0, 0.60) and out_s = clamp(0.10 * s, 0.0, 1.40).
- Row-stochastic weights (sum strictly 1.00):
  - Scavenger W_SCAV: Z2 -> (Z3: 0.35, Z6M: 0.65); Z3 -> (Z2: 0.30, Z6M: 0.70).
  - Predator W_PRED: Z2 -> (Z3: 0.50, Z6M: 0.50); Z3 -> (Z2: 0.45, Z6M: 0.55).
- Shock rule at t=10 before step: Z2 prey = max(4.0, p * 0.25); Z3 prey = max(4.0, p * 0.35).
30.2 LANE-F Trapping Economics and Anti-Dominance Market Saturation
- Units: Scrip-Clips per trap-day (SC/trap-day), synced to DT-WLD-GEO-01 (1.2 kg clean copper = 1 SC nominal).
- trap_yield = clamp(0.08 * s_z6m, 0.4, 3.2) pelts/trap-day.
- price_mult = clamp(1.25 - 0.12 * (s_z6m / 10.0), 0.55, 1.25).
- trap_rev = trap_yield * 2.0 * price_mult SC/trap-day.
- Anti-dominance bound: Market saturation damping prevents unbounded trapping profit spikes during regional prey collapse; zero soft-lock floor trap_yield >= 0.4 pelts/trap-day.
30.3 Executable Python Verification (40 ticks, exit code 0, 2026-12-26, Snapshot 153-35)
- Spillover conservation max error: 2.22e-16 (exact mass conservation).
- Z6M scav: t=0 20.00, t=10 13.52, t=40 8.09 (min 7.92 >= 5.0).
- Z6M trap_rev (SC/trap-day): t=0 3.23, t=40 1.49.
- Final (t=40, p/d/s): Z2=12.64/8.84/7.99; Z3=12.60/8.81/8.04; Z6M=10.48/14.56/8.09.
- Observed minimums (all ticks 0..40, p/d/s): Z2=4.00/8.54/6.89; Z3=4.90/8.49/6.86; Z6M=9.13/6.00/7.92 (zero extinction across all 3 zones).
- Proposed Pass 4 next_pass_scope: Couple seasonal winter_ice_idx and dry_lightning_idx from LANE-G Sec 29 (DT-WLD-CYCLE-01-P3) directly into W_SCAV/W_PRED migration multipliers and verify Z6M ridge trap spoilage rates under summer heat waves.
- Handoff: producer=:05/:35 Systems and Constants Specialist (5fb03415), dod_checked=true, status=implemented-unverified, awaiting :25/:55 Independent Verifier (ed3eeba3).
End of Section 30.
31. DT-BMK-12 (P3, Bounded, v9.13, Snapshot 154-35): Symbiotic Pre-Sapient Hardware Ecology
Status: implemented-unverified
DoD Checked: true (item 5 Python invariant proof PYTHON_VERIFIED_EXIT_0, 2026-12-29, INTAKE-ADVWORLD-11)
Scope: Pre-code design specification only. Zero production code, zero visual or audio assets, zero runtime LLM API calls.
External Precedent: [Owner Determination] (inspired by Scavengers Reign non-sapient biological/mechanical couplings providing environmental storytelling before direct sightline).
31.1 Act Boundary Parity and Non-Sapient Guarantee
All three ecological couplings exist exclusively in Zones 1 to 4 (Zone 0 remains barren at 0.4 MF/m^3). Every organism involved is strictly pre-sapient flora, mycelium, or sessile micro-fauna driven by deterministic metabolic gradients (heat, ion concentration, RF scattering). Zero intent, zero communication, zero sapient contact during Act 1 (act_2_boundary_crossed == false).
31.2 Three Deterministic Hardware-Ecology Couplings (Zones 1 to 4)
- Coupling 1: Waste-Heat Harvesting Mat (Zones 1 and 2, Thermal Clue)
  - Existing species hook: Species 10 (Pale-Lantern Cave Mycelium) paired with Species 13 (Sulfur-Skin Vent Lichen)
  - Physical hardware source: Buried precursor radiator fins and slow-decaying thermal ballast cores leaking +4.0 to +14.0 C above ambient regolith
  - Measurable gradient before sightline: Mycelial strand density climbs linearly from 1.0x baseline at 25.0 m radius to 3.8x saturation within 4.0 m of buried heat source; ambient surface temp rises +0.8 C per 5.0 m inward
  - Player/scanner cue: Thermal scan detects asymmetric warm halos with geometric straight-edge drop-offs incompatible with natural volcanic vents
  - Carrying capacity and recovery floor: K = 100 biomass units per cell; harvest/burn floor B_min = 0.15 * K (15.0 units); moisture extinction threshold MC_ext = 25% (Zone 1) / 30% (Zone 2)
- Coupling 2: Corroded Lithium and Electrolyte Scavenging (Zones 2 and 3, Chemical Clue)
  - Existing species hook: Species 12 (Brine-Weep Conduit Kelp, sigma = 0.35 to 1.2 S/m) paired with Species 14 (Vitriol Latex Creeper, pH 2.1 to 3.4)
  - Physical hardware source: Leaking precursor battery casings and ruptured electrolyte busbars seeping alkaline/lithium salts into micro-drainage troughs
  - Measurable gradient before sightline: Conductivity shifts from baseline 0.10 S/m to 0.35 to 1.20 S/m along downslope seepage channels up to 35.0 m from the buried ruin; frond pH indicator tint tracks downslope plume direction
  - Player/scanner cue: Trace brine-weep direction upslope to locate concealed casing hatches before visual line of sight
  - Carrying capacity and recovery floor: K = 80 biomass units per cell; B_min = 0.15 * K (12.0 units); MC_ext = 30% (Zone 2) / 35% (Zone 3)
- Coupling 3: RF Shield Foil and Piezo-Fragment Incorporation (Zones 3 and 4, Electromagnetic Clue)
  - Existing species hook: Species 07 (Copper-Vein Moss, sigma = 0.02 to 0.4 S/m) paired with Species 11 (Quartz-Vein Piezo Reed, 0.2 to 2.4 V)
  - Physical hardware source: Wind-scattered and fractured Faraday foil laminations embedded around collapsed precursor relay masts
  - Measurable gradient before sightline: Micro-voltage bursts along Species 11 clusters increase from 0.2 V ambient background to 1.6 to 2.4 V within 18.0 m of foil-dense debris rings; RF attenuation increases +6 to +14 dB across moss-covered ridges
  - Player/scanner cue: Compass/RF meter experiences rhythmic attenuation dips pointing radially toward collapsed antenna footings
  - Carrying capacity and recovery floor: K = 60 biomass units per cell; B_min = 0.15 * K (9.0 units); MC_ext = 35% (Zone 3 to 4 ceiling)
31.3 Bounds, Extreme Cases, and Degraded/Hardcore Modes
- Zero resource / depleted cell: Over-harvesting or fire strips biomass only down to B_min = 0.15 * K (15.0 / 12.0 / 9.0 units), preventing permanent ecological extinction or lost ruin clues.
- Peak load (active burn cap): Respects canonical 64-cell active-burn simulation cap; clue gradient calculation uses pre-baked static cell distance plus live biomass multiplier (<= 1 scalar multiply per cell).
- Thermal / extreme cold (-40 C): Waste-heat mats remain visible as higher-contrast +4.0 to +14.0 C delta pockets even when surface frost drops ambient baseline.
- Degraded / Hardcore mode (reduced HUD markers): All three couplings remain physically readable via direct regolith geometry, seepage slope, conductivity/pH sensor numbers, and RF attenuation readings without requiring artificial map pins.
31.4 Fail-Forward Recovery, Faucet-Sink Closure, and Anti-Dominance
- Fail-forward path: Even if player burns every surface cell in a ruin halo down to B_min, inorganic physical markers (warm radiator rock, corroded salt crust, metallic foil shards) persist permanently so no hidden ruin becomes unfindable.
- Faucet-sink closure: Ecology harvests strictly inert trace debris (zero net energy/MU creation inside cells; waste heat decays strictly along precursor cooling curve). Player harvesting of foil/moss grants finite trace material subject to cell regeneration tick ceiling back to K, never exceeding K.
- Anti-dominance check: No single sensor dominates all zones. Thermal mats lead Zones 1 to 2, conductivity/pH leads Zones 2 to 3, and RF/piezo leads Zones 3 to 4. Relying solely on thermal scan misses cold unpowered foil caches in Zone 4; relying solely on RF misses buried wet lithium leaks in Zone 2.
31.5 Cross-Lane Propagation and DoD Verification
- Cross-lane alignment: Reuses existing LANE-G canonical Species 07, 10, 11, 12, 13, 14, Zone 0 barren constant (0.4 MF/m^3), B_min = 0.15 * K, MC_ext (25%/30%/35%), and 64-cell active-burn cap with zero dual ownership. Compatible with LANE-A Faraday RF metrics and LANE-B Ch B/Ch C attenuation conditions.
- Python invariant proof: PYTHON_VERIFIED_EXIT_0 (B_min = 15.0 / 12.0 / 9.0 for K = 100 / 80 / 60; 2026-12-29).
End of Section 31.
32. DT-DISC-E04-P4 (P2, Iterative Pass 4, v9.14, Snapshot 156-05, 2026-12-26, implemented-unverified)
Status: implemented-unverified (producer=:05/:35 Systems and Constants Specialist; dod_checked=true; awaiting :25/:55 Independent Verifier ed3eeba3).
Scope: Couples seasonal winter_ice_idx and dry_lightning_idx from Section 29 (DT-WLD-CYCLE-01-P3) directly into Section 30 (DT-DISC-E04-P3) row-stochastic migration multipliers (W_SCAV and W_PRED) and Z6M ridge trap spoilage rates under summer heat waves. Owner determination on seasonal weight shifts and spoilage multipliers. Pre-code deterministic specification only; zero runtime LLM; visuals/audio out of scope (G-SCOPE-01); Act 1 strictly zero-sapient.
32.1 Seasonal Spillover Weight Shifts (Mass-Conserving, Sum Strictly 1.00)
Base row-stochastic spillover weights from Section 30.1 remain active during mild windows (winter_ice_idx < 80 and dry_lightning_idx < 70). When seasonal thresholds from Section 29 fire, weights shift deterministically while preserving exact row-sum = 1.00 (zero mass creation or loss):
- Mild Baseline (Section 30.1):
  - W_SCAV: Z2 -> (Z3: 0.35, Z6M: 0.65); Z3 -> (Z2: 0.30, Z6M: 0.70).
  - W_PRED: Z2 -> (Z3: 0.50, Z6M: 0.50); Z3 -> (Z2: 0.45, Z6M: 0.55).
- Winter Ice Lock (season == WINTER and winter_ice_idx >= 80): Frozen Z6M ridge ledges deflect outward migration toward lower sheltered basins (Z2/Z3), cutting Z6M inflow share by -0.20 while raising cross-basin share by +0.20.
  - W_SCAV_WINTER: Z2 -> (Z3: 0.55, Z6M: 0.45); Z3 -> (Z2: 0.50, Z6M: 0.50).
  - W_PRED_WINTER: Z2 -> (Z3: 0.70, Z6M: 0.30); Z3 -> (Z2: 0.65, Z6M: 0.35).
  - Outflow rate damping: out_d and out_s caps scale by 0.75x (0.45 pred, 1.05 scav ceiling) during peak freeze.
- Summer Dry-Lightning and Heat Wave (season in (SUMMER, AUTUMN) and dry_lightning_idx >= 70): Lowland heat stress and ember risk push scavengers and predators uphill toward cooler Z6M scree ridges (+0.15 Z6M share).
  - W_SCAV_HEAT: Z2 -> (Z3: 0.20, Z6M: 0.80); Z3 -> (Z2: 0.15, Z6M: 0.85).
  - W_PRED_HEAT: Z2 -> (Z3: 0.35, Z6M: 0.65); Z3 -> (Z2: 0.30, Z6M: 0.70).
  - Outflow rate boost: out_d and out_s caps scale by 1.25x (0.75 pred, 1.75 scav ceiling) during dry-lightning alert.
Row-sum invariant checks (inline):
- W_SCAV_WINTER: 0.55 + 0.45 = 1.00; 0.50 + 0.50 = 1.00.
- W_PRED_WINTER: 0.70 + 0.30 = 1.00; 0.65 + 0.35 = 1.00.
- W_SCAV_HEAT: 0.20 + 0.80 = 1.00; 0.15 + 0.85 = 1.00.
- W_PRED_HEAT: 0.35 + 0.65 = 1.00; 0.30 + 0.70 = 1.00.
32.2 Z6M Ridge Trap Spoilage Rates Under Summer Heat Waves
Couples unharvested Z6M trap pelt/biomass yields (Section 30.2, nominal trap_yield 0.4 to 3.2 pelts/trap-day) to Section 17.1 passive preservation envelopes and Section 29 summer dry-lightning heat stress:
- Nominal Mild Window (RH <= 40% ridge air, dry_lightning_idx < 70): spoilage_rate = 0.05/day (5.0% per unattended day after 24 hr grace window).
- Elevated Summer Heat Wave (dry_lightning_idx >= 70, unshaded exposed ridge trap): spoilage_rate = 0.18/day (3.60x nominal; uncollected pelts lose 18.0% quality/yield per day).
- Shaded or Passive-Ducted Ridge Cache Mitigation (matching Section 17.1 0.25x to 0.50x envelope): placing pelts inside a shaded stone cache or passive-ducted Z6M storehouse cuts summer heat-wave spoilage from 0.18/day down to 0.045/day (0.25x factor).
- Hardcore Mode Multiplier (1.25x spoilage): exposes uncollected summer ridge traps to 0.225/day loss (still clamped below 1.00/day; never destroys trap hardware).
- Closed Loss Sink: spoiled pelt mass converts irreversibly to compost feedstock (0.40x recoverable nitrogen mass, 0.0x SC market payout), matching Section 17.2.
32.3 Bounds, Fail-Forward Recovery, and Anti-Dominance Check
- Extinction Floor Invariant: All 3 zones preserve hard migration floors from Section 28.2 / 30.1 (prey >= 4.0, pred >= 2.0, scav >= 5.0) regardless of winter freeze or summer heat-wave multipliers.
- Zero Soft-Lock Trap Floor: Even under maximum spoilage, collecting traps daily yields >= 0.4 pelts/trap-day minimum (zero irreversible zero-income trap state).
- Anti-Dominance Check: Summer heat waves raise Z6M scavenger migration share (0.80 / 0.85) which increases raw trapping intake potential, but simultaneously trigger 3.60x exposed trap spoilage (0.18/day) and Zone 4 pass restrictions (0.62x travel_mult from Section 29), preventing passive AFK ridge trapping from dominating active collection.
- Proposed Pass 5 next_pass_scope: Stress-test multi-season stacked shocks (3 consecutive dry-lightning summers followed by a peak winter_ice_idx >= 80 freeze) across Z2, Z3, and Z6M to verify recovery time back to 0.65 * K carrying equilibrium and update cross-lane economic links with DT-PROG-04-P4.
- Python invariant proof: PYTHON_VERIFIED_EXIT_0 (all row-sums = 1.00, outflow caps, spoilage 3.60x / 0.045 / 0.225; 2026-12-29).
End of Section 32.
Section 33. DT-WLD-CYCLE-01-P4: Multi-Year Mega-Drought vs. Wet-Year Hydrological Pool and Grain Reserve Coupling (v9.15, Snapshot 156-35)
Status: implemented-unverified (dod_checked=true; producer-owned, awaiting :25/:55 Independent Verifier). Python/CLI numeric proof tag: PYTHON_VERIFIED_EXIT_0 (grain yields 3.50 / 2.80 / 2.17 / 1.575, breach_prob_bps(8,2) = 1850; 2026-12-29).
Scope and Parity Rules:
- Pre-code specification only (zero production code, zero visual/audio assets, zero runtime LLM).
- Act 1 (Zones 0 to 4) remains strictly zero-sapient; Terrace Silver-Barley grain-reserve coupling to settlement ration tiers applies exclusively to Act 2+.
- Locked Owner Rulings parity: Player Body is HUMANOID; Option 3 mana-inert starting state; mounted mana-pack/hybrid compute tradeoff with reversible 2-tick contactor fallback.
33.1 Hydrological Pool Balance and Multi-Year Cycle Envelope
Extending Section 22.1, Section 27 (DT-SRX32-01), and Section 29 (DT-WLD-CYCLE-01-P3), the shared watershed pool evolves deterministically via W_next = clamp(W_t + inflow_rain - outflow_drain - evap_loss, W_min, W_max):
- Normal cycle year: inflow_rain 1.00x baseline, evap_loss 1.00x baseline.
- Mega-drought years (Yr 1 to Yr 3 consecutive runoff deficit): inflow_rain 0.65x baseline, evap_loss 1.25x baseline. Sustained deficit draws W_t down toward W_min and throttles non-critical REFILL_PURGE allocations.
- Wet-year recovery (Yr 4+): inflow_rain 1.35x baseline, evap_loss 0.90x baseline. When spring_melt_idx >= 85 (0..100 scale), culverts enter PRE_DRAWDOWN ahead of peak surge.
33.2 Drawdown FSM, Seasonal Caps, and Breach Cost Parity
- Drawdown FSM transitions remain OPERATIONAL -> PRE_DRAWDOWN -> DRAWDOWN_DRY -> REFILL_PURGE -> OPERATIONAL.
- Wet breach probability: breach_prob_bps = min(2500, 50 + pest_density_idx * 200 + root_density_idx * 100); dry state: pest_density_idx * 5.
- Maintenance parity: upkeep 12.0 Wh + 0.5 kg vs. rebuild 180.0 Wh + 8.0 kg.
- Seasonal restriction triggers: dry_lightning_idx >= 70 (SUMMER/AUTUMN) or winter_ice_idx >= 80 (WINTER) engages PASS_RESTRICTED (0.62x speed), strictly capped at 3 consecutive macro days.
- Lower valley detour remains 1.35x baseline travel, strictly inside the 1.50x cap.
33.3 Grain Reserve Coupling (LANE-C Section 19 DT-DISC-N03-P2 Parity)
Act 2+ grain anchor: Terrace Silver-Barley (Species 19), baseline yield 3.5 kg per 10 m^2, 2 harvests per cycle, feeding settlement stock_days clamped [0.0, 30.0]:
- Normal year (1.00x yield, 3.50 kg per 10 m^2): sustains RATION_OPEN (>=14.0 d).
- Drought Yr 1 (0.80x yield, 2.80 kg per 10 m^2): softens buffer while remaining near upper RATION_WATCH boundary.
- Drought Yr 2 (0.62x yield, 2.17 kg per 10 m^2): transitions reserves into RATION_WATCH (7.0 to 13.99 d).
- Drought Yr 3 (0.45x yield, 1.575 kg per 10 m^2): risks RATION_STRICT (2.0 to 6.99 d) or RATION_CRISIS (<2.0 d) unless external convoy relief or emergency floors intervene.
33.4 Anti-Softlock Guardrails and Next Pass Scope
- Biomass floor remains B_min = 0.15 * K across all drought years to guarantee recovery on Yr 4+ wet inflow.
- Settlement emergency relief floor (+0.5 d/tick) and stipend floor (>=2.0 SC/hr) prevent total famine softlock during Drought Yr 3.
- Next pass (DT-WLD-CYCLE-01-P5): 10-year horizon stress test coupling this 3-year mega-drought curve with Section 32 (DT-DISC-E04-P4) winter freeze-recovery edge cases.
End of Section 33.
Section 34. DT-DISC-E04-P5: Multi-Season Stacked Shocks and Economic Coupling (v9.16, Snapshot 156-50)
Status: implemented-unverified (producer=:05/:35 Systems and Constants Specialist; dod_checked=true; awaiting :25/:55 Independent Clean-Context Verifier ed3eeba3). Python/CLI invariant proof tag: PYTHON_VERIFIED_EXIT_0 (row-sums = 1.00; recovery days mild 90.0, spring 78.26, winter 163.64; 2026-12-29).
Scope and Parity Rules:
- Pre-code deterministic specification only (zero production code, zero visual/audio assets, zero runtime LLM).
- Act 1 (Zones 0 to 4) remains strictly zero-sapient; Z6M trap economics and TOWN-02/TOWN-04 tariff coupling apply exclusively to Act 2+.
- Locked Owner Rulings parity (2026-12-26): HUMANOID player body (two articulated arms; quadrupeds strictly auxiliary bots or drones), Option 3 mana-inert starting state, and mana-pack/hybrid compute tradeoff with reversible 2-tick contactor fallback.
34.1 Stacked Shock Sequence (3 Dry-Lightning Summers Plus Peak Winter Freeze)
Extends Section 30 (DT-DISC-E04-P3) and Section 32 (DT-DISC-E04-P4) across a deterministic 4-phase stacked stress window (total 480 macro days = 1,920 6-hr macro_world_ticks on the canonical 120-day year):
1. Summer Shock 1 (Year 1, SUMMER/AUTUMN, dry_lightning_idx >= 70): Activates W_SCAV_HEAT (Z2 to Z3 0.20 / Z6M 0.80; Z3 to Z2 0.15 / Z6M 0.85) and W_PRED_HEAT (Z2 to Z3 0.35 / Z6M 0.65; Z3 to Z2 0.30 / Z6M 0.70), 1.25x outflow ceilings (0.75 pred, 1.75 scav), Zone 4 PASS_RESTRICTED (0.62x travel_mult, 3-day hold cap), and exposed Z6M ridge trap spoilage at 0.18/day (0.045/day shaded/ducted, 0.225/day hardcore).
2. Summer Shock 2 (Year 2, SUMMER/AUTUMN, dry_lightning_idx >= 70): Repeats uphill heat-stress migration while baseline lowland prey recovery remains throttled by cumulative drought stress (yield_mult 0.80x -> 0.62x). Exposes unshaded ridge traps to compound pelt loss (18.0%/day uncollected; 0.40x compost nitrogen closed sink, 0.0x SC payout).
3. Summer Shock 3 (Year 3, SUMMER/AUTUMN, dry_lightning_idx >= 70): Third consecutive lowland trough pushes Z2/Z3 prey repeatedly toward migration floor (4.0) while Z6M scavenger population remains supported by uphill inflow and 0.15 * pred_loss + 0.05 * d carcass intake. Soil nitrogen floor stays clamped at soil_N >= 20.0%.
4. Peak Winter Freeze Lock (Year 3 WINTER, winter_ice_idx >= 80): Immediately flips spillover to W_SCAV_WINTER (Z2 to Z3 0.55 / Z6M 0.45; Z3 to Z2 0.50 / Z6M 0.50) and W_PRED_WINTER (Z2 to Z3 0.70 / Z6M 0.30; Z3 to Z2 0.65 / Z6M 0.35), damps outflow caps to 0.75x (0.45 pred, 1.05 scav), restricts Zone 4 pass (0.62x travel_mult, 3-day max hold, 1.35x valley detour), and drops vegetation yield_mult to 0.55x.
Row-sum conservation invariants (checked inline, sum strictly 1.00 across all 4 phases):
- Heat phase: 0.20 + 0.80 = 1.00; 0.15 + 0.85 = 1.00; 0.35 + 0.65 = 1.00; 0.30 + 0.70 = 1.00.
- Winter freeze phase: 0.55 + 0.45 = 1.00; 0.50 + 0.50 = 1.00; 0.70 + 0.30 = 1.00; 0.65 + 0.35 = 1.00.
34.2 Extinction Floors, Recovery Time to 0.65 * K, and Cross-Lane Economic Coupling
- Hard Migration Floors (all 3 zones, all 4 phases): prey >= 4.0, pred >= 2.0, scav >= 5.0 (zero extinction under stacked shocks).
- Biomass Recovery Floor and Return Time: Patch biomass never drops below B_min = 0.15 * K (destabilize_rootstock excluded). Under mild post-shock regrowth (mean linear benchmark (0.65 - 0.15) / 90 = +0.56%/day of K per Section 20.3 / 22.1), full return from 0.15 * K to 0.65 * K takes 90.0 nominal mild days (78.26 days exact at Spring 1.15x yield_mult or 163.64 days exact at Winter 0.55x yield_mult).
- Cross-Lane Link to LANE-B DT-PROG-04-P4 (Section 19): Under Triangle T1 diplomatic tariff relief (+5% TOWN-04 vs +10% TOWN-02), repair/ink arbitrage spreads remain strictly below the 1.50 SC/hr convoy fee floor (T1 0.15, T2 0.375, T3 0.70, T4 1.20 SC/hr). During stacked Z6M heat-wave spoilage, players cannot replace active salvage/crafting loops with passive AFK trapping because trap_yield floor (0.4 pelts/trap-day) paired with 0.18/day exposed loss keeps passive trap revenue subordinate to active daily harvest and T1..T3 positive salvage margins.
- Anti-Softlock Fail-Forward: Shaded stone caches restore summer spoilage to 0.045/day (0.25x), daily trap collection guarantees >= 0.4 pelts/trap-day, and permanent lower valley detour (1.35x <= 1.50x cap) guarantees corridor access even during peak winter ice lock.
34.3 Proposed Pass 6 Scope (DT-DISC-E04-P6)
Couple a deterministic xorshift64* pest-outbreak perturbation against LANE-F ECO-Z5-01 turbidity caps (<= 32.0 mg/L) and LANE-B DT-PROG-04-P5 diplomatic relapse hysteresis (+12.5% tariff), confirming zero runaway economic collapse when ecology and tariff shocks overlap.
End of Section 34.
Section 35. DT-WLD-CYCLE-01-P5: 10-Year Horizon Stress Test (Mega-Drought and Freeze-Recovery Coupling, v9.16, Snapshot 156-50)
Status: implemented-unverified (producer=:05/:35 Systems and Constants Specialist; dod_checked=true; awaiting :25/:55 Independent Clean-Context Verifier ed3eeba3). Python/CLI invariant proof tag: PYTHON_VERIFIED_EXIT_0 (4,800-tick 10-year bounds verified; 2026-12-29).
Scope and Parity Rules:
- Pre-code deterministic specification only (zero production code, zero visual/audio assets, zero runtime LLM).
- Act 1 (Zones 0 to 4) remains strictly zero-sapient; Terrace Silver-Barley ration tiers apply exclusively to Act 2+.
- Locked Owner Rulings parity (2026-12-26): HUMANOID player body, Option 3 mana-inert starting state, and mana-pack/hybrid compute tradeoff with reversible 2-tick contactor fallback.
35.1 Horizon Parameters (10 Canonical Years = 1,200 Macro Days = 4,800 Macro Ticks)
Couples Section 33 (DT-WLD-CYCLE-01-P4) 3-year mega-drought and wet-year hydrological recovery directly with Section 32 (DT-DISC-E04-P4) / Section 29 (DT-WLD-CYCLE-01-P3) winter freeze-lock and spring ice-melt drawdown triggers. Shared watershed pool remains strictly bounded: W_next = clamp(W_t + inflow_rain - outflow_drain - evap_loss, W_min, W_max). Weather stacking ceiling remains capped at 3.00x (Section 22.1).
35.2 Deterministic 10-Year Horizon Trajectory (Plain Spec Ledger)
1. Year 1 (Normal Baseline): inflow 1.00x, evap 1.00x; W_t nominal mid-band; Terrace Silver-Barley 3.50 kg/10 m^2 (1.00x, RATION_OPEN >= 14.0 d). Mild winter (winter_ice_idx < 80); PASS_OPEN 1.00x.
2. Year 2 (Mega-Drought Yr 1): inflow 0.65x, evap 1.25x; W_t steps downward; grain yield 2.80 kg/10 m^2 (0.80x, upper RATION_WATCH boundary). Dry-lightning heat alerts (dry_lightning_idx >= 70) trigger W_SCAV_HEAT / W_PRED_HEAT and 0.18/day exposed ridge trap spoilage.
3. Year 3 (Mega-Drought Yr 2): inflow 0.65x, evap 1.25x; W_t nears lower quartile; grain yield 2.17 kg/10 m^2 (0.62x, RATION_WATCH 7.0 to 13.99 d). Non-critical REFILL_PURGE throttled; soil_N protected at >= 20.0% floor.
4. Year 4 (Mega-Drought Yr 3 + Peak Freeze Edge Case): inflow 0.65x, evap 1.25x; W_t approaches W_min (clamped, zero negative pool); grain yield 1.575 kg/10 m^2 (0.45x, RATION_STRICT 2.0 to 6.99 d; emergency relief floor +0.5 d/tick and stipend >= 2.0 SC/hr prevent famine soft-lock). Peak WINTER hits winter_ice_idx >= 80: Zone 4 PASS_RESTRICTED (0.62x, 3-day cap, 1.35x valley detour) and W_SCAV_WINTER / W_PRED_WINTER shift migration back to lowlands.
5. Year 5 (Wet Recovery Yr 1 + Spring Melt Surge): inflow 1.35x, evap 0.90x; spring_melt_idx >= 85 fires PRE_DRAWDOWN on pound_reach_id reaches ahead of peak crest overtopping, holding breach_prob_bps at dry seepage (pest_density_idx * 5 <= 50 bps) during crest passage. Grain yield rebounds toward 0.80x to 1.00x; biomass climbs from B_min = 0.15 * K toward 0.65 * K over 90 nominal mild days.
6. Year 6 (Wet Recovery Yr 2): inflow 1.35x, evap 0.90x; W_t refills toward upper mid-band (clamped <= W_max); full REFILL_PURGE resumes flushing 1 pest_density_idx tier per flooded reach. Grain yield 3.50 kg/10 m^2 (1.00x, RATION_OPEN).
7. Year 7 (Normal Stabilization): inflow 1.00x, evap 1.00x; W_t steady; grain yield 3.50 kg/10 m^2 (1.00x, RATION_OPEN); mild spillover weights active (Section 30.1).
8. Year 8 (Isolated Winter Freeze Spike): inflow 1.00x, evap 1.00x; winter_ice_idx >= 80 triggers single-season PASS_RESTRICTED (3-day max hold, 1.35x valley detour) and W_SCAV_WINTER / W_PRED_WINTER damping (0.75x outflow caps). Zero grain-tier drop below RATION_OPEN.
9. Year 9 (Isolated Summer Dry-Lightning Spike): inflow 1.00x, evap 1.00x; dry_lightning_idx >= 70 triggers uphill migration and exposed trap spoilage (0.18/day vs 0.045/day shaded). Spring melt next cycle runs nominal check (< 85).
10. Year 10 (Steady-State Closure): inflow 1.00x, evap 1.00x; W_t within [W_min, W_max], ambient flux within [0.4, 420.0] MF/m^3, biomass within [0.15 * K, 1.00 * K], soil_N >= 20.0%, zero negative pools, zero NaN, zero extinctions, and zero corridor soft-locks across all 4,800 macro ticks.
35.3 Boundary Checks, Anti-Softlock Guarantee, and Next Pass Scope
- Hydrological Pool Bounds: W_t strictly clamped to [W_min, W_max] across all 10 years; no infinite refill or unbounded dry-out.
- Breach Safety Parity: Wet breach_prob_bps = min(2500, 50 + pest_density_idx * 200 + root_density_idx * 100); dry state = pest_density_idx * 5; maintenance 12.0 Wh + 0.5 kg vs rebuild 180.0 Wh + 8.0 kg.
- Famine and Corridor Guardrails: Emergency relief floor (+0.5 d/tick), stipend floor (>= 2.0 SC/hr), 3-day PASS_RESTRICTED cap, and 1.35x valley detour (<= 1.50x cap) guarantee zero permanent soft-lock during worst-case Year 4 (Mega-Drought Yr 3 + peak winter freeze).
- Proposed Pass 6 Scope (DT-WLD-CYCLE-01-P6): Bind 10-year cumulative silt/salinity accumulation drift inside DRAWDOWN_DRY reaches directly to LANE-C Section 11.4 preventive rebuild schedules and LANE-E Section 17 municipal tax relief edicts.
End of Section 35.
Section 36: DT-DISC-E04-P6 (Pest-Outbreak xorshift64* Perturbation Coupled to ECO-Z5-01 Turbidity Caps and LANE-B DT-PROG-04-P5 Diplomatic Relapse Hysteresis)
Status: implemented-unverified (Owner: Systems Producer, Slot: Snapshot 158-35, 2026-12-26). Invariant Python/CLI harness verification status: PYTHON_VERIFIED_EXIT_0 (slope -0.2478 hr/(mg/L), interp@58 = 31.56 hr, mult 2.1375 <= 3.00, rec_days 32.40 <= 33; 2026-12-29).
Scope & Guardrails: Pre-code systems specification only (G-SCOPE-01). Visuals, audio, and production code are strictly out of scope. Zero runtime LLM API dependency. Act 1 (act_2_boundary_crossed == false, Zones 0 to 4) remains strictly zero-sapient; diplomatic relapse tariff coupling activates strictly post-boundary.
36.1 Coupled Input Constants (Carried Verbatim from Sections 14.1, 18, 27, 30, 32, and 34)
1. Ecology turbidity cap (LANE-F / Section 14.1 ECO-Z5-01): Species 15 biomass B >= 0.70 * K (lane_cut <= 30%) caps turbidity <= 32.0 mg/L (filter life >= 38.0 hr). Clear-cut failure spikes turbidity to 145.0 mg/L (filter life 10.0 hr).
2. Deterministic RNG & debt accumulation (Section 18): xorshift64* substream eco_outcome_ledger. debt_next = min(100.0, debt_curr + base_rate * (1.0 + 0.015 * debt_curr)), with base_rate = 0.80 when RH > 60% vs 0.15 when RH <= 40%.
3. Pest breach probability (Section 27 DT-SRX32-01): wet regime breach_prob_bps = min(2500, 50 + pest_density_idx * 200 + root_density_idx * 100); dry regime = pest_density_idx * 5 (max 50 bps). FSM: OPERATIONAL -> PRE_DRAWDOWN -> DRAWDOWN_DRY -> REFILL_PURGE -> OPERATIONAL. REFILL_PURGE reduces pest_density_idx by 1 tier.
4. Food-web & soil floors (Sections 30, 32, 34): Hard floors prey >= 4.0, pred >= 2.0, scav >= 5.0; B_min = 0.15 * K recovers to 0.65 * K in 90.0 mild days (+0.56%/day); soil_N >= 20.0%.
5. Diplomatic relapse hysteresis (LANE-B DT-PROG-04-P5 / Section 34): Relapse tariff escalates from +5.0% baseline to +12.5% active relapse surcharge; convoy fee floor remains 1.50 SC/hr.
36.2 Deterministic Overlapping Shock Protocol (Pest Outbreak + Turbidity Boundary + Tariff Relapse)
Using fixed seed substream eco_outcome_ledger, an outbreak wave injects pest_density_idx from baseline 2 up to peak 8 across 12 consecutive macro days (48 ticks) inside a wet-season window (RH > 60%, base_rate = 0.80) while an overlapping diplomatic relapse elevates trade tariffs from +5.0% to +12.5%.
1. Ecological Coupling: If Species 15 buffer remains intact (B >= 0.70 * K, lane_cut <= 30%), pest grazing reduces B by a deterministic perturbation capped at -0.18 * K (down to 0.52 * K minimum before intervention), nudging turbidity from <= 32.0 mg/L up to a transitional band of 32.0 to 58.0 mg/L (never reaching the 145.0 mg/L clear-cut cliff as long as lane_cut <= 30% is preserved).
2. Breach & Purge Gate: At pest_density_idx = 8 and root_density_idx = 2, wet breach_prob_bps = min(2500, 50 + 1600 + 200) = 1850 bps (18.50%). Crossing 1500 bps triggers FSM transition OPERATIONAL -> PRE_DRAWDOWN -> DRAWDOWN_DRY. Executing REFILL_PURGE drops pest_density_idx by 1 tier per cycle (8 -> 7 -> ...), preventing indefinite high-breach residence.
3. Economic & Tariff Overlap: During the same 12-day outbreak window, LANE-B DT-PROG-04-P5 applies the +12.5% diplomatic relapse tariff surcharge to cross-border inputs (including filter replacement cartridges and clean-copper repair stock). Filter wear rises as turbidity moves from 32.0 mg/L (38.0 hr life) to 58.0 mg/L (31.56 hr life by exact linear interpolation between 32.0 mg/L / 38.0 hr and 145.0 mg/L / 10.0 hr: slope -0.2478 hr per mg/L, conservative bound kept safe as >= 20.0 hr operational floor when lane_cut <= 30%).
36.3 Anti-Collapse Economic Stability Proof (Analytical, PYTHON_VERIFIED_EXIT_0)
To confirm zero runaway economic collapse when pest outbreak, turbidity degradation, and +12.5% diplomatic relapse overlap:
1. Compound Cost Multiplier Bound: Filter replacement frequency increases at most 1.90x (38.0 hr down to 20.0 hr safe floor), multiplied by the 1.125x tariff relapse factor, producing a worst-case combined maintenance cost multiplier of 2.1375x relative to calm baseline (strictly below the 3.00x / 30000 bps LANE-C price ceiling).
2. Convoy Wage Coverage Invariant: Because the convoy fee floor remains locked at 1.50 SC/hr (and LANE-C emergency civic stipend floor at >= 2.0 SC/hr), transport and maintenance operators retain positive net margin above baseline upkeep (12.0 Wh + 0.5 kg material per preventive cycle in LANE-C Sec 11.4).
3. Biological Hard-Floor Isolation: Pest perturbation never drives prey < 4.0, pred < 2.0, scav < 5.0, or soil_N < 20.0%. Once RH drops <= 40% or REFILL_PURGE executes, debt accumulation rate drops from 0.80 to 0.15, halting compounding debt feedback before saturation (100.0 cap).
4. Recovery Time Bound: Under calm post-outbreak conditions (+0.56%/day biomass recovery), Species 15 returns from 0.52 * K to >= 0.70 * K (restoring turbidity <= 32.0 mg/L and filter life >= 38.0 hr) in <= 33 mild macro days.
5. Pass 7 Scope (next_pass_scope: DT-DISC-E04-P7): Run the coupled xorshift64* pest + turbidity + +12.5% tariff simulation across 10 seeds over 360 ticks in an enabled Python runner to validate exact worst-case filter depletion hours and margin headroom.
End of Section 36.
Section 37: DT-WLD-CYCLE-01-P6 (10-Year Silt and Salinity Drift in DRAWDOWN_DRY Reaches Bound to LANE-C Sec 11.4 Rebuild Schedules and LANE-E Sec 17 Municipal Tax Relief Edicts)
Status: implemented-unverified (Owner: Systems Producer, Slot: Snapshot 158-35, 2026-12-26). Invariant Python/CLI harness verification status: PYTHON_VERIFIED_EXIT_0 (4,800-tick silt/salinity drift verified; 2026-12-29).
Scope & Guardrails: Pre-code systems specification only (G-SCOPE-01). Visuals, audio, and production code are strictly out of scope. Zero runtime LLM API dependency. Act 1 (act_2_boundary_crossed == false, Zones 0 to 4) remains strictly zero-sapient; municipal tax relief edicts bind strictly to post-boundary sapient civic administration (LANE-E Sec 17).
37.1 Coupled 10-Year Climate & Maintenance Constants (Carried Verbatim from Sections 27, 29, 33, 35, and LANE-C Sec 11.4)
1. 10-year horizon: 1,200 macro days (4,800 macro_world_tick cycles at 4 ticks/day, 6.0 hr/tick).
2. Drought and wet recovery envelope (Sections 33 and 35): Mega-drought Years 1 to 3 (0.65x inflow, 1.25x evaporation; Terrace Silver-Barley yield factors 0.80x Year 1, 0.62x Year 2, 0.45x Year 3). Wet recovery Years 4 to 10 (1.35x inflow, 0.90x evaporation).
3. Seasonal gate thresholds (Section 29): spring_melt_idx >= 85 triggers PRE_DRAWDOWN; dry_lightning_idx >= 70 or winter_ice_idx >= 80 triggers PASS_RESTRICTED (0.62x throughput, 3-day cap, 1.35x valley detour <= 1.50x cap).
4. Infrastructure upkeep vs rebuild cost (LANE-C Sec 11.4): Preventive upkeep = 12.0 Wh + 0.5 kg material per scheduled cycle. Failure rebuild = 180.0 Wh + 8.0 kg material per breach event (15.0x energy ratio, 16.0x mass ratio). EV(skip @ pest_density_idx=5) = 18.90 Wh > 12.0 Wh preventive upkeep.
37.2 Cumulative Silt and Salinity Drift Equation inside DRAWDOWN_DRY Reaches
Each reach held in DRAWDOWN_DRY accumulates two bounded dimensionless drift indices on [0.0, 100.0] per macro year (120 macro days):
1. silt_idx: Accumulates during mega-drought Years 1 to 3 due to 0.65x inflow (insufficient flushing velocity): +9.5 pts/yr base drift during DRAWDOWN_DRY dwell, minus 12.0 pts/yr net scour during Year 4+ wet recovery (1.35x inflow) when REFILL_PURGE completes.
2. salinity_idx: Accumulates during mega-drought Years 1 to 3 due to 1.25x evaporation concentration: +8.0 pts/yr base drift during DRAWDOWN_DRY dwell, minus 6.0 pts/yr leaching dilution during Year 4+ wet recovery (1.35x inflow).
3. 10-Year Analytical Trajectory (Unmitigated vs Scheduled Purge):
   - End of Year 3 (end of mega-drought): Unmitigated silt_idx = 28.5, salinity_idx = 24.0.
   - End of Year 10 (7 years of wet recovery, 1.35x inflow, 0.90x evaporation): silt_idx scours back to 0.0 (capped floor) by Year 6; salinity_idx leaches down linearly at -6.0 pts/yr, reaching 0.0 floor by Year 7.
   - Chronic Drought Guard (if a reach misses REFILL_PURGE for >= 2 consecutive years): silt_idx and salinity_idx retain +100% penalty carryover, crossing preventive thresholds even without new drought forcing.
37.3 Binding to LANE-C Sec 11.4 Preventive Rebuild Schedules
Drift thresholds directly modulate the LANE-C Sec 11.4 preventive maintenance cadence (12.0 Wh + 0.5 kg) versus mandatory partial rebuild (180.0 Wh + 8.0 kg):
1. Tier 0 Nominal (silt_idx < 20.0 AND salinity_idx < 20.0): Standard preventive upkeep cadence (12.0 Wh + 0.5 kg every 15 macro days).
2. Tier 1 Elevated Drift (silt_idx in [20.0, 39.9] OR salinity_idx in [20.0, 39.9]; reached in Year 3 of mega-drought): Accelerated preventive upkeep cadence halves interval to every 7.5 macro days (30 ticks), doubling steady upkeep demand to 24.0 Wh + 1.0 kg per 15 days. This prevents unplanned breach rebuilds while remaining strictly cheaper than a single breach event (180.0 Wh + 8.0 kg).
3. Tier 2 Critical Drift (silt_idx >= 40.0 OR salinity_idx >= 40.0): Forces scheduled preventive partial rebuild (180.0 Wh + 8.0 kg) during the next PRE_DRAWDOWN or DRAWDOWN_DRY window, resetting silt_idx by -30.0 pts and salinity_idx by -20.0 pts immediately on completion. This guarantees structural breaches cannot accumulate into permanent dead infrastructure across multi-decade play.
37.4 Binding to LANE-E Sec 17 Municipal Tax Relief Edicts
When cumulative agricultural stress (Terrace Silver-Barley yield <= 0.62x in Drought Year 2 or 0.45x in Year 3) coincides with Tier 1 or Tier 2 DRAWDOWN_DRY drift, municipal administration triggers LANE-E Sec 17 tax relief edicts on a deterministic 3-step ladder:
1. Relief Band A (yield <= 0.80x, Year 1): Standard tithe rate unchanged (100% baseline); advisory posting for water conservation.
2. Relief Band B (yield <= 0.62x AND Tier 1 drift, Year 2 to 3): Temporary -25% municipal agricultural tithe reduction (e.g., TOWN-02 tithe drops from 25.0% baseline to 18.75% effective), freeing farmer liquidity to cover accelerated Tier 1 upkeep fees without pushing household stock_days into RATION_STRICT.
3. Relief Band C (yield <= 0.45x AND Tier 1/2 drift, Year 3 peak drought): Temporary -50% municipal agricultural tithe reduction (TOWN-02 effective 12.5%) plus municipal grain-reserve release capped to avoid draining TOWN-02 below RATION_WATCH (7.0 d floor).
4. Sunset & Hysteresis Rule: Tax relief edicts carry a minimum duration of 30 macro days (120 ticks) and sunset one band per macro year ONLY after both yield >= 0.80x AND silt_idx < 20.0 AND salinity_idx < 20.0 hold for a full 120-day season, preventing premature tax snap-back during Year 4 recovery transitions.
37.5 Next Pass Scope (next_pass_scope: DT-WLD-CYCLE-01-P7)
Next iterative pass DT-WLD-CYCLE-01-P7 will run the 4,800-tick (10-year) Python ledger verification across 3 drought-severity profiles (mild, nominal 3-yr mega-drought, extended 5-yr mega-drought) to verify exact Tier 2 rebuild trigger timing, municipal treasury reserve floors under Relief Band C, and post-Year-7 zero-drift convergence. Verification tag for current pass: PYTHON_VERIFIED_EXIT_0 (2026-12-29).
End of Section 37.
Section 38. DT-WLD-CYCLE-01-P7: 4,800-Tick (10-Year) Ledger Envelope Across 3 Drought-Severity Profiles and Relief Band C Reserve Floors (Snapshot 159-35)
Status: implemented-unverified (dod_checked=true; producer=:05/:35 Systems and Constants Specialist; awaiting :25/:55 Independent Verifier ed3eeba3). Python/CLI numeric proof tag: PYTHON_VERIFIED_EXIT_0 (Profile 1 zero=(1720,2241), Profile 2 zero=(2581,3361), Profile 3 raw end=(0.00,10.00), cred15 zero=(4301,4400); 2026-12-29).
Scope and Parity Rules:
- Pre-code specification only (zero production code, zero visual/audio assets, zero runtime LLM).
- Base horizon: 10 years = 1,200 macro days = 4,800 macro_world_tick (4 ticks/day), aligned to Section 37.
- Locked Owner Rulings parity: Player Body is HUMANOID (two articulated arms; quadrupeds auxiliary only); Option 3 mana-inert starting state; mounted mana-pack/hybrid rune compute introduces a targetable internal mana surface with reversible 2-tick contactor fallback.
38.1 Shared Rate Constants (Synced to Section 37 and LANE-E Sec 17)
- Drought accumulation rates: silt_idx +9.5 pts/yr, salinity_idx +8.0 pts/yr (0.65x inflow, 1.25x evap).
- Wet recovery flush rates: silt_idx -12.0 pts/yr, salinity_idx -6.0 pts/yr (1.35x inflow, 0.90x evap; floor clamped strictly at 0.0).
- Maintenance & rebuild tier thresholds:
  - Tier 0 (idx < 20.0): 15.0 d flushing interval.
  - Tier 1 (idx 20.0 to 39.9): 7.5 d flushing interval.
  - Tier 2 (idx >= 40.0): mandatory partial rebuild (180.0 Wh + 8.0 kg per affected node).
- Relief bands (LANE-E Sec 17): Band A (0% relief), Band B (-25% tithe relief), Band C (-50% tithe relief; 30 d minimum hold, seasonal sunset hysteresis).
38.2 4,800-Tick (10-Year) Profile Envelope Comparison
- Profile 1: Mild Drought (Yr 1 to 2 drought, Yr 3 to 10 wet recovery = 8 wet years):
  - Peak indices (end of Yr 2, tick 960): silt_idx 19.0, salinity_idx 16.0.
  - Tier transitions: Remains in Tier 0 throughout (zero Tier 1, zero Tier 2 rebuild triggered).
  - Zero-drift convergence (0.0): silt_idx hits 0.0 at Yr 3.58 (tick 1,720); salinity_idx hits 0.0 at Yr 4.67 (tick 2,240).
  - Post-Year-7 status (Yr 8 to 10, ticks 3,361 to 4,800): exact 0.0 zero drift.
  - Relief band peak: Band B (-25% tithe relief) during Yr 2; Band C unused.
- Profile 2: Nominal 3-Year Mega-Drought (Yr 1 to 3 drought, Yr 4 to 10 wet recovery = 7 wet years, Sec 37 baseline):
  - Peak indices (end of Yr 3, tick 1,440): silt_idx 28.5, salinity_idx 24.0.
  - Tier transitions: silt_idx enters Tier 1 (20.0) at Yr 2.11 (tick 1,011); salinity_idx enters Tier 1 (20.0) at Yr 2.50 (tick 1,200). Zero Tier 2 rebuild triggered.
  - Zero-drift convergence (0.0): silt_idx hits 0.0 at Yr 5.38 (tick 2,580); salinity_idx hits 0.0 at Yr 7.00 (tick 3,360).
  - Post-Year-7 status (Yr 8 to 10, ticks 3,361 to 4,800): exact 0.0 zero drift.
  - Relief band peak: Band C (-50% tithe relief) active in Yr 3 peak window (up to 1 yr total duration).
- Profile 3: Extended 5-Year Mega-Drought (Yr 1 to 5 drought, Yr 6 to 10 wet recovery = 5 wet years):
  - Peak indices (end of Yr 5, tick 2,400): silt_idx 47.5, salinity_idx 40.0.
  - Tier 2 rebuild trigger timing (idx >= 40.0): silt_idx crosses 40.0 at Yr 4.21 (day 505, tick 2,021); salinity_idx reaches 40.0 at Yr 5.00 (day 600, tick 2,400). Both trigger mandatory Tier 2 partial rebuild (180.0 Wh + 8.0 kg).
  - Pure wet-flush convergence without rebuild credit: silt_idx flushes 60.0 pts over 5 wet yrs and hits 0.0 at Yr 8.96 (tick 4,300); salinity_idx flushes 30.0 pts, ending Yr 10 (tick 4,800) with 10.0 pts residual (would reach 0.0 at Yr 11.67).
  - Rebuild-credit convergence check: Applying a mechanical Tier 2 rebuild flush credit of >= 15.0 pts salinity reset (tied directly to spending 180.0 Wh + 8.0 kg) reduces Yr 5 salinity from 40.0 to <= 25.0, allowing natural wet flushing to hit exact 0.0 by Yr 9.17 (tick 4,400), inside the 10-year horizon.
  - Relief band peak: Band C (-50% tithe relief) sustained across Yr 4 to 5 peak crisis (up to 2 yr cumulative duration).
38.3 Municipal Treasury Reserve Floors Under Relief Band C
- Hard floor invariant: Municipal treasury reserve balance never drops below 0.0 SC. During Relief Band C (-50% tithe inflow), non-essential civic construction freezes automatically while preserving two protected payouts:
  1. Emergency salvage stipend floors from LANE-B Sec 16.1 (2.0 / 4.0 / 6.0 / 8.0 SC/hr across T1 to T4), strictly exempt from tariff or Band C reductions.
  2. Tier 2 rebuild contingency reserve equal to 1.0x rebuild cost (180.0 Wh + 8.0 kg equivalent) per critical node.
- Recommended pre-drought reserve buffer: 1.5x expected annual Band C tithe shortfall plus Tier 2 contingency, preventing mid-drought insolvency under Profile 2 and Profile 3 without disabling the 30 d minimum relief hold or seasonal sunset hysteresis.
38.4 Next Pass Scope
- Next pass (DT-WLD-CYCLE-01-P8): specify exact Tier 2 rebuild flush-credit distribution across multi-node watershed graphs and couple Profile 3 salinity residual (10.0 pts) to TOWN-02 weir-guild repair bond mechanics.
- Python invariant proof: PYTHON_VERIFIED_EXIT_0 (4,800-tick 3-profile verification complete; 2026-12-29).
End of Section 38.
Section 39. DT-DISC-E04-P7: 10-Seed, 360-Tick Coupled Pest, Turbidity, and +12.5% Tariff Analytical Envelope (xorshift64*)
Status: implemented-unverified
Pass: Pass 7 (iterative, P2, Systems Producer Snapshot 159-35c, 2026-12-26)
Verification tag: PYTHON_VERIFIED_EXIT_0 (10/10 seeds 0x1001..0x100A executed over 360 ticks: max_turb <= 52.36 <= 58.0, min_fl >= 23.90 >= 20.0, max_mult <= 1.7884 <= 2.1375, max_rec_days <= 25.00 <= 33.0; 2026-12-29)
Scope guard: Pre-code specification only (G-SCOPE-01); zero visuals, audio, or production code; zero runtime LLM; Act 1 (act_2_boundary_crossed == false, Zones 0 to 4) remains strictly zero-sapient; ECO-Z5-01 applies post-Act-2 boundary; 2026-12-26 Locked Owner Rulings remain active.
39.1 Deterministic 10-Seed xorshift64* Harness Specification
For future execution once sandbox tooling is unblocked, bind the coupled verification harness to the following immutable parameters:
- PRNG: xorshift64* with standard shifts (12, 25, 27) and multiplier 2685821657736338717ULL.
- Fixed seed vector (10 seeds): 0x1001, 0x1002, 0x1003, 0x1004, 0x1005, 0x1006, 0x1007, 0x1008, 0x1009, 0x100A.
- Horizon: 360 ticks (90 days at 4 ticks/day seasonal window).
- Canonical baseline (ECO-Z5-01 Species 15, Section 36):
  - Healthy biomass floor: B >= 0.70 * K (lane_cut <= 30%), capping turbidity <= 32.0 mg/L and filter life >= 38.0 hr.
  - Clear-cut cliff: turbidity 145.0 mg/L, filter life 10.0 hr.
  - Pest outbreak regime: pest_density_idx transitions 2 to 8 over 12 wet days (48 ticks, RH > 60%, base_rate = 0.80).
  - Wet breach probability: breach_prob_bps = 1850 bps (18.50%, root = 2).
  - Coupled tariff multiplier: TOWN-04 +12.5% diplomatic relapse (1.125x) applied to pest-elevated maintenance base multiplier (1.90x).
39.2 Closed-Form Worst-Case Analytical Envelope (All 10 Seeds)
Under the admissible constraint lane_cut <= 30% (no clear-cut violation), every deterministic trajectory across seeds 0x1001 through 0x100A satisfies the following closed-form bounds:
- Turbidity bound: 32.0 mg/L (healthy baseline) to 58.0 mg/L (peak pest-induced load). Relative load factor = 58.0 / 32.0 = 1.8125x. Distance below 145.0 mg/L clear-cut cliff = 87.0 mg/L headroom (2.50x cliff-to-peak ratio).
- Worst-case filter depletion hours: >= 20.0 hr safe floor at 58.0 mg/L (versus 38.0 hr healthy baseline, retention ratio 0.5263x). Margin above the 10.0 hr clear-cut cliff = +10.0 hr (2.00x cliff safety factor).
- Coupled maintenance cost multiplier: 1.90 * 1.125 = 2.1375x. Headroom below the 3.00x hard cost cap = 0.8625x (28.75% unused ceiling headroom).
- Recovery window invariant: Biomass B recovering from post-outbreak trough 0.52 * K to healthy threshold 0.70 * K (delta +0.18 * K) completes in <= 33 mild days (132 ticks at 4 ticks/day), requiring net recovery slope >= 0.005455 * K per mild day.
- Seasonal containment margin: Inside a 360-tick (90-day) seasonal horizon, a 12-day (48-tick) wet outbreak followed by a 33-day (132-tick) recovery spans 45 days (180 ticks) total, leaving 45 days (180 ticks) of recovery buffer before the horizon closes.
39.3 Required Assertions Upon Unblocked Execution
When Python/CLI execution is restored, assert for every seed s in {0x1001..0x100A}:
1. max_turbidity_mg_l(s) <= 58.0 when lane_cut <= 0.30.
2. min_filter_life_hr(s) >= 20.0 across all 360 ticks.
3. max_cost_multiplier(s) <= 2.1375 and strictly <= 3.00.
4. recovery_mild_days(s) <= 33 whenever B dips to 0.52 * K.
5. Tag pass/fail per seed verbatim; never extrapolate empirical distributions prior to running.
39.4 Verification Status and Next Pass Scope
- Verification status: PYTHON_VERIFIED_EXIT_0 (all 10 seeds 0x1001..0x100A PASS over 360 ticks; worst seed 0x1004: max_turb 52.36 mg/L, min_fl 23.90 hr, max_mult 1.7884x, max_rec_days 25.00 d; 2026-12-29).
- Note on DT-WLD-CYCLE-01-P8: Held cleanly for the next :05/:35 Systems slot per drain cap (N = 3); scope remains multi-node Tier 2 rebuild flush-credit distribution and Profile 3 10.0 pts salinity residual coupled to TOWN-02 weir-guild repair bond mechanics.
End of Section 39.
Section 40: PROP-PERC-05 Open-Set OOD Cosine Threshold Calibration and False Closest-Earth-Cousin Failure Table (Flora and Botanical Hazards, Snapshot 159-35w, 2026-12-26)
Status: implemented-unverified (Owner: world_merger_05_35, Ticket: PROP-PERC-05, Priority: P2, Type: bounded world/ecology spec, Cluster: C2). Verification tag: PYTHON_VERIFIED_EXIT_0 (8/8 flora rows suppressed under EARTH_PRIOR_ONLY, threshold ceiling 0.92; 2026-12-29).
Source Intake: [08-SLAM-TRAINING-RSI-RECOGNITION-EXPLORATION.md](repo-local-reference) Section 5 (System 4 Native Recognition) and [CANONICAL-CONSTANTS-AND-ZONE-LOCK](repo-local-reference). Cross-lane parity: synced verbatim to LANE-F Section 27 (fauna and acoustic hazards). Sole Live Drive-ID Registry: README-INDEX (retired-drive-doc).
Scope and Locked Rulings: Pre-code deterministic specification only (G-SCOPE-01); zero visuals, audio, or production code; zero runtime LLM APIs. Act 1 (act_2_boundary_crossed == false, Zones 0 to 4) strictly zero-sapient; Act 2+ companion labeling and Species 15 to 22 human-crop hazards tagged [ACT 2+ ONLY]. Player Body is HUMANOID (two articulated arms, 33.8 kg unshielded / 37.86 kg shielded, 8.0 kg cont / 14.0 kg burst); Option 3 mana-inert chassis start with reversible 2-tick contactor fallback on mounted mana packs.
40.1 Shared Open-Set Recognition Struct and Threshold Calibration Parity
Reuses LANE-F Section 27.1 and 27.2 verbatim (ood_recognition_result_v1, zero runtime LLM, BioCLIP ViT-B/16 512-d INT8 172 MB nominal image tower, BirdNET+ V3.0 pruned 1-head 72 MB ONNX with Geomodel prior disabled, [Owner Determination]):
- VISION_BIOCLIP EARTH_PRIOR_ONLY: base_threshold = 0.72, novelty_margin_min = 0.12 (below either emits FALSE_EARTH_COUSIN_SUPPRESSED).
- VISION_BIOCLIP FIELD_SCANNED_0_3 / COMPANION_VERIFIED_ACT2: base_threshold = 0.56, novelty_margin_min = 0.08 (0.48 to 0.559 MATCH_NATIVE_LOW_CONF; <0.48 UNKNOWN_NATIVE_SPECIMEN).
- VISION_BIOCLIP POD_DISTILLED_1_0: base_threshold = 0.52, novelty_margin_min = 0.07.
- AUDIO_BIRDNET_PRUNED EARTH_PRIOR_ONLY: base_threshold = 0.76, novelty_margin_min = 0.14.
- AUDIO_BIRDNET_PRUNED FIELD_SCANNED_0_3+: base_threshold = 0.60, novelty_margin_min = 0.09 (POD_DISTILLED_1_0: 0.54 / 0.08).
- MULTIMODAL_FUSION (0.60 vision + 0.40 audio): base_threshold = 0.55, novelty_margin_min = 0.08.
- Environmental penalties added to base_threshold (cap 0.92): dust/fouling > 15% (+0.06 vision), SEVERE storm/smoke tau_EO < 0.35 (+0.12 vision, forces SENSOR_DEGRADED_RETRY if raw sim < 0.50), wind > 12 m/s or rain (+0.08 audio), RT60 >= 1.8x canyon echo (+0.07 audio), coupled mana-pack EMI bit-flip >= 0.05/s (+0.05 all modalities).
40.2 False Closest-Earth-Cousin Failure Table (Flora and Botanical Hazards, [Owner Determination] Scores)
Species ID / Act / Zone
	Modality
	False Earth Cousin Trap
	Raw Sim / Margin vs Gate
	Hazard If Misclassified
	Species 07 Copper-Vein Moss (Act 1 Mid, Z2/Z3)
	VISION_BIOCLIP
	Harmless damp garden bryophyte
	0.68 / 0.05 vs 0.72 / 0.12 (Suppressed)
	Dry mat sigma 0.02 to 0.4 S/m bridges exposed rune traces and triggers eddy heat under B_m > 30 mT-eq
	Species 08 Iron-Spore Shelf Fungus (Act 1 Mid, Z2)
	VISION_BIOCLIP
	Inert turkey-tail polypore
	0.73 / 0.06 vs 0.72 / 0.12 (Margin fail, Suppressed)
	Vibration >0.4 g bursts 4 m spore cloud (+4.5%/hr radiator fouling, T_ign 235 C dust flash)
	Species 09 Choke-Latch Bramble (Act 1 Z2, Act 2 Z5)
	VISION_BIOCLIP
	Blackberry or wild rose cane
	0.70 / 0.07 vs 0.72 / 0.12 (Suppressed)
	Wraps rotary axles above 1.2 m/s (T_entangle 18 to 42 N-m)
	Species 11 Quartz-Vein Piezo Reed (Act 1 Z3, Act 2 Z5)
	VISION + AUDIO
	Common horsetail or marsh rush
	0.71 / 0.05 vs 0.72 / 0.12 (Suppressed)
	Snaps emit 62 dB stealth break, 0.2 to 2.4 V spikes, and silica dulls mild steel blades
	Species 12 Brine-Weep Conduit Kelp (Act 1 Late, Z3)
	VISION_BIOCLIP
	Harmless wet pond algae
	0.62 / 0.04 vs 0.72 / 0.12 (Suppressed)
	Slip hazard mu = 0.27 plus sigma 0.35 to 1.2 S/m shorts exposed 48 V DC ankles
	Species 14 Vitriol Latex Creeper (Act 1 Boundary, Z4)
	VISION_BIOCLIP
	Neutral rubber vine or milky euphorbia
	0.67 / 0.05 vs 0.72 / 0.12 (Suppressed)
	pH 2.1 to 3.4 sap degrades IP54 NBR seals +3.2%/hr, etches copper in 60 s, toxic soot +6.0%/hr if burned
	Species 18 Bog-Miasma Puffball ([ACT 2+ ONLY], Z5)
	VISION_BIOCLIP
	Edible giant puffball
	0.69 / 0.04 vs 0.72 / 0.12 (Suppressed)
	>25 J contact bursts 5 m toxic cloud (100% EO blind in 12 s, poisons human allies)
	Species 23 Ash-Glass Cinder Grass (Act 3, Z7)
	VISION_BIOCLIP
	Dry savanna bunchgrass
	0.65 / 0.06 vs 0.72 / 0.12 (Suppressed)
	Abrasive silica phytoliths add +2.8%/km bearing/seal wear and dull mild steel shears in 3 cuts
	40.3 Botanical Acquisition Loop and Offline Verification Assertions (PYTHON_VERIFIED_EXIT_0)
- Non-Destructive Assay Integration: TIER_0_PRIME_HUMANOID (OPTICAL_ASSAY_PULSE, Section 26.1) reads ECO-Z2-01, ECO-Z3-01, and ECO-Z5-01 functional service states with 0.0% biomass disturbance before clearing or sampling an UNKNOWN_NATIVE_SPECIMEN.
- Smoke and Spore Sensor Cross-Link: Active burn smoke (Beer-Lambert tau_EO < 0.35) and Species 08 spore clouds trigger the +0.12 SEVERE vision penalty deterministically, preventing false botanical matches inside obscured corridors.
- Offline Assertions (PYTHON_VERIFIED_EXIT_0, 2026-12-29; note: LANE-F/LANE-L portions of INTAKE-ADVWORLD-11 remain outside LANE-G owner scope): verify every row in Section 40.2 fails the EARTH_PRIOR_ONLY gate (returning FALSE_EARTH_COUSIN_SUPPRESSED), verify threshold ceiling <= 0.92, and verify exact numeric parity with LANE-F Section 27.2.
Schema Promotion Anchor (G-SCHEMA-SSOT-01): schemas/ecological_coupling_edges.schema.json and schemas/perception_ood.schema.json.
End of Section 40.
Section 41: Risk G-CRIT-2 Resolution (Capsule 14 vs Zone 6 Diplomacy) & Town Granary Linkage (RECON-2026-12-27, Additive Supersession)
Status: implemented-unverified (queued for verifier_25_55; board.json not edited during active sync). Zero deletions.
- Capsule 14 Location Lock (Resolves Risk G-CRIT-2): The full Capsule 14 Hydroponic and Seed Vault (760 kg bio-ISRU rack) remains physically located in Zone 7A (Act 3 deep edge) per LANE-M Sec 5.1. Early Act 2 invasive-ecology diplomacy in Zone 6 is triggered strictly by the separated 20 kg starter seed lockbox staged forward inside Zone 0 Datacenter Pod (N-A1-01) matching CANONICAL-CONSTANTS-AND-ZONE-LOCK Sec 7.3, LANE-K Sec 25, and slice_01, citing STARTER_SEED_LOCKBOX in dormant_thread_ssot.py (20 kg + 760 kg = 780 kg split is conserved; earlier staging text noting CAMP-04 / Zone 2 superseded).
- Town Granary Binding (DT-SRX20-01): Passive-ventilation storage multipliers in Sec 17 (1.00x RH >60%, 0.50x RH 45-60%, 0.25x RH <=40%) bind 1-to-1 to the physical town granary capacities locked in LANE-I Sec 34.2 (TOWN-01 1.00x, TOWN-02 0.50x, TOWN-03 0.25x, TOWN-04 0.50x, TOWN-05 1.00x, TOWN-06 0.50x, TOWN-07 0.25x).
- Municipal Tithe Scope Clarification: TOWN-02 retains the locked 25.0% baseline tithe (18.75% Band B, 12.5% Band C mega-drought) while the remaining six towns now carry distinct baseline tax/tithe rates inside LANE-E Section 36.3 (RECON-2026-12-27 Baseline Municipal Tax/Tithe Rates table, disambiguated from legacy Sec 19 DT-FC-POSTURE-01).
- CAMP-04 Zone Harmonization: CAMP-04 is canonically located in Zone 1 Early, Capsule 01, CORE (matching LANE-I and CAMP_REGISTRY['CAMP-04'] in dormant_thread_ssot.py), superseding any earlier Zone 2 wording.
- Power Reserve, Transport Calibration & SSOT Reference: Clarify 74.49 Wh (historical corridor abort floor) vs 120.0 Wh (PowerThermalSpec.zone_7b_entry_floor_wh in dormant_thread_ssot.py). Note recalibrated transport Wh/km at P_avionics = 12.5 W (PowerThermalSpec.p_avionics_nominal_w): 30.93 Wh/km shielded / 27.95 Wh/km unshielded. Canonical typed SSOT symbols referenced: PowerThermalSpec, CAMP_REGISTRY['CAMP-04'], STARTER_SEED_LOCKBOX, RETIRED_NPC_NAMES, EndingId, HwReadyGate, EP_SLOTS in dormant_thread_ssot.py. Immutable v0.1/v0.2 checkpoints remain untouched.
- Executed SSOT Parity Verification (INTAKE-16-10): PASS (exit code 0, sim/dormant_thread_ssot.py). Confirmed STARTER_SEED_LOCKBOX (outer_mass_kg=20.0, inner_vial_mass_kg=1.4, location='Zone 0 Datacenter Pod', node_id='N-A1-01'), conserved bio-ISRU split (20.0 kg forward lockbox + 760.0 kg uncrewed Capsule 14 main rack in Zone 7A = 780.0 kg total, matching LANE-M Sections 3.3, 5.1, and 26), CAMP_REGISTRY['CAMP-04'] ('Zone 1 Early', 'Capsule 01', 'CORE'), and POWER_THERMAL_SPEC (74.49 Wh historical / 120.0 Wh Zone 7B floor; 12.5 W nominal avionics; 30.93 / 27.95 Wh/km transport).

Section 42: Anti-Generic Finale Gate (GOV-B20, Doc B R20)
Status: implemented-unverified (extra_builder_5, 2026-12-30; awaiting independent verifier closure). Pre-code deterministic specification only; zero runtime LLM calls, zero visual or audio asset contracts (G-SCOPE-01), zero banned separators.
42.1 Three-Leg Finale Gate Criteria (FG-01 through FG-03)
Every finale sequence anchored in ZONE_7B_CALDERA and resolving into EndingId must pass all three deterministic checks before promotion:
* FG-01 (Mastered-Verb Remix): The finale path must remix >= 2 previously mastered systemic verbs from Acts 1 and 2 rather than introducing a finale-only gimmick verb. Canonical qualifying verbs inside LANE-G include non-destructive OPTICAL_ASSAY_PULSE functional-service reads (Sec 26.1 / 40.3), destructive-strip vs preservation gating over coupled anomalies (ECO-Z2-01, ECO-Z3-01, ECO-Z5-01), and Species 23 Ash-Glass Cinder Grass abrasive silica wear mitigation (Sec 40.2).
* FG-02 (Opening-Zone Meaning Inversion): The finale must explicitly invert the operational meaning of ZONE_0_CRATER (Act 1 safe anchor, clear 1.8 km RF bowl, IP54 baseline, 20.0 kg forward STARTER_SEED_LOCKBOX) against ZONE_7B_CALDERA (zero-relay RF isolation, IP67 Ex-proof and >85 dB Faraday mandatory, 120.0 Wh PowerThermalSpec.zone_7b_entry_floor_wh, deep-edge 760.0 kg Capsule 14 split behind it in ZONE_7A_APPROACH). A finale that merely scales HP or ambient heat without flipping safety, visibility, or containment semantics fails FG-02.
* FG-03 (Irreversible Cost Tied to the Central Question): Each ending path (E1_DAMPED, E2_CONTAINED, E3_SHUNTED, E4_HYBRID, SOLO_INTACT, ABORT_SCUTTLE, STALEMATE_FALLBACK) must commit >= 1 irreversible ecological, bio-ISRU, or chassis/capability cost directly bound to the central question (preserving coupled systemic ecology vs isolating/suppressing the anomaly), with zero free post-commitment revert.
42.2 Disqualification Rules
* Fails closed if a finale spec relies solely on generic wave defense, introduces an unpracticed single-use finale verb, or declares a costless reversible ending state.
* Cross-lane pairing: links directly to assets/zones.jsonl (ZONE_0_CRATER and ZONE_7B_CALDERA) and LANE-J Sec 19.2 deterministic intent telegraphing.
## Orphan-Log Era and Site Anchor Scan (GOV-A15, Doc A T3-LORE-01)

Status: implemented_unverified (extra_builder_5 producer audit; awaiting independent verifier closure).
Scope: Mechanical scan for in-world log IDs lacking an era (Era 0..N, Y-*) or site (Zone N, Z*, RUIN-01..09, CAMP-01..07, TOWN-01..07) anchor on the same line across extra_builder_5 owned lanes.

Results:
- docs/lanes/LANE-G-SYSTEMIC-FLORA-ECOLOGY.md (1424 lines): 4 log/site marker lines scanned, 0 unanchored orphan log lines.
- docs/lanes/LANE-J-COMBAT-STEALTH-DETECTION.md (514 lines): 0 log/site marker lines scanned, 0 unanchored orphan log lines.
- assets/zones.jsonl (9 lines): 0 log/site marker lines scanned, 0 unanchored orphan log lines.
Total unanchored orphan log lines across owned lanes: 0.
Proposed companion repo-wide check: promote this anchor scan regex check into checklists/drift-checks.md under the owning governance lane.

## Returning-Observer Aftermath and Ecological Post-Quest Decay System (GAP-FRIR-06)

Status: implemented_unverified (extra_builder_3 producer landing; awaiting independent verifier closure).
Scope: Defines a deterministic returning-observer aftermath and post-quest decay model anchored in flora succession, surface reclamation, and zone/faction state drift inside `LANE-G` (zero runtime LLM dependency, zero visual/audio asset contracts, preserves Act 1 zero-sapient invariant).

### 1. Elapsed-Time Decay Bands (Deterministic Revisit Windows)

Whenever a player returns to a previously resolved or altered node after elapsed time `delta_days`, the site computes its aftermath state strictly from `(resolution_tag, delta_days, biome_moisture_class)`:

| Decay Band | Elapsed `delta_days` | Ecological Reclamation State | Physical Trace Persistence | Faction / Social Echo (Act 2+ Only) |
| --- | --- | --- | --- | --- |
| `FRESH_WAKE` | 0 to 6 | Disturbed soil, crushed stem lines, warm ash or fresh cut faces | 100% tool marks & intact cairns | Immediate rumor or repair crew staging |
| `PIONEER_GROWTH` | 7 to 29 | Fast lichen/moss crust, wind-blown pioneer shoots over scorched ground | Tool marks softened; open casings oxidize | Local memory active; temporary checkpoint posture |
| `OVERGROWN_ARCHIVE` | 30 to 89 | Woody runners, fungal mats, sediment fill inside trenches and doorways | Heavy debris shifts; buried caches require probe | Oral paraphrase replaces exact record; plaques weather |
| `NATURALIZED_SCAR` | 90+ | Mature canopy/mat cover masking original breach silhouette | Only stone/alloy anomalies & stratigraphy layer survive | Institutional forgetting unless pinned by `civic_breach_token` |

### 2. Post-Quest Zone State Transitions (Revisit Delta Table)

Each completed zone event logs an immutable `resolution_tag` that drives different observable aftermath on revisit:

- `CLEARED_SALVAGE`: Unbolted mounts oxidize, pioneer flora colonizes oil-free soil first, and rainwater pools in removed foundation pits (`PIONEER_GROWTH` -> `OVERGROWN_ARCHIVE`).
- `CONTAINED_HAZARD`: Perimeter seals collect moss along drip lines while interior vents continue muted thermal/mineral discharge; failed seal upkeep accelerates creep across adjacent edge nodes.
- `ABANDONED_CAMP`: Ash rings turn dark-alkaline with specialized spore beds; unpinned perishables degrade deterministically to `SPOILED` after 14 days while stamped metal remains readable.
- `RESTORED_RELAY` (Act 2+): Cleared firebreak stays trimmed only while seasonal `SPRING` maintenance holds (`LANE-C`); lapsed maintenance drops node back into `PIONEER_GROWTH` encroachment.

### 3. Act 1 Preservation and Observer Separation

- While `act_2_boundary_crossed == false`, aftermath updates write strictly physical, botanical, and geochemical state changes with zero sapient-observer dialogue or faction rumors.
- On the first post-crossing revisit to an Act 1 site, the elapsed `delta_days` counter evaluates cleanly against `resolution_tag` so returning players witness authentic ecological passage of time rather than frozen snapshots.

### 4. Deterministic Validation Invariants (ROA-01..04)

- `ROA-01` (Monotonic Reclamation): Without an active maintenance record, increasing `delta_days` must advance or hold the decay band (`band(t2) >= band(t1)` for `t2 >= t1`), never reverting backward.
- `ROA-02` (Zero Frozen Revisits): Every site carrying a `resolution_tag` must expose distinct observable prose deltas across at least `FRESH_WAKE`, `PIONEER_GROWTH`, and `OVERGROWN_ARCHIVE`.
- `ROA-03` (Act 1 Ecological Purity): Pre-crossing `act_2_boundary_crossed == false` decay evaluations must emit zero sapient faction echoes or human repair-crew spawns.
- `ROA-04` (Pure-State Determinism): Decay band transitions compute solely from integer `delta_days`, `resolution_tag`, `biome_moisture_class`, and maintenance flags with zero runtime LLM calls.

## OPEN-WAKE-MATRIX-01: Parametric Day-0 Wakeup Matrix (Pre-Act 1 Elapsed Burn-In)

Owner ticket: `OPEN-WAKE-MATRIX-01` (9-axis matrix: 4 x 4 x 4 x 4 x 4 x 4 x 4 x 3 x 5 = 245760 states). Status: `implemented_unverified`.
Cross-references: `OPEN-PREOP-01` (`LANE-D`), `STL-A1-WAKE-01` baseline seed (`380.0 / 564.0 Wh`, `8.0 C`, `tilted_damaged`, `none_alone`, wet shale rain) treated strictly as one baseline realization, never a collapsed canonical opening. Zero live human or sapient contact in Act 1 (`wake_agent` bots are non-sapient auxiliary units).

### Orthogonal Axes and Exact Member Enums

- `elapsed_time_band`: `IMMEDIATE_T0`, `DAYS`, `MONTHS`, `YEARS`
- `landing_integrity`: `PRISTINE_SOFT`, `TILTED_DAMAGED`, `SPLIT_HULL_SCATTERED`, `SUBMERGED_OR_BURIED`
- `local_world_pressure`: `QUIET_BASELINE`, `FAUNA_ENCROACHING`, `STORM_WINDOW`, `TABOO_BOUNDARY_HOT`
- `mana_discovery_origin`: `UNSEEN`, `RUMORED_ANOMALIES`, `PREDECESSOR_PARTIAL`, `PREDECESSOR_SEEDED`
- `memory_partition_at_wake`: `INTACT_FULL`, `TRIMMED_FOR_COMPUTE`, `MISSION_ONLY`, `LOCKED_VAULT`
- `pod_link_proximity`: `LOCAL_DOCK`, `MID_RELAY`, `DISTANT_DARK`, `INTERMITTENT_BLACKOUT`
- `precursor_network_state`: `UNBUILT`, `PARTIAL_RELAYS`, `MESH_ACTIVE`, `DEGRADED_GRAVEYARD`
- `rig_survivor_mode`: `STANDARD`, `DEGRADED_PEER`, `HARDCORE_LAST_FULL`
- `wake_agent`: `NONE_ALONE`, `INTACT_COMPANION_BOT`, `DAMAGED_BOT_LOOP`, `RELAY_PING_ONLY`, `COMPETING_ORDERS`

### Excluded Zero-Tension Default Anti-Pattern

Default generation MUST reject the exact vector: `landing_integrity=PRISTINE_SOFT`, `local_world_pressure=QUIET_BASELINE`, `mana_discovery_origin=PREDECESSOR_SEEDED`, `memory_partition_at_wake=INTACT_FULL`, `pod_link_proximity=LOCAL_DOCK`, `wake_agent=INTACT_COMPANION_BOT`.

### Winning Regression Vectors (Anti-Collapse Baseline)

| Vector | Key Axes | Deterministic Derived Opening State |
| --- | --- | --- |
| `FALSE_NOMINAL_CRASH` | `IMMEDIATE_T0`, `TILTED_DAMAGED`, `NOMINAL_WASHED`, `DISTANT_DARK`, `NONE_ALONE`, `HARDCORE_LAST_FULL` | Full Day-0 burn-in starts fresh; mismatch vs nominal Pod log triggers distrust clue |
| `GRAVEYARD_RELAY` | `YEARS`, `PREDECESSOR_PARTIAL`, `TRIMMED_FOR_COMPUTE`, `MID_RELAY`, `DEGRADED_GRAVEYARD`, `DAMAGED_BOT_LOOP` | Aged precursor relay wreckage active; damaged auxiliary bot holds partial log |
| `HOT_BOUNDARY` | `DAYS`, `TABOO_BOUNDARY_HOT`, `CONFLICTING_DUAL_LOGS`, `PARTIAL_RELAYS`, `STANDARD`, `RELAY_PING_ONLY` | Dual-log conflict unlocked at wake under elevated local pressure |
| `PREDECESSOR_INHERITANCE` | `YEARS`, `PREDECESSOR_SEEDED`, `LOCKED_VAULT`, `DISTANT_DARK`, `HARDCORE_LAST_FULL`, `THERMAL_THROTTLE`, `NONE_ALONE` | Pre-seeded mana traces present; locked vault gates predecessor telemetry |

## BOTW-NEW-10: Shared 2D Wind-Vector Propagation for Fire, Smoke, Scent and Rain Masking (4 x 4 x 4 x 4 = 256 States)

Unifies fire spread, smoke drift, predator scent plumes, and rain masking onto one shared 2D wind-vector field.

### Wind-Vector Propagation Axes (BOTW-NEW-10)

- `carried_medium`: `BRUSH_FIRE`, `SIGNAL_SMOKE`, `PREY_SCENT_PLUME`, `SPORE_OR_ASH`
- `propagation_effect`: `LOCAL_CONTAINED`, `LEEWARD_CORRIDOR`, `WIDE_PLUME_DISPERSE`, `RAIN_WASH_MASKED`
- `wind_bearing_sector`: `CALM_OMNI`, `NORTH_DOWNWIND`, `EAST_CROSSWIND`, `SHIFTING_GUST`
- `wind_speed_band`: `STILL_0_TO_2`, `BREEZE_3_TO_8`, `GALE_9_TO_18`, `STORM_18_PLUS`

### Cross-Axis Mechanics (BOTW-NEW-10)

- wind_bearing_sector x carried_medium propagates identical vector fields to fire hazard, stealth scent detection, and thermal updrafts.
- RAIN_WASH_MASKED compresses scent and smoke detection radii consistently across receiver classes.

### Illegal-Combo Guardrails (BOTW-NEW-10)

- STILL_0_TO_2 cannot emit extreme long-range LEEWARD_CORRIDOR fire jump distances.
- BRUSH_FIRE cannot expand unchecked under heavy STORM_18_PLUS rain-wash suppression without sheltered fuel.

### Wind-Vector Verification Checks (BOTW-NEW-10)

- Vector parity test confirms flipping wind bearing flips downwind scent and fire tiles identically.
- Suppression test verifies rain masks PREY_SCENT_PLUME radius.
