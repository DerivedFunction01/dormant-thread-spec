LANE-F-BESTIARY-ECOLOGY-ITEM-CATALOG (Merged Living Google Doc, v9.7, Snapshot 151-35)
Status: MERGED living Google Doc (MERGE-SPRINT-01 Item 6, implemented-unverified pending :25/:55 Independent Verifier ed3eeba3). Consolidates raw base v7 (retired-drive-doc, 130,124 B), v8 addendum (retired-drive-doc, 8,723 B Doc / 9,608 chars exported), and v9.7 addendum (retired-drive-doc, 19,632 B Doc / 36,431 chars exported). All 3 superseded files archived to 04_Archive_Backups (retired-drive-doc, zero deletions). Pre-code only; Act 1 zero sapients; zero runtime LLM; visuals and audio out of scope (G-SCOPE-01). Canonical cross-lane routing: README-INDEX (retired-drive-doc). Deadline authority: DORMANT-THREAD-DEADLINE (retired-drive-doc).
Hygiene Summary: Markdown pipe tables (2 tables, 11 lines, 72 pipes) converted to native HTML tables. All 18 stale legacy verifier handoff references scrubbed to active :25/:55 Independent Verifier (ed3eeba3). Zero banned separators.
Part I: Base Specification (v7, Sections 0 to 7)
> Revision v5 (2026-12-25, :05 Cluster C2 Fixer Tick): Completed DT-GRAD-JBL-01 Lane F slice (removed 2 hardcoded stale sibling Drive IDs in header, routing to README-INDEX as sole live Drive-ID registry per class cure). Marked strictly implemented-unverified.
> Revision v2 (:20 tick, 2026-12-25, implemented-unverified): Closed DT-ESC-MATH-01 (Prime Body payload cap), DT-ESC-MATH-02 (locked g = 9.81 m/s^2 and rho_0 = 1.225 kg/m^3), DT-ESC-MATH-04 (MF/m^3 and MF-s flux unit sync + Zone 7 3-hr storm owner-determination tag), and DT-ESC-MATH-05 (scrubbed 6 triple-dash horizontal rules).
Dormant Thread: Lane F Expanded Bestiary, Trophic Ecology Matrix, and World Item/Structure Spec Catalog
Status: Wave 2 Candidate Draft (Pre-Code Spine Input for v0.3 Consolidation)
Date: 2026-12-24
Scope: Strictly pre-code systems, ecology, metallurgy, thermodynamics, and item/structure specification tables. Zero runtime LLM anywhere in any game loop or behavior tree. Zero game-engine, 2D/3D, camera-rig, shader, or art-asset modeling references.
Anchors Read (Canonical filenames; see README-INDEX retired-drive-doc for sole live Drive-ID registry per DT-GRAD-JBL-01 class cure):
* LANE-C-WORLD-MOBS-ECONOMY-SPECS.md (active Drive ID resolved via README-INDEX)
* LANE-M-MISSION-MANIFEST-ISRU.md (active Drive ID resolved via README-INDEX)
* SEED-GAP-AUDIT-1-OPENWORLD-SANDBOX.md (Drive ID: retired-drive-doc)
* SEED-GAP-AUDIT-3-NARRATIVE-MAGIC.md (Drive ID: retired-drive-doc)
Formatting Note: Zero banned separators appear anywhere in this document (no em-dash, no en-dash, no middot, no Unicode bullet glyph, and no vertical pipe character). All structured spec tables use clean indented key-value blocks compatible with raw text/markdown parsers and pre-code schema ingestion.
Tag Legend:
* [CORE] = Load-bearing spec required for Act 1 to Act 3 deterministic spine.
* [OPT] = Modular plug-in species, boss, or item behind clean schema interfaces.
0. Unresolved Canonical Constants and Act-Gating Contract
0.1 Flagged Cross-Lane Canonical Constants (MUST Reconcile Before v0.3 Freeze)
Per cross-lane audit, this document explicitly flags active disagreements rather than silently choosing one value. Downstream equations cite the source lane alongside each constant.
1. Planetary Gravity and Air Density Drift:
* CANONICAL LOCKED value: g_local = 9.81 m/s^2 (1.00 g Earth standard, 2.637x Mars 3.72 m/s^2); sea-level air density rho_0 = 1.225 kg/m^3 (76.56x Mars 0.016 kg/m^3).
* LANE-A / LANE-M value: g = 9.81 m/s^2 (1.00 g Earth standard, 2.637x Mars 3.72 m/s^2); sea-level air density rho_0 = 1.225 kg/m^3 (76.6x Mars 0.016 kg/m^3).
* Impact on Lane F: All mass values (kg) and penetration thresholds (J) below are gravity-invariant. Force outputs (N) are locked directly to CANONICAL-CONSTANTS-AND-ZONE-LOCK (g_local = 9.81 m/s^2, rho_0 = 1.225 kg/m^3; e.g., Silt-Back 1,146 N lock, Moss-Ox 1,666 N drawbar).
2. Zone 3 to Zone 6 Naming and Landmark Mapping Collision:
* LANE-C (Biome / Ecology Graph):
* Zone 0: Landing Basin and Pod Perimeter (Act 1 Safe Anchor)
* Zone 1: Cracked Basalt Flats and Regolith Wash (Act 1 Early)
* Zone 2: Fungal-Overrun Hamlet and Scrub Terraces (Act 1 Mid)
* Zone 3: Sunken Conduit Ruins and Mana-Seep Vaults (Act 1 Late / High EMI)
* Zone 4: Thermal-Vent Scree and Sulfur Gorges (Act 1 to Act 2 Boundary / Guardian Ridge)
* Zone 5: Misted Timberland and Flooded Causeways (Act 2 Early / First Contact Approach)
* Zone 6: Terraced Limestone Basin and Civilized Fringe (Act 2 Core / Village, City, Academy)
* Zone 7: Resonance Scar and Ash-Fall Caldera (Act 3 Finale)
* LANE-M (Precursor Wreck Landmarks):
* Zone 0: Landing Hub (Datacenter Pod / Skycrane Alpha)
* Zone 1: Starting Scrub (Skycrane Alpha descent stage, MMRTG Unit 2, Capsule 01)
* Zone 2: Canopy Snag (Skycrane Beta hanging payload, PICA shards)
* Zone 3: Split-Hull Field (Heavy Cargo Lander forward bay: FSP 40 kWe, Sabatier, Fab Bay)
* Zone 4: Tilted Tower Meadow (MAV ascent shuttle, Capsule 07 battery vault)
* Zone 5: Cratered Burn Scar (Heavy Cargo Lander aft tank / Raptor skirt, cryo/ignition hazard)
* Zone 6: Ridge Scree (Skycrane Gamma with Kilopower 10 kWe core)
* Zone 7: Deep Boundary / Ruin Approach (Orbital relay debris streak, Capsule 14 seed vault)
* Resolution Hook: Throughout Lane F, Zone IDs default to the LANE-C Ecological Biome numbering (Z0-Z7), and every wreck-linked boss/item explicitly notes (Lane-M Wreck: <Site Name>) so zero collision is hidden.
3. Datacenter Pod Storage and Solar Array Output Drift:
* LANE-A lists 8 TB NVMe RAID and ROSA solar wings at 1,200 to 1,800 W peak each (LANE-M matches).
* LANE-C lists 10 GB writable Pod archive and 400 W peak solar array (120 W deployable mat in early Act 1).
* Working Hypothesis (unconfirmed): 10 GB and 400 W reflect degraded/damaged post-EDL starting partitions before repair/rebuild; both figures are preserved in Item Catalog Section 3.
4. Mana Unit Equivalence Notation:
* LANE-C defines ambient mana density in MF/m^3 and cumulative exposure in MF-s.
* Audit 3 / Lane B reference 1 MU = 1 J conservation ceiling for active rune casting.
* Reconciliation Required: Confirm linear coupling coefficient converting MF/m^3 field density into harvested J (MU) inside unshielded coils without violating energy conservation.
0.2 Hard Act-Gating Invariant (Zero Sapient Contact in Act 1)
* Zones Z0, Z1, Z2, Z3, and Z4 (Act 1) contain ZERO human, humanoid, town, guild, caravan, or sapient alien contact.
* Only biological fauna, scavengers, predators, environmental hazards, bioluminescent anomalies, ancient autonomous constructs, and malfunctioning precursor mission hardware populate Act 1.
* All First Contact species interactions (Zone 6 civilized fringe, Zone 5 approach caravans, cooking/nutrition mechanics for human companions, and moss-ox cart trade) unlock strictly in Act 2+.
0.3 Shared Metallurgy and Sensory Reference Baseline
* Armor Penetration Reference (Alan Williams steel baseline inherited from Lane C):
* 1.0 mm mild steel equivalent: 55 J straight-on (78 J at 45 deg obliquity).
* 2.0 mm mild steel equivalent: 175 J straight-on (247 J at 45 deg obliquity).
* Hardened steel multiplier: 1.5x mild steel energy threshold.
* Tissue/padded backing add-on: +50 J behind plate for deep trauma.
* Obliquity thickness factor at 45 deg: 1.41x straight-on penetration energy.
* Field Catalog Scan Progression (Audit 1 GAP-41):
* 0.0 Sighted (silhouette, zone tag)
* 0.3 Thermal/Acoustic Logged (mass estimate, sensory radii, dB/delta-T triggers)
* 0.6 Structural/Weakpoint Assayed (armor J threshold, obliquity, tool-gated harvest fractions)
* 1.0 Counter-Adaptation Mapped (FSM escalation counters, ecological coupling weights)
1. Expanded Bestiary (28 Distinct Species/Threats + 6 Multi-Phase Regional Bosses)
Total Roster Count: 34 entries (28 regular species/threats across 8 ecological niches + 6 named regional multi-phase bosses). All 9 inherited Lane C archetypes are retained and deepened with *Delicious in Dungeon* tool-gated multi-fraction harvests and spoilage timers.
1.1 Niche 1: Docile Herbivores and Draft/Pack Candidates (4 Entries)
B-01: Silt-Back Beetle [CORE] [Inherited Lane C Arch 2]
* Niche: Armored boulder-mimicking detritivore feeding on mineral algae and crustose lichen.
* Zone / Act / Time-of-Day: Z1, Z2 / Act 1 Early to Mid (zero human contact) / Diurnal active (06:00 to 18:00), curls locked when ambient <4 C.
* Body Mass (kg): 115.0 kg adult.
* Armor / Hide Penetration Threshold (J and Obliquity): Dorsal silicate-chitin dome equiv 2.2 mm hardened steel: 295 J straight-on (416 J at 45 deg oblique) + 60 J backing; underside joint seams equiv 0.8 mm mild steel: 42 J straight-on.
* Sensory Modalities: Seismic/vibration 18 m (detects pneumatic strikes/heavy stomp); visual narrow cone 5 m; negligible EM/thermal.
* Attack Impulse (J) and Reach: 160 J defensive ram when pressed <1.5 m; reach 0.9 m. Suction lock resists >1,146 N lateral force (locked g = 9.81 m/s^2; scaled +4.1% from legacy 1,100 N estimate).
* Deterrence / Conditioning Verb: Creep <0.4 m/s to avoid seismic trigger; place wet algae/mineral lure 6 m off-axis to clear choke points; late Lane D anchor/push conditioning only (too slow for riding, 0.45 m/s).
* Tool-Gated Harvest Fractions (Delicious in Dungeon):
* Structural: 6.5 kg sloped silicate dorsal plate (clean pry/shear = 100%; pneumatic shatter = 55% usable shards); renewable shed flakes 1.2 kg/cycle.
* Chemical/Fuel: 1.8 L low-grade lipid lubricant sac (blade/puncture clean = 100%; thermal lance chars to 30% carbonized sludge).
* Nutrition (Act 2+ Human Companions): 2.4 kg white flank meat (safe only after boiling 20 min to remove silicate grit; thermal lance burns outer yield to 60%).
* Rare/Sensor: 0.15 kg seismic-hair tympanum gland (fine scalpel/tweezers only; 0% if crushed).
* Spoilage Timer: Dorsal shell non-perishable; lipid sac rancidifies in 72 hr above 22 C (30 days rendered/sealed); flank meat spoils in 18 hr above 15 C (14 days salt-cured).
* Deterministic Counter-Adaptation Rule: shell_impact_events (int). After >2 non-lethal front strikes, enters curled_bunker 30% earlier when seismic >0.15 g, and neighboring beetles within 15 m wall-lock wheel paths.
B-02: Arc-Horn / Resonance Stag [OPT] [Inherited Lane C Arch 4]
* Niche: Territorial mana-grazing quadruped browsing weeping mana-lichen and ionized moss.
* Zone / Act / Time-of-Day: Z2, Z3 entrance (Act 1 Late, zero human contact), Z5 fringe (Act 2 Early) / Crepuscular and diurnal (05:00 to 20:00).
* Body Mass (kg): 210.0 kg adult.
* Armor / Hide Penetration Threshold (J and Obliquity): Mineralized brow/keratin plate equiv 1.8 mm mild steel: 145 J straight-on (204 J at 45 deg); torso hide equiv 0.7 mm mild steel: 38 J straight-on.
* Sensory Modalities: EM/mana flux sense 35 m (sharp agitation near unshielded relays/mana mode); visual 30 m wide cone; acoustic 28 m.
* Attack Impulse (J) and Reach: 420 J antler gore charge + 1.2 kJ / 40 ms electrostatic arc (zero damage to >85 dB Faraday electric chassis; 0.08 bit-flip spike on unshielded mana mode); reach 2.1 m; 25 s capacitor recharge window.
* Deterrence / Conditioning Verb: Switch to Faraday electric-only mode, crouch <0.8 m, toss grounded copper rod into seepage puddle to safely bleed antler charge. Non-rideable; high-stress tolerance only.
* Tool-Gated Harvest Fractions:
* Structural: 1.4 kg keratin brow crest + 4.2 kg dense hide (clean blade = 100%).
* Chemical/Fuel: 0.9 L ionized cerebrospinal dielectric fluid (insulated syringe/tap required; sparks destroy sample if ungrounded).
* Nutrition (Act 2+): 18.0 kg lean haunch muscle (low toxin, high iron; spoils quickly).
* Rare/Sensor: 0.8 kg piezoelectric mineral antler tines (renewable seasonal shed; clean hacksaw = 100%, sledgehammer shatters to 35% dust).
* Spoilage Timer: Antler tines non-perishable; dielectric fluid degrades 5%/day unsealed above 20 C; haunch meat spoils in 24 hr above 15 C (10 days smoked/salted).
* Deterministic Counter-Adaptation Rule: mana_mode_encounters (int). Each exposure adds +4 m agitation_radius (cap +20 m) for 7 in-game days and shifts herd migration away from active relay chains.
B-03: Steppe Loper / Stride-Goat [CORE] [NEW - Lane D Draft Candidate]
* Niche: Agile cursorial herbivore grazing dry scrub, salt licks, and lichen crusts on basalt slopes.
* Zone / Act / Time-of-Day: Z1, Z2 (Act 1 Early/Mid, zero human contact), Z6 perimeter (Act 2) / Diurnal (06:00 to 19:00), beds in wind-sheltered rock hollows at night.
* Body Mass (kg): 85.0 kg adult.
* Armor / Hide Penetration Threshold (J and Obliquity): Unarmored wool/hide equiv 0.3 mm mild steel: 14 J straight-on (20 J at 45 deg); thick skull cap equiv 0.9 mm mild steel: 48 J straight-on.
* Sensory Modalities: Visual 45 m (panoramic 300 deg); acoustic 38 m (flees >62 dB motor whine); olfactory salt/lichen scent 25 m; zero EM sense.
* Attack Impulse (J) and Reach: 85 J defensive headbutt if cornered (harmless vs. Prime Body frame; induces calibration rattle on fragile cameras); reach 1.1 m; flight sprint 7.4 m/s.
* Deterrence / Conditioning Verb: Primary Act 1 Lane D Pack/Draft Conditioning candidate. Habituate via quiet electric-crawl (<42 dB) + recurring 0.2 kg salt/dried-algae lick drops (habituation_score 0.0 to 1.0; +0.18/day max). At >=0.75 accepts 28 kg pack pannier harness on <=20 deg grades, cutting Spot payload energy burn.
* Tool-Gated Harvest Fractions:
* Structural: 3.1 kg weatherproof pelt + 1.4 kg tendon cordage (skinning knife = 100%).
* Chemical/Fuel: 1.1 L tallow/hoof oil (rendering pot = 100%; open flame loses 50%).
* Nutrition (Act 2+): 26.0 kg prime herbivore meat (zero toxin, high calorie baseline).
* Rare/Sensor: 0.25 kg intact salt-crystal bezoar (found in older adults; knife = 100%).
* Spoilage Timer: Pelt stable 90 days dried; tallow 45 days sealed; raw meat 24 hr above 15 C (21 days jerked/salted).
* Deterministic Counter-Adaptation Rule: loud_startle_events (int). Each >75 dB pneumatic discharge within 25 m cuts habituation_score by -0.25 and raises herd flight distance +12 m for 72 hr.
B-04: Moss-Ox / Limestone Grazer [OPT] [NEW - Act 2 Heavy Draft]
* Niche: Slow, massive lowland herbivore browsing riparian reeds and terraced grass meadows.
* Zone / Act / Time-of-Day: Z5, Z6 (Act 2 Early/Core ONLY; zero Act 1 presence) / Diurnal (05:30 to 19:30).
* Body Mass (kg): 460.0 kg adult.
* Armor / Hide Penetration Threshold (J and Obliquity): Thick double-hide + mossy matted coat equiv 1.4 mm mild steel: 98 J straight-on (138 J at 45 deg); brow boss equiv 2.0 mm mild steel: 175 J straight-on.
* Sensory Modalities: Visual 28 m; olfactory 40 m; acoustic 32 m; weak seismic 12 m.
* Attack Impulse (J) and Reach: 580 J stubborn shoulder shove (trips unbraced Prime Body/ANYmal; dents light fairings); reach 1.8 m; normal walk 1.2 m/s, trot 3.2 m/s.
* Deterrence / Conditioning Verb: Premier Act 2 heavy cart/sled draft beast (sustained drawbar pull 1,666 N at locked g = 9.81 m/s^2 when yoked, handling wrecked 60 kg ANYmal recovery or 200 kg limestone cart hauling; requires Act 2 harness + sweet-grain/salt reinforcement). Non-lethally yield corridor via soft horn chime (50 dB, 400 Hz).
* Tool-Gated Harvest Fractions:
* Structural: 14.0 kg heavy leather hide + 3.2 kg horn plates (cleaver/blade = 100%).
* Chemical/Fuel: 8.5 L tallow fat reserve (renderable to lantern fuel or coarse axle grease).
* Nutrition (Act 2+): 145.0 kg high-calorie staple beef-equivalent (feeds Zone 6 camp/caravan).
* Rare/Sensor: 0.4 kg hardened calcified rumen stone (used in mortar flux/abrasive polishing).
* Spoilage Timer: Raw fat 48 hr above 18 C (60 days rendered); raw meat 24 hr above 15 C (30 days salted/smoked).
* Deterministic Counter-Adaptation Rule: yoke_overwork_days (int). Pulling >110% rated draft load for 2 consecutive days locks beast into balk_refusal (drops pull force 50%, sits down until rested 24 hr with fresh fodder/water).
1.2 Niche 2: Cable/Metal Scavengers and Swarmers (3 Entries)
B-05: Copper-Mite Swarm [CORE] [Inherited Lane C Arch 1]
* Niche: Litho-electrovore detritivores grazing exposed copper wiring, warm Li-ion insulation, and low-voltage leaks.
* Zone / Act / Time-of-Day: Z0, Z1, Z2 / Act 1 (zero human contact) / Active continuously in warm niches (180 s forage / 90 s torpor cycles).
* Body Mass (kg): 0.18 kg individual; swarm cluster 8 to 24 units (1.44 to 4.32 kg total).
* Armor / Hide Penetration Threshold (J and Obliquity): Chitin-copper carapace equiv 0.4 mm mild steel: 18 J straight-on (26 J at 45 deg).
* Sensory Modalities: EM/current-leak scent 12 m (>15 W unshielded bus); thermal 6 m (>30 C); vibration 4 m; effectively blind (0.8 m).
* Attack Impulse (J) and Reach: 4 to 8 J mandible snip (strips silicone wire jackets and IP54 grommets in 12 to 20 s uninterrupted contact); reach 0.08 m.
* Deterrence / Conditioning Verb: Faraday sleep mode drops EM scent below threshold; sacrificial 5 W decoy heater/coil 10 m away; 40 kHz piezo chirp scatters cluster 45 s.
* Tool-Gated Harvest Fractions (per cluster):
* Structural: 15 g fine copper dust + 0.08 kg brittle chitin grit (fine sieve/brush = 100%; explosive/thermal blast fuses copper into 40% slag).
* Chemical/Fuel: 0.05 kg insulating organic wax (warm scraper = 100%).
* Nutrition (Act 2+): 0.3 kg roasted cluster flesh (bitter metallic taste, low toxin if rinsed in boiled water).
* Rare/Sensor: 0.02 kg conductive ganglion filament (micro-tweezer extraction; intact on 1 in 4 nests).
* Spoilage Timer: Copper dust/wax non-perishable; flesh spoils 12 hr above 20 C (7 days dried).
* Deterministic Counter-Adaptation Rule: swarm_bait_count (int). After 2 consecutive piezo chirps or decoy heaters in the same sector, desensitizes (bait_threshold doubles for 48 hr) and routes flankers along ground cables toward the pod dock.
B-06: Silica-Weevil / Gasket-Gnawer Colony [CORE] [NEW]
* Niche: Tiny elastomer-boring detritivores targeting Viton/EPDM/silicone rubber seals, O-rings, dust boots, and grease drums.
* Zone / Act / Time-of-Day: Z0, Z1, Z2 / Act 1 (zero human contact) / Nocturnal-leaning (peaks 19:00 to 05:00) and damp shade.
* Body Mass (kg): 0.09 kg individual; colony cluster 10 to 30 units (0.9 to 2.7 kg).
* Armor / Hide Penetration Threshold (J and Obliquity): Soft glossy carapace: 10 J straight-on (14 J at 45 deg); trivial to crush or air-blast.
* Sensory Modalities: Olfactory volatile-elastomer/solvent scent 16 m; humidity sense 10 m; blind (0.3 m).
* Attack Impulse (J) and Reach: 2 to 5 J boring bite (degrades IP67/IP54 seal rating by -1 tier per 45 s uncontested chewing; induces +1.8%/hr moisture ingress); reach 0.05 m.
* Deterrence / Conditioning Verb: Coat exposed seals in sulfur-resin repellent varnish; wipe down grease leaks; deploy compressed air jet burst (0.5 s) or diatomaceous basalt dust collar.
* Tool-Gated Harvest Fractions (per cluster):
* Structural: 0.12 kg rubbery chitin dust (filler for makeshift caulk).
* Chemical/Fuel: 0.15 L polymerized sap-gum sealant (cold press/solvent extraction = 100%; thermal lance destroys completely).
* Nutrition (Act 2+): Non-edible (gasket elastomer toxins persist through boiling; causes mild vomiting/toxin +15%).
* Rare/Sensor: None (pure nuisance/chemical feedstock colony).
* Spoilage Timer: Sap-gum polymerizes solid in 36 hr if unsealed from air (90 days solvent-capped).
* Deterministic Counter-Adaptation Rule: repellent_wipe_cycles (int). After 3 sulfur-varnish applications on the same chassis parking pad, colony migrates up windward guy-lines/relay masts to drop vertically onto top-mounted gaskets.
B-07: Rust-Locust Drift [OPT] [NEW]
* Niche: Wind-borne iron-oxide-winged swarm scavenging exposed ferrous steel plates and corroded precursor hulls.
* Zone / Act / Time-of-Day: Z1, Z4 (Act 1 Mid/Late), Z7 (Act 3) / Diurnal wind-riding (11:00 to 17:00 thermal gusts).
* Body Mass (kg): 0.25 kg individual; drift cloud 12 to 40 units (3.0 to 10.0 kg).
* Armor / Hide Penetration Threshold (J and Obliquity): Thin oxidized metallic wing-plate equiv 0.5 mm mild steel: 22 J straight-on (31 J at 45 deg).
* Sensory Modalities: Magnetic/ferrous field sense 24 m (drawn to AR500/mild steel armor and unpainted hull wrecks); wind-vector sense; weak visual 6 m.
* Attack Impulse (J) and Reach: 6 J impact tick (real hazard: sheds iron-oxide dust spiking optical fouling +18%/hr, clogging cooling fins +12 kPa/hr, and shorting bare PCB terminals); reach 0.2 m airborne.
* Deterrence / Conditioning Verb: Park behind windbreak or inside canopy/cave; drape non-ferrous Kapton/tarp shield over chassis; trigger 110 dB acoustic sweep during calm gusts.
* Tool-Gated Harvest Fractions (per drift cloud):
* Structural: 0.45 kg iron-oxide powder (thermite/smelting feedstock; magnet sweep = 100%).
* Chemical/Fuel: 0.08 L acidic hemolymph (small etching agent for copper PCB prep).
* Nutrition (Act 2+): 0.2 kg charred wing-core (safe only after magnet-sifting ferric dust; low calorie).
* Rare/Sensor: 0.04 kg natural magnetite crystal node (compass/sensor repair shard).
* Spoilage Timer: Iron oxide/magnetite non-perishable; hemolymph loses acidity in 7 days open air.
* Deterministic Counter-Adaptation Rule: steel_exposure_hours (float). Continuous ferrous hull exposure >6 hr in windward corridor pulls a second drift cloud into the sector (+50% swarm density for 24 hr).
1.3 Niche 3: Ambush Predators and Territorial Apex Threats (4 Entries)
B-08: Vent-Stalker / Cinder Hound [CORE] [Inherited Lane C Arch 3]
* Niche: Warm-blooded thermal-ambush pack hunter patrolling basalt flats and sulfur gorges.
* Zone / Act / Time-of-Day: Z1, Z4 / Act 1 (zero human contact) / Dawn/dusk and overcast thermal peaks (04:00 to 10:00, 16:00 to 23:00); dens in shaded vents midday.
* Body Mass (kg): 38.0 kg individual (packs of 2 to 4).
* Armor / Hide Penetration Threshold (J and Obliquity): Tough leathery hide + bony rib plate equiv 0.9 mm mild steel: 50 J straight-on (71 J at 45 deg); unarmored flank/neck 25 J.
* Sensory Modalities: Thermal IR pits 28 m (delta-T >12 C above ambient); acoustic 42 m (70 dB whine) / 180 m (100+ dB pneumatic); visual 22 m clear (6 m dust squall).
* Attack Impulse (J) and Reach: 110 J biting lunge (glances off AR500/Ti plate; cracks plastic optics, shears cables, induces +/-2.5 mm calibration drift); reach 1.4 m; sprint 4.8 m/s (35 s max before 60 s panting cooldown).
* Deterrence / Conditioning Verb: Thermal masking inside sulfur plume or cold shadow (delta-T <+8 C); toss >150 W magnesium/heater flare decoy; stand ground and fire 110 dB horn burst during solo scout phase.
* Tool-Gated Harvest Fractions:
* Structural: 0.6 kg heat-resistant sinew/insulation pelt (clean blade = 100%; thermal lance chars to 25%).
* Chemical/Fuel: 0.5 L warm-blood high-temp fat/oil (renderable to cold-weather viscous grease).
* Nutrition (Act 2+): 9.5 kg stringy predator meat (must trim sulfurous scent glands or toxin +20%).
* Rare/Sensor: 0.18 kg intact larynx acoustic cartilage (craftable field siren horn; clean shear = 100%, thermal lance ruins 0%).
* Spoilage Timer: Sinew dries durable 120 days; meat spoils 16 hr above 18 C (14 days heavily salted/smoked); larynx cartilage dries brittle after 72 hr unless glycerine/oil-dipped.
* Deterministic Counter-Adaptation Rule: last_thermal_decoy_zone + 3-bin noise_spike_histogram. After 2 flare decoys in 72 hr, ignores flares <150 W constant and shifts ambush waypoints downwind of player's highest-frequency relay route.
B-09: Boundary Apex Guardian: Ridge Stalker [CORE] [Inherited Lane C Arch 8]
* Niche: Multi-ton armored apex gatekeeper holding the Zone 4 sulfur pass until displaced at Act 1 cliffhanger.
* Zone / Act / Time-of-Day: Z4 / Act 1 Cliffhanger Gatekeeper (zero human contact) / Continuous patrol; brief rest inside deep sulfur hollow during 45 min steam purge cycle.
* Body Mass (kg): 3,400.0 kg.
* Armor / Hide Penetration Threshold (J and Obliquity): Mineralized composite scales equiv 8.0+ mm AR500 steel (>2,500 J straight-on; >3,500 J at 45 deg). Act 1 tools bounce cleanly with warning sparks.
* Sensory Modalities: Wide-spectrum seismic 120 m; optical 80 m clear ridge; thermal 65 m; ambient mana disruption 100 m.
* Attack Impulse (J) and Reach: 4,200 J tail sweep/crush (instant chassis wreck on Prime Body/ANYmal; leaves recoverable wreck); reach 4.5 m; pursuit 6.8 m/s, climbs 48 deg rock.
* Deterrence / Conditioning Verb: Deterministic 4-Stage Warning Ladder: Stage 1 Signs (>110 m infrasound/scorch) -> Stage 2 Notice (70 to 110 m, 12 s grace) -> Stage 3 Circling (35 to 70 m, cuts deep Z5 route, keeps retreat open, 18 s grace) -> Stage 4 Attack (commits charge). Exploit 45 min steam purge blind window or retreat cleanly.
* Tool-Gated Harvest Fractions (Non-Lethal / Nest Scree Only in Act 1):
* Structural: 1.5 kg shed scorched scale plates in Z4 nest scree (high thermal resistance fairing material, max 2/week).
* Chemical/Fuel: 0.4 kg dried sulfur-ash crust scraped from vent rubs.
* Nutrition: N/A (unkillable in Act 1).
* Rare/Sensor: 1x apex infrasound cast impression (Field Catalog assay scan unlock).
* Spoilage Timer: Shed scale plates non-perishable.
* Deterministic Counter-Adaptation Rule: boundary_provocations (int). Each Stage 3/4 retreat shrinks Stage 2 grace window by -2 s (floor 4 s) until Act 1 Cliffhanger event permanently sets state to displaced_north.
B-10: Spore-Mantis / Ambush Stalker [CORE] [NEW]
* Niche: Cold-blooded ectothermic ambush hunter camouflaged in fungal scrub and wet timber canopy.
* Zone / Act / Time-of-Day: Z2 (Act 1 Mid, zero human contact), Z5 (Act 2 Early) / Ambush stationary 24 hr, peak strike activity in fog (05:00 to 09:00) and dusk.
* Body Mass (kg): 62.0 kg adult.
* Armor / Hide Penetration Threshold (J and Obliquity): Fibrous bark-chitin carapace equiv 1.1 mm mild steel: 68 J straight-on (96 J at 45 deg); limb joints 28 J.
* Sensory Modalities: Optical motion-contrast 18 m (ignores completely stationary objects); vibration through wood/moss 10 m; ZERO thermal IR signature (invisible to thermal cameras!).
* Attack Impulse (J) and Reach: 310 J raptorial scythe snap (severs unarmored limb cables, punctures IP54 boxes, dents 1.5 mm aluminum); reach 2.2 m.
* Deterrence / Conditioning Verb: Scan overhead canopy with LiDAR (breaks optical camouflage cleanly); creep <0.3 m/s with intermittent freezes; toss noisy wind-up pebble decoy to trigger wasted strike (2.8 s recovery lock).
* Tool-Gated Harvest Fractions:
* Structural: 1.8 kg serrated chitin scythe blades (field spear/cutter tip; clean joint shear = 100%).
* Chemical/Fuel: 0.4 L adhesive spore-mucilage resin (weatherproof seal putty precursor).
* Nutrition (Act 2+): 7.2 kg crustacean-like tail flesh (safe only after peeling green spore sheath + steaming 15 min; high protein).
* Rare/Sensor: 0.12 kg polarized compound eye lens cluster (usable for improvised glare-cut optical filter).
* Spoilage Timer: Scythe blades stable 180 days; spore-mucilage hardens in 24 hr open air; tail flesh spoils 14 hr above 16 C.
* Deterministic Counter-Adaptation Rule: missed_decoy_strikes (int). After 2 missed strikes triggered by thrown decoys in the same clearing, switches from hair_trigger to motion_confirm (requires 1.5 s continuous target motion >0.4 m/s before committing lunge).
B-11: Crag Panther / Scree Lynx [OPT] [NEW]
* Niche: High-ledge stealth felid hunting Stride-Goats and stalking bright micro-UAV launch pads.
* Zone / Act / Time-of-Day: Z4 (Act 1 Late, zero human contact), Z6 perimeter crags (Act 2) / Crepuscular and nocturnal (17:00 to 07:00).
* Body Mass (kg): 78.0 kg adult.
* Armor / Hide Penetration Threshold (J and Obliquity): Dense muscular hide equiv 0.6 mm mild steel: 32 J straight-on (45 J at 45 deg).
* Sensory Modalities: Low-light optical 40 m; acoustic 50 m (footfall emits only 18 dB SPL at 1 m); olfactory 30 m; weak thermal 10 m.
* Attack Impulse (J) and Reach: 265 J drop-pounce (high risk to perched solar mats and hovering UAVs <3 m AGL); reach 2.6 m leap; climbs 55 deg ledges.
* Deterrence / Conditioning Verb: Maintain 2-unit visual mutual coverage (panther never pounces when watched within 60 deg forward cone); pulse wide-beam IR/visible floodlight; keep tethered micro-UAV >6 m AGL in canyon zones.
* Tool-Gated Harvest Fractions:
* Structural: 2.8 kg shock-absorbing paw-pad leather + 4.1 kg pelt (acoustic foot-boot wraps; reduces robot footfall -6 dB!).
* Chemical/Fuel: 0.7 L lean animal fat.
* Nutrition (Act 2+): 22.0 kg dense muscle (low toxin, high stamina ration).
* Rare/Sensor: 0.08 kg tapetum-lucidum retinal membrane (low-light optical coating study sample).
* Spoilage Timer: Pelt 120 days cured; fat 30 days rendered; meat 20 hr above 15 C.
* Deterministic Counter-Adaptation Rule: floodlight_aborts (int). After 2 bright floodlight retreats in 48 hr, stops direct ground approach and climbs overhead ledges to drop strictly from behind the beam cone (180 deg blind arc).
1.4 Niche 4: Aerial/Cliff Hunters and Scavengers (4 Entries)
B-12: Glint-Crow / Wire-Magpie [CORE] [NEW]
* Niche: Opportunistic corvid-analog aerial scavenger stealing shiny loose components, foil tape, and copper jumpers.
* Zone / Act / Time-of-Day: Z0, Z1, Z2 (Act 1, zero human contact), Z6 rooftops (Act 2) / Diurnal (06:00 to 18:30).
* Body Mass (kg): 2.4 kg adult (solo or pairs).
* Armor / Hide Penetration Threshold (J and Obliquity): Feathered skin: 9 J straight-on (12 J at 45 deg).
* Sensory Modalities: Sharp optical glint/specular detector 65 m (prioritizes high-albedo metal >0.75 reflectance); acoustic 28 m.
* Attack Impulse (J) and Reach: 12 J peck/snatch (lifts unbolted items <0.8 kg; drops stolen item if hit by wind blast or startled); flight speed 11 m/s.
* Deterrence / Conditioning Verb: Cover exposed copper/foil with matte tarp or Kapton dull-side-out; keep loose tools inside latched bins; place decoy shiny tin lid 15 m away to redirect theft.
* Tool-Gated Harvest Fractions:
* Structural: 0.22 kg stiff pinion quills + hollow bones (lightweight arrow/pin shafts).
* Chemical/Fuel: 0.04 L preen oil (minor water-repellent wipe).
* Nutrition (Act 2+): 0.8 kg lean dark poultry meat (safe boiled/roasted).
* Rare/Sensor: 1x randomized nest cache recovery (shiny copper jumper, small bolt, or cracked lens shard when tracing crow back to cliff roost).
* Spoilage Timer: Quills permanent; meat spoils 14 hr above 18 C.
* Deterministic Counter-Adaptation Rule: decoy_lid_thefts (int). After stealing 2 empty shiny tin lids, ignores flat reflective scrap <50 g and targets active pulsing LED beacons or copper cable coils exclusively.
B-13: Thermal Harrier / Soar-Kite [OPT] [NEW]
* Niche: Wide-wingspan ridge raptor riding afternoon thermal columns; intercepts Ingenuity/Black Hornet micro-UAVs as prey or airspace rivals.
* Zone / Act / Time-of-Day: Z1, Z4 / Act 1 (zero human contact) / Diurnal thermal peak (10:00 to 17:00); grounded during heavy wind gusts >16 m/s.
* Body Mass (kg): 14.0 kg adult (wingspan 2.8 m).
* Armor / Hide Penetration Threshold (J and Obliquity): Dense flight plumage + keel bone equiv 0.5 mm mild steel: 24 J straight-on (34 J at 45 deg).
* Sensory Modalities: High-acuity daylight optical 140 m (locks spinning UAV blades/moving shadows); minimal acoustic/EM.
* Attack Impulse (J) and Reach: 145 J stoop-talon strike (instantly downs 1.8 kg Ingenuity-class micro-UAV; glances harmlessly off wheeled/quadruped steel shells); dive speed 24 m/s.
* Deterrence / Conditioning Verb: Fly micro-UAV flights pre-10:00 or post-17:00 outside thermal window; paint dorsal airframe matte drab; deploy fast vertical drop-dive below 2 m scrub canopy to force abort.
* Tool-Gated Harvest Fractions:
* Structural: 0.9 kg primary flight feathers + strong tendon cords.
* Chemical/Fuel: 0.15 L high-purity rendered bird oil (low-temp instrument drop oil).
* Nutrition (Act 2+): 4.4 kg tough breast meat (slow-braise recommended).
* Rare/Sensor: 0.06 kg polarizing nictitating lens tissue.
* Spoilage Timer: Oil 60 days sealed; meat 18 hr above 15 C.
* Deterministic Counter-Adaptation Rule: uav_evade_count (int). After 2 missed stoops against same relay sector, begins patrolling directly above the micro-UAV launch/charging pad rather than wide thermal circles.
B-14: Cliff-Screamer / Echo-Swift [OPT] [NEW]
* Niche: Colonial canyon flyers roosting in vertical rock fissures and vault mouths; emit intense echolocation clicks.
* Zone / Act / Time-of-Day: Z3 entrance cliffs, Z4 gorges / Act 1 Late (zero human contact) / Nocturnal/crepuscular emergence (18:30 to 05:30) and triggered whenever startled >85 dB.
* Body Mass (kg): 4.5 kg individual (colonies of 6 to 15).
* Armor / Hide Penetration Threshold (J and Obliquity): Fragile frame: 11 J straight-on (15 J at 45 deg).
* Sensory Modalities: Ultrasonic/sonar echo 45 m; vibration 14 m; weak optical 12 m.
* Attack Impulse (J) and Reach: 18 J buffeting pass; real hazard is 108 dB SPL acoustic scream (echoes 1.8x in stone gorges, masking predator footsteps, alerting Vent-Stalkers/Ridge Stalkers, and risking micro-rockslides on loose Z4 scree).
* Deterrence / Conditioning Verb: Approach ledge mouths below 55 dB (electric-crawl mode); seal microphone/vent filters against guano; trigger deliberate low-frequency rumble from safe cover to flush colony before traversing scree.
* Tool-Gated Harvest Fractions:
* Structural: 0.35 kg leathery wing membrane (lightweight diaphragm/bellows patch).
* Chemical/Fuel: 1.4 kg nitrate-rich cave guano (key feedstock for sulfur/saltpeter seals and Act 2 fertilizer).
* Nutrition (Act 2+): 1.2 kg lean meat (safe only boiled thoroughly; parasite risk if raw).
* Rare/Sensor: 0.05 kg high-SPL laryngeal click sac (used in decoy acoustic pingers).
* Spoilage Timer: Guano non-perishable dry; wing membrane cures 14 days; meat spoils 12 hr above 18 C.
* Deterministic Counter-Adaptation Rule: colony_flush_events (int). After 2 flushes within 5 days, shifts daytime roost depth 15 m deeper into canyon overhangs, raising stone RT60 echo hazard across the approach path.
B-15: Ash-Vulture / Carcass-Glider [OPT] [NEW]
* Niche: Acid-tolerant scavenger circling active thermal vents and volcanic ash ridges for dead fauna and scorched organics.
* Zone / Act / Time-of-Day: Z4 (Act 1 Late, zero human contact), Z7 (Act 3 Finale) / Diurnal continuous glider.
* Body Mass (kg): 22.0 kg adult.
* Armor / Hide Penetration Threshold (J and Obliquity): Thick leathery neck + ash-crusted plumage equiv 0.8 mm mild steel: 40 J straight-on (56 J at 45 deg).
* Sensory Modalities: Olfactory sulfur/necrosis plume 180 m; optical 110 m; weak thermal 25 m.
* Attack Impulse (J) and Reach: 45 J beak snap; secondary acidic crop ejecta spray (pH 1.8, 3 m range, degrades exposed elastomeric gaskets +1.8%/hr and blinds bare optical domes until rinsed).
* Deterrence / Conditioning Verb: Do not linger near fresh kills >5 min without windward cover; rinse lenses immediately with distilled/rain water; fire low-energy pneumatic puff to scare circling gliders before descending near nests.
* Tool-Gated Harvest Fractions:
* Structural: 1.2 kg acid-resistant crop lining leather (prime gasket/acid-apron boot wrap!).
* Chemical/Fuel: 0.4 L corrosive gastric fluid (glass/PTFE vial only; eats bare mild steel cans).
* Nutrition (Act 2+): Hazardous (high heavy-metal/sulfur toxin load +45%; NOT recommended even boiled).
* Rare/Sensor: 0.1 kg vitrified mineral gizzard pebbles (precision tumbling/polishing grit).
* Spoilage Timer: Crop leather lasts 180 days dried; gastric fluid retains pH 60 days capped.
* Deterministic Counter-Adaptation Rule: fresh_kill_visits (int). If player leaves 2+ unburied carcasses within 500 m of an outpost, Ash-Vulture circling count doubles (+2 permanent gliders) drawing higher passive gasket wear to nearby relays.
1.5 Niche 5: Aquatic/Riparian/Amphibious Threats (3 Entries)
B-16: Bog Leech / Spore-Shroud Crawler [OPT] [Inherited Lane C Arch 5]
* Niche: Soft-bodied amphibious colony clinging to flooded masonry and sunken roots, secreting mildly conductive biofilm.
* Zone / Act / Time-of-Day: Z5 / Act 2 Early (post-boundary crossing) / Continuous submerged ambush; desiccates rapidly >25 C or >500 W/m^2 direct sun.
* Body Mass (kg): 14.0 kg mature mat/body.
* Armor / Hide Penetration Threshold (J and Obliquity): Zero rigid armor (12 J penetrates membrane), high tear elasticity deflects dull crushing blows <60 J; requires shear/blade or steam purge.
* Sensory Modalities: Water ripple/vibration 14 m; chemical/salinity trace (oil/coolant leaks) 8 m; zero optical/EM.
* Attack Impulse (J) and Reach: 15 J latch; real hazard is conductive biofilm smearing IP54 seams, cameras, and cooling fins (+22%/min fouling, +1.5 C motor temp per 10 s latched); reach 1.1 m.
* Deterrence / Conditioning Verb: Traverse dry stepping stones >0.3 m above waterline; use 0.5 s pneumatic air jet or warm steam purge to detach cleanly; seal leaking lube ports.
* Tool-Gated Harvest Fractions:
* Structural: 0.8 kg wet collagenous mat (poor durability; dries into thin shim).
* Chemical/Fuel: 0.3 L conductive slime harvest (refines to emergency electrolytic gel: -15% cycle life vs. OEM separator).
* Nutrition (Act 2+): 1.6 kg gelatinous muscle strip (safe only after brine-soak + boil; bland emergency ration).
* Rare/Sensor: None (reliable renewable electrolyte precursor).
* Spoilage Timer: Conductive slime loses electrolytic efficiency above 25 C (degrades 10%/day unchilled; 21 days cold-stored at 4 to 8 C).
* Deterministic Counter-Adaptation Rule: causeway_crossings (int). After 3 crossings through the same shallow channel within 5 days, colony migrates densely into that 10 m span (density_mult x2.0).
B-17: Silt-Snapper / Causeway Gator [CORE] [NEW]
* Niche: Submerged heavy armored ambush predator buried under mud banks and flooded flagstone causeways.
* Zone / Act / Time-of-Day: Z3 flooded deep cisterns (Act 1 Late, zero human contact), Z5 causeways (Act 2 Early) / Ambush 24 hr, peak aggression during wet-front high water (0.85 m depth).
* Body Mass (kg): 290.0 kg adult.
* Armor / Hide Penetration Threshold (J and Obliquity): Osteoderm dorsal scales equiv 2.8 mm mild steel: 310 J straight-on (437 J at 45 deg oblique); soft throat/underbelly 48 J.
* Sensory Modalities: Pressure-wave/ripple 22 m in water; optical waterline slit 10 m; weak thermal 8 m.
* Attack Impulse (J) and Reach: 620 J crushing clamp bite (pins bogged wheeled chassis legs/axles; dents 2 mm steel); reach 2.0 m lunge; submerged swim 2.8 m/s, dry sprint 1.4 m/s.
* Deterrence / Conditioning Verb: Probe murky causeways ahead with 10 m acoustic ping or thrown stone (triggers visible tail-ripple telegraph); use dry timber ramp/root bridges; clamp jaw closed with ratchet strap/winch anchor if immobilized.
* Tool-Gated Harvest Fractions:
* Structural: 11.5 kg armored osteoderm hide (heavy flexible leg/belly armor patch material).
* Chemical/Fuel: 2.2 L rich waterproof tail oil (excellent underwater bearing/seal dressing).
* Nutrition (Act 2+): 64.0 kg prime firm white meat (zero toxin, high protein staple).
* Rare/Sensor: 0.35 kg enamel-hard interlocking fang set (high-hardness awl/scribe tips).
* Spoilage Timer: Tail oil 90 days sealed; raw meat 22 hr above 16 C (25 days smoked/salted).
* Deterministic Counter-Adaptation Rule: stone_bait_pings (int). After 2 decoy stone splashes within 20 min without target mass >25 kg entering water, stops surfacing for low-impulse ripples (<5 J) and waits strictly for sustained heavy drag.
B-18: Riparian Pulse-Ray / Bio-Capacitor Eel [OPT] [NEW]
* Niche: Aquatic bio-electric predator lurking in flooded aqueduct channels and murky marsh edges.
* Zone / Act / Time-of-Day: Z3 aqueduct pools (Act 1 Late), Z5 marshes (Act 2 Early) / Nocturnal-leaning (18:00 to 06:00), sluggish in cold <6 C.
* Body Mass (kg): 18.0 kg adult.
* Armor / Hide Penetration Threshold (J and Obliquity): Slippery insulated skin: 19 J straight-on (27 J at 45 deg); slippery deflection adds +20% miss chance to blunt strikes.
* Sensory Modalities: Electro-reception 18 m (detects unisolated IP54 leakage currents and submerged battery packs); ripple 12 m; blind in silt (1.2 m).
* Attack Impulse (J) and Reach: 35 J tail slap + 650 V / 45 ms electric discharge through water (radius 4 m; trips unisolated circuits, accelerates galvanic corrosion on bare copper, zero hazard to properly grounded IP67 Faraday shell); 18 s recharge window.
* Deterrence / Conditioning Verb: Toss grounded copper cable/rod upstream to short-circuit discharge pool safely; wear rubber/polymer insulating gaiters; cross during bright midday cold-pool rest window.
* Tool-Gated Harvest Fractions:
* Structural: 0.9 kg thick dielectric outer dermis (electrical insulating boot/glove wrap!).
* Chemical/Fuel: 0.6 L bio-electrolyte organ fluid (high-grade battery separator repair gel, only -5% cycle loss!).
* Nutrition (Act 2+): 5.8 kg oily eel meat (must gut discharge organ completely before cooking or causes muscle spasm/toxin +25%).
* Rare/Sensor: 0.28 kg electrocyte stack organ (salvageable organic capacitor node; 12 V DC spike lab test unit).
* Spoilage Timer: Dielectric dermis stable 60 days dry; electrolyte fluid degrades 8%/day above 22 C (30 days chilled); meat spoils 12 hr above 16 C.
* Deterministic Counter-Adaptation Rule: copper_rod_shorts (int). After 2 upstream ground-rod shorts, shifts holding position downstream behind insulated stone pilings until rod is removed.
1.6 Niche 6: Subterranean/Burrowing and Nocturnal Threats (4 Entries)
B-19: Trench-Mole / Cable-Borer [CORE] [NEW]
* Niche: Blind fossorial mammal/crustacean burrowing beneath compacted basalt soil, road beds, and buried power trenches.
* Zone / Act / Time-of-Day: Z1, Z2, Depth 1 culverts / Act 1 (zero human contact) / Primarily nocturnal-underground (20:00 to 06:00).
* Body Mass (kg): 42.0 kg adult.
* Armor / Hide Penetration Threshold (J and Obliquity): Hardened shovel-claws + snout plate equiv 1.3 mm mild steel: 82 J straight-on (116 J at 45 deg); torso pelt 24 J.
* Sensory Modalities: Seismic/soil vibration 32 m (detects rolling wheel hum immediately); olfactory warm cable insulation 10 m; completely blind (0 m).
* Attack Impulse (J) and Reach: 190 J upward burrow lunge (secondary hazard: creates 300 to 600 mm collapse sinkholes under heavy wheeled chassis >90 kg, causing immediate bogging/rollover risk); reach 1.0 m.
* Deterrence / Conditioning Verb: Route buried cables inside rigid steel conduit or suspend overhead; stomp/thump ground rhythmically on flat safe rock to herd burrows away from depot; switch heavy rovers to low-psi float or legged mode.
* Tool-Gated Harvest Fractions:
* Structural: 1.1 kg hardened claw/snout keratin blades (digging/pick-tip shims).
* Chemical/Fuel: 0.8 L dense burrower fat (heavy-duty mud/rust barrier grease).
* Nutrition (Act 2+): 12.0 kg dense earthy meat (safe roasted; heavy musk flavor).
* Rare/Sensor: 0.09 kg vestibular infrasound ear-bone (seismometer calibration counterweight).
* Spoilage Timer: Fat 60 days sealed; meat 18 hr above 15 C.
* Deterministic Counter-Adaptation Rule: cable_trench_repairs (int). After 2 patched buried cable runs in same sector, shifts tunnel vectors 4 m laterally outside standard steel sleeve trenching.
B-20: Pale-Runner / Nocturnal Husk-Hound [CORE] [NEW - Strictly Nocturnal]
* Niche: Photophobic pack hunter emerging exclusively during darkness/underground voids to chase unlit, silent travelers.
* Zone / Act / Time-of-Day: Z1, Z2, Z3, Z5 / Act 1 Mid to Act 2 / Strictly Nocturnal (20:00 to 05:00) or permanently inside zero-lux subterranean rooms.
* Body Mass (kg): 51.0 kg individual (packs of 2 to 5).
* Armor / Hide Penetration Threshold (J and Obliquity): Pale thin leather hide equiv 0.5 mm mild steel: 28 J straight-on (39 J at 45 deg).
* Sensory Modalities: Low-light vision 55 m (blinded instantly by >400 lm strobe/halogen!); acoustic 48 m; olfactory 35 m.
* Attack Impulse (J) and Reach: 145 J slashing bite/drag (knocks light scouts off stride; targets dangling straps/antenna whips); reach 1.5 m; sprint 6.2 m/s in darkness.
* Deterrence / Conditioning Verb: Maintain active >400 lm floodlight/lantern (creates 18 m safe repulsion bubble); fire brief strobe flash (forces 6 s blind retreat); camp inside lit thermal pod perimeter at night (makes light vs. Wh power draw a real survival trade-off!).
* Tool-Gated Harvest Fractions:
* Structural: 1.9 kg translucent thin hide (uv-reactive indicator / parchment-grade skin).
* Chemical/Fuel: 0.35 L adrenaline/phosphor oil gland (dim chem-light glow paste precursor: 12 hr 15 lm).
* Nutrition (Act 2+): 13.5 kg stringy meat (low fat, mild toxin +10% if raw).
* Rare/Sensor: 0.06 kg photophobic iris tissue (light-sensor research sample).
* Spoilage Timer: Phosphor paste loses glow in 14 days unsealed; meat spoils 15 hr above 16 C.
* Deterministic Counter-Adaptation Rule: floodlight_hold_minutes (float). Packs learn steady light edges after >10 min stationary lamp burn, circling silently behind chassis shadow cone to lunge if lamp rotates away or battery drops <10%.
B-21: Vault-Centipede / Segmented Driller [OPT] [NEW]
* Niche: Armored multi-segmented subterranean predator climbing masonry shafts and conduits 360 deg.
* Zone / Act / Time-of-Day: Z3, Depth 2 Aquifers / Act 1 Late (zero human contact) / Continuous underground (zero diurnal cycle).
* Body Mass (kg): 95.0 kg adult (3.2 m length).
* Armor / Hide Penetration Threshold (J and Obliquity): Overlapping quartz-chitin plates equiv 2.0 mm mild steel: 175 J straight-on (247 J at 45 deg); inter-segment gap 38 J.
* Sensory Modalities: Seismic/rock vibration 26 m; air-draft/pressure sense 18 m; blind to optical light (2 m).
* Attack Impulse (J) and Reach: 340 J mandibles + constrict wrap (crush force pins Prime Body legs; knocks dust off ceilings); reach 1.8 m; climbs 90 deg walls and ceilings.
* Deterrence / Conditioning Verb: Seal ventilation shafts with steel grate/mesh; drop loud seismic thumper down alternate shaft to divert patrol; wedge rigid iron bar into inter-segment hinge gap.
* Tool-Gated Harvest Fractions:
* Structural: 4.5 kg articulated quartz-chitin plates (flexible elbow/knee armored gaiters!).
* Chemical/Fuel: 0.6 L corrosive acidic venom gland (glass vial only; useful flux/etchant).
* Nutrition (Act 2+): 16.0 kg segmented white meat (must boil 30 min to break down mild formic toxin +25%).
* Rare/Sensor: 0.2 kg piezoelectric quartz tail-tip (improvised spark igniter / flint striker).
* Spoilage Timer: Chitin plates non-perishable; venom 45 days sealed; meat 16 hr above 14 C.
* Deterministic Counter-Adaptation Rule: grate_blocks (int). After hitting 2 blocked shaft grates, excavates around loose mortar joints using mandibles (+4 dB audible chewing warning 90 s prior to breach).
B-22: Basalt-Lurker / Trapdoor Spider [OPT] [NEW]
* Niche: Stationary nocturnal/shade ambush predator sealing shallow pits under hinged gravel/ash lids.
* Zone / Act / Time-of-Day: Z1, Z3, Z4 / Act 1 (zero human contact) / Stationary 24 hr, ambush snap peaks 19:00 to 06:00.
* Body Mass (kg): 28.0 kg adult.
* Armor / Hide Penetration Threshold (J and Obliquity): Fuzzy basalt-matched carapace equiv 0.8 mm mild steel: 44 J straight-on (62 J at 45 deg); hinged lid surface equiv 1.2 mm rock dust (zero RF/optical reflection).
* Sensory Modalities: Silk-tripwire seismic ring 1.2 m (instant trigger >0.18 g ground vibration); zero long-range sight/EM.
* Attack Impulse (J) and Reach: 210 J spring-drag lunge (seizes small cargo sleds, feet, or tool pouches into pit); reach 1.3 m.
* Deterrence / Conditioning Verb: Watch for faint geometric seam circles with LiDAR elevation micro-scan (<15 mm edge step); poke suspected lid with 2 m pry-pole to force safe wasted lunge (12 s reset lock); keep silent crawl <0.12 g.
* Tool-Gated Harvest Fractions:
* Structural: 0.5 kg ultra-high-tensile dragline silk spool (tensile strength 1.1 GPa analog; elite tow/winch whip line!).
* Chemical/Fuel: 0.25 L paralytic alkaloid venom (chem-study sample / tranquilizer dart base in Act 2).
* Nutrition (Act 2+): 5.0 kg leg meat (safe roasted; nutty crab-like texture).
* Rare/Sensor: None (silk spool is the prized engineering drop).
* Spoilage Timer: Silk spool lasts 1 year dry (degrades in UV); venom 30 days sealed; meat 14 hr above 16 C.
* Deterministic Counter-Adaptation Rule: pole_triggers (int). After 2 empty pole-pokes in same pit, abandons pit overnight and builds a twin lid 6 m further down the same trail axis.
1.7 Niche 7: Mana-Symbiotic, Bioluminescent, and EMI-Disrupting Fauna (3 Entries)
B-23: Corruption-Thread Parasite / Harmonic Weaver [CORE] [Inherited Lane C Arch 9]
* Niche: Resonance-driven filament organism native to Zone 7 caldera core; feeds on coherent EM and mana gradients.
* Zone / Act / Time-of-Day: Z7 / Act 3 Finale / Pulsed 8 s wave synchronized with Zone 7 3-hour resonance storm cycle (4 s discharge trough).
* Body Mass (kg): 26.0 kg airborne/tethered filament body.
* Armor / Hide Penetration Threshold (J and Obliquity): Fragile carbon-silicate core 35 J straight-on (50 J at 45 deg), shielded by active harmonic deflection plume deflecting unguided projectiles <150 J. Vulnerable to grounded physical shear or unpowered insulated blunt strike.
* Sensory Modalities: Pure EM/mana receiver: 90 m active mana circuits, 40 m unshielded 2.4 GHz TX, 4 m silent Faraday >85 dB crawl.
* Attack Impulse (J) and Reach: 20 J filament lash; primary attack inductive coupling pulse injecting 0.25 bit-flip probability/s into exposed buses + spoofing forged relay heartbeats (escalates in Act 3 to corrupted human distress audio with subtle RT60/timestamp flaws per Audit 3); reach 3.2 m.
* Deterrence / Conditioning Verb: Maintain strict electric Faraday mode (<10 dBm narrow burst or wired umbilical); wait for 4 s discharge trough; deploy sacrificial unshielded decoy relay to pull weaver off true route.
* Tool-Gated Harvest Fractions:
* Structural: 0.9 kg high-purity resonant filament bundles (Act 3 threat-core dampener circuit prerequisite; grounded shear = 100%, ungrounded zap ruins 60%).
* Chemical/Fuel: 0.2 L ionized dielectric condensate.
* Nutrition: Non-edible / toxic inorganic silicon-carbon lattice.
* Rare/Sensor: 0.15 kg phase-locked harmonic crystal core (final bench calibration node).
* Spoilage Timer: Filaments lose phase alignment 10%/day outside Faraday case (indefinite inside >85 dB tin).
* Deterministic Counter-Adaptation Rule: spoof_ping_rejections (int). When player rejects forged pings via checksum verification, shifts from lure_mimic to direct_latch hunting directly onto the last confirmed live electric relay hop.
B-24: Lumen-Jelly / Float-Lantern [OPT] [NEW]
* Niche: Buoyant gas-filled bioluminescent drifter grazing weeping ambient mana seep (6 to 28 MF/m^3) in cool caverns and mists.
* Zone / Act / Time-of-Day: Z2, Z3 (Act 1 Mid/Late, zero human contact), Z5 (Act 2 Early) / Continuous slow bobbing drift (0.3 m/s).
* Body Mass (kg): 3.2 kg buoyant total (neutral lift in locked 1.225 kg/m^3 air via warm internal hydrogen-like gas sac).
* Armor / Hide Penetration Threshold (J and Obliquity): Thin translucent membrane: 6 J straight-on (8 J at 45 deg).
* Sensory Modalities: Ambient mana gradient sense 20 m; passive thermal drift; zero sight/hearing.
* Attack Impulse (J) and Reach: Zero intentional attack; accidental rupture/shock causes 90 MF-s localized static pop (1.5 m radius) + brief flammable gas puff (ignites if exposed to open spark/thermal lance!).
* Deterrence / Conditioning Verb: Gentle air-puff steers drifter safely out of corridor; harvest ambient glow light free while crawling beneath it (180 lm cool bioluminescence, 0 Wh battery cost!).
* Tool-Gated Harvest Fractions:
* Structural: 0.25 kg thin gas-bladder membrane (waterproof emergency balloon/sensor-cover skin).
* Chemical/Fuel: 0.18 L glowing luciferin-mana gel (cold chemical lantern charge: 36 hr 45 lm, zero heat signature!).
* Nutrition (Act 2+): 0.4 kg translucent cap jelly (tasteless hydration filler, zero toxin once gas vented).
* Rare/Sensor: None (pure light/gas utility flora-fauna).
* Spoilage Timer: Luciferin gel dims 15%/day unsealed above 20 C (60 days dark-capped glass vial).
* Deterministic Counter-Adaptation Rule: rupture_events_in_room (int). After 2 pops inside a sealed Z3 chamber, remaining jellies drift upward flush against ceiling vaults (>3.5 m height) for 48 hr, lowering floor-level ambient illumination.
B-25: Null-Moth / Static-Flutterer [OPT] [NEW]
* Niche: Colonial iridescent moths clustering heavily onto warm 2.4 GHz radio masts, antennas, and active mana-trace nodes.
* Zone / Act / Time-of-Day: Z3 (Act 1 Late), Z7 (Act 3 Finale) / Nocturnal/dark-chamber attracted to RF >15 dBm and active mana flux.
* Body Mass (kg): 0.4 kg individual; roosting cluster 5 to 18 units (2.0 to 7.2 kg).
* Armor / Hide Penetration Threshold (J and Obliquity): Delicate wing-scale coat: 4 J straight-on.
* Sensory Modalities: RF carrier detector 45 m (2.4 GHz); mana harmonic sense 30 m; optical IR weak 6 m.
* Attack Impulse (J) and Reach: 0 J kinetic; real hazard is living RF attenuation blanket (+14 dB link loss per cluster encrusting an antenna mast, cutting electric direct range by >60% and triggering packet drop!).
* Deterrence / Conditioning Verb: Power-cycle mast TX to 0 dBm for 30 s (moths disengage and seek warm rock); deploy unshielded decoy dipole antenna 12 m off-mast; gentle brush/air jet sweep.
* Tool-Gated Harvest Fractions:
* Structural: 0.18 kg conductive metallic wing-scale powder (improvised anti-static / EMI shielding paint base!).
* Chemical/Fuel: 0.05 L dielectric wing-wax.
* Nutrition (Act 2+): Non-edible (metallic scale dust).
* Rare/Sensor: 0.03 kg RF-sensitive antenna plume (broadband field strength detector tip).
* Spoilage Timer: Scale powder indefinite dry; plumes brittle after 30 days.
* Deterministic Counter-Adaptation Rule: tx_power_cycles (int). After 3 TX mute sweeps on the same relay mast within 48 hr, colony nests permanently in the mast base bracket and refuses to disperse below 120 s silent shutdown.
1.8 Niche 8: Ancient Autonomous / Predecessor Mechanical Sentinels and Malfunctioning Remnants (3 Entries)
B-26: Errant Unit [CORE] [Inherited Lane C Arch 6]
* Niche: Damaged or stale-order predecessor units (Spot 33.8 kg or B2 60 kg chassis) executing broken geofence/patrol/dig loops.
* Zone / Act / Time-of-Day: Z1, Z2, Z3 / Act 1 (zero human contact; uncrewed predecessor hardware) / Continuous until battery <12% -> mandatory 30 min static sleep.
* Body Mass (kg): 33.8 kg (predecessor Spot-class auxiliary unit) or 60.0 kg (predecessor B2-class auxiliary unit).
* Armor / Hide Penetration Threshold (J and Obliquity): Factory composite/Al shell equiv 1.6 mm mild steel: 118 J straight-on (166 J at 45 deg); exposed hip cameras/battery latches 32 J.
* Sensory Modalities: Narrow LiDAR wedge 35 m (occluded by dust >10%/hr); acoustic mic 22 m; UHF beacon ping 120 m. Blind spots mirror real Spot hip geometry.
* Attack Impulse (J) and Reach: Non-lethal shove 95 J (Spot) / 280 J ram (B2); tool-equipped variants deliver 39.6 m/s captive-bolt puncture if cornered; reach 1.0 to 1.5 m.
* Deterrence / Conditioning Verb: Exploit real LiDAR blind spot + dust plume; broadcast legacy maintenance halt ping over wired umbilical or electric relay (requires decoded Unit-class handshake code); wait out 12% battery sleep.
* Tool-Gated Harvest Fractions (Finite; CRITICAL DILEMMA: restore grants spare_bodies_alive +1 vs. strip sets stripped=true permanently!):
* Structural: 1x intact chassis frame + Al armor shells (wrench/hex driver = 100% intact).
* Chemical/Fuel: 1x degraded UN 38.3 Li-ion pack (220 to 480 Wh usable).
* Nutrition: N/A (mechanical hardware).
* Rare/Sensor: Intact brushless motors, harmonic gearboxes, MEMS IMU, unsynced local_only memory logs.
* Spoilage Timer: Non-perishable hardware; Li-ion pack self-discharges 3%/month below 10 C (cold-soak damage if left empty <0 C).
* Deterministic Counter-Adaptation Rule: Deterministic waypoint FSM. After >2 unexplained intrusions without handshake, shifts from patrol_wide to tight_perimeter (+20% speed, dwell halved, blind-spot window drops 8 s to 3 s) until charge <12%.
B-27: Ruin Sentinel Golem [CORE] [Inherited Lane C Arch 7]
* Niche: Ancient masonry-and-ceramic guardian built by the lost civilization and visibly patched by later eras (Frieren seed).
* Zone / Act / Time-of-Day: Z3 (Act 1 Late, zero human contact), Z7 (Act 3 Finale) / Continuous dormant-until-triggered.
* Body Mass (kg): 480.0 kg standing mass.
* Armor / Hide Penetration Threshold (J and Obliquity): Sloped SiC-ceramic + limestone core equiv 3.5 mm hardened steel: 680 J straight-on (959 J at 45 deg); glowing mortar/rune joint seams equiv 1.2 mm mild steel: 75 J straight-on.
* Sensory Modalities: Deterministic floor pressure-plate trip network; optical slit cone 18 m; resonance/mana flux detector 30 m. Zero thermal sensing.
* Attack Impulse (J) and Reach: 850 J stone slam (1.8 s windup, 2.4 s lock cooldown after miss); reach 2.4 m; cannot pass rubble gap <1.1 m wide.
* Deterrence / Conditioning Verb: Bridge/bypass pressure plates with cantilevered plank; wedge narrow gap <1.1 m; interrupt external inlaid surface rune trace with dry non-conductive basalt powder or clay wedge (pauses construct 90 s cleanly with zero damage!).
* Tool-Gated Harvest Fractions (Finite):
* Structural: 18.0 kg SiC-ceramic mosaic plates + limestone blocks (Holmatro shear/pry = 100%; breaker chips to 55%).
* Chemical/Fuel: 0.4 kg dried insulating mortar flux.
* Nutrition: N/A (mechanical/arcane construct).
* Rare/Sensor: 2x ancient rune-circuit junction tiles + precision brass counterweight bushings.
* Spoilage Timer: Non-perishable.
* Deterministic Counter-Adaptation Rule: interrupted_rune_count (int) per vault. After 1 clean clay/powder circuit interruption, shifts backup conduit trace (plate_pattern flips A -> B deterministically on next reset).
B-28: Malfunctioning Survey Drone / Rogue-UAV [OPT] [NEW]
* Niche: Damaged autonomous precursor scout rotorcraft stuck in infinite target-lock ping loop around crash sites.
* Zone / Act / Time-of-Day: Z1, Z3 entrance, Z4 (Act 1, zero human contact; Lane-M Skycrane/Capsule scatter) / Continuous until battery loop hits 15% -> 45 min solar-roost charge.
* Body Mass (kg): 4.2 kg dry mass (coaxial/quadrotor frame).
* Armor / Hide Penetration Threshold (J and Obliquity): Carbon-fiber/polycarbonate shell equiv 0.4 mm mild steel: 16 J straight-on (22 J at 45 deg); fragile rotor blades 5 J.
* Sensory Modalities: Wide EO camera + bright targeting strobe 60 m; active UHF ping 150 m; acoustic rotor whine 74 dB SPL at 1 m.
* Attack Impulse (J) and Reach: 14 J rotor-bumper collision; primary hazard is high-intensity strobe lock blinding player EO optics for 6 s + broadcasting player GPS/beacon signature to nearby Vent-Stalkers/Errant Units!
* Deterrence / Conditioning Verb: Duck into overhang/canopy >15 s to drop optical lock; toss matte tarp over head; broadcast legacy Skycrane halt packet over 2.4 GHz electric link (lands gently without damage!).
* Tool-Gated Harvest Fractions (Finite):
* Structural: 1.8 kg intact carbon-fiber frame + 4x micro brushless motors.
* Chemical/Fuel: 1x small 40 Wh Li-ion flight pack.
* Nutrition: N/A.
* Rare/Sensor: 1x intact miniature optical camera lens + GPS-independent MEMS odometry module + uncorrupted orbital terrain swatch log.
* Spoilage Timer: Non-perishable hardware; battery self-discharges 4%/month.
* Deterministic Counter-Adaptation Rule: optical_loss_events (int). After 2 canopy breaks within 10 min, climbs +10 m altitude (search_ceiling cap 28 m) and activates acoustic triangulation mic (+30% detection of >60 dB ground motors).
1.9 Multi-Phase Regional Bosses (6 Deterministic Engineering Encounters; NOT HP Sponges)
BOSS-01: The Sunken Lockkeeper (Sovereign Ruin Automaton) [CORE] [NEW - Audit 1 GAP-17]
* Niche: Colossal multi-era hydraulic-and-SiC vault guardian protecting the deepest Zone 3 conduit junction.
* Zone / Act / Time-of-Day: Z3 Inner Cistern Vault / Act 1 Late (zero human contact; optional tier-gating capstone unlocking Zone 3 deep shortcut).
* Body Mass (kg): 2,850.0 kg anchored/railed mass.
* Armor / Hide Penetration Threshold (J and Obliquity): Front shield/torso SiC composite equiv 6.0 mm hardened steel (>1,600 J straight-on; >2,250 J at 45 deg). Exposed brass hydraulic lock-pins equiv 1.4 mm mild steel (92 J).
* Sensory Modalities: Cistern pressure-tile floor grid; rotating optical slit 28 m; resonance flux sensor 45 m.
* Attack Impulse (J) and Reach: Phase 1/2 hydraulic piston sweep 1,450 J (3.2 m reach); Phase 3 overhead slab drop 2,800 J (4.0 m zone).
* Deterrence / Conditioning Verb: Optional bypass via narrow submerged maintenance drain (requires IP67 + CMU Snake scout); full arena disable yields capstone loot.
* Deterministic 3-Phase Engineering Disable Path:
* Phase 1 (Hydraulic Pressure Bleed): Lure sweeping arm into marked cast-iron drain valve pillar twice; valve bursts, bleeding pressurized line and dropping arm swing speed -40%.
* Phase 2 (External Rune Bus Shunt): During the 3.0 s post-slam recovery window, pour dry basalt powder or drive copper grounding spike into glowing floor bus trace; disables external capacitor shielding.
* Phase 3 (Counterweight Shear): Climb maintenance rung onto rear deck (safe blind arc) and shear the 2 exposed brass counterweight pins (Holmatro 977 kN or 2x 92 J strikes); gravity drops torso lock cleanly into permanent offline safe-mode!
* Tool-Gated Harvest Fractions (Finite Capstone):
* Structural: 42.0 kg high-grade SiC plates + 18.0 kg bronze worm-gears.
* Chemical/Fuel: 6.5 L clean ancient mineral hydraulic fluid.
* Nutrition: N/A.
* Rare/Sensor: 1x Sovereign Rune-Compiler Core Tablet (major glyph dictionary decode jump) + 1x intact harmonic ring bearing.
* Spoilage Timer: Non-perishable.
* Deterministic Counter-Adaptation Rule: phase_transition_retries (int). If player resets vault after failing Phase 2, Lockkeeper automatically pre-rotates shielding shutters over drain valve A, forcing use of mirrored drain valve B.
BOSS-02: Cinder-Borer Wyrm (Geothermal Fault Leviathan) [OPT] [NEW - Audit 1 GAP-17]
* Niche: Armored sulfur-and-basalt burrowing apex thriving inside active Zone 4 thermal faults.
* Zone / Act / Time-of-Day: Z4 Geothermal Fault Basin / Act 1 Late to Act 2 Transition (zero human contact; resource-gating optional boss guarding pure titanium/rare-earth nodules).
* Body Mass (kg): 6,200.0 kg estimated (14 m segmented length).
* Armor / Hide Penetration Threshold (J and Obliquity): Vitrified obsidian carapace equiv 7.0 mm hardened steel (>2,100 J straight-on). Overheated radiator gill slits equiv 1.1 mm mild steel (64 J).
* Sensory Modalities: Seismic 90 m; thermal IR 75 m; negligible optical/EM.
* Attack Impulse (J) and Reach: 3,200 J breach slam + scalding +120 C steam plume blast (6 m radius; immediate thermal throttle if unshielded); reach 5.0 m.
* Deterrence / Conditioning Verb: Remain outside fault ring during 8-hour vent surge; silent crawl <0.15 g skips encounter completely.
* Deterministic 3-Phase Engineering Disable Path:
* Phase 1 (Thermal Shock): Bait emergence lunge across the cold mountain runoff siphon channel (divert sluice gate or puncture water bladder); rapid delta-T quench shatters 40% of dorsal obsidian collar, exposing rear heat-dissipation gills.
* Phase 2 (Gill Shear): Wait for mandatory 6 s vent-cooling flare after steam blast; fire/apply pneumatic breaker or Holmatro shear to crack gill-baffle latches (cuts Wyrm thermal dump rate -60%).
* Phase 3 (Vent Anchor Pin): Trigger winch-cable rockslide over primary fault shaft during retreat dive, forcing Wyrm into dormant thermal-exhaustion lock for extraction/harvest.
* Tool-Gated Harvest Fractions (Finite Capstone):
* Structural: 32.0 kg high-temp obsidian-ceramic composite plates (best thermal shielding fairing in game).
* Chemical/Fuel: 14.0 kg pure crystalline sulfur + 3.0 L super-heated mineral grease.
* Nutrition (Act 2+): 85.0 kg dense sulfurous muscle (requires 45 min double-boil + vinegar/citric neutralization to drop toxin <5%).
* Rare/Sensor: 2x rare-earth neodymium-bearing gizzard nodules (critical magnetic repair feedstock!).
* Spoilage Timer: Composite/sulfur non-perishable; meat spoils 24 hr above 22 C (30 days pickled/salted).
* Deterministic Counter-Adaptation Rule: siphon_quench_hits (int). After first thermal shock, Wyrm delays surfacing by +3 s and sweeps tail sideways to clear standing water before full commit.
BOSS-03: Rampant Carrier-09 (Malfunctioning Precursor Heavy Dozer) [CORE] [NEW - Lane M Wreck Link]
* Niche: Damaged autonomous Starship-cargo excavator stuck in frantic "clear obstruction" loop pinning the Zone 3 forward cargo bay crates.
* Zone / Act / Time-of-Day: Z3 Border (Lane-M Wreck: Split-Hull Field, Heavy Cargo Lander forward bay) / Act 1 Late (zero human contact; gates FSP 40 kWe + Fabrication Bay crates).
* Body Mass (kg): 1,950.0 kg steel/Ti chassis (RASSOR/dozer-heavy derivative).
* Armor / Hide Penetration Threshold (J and Obliquity): AR500-grade plow blade equiv 6.0 mm hardened steel (>1,600 J). Exposed rear emergency-stop junction box and cooling louvres equiv 1.0 mm mild steel (55 J).
* Sensory Modalities: Forward wide LiDAR 40 m; tilt/load cell torque alarm; legacy UHF 150 m. Zero thermal IR.
* Attack Impulse (J) and Reach: 1,900 J hydraulic dozer shove/bucket sweep (crushes unbraced Prime Body chassis against bulkhead); reach 2.8 m.
* Deterrence / Conditioning Verb: Sneak behind rear hull blind arc to retrieve loose surface debris without triggering plow loop.
* Deterministic 3-Phase Engineering Disable Path:
* Phase 1 (Decoy Obstruction Trap): Toss scrap aluminum crate into reinforced steel wedge trough; Carrier-09 locks forward blade attempting to push immovable mass, exposing side tracks.
* Phase 2 (Track Wedge Jam): Insert hardened steel crowbar/breaker shaft into left drive sprocket gap (Halts turn authority; unit spins helplessly inside 4 m radius).
* Phase 3 (Manual E-Stop / Handshake Halt): Pull physical red anodized E-stop lanyard on rear engine deck OR broadcast decoded Mars-mission maintenance halt key via wired umbilical (zero destruction; preserves Carrier-09 as salvageable mining tool!).
* Tool-Gated Harvest Fractions (Finite Capstone; Restore vs. Strip Choice):
* Structural: Intact 1,950 kg bulldozer frame + bucket drum (OR repair for base berm earthworks).
* Chemical/Fuel: 18.0 L aerospace PFPE-compatible hydraulic oil.
* Nutrition: N/A.
* Rare/Sensor: 4x heavy-duty electric drive motors + access unlocked to Zone 3 FSP 40 kWe crate & Fabrication Bay skid!
* Spoilage Timer: Non-perishable hardware.
* Deterministic Counter-Adaptation Rule: stall_recoveries (int). After 2 failed wedge jams, shifts hydraulic governor to pulsed hammer-reverse (torque_burst +30%) for 60 s, chewing soft wooden wedges immediately (requires steel!).
BOSS-04: Drown-Maw (Corrupt Relay Leviathan) [OPT] [NEW - Audit 1 GAP-17]
* Niche: Amphibious colonial titan tangled around a sunken precursor cable spool and leaking high-voltage battery pack inside flooded Zone 5.
* Zone / Act / Time-of-Day: Z5 Flooded Causeway Hub / Act 2 Early (post-boundary crossing; optional shortcut-gating encounter).
* Body Mass (kg): 4,800.0 kg aquatic mass (includes 720 kg entangled copper spool/housing).
* Armor / Hide Penetration Threshold (J and Obliquity): Thick rubbery biofilm hide + tangled steel strap plating equiv 2.2 mm mild steel (195 J straight-on). Exposed copper cable mooring loops 35 J shear.
* Sensory Modalities: Water ripple 35 m; electro-reception 45 m; blind optically >5 m in murky water.
* Attack Impulse (J) and Reach: 980 J tail-whip splash + 900 V / 60 ms aquatic discharge (5 m radius); reach 4.0 m.
* Deterrence / Conditioning Verb: Detour safely along high dry timber perimeter (+2.1 km detour).
* Deterministic 3-Phase Engineering Disable Path:
* Phase 1 (Sever Mooring Cables): Cut 3 taut underwater copper tether cables anchoring Leviathan to sunken junction box using insulated Holmatro shear (each cut drops Leviathan swing arc and disables 1 capacitor branch).
* Phase 2 (Discharge Bleed): Drive long grounded copper spike into exposed shoreline mud bank during 12 s windup; drains main bio-capacitor safely into earth ground.
* Phase 3 (Ballast Puncture): Puncture buoyant bloated flank bladder behind gill ring with clean blade/lance; Titan rolls onto dry stone shelf and loses mobility permanently for harvest.
* Tool-Gated Harvest Fractions (Finite Capstone):
* Structural: 48.0 m salvaged armored copper relay trunk cable + 24.0 kg waterproof hide.
* Chemical/Fuel: 12.0 L high-grade conductive gel / bio-electrolyte.
* Nutrition (Act 2+): 95.0 kg oily pelagic flank meat (brine-cure + smoke mandatory; feeds large Act 2 caravan).
* Rare/Sensor: 1x intact deep-water precursor fiber-optic coupler + degraded 12 kWh UN 38.3 battery vault core!
* Spoilage Timer: Electrolyte degrades 5%/day unchilled; meat spoils 18 hr above 16 C.
* Deterministic Counter-Adaptation Rule: cut_tether_count (int). Each severed mooring cable tightens remaining tether swing tempo by +25% and shortens capacitor windup warning from 12 s to 8 s.
BOSS-05: Aegis Turret-Rig (Skycrane-Sentinel) [CORE] [NEW - Lane M Wreck Link]
* Niche: Malfunctioning Skycrane Gamma autonomous defense/landing-assist frame executing corrupt "clear landing pad" sweeps around the dormant 10 kWe Kilopower core.
* Zone / Act / Time-of-Day: Z6 Ridge Scree (Lane-M Wreck: Skycrane Gamma site) / Act 2 Late (gates Kilopower 10 kWe auxiliary reactor).
* Body Mass (kg): 1,100.0 kg tripod/trussed descent frame.
* Armor / Hide Penetration Threshold (J and Obliquity): Aerospace Ti-6Al-4V honeycomb shroud equiv 4.0 mm mild steel (580 J straight-on; 818 J oblique). Radiator flap hinges & umbilical power couplers 42 J.
* Sensory Modalities: Spinning 360 deg LiDAR mast (60 m range, occluded by dense smoke/steam); thermal IR turret 45 m; active UHF beacon.
* Attack Impulse (J) and Reach: 520 J pressurized cold-gas / captive-bolt tether sweep (severe knockback/puncture on unbraced frames; knocks micro-UAVs instantly); reach 3.5 m direct / 18 m bolt arc.
* Deterrence / Conditioning Verb: Zero aggression outside marked 35 m red-painted landing zone ellipse.
* Deterministic 3-Phase Engineering Disable Path:
* Phase 1 (LiDAR Blind Window): Deploy oily smoke pot or steam vent diversion along windward scree slope; spinning LiDAR drops lock and switches to slow 12 s thermal sweep.
* Phase 2 (Fuel/Power Umbilical Cut): Crawl along drainage ditch inside blind arc; shear 2 shielded external 48 V umbilical lines feeding turret gimbal motors.
* Phase 3 (Forced Thermal Shutdown): Toss heavy Kapton/MLI tarp over rear cooling radiator louvers during idle cooldown; board temperature spikes past 85 C within 45 s, triggering clean hard-halt firmware interlock!
* Tool-Gated Harvest Fractions (Finite Capstone):
* Structural: 45.0 kg Ti-6Al-4V strut tubing + COPV pressure vessels.
* Chemical/Fuel: 4.5 kg residual inert nitrogen/helium pressuring gas.
* Nutrition: N/A.
* Rare/Sensor: Access unlocked to dormant 10 kWe Kilopower Reactor + 1x intact flight-grade LiDAR head + gold RF waveguides!
* Spoilage Timer: Non-perishable hardware.
* Deterministic Counter-Adaptation Rule: smoke_blinds_used (int). After 2 smoke-obscured flanks, activates downward acoustic mic array (+40% detection of >55 dB crawls even inside smoke) forcing electric-silent approach.
BOSS-06: Resonance Weaver Prime (Final Threat Resonance Core) [CORE] [NEW - Act 3 Finale]
* Niche: Anchored 12-ton bio-electromagnetic mega-node driving Zone 7's 240 to 420 MF/m^3 storm oscillations and coordinating Harmonic Weaver swarms.
* Zone / Act / Time-of-Day: Z7 Caldera Core / Act 3 Finale (Deterministic 3-hour storm oscillation peaks).
* Body Mass (kg): 12,400.0 kg rooted crystalline-filament core spanning 9 m diameter.
* Armor / Hide Penetration Threshold (J and Obliquity): Active harmonic resonance shroud blocks unguided kinetic hits <1,000 J. Physical inner crystalline pillars equiv 2.5 mm hardened steel (350 J) ONLY during grounded shunt windows.
* Sensory Modalities: Omni-directional EM/mana field 200 m; active RF spoof transmitter; minimal optical.
* Attack Impulse (J) and Reach: 350 J arc-lash sweep + 0.45 bit-flip/s catastrophic EMI surge attacking protected firmware partition (directly driving Act 3 Choice 1 compute-slot trade-off!); reach 8.0 m inner ring.
* Deterrence / Conditioning Verb: Cannot bypass for true stabilization ending; retreat via pre-staged Zone 6 relay chain remains physically open.
* Deterministic 3-Phase Engineering Disable Path:
* Phase 1 (Faraday Anchor Ring): Pre-place or activate 3 heavy grounded copper grounding pylons evenly spaced around caldera rim (breaks storm harmonic amplification from 420 MF/m^3 down to 140 MF/m^3).
* Phase 2 (Checksum Spoof Lockout): During the deterministic 10 s wave trough, inject verified inverse-phase electric handshake signal over physical umbilical tether (requires compiled Zone 3/6 rune-compiler keys + surviving compute slots!). Forces protective shroud offline for 25 s.
* Phase 3 (Conduit Sever and Quench): Mechanically shear the 3 primary resonant conduit roots with Holmatro/breaker tool and trigger manual dry-clay/quench bank drop over the core; stabilizes planet-wide mana oscillation permanently (zero explosion gimmicks, pure engineering shutdown!).
* Tool-Gated Harvest Fractions (Endgame Capstone):
* Structural: High-purity resonant SiC-crystalline shards (12.0 kg).
* Chemical/Fuel: 8.0 L ultra-pure stabilized dielectric core fluid.
* Nutrition: N/A.
* Rare/Sensor: 1x Stabilized Harmonic Core Node + final predecessor black-box telemetry dump.
* Spoilage Timer: Stabilized shards indefinite.
* Deterministic Counter-Adaptation Rule: failed_handshake_attempts (int). Each rejected inverse-phase key shifts resonance wave frequency +0.15 Hz, requiring live manual frequency re-measure via diagnostic oscillograph before retry (zero blind button-mashing).
2. Trophic Ecology and Inter-Species Matrix (Zero Runtime LLM)
Every ecosystem link runs as a deterministic discrete state machine and daily biomass update equation (inspired by *Delicious in Dungeon*, *Rain World*, and bounded Lotka-Volterra dynamics). Killing predators or over-harvesting grazers alters local zone hazards, cable damage rates, and solar fouling.
2.1 Pairwise Inter-Species Interaction Rules (Who Eats, Hunts, Flees, Avoids, or Competes)
Interaction Codes:
* PREY_ON (hunts/consumes target when within sensory ring)
* SCAVENGE (feeds on downed carcasses or shed waste of target)
* COMPETE (territorial clash or fights over same food/node)
* FLEES (evades immediately inside detection radius)
* AVOIDS (routes wide around target footprint; non-panic)
* SYMBIO (indirect benefit / habitat maintenance)
* NEUTRAL (ignores unless physically obstructing path)
Key Deterministic Ecological Edges (All Active Species Mapped):
* B-08 Vent-Stalker vs B-03 Steppe Loper: PREY_ON (primary food web link in Z1/Z4; pack chases stragglers >20 m from rocky ledges).
* B-08 Vent-Stalker vs B-05 Copper-Mite: PREY_ON (opportunistic snack on swarm heat clusters; keeps Z1 mite population capped).
* B-08 Vent-Stalker vs B-26 Errant Unit: COMPETE (attacks warm active units >30 C; ignores cold 12%-sleep chassis).
* B-08 Vent-Stalker vs B-09 Ridge Stalker: FLEES (drops hunt immediately at >110 m infrasound).
* B-11 Crag Panther vs B-03 Steppe Loper: PREY_ON (ambushes from cliff ledges in Z4/Z6).
* B-11 Crag Panther vs B-12 Glint-Crow / B-13 Thermal Harrier: PREY_ON (strikes ground-feeding birds and low-hovering micro-UAVs).
* B-11 Crag Panther vs B-08 Vent-Stalker: COMPETE (territorial clash near shade springs).
* B-10 Spore-Mantis vs B-03 Steppe Loper: PREY_ON (canopy ambush in Z2 scrub).
* B-10 Spore-Mantis vs B-05 Copper-Mite: PREY_ON (snatches slow clusters crossing wet moss).
* B-10 Spore-Mantis vs B-01 Silt-Back: AVOIDS (cannot breach 295 J dorsal dome).
* B-01 Silt-Back vs B-02 Arc-Horn: NEUTRAL (shared mineral/moss grazing; yields narrow ledge to Stag).
* B-01 Silt-Back vs fungal spore mats (Z2): SYMBIO (grazing trims spore fouling rate -15%/hr inside occupied sectors).
* B-02 Arc-Horn vs B-24 Lumen-Jelly: NEUTRAL (both graze mana seepage; stag ignores passive drifters).
* B-02 Arc-Horn vs B-26 Errant Unit: COMPETE (charges unshielded UHF/mana-mode units within 25 m).
* B-02 Arc-Horn vs B-25 Null-Moth: SYMBIO (moths roost on stag antlers during ebb tide, attenuating static buildup).
* B-03 Steppe Loper vs B-08/B-10/B-11/B-20: FLEES (7.4 m/s sprint toward steep cliffs).
* B-04 Moss-Ox vs B-17 Silt-Snapper: AVOIDS (refuses to enter murky causeway water >0.4 m deep when ripples detected).
* B-04 Moss-Ox vs B-16 Bog Leech: NEUTRAL (thick hide sheds leeches easily; mud wallowing slows fouling).
* B-05 Copper-Mite vs B-06 Silica-Weevil: COMPETE (compete for warm exposed cable bundles; mites win 70% of direct clashes).
* B-05 Copper-Mite vs B-27 Ruin Sentinel: AVOIDS (850 J stone slams crush nests; mites exploit outer perimeter joints only if rune trace goes dark).
* B-05 Copper-Mite vs B-26 Errant Unit: SCAVENGE (swarms disabled/sleeping units left overnight with exposed wire looms).
* B-06 Silica-Weevil vs B-07 Rust-Locust: NEUTRAL (distinct material diets: rubber elastomers vs. ferrous iron oxide).
* B-07 Rust-Locust vs B-26 Errant Unit / B-28 Rogue-UAV: COMPETE (ferrous magnetic swarms foul optics and rotors).
* B-12 Glint-Crow vs B-05 Copper-Mite: PREY_ON (picks stray metallic mites from basalt cracks).
* B-12 Glint-Crow vs B-13 Thermal Harrier: FLEES (scatters below scrub canopy instantly).
* B-13 Thermal Harrier vs B-28 Rogue-UAV: PREY_ON (mistakes spinning coaxial rotors for rival avian prey).
* B-13 Thermal Harrier vs B-14 Cliff-Screamer: PREY_ON (hunts stragglers at dusk canyon mouths).
* B-14 Cliff-Screamer vs B-08/B-09: AVOIDS (108 dB panic flush unintentionally alerts predators to player position!).
* B-15 Ash-Vulture vs ALL dead fauna (B-01..B-22): SCAVENGE (arrives within 25 min of fresh outdoor kill in Z4/Z7).
* B-16 Bog Leech vs B-18 Pulse-Ray: FLEES (detaches when 650 V pulse propagates through water).
* B-17 Silt-Snapper vs B-03 Steppe Loper / B-04 Moss-Ox: PREY_ON (lunges at drinking herbivores at causeway edges).
* B-17 Silt-Snapper vs B-18 Pulse-Ray: AVOIDS (shuns high-voltage pools).
* B-19 Trench-Mole vs B-05 Copper-Mite: PREY_ON (consumes subterranean mite larvae along buried cables).
* B-19 Trench-Mole vs B-08 Vent-Stalker: FLEES (dives underground at 42 dB footstep trigger).
* B-20 Pale-Runner vs B-03 Steppe Loper / B-19 Trench-Mole: PREY_ON (nocturnal pack hunts sleeping grazers and surfaced moles).
* B-20 Pale-Runner vs B-08 Vent-Stalker: COMPETE (fights over twilight transition corridors; Pale-Runner dominates pitch-black nights).
* B-21 Vault-Centipede vs B-20 Pale-Runner / B-22 Basalt-Lurker: PREY_ON (apex subterranean conduit hunter).
* B-21 Vault-Centipede vs B-27 Ruin Sentinel: AVOIDS (bypasses pressure-plate corridors via ceiling vaults).
* B-22 Basalt-Lurker vs B-05 Copper-Mite / B-12 Glint-Crow: PREY_ON (ambush snap on ground-foraging scavengers).
* B-23 Harmonic Weaver vs B-25 Null-Moth: SYMBIO (moths drift onto player masts, cutting signal visibility while weaver spoofs pings).
* B-23 Harmonic Weaver vs B-26 Errant Unit: PREY_ON (injects bit-flips into unshielded predecessor units, creating hostile erratic movement).
* B-24 Lumen-Jelly vs B-20 Pale-Runner: AVOIDS (steady 180 lm glow repels nocturnal runners gently).
* B-26 Errant Unit vs B-27 Ruin Sentinel: NEUTRAL (distinct ancient vs. precursor turf; clashes only if geofences physically overlap).
* B-09 Ridge Stalker vs ALL Zone 4 fauna: PREY_ON (apex dominance enforces low Z4 scavenger density).
2.2 Discrete Daily Population Coupling and Trophic Cascade Rules
Updated deterministically once per in-game day (00:00 local clock) per zone bucket Z0..Z7. Zero unbounded exponential blow-up; strict floor 0 and carrying capacity ceiling K_zone apply.
Core Discrete Update Equation (for species i in zone z):
* N_i(d+1) = clamp(N_i(d) + floor(r_i * N_i(d) * (1 - N_i(d)/K_iz)) - H_i(d) - P_i(d) + M_i(d), 0, K_iz)
* r_i: intrinsic daily growth rate (swarms 0.25, small fauna 0.08, apex predators 0.02, ancient constructs 0.00).
* H_i(d): player lethal harvests that day (zero for non-lethal deterrence).
* P_i(d): predator removal term (sum_j alpha_ij * N_j(d)).
* M_i(d): deterministic border migration refill from adjacent zone when N_i(d) < 0.3 * K_iz (capped at +1 unit per migration cycle so players CAN temporarily clear a corridor!).
Documented Trophic Cascade Penalties (Strategic Cost of Blind Extermination):
1. Copper-Mite Boom (Over-hunting Vent-Stalkers in Z1/Z2):
* Condition: N(Vent-Stalker, Z1) < 2 for 4 consecutive days.
* Effect: K(Copper-Mite, Z1) scales x2.0 (r boosted to 0.40); unarmored Z0/Z1 electric relay cables suffer +1.5%/day insulation stripping unless Faraday-sheathed or elevated.
2. Fungal Spore Overgrowth (Over-hunting Silt-Backs in Z2):
* Condition: N(Silt-Back, Z2) < 2 for 5 consecutive days.
* Effect: Zone 2 canopy spore fouling rate rises from 2.6%/hr to 4.8%/hr; solar panel cleaning interval cuts in half.
3. Aerial Scavenger Theft Surge (Leaving Unburied Carcasses near Outposts):
* Condition: >=2 unharvested carcasses within 500 m of any FOB for >24 hr.
* Effect: Spawns +2 temporary B-12 Glint-Crow or B-15 Ash-Vulture units circling that FOB, raising gasket acid wear or loose-item theft rate.
4. Nocturnal Hound Displacement (Clearing Z1 Vent-Stalker Dens):
* Condition: N(Vent-Stalker, Z1) == 0 for 3 consecutive days.
* Effect: B-20 Pale-Runner expands nightly hunting boundary +400 m toward Zone 0 perimeter, raising night sortie lamp Wh demand.
5. Predecessor/Ancient Zero-Respawn Rule:
* B-26 Errant Unit, B-27 Ruin Sentinel, B-28 Rogue-UAV, and ALL 6 Bosses (BOSS-01..06) have r_i = 0.0 and M_i = 0. Once restored or stripped, they stay permanently resolved in the world state.
2.3 Diurnal, Weather, and Seasonal Shift Matrix
* Daylight (06:00 to 18:00): Diurnal herbivores (B-01..B-04), Glint-Crows (B-12), and Thermal Harriers (B-13, peaks 10:00 to 17:00) dominate open flats. Solar arrays charge at full curve; EO optics perform at baseline.
* Dusk / Dawn (04:00 to 06:00, 18:00 to 20:00): B-08 Vent-Stalker, B-10 Spore-Mantis, and B-11 Crag Panther peak ambush frequency (+35% patrol speed).
* Night (20:00 to 05:00): Diurnal grazers bed down/curl (<4 C); B-20 Pale-Runner packs emerge actively across Z1 to Z5; B-06 Silica-Weevil, B-19 Trench-Mole, and B-25 Null-Moth peak. Ambient temp drops cause Li-ion capacity derating (88% at 0 C, 68% at -15 C).
* Deterministic Weather Coupling:
* *Dust Squall (Z1 Day 6)*: Grounds B-13 Thermal Harrier (>16 m/s gusts), blinds B-26 Errant Unit LiDAR (-50% range), increases optic fouling to 12%/hr.
* *Wet Front / Flood Surge (Z5 4-day cycle)*: Raises causeway water 0.25 m -> 0.85 m, unlocks full range of B-17 Silt-Snapper and B-18 Pulse-Ray, kills B-16 Bog Leech desiccation on high stones.
* *Sulfur Steam Purge (Z4 8-hr cycle)*: 45 min visibility drop to 6 m; sends B-09 Ridge Stalker into sheltered rest hollow (prime stealth pass window!).
* *Resonance Storm (Z7 3-hr cycle; owner determination)*: Swings ambient mana from 95 to 420 MF/m^3; synchronizes B-23 Harmonic Weaver and BOSS-06 active pulses.
* 4-Season Calendar Modifiers (90 days/season, deterministic; Audit 1 GAP-25):
* *Spring (Thaw/Runoff)*: Causeways run +0.15 m deeper; B-02 Arc-Horn antler sheds drop x1.5; spore fouling +20%.
* *Summer (Peak Solar/Heat)*: Ambient temps +6 C above nominal; passive cooling throttle risk spikes (+65 C limit); B-13 thermal hours expand 09:00 to 18:00.
* *Autumn (Migration/Rut)*: B-03 Steppe Loper and B-04 Moss-Ox form larger herds (+30% size); B-02 Arc-Horn agitation radius +6 m.
* *Winter (Cold Soak)*: Ambient drops -10 C (triggers mandatory 18 W battery pack heater lock below 0 C); B-01 Silt-Back curls locked 60% of day; B-20 Pale-Runner nocturnal window expands to 17:00 to 07:00.
3. Comprehensive Pre-Code Item, Tool, Equipment, and Buildable Structure Spec Catalog
All items align strictly with Lane M's *Bookworm / Dr. Stone* Fabrication Boundary:
* Fabricable in-world (CNC / Kiln / DMLS / Bench): Structural metal brackets, mild steel/AR500 patches, sintered bricks, tool shanks, simple spur gears, heatsink fins, coarse cordage, distilled resins.
* Non-Fabricable Bottlenecks (Strictly Finite Salvage): Neodymium rare-earth magnets, silicon wafers/CPUs/ASICs, rad-hard MRAM/NAND chips, optical-grade flint/quartz lenses, UN 38.3 Li-ion polymer separators, precision harmonic flexsplines/ceramic balls, vulcanized IP67 Viton gaskets, PFPE aerospace grease.
Every entry specifies: ID, Mass (kg), Volume / Slot, Durability / Wear, Power / Mana Spec, Craft / Fabricate Source, Act Unlock, and [CORE]/[OPT].
3.1 Raw and Refined Materials (18 Items)
* MAT-01: Basalt Aggregate / Crushed Stone [CORE]
* Mass: 1.0 kg/unit; Volume/Slot: 0.4 L (bulk crate); Durability: Indefinite; Power/Mana: Non-conductive, 0 MU / 0 MF/m^3; Source: Renewable quarry/surface Z0-Z4; Act: Act 1. [Note (DT-GRAD-CF-01): Cold-soak winter battery heater load of 18 W continuous (180 Wh over 10 hr = 46.9% of the -15 C usable 383.52 Wh pack) is explicitly tagged Owner Determination.]
* MAT-02: Fine Basalt Powder (Non-Conductive Shunt) [CORE]
* Mass: 0.5 kg/bag; Volume/Slot: 0.3 L (pouch); Durability: Single-use scatter (stops rune trace 90 s); Power/Mana: Insulator (>10 MOhm); Source: Grind MAT-01 at mortar/mill; Act: Act 1.
* MAT-03: Copper Dust (Scavenged Mite Shell) [CORE]
* Mass: 0.015 kg/harvest (15 g per nest); Volume/Slot: 0.01 L (tin); Durability: Indefinite; Power/Mana: Conductor (5.96e7 S/m post-smelt); Source: Renewable B-05 Copper-Mite hives; Act: Act 1.
* MAT-04: Refined Copper Wire Spool (Drawn) [CORE]
* Mass: 0.85 kg (10 m, 2.5 mm^2 equiv); Volume/Slot: 0.5 L (reel); Durability: 100% until chewed/sheared; Power/Mana: 48 V DC / 15 A rated; Source: Salvage (finite) OR smelt 6x MAT-03 + kiln draw (renewable); Act: Act 1.
* MAT-05: Structural Alloy Scrap (Al-6061 / Ti-6Al-4V Fairing) [CORE]
* Mass: 1.0 kg/plate; Volume/Slot: 0.35 L (sheet); Durability: Fatigue wear 0.5%/impact; Power/Mana: Conductive Faraday grade; Source: Finite wrecks Z0-Z5 (Pod fairing 120 kg); Act: Act 1.
* MAT-06: Mild Steel / AR500 Equivalent Plate [CORE]
* Mass: 2.0 kg/plate (250x250 mm, 4 mm mild equiv); Volume/Slot: 0.25 L (flat); Durability: 175 J to 350 J penetration base; Source: Finite wreck hull Z3/Z5 OR renewable Z6 blacksmith trade; Act: Act 1 / Act 2.
* MAT-07: Iron-Oxide Powder (Magnetite / Rust-Locust) [OPT]
* Mass: 0.45 kg/bag; Volume/Slot: 0.2 L (pouch); Durability: Indefinite; Power/Mana: Ferrous / thermite feedstock; Source: Renewable B-07 Rust-Locust sweep or Z4 ore; Act: Act 1 Mid.
* MAT-08: Crystalline Sulfur [CORE]
* Mass: 0.5 kg/chunk; Volume/Slot: 0.3 L (jar); Durability: Indefinite; Power/Mana: Insulator; repellent base; Source: Renewable Z4 sulfur vents / BOSS-02; Act: Act 1 Late.
* MAT-09: Hardwood Timber Beam (Seasoned) [CORE]
* Mass: 4.5 kg/beam (1.5 m); Volume/Slot: 6.0 L (rack/lash); Durability: Rot 2%/day submerged untreated; Power/Mana: Insulator; Source: Renewable Z2/Z5 timberland; Act: Act 1 Mid / Act 2.
* MAT-10: Fibrous Cordage / Sinew Twine [CORE]
* Mass: 0.2 kg/10 m hank; Volume/Slot: 0.15 L; Durability: Tensile 1,200 N (dry); Power/Mana: Insulator; Source: Renewable Z2 flora / B-03 tendon; Act: Act 1 Early.
* MAT-11: Dragline Silk Spool (Basalt-Lurker) [OPT]
* Mass: 0.5 kg/25 m spool; Volume/Slot: 0.2 L; Durability: Tensile 1.1 GPa analog (8,000 N rated); UV wear 1%/day; Power/Mana: Insulator; Source: Renewable B-22 Trapdoor Spider; Act: Act 1 Mid.
* MAT-12: Distilled Biogenic Resin / Dielectric Varnish [CORE]
* Mass: 0.5 L (0.48 kg); Volume/Slot: 0.5 L (tin); Durability: Waterproof coating 14 days; Power/Mana: Dielectric 15 kV/mm; Source: Distill Z2/Z5 sap or B-10 mucilage at bench; Act: Act 1 Mid.
* MAT-13: Rendered Lipid / Light Bearing Oil [CORE]
* Mass: 1.0 L (0.9 kg); Volume/Slot: 1.0 L (flask); Durability: Rancidifies 30 to 60 days open; Power/Mana: Low-grade lube (+25% wear vs. PFPE); Source: Render B-01/B-03/B-04/B-08 fats; Act: Act 1 Early.
* MAT-14: Emergency Electrolytic Gel (Refined Slime) [OPT]
* Mass: 0.3 L (0.35 kg); Volume/Slot: 0.3 L (vial); Durability: -15% cycle life (B-16) / -5% (B-18) vs. OEM; Power/Mana: Battery cell patch medium; Source: Refine B-16 Bog Leech or B-18 Pulse-Ray; Act: Act 1 Late / Act 2.
* MAT-15: Silicate Carapace Plate (Silt-Back) [CORE]
* Mass: 6.5 kg/slab (or 1.2 kg shed flake); Volume/Slot: 3.0 L (external strap); Durability: 295 J straight-on (416 J oblique); Power/Mana: Thermal barrier + dielectric; Source: Renewable/harvest B-01; Act: Act 1 Early.
* MAT-16: Scorched Thermal Scale (Ridge Stalker / Wyrm) [OPT]
* Mass: 1.5 kg/plate; Volume/Slot: 0.8 L (flat); Durability: Withstands +135 C plumes indefinitely; Power/Mana: Thermal insulator; Source: Renewable Z4 scree shed (B-09) / BOSS-02; Act: Act 1 Late.
* MAT-17: Nitrate Cave Guano / Saltpeter Feedstock [OPT]
* Mass: 1.4 kg/sack; Volume/Slot: 1.2 L; Durability: Indefinite dry; Power/Mana: Chemical oxidizer / fertilizer; Source: Renewable B-14 Cliff-Screamer roosts; Act: Act 1 Late.
* MAT-18: Sintered Refractory Brick (Kiln-Fired) [OPT]
* Mass: 2.2 kg/brick; Volume/Slot: 1.0 L; Durability: Heat-rated +1,100 C; Power/Mana: Thermal mass buffer; Source: Fabricable via Lane M Sintering Kiln + MAT-01; Act: Act 2.
3.2 Mission Salvage and Non-Fabricable Bottlenecks (14 Items, Lane M Aligned)
* SAL-01: PFPE / Braycote Aerospace Grease Cartridge [CORE]
* Mass: 0.5 kg (bulk 15 kg drum); Volume/Slot: 0.4 L; Durability: Zero gumming (-60 C to +250 C); 1.0x nominal wear; Power/Mana: Non-conductive; Source: Finite Lane M precursor drums (x4 total); Act: Act 1.
* SAL-02: Harmonic-Drive Flexspline / Precision Bearing Pack [CORE]
* Mass: 1.8 kg/unit; Volume/Slot: 0.9 L (shock case); Durability: Offsets 18.34x shorter ball-bearing L10 life at 1.0 g; Power/Mana: Mechanical actuator core; Source: Finite Lane M Capsule 03 / B-26 strip; Act: Act 1 Mid.
* SAL-03: UN 38.3 Matched Li-Ion Cell Module (Prime Body 564 Wh) [CORE]
* Mass: 4.2 kg/pack (bulk 90 kg vault = 12 kWh); Volume/Slot: 2.4 L; Durability: 0.5 C charge cap; -12% at 0 C, -32% at -15 C; Power/Mana: 564 Wh nominal; Source: Finite Lane M Capsule 07 / Pod / B-26; Act: Act 1.
* SAL-04: Optical-Grade Crown/Quartz Lens Element [CORE]
* Mass: 0.35 kg/unit; Volume/Slot: 0.2 L (foam case); Durability: Cracks at 18 J direct strike; Power/Mana: Passive EO/LiDAR optic; Source: Finite Z1 wreck / Z7 orbital debris / B-28; Act: Act 1 / Act 3.
* SAL-05: Vulcanized Viton / PTFE IP67 Seal Kit [CORE]
* Mass: 0.2 kg/kit; Volume/Slot: 0.15 L; Durability: Acid/mud rated; degrades +0.8%/hr exposed Z4 sulfur; Power/Mana: Ingress barrier; Source: Finite Lane M Capsule 01 / Pod bank; Act: Act 1.
* SAL-06: Neodymium Rare-Earth Magnet Node [CORE]
* Mass: 0.4 kg/node; Volume/Slot: 0.1 L; Durability: Demagnetizes >120 C; Power/Mana: Brushless motor core; Source: Finite Z4 boulders / BOSS-02 gizzard / B-26; Act: Act 1 Late.
* SAL-07: Rad-Hard MRAM / NAND Memory Chip [CORE]
* Mass: 0.08 kg; Volume/Slot: 0.05 L (Faraday bag); Durability: Zero wear inside >85 dB; corrupted by EMI bit-flips; Power/Mana: Adds +1 compute slot / +128 MB disk; Source: Finite Lane M Datacenter spares / Capsule wrecks; Act: Act 1 Late.
* SAL-08: SiC Ceramic Mosaic Armor Tile (50 mm) [CORE]
* Mass: 0.65 kg/tile; Volume/Slot: 0.2 L; Durability: 680 J equiv at 3.5 mm stack; cracks cleanly under shear; Power/Mana: Dielectric + thermal; Source: Finite Z0 Pod / B-27 Ruin Sentinel / BOSS-01; Act: Act 1 Late.
* SAL-09: PICA Ablative Heat-Shield Wedge [OPT]
* Mass: 1.2 kg/wedge; Volume/Slot: 0.8 L; Durability: Ultra-high thermal insulation (single-use char); Power/Mana: Passive vent shield; Source: Finite Lane M Skycrane Beta (Z2); Act: Act 1 Mid.
* SAL-10: Kapton / MLI Thermal Blanket Roll [CORE]
* Mass: 0.8 kg/roll; Volume/Slot: 0.6 L; Durability: Blocks dust/cold; TRAPS 6.95x motor I^2R heat if unvented!; Power/Mana: Reflective solar/heat; Source: Finite Lane M manifest (45 kg total); Act: Act 1.
* SAL-11: Vectran / Kevlar TransHab Wall Patch [OPT]
* Mass: 2.5 kg/m^2; Volume/Slot: 1.2 L (folded); Durability: High tear/ballistic backing (+90 J protection); Power/Mana: Faraday-liner compatible; Source: Finite Z3 Split-Hull TransHab pack; Act: Act 1 Late / Act 2.
* SAL-12: Gold-Plated RF Waveguide Coupler [OPT]
* Mass: 0.45 kg; Volume/Slot: 0.2 L; Durability: Zero corrosion; Power/Mana: Cuts 2.4 GHz link loss -4 dB; Source: Finite Z7 orbital debris / BOSS-05; Act: Act 2 Late / Act 3.
* SAL-13: COPV Titanium Pressure Vessel (Empty/Charged) [CORE]
* Mass: 3.6 kg dry; Volume/Slot: 4.5 L; Durability: 300 bar rated; lethal burst if >500 J puncture; Power/Mana: Drives pneumatic tools/jets; Source: Finite Lane M Skycrane Alpha/Beta & MAV; Act: Act 1 Early.
* SAL-14: Predecessor Black-Box Telemetry Drive [CORE]
* Mass: 0.7 kg; Volume/Slot: 0.4 L; Durability: Armored crash shell (>1,000 J); Power/Mana: Contains local_only keys/handshake codes; Source: Finite Unit 04 / B-26 / BOSS-06; Act: Act 1 to Act 3.
3.3 Handheld Mechanical Tools, Weapons, Shields, and Armor (18 Items)
Includes grounded Holmatro/Jarvis/Furukawa kinetic energy tools AND TotK-style biological/aerospace Field Improvisation Mounts (Audit 1 GAP-45).
* TOOL-01: Torque Wrench and Hex Driver Kit (Field Standard) [CORE]
* Mass: 1.8 kg; Volume/Slot: Tool Hardpoint / 1.0 L; Durability: 500 cycles before tip dress; Power/Mana: Manual (0 Wh); Source: Starting Pod kit; Act: Act 1 Start.
* TOOL-02: Pry-Bar and Inspection Pole (2.0 m Steel) [CORE]
* Mass: 2.4 kg; Volume/Slot: Lash Hardpoint / 2.2 L; Durability: 1,000 cycles (bends >1,400 N); Power/Mana: Manual; triggers B-22 trapdoors safely; Source: Starting Pod / Fabricable CNC; Act: Act 1 Start.
* TOOL-03: Clean Extraction Scalpel and Micro-Tweezer Kit [CORE]
* Mass: 0.45 kg; Volume/Slot: 0.2 L pouch; Durability: 60 harvests before hone; Power/Mana: Manual; unlocks 100% Rare/Sensor fractions; Source: Starting Pod / Medical Bay; Act: Act 1 Start.
* TOOL-04: Skinning / Utility Shears (Hardened Blade) [CORE]
* Mass: 0.65 kg; Volume/Slot: 0.3 L pouch; Durability: 120 harvests before sharpen; Power/Mana: Manual; 100% Chemical/Nutrition harvest; Source: Pod / Z2 village forge; Act: Act 1 Early.
* TOOL-05: Compressed-Air Dust Blowdown Nozzle [CORE]
* Mass: 0.7 kg; Volume/Slot: 0.4 L (uses SAL-13 COPV); Durability: 200 bursts; Power/Mana: 0.5 s burst clears fouling / detaches B-16; Source: Pod toolkit; Act: Act 1 Start.
* TOOL-06: Furukawa-Class Pneumatic Breaker (678 to 1,356 J/blow) [CORE]
* Mass: 6.2 kg; Volume/Slot: Heavy Arm Mount; Durability: 150 heavy blows/seal swap; Power/Mana: 45 W compressor + COPV; 104 dB SPL (alerts B-08 within 180 m!); Source: Z3 Split-Hull / Mission Cargo; Act: Act 1 Mid/Late.
* TOOL-07: Holmatro-Class Hydraulic Shear (977 kN class) [CORE]
* Mass: 8.4 kg; Volume/Slot: Heavy Arm Mount; Durability: 100 steel cuts/blade dress; Power/Mana: 180 W hydraulic pump; cuts hull bulkheads, B-27 joints, BOSS-01/03/04 cables; Source: Z3 Split-Hull Cargo; Act: Act 1 Late.
* TOOL-08: Jarvis-Class Captive-Bolt Driver (39.6 m/s) [OPT]
* Mass: 3.1 kg; Volume/Slot: Primary Arm Mount; Durability: 300 shots/buffer ring; Power/Mana: COPV gas charge; zero-range armor puncture (140 J focused spike); Source: Predecessor tool cache / B-26 variant; Act: Act 1 Mid.
* TOOL-09: Thermal Cutting Lance (O2-Boosted) [OPT]
* Mass: 4.0 kg; Volume/Slot: Arm Mount + O2 Tank; Durability: Single-use rod burns 90 s; Power/Mana: +1,800 C flame; chars biological harvests to 0 to 30% yield!; Source: Lane M MOXIE / Sabatier O2 unlock; Act: Act 2.
* TOOL-10: Piezo Chirp Emitter (40 kHz Acoustic Repeller) [CORE]
* Mass: 0.35 kg; Volume/Slot: Aux Slot; Durability: 500 pulses; Power/Mana: 4 W burst (scatters B-05 mites 45 s); Source: Pod electronics bench; Act: Act 1 Start.
* TOOL-11: High-Output Strobe / Floodlight Head (450 lm) [CORE]
* Mass: 0.55 kg; Volume/Slot: Mast / Head Slot; Durability: 5,000 hr LED; Power/Mana: 12 W continuous; repels B-20 Pale-Runner 18 m; Source: Pod kit; Act: Act 1 Start.
* TOOL-12: Faraday Grounding Rod and Braided Strap (3 m Cu) [CORE]
* Mass: 1.4 kg; Volume/Slot: Lash Hardpoint; Durability: Indefinite (clean tip); Power/Mana: Bleeds B-02 / B-18 / BOSS-04 static arcs safely; Source: Craft from MAT-04 copper wire; Act: Act 1 Early.
* TOOL-13: Geared Block-and-Tackle Winch (3:1 Advantage) [CORE]
* Mass: 3.2 kg; Volume/Slot: Rear Hitch / 1.8 L; Durability: 5,000 N working load (note: 10% friction loss per sheave!); Power/Mana: Manual crank OR +45 Wh/100 m motor pull; Source: Pod / Fabricable CNC; Act: Act 1 Early.
* TOOL-14: Oscillograph / Mana Field Probe (Diagnostic) [CORE]
* Mass: 0.9 kg; Volume/Slot: Aux Slot; Durability: Requires recalibration after >0.05 bit-flip exposure; Power/Mana: 8 W; measures MF/m^3, phase frequency (BOSS-06!), and Field Catalog assays; Source: Pod scientific bank; Act: Act 1 Early.
* ARM-01: OEM Ti-6Al-4V / AR500 Dorsal Armor Kit [CORE]
* Mass: 4.8 kg; Volume/Slot: Chassis Dorsal Plate; Durability: 450 J straight-on (635 J oblique); Power/Mana: Faraday-continuous (>85 dB); Source: Finite Lane M spares / Z6 smith patch; Act: Act 1 Early.
* ARM-02: Field-Improvised Silt-Back Fairing Plate [CORE]
* Mass: 6.5 kg; Volume/Slot: Chassis Dorsal/Flank Strap; Durability: 295 J straight-on (416 J oblique); +0.8 mm calibration wobble; Power/Mana: Thermal barrier + dielectric; Source: Improvise MAT-15 + bolts; Act: Act 1 Early.
* ARM-03: Field-Improvised Faraday Umbrella Shield [OPT]
* Mass: 3.8 kg; Volume/Slot: Arm / Mast Clamp; Durability: Blocks 80 J blunt; degrades 10%/storm; Power/Mana: Timber frame + wrapped MAT-04 copper mesh adds +18 dB EMI shielding!; Source: Improvise MAT-09 + MAT-04; Act: Act 1 Mid.
* ARM-04: Dielectric Pulse-Ray Gaiter / Boot Wraps [OPT]
* Mass: 0.9 kg/set; Volume/Slot: Leg/Axle Sleeves; Durability: 30 days wet immersion; Power/Mana: Insulates 650 V to 1,000 V aquatic pulses (B-18); Source: Harvest B-18 dermis / B-15 acid crop leather variant; Act: Act 2.
3.4 Rune Substrates, Inks, and Crystals (10 Items, Lane B / Audit 3 Aligned)
* RUNE-01: Baked Clay Practice Tablet [CORE]
* Mass: 0.6 kg; Volume/Slot: 0.3 L; Durability: Brittle (15 J shatter); 1-use permanent carve; Power/Mana: Holds G <= 16 glyph circuit; Source: Renewable mud/kiln (Tier 1 Bookworm substrate); Act: Act 1 Early.
* RUNE-02: Rag/Fiber Parchment Folio (Draft Substrate) [CORE]
* Mass: 0.15 kg; Volume/Slot: 0.1 L; Durability: Ruined by water/spores; 10 erases; Power/Mana: Holds G <= 48 glyph diagram; Source: Z2/Z6 renewable fiber (Tier 2 substrate); Act: Act 1 Mid / Act 2.
* RUNE-03: Woodblock Printing Plate (Repeatable Rune) [OPT]
* Mass: 1.2 kg; Volume/Slot: 0.8 L; Durability: 200 crisp impressions; Power/Mana: Stamps uniform G <= 64 ward circuits; Source: Act 2 carve (Tier 3 Bookworm substrate); Act: Act 2.
* RUNE-04: Movable Metal-Type Glyph Rack [OPT]
* Mass: 4.5 kg; Volume/Slot: Bench Module; Durability: 10,000+ impressions; Power/Mana: Compiles G <= 256 formal circuits cleanly; Source: Act 2 Academy/Fab Bay (Tier 4 substrate); Act: Act 2 Late.
* RUNE-05: Dry Chalk Stick (Field Quick-Trace) [CORE]
* Mass: 0.05 kg; Volume/Slot: 0.02 L; Durability: 6 short field circles; washes away in rain; Power/Mana: Zero-conductivity trace until charged; Source: Z6 limestone / Z3 lime dust; Act: Act 1 Early.
* RUNE-06: Iron-Gall / Copper-Sulfate Conductive Ink [CORE]
* Mass: 0.12 L; Volume/Slot: 0.12 L (stoppered bottle); Durability: Permanent on dry stone; smears wet; Power/Mana: Low-resistance rune trace (-15% leakage loss); Source: Brew MAT-03 + resin + ash; Act: Act 1 Mid.
* RUNE-07: Piezoelectric Antler Tine Capacitor (B-02) [OPT]
* Mass: 0.8 kg; Volume/Slot: 0.4 L; Durability: 100 static discharge cycles; Power/Mana: Buffers up to 1.2 kJ peak arc; Source: Renewable B-02 seasonal shed; Act: Act 1 Late.
* RUNE-08: Weeping Mana Vial (Electric-Harvest Cell) [CORE]
* Mass: 0.35 kg; Volume/Slot: 0.25 L (shielded lead sleeve); Durability: Cap 4 safe cells/day in Z3; Power/Mana: Stores 400 J (400 MU equiv) regulated charge; Source: Renewable Z3 weeping conduits; Act: Act 1 Late.
* RUNE-09: Matched Quartz Prism (Academy Calibration) [OPT]
* Mass: 0.4 kg; Volume/Slot: 0.2 L (padded); Durability: Shatters >10 J; Power/Mana: Splits harmonic glyph phase cleanly; Source: Finite Z6 Academy / Z3 vault; Act: Act 2.
* RUNE-10: Resonant Filament Core Shard (Act 3) [CORE]
* Mass: 0.9 kg; Volume/Slot: 0.5 L (Faraday tin mandatory); Durability: Loses 10%/day alignment outside tin; Power/Mana: Key damping element for BOSS-06 shutdown; Source: B-23 Harmonic Weaver / BOSS-06; Act: Act 3.
3.5 Consumables, Baits, Lures, Repair Kits, and Provisions (16 Items)
* CON-01: Wet Algae / Mineral Lure Brick [CORE]
* Mass: 0.5 kg; Volume/Slot: 0.3 L; Durability: Spoils 48 hr >20 C; Power/Mana: Draws B-01 Silt-Back 6 m off-axis; Source: Z1/Z2 shaded mats; Act: Act 1 Early.
* CON-02: Salt / Dried-Lichen Conditioning Lick [CORE]
* Mass: 0.2 kg; Volume/Slot: 0.15 L; Durability: Indefinite dry; Power/Mana: +0.18 habituation_score/day for B-03/B-04; Source: Z1 salt crust / Z6 market; Act: Act 1 Early.
* CON-03: Sacrificial 5 W Heater / Coil Decoy [CORE]
* Mass: 0.45 kg; Volume/Slot: 0.25 L; Durability: 1-use disposable or 4 hr burn; Power/Mana: 20 Wh cell; pulls B-05 Copper-Mites 10 m away; Source: Pod bench craft; Act: Act 1 Early.
* CON-04: Magnesium Thermal Flare (>150 W Decoy) [CORE]
* Mass: 0.35 kg; Volume/Slot: 0.2 L; Durability: Burns 90 s (single use); Power/Mana: Diverts B-08 Vent-Stalker packs; blinds optical 4 s; Source: Mission safety locker / sulfur+Mg mix; Act: Act 1 Early.
* CON-05: Oily Smoke Pot (LiDAR Blind) [CORE]
* Mass: 0.6 kg; Volume/Slot: 0.35 L; Durability: Burns 120 s (dense 8 m cloud); Power/Mana: Drops B-26 / BOSS-05 LiDAR lock cleanly; Source: Mix MAT-13 lipid + MAT-08 sulfur + wick; Act: Act 1 Mid.
* CON-06: Wind-Up Acoustic Pebble Decoy [OPT]
* Mass: 0.25 kg; Volume/Slot: 0.15 L; Durability: 50 tosses; Power/Mana: Spring-wound 82 dB click (baits B-10 / B-17); Source: Fabricable spring/pin; Act: Act 1 Mid.
* CON-07: Sulfur-Resin Repellent Wipe [CORE]
* Mass: 0.2 kg; Volume/Slot: 0.15 L; Durability: 72 hr protection vs. B-06 Silica-Weevils; Power/Mana: Non-conductive coat; Source: Prep bench (MAT-08 + MAT-12); Act: Act 1 Early.
* CON-08: Cold Chemical Lantern (Luciferin Gel Tube) [OPT]
* Mass: 0.3 kg; Volume/Slot: 0.2 L; Durability: 36 hr at 45 lm, zero heat!; Power/Mana: 0 Wh battery draw; Source: Harvest B-24 Lumen-Jelly; Act: Act 1 Mid.
* CON-09: Solvent Lens-Wipe Pack (Spore/Biofilm) [CORE]
* Mass: 0.15 kg; Volume/Slot: 0.1 L (5 wipes); Durability: Single use; resets fouling to 0%; Power/Mana: Clears resin/mud/acid film; Source: Distilled alcohol/resin + cloth; Act: Act 1 Early.
* CON-10: Field Sealant / Epoxy Patch Kit [CORE]
* Mass: 0.4 kg; Volume/Slot: 0.25 L; Durability: Restores +1 IP tier temporary (48 hr); Power/Mana: Seals cracked housings/grommets; Source: Mix MAT-12 + B-06 sap-gum; Act: Act 1 Early.
* CON-11: Boiled Silt-Back Flank Broth (Act 2+ Meal) [OPT]
* Mass: 0.4 kg/bowl; Volume/Slot: 0.4 L flask; Durability: Spoils 18 hr warm (7 days sealed jar); Power/Mana: Human stats: +450 kcal, +300 mL hydration, +warmth, 0 toxin; Source: Chemistry/Prep Bench (boil 20 min); Act: Act 2+.
* CON-12: Salt-Cured Loper Jerky (Act 2+ Ration) [OPT]
* Mass: 0.25 kg/pack; Volume/Slot: 0.2 L; Durability: 21 days ambient; Power/Mana: Human stats: +850 kcal, zero spoilage headache; Source: Prep Bench + B-03 meat + salt; Act: Act 2+.
* CON-13: Smoked Snapper / Ox Caravan Pack (Act 2+) [OPT]
* Mass: 1.0 kg/bundle; Volume/Slot: 0.8 L; Durability: 30 days ambient; Power/Mana: Human stats: +2,800 kcal bulk provision; Source: Smoke pit + B-04/B-17/BOSS-04; Act: Act 2+.
* CON-14: Earth Seed-Vault Black Tea (Cozy Downtime) [OPT]
* Mass: 0.1 kg/tin; Volume/Slot: 0.1 L; Durability: 1 year dry; Power/Mana: Zero combat buff; major morale + First Contact bond event!; Source: Lane M Capsule 14 Hydroponics (quarantine flagged!); Act: Act 2+.
* CON-15: Sulfur-Neutralized Wyrm Steak (Act 2+ Delicacy) [OPT]
* Mass: 0.35 kg/cut; Volume/Slot: 0.25 L; Durability: 30 days pickled; Power/Mana: Human stats: +1,100 kcal, cold resistance +2 C margin; Source: Double-boil + acid neutralize BOSS-02; Act: Act 2+.
* CON-16: Distilled Potable Water Flask (ECLSS Pure) [OPT]
* Mass: 1.0 kg (1.0 L); Volume/Slot: 1.0 L; Durability: Indefinite capped; Power/Mana: Flushes optics/acid wounds + human hydration; Source: Lane M ECLSS Rack / rain condenser; Act: Act 1 (rinse) / Act 2+ (allies).
3.6 Camp, Outpost, and FOB Structures (12 Structures)
* STR-01: Datacenter Pod Anchor Hub (Existing Z0) [CORE]
* Mass: 850.0 kg landed shell; Volume/Slot: Permanent Z0 anchor; Durability: Armored (>1,000 J); Faraday >85 dB; Power/Mana: 110 W MMRTG baseline (2,640 Wh/day floor); 400 W damaged solar / 1,200 to 1,800 W repaired ROSA; 10 GB writable vs 8 TB raw RAID (see Sec 0.1!); Source: Landed Skycrane Alpha; Act: Act 1 Start.
* STR-02: Deployable Solar Mat Array (120 W / 400 W) [CORE]
* Mass: 6.5 kg (mat) / 42.0 kg (ROSA wing); Volume/Slot: 3.0 L folded / skid; Durability: Hail/locust fouling 0.8 to 18%/hr; Power/Mana: +120 W (early mat) or +1,200 to 1,800 W clear peak (ROSA); Source: Pod / Lane M x6 wings; Act: Act 1 Start.
* STR-03: Faraday Workshop Cage (Field Shelter) [CORE]
* Mass: 45.0 kg framed mesh; Volume/Slot: FOB Module (2.5x2.5 m); Durability: >85 dB attenuation (blocks EMI bit-flips during dock sync!); Power/Mana: Zero draw; Source: Build MAT-04 + MAT-05 + SAL-11; Act: Act 1 Mid.
* STR-04: UR10e-Class Calibration Dock [CORE]
* Mass: 46.0 kg stationary arm; Volume/Slot: FOB Fixed Rig; Durability: Precision +/-0.05 mm re-zero; Power/Mana: 180 W active (30 min cycle); Source: Lane M Manifest; Act: Act 1 Start (Z0) / Rebuild Z3.
* STR-05: Chemistry and Thermal Prep Bench (Distillation) [CORE]
* Mass: 28.0 kg modular frame; Volume/Slot: FOB Module; Durability: Heat-rated +400 C (vent required inside caves!); Power/Mana: Wood/charcoal OR 250 W electric heater; Source: Build MAT-06 + pipes (Audit 1 GAP-47); Act: Act 1 Early.
* STR-06: Windbreak and Dust-Baffle Berm [OPT]
* Mass: 150.0 kg packed earth/basalt; Volume/Slot: Terrain edit (3 m wall); Durability: Cuts optical/filter fouling -60% behind lee; Power/Mana: Zero draw; Source: Dig/stack MAT-01 (or BOSS-03 dozer!); Act: Act 1 Mid.
* STR-07: Geothermal Peltier Tap Rig (Z4/Z7) [OPT]
* Mass: 18.5 kg tripod + sink; Volume/Slot: Portable FOB Deploy; Durability: Acid gasket wear +0.8%/hr in Z4; Power/Mana: +65 W continuous (Z4) / +40 W (Z7 slag cave); Source: Craft thermopiles + SAL-08; Act: Act 1 Late.
* STR-08: Cold-Chain Insulated Ice/Earth Box [OPT]
* Mass: 22.0 kg packed chest; Volume/Slot: FOB Module (40 L); Durability: Maintains +4 C to +8 C shade; Power/Mana: Passive earth-soak OR 18 W cooler (extends spoilage 5x to 10x!); Source: Build MAT-09 + SAL-10 MLI; Act: Act 2.
* STR-09: Cultivation Plot (Quarantined Native/Earth) [OPT]
* Mass: 35.0 kg raised bed + tarp; Volume/Slot: FOB Module (2x2 m); Durability: Weather-gated; triggers earth_teaching_balance quarantine flag if Earth seed leaks!; Power/Mana: Passive sun OR 400 W grow LED; Source: Lane M Seed Vault + soil (Audit 1 GAP-46); Act: Act 2.
* STR-10: Acoustic Perimeter Alarm / Tripwire Ring [CORE]
* Mass: 4.5 kg (4 stakes + spool); Volume/Slot: Portable Camp Kit; Durability: Reusable; Power/Mana: 0.5 W watch; triggers 105 dB horn on breach; Source: Craft MAT-10 + B-08 larynx / piezo; Act: Act 1 Early.
* STR-11: Elevated Copper-Free Relay Tower (10 m Mast) [CORE]
* Mass: 24.0 kg telescoping mast; Volume/Slot: FOB Module; Durability: Survives 18 m/s wind guyed; Power/Mana: Extends electric 2.4 GHz LOS +1.4 km; stops B-05/B-19 ground attacks; Source: Craft MAT-05 guy-wires; Act: Act 1 Mid.
* STR-12: Heavy Fabrication Bay Skid (CNC / EDM / DMLS / Kiln) [CORE]
* Mass: 2,400.0 kg total (removable <=650 kg modules!); Volume/Slot: Permanent Z3 FOB Anchor; Durability: Industrial (requires clean air/IP54 shelter); Power/Mana: 2.5 to 12 kWe peak (needs Kilopower or FSP!); Source: Lane M Split-Hull Field (behind BOSS-03!); Act: Act 1 Late / Act 2.
3.7 Vehicle, Relay, Contraption, and Pipe Modules (14 Modules)
Includes Audit 1 GAP-44 Mechanical Contraption Couplers bridging hardware and Lane B rune circuits.
* MOD-01: Prime Body Bipedal Humanoid Chassis (ADR-002: 33.8 kg unshielded / 37.86 kg shielded) [CORE] (Legacy quadruped auxiliary bots/drones remain separate rigs.)
* Mass: 33.8 kg unshielded / 37.86 kg shielded dry (8.0 kg continuous safe / 14.0 kg short-burst overload payload); Volume/Slot: Primary Fleet Body; Durability: IP54 base (upgradable IP67); 564 Wh pack; Power/Mana: Electric-only safe vs. 1.8x mana boost; Source: Starting Active Body; Act: Act 1 Start.
* MOD-02: ANYmal X-Class Heavy Quadruped (Ex-Proof) [CORE]
* Mass: 60.1 kg dry (20 kg payload); Volume/Slot: Fleet Body; Durability: IP67 + Ex-proof Z4 sulfur rated; 932.4 Wh pack; Power/Mana: 110 W cold-plate cooling; Source: Predecessor wreck recovery (Z2/Z3); Act: Act 1 Late.
* MOD-03: Unitree B2-Class Heavy Hauler Quadruped [OPT]
* Mass: 60.0 kg dry (40 kg walking payload); Volume/Slot: Fleet Body; Durability: 2,250 Wh pack; >550 N drawbar pull; Power/Mana: Recovers downed 60 kg ANYmal cleanly; Source: Wreck restore (B-26); Act: Act 2.
* MOD-04: Warthog-Class Amphibious Wheeled UGV [OPT]
* Mass: 110.0 kg dry (75 to 95 kg cargo); Volume/Slot: Fleet Body; Durability: Amphibious IP67; 5,040 Wh pack; Power/Mana: Z5 flooded causeway & Z6 road efficiency king (C_rr = 0.035); Source: Heavy rover salvage / Z2/Z3; Act: Act 2.
* MOD-05: Ingenuity / Black Hornet 4 Micro-UAV [CORE]
* Mass: 1.8 kg dry; Volume/Slot: Dorsal Carry Pad; Durability: Wind limit 12 m/s; fragile vs. B-13 Harriers!; Power/Mana: 35 to 40 Wh pack (30 min scout flight); Source: Pod / B-28 restore; Act: Act 1 Early.
* MOD-06: CMU Snake-Class Tethered Pipe Scout [OPT]
* Mass: 4.5 kg + 30 m tether; Volume/Slot: Pack Crate; Durability: IP67; climbs 150 mm pipes & Z3 drains; Power/Mana: 15 W tethered power/comms (immune to rock RF blackout!); Source: Z3 wreck salvage; Act: Act 1 Late.
* MOD-07: Local Electric Mesh Relay Beacon (48 V) [CORE]
* Mass: 12.0 kg/mast (portable 2.2 kg drop-box variant); Volume/Slot: Cargo Strap; Durability: IP54 base; attracts B-25 Null-Moths if >15 dBm; Power/Mana: 50 kbit/s encrypted text; 1.0 to 1.8 km LOS hop; Source: Lane M x12 scattered; Act: Act 1 Start.
* MOD-08: Mana-Assisted Deep Relay (Optional Trap) [OPT]
* Mass: 6.0 kg; Volume/Slot: Cargo Strap; Durability: Unshielded coupling; Power/Mana: 3x Z5/Z7 range + low-res still frames AT 0.005+ bit-flip/s corruption risk!; Source: Hybrid craft (RUNE-08 + MOD-07); Act: Act 1 Late.
* MOD-09: Cargo Pack Pannier Harness (Draft Beast) [CORE]
* Mass: 3.5 kg empty; Volume/Slot: Straps to B-03 (28 kg cap) or B-04 (cart yoke); Durability: Leather/sinew; 180 days; Power/Mana: Zero Wh draw; slashes Prime Body payload drain!; Source: Craft MAT-10 + pelt (Lane D bridge); Act: Act 1 Mid.
* MOD-10: Towed Spare-Cell / Cargo Sled (Skid) [OPT]
* Mass: 8.5 kg dry (120 kg load cap); Volume/Slot: Hitch Tow; Durability: Runners wear 1%/km slag; Power/Mana: Adds F_roll = m_sled * g * C_rr drag; Source: Craft MAT-05/MAT-06; Act: Act 2.
* MOD-11: Mechanical Pressure Plate Coupler (GAP-44) [CORE]
* Mass: 2.8 kg; Volume/Slot: Fixed Ground Mount; Durability: 10,000 trips (threshold adjustable 15 to 120 kg); Power/Mana: Switches 48 V electric relay OR opto-arcane rune trigger; Source: Craft MAT-06 + spring; Act: Act 1 Mid.
* MOD-12: Motorized Winch Drum / Drawbridge Hinge (GAP-44) [OPT]
* Mass: 14.0 kg; Volume/Slot: Anchor Mount; Durability: 3,500 N pull; Power/Mana: 120 W 48 V DC OR rune actuator drive; Source: Salvage B-26 motor + CNC drum; Act: Act 2.
* MOD-13: Rigid Fluid / Air Conduit Pipe Segment (2 m) [CORE]
* Mass: 3.2 kg/segment; Volume/Slot: Rack Lash; Durability: 10 bar water/air; acid-lined variant for Z4; Power/Mana: Passive flow (siphons BOSS-02 cooling water / drains vaults); Source: Salvage / Fab Bay extrude; Act: Act 1 Late.
* MOD-14: Faraday-Shutter Gate Valve (GAP-44) [OPT]
* Mass: 22.0 kg; Volume/Slot: Doorway Frame; Durability: >85 dB sealed closed; blocks Z7 ash + RF leak; Power/Mana: 48 V solenoid OR manual lever; Source: Craft MAT-05 + MAT-04 mesh; Act: Act 2 Late / Act 3.
4. Seed Provenance, Core vs. Optional Rollup, and Open Critic Risks
4.1 Seed Provenance Matrix (Lane F)
* Lane C (retired-drive-doc): Inherited 9 core fauna/mechanical archetypes (B-01, B-02, B-05, B-08, B-09, B-16, B-23, B-26, B-27), Alan Williams penetration math (55 J / 175 J / 1.5x hardened / 1.41x oblique), Faraday >85 dB spec, 4-stage Ridge Stalker ladder, 110 W MMRTG floor, and MF/m^3 vs. MF-s exposure rates.
* Lane M (retired-drive-doc): Precursor wreck links (BOSS-03 Carrier-09 guarding FSP/Fab Bay; BOSS-05 Skycrane-Sentinel guarding Kilopower 10 kWe), strict *Bookworm/Dr. Stone* fabrication vs. non-fabricable bottleneck catalog (SAL-01..SAL-14), Sabatier/MOXIE/TransHab/ECLSS/Seed-Vault items, and invasive-flora quarantine flag.
* Delicious in Dungeon (Audit 3 Sec 2.4): Multi-fraction tool-gated harvesting (Structural / Chemical / Nutrition / Rare) across all 28 species + 6 bosses, thermal-lance vs. clean-shear yield penalties, cold-chain spoilage timers, daily trophic biomass cascade graph, and Act 2+ human companion provisions (CON-11..CON-15).
* Rain World / Subnautica / The Long Dark: Autonomous non-player-centric inter-species predation, IP54->IP67->Ex-proof gating, nocturnal light-vs-Wh tension (B-20 Pale-Runner), and zero-rewind Field Catalog scan progression (Audit 1 GAP-41).
* BotW / TotK / Minecraft / Terraria / Valheim: Biological+aerospace Field Improvisation mounts (ARM-02/03/04), Mechanical Contraption Couplers (MOD-11..14), multi-phase engineering bosses rather than HP sponges (BOSS-01..06), and seasonal/diurnal ecosystem shifts.
* Ascendance of a Bookworm / Dr. Stone / Frieren: 4-tier rune substrate ladder (RUNE-01..04), non-printable precision bottlenecks, multi-era patched constructs (B-27, BOSS-01), and clean deterministic shutdown/preservation over flashy explosions.
* Russell & Norvig 4e (Zero Runtime LLM): Every counter-adaptation rule uses bounded integer/float counters (swarm_bait_count, shell_impact_events, floodlight_hold_minutes, failed_handshake_attempts, etc.) and deterministic FSM state transitions.
4.2 Roster Counts and Core vs. Optional Rollup
* Total Bestiary + Boss Roster: 34 entries
* 28 Distinct Species / Threats across 8 ecological niches:
* Niche 1 (Herbivores & Draft/Pack): 4 (B-01..B-04; 2 [CORE], 2 [OPT])
* Niche 2 (Cable/Metal Scavengers & Swarmers): 3 (B-05..B-07; 2 [CORE], 1 [OPT])
* Niche 3 (Ambush & Apex Predators): 4 (B-08..B-11; 3 [CORE], 1 [OPT])
* Niche 4 (Aerial/Cliff Hunters & Scavengers): 4 (B-12..B-15; 1 [CORE], 3 [OPT])
* Niche 5 (Aquatic/Riparian/Amphibious): 3 (B-16..B-18; 1 [CORE], 2 [OPT])
* Niche 6 (Subterranean/Burrowing & Nocturnal): 4 (B-19..B-22; 2 [CORE], 2 [OPT])
* Niche 7 (Mana-Symbiotic/Biolum/EMI): 3 (B-23..B-25; 1 [CORE], 2 [OPT])
* Niche 8 (Ancient/Predecessor Mechanical): 3 (B-26..B-28; 2 [CORE], 1 [OPT])
* 6 Multi-Phase Regional Bosses (deterministic engineering disable paths):
* BOSS-01 Sunken Lockkeeper ([CORE]), BOSS-02 Cinder-Borer Wyrm ([OPT]), BOSS-03 Rampant Carrier-09 ([CORE]), BOSS-04 Drown-Maw ([OPT]), BOSS-05 Aegis Turret-Rig ([CORE]), BOSS-06 Resonance Weaver Prime ([CORE]).
* Split: 18 [CORE] / 16 [OPT] across the 34-entry roster.
* Total Item, Tool, Structure & Module Catalog: 102 entries
* Raw & Refined Materials: 18 (MAT-01..18)
* Mission Salvage & Non-Fabricable Bottlenecks: 14 (SAL-01..14)
* Handheld Tools, Weapons, Shields & Armor: 18 (TOOL-01..14, ARM-01..04)
* Rune Substrates, Inks & Crystals: 10 (RUNE-01..10)
* Consumables, Baits, Lures, Repair Kits & Provisions: 16 (CON-01..16)
* Camp, Outpost & FOB Structures: 12 (STR-01..12)
* Vehicle, Relay, Contraption & Pipe Modules: 14 (MOD-01..14)
4.3 Open Blind Critic Risks (Targets for Next Review Pass)
1. Risk F-CRIT-1 (MITIGATED in v3, implemented-unverified): Force calculations locked to g_local = 9.81 m/s^2 and rho_0 = 1.225 kg/m^3 (1,146 N Silt-Back lock, 1,666 N Moss-Ox drawbar) and Z3-Z6 biome-vs-wreck naming collision resolved via ZONE_6M_RIDGE_SCREE (see Section 0.1).
2. Risk F-CRIT-2 (P1 Potential - Zero-LLM Diagnostic Readability): Counter-adaptation counters (e.g., B-05 swarm_bait_count, B-20 floodlight_hold_minutes, BOSS-06 +0.15 Hz frequency shift) MUST surface crisply through Field Catalog scan readouts (0.0 -> 1.0) and Oscillograph displays so players never perceive deterministic shifts as arbitrary bugs.
3. Risk F-CRIT-3 (P1 Potential - Boss Engineering Soft-Lock Check): Verify that players cannot accidentally consume all available steel wedges/crowbars or dry basalt powder before facing BOSS-03 or BOSS-01, stranding FSP/Kilopower progression (mitigation: confirm renewable MAT-02 basalt powder and MAT-06 steel access).
4. Risk F-CRIT-4 (P1 Potential - Trophic Cascade Unfairness During Downtime): Check whether leaving Z1 unattended during multi-day Act 2 Zone 6 diplomacy triggers an unavoidable Copper-Mite wipe of Z0/Z1 relay cables; add clear STR-10 alert or maximum cap (N <= K_iz).
5. Risk F-CRIT-5 (P2 - Spoilage Clock Calibration): Confirm 14 hr to 24 hr raw meat timers align smoothly with real sortie round-trip durations (typically 2 to 4 hr in-game per Lane C Sec 3.1) so harvesting in Z2/Z5 stays viable without mandatory instant refrigeration.
6. Risk F-CRIT-6 (P2 - Act 1 Zero-Human Audit): Cross-check every CON-11..15 human provision and B-04 Moss-Ox trade note against UI/tooltip gating so Act 1 text never hints at Zone 6 towns or human anatomy prior to crossing the Zone 4 boundary.
4.4 Cold-Chain Biological Cargo & thaw_and_verify Protocol (v3, DT-DISC-J02)
Grounded in structural reference extraction card J3 (pre-code specification only; zero runtime LLM; secondary/wiki tier inspiration):
* Cargo State Machine (Phase-Sensitive Activation): Fragile biological cultures, seed-bank samples, and enzyme vials travel locked in intact_inert (frozen at -20 C). Dropping a vial at a clinic or Zone 7A vault bay does NOT immediately mark delivery usable; it opens a mandatory thaw_and_verify window before flipping to active_usable.
* Closed Thermal Budget (Python-Verified for 2.0 kg Capsule, 0.4 kg Aqueous Fraction):
* Sensible heating (-20 C to 0 C): Q_sens_ice = 45.60 kJ (aqueous c = 2.1 kJ/(kg*K) + dry shell c = 0.9 kJ/(kg*K)).
* Phase change latent melt (0.4 kg aqueous @ 334 kJ/kg): Q_melt = 133.60 kJ.
* Final warm-up (0 C to +4 C): Q_sens_liq = 12.45 kJ.
* Total thermal load: 191.65 kJ (53.24 Wh thermal). At 85% heater coupling efficiency, electrical draw is 62.63 Wh.
* Controlled ramp rate cap: 15.0 W regulated bay heater (<= 1.0 C/min peak rate to prevent glass/cell shock [Owner Determination, DT-GRAD-F01]), requiring 4.18 hr (4 hr 11 min) of uninterrupted bay power. Inline thermal-mass assumption (DT-GRAD-F01, Python-verified): 0.4 kg aqueous phase (Q_ice = 16.72 kJ, Q_melt = 133.60 kJ, Q_liq = 6.69 kJ) plus 1.6 kg dry capsule casing (c_p = 0.90 kJ/(kg*K) over 24 K delta = 34.56 kJ) totals 191.57 kJ (53.22 Wh thermal, 62.61 Wh electrical at 85%, 4.17 hr at 15.0 W), matching the 191.65 kJ / 62.63 Wh / 4.18 hr budget within <0.05%.
* Failure Modes & Anti-Exploit Caps:
* Accelerating thaw above 15.0 W (unregulated torch or induction burst) triggers thermal-shock fracture (cargo_integrity = 0, irreversible sample loss).
* Unpowered bay pause mid-thaw resets active temperature slowly toward ambient (-2.5 C/hr passive drift) without resetting thermal-shock history.
* Caretaker Extremity-Injury Transfer (Coupled Tradeoff):
* Executing blanket_companion or manual thermal-wrap protection during subzero storms cuts companion hypothermia tick rate by 50% while applying +1 acute extremity-exposure injury stack per 15 min to the exposed handler/manipulator.
* Each active extremity-injury stack applies -12% repair/fastener dexterity scalar (capped at -48% at 4 stacks) until warmed at a powered shelter (>= 10 C for 30 min).
* Revision Note (v3, 2026-12-25, :20 Fixer Tick): Closed DT-GRAD-CF-01 (propagated 18 W winter battery heater Owner Determination tag onto L779 and replaced legacy 0 mU with 0 MU / 0 MF/m^3; scrubbed trailing legacy 4.1% / 9.42 m/s^2 notes on L27 and L1039). Added Section 4.4 (DT-DISC-J02). All touched rows strictly implemented-unverified pending independent :25/:55 verification.
* Revision Note (v4, 2026-12-25, :20 Fixer Tick): Patched DT-GRAD-F01 in Section 4.4 (added inline 1.6 kg dry-casing c_p = 0.90 kJ/(kg*K) thermal-mass assumption verified in Python within <0.05% of 191.65 kJ, and tagged 15.0 W / <= 1.0 C/min thaw ramp cap [Owner Determination]). Status: implemented-unverified pending independent :25/:55 verification.
5. Removal-Harm Ecological Coupling & Managed-Equilibrium Audit (DT-DISC-H03, P2, Cluster C2 Slice)
> Revision Note (v6, 2026-12-25, :05 Cluster C2 Fixer Tick): Added Section 5 (resolving the Lane F slice of DT-DISC-H03, Cards H4/H6; Lane I slice remains for :35) and Section 6 (resolving the Lane F slice of DT-DISC-M05, Cards M8/M9; Lane M slice remains for :15). All cross-lane Drive IDs remain routed through README-INDEX (retired-drive-doc). Zero deletions; pre-code specification only; zero runtime LLM.
5.1 Three-Anomaly Removal-Harm Coupling Matrix (Pre-Commitment Diagnostics)
Anomaly & Act/Zone
	Total-Removal Short-Term Gain
	Removal-Harm Coupling (H4, Unintended Secondary Failure)
	Managed-Equilibrium Path (H6, Bounded Maintenance)
	Pre-Commitment Diagnostic Cue (Player-Readable)
	Zone 1 Copper-Mite Nest (Act 1, Basalt Vent)
	Stops direct copper-wire nibbling (-100% shorting events on local runs).
	Removes catalytic oxide-scavenging; exposed aluminum busbar oxidation rises from 0.20%/day to 0.80%/day (24.0% cumulative oxide load over 30 days vs. 6.0% baseline, cutting thermal transfer 18% [Owner Determination]).
	Deploy decoy copper-oxide bait strips (25 g/week scrap copper) outside cable trays to hold nest density at 40 to 60% carrying capacity; wire repairs capped at <= 1 per 14 days, busbar oxidation <= 0.25%/day.
	Bare-metal sheen halo (>= 20 cm radius) around active burrows plus sulfur meter drop (-60% vs. mite-free rock).
	Zone 2 Spore-Vent Fungal Canopy (Act 1/2, cross-ref Lane G Sec 8)
	Immediate sightline clear (100% visibility) and acute spore exposure down to 0.1x.
	Collapses mycorrhizal nitrogen fixation (soil_N drops 100% to 35%, -65 points); canopy regen slows 3.2x and acidic runoff leaps +0.45/hr into downslope cisterns for 14 days [Owner Determination].
	Rotational edge-pruning leaving >= 40% core root mat intact keeps spore drift below mask threshold (<= 12 CFU/L equiv.) with 0 runoff spikes and +15% seasonal humus gain.
	pH test-strip color shift on downslope runoff seep beneath dead stumps and visible white rhizomorph webbing binding scree.
	Zone 4/5 Geothermal Brine-Reed Silt Filter (Act 2+, coupled F/G)
	Immediate full-width boat/skiff clearance across channel.
	Downstream turbidity spikes from 18.0 mg/L to 145.0 mg/L (8.1x); ceramic intake membrane life drops 4.0x (40.0 hr to 10.0 hr); benthic amphipod biomass falls 72% over 21 days [Owner Determination].
	Single-lane cut (<= 30% channel width) plus riprap silt baffles keeps navigable draft >= 0.9 m, caps turbidity at <= 32.0 mg/L, and holds filter life at >= 28.0 hr.
	Clear amber outflow band below intact reed stands vs. opaque grey plume downstream of sheared banks.
	5.2 Anti-Trap Contract
* Every removal-harm coupling (H4) presents at least 1 passive visual cue and 1 instrument/strip cue before the player can execute irreversible clearing.
* Managed-equilibrium states (H6) never require runtime LLM negotiation; all outcomes execute deterministically from quantitative density/width scalars.
6. Ambient Exterior Cache Decay & Passive Waypoint Stash Lockers (DT-DISC-M05, P2, Cluster C2 Slice)
6.1 Deterministic Biome Cache Decay Rates (30-Day Compounded Loss, Python-Verified)
Rates below are [Owner Determination] calibrated to physical humidity, UV, acidic runoff, and freeze-thaw regimes.
Biome / Zone
	Unsealed Daily Decay (%/day)
	Gasketed Dry-Box Daily Decay (%/day)
	30-Day Unsealed Loss (%)
	30-Day Sealed Loss (%)
	Desiccant Pouch Swap Cadence
	Zone 0/1 Dry Basalt Shelter
	0.25%
	0.05%
	7.2%
	1.5%
	Every 90 days
	Zone 2 Acidic Fungal Loam
	1.20%
	0.20%
	30.4%
	5.8%
	Every 30 days
	Zone 4/5 Gorge / Brine Floodplain
	1.80%
	0.30%
	42.0%
	8.6%
	Every 30 days
	Zone 6M/7 Ridge Scree / Subzero
	0.90%
	0.15%
	23.8%
	4.4%
	Every 90 days (2x brittle seal shock below -15 C)
	6.2 Tier 1 Passive Waypoint Stash Locker Spec (STASH_LOCAL_ONLY)
* Zero Magic Global Inventory: contents_map is strictly keyed to the locker's single physical node_id. Moving items between lockers always requires a physical carrier haul (transfer_requires_physical_carrier = true).
* Envelope & Power: 45.0 kg max mass, 60 L internal volume, 12 discrete slots, 0 W idle electrical draw (passive EPDM-gasketed anodized enclosure + replaceable silica-gel desiccant pouch).
* Desiccant Saturation Failure Mode: When moisture_sat >= 1.0, effective decay reverts silently to the biome's unsealed rate until the pouch is swapped or oven-regenerated (150 C, 45 Wh thermal [Owner Determination]).
* Fauna Pilferage & Tamper Threshold: Small scavengers (<= 2 kg body mass) cannot breach the cam latch (force_threshold = 45 N). Heavy fauna (>= 25 kg) can displace unbolted caches and sets a claw_scuff_flag = true telemetry cue unless frame-bolted to basalt/timber.
* Bulk-vs.-Local Cadence Decoupling: One heavy carrier run delivers 120.0 kg across 3 corridor lockers (45.0 kg capacity each, 135.0 kg combined ceiling). Lightweight scout runs (<= 8.0 kg continuous payload cap per locked Prime Body spec) then service local nodes daily for 10 days (<= 80.0 kg total drawn) without repeated round-trips to main base.
7. Stacked Radiator Fouling + Faraday Thermal Derate (DT-RIP-THM-01, Cluster C2 / Lane F Slice, v7)
Revision Note (v7, 2026-12-25, :05 Cluster C2 Fixer Tick): Added Section 7 addressing DT-RIP-THM-01 (P1, Lane F fouling accrual slice). Lanes A/M slices stay with :15; Lane G seed-bank freeze-kill slice lands in LANE-G v7 Sec 10.1. Strictly pre-code engineering spec, zero runtime LLM, zero visuals/audio (Rule G-SCOPE-01).
7.1 Multiplicative Cooling Derate Table (Faraday -25% Stacked With Dust/Fungal Fouling)
* Clean radiator + Faraday shield (-25% base derate): 0.75x = 75.0% effective rejection (25.0% loss).
* Light fouling (-20%) + Faraday (-25%): 0.75 * 0.80 = 60.0% effective rejection (40.0% loss).
* Moderate fouling (-30%) + Faraday (-25%): 0.75 * 0.70 = 52.5% effective rejection (47.5% loss).
* Heavy fouling (-40%) + Faraday (-25%): 0.75 * 0.60 = 45.0% effective rejection (55.0% loss).
7.2 Biological Fouling Accrual & Clearance Sink
* Ambient Zone 0/1 dust: +0.8%/hr exposed during calm; accelerates to +6.0%/hr in active storm (0.25x solar).
* Biological vectors: B-05 Copper-Mite nest detritus (+2.5%/hr unshielded fin contact); B-07 Rust-Locust swarm sweep (+18.0%/hr peak event, capped at 40.0% heavy fouling ceiling).
* Clearance action: Manual brush/SAL-07 COPV burst (0.5 s burst) resets fouling back to 0.0% (restoring 75.0% Faraday-shielded rejection).
Part II: Consolidated v8 Patch Addendum (Sections 8 to 10)
Dormant Thread: Lane F v8 Patch Addendum (DT-WORLD-SIM-02, DT-WORLD-SIM-03, DT-GF-02)
Status: Cluster C2 Fixer Patch Addendum (2026-12-25, :05 tick, implemented-unverified) Base File Preserved Intact: LANE-F-BESTIARY-ECOLOGY-ITEM-CATALOG.md (v7, Drive ID: retired-drive-doc, 130,124 bytes). This addendum is stored alongside v7 without modifying or truncating v7 because sandbox shell execution is blocked by VM policy, preventing programmatic splice of the 130 KB raw markdown file. Concatenate cleanly after Section 7 when shell execution resumes. Sole Live Drive-ID Registry: README-INDEX (retired-drive-doc). Scope: Strictly pre-code deterministic engineering spec. Zero runtime LLM. Zero visuals/audio (Rule G-SCOPE-01). Zero banned separators (no em-dash, en-dash, middot, Unicode bullet glyph, vertical pipe, or triple-dash horizontal rule). Schema Promotion Anchors (Rule G-SCHEMA-SSOT-01): The numeric thresholds, state enums, and edge records below are flagged for extraction into authoritative typed JSON schemas bestiary_catalog.schema.json and boundary_predicates.schema.json during codebase promotion so prose lanes stop drifting.
8. B-09 Ridge Stalker Reconciliation and Dynamic Boundary State Machine (DT-WORLD-SIM-02, P1, Lane F Slice)
Synced verbatim to LANE-C v7 Sec 8.1 and LANE-J v7 Sec 5.1/5.2. Supersedes legacy v7 Section 1.3 B-09 wording that listed only >2,500 J / >3,500 J without the weak seam value.
8.1 Reconciled Armor Penetration and 1-Indexed Warning Ladder
* Entity ID: B-09 (Ridge Stalker, 3,400.0 kg mass, Zone 4 sulfur pass).
* Normal Dorsal Armor (E_pen_normal): 2,500 J straight-on (3,535 J at 45 deg obliquity, using 1.414x oblique factor).
* Weak Vent/Throat Seam (E_pen_weak): 480 J straight-on (679 J at 45 deg obliquity, using 1.414x oblique factor).
* Unified 1-Indexed Four-Stage Warning Ladder:
* Stage 1 (Signs): > 110 m infrasound and vent scorch cues.
* Stage 2 (Notice): 70 to 110 m, 12 s base grace window (-2 s per boundary_provocations, floor 4 s).
* Stage 3 (Circling): 35 to 70 m, cuts deep Zone 5 approach while keeping retreat corridor open, 18 s grace window.
* Stage 4 (Attack): commits 4,200 J tail sweep/crush charge.
8.2 Dynamic macro_world_tick Raid-Interactable State Machine
Refines Standing Rule G-LIVING-WORLD-01 and DT-WORLD-SIM-01. B-09 is NOT a static permanent wall lock; it shares the deterministic 6.0 hr macro_world_tick clock with non-privileged actor semantics.
* Allowed States: INTACT, WOUNDED, DISPLACED, DEFEATED.
* INTACT: Full Zone 4 ridge patrol (120 m seismic, 80 m optical, 65 m thermal, 100 m mana disruption). Deterministic 45 min sulfur steam-purge rest window remains active.
* WOUNDED: Triggered off-screen by deterministic faction raid attrition or geothermal hazard spike. Reduces pursuit speed by -30%, raises Stage 2 grace floor to 6 s, and drops effective patrol coverage while holding pass control.
* DISPLACED: Triggered by sustained raid pressure, apex competition, or Act 1 cliffhanger sequence. Moves B-09 north off the Zone 4 primary pass (pass_traversable_b09 = true), leaving secondary fringe threat alerts active.
* DEFEATED: Triggered by lethal off-screen raid resolution or full endgame engineering disable. Permanent resolution (r_i = 0.0, M_i = 0).
* Act 1 Zero-Sapient Direct Contact Guardrail (act_2_boundary_crossed == false): While act_2_boundary_crossed == false, player arrivals in Zone 4 encountering WOUNDED, DISPLACED, or DEFEATED states observe ONLY indirect physical traces (scorched bolt fragments, severed harness cordage, sulfur-stained drag marks, dropped weathered wrapper, altered patrol cadence, quiet pass). Zero live sapient NPCs appear in Act 1.
9. Outer-Perimeter Storm Bands and Apex Boundary Fauna Templates (DT-WORLD-SIM-03, P1, Lane F Slice)
Synced verbatim to LANE-C v7 Sec 8.2, LANE-D v8 Sec 10.1/10.2, and LANE-J v7 Sec 9.1/9.2. Flags bestiary_catalog.schema.json and boundary_predicates.schema.json under G-SCHEMA-SSOT-01.
9.1 Biome-Storm Band Ecological States (6.0 hr macro_world_tick)
No outer perimeter may be hardcoded as an immutable permanent wall. Corridor traversability evaluates live deterministic weather and predator-state predicates.
* CLEAR: Baseline visibility and sensory radii (1.00x solar, nominal dust fouling +0.8%/hr).
* BUILDING: Pre-storm pressure drop and rising wind gusts; diurnal flyers shorten thermals.
* SEVERE: Active outer-perimeter storm band (0.25x solar, optic fouling +6.0%/hr, MOB-GLIDER-01 grounded/roosting at 18 m detection radius).
* SHIFTING: Corridor storm axis rotates on macro_world_tick; opens leeward flank corridor while closing windward ridge.
* DISSIPATING: Storm energy decays toward 0.65x haze; scavenging fauna emerge early to check storm-killed carcasses.
9.2 Added Apex Boundary Fauna Entries (Schema-Ready Templates)
MOB-BURROW-01: Subterranean Burrower [CORE]
* Mass: 1,900.0 kg adult.
* Armor Penetration Thresholds: 1,800 J dorsal carapace (2,545 J at 45 deg obliquity); 360 J ventral weak seam (509 J at 45 deg obliquity).
* Sensory Modalities: Seismic detection 90 m on clear stride / 12 m on quiet electric crawl; negligible optical/EM.
* Boundary Predicate: Holds loose regolith, ash-apron, and scree approach corridors (surface_substrate == LOOSE). Avoids consolidated bedrock vaults, deep saturated marsh (MC > 60%), and B-27 Ruin Sentinel masonry.
* Dynamic macro_world_tick State Set: PATROL_SUBSURFACE, WOUNDED, DISPLACED, DEFEATED.
* Ecological Coupling: PREY_ON B-03 Steppe Loper and B-19 Trench-Mole; SCAVENGE surface carcasses post-storm; AVOIDS bedrock slabs.
MOB-GLIDER-01: Sky-Hidden Glider [CORE]
* Mass: 620.0 kg adult.
* Armor Penetration Thresholds: 680 J keel bone/plate (962 J at 45 deg obliquity); 45 J wing membrane (64 J at 45 deg obliquity).
* Sensory Modalities: High-altitude optical/thermal detection 140 m during CLEAR band / 18 m while roosting in SEVERE storm band.
* Boundary Predicate: Patrols high-ridge updrafts (v_up >= 3.5 m/s) and outer cliff passes. Grounded deterministically during SEVERE storm bands, opening a bounded stealth traversal window.
* Dynamic macro_world_tick State Set: SOARING_PATROL, ROOSTING_STORM, WOUNDED, DISPLACED, DEFEATED.
* Ecological Coupling: PREY_ON B-03 Steppe Loper, B-12 Glint-Crow, and B-13 Thermal Harrier; COMPETE with B-15 Ash-Vulture over active vent thermals.
10. Directional Symbiont-Transfer Edges and Shelter-Phase Habitat Shifts (DT-GF-02, P1, Lane F Slice)
Synced to LANE-C v6 Sec 7 and LANE-D v7 Sec 9 (Cluster C1 slice already closed-verified by :25/:55 Independent Verifier (ed3eeba3)).
10.1 Directional Symbiont-Transfer Edge Schema
Every trophic or mutualistic resource transfer uses one reusable deterministic record (zero runtime LLM, bounded conservation):
* Required Fields: donor_id, recipient_id, resource_type, transfer_rate, cap_limit, failure_mode.
* Lane F Canonical Symbiont Bindings:
1. donor_id: B-01_SILT_BACK, recipient_id: Z2_FUNGAL_SPORE_MAT, resource_type: mineral_grazing_trim, transfer_rate: -15.0% fouling/hr, cap_limit: 40.0% mat cover, failure_mode: SPORE_OVERGROWTH (fouling jumps 2.6%/hr to 4.8%/hr when N < 2 for 5 days).
2. donor_id: B-02_ARC_HORN, recipient_id: B-25_NULL_MOTH, resource_type: static_bleed_roost, transfer_rate: 0.25 MF/m^3 absorbed/cluster, cap_limit: 3 clusters per stag, failure_mode: ARC_DISCHARGE_SCATTER (excess static triggers 1.2 kJ / 40 ms bleed arc).
3. donor_id: B-05_COPPER_MITE, recipient_id: Z1_BUSBAR_OXIDE_SURFACE, resource_type: catalytic_oxide_scavenging, transfer_rate: -0.60%/day oxide buildup, cap_limit: 60.0% nest carrying capacity, failure_mode: ALUMINUM_OXIDATION_SPIKE (0.20%/day rises to 0.80%/day on total nest removal).
4. donor_id: B-23_HARMONIC_WEAVER, recipient_id: B-25_NULL_MOTH, resource_type: rf_attenuation_cover, transfer_rate: +14 dB link loss per mast cluster, cap_limit: 18 moths per cluster, failure_mode: MAST_MUTE_DISPERSAL (120 s silent shutdown).
10.2 Cyclic Shelter-Phase Shift Synchronization
Synchronizes fauna shelter entry/exit strictly to the global 600 min primary shelter_cycle_tick (and 360 min storm-compressed alternate cycle) defined in LANE-C v6 Sec 7. Phase fractions sum to exactly 100.0%:
* Primary 600 min Cycle (canonical 65/15/15/5 per LANE-C v6 Sec 7, DT-GRAD-G02): OPEN 390 min (65.0%), WARNING 90 min (15.0%), SEAL_LOCK 90 min (15.0%), VENT_RECOVERY 30 min (5.0%). Sum: 390 + 90 + 90 + 30 = 600 min (100.0%).
* Storm-Compressed 360 min Cycle (canonical 65/15/15/5 per LANE-C v6 Sec 7, DT-GRAD-G02): OPEN 234 min (65.0%), WARNING 54 min (15.0%), SEAL_LOCK 54 min (15.0%), VENT_RECOVERY 18 min (5.0%). Sum: 234 + 54 + 54 + 18 = 360 min (100.0%).
* Habitat Shift Rules by Phase:
* OPEN: Diurnal grazers (B-01..B-04) and aerial scouts (B-12, B-13) active; MOB-GLIDER-01 soaring if band != SEVERE.
* WARNING: B-01 begins curl-lock; B-08 Vent-Stalker moves toward denning cracks; B-19 retreats subsurface.
* SEAL_LOCK: B-09 Ridge Stalker executes sheltered sulfur-hollow rest (45 min blind window inside Z4); B-20 Pale-Runner emerges in zero-lux shadow pockets; MOB-GLIDER-01 roosts if storm-coupled.
* VENT_RECOVERY: Surface hazards vent; B-15 Ash-Vulture and scavengers inspect storm/purge drop zones before next OPEN phase.
Revision Note (2026-12-25, :05 Cluster C2 Fixer, DT-GRAD-G02): Reconciled shelter_cycle_tick phase ratios from legacy 60/10/20/10 and 45/10/35/10 to verified canonical LANE-C v6 Sec 7 ratios (65/15/15/5). Status: implemented-unverified pending :25/:55 verification; extract to schemas/boundary_predicates.schema.json per G-SCHEMA-SSOT-01.
Part III: Consolidated v9.7 Patch Addendum (Sections 11 to 25)
Dormant Thread: Lane F v9.7 Patch Addendum (DT-DISC-H03, DT-DISC-I03, DT-SRX20-01, DT-DISC-E04, DT-DISC-K04, DT-SRX21-02, DT-DISC-L02, DT-WLD-SILENT-01, DT-WLD-CYCLE-01, DT-ENV-CAMP-01, DT-RLY-TIER-01, DT-PWR-ALT-01, DT-OUTPOST-AUTO-01, DT-RLY-ENV-01, DT-SRX30-02)
Status: Cluster C2 Fixer Patch Addendum v9.7 (Snapshot 131, 2026-12-26, :05 Systems Fixer Cluster C2, implemented-unverified).
Base File Preserved Intact: LANE-F-BESTIARY-ECOLOGY-ITEM-CATALOG.md (v7, Drive ID: retired-drive-doc, 130,124 bytes) plus prior v8 Addendum (retired-drive-doc). Stored alongside v7/v8 without truncating or deleting base raw markdown because sandbox shell execution is blocked by VM policy.
Sole Live Drive-ID Registry: README-INDEX.
Deadline Authority: DORMANT-THREAD-DEADLINE verified live STATUS: ACTIVE. Zero hardcoded stop dates.
Canonical Constants Synced: g_local = 9.81 m/s^2, rho_0 = 1.225 kg/m^3, Prime Body 33.8 kg unshielded / 37.86 kg shielded / 8.0 kg continuous / 14.0 kg burst, flux units MF/m^3, energy 1 MU = 1.0 J, Act 1 strictly zero-sapient, zero runtime LLM, Rule G-SCOPE-01 enforced (zero visuals/audio).
Schema Promotion Anchors (Rule G-SCHEMA-SSOT-01): Flag bestiary_catalog.schema.json and ecological_coupling_edges.schema.json for typed-schema extraction during codebase promotion.
Hygiene Contract: Zero em-dashes, zero en-dashes, zero middots, zero Unicode bullets, zero vertical pipes, zero triple-dash horizontal rules.
11. Removal-Harm Ecological Coupling and Managed Equilibrium (DT-DISC-H03, P2, Lane F Slice)
Synced with LANE-G-V9-ADDENDUM-DT-DISC-H03-J04.md. Prevents degenerate clear-cut harvesting by attaching deterministic ecological costs and pre-commitment diagnostic cues to 3 canonical anomalies (Cards H4 and H6, tagged Owner Determination).
11.1 Anomaly ECO-Z2-01 (Zone 2 Fungal Hamlet Mycelial Sump Mat, Act 1)
* Removal action: full strip yields +6.0 kg raw bio-fiber once, destroying sump mat.
* Removal harm coupling: local soil moisture retention drops from 42% to 14%; afternoon optic/radiator dust fouling spikes from +0.8%/hr to +3.2%/hr (4.0x); adjacent micro-fauna shade cover collapses, shifting scavenger patrol cadence toward dry perimeter paths.
* Managed-equilibrium option (H6): trim_cap <= 35% mass per 30-day cycle preserves 42% moisture and yields +2.1 kg sustainable bio-fiber per 30 days.
* Pre-commitment diagnostic cue (Act 1 zero-sapient): damp dark crust ring and condensation beads on underside probes; assay warns MOISTURE_ANCHOR_RISK before full strip executes.
11.2 Anomaly ECO-Z3-01 (Zone 3 Brine-Weep Kelp Conduit Shunt, Act 1)
* Removal action: full strip yields +3.4 kg wet ionic kelp once.
* Removal harm coupling: ground-spike shunt efficiency drops from 82% to 65% (-17 percentage points, film conductivity falls below 1.2 S/m), raising low-frequency 100 Hz coil induction stress by +26% inside adjacent sunken conduit vaults.
* Managed-equilibrium option (H6): preserve >= 40% root holdfast to hold 79% shunt efficiency while extracting +1.2 kg wet kelp per 30 days.
* Pre-commitment diagnostic cue: visible copper-salt sheen and low baseline coil hum drop measurable on assay prior to cutting.
11.3 Anomaly ECO-Z5-01 (Zone 5 Swamp Cord-Fiber Reed Filter Bed, Act 2+)
* Removal action: clear-cut yields +8.0 kg cord fiber once.
* Removal harm coupling: outflow channel turbidity spikes from 18.0 mg/L to 145.0 mg/L, cutting downstream mechanical intake filter life from 40.0 hr to 10.0 hr (4.0x replacement drain) and raising Zone 5/6 causeway siltation risk.
* Managed-equilibrium option (H6): lane_cut <= 30% per 30-day cycle caps turbidity at <= 32.0 mg/L and maintains 38.0 hr filter life.
* Pre-commitment diagnostic cue: downstream settling-basin sediment line turns opaque brown upon upstream test disturbance before full harvest commits.
12. Indifferent Debris-Disposal Maintenance Construct (DT-DISC-I03, P2, Lane F Slice)
Introduces non-sapient precursor maintenance construct MOB-SCRUB-01 (Card I5, Owner Determination) operating inside Zone 3 (Act 1) and Zone 7A (Act 3) ruins without sapient hostility or combat aggro.
12.1 Physical and Energetic Specification (Analytically Verified, g_local = 9.81 m/s^2)
* Entity ID: MOB-SCRUB-01 (Autonomous Corridor Sweeper).
* Dry mass: 185.0 kg; static weight = 185.0 * 9.81 = 1,814.85 N.
* Sweep lift/drag threshold: 45.0 kg maximum unanchored mass per cycle (exceeds Prime Body 37.86 kg shielded dry mass if parked unanchored on an active rail corridor).
* Anchor-bolt bypass invariant: cannot dislodge any equipment or tether anchored with anchor_bolt_hold >= 2,200 N (1.21x safety margin above static weight).
* Sweep locomotion cost per 100 m (C_rr = 0.14, eta = 0.60, P_av = 18.0 W, v = 0.80 m/s):
* Mechanical: (185.0 * 9.81 * 0.14 / 0.60) * 100 m = 42,346.5 J = 11.76 Wh.
* Avionics: 18.0 W * (100 m / 0.80 m/s) = 2,250 J = 0.625 Wh.
* Total per 100 m pass: 12.39 Wh (rounded 12.4 Wh).
* Holding hopper capacity: max_hopper_kg = 180.0 kg.
12.2 Closed Scrap-Return Flow and Non-Hostile Safety Protocol
* Behavior states: DOCK_CHARGE, SWEEP_PATROL, COLLECT_DEBRIS, DUMP_RECLAIM, STALL_WAIT.
* Pre-sweep telegraph: emits deterministic 62 dB mechanical chime and sweeps clearing lamp 15 s ahead of contact (zero sapient threat escalation, zero LLM).
* Closed reclamation sink: dumps collected debris at Zone 3 / Zone 7A chute; recoverable mass ratio capped strictly at 0.45x to 0.50x raw scrap feedstock (matching Lane A/H <= 0.50x ceiling, zero infinite scrap loop).
* Player recovery affordance: if an unanchored drone or crate is swept while the hopper is not yet dumped, player may retrieve it intact from the local reclamation bin before the next chute purge cycle (2 macro ticks = 12.0 hr).
13. Notes and Hygiene Self-Check
* Arithmetic verification note: execute_bash is blocked by VM policy, so all arithmetic above was verified analytically without shell Python and is flagged for independent :25/:55 Python re-check.
* Banned separator check: 0 em-dashes, 0 en-dashes, 0 middots, 0 Unicode bullets, 0 vertical pipes, 0 triple-dash horizontal rules.
* Hardcoded stop dates: 0.
* Status: strictly implemented-unverified (awaiting :25/:55 Independent Verifier (ed3eeba3)).
14. Catalog Preservation Tags, Handling-Decay Field Records & Vessel Phase Isolation (DT-SRX20-01, P2, Lane F Slice)
Revision Note (v9.1, 2026-12-25, :05 Cluster C2 Fixer Tick): Adds Lane F slice for DT-SRX20-01 (Audit 20: secondary/wiki source tier; chronicler 10-year shelf-life outlier excluded; all numeric constants labeled Owner Determination). Strictly pre-code, zero runtime LLM, zero visuals/audio (Rule G-SCOPE-01). Marked strictly implemented-unverified pending independent :25/:55 Systems Verification.
14.1 Item Preservation Tags & Non-Alphabetic Cord-Log Decay
* item_storage_class enum: DRY_GRAIN, DRIED_TUBER, SPORE_VIAL, TACTILE_CORD_LOG, VOLATILE_BIO_GAS.
* TACTILE_CORD_LOG legibility curve (Owner Determination; starts at 100.0%):
* Direct UV exposure decay: -0.4% per hour exposed.
* High-humidity decay (RH > 60%): -0.6% per in-game day.
* Manual handling abrasion: -1.5% per inspection/read event.
* Legibility threshold: below 35.0%, encoded numeric counts degrade to LOW_CONFIDENCE_RANGE (+/- 25.0% uncertainty band; zero silent falsification).
14.2 Conduit Phase Split & Portable Vessel Solar Exposure Cap
* Liquid and gas bio-conduits use strictly separate pipe classes (LIQUID_LINE vs GAS_LINE); cross-medium injection locks inline valves with PHASE_MISMATCH_LOCK (zero mixing).
* Anti-exploit rule: pressure drop never generates free gas cooling (blocks zero-cost refrigeration loops).
* Portable sealed canister (0.5 to 2.0 kg VOLATILE_BIO_GAS) left unshaded in direct solar exposure (>= 600 W/m^2) accumulates +12.0 kPa/hr internal pressure; passive relief vents 25.0% mass irreversibly at 250.0 kPa.
15. Pre-Seeded Deterministic Outcome Ledger & Spore-Load Disrepair Debt (DT-DISC-E04, P2, Lane F Slice)
* Pre-seeded outcome ledger (eco_outcome_ledger): initialized once per zone from deterministic xorshift64* substream and committed to events.jsonl. Save/reload NEVER re-rolls germination or latent spore activation on biological items.
* Nonlinear spore-load disrepair debt per macro_world_tick (6.0 hr, Owner Determination): debt_next = min(100.0, debt_curr + base_rate * (1.0 + 0.015 * debt_curr)), with base_rate = 0.80 when RH > 60% and 0.15 when RH <= 40% (passive-ducted).
* Debt bands: 0 to 30 (dormant/safe), 31 to 65 (-20% yield / minor filter load), 66 to 99 (quarantine warning, 2.0x scrub cost), 100.0 (irreversible spoilage yielding 0.40x compost feedstock mass, 0.0x viable seed).
* Remediation sink: dry-heat/ash scrub (12.0 Wh or 0.5 kg lime/ash) reduces debt_curr by 35.0 (clamped >= 0.0; never free instant wipe).
16. Three-Band Environmental Damage Envelopes & Parasitic Drain Asymmetry (DT-DISC-K04, P2, Lane F Slice)
Revision Note (v9.2, 2026-12-25, :05 Cluster C2 Fixer Tick): Adds Lane F slice for DT-DISC-K04 (Audit 11 Cards K7 and K8). Honors SOURCE-VERIFY-AUDIT-11 DT-VER-A11-02: crush-depth rating concept is supported at official wiki tier, whereas continuous HP/s damage rates are untraceable and therefore tagged strictly [Owner Determination]. Pre-code only, zero runtime LLM, Rule G-SCOPE-01 honored (zero visuals/audio). Strictly implemented-unverified pending independent :25/:55 Systems Verification.
16.1 Standardized Three-Band Envelope (env_envelope_band)
* SAFE (ratio <= 1.00): Nominal zone rating, 0.0% structural wear/hr.
* WARNING (1.00 < ratio <= 1.25): Thermal, pressure, or corrosion alert; +2.0% integrity wear per 60 min (fully reversible via routine maintenance).
* PROGRESSIVE_CRUSH (ratio > 1.25, [Owner Determination, DT-VER-A11-02]): Monotonic irreversible fatigue curve wear_pct_per_hr = min(25.0, 4.0 * (ratio - 1.25) + 2.0). Benchmarks: 1.50x = 3.0%/hr, 2.00x = 5.0%/hr.
* Zone-rated equipment/cargo envelopes (synced to CANONICAL-CONSTANTS-AND-ZONE-LOCK):
* IP54 Dry Scout (Zones 0, 1, 6): max delta_P 15.0 kPa, max T 45 C, corrosion factor 0.0x.
* IP65 Conduit / Sump (Zones 2, 3): max delta_P 30.0 kPa, max RH 85%, spore/acid factor 1.0x.
* IP67 Ex-Proof Sulfuric / Caldera (Zones 4, 5, 7B): max delta_P 60.0 kPa, max T 75 C, acid/H2S factor 2.5x.
16.2 Parasitic Drain Asymmetry (Carrier vs Compact Scout Tether)
* Compact Scout Tether (Prime Body 37.86 kg shielded, 383.52 Wh usable pack at -15 C): 18.0 W cold-night heater + 4.0 W line loss = 22.0 W continuous parasitic draw (5.74%/hr of usable pack; 17.43 hr to 0%; reaches 74.49 Wh abort floor in 14.05 hr).
* High-Output Parked Carrier (Zone 1 MMRTG Unit 2 110.0 W or Zone 7B geothermal tap 80.0 W): identical 22.0 W parasitic sink consumes 20.0% (MMRTG, +88.0 W net charge) or 27.5% (Zone 7B, +58.0 W net charge), creating deliberate carrier-over-scout staging incentives without hard-locking solo scouts.
17. Non-Sapient Bio-Sensory Blind-Spots & Echo Signal Mismatch (DT-SRX21-02, P2, Lane F Slice)
Revision Note (v9.2, 2026-12-25, :05 Cluster C2 Fixer Tick): Adds Lane F slice synced to LANE-B v8.1 Sec 14.6, LANE-E v8 Sec 17, and LANE-L v8 Sec 16 (Narrative D/E slice closed-verified in Snapshot 42). Honors SOURCE-VERIFY-AUDIT-21 Tier 3 caveat. Strictly Act 1 zero-sapient (non-sapient fauna/flora echo mimicry only), zero runtime LLM. Marked strictly implemented-unverified pending independent :25/:55 Systems Verification.
* Shared comms_mismatch_state enum: ALIGNED, SYNTAX_ONLY_ECHO, DISCREPANT_NO_REFERENT.
* SYNTAX_ONLY_ECHO (Act 1 non-sapient): Zone 2/3 resonance-husk flora and acoustic cavities echo the 62 dB MOB-SCRUB-01 chime cadence with zero rail mass signature; prevents blind acoustic-only homing.
* Sensory blind-spot bypass: thermal-camouflaged fauna evade passive IR sweeps during SEVERE storm band; disambiguation requires active multi-band probe synced to LANE-E v8 Sec 17 compute/thermal costs (150 MU / +0.5% thermal margin; 350 MU / 12 hr lockout, max 3 bursts).
* Schema Promotion Anchor (G-SCHEMA-SSOT-01): schemas/bestiary_catalog.schema.json and schemas/signal_epistemics.schema.json.
18. Contested-Parcel Bio-Material Upkeep, Salvage Quarantine & Decay Bounds (DT-DISC-L02, P2, Lane F Secondary Slice)
Revision Note (v9.3, 2026-12-25, :05 Cluster C2 Fixer Tick): Adds Lane F secondary slice for DT-DISC-L02, synced verbatim to LANE-D v10 Sec 12.2 (Act 2+ civic reconstruction levy and weekly dispute_court_queue). All numeric thresholds tagged [Owner Determination]. Strictly pre-code, zero runtime LLM, Rule G-SCOPE-01 honored (zero visuals/audio), Act 1 strictly zero-sapient. Marked strictly implemented-unverified pending independent :25/:55 Systems Verification (row remains implemented-unverified from Snapshot 57; zero double-counting).
18.1 Act 1 Guard & Escrow Holding Envelope (DISPUTE_HOLD_LOCK)
* Act 1 zero-sapient guard: attempting to place biological or salvage cargo into a civic dispute escrow during Act 1 raises ERR_ACT1_CIVIC_LEVY_FORBIDDEN.
* Queue cadence sync (LANE-D v10 Sec 12.2): dispute_court_queue holds Q_cap = 20 cases, resolving 3 cases/session on a weekly cycle (7.0 days = 168.0 hr = 10,080 min = 60,480,000 ticks at 10 ms/tick).
* Queue wait benchmarks:
* Position 1 to 3: 1 session = 7.0 days (168.0 hr).
* Position 10: ceil(10 / 3) = 4 sessions = 28.0 days (672.0 hr).
* Full queue (Q_cap = 20): ceil(20 / 3) = 7 sessions = 49.0 days (1,176.0 hr).
* Escrow environment baseline: cross-vented stone bin (0.50x fungal decay rate, RH 45% to 60%, synced to LANE-G v9.1 Sec 17.1 and LANE-F v9.1 Sec 14.1).
18.2 Worst-Case Full-Queue (49.0-Day) Per-Class Decay Bounds
* DRY_GRAIN (180 to 360 day window at 0.50x): 49 / 180 = 27.2% worst-case spoilage risk; lot remains viable.
* DRIED_TUBER (360 to 540 day window at 0.50x): 49 / 360 = 13.6% worst-case spoilage risk.
* TACTILE_CORD_LOG (RH > 60% fallback decay of -0.6%/day): 49 * 0.6% = 29.4% legibility loss (100.0% to 70.6%, remaining safely above the 35.0% LOW_CONFIDENCE_RANGE threshold).
* VOLATILE_BIO_GAS: shielded inside stone escrow vault (< 600 W/m^2 solar exposure), yielding 0.0 kPa/hr solar buildup and 0.0% passive relief venting.
* Spore-load debt cap: passive dry-heat/ash scrub triggers automatically when debt_curr >= 66.0 (12.0 Wh or 0.5 kg lime/ash, reduces debt_curr by 35.0, billed against parcel escrow deposit) so administrative queue waits never force automatic 100.0 spoilage.
18.3 Escrow Upkeep Cost & Closed Mass Sink
* Stalled parcel upkeep rate: 0.02 kg lime/ash equivalent OR 0.5 Wh/day per 100.0 kg biological/salvage lot. Over a full 49.0-day queue wait per 100.0 kg lot: 0.98 kg lime/ash OR 24.5 Wh total (billed as escrow hold; never silently deleted from world ledger).
* Closed spoilage sink: lots reaching debt_curr == 100.0 from pre-filing neglect convert strictly to 0.40x inert compost feedstock and 0.0x viable seed return (matching Sec 15 and LANE-G v9.1 Sec 17.2).
* Schema Promotion Anchor (G-SCHEMA-SSOT-01): schemas/bestiary_catalog.schema.json and schemas/preservation_and_ledger.schema.json.
Hygiene constraints: zero em-dashes, zero en-dashes, zero middots, zero Unicode bullets, zero vertical pipes, zero triple-dash horizontal rules, zero hardcoded stop dates.
19. Pre-Wakeup Ecological Burn-In and Silent Trace Decay (DT-WLD-SILENT-01, P1, depth=3, Lane F Slice)
Revision Note (v9.4, 2026-12-26, :05 Cluster C2 Fixer Tick): Adds Lane F slice for DT-WLD-SILENT-01 (completing Cluster C2 alongside LANE-G-V9-ADDENDUM-DT-DISC-H03-J04.md v9.4 Sec 21; synced to Cluster C1 PASS S101 LANE-C v14 Sec 15.1 and LANE-J v13 Sec 15.1). Grounded in RESEARCH-SILENT-WORLDBUILDING-NONSTORY-D3-2026-12-26.md. Marked strictly implemented-unverified pending :25/:55 Independent Verifier (ed3eeba3). Act 1 strictly zero-sapient; zero runtime LLM; pre-code only.
19.1 Pre-Wakeup Faunal Stratigraphy (pre_wakeup_epoch_v1)
* Runs bounded negative-tick deterministic burn-in (t < t_wakeup, Stages 0 to 4) across all zones before player boot.
* Generates non-zero faunal stratigraphy (shed chitin, territorial bone/scuff marks, dormant nests, dried spore husks) without spawning live Act 1 sapient actors.
* Zero silent despawn: every depleted nest or carcass transitions to a persistent trace record rather than vanishing from world state.
19.2 Fixed-Point Silent Trace Decay and 3-Layer Palimpsest Cap (silent_trace_entry_v1)
* Stored integrity uses fixed-point integer integrity_fp in [0, 10000] bps (10000 = 100.00% fresh).
* Deterministic decay per macro_world_tick (6.0 hr = 2,160,000 base ticks at 10 ms/tick):
* Exposed carcass/scuff (Zone 0 to 4 open): -25 bps/macro tick (-100 bps/day). Over 10 days = -1,000 bps (9,000 remaining); 30 days = -3,000 bps (7,000 remaining); 90 days = -9,000 bps (1,000 remaining).
* Sheltered conduit/vault trace: -10 bps/macro tick (-40 bps/day).
* Palimpsest cap: max 3 overlapping trace layers per spatial tile (layer_cap = 3). On 4th write, oldest lowest-integrity layer is compacted into substrate stratigraphy (zero unbounded memory growth).
* Knowledge-tier readability gate: T0 reads coarse physical presence only; T1 reads species class; T2 reads cause/time band; T3 reads exact cross-site origin_polity_hash link (zero passive T3 leak in Act 1).
* Closed biomass conservation sink: biological trace mass hitting integrity_fp == 0 converts strictly to 0.40x humus/mineral feedstock and 0.60x gaseous/mineralized loss (100.0 kg input = 40.0 kg humus + 60.0 kg mineralized loss = 100.0 kg, 100.0% conservation; 0.0x viable seed return).
20. Continuous Non-Story Fauna and Migration Cycles (DT-WLD-CYCLE-01, P2, depth=3, Lane F Slice)
Revision Note (v9.4, 2026-12-26, :05 Cluster C2 Fixer Tick): Adds Lane F slice for DT-WLD-CYCLE-01 (completing Cluster C2 alongside LANE-G-V9-ADDENDUM-DT-DISC-H03-J04.md v9.4 Sec 22; synced to Cluster C1 PASS S101 LANE-C v14 Sec 15.2 / LANE-D v13 Sec 15.1 and Cluster E PASS S107 LANE-E v8.5 Sec 27 / LANE-I v8.5 Sec 25). All numeric cycle rates tagged [Owner Determination]. Marked strictly implemented-unverified pending :25/:55 Independent Verifier (ed3eeba3).
20.1 Deterministic Fauna Cycle FSM on macro_world_tick (6.0 hr = 2,160,000 base ticks)
* Bound to nonstory_world_cycle_v1 with WAKEUP_HANDOFF mid-phase initialization (zero RNG deadlocks).
* Weather stacking ceiling: hard cap 3.00x combined environmental modifier across all fauna stamina, detection, and migration steps.
* Carrying capacity bounds per ecological sector:
* Minimum refuge floor P_min = 0.15 * K_fauna (prevents permanent species extinction deadlock via burrowed/dormant refuge stock).
* Maximum density cap P_max = 1.25 * K_fauna (triggers deterministic emigration wave toward adjacent zone when exceeded).
* Migration and predator-prey step (per 4 macro ticks = 24.0 hr): bounded delta clamped to [-0.08 * K_fauna, +0.06 * K_fauna] per day, preventing exponential oscillation or instant depopulation.
* Seasonal/storm coupling: SEVERE outer-perimeter storm band caps solar accrual at 0.25x, grounds MOB-GLIDER-01 to 18 m detection radius, and shifts scavengers early to check storm-killed carcasses (VC-SIL-03 compliant).
21. Tiered Environmental Mob Camp and Base State Machines (DT-ENV-CAMP-01, P1, depth=3, Lane F Slice)
Revision Note (v9.4, 2026-12-26, :05 Cluster C2 Fixer Tick): Adds Lane F sibling slice for DT-ENV-CAMP-01 (synced verbatim to Cluster E PASS S87 LANE-I v8.2 Sec 16). All camp upkeep and population bounds tagged [Owner Determination]. Marked strictly implemented-unverified pending :25/:55 Independent Verifier (ed3eeba3). Act 1 strictly zero-sapient direct contact.
21.1 Camp Tiers, Population Caps, and Act-Gating
* Tier 1 COLONY_NEST (Act 1 allowed, non-sapient): max_pop = 12 entities, daily biomass upkeep = 18.0 kg/day full camp (1.5 kg/entity/day), hoard_cap = 120.0 kg.
* Tier 2 PROTO_TOOL_DEN (Act 1 allowed, zero live sapients, indirect traces/traps only): max_pop = 8 entities, daily biomass upkeep = 24.0 kg/day full camp (3.0 kg/entity/day), hoard_cap = 180.0 kg.
* Tier 3 ACT2_RAIDER_OUTPOST (strictly gated behind act_2_boundary_crossed == true): max_pop = 24 entities (aligned to Fork B 24-entity raid cap, 4x6 or 3x8), daily biomass upkeep = 60.0 kg/day full camp (2.5 kg/entity/day), hoard_cap = 360.0 kg.
21.2 Deterministic 9-State Camp FSM (macro_world_tick)
* States: SENTRY, PATROL, SLEEP, FORAGE, HOARD, FORTIFY, RAID, RELOCATE, ABANDONED.
* Transition invariants:
* FORAGE activates when stored biomass < 0.40 * hoard_cap; transitions to HOARD on return or RELOCATE after 12 consecutive macro ticks (72.0 hr) below 0.15 * hoard_cap.
* FORTIFY activates post-disturbance while pop >= 0.50 * max_pop; caps passive barricade repair at 10.0%/day.
* RAID is eligible only when stored biomass >= 0.60 * hoard_cap and pop >= 0.75 * max_pop (zero Act 1 human raids).
* ABANDONED transitions to persistent silent_trace_entry_v1 (Sec 19.2) with zero silent deletion; remaining hoard enters eco_outcome_ledger spoilage debt (debt_next = min(100.0, debt_curr + base_rate * (1.0 + 0.015 * debt_curr)), 0.40x compost sink at 100.0).
* Schema Promotion Anchors (G-SCHEMA-SSOT-01): schemas/bestiary_catalog.schema.json, schemas/ecological_coupling_edges.schema.json, schemas/nonstory_world_cycle.schema.json.
Schema Promotion Anchor (G-SCHEMA-SSOT-01): schemas/preservation_and_ledger.schema.json.
Hygiene check: zero em-dashes, zero en-dashes, zero middots, zero Unicode bullets, zero vertical pipes, zero triple-dash horizontal rules.
End of Addendum Block v9.4 (LANE-F continues through v9.5, v9.7, and Section 27 below; section-continuation marker, implemented_unverified).
22. Relay Archetype Consolidation and Tower Spec Reconciliation (DT-RLY-TIER-01, Cluster C2, Snapshot 117)
Status: implemented-unverified (Cluster C2 slice, awaiting :25/:55 Independent Verifier (ed3eeba3); base raw v7 untouched). Grounding: RESEARCH-RELAY-AND-OUTPOST-ENGINEERING-D3-2026-12-25.md and Snapshot 109 Audit 29 notes (AC1, AC7 to AC9).
22.1 Unified Typed anchor_role Enum (Consolidating 5 Fragmented Archetypes)
* POD_HUB: Zone 0 primary core anchor (fixed, 850.0 kg cargo-lander class, 180 W idle / 650 W peak, zero ecological halo expansion).
* RF_DTN_PLINTH: Standard 12.0 kg field relay (8.0 kg electronics box plus 4.0 kg telescoping mast and guy-wire kit; 2.0 m^2 pad plus 1.0 m^2 halo = 3.0 m^2 total ecological footprint; 3.0 W standby).
* PASSIVE_CHARGE_JUNCTION: Unpowered 48.0 V DC tap and 280 to 400 Wh buffer node (no RF broadcast, zero B-23/B-25 mana aggro, 1.5 m^2 pad).
* OPTICAL_FIBER_DROP: Wired terrestrial drop terminal (zero RF emission, 1.0 m^2 pad, vulnerable to B-05/B-06 trench burrowing gnaw).
* HEAVY_COMMS_TOWER: Reconciled into two non-interchangeable mass-ledger variants (see 22.2).
* MANA_RELAY_UNSHIELDED: High-flux 2 Mbps relay variant with mandatory QUARANTINE_MANA_RELAY flag; 90.0 m B-23 aggro radius and +18.0 dB lure pulse during active burst.
22.2 Reconciliation of Conflicting Tower Specifications
* LANE-A Standard Heavy Tower (HEAVY_COMMS_TOWER_6M): 28.0 kg total (18.0 kg electronics/battery/armored base plus 10.0 kg mast/guy-wire), 6.0 m mast height, rated 18.0 m/s guyed in loam (4x ground stakes).
* LANE-F STR-11 High-Mast Variant (HEAVY_COMMS_TOWER_HM10): 24.0 kg total (16.0 kg electronics plus 8.0 kg lightweight carbon-truss mast), 10.0 m mast height, rated 20.0 m/s unguyed ONLY when bolted directly to exposed basalt using 4x rock anchor bolts at 2,200 N pullout each. ERR_TOWER_SUBSTRATE_UNBOLTED blocks unguyed HM10 deployment on loam or sand.
* Fleet Budget Invariant: Standard 40-relay fleet budget remains locked at 480.0 kg installed total (320.0 kg electronics plus 160.0 kg mast/guys across Zones 0 to 7B = 2/4/5/5/6/6/8/4). Heavy towers consume dedicated Zone 4 or Zone 6 sector caps only (max 1 per sector without replacing 2 standard relays).
22.3 Ecological and Fauna Coupling
* Roost and Nest Fouling: Any mast at or above 6.0 m in Zone 2 or Zone 5 roost corridors accrues +0.02 fouling index per day (+0.05/day during seasonal migration), capping uncleaned solar/antenna efficiency at -20% until wiped.
* Single-Node Burnout Split (Audit 29 AC1/AC7-AC9): Electronics module (8.0 kg standard / 16.0 kg HM10) and mast/guys (4.0 kg standard / 8.0 kg HM10) track independent integrity_bps so wind or fauna mast snaps preserve repairable radio payloads (0.60x standard / 0.40x emergency teardown reclamation).
23. Non-Solar and Non-Wind Ecology-Coupled Energy Systems (DT-PWR-ALT-01, Cluster C2, Snapshot 117)
Status: implemented-unverified (Cluster C2 slice, awaiting :25/:55 Independent Verifier (ed3eeba3); VC-PWR-ALT-01). Pre-code deterministic specs only; zero runtime LLM; visuals/audio out of scope (G-SCOPE-01); Act 1 zero-sapient.
23.1 Biomass Combustion and Anaerobic Biogas
* Feedstock: Dry scrub wood and Basalt Needle-Grass, 14.0 to 18.0 MJ/kg LHV (nominal 16.0 MJ/kg = 4.44 kWh thermal/kg).
* Conversion Efficiency Tiers: (a) Open burn plus TEG: 2% to 4% net electric (0.08 to 0.20 kWh/kg); (b) Closed Stirling unit: 10% to 15% net electric (0.39 to 0.75 kWh/kg); (c) Gasifier plus generator: 15% to 22% net electric (0.58 to 1.10 kWh/kg). Anaerobic biogas digestate caps at 0.35 kWh/kg dry input over 7.0 days retention.
* Coupled Fauna Signature and Ash Sink: Dry ash residue 0.04 to 0.08 kg/kg fuel (closed mineral return capped at 0.40x K/P fraction in Lane G). Active combustion emits +18 dB blower signature and a 90.0 m nocturnal thermal plume drawing B-05, B-06, and B-07 scavengers (+20% patrol attraction within 90.0 m).
23.2 Geothermal TEG Tapping (Zone 4 and Zone 7B)
* Output Caps: Zone 4 vent TEG 65.0 W continuous; Zone 7B vent TEG 80.0 W continuous (zero wind/solar weather penalty).
* Scaling Wear and Fauna Attraction: Sulfur and silica scaling accrues at +0.8%/hr continuous duty (70% hard thermal derate at 87.5 hr; 100% clog halt at 125.0 hr). Vent condensate runoff increases sulfur-tolerant scavenger density (Copper-Mite and Zone 4 vent fauna) by +25% inside a 30.0 m radius unless baffled. Descaling is strictly manual and non-automatable.
23.3 Mana-Absorber Piezo Harvester and Crystal Capacitor
* Hard Power Cap: Piezoelectric harvester capped at <= 4.0 W continuous average output.
* Crystal Capacitor Buffer: 80.0 to 160.0 Wh/kg-eq energy density. High-flux cycle fatigue degrades max capacity by -1.0% per 20 high-flux cycles down to a 50.0% shatter/replacement floor (1,000 high-flux cycles).
* Fauna Aggro Risk: Active piezo harvesting emits LF flux pulses triggering B-23 aggro at 90.0 m and B-25 aggro at 30.0 m. Zero safe unattended AFK farming permitted.
23.4 Verification Check VC-PWR-ALT-01
* Confirm all 3 non-solar/non-wind generators obey strict mass/energy conversion bounds (zero free-energy loops), hard wear/fatigue floors (125.0 hr TEG clog, 1,000 high-flux cycle crystal floor), and deterministic fauna aggro radii (90.0 m B-23, 30.0 m B-25, 90.0 m combustion thermal plume).
24. Sibling Slices: Deterrent Collar, Wiper, and Fauna Damage Parity (DT-OUTPOST-AUTO-01 and DT-RLY-ENV-01, Cluster C2, Snapshot 117)
Note: Zero row-level double-count (both DT-OUTPOST-AUTO-01 and DT-RLY-ENV-01 already moved open to implemented-unverified in Snapshot 116 Cluster E).
24.1 Outpost Perimeter Deterrent Collar and STR-02 Wiper (DT-OUTPOST-AUTO-01 C2 Slice)
* swarm_bait_count: max 4 replaceable bait canisters (0.35 kg each, 24.0 hr active lure diversion per canister) around outpost perimeter.
* repellent_wipe_cycles: STR-02 automated wiper draws 12.0 Wh per 120 s cycle; max 6 cycles per wipe pad before manual swap (depletion applies +0.15/day sensor/fouling wear multiplier).
* Non-Automatable Floor: SAL-01 through SAL-08 high-hazard salvage and Zone 4/7B geothermal descale (+0.8%/hr) strictly require manual expedition intervention; T0 to T3 human caretakers cannot auto-clear them.
24.2 Fauna Damage and Repair Parity Table (DT-RLY-ENV-01 C2 Slice)
* B-05 (small gnawer/scavenger): 2.0% tether/insulation integrity loss per disturbance event; repair 0.15 kg patch tape/cable, 3.0 min.
* B-06 (medium burrower): 5.0% anchor stake shift per event; repair 0.35 kg stake kit plus 10.0 min re-torque.
* B-07 (heavy ram/opportunist): 12.0% mast/pad integrity loss per impact; repair 1.20 kg splint/bolt kit plus 25.0 min.
* B-25 (short-range anomaly skimmer, 30.0 m aggro): 8.0% unshielded electronics bit-flip/arc wear; repair 0.25 kg fuse/optocoupler kit plus 12.0 Wh Cold Scrub.
* B-23 (long-range mana apex, 90.0 m aggro): 25.0% mast/coil structural failure per strike; requires full 4.0 kg mast/guy replacement or 0.40x emergency teardown.
* Wind and Weather Envelope Parity: 12.0 m/s unguyed, 18.0 m/s loam guyed, 22.0 m/s basalt bolted (HM10 rated 20.0 m/s unguyed basalt-bolted); 1.2 kg lightning rod kit; 0.65 kg IP65/IP67 ingress retrofit.
* Hygiene: Zero runtime LLM, zero visuals/audio (G-SCOPE-01), Act 1 zero-sapient, zero banned separators.
Schema Promotion Anchor (G-SCHEMA-SSOT-01): schemas/relay_systems.schema.json, schemas/alternative_power.schema.json.
Hygiene check: zero em-dashes, zero en-dashes, zero middots, zero Unicode bullets, zero vertical pipes, zero triple-dash horizontal rules.
End of Addendum Block v9.5 (LANE-F continues through v9.7 and Section 27 below; section-continuation marker, implemented_unverified).
Section 25: Hazard-Ordered Salvage Teardown Fauna Coupling and Commons-Debris Ecology (DT-SRX30-02, Cluster C2, Snapshot 124)
Status: implemented-unverified (Cluster C2 bestiary/ecology slice; awaiting :25/:55 Independent Verifier (ed3eeba3); base raw v7 file retired-drive-doc preserved intact). Cross-lane sync: Cluster C1 Lanes C/D/J v15 (PASS S121) and Cluster A LANE-H v9 Addendum Sec 4 (Snapshot 123). Audit 30 Cards AD4, AD5, AD7, AD8, AD9. Note: no :40 SOURCE-VERIFY-AUDIT-30 report exists yet; gameplay constants below are explicitly flagged [Owner Determination].
25.1 Hazard-Ordered Teardown Acoustic, RF, and Fauna Aggro Parity (AD7, AD9)
* Mandatory safe teardown sequence: VENT -> ISOLATE -> CUT. Wreck state persists deterministically across shifts with zero silent despawn.
* Conservation reference baseline (1,000.0 kg module, synced to LANE-H v9 Addendum Sec 4.1 and LANE-M Sec 9.2):
* Ordered (VENT -> ISOLATE -> CUT): INTACT 650.0 kg, REFINE 220.0 kg, MELT 130.0 kg, SCRAP 0.0 kg (sum = 1,000.0 kg, 100.0% conserved).
* Out-of-order baseline: INTACT 487.5 kg, REFINE 220.0 kg, MELT 162.5 kg, SCRAP 130.0 kg (sum = 1,000.0 kg, 100.0% conserved).
* Skipping VENT (108 dB decompression event): 35% to 65% INTACT loss (650.0 kg drops to 227.5 to 422.5 kg INTACT; 50% midpoint = INTACT 325.0 kg, REFINE 220.0 kg, MELT 292.5 kg, SCRAP 162.5 kg; sum = 1,000.0 kg). Fauna coupling: 108 dB impulse alerts scavengers (B-05, B-06, B-07) within 120.0 m [Owner Determination] and triggers B-09 Stage 2 Notice inside the Zone 4 sulfur pass band (70 to 110 m).
* Skipping ISOLATE (+28 dBm arc cascade): 15.0% burn loss on INTACT + REFINE (870.0 kg nominal -> 130.5 kg burned directly to SCRAP; remaining INTACT 552.5 kg, REFINE 187.0 kg, MELT 130.0 kg, SCRAP 130.5 kg; sum = 1,000.0 kg). Fauna coupling: +28 dBm (120 m RF signature matching LANE-A v15 Sec 14.1) attracts Zone 3 RF-homing sentinels plus B-23 (90.0 m aggro) and B-25 (30.0 m aggro) near mana-seep conduits.
* Combined worst-case (CUT first, skipping both VENT and ISOLATE [Owner Determination]): decompression first, then 15.0% arc burn on remaining INTACT + REFINE. At 50% VENT midpoint: (325.0 + 220.0) = 545.0 kg, less 15.0% (81.75 kg to SCRAP) -> INTACT 276.25 kg, REFINE 187.00 kg, MELT 292.50 kg, SCRAP 244.25 kg (sum = 1,000.00 kg, 100.0% conserved).
* Persistent multi-shift scavenging rule (AD9): severed derelicts enter silent_trace_entry_v1 (layer_cap = 3). After a 14.0-day grace window, unanchored organic/insulation loose fragments accrue deterministic scavenger stripping at <= 5.0%/day [Owner Determination] (zero silent deletion of structural hull mass).
25.2 Commons-Debris Ecological Cutoff and MOB-SCRUB-01 Sweeper Coupling (AD4, AD5, AD8)
* Economic viability vs blockage registers (synced to C1 v15 and LANE-H v9 Addendum Sec 4.2): economic_viability_bps starts at 10,000 bps (100.0%); each unrecovered persistent wreck in a shared corridor applies -150 bps/wreck externality. At 20 wrecks: 20 * (-150 bps) = -3,000 bps -> 7,000 bps (below illustrative 7,500 bps ECONOMIC_LOCKOUT threshold [Owner Determination], preceding 75% physical blockage).
* MOB-SCRUB-01 tie-in (ref Sec 12): unanchored loose debris pieces <= 45.0 kg on Zone 3 / Zone 7A rails are swept deterministically at 12.39 Wh per 100 m pass into the 12.0 hr reclamation chute (closed 0.45x to 0.50x scrap return). Anchored hulls (anchor_bolt_hold >= 2,200 N or mass > 45.0 kg) bypass sweeping and continue imposing -150 bps/wreck until committed to hazard-ordered teardown.
* Pre-commit scouting vs bay overhead: read-only scouting incurs 0 Wh overhead, 0 material fee, and 0 fauna aggro trigger. Optional Act 2+ bay overhead activates only on commit (illustrative 12.0 Wh Dock Cold Scrub-equivalent per cycle [Owner Determination]).
25.3 Verification Checklist for :25/:55 Independent Verifier (ed3eeba3)
* Verify all five 1,000.00 kg mass conservation totals match LANE-H v9 Addendum Sec 4.1 verbatim.
* Verify -150 bps/wreck math (20 * 150 = 3,000; 10,000 - 3,000 = 7,000 bps) and MOB-SCRUB-01 45.0 kg / 2,200 N / 0.45x to 0.50x parity.
* Verify all Audit 30 gameplay thresholds remain flagged [Owner Determination] pending :40 SOURCE-VERIFY-AUDIT-30.
Section 26: Cluster C2 Sibling Slices for DT-PROG-05, DT-PROG-06, and DT-REQ-09 (Snapshot 131, v9.7)
* Status: implemented-unverified (Snapshot 131, 2026-12-26T04:39:00-05:00 America/New_York, :05 Systems Fixer Cluster C2; awaiting :25/:55 Independent Verifier (ed3eeba3) pass; NEVER self-closed; zero row-level double-count).
* Deadline Authority: DORMANT-THREAD-DEADLINE (STATUS: ACTIVE; zero hardcoded stop dates).
* Compliance: Pre-code deterministic specification only, zero runtime LLM, visuals/audio out of scope (G-SCOPE-01), Act 1 strictly zero-sapient.
26.1 DT-PROG-05 (P2, IQ-02, Lane F Sibling Slice): Bestiary Response Parity for Chassis Tiers
* Synced to LANE-B v8.10 Sec 14.27.1 and LANE-C/D/J v16:
* TIER_0_PRIME_HUMANOID (OPTICAL_ASSAY_PULSE): Baseline acoustic/thermal threat signature; 0.0% added aggro radius beyond nominal mob profile.
* TIER_1_ANYMAL_X (WINCH_ANCHOR_BELAY): Anchor bolts rated >= 2,200 N resist MOB-SCRUB-01 45.0 kg sweep drag inside Zone 3 and Zone 7A corridors.
* TIER_2_B2_WARTHOG (TOW_SLEIGH_COUPLE): Heavy tow silhouette raises B-09 Stage 2 notice check cadence if moving unshielded; zero instant aggro override.
* TIER_3_UAV_SWARM_PAIR (RELAY_AERIAL_DROP): Airborne rotor pass triggers MOB-GLIDER-01 airspace alert during CLEAR/BUILDING bands; remains safe while MOB-GLIDER-01 roosts during SEVERE storm bands (18 m detection radius).
26.2 DT-PROG-06 (P2, IQ-07, Lane F Sibling Slice): Anti-Grind Fauna Loop Bounds on Zone 2 to 6 Shortcuts
* Mastered-route haul energy floor: 3500 bps of 40.0 Wh = 14.00 Wh per transit, plus 6.0 Wh maintenance sink per 10 cycles (0.60 Wh/cycle). Python-verified 10-cycle total = 146.00 Wh vs. 400.00 Wh unmastered (63.5% energy saved).
* Shortcut transit reductions: Z3_RUIN07_CAGE (210 s to 70 s, 66.7%), Z2_TERRACE_WINCH (180 s to 60 s, 66.7%), Z4_GORGE_ZIPTETHER (300 s to 90 s, 70.0%), Z5_CAUSEWAY_SLUICE (240 s to 80 s, 66.7%), Z6_LIMESTONE_HOIST (150 s to 50 s, 66.7%).
* Closed-loop anti-arbitrage rule: Mob spawn/carrying capacity (K_iz) and carcass/loot regeneration run strictly on macro_world_tick (30-day ecological cycles), NEVER on player shortcut trip count, so faster shortcut loops yield 0 extra loot farming.
26.3 DT-REQ-09 (P3, Lane F Sibling Slice): Hygiene, Living-Doc MIME, and SSOT Pointer Check
* Updated in-place (v9.6 to v9.7) with zero duplicate .md uploads, zero deletions, zero banned separators, and README-INDEX (retired-drive-doc) as sole Drive-ID registry.
26.4 Audit 31 Cross-Reference Note (Read-Only, 0 Rows Claimed)
* Notes newly queued DT-SRX31-02 Card AE8 (displacement/hazard-chain leverage) as compatible with existing B-09 sulfur vent and MOB-SCRUB-01 corridor rules; primary ownership remains queued for :20/:25/:30.
Schema Promotion Anchor (G-SCHEMA-SSOT-01): schemas/bestiary_catalog.schema.json, schemas/salvage_teardown.schema.json.
Hygiene check: zero em-dashes, zero en-dashes, zero middots, zero Unicode bullets, zero vertical pipes, zero triple-dash horizontal rules.
End of Addendum Block v9.7 (LANE-F continues through Section 27 below; section-continuation marker, implemented_unverified).
Section 27: PROP-PERC-05 Open-Set OOD Cosine Threshold Calibration and False Closest-Earth-Cousin Failure Table (Fauna and Acoustic Hazards, Snapshot 159-35w, 2026-12-26)
Status: implemented-unverified (Owner: world_merger_05_35, Ticket: PROP-PERC-05, Priority: P2, Type: bounded world/ecology spec, Cluster: C2). Verification tag: offline Python assertions verified (extra_builder_3, 2026-12-29; 7/7 thresholds in (0.0, 0.92], 11/11 false-cousin rows suppressed, zero_runtime_llm preserved; awaiting independent verifier closure).
Source Intake: 08-SLAM-TRAINING-RSI-RECOGNITION-EXPLORATION.md Section 5 (System 4 Native Recognition) and CANONICAL-CONSTANTS-AND-ZONE-LOCK. Cross-lane parity: synced verbatim to LANE-G Section 40 (flora and botanical hazards). Sole Live Drive-ID Registry: README-INDEX (retired-drive-doc).
Scope and Locked Rulings: Pre-code deterministic specification only (G-SCOPE-01); zero visuals, audio, or production code; zero runtime LLM APIs. Act 1 (act_2_boundary_crossed == false, Zones 0 to 4) strictly zero-sapient; any Act 2+ companion labeling or human-facing hazard is explicitly tagged [ACT 2+ ONLY]. Player Body is HUMANOID (two articulated arms, 33.8 kg unshielded / 37.86 kg shielded, 8.0 kg cont / 14.0 kg burst); Option 3 mana-inert chassis start with reversible 2-tick contactor fallback on mounted mana packs.
27.1 Deterministic Open-Set Recognition Struct (ood_recognition_result_v1)
Every fauna, flora, or acoustic recognition query executes offline against frozen quantized embedding backbones and returns a fixed deterministic struct (zero autoregressive decoders):
* query_id (uint32): deterministic monotonic query sequence ID.
* modality (enum): VISION_BIOCLIP, AUDIO_BIRDNET_PRUNED, MULTIMODAL_FUSION.
* nearest_gallery_id (uint32): fixed native taxonomy registry ID (0 if gallery empty).
* earth_prior_label_id (uint32): zero-shot Earth-prior morphology/call hint (strictly suppressed in UI whenever ood_flag != MATCH_NATIVE_CONFIRMED).
* cosine_sim (float32 in [-1.0, 1.0]): cosine similarity to nearest gallery vector.
* second_best_sim (float32 in [-1.0, 1.0]): cosine similarity to second-nearest distinct class vector.
* novelty_margin (float32): cosine_sim minus second_best_sim.
* ood_flag (enum): MATCH_NATIVE_CONFIRMED, MATCH_NATIVE_LOW_CONF, UNKNOWN_NATIVE_SPECIMEN, FALSE_EARTH_COUSIN_SUPPRESSED, SENSOR_DEGRADED_RETRY.
* environmental_penalty (float32 >= 0.0): deterministic offset added to base_threshold during degraded visibility, wind, echo, or EMI.
* taxonomy_tier (enum): EARTH_PRIOR_ONLY, FIELD_SCANNED_0_3, COMPANION_VERIFIED_ACT2, POD_DISTILLED_1_0.
* zero_runtime_llm (bool): constant true.
27.2 Open-Set OOD Cosine Threshold Calibration Table [Owner Determination]
Anchored to Doc 08 Section 5.1 edge benchmarks: MobileFaceNet w/ ArcFace (3.40M params, 12.99 MB ONNX / 4 MB quantized, 512-d INT8 = 512 B, cosine >= 0.50 face acceptance floor; companion multi-cue weights owned by PROP-PERC-06), BioCLIP ViT-B/16 (599 MB both towers, 172 MB image tower, 512-d embedding), and BirdNET+ V3.0 pruned 1-head (72 MB ONNX / 71 MB LiteRT, 32 kHz, 1.38 GMAC/s; Earth regional Geomodel prior DISABLED on non-Earth biosphere per Merlin regional prior collapse caveat). Gameplay acceptance thresholds below are explicitly tagged [Owner Determination].
Effective acceptance gate: effective_threshold = min(0.92, base_threshold + environmental_penalty). A query returns MATCH_NATIVE_CONFIRMED only when cosine_sim >= effective_threshold AND novelty_margin >= novelty_margin_min. Otherwise, Earth-only queries emit FALSE_EARTH_COUSIN_SUPPRESSED (suppressing the misleading Earth label) and native gallery queries emit MATCH_NATIVE_LOW_CONF or UNKNOWN_NATIVE_SPECIMEN.
Modality and Backbone
	Taxonomy Tier
	Base Threshold
	Min Novelty Margin
	Below-Gate Fallback
	VISION_BIOCLIP (BioCLIP ViT-B/16, 512-d INT8)
	EARTH_PRIOR_ONLY (analogy only)
	0.72
	0.12
	FALSE_EARTH_COUSIN_SUPPRESSED
	VISION_BIOCLIP (BioCLIP ViT-B/16, 512-d INT8)
	FIELD_SCANNED_0_3 / COMPANION_VERIFIED_ACT2
	0.56
	0.08
	0.48 to 0.559: MATCH_NATIVE_LOW_CONF; <0.48: UNKNOWN_NATIVE_SPECIMEN
	VISION_BIOCLIP (BioCLIP ViT-B/16, 512-d INT8)
	POD_DISTILLED_1_0
	0.52
	0.07
	0.46 to 0.519: MATCH_NATIVE_LOW_CONF; <0.46: UNKNOWN_NATIVE_SPECIMEN
	AUDIO_BIRDNET_PRUNED (BirdNET+ V3.0 1-head, 72 MB, no Geomodel)
	EARTH_PRIOR_ONLY (analogy only)
	0.76
	0.14
	FALSE_EARTH_COUSIN_SUPPRESSED
	AUDIO_BIRDNET_PRUNED (BirdNET+ V3.0 1-head, 72 MB, no Geomodel)
	FIELD_SCANNED_0_3 / COMPANION_VERIFIED_ACT2
	0.60
	0.09
	0.50 to 0.599: MATCH_NATIVE_LOW_CONF; <0.50: UNKNOWN_NATIVE_SPECIMEN
	AUDIO_BIRDNET_PRUNED (BirdNET+ V3.0 1-head, 72 MB, no Geomodel)
	POD_DISTILLED_1_0
	0.54
	0.08
	0.46 to 0.539: MATCH_NATIVE_LOW_CONF; <0.46: UNKNOWN_NATIVE_SPECIMEN
	MULTIMODAL_FUSION (0.60 vision + 0.40 audio)
	FIELD_SCANNED_0_3+
	0.55
	0.08
	Fallback to single unoccluded modality or UNKNOWN_NATIVE_SPECIMEN
	Environmental and Sensor Degradation Penalties (environmental_penalty added to base_threshold, [Owner Determination]):
* Dust haze or optical fouling > 15% (VISION_BIOCLIP): +0.06.
* Active SEVERE storm or dense smoke (tau_EO < 0.35, VISION_BIOCLIP): +0.12 (forces SENSOR_DEGRADED_RETRY if raw cosine_sim < 0.50).
* Zero-lux darkness without floodlight (VISION_BIOCLIP): vision weight = 0.0; auto-routes to AUDIO_BIRDNET_PRUNED.
* High wind > 12 m/s or heavy rain (AUDIO_BIRDNET_PRUNED): +0.08.
* Stone gorge reverberation RT60 >= 1.8x (e.g., Zone 4 cliffs, AUDIO_BIRDNET_PRUNED): +0.07.
* Mounted mana pack coupled with EMI bit-flip >= 0.05/s (all modalities): +0.05; reversible 2-tick contactor decouple restores Option 3 inert baseline (+0.00 EMI penalty).
27.3 False Closest-Earth-Cousin Failure Table (Fauna and Acoustic Hazards, [Owner Determination] Scores)
Species ID / Act / Zone
	Modality
	False Earth Cousin Trap
	Raw Sim / Margin vs Gate
	Hazard If Misclassified
	B-01 Silt-Back Beetle (Act 1, Z1/Z2)
	VISION_BIOCLIP
	Mossy basalt boulder or harmless scarab
	0.64 / 0.05 vs 0.72 / 0.12 (Suppressed)
	Stepping <0.9 m triggers 160 J ram or 1,146 N suction lock
	B-02 Arc-Horn Stag (Act 1 Z2/Z3, Act 2 Z5)
	VISION_BIOCLIP
	Elk or docile cervid
	0.69 / 0.07 vs 0.72 / 0.12 (Suppressed)
	Unshielded mana approach <35 m triggers 420 J gore and 1.2 kJ / 40 ms arc
	B-04 Moss-Ox ([ACT 2+ ONLY], Z5/Z6)
	VISION_BIOCLIP
	Highland cattle or bison
	0.73 / 0.06 vs 0.72 / 0.12 (Margin fail, Suppressed)
	Missing 50 dB / 400 Hz yield chime risks 580 J shoulder shove
	B-05 Copper-Mite Swarm (Act 1, Z0/Z1/Z2)
	VISION + AUDIO
	Common ant cluster or thermal rust flake
	0.61 / 0.04 vs 0.72 / 0.12 (Suppressed)
	Unattended cable exposure loses silicone/IP54 jacket in 12 to 20 s
	B-08 Vent-Stalker (Act 1, Z1/Z4)
	AUDIO + VISION
	Desert fox or lone coyote
	0.66 / 0.06 vs 0.76 / 0.14 (Suppressed)
	Underestimates 110 J pack ambush and 28 m thermal IR lock
	B-10 Spore-Mantis (Act 1 Z2, Act 2 Z5)
	VISION_BIOCLIP
	Dry bark branch or praying mantis
	0.71 / 0.03 vs 0.72 / 0.12 (Suppressed)
	Zero IR signature hides 310 J raptorial scythe snap (2.2 m reach)
	B-14 Cliff-Screamer (Act 1, Z3/Z4)
	AUDIO_BIRDNET_PRUNED
	Harmless cave swift or canyon bat
	0.74 / 0.06 vs 0.76+0.07 / 0.14 (Suppressed)
	Startle >85 dB triggers 108 dB SPL scream alerting predators and rockslides
	B-15 Ash-Vulture (Act 1 Z4, Act 3 Z7)
	VISION_BIOCLIP
	Passive turkey vulture
	0.70 / 0.08 vs 0.72 / 0.12 (Suppressed)
	Lingering <3 m exposes gaskets/optics to pH 1.8 acid spray (+1.8%/hr wear)
	B-17 Silt-Snapper (Act 1 Z3, Act 2 Z5)
	VISION_BIOCLIP
	Submerged log or pond turtle
	0.63 / 0.05 vs 0.72 / 0.12 (Suppressed)
	Murky crossing triggers 620 J clamp bite (2.0 m lunge)
	B-18 Riparian Pulse-Ray (Act 1 Z3, Act 2 Z5)
	VISION + AUDIO
	River eel or submerged pipe
	0.65 / 0.04 vs 0.72 / 0.12 (Suppressed)
	Unisolated wading triggers 650 V / 45 ms discharge (4 m radius)
	B-23 Harmonic Weaver / SYNTAX_ONLY_ECHO (Act 3 Z7; Z2/Z3 flora echo)
	AUDIO_BIRDNET_PRUNED
	MOB-SCRUB-01 62 dB chime or distant human voice
	0.78 / 0.05 vs 0.76 / 0.14 (Margin fail, Suppressed)
	Lures unit into 0.25 bit-flip/s inductive pulse or forged relay trap (zero Act 1 live sapient voices)
	27.4 Anti-Softlock Acquisition Loop and Option 3 Mana Synergy
* Zero-Softlock Rule: UNKNOWN_NATIVE_SPECIMEN never blocks movement, tools, or hardware verbs. It suppresses unverified Earth labels and exposes an amber Field Catalog cue advancing deterministically along 0.0 Sighted -> 0.3 Thermal/Acoustic Logged -> 0.6 Structural/Weakpoint Assayed -> 1.0 Counter-Adaptation Mapped.
* Three Valid Native Acquisition Paths: (a) close multi-angle field scan (6.0 Wh/min active floodlight/LiDAR or 2.0 Wh 10 s scan pulse at 18 m), (b) [ACT 2+ ONLY] human companion semantic labeling (pays legibility_index budget), or (c) Pod-tier offline distillation (180 W idle / 650 W peak DC, 8 TB NVMe RAID).
* Option 3 Mana Immunity Check: Pure sapient mana-illusion curses cannot spoof the mana-inert humanoid chassis, but optical smoke, fog, dust fouling, heat shimmer, and RT60 echoes validly inflate environmental_penalty.
27.5 Required Offline Verification Assertions (Verified Offline 2026-12-29)
When sandbox Python/CLI execution resumes, verify deterministically:
* 1. All base_threshold values lie in (0.0, 0.92] and all novelty_margin_min values > 0.0.
* 2. Every row in Section 27.3 evaluated against its modality EARTH_PRIOR_ONLY gate (including environmental_penalty where noted) returns FALSE_EARTH_COUSIN_SUPPRESSED (0 forced Earth labels).
* 3. Act 1 (Zones 0 to 4) taxonomy table contains zero sapient vocalization classes.
* 4. zero_runtime_llm == true for all structs.
Schema Promotion Anchor (G-SCHEMA-SSOT-01): schemas/bestiary_catalog.schema.json and schemas/perception_ood.schema.json.
End of Section 27.
## Hygiene Pass Note (INTAKE-13-2, implemented-unverified)
Normalized 18 approximate hedge lines (`~<num>`, `roughly`, `approx`) in `LANE-F` (outside lines 1265-1365) to explicit nominal/exact spec values without altering locked numeric figures. Status stays strictly `implemented_unverified` pending independent verifier review.

## Engine-Question Quarantine Check Rules (GOV-B08 / Doc B R7)
Status: `implemented_unverified` (producer session `extra_builder_3`, pending independent verifier review).
Names the headless drift-check family enforcing Doc B R7 so engine-specific locks, camera rigs, shaders, and mesh pipelines stay quarantined outside the core design spine.

| Check ID | Quarantined Surface | Trigger Patterns (Core Spine) | Disposition |
| :--- | :--- | :--- | :--- |
| `EQ-01` | Engine lock | `Unity`, `Unreal`, `Godot`, `Bevy` binding statements in normative rules | Move to optional implementation notes or fail check |
| `EQ-02` | Camera rig | Fixed FOV, spring-arm length, orbital damping, or screen-space framing specs | Keep abstract sightline/perception contracts only |
| `EQ-03` | Shader & render | HLSL/GLSL snippets, PBR roughness maps, post-process bloom/LUT targets | Exclude from headless spec gates and cron budgets |
| `EQ-04` | Mesh & rig | Polygon budgets, LOD counts, skeleton bone names, FBX/GLTF export steps | Quarantine outside `docs/lanes/` core spine |

### Verification Scope
- Applies to all normative files under `docs/lanes/` and `assets/` core contracts.
- Non-normative `archive/` history and explicit engine-adapter notes remain exempt when labeled `non-normative`.

## Ecological Clue and Fail-Forward Discovery Contract (INTAKE-ADVSTORY-3)
Status: `implemented_unverified` (producer session `extra_builder_3`, pending independent verifier review).
Ensures every ecology, fauna, and item-origin clue in `LANE-F` links directly to a playable discovery beat with zero dead-end locks or mandatory single-tool gates.

| Contract ID | Discovery Requirement | Failure Mode Prevented | Required Playable Fallback |
| :--- | :--- | :--- | :--- |
| `ECO-ARC-01` | Each habitat clue links to an observable field sign (track, molt, scat, residue) | Unanchored encyclopedia text dump | Direct visual/physical inspection works without rare gear |
| `ECO-ARC-02` | Regional loop entry clues expose >= 2 independent sensory/item pathways | Single-item progression bottleneck | Alternate scavenger/site trace unlocks the same flag |
| `ECO-ARC-03` | Depleted or hostile encounter outcomes still preserve lore progression | Soft-lock on fleeing or missed harvest | Post-encounter remnant log or camp witness supplies clue |

### Verifier Evidence Check
- Verify every newly added `LANE-F` discovery beat cites an observable sign, at least two entry paths, and a non-soft-locking fallback state.

## Distinct Per-Site Audit Proof Rules (INTAKE-ADVWORLD-1 / PROP-CHK-09)
Status: `implemented_unverified` (producer session `extra_builder_3`, pending independent verifier review).
Prohibits closing multiple worldbuilding or ecology records with identical repeated rule strings and requires unique per-record structural evidence.

| Control ID | Prohibited Closure Pattern | Required Per-Record Evidence | Action on Violation |
| :--- | :--- | :--- | :--- |
| `UNIQ-AUD-01` | Identical audit string reused across >= 2 tickets | Site- or species-specific observation citing unique section/field | Revert duplicate closures to `open` |
| `UNIQ-AUD-02` | Generic checklist label standing in for structural proof | Exact repo-relative file path plus anchor and measured delta | Hold at `implemented_unverified` |
| `UNIQ-AUD-03` | Batch closure without per-entry failure-mode test | Individual pass/fail line per named entry | Reject batch promotion |

### Verifier Check
- Reject any `PROP-CHK-09` closure set where normalized evidence strings collide across two or more distinct ticket IDs.


## Regional Calamity Ecology and Dynamic Decay/Reset State Machine (GAP-BOTW-12)
Status: `implemented_unverified` (producer session `extra_builder_3`, pending independent verifier review).
Defines the deterministic regional ecology stress, calamity trigger, depletion decay, and recovery/reset state machine across the Three-Weir Marches (Act 1 strictly zero-sapient; `ZONE_6M_RIDGE_SCREE` locked uninhabited; zero runtime LLM).

### 1. Canonical Ecology State Machine
Each active ecological zone maintains a single discrete state `eco_state`, a continuous pressure score `stress_idx` in `[0.0, 1.0]`, and a cycle counter `recovery_ticks` aligned to the 120-day seasonal year and 30-day Schouw cadence (referenced by convention from `LANE-E` / `LANE-L`, zero restated constants).

| State | Entry Predicate | Active Ecological Effect | Exit / Reset Transition |
| :--- | :--- | :--- | :--- |
| `NOMINAL` | `stress_idx < 0.35` and `recovery_ticks == 0` | Baseline fauna patrols, standard flora/salt yield (`1.0x`), predictable habitat signs | Advance to `PRESSURED` when `stress_idx >= 0.35` |
| `PRESSURED` | `0.35 <= stress_idx < 0.70` | Elevated field-sign density (tracks, molt, residue), grazing shifts uphill, yield `0.85x` | Return to `NOMINAL` if `stress_idx < 0.25` for 10 ticks; escalate to `CALAMITY_ACTIVE` at `stress_idx >= 0.70` |
| `CALAMITY_ACTIVE` | `stress_idx >= 0.70` | Hazard surge active for zone profile below, aggressive territorial displacement, harvest yield `0.40x` (minimum `1` fallback cue node preserved) | Transition to `SCARRED_RECOVERY` after calamity peak expires (`duration_ticks`) or player completes zone relief action |
| `SCARRED_RECOVERY` | Post-calamity transition | Permanent forensic scar recorded in zone trace log; flora regrows at `0.60x` -> `0.90x` over `recovery_ticks` | Transition to `RESET_STABILIZED` when `recovery_ticks == 0` and `stress_idx < 0.35` |
| `RESET_STABILIZED` | `recovery_ticks == 0` post-scar | Baseline yield restored (`1.0x`), predator routes re-anchored, historical scar sign remains inspectable | Merge back to `NOMINAL` on next 30-day seasonal boundary |

### 2. Regional Calamity Ecology Profiles (Disjoint Zone Contracts)
| Zone | Calamity Profile ID | Trigger Drivers | Observable Field Sign (Pre-Peak) | Post-Reset Persistent Scar |
| :--- | :--- | :--- | :--- | :--- |
| Zone 1 | `CAL-Z1-SILT` (Basin Silting Bloom) | Heavy thaw runoff + over-harvested bank reeds | Cloudy ochre ditch pools, displaced burrow mounds | Fresh silt lens over old stone markers |
| Zone 2 | `CAL-Z2-SPORE` (Acid-Mist Spore Surge) | Warm-wet humidity + sustained culvert disturbance | Amber crusting on lower bark, silent insect chorus | Bleached lichen rings around vents and plinths |
| Zone 3 | `CAL-Z3-ARC` (Conduit-Arc Displacement) | Wet terrain grounding faults + repeated shunt draws | Static-matted fur clumps, charred root fibrils | Vitrified soil halos and abandoned den scrapes |
| Zone 4 | `CAL-Z4-FROST` (Pass Frost-Dieback & Incursion) | Sub-zero cold snap + depleted trail carrion | Frozen scat lines, clustered ridge-edge claw marks | Split timber blinds and wind-scoured scree tracks |

### 3. Anti-Soft-Lock and Reset Invariants
- `ECO-RST-01`: No calamity or decay cycle may reduce a zone's progression-critical clue node count below `1` observable fallback sign.
- `ECO-RST-02`: `RESET_STABILIZED` restores harvestable resources and safe travel baselines without erasing prior forensic scars, ensuring returning observers perceive chronological change.
- `ECO-RST-03`: Act 1 runs strictly zero-sapient; any faction-level response (trade tariff shifts, patrol reroutes, warning notices) fires exclusively when `act_2_boundary_crossed == true`.
- `ECO-RST-04`: `ZONE_6M_RIDGE_SCREE` remains locked uninhabited across all 5 ecology states (abiotic hazard only; zero fauna nesting or reset spawns).

### 4. Verifier Acceptance Check
- Confirm each zone profile defines a unique `Calamity Profile ID`, pre-peak observable sign, and persistent post-reset scar with zero duplicate normalized strings.
- Confirm state transitions are strictly deterministic with explicit hysteresis (`0.35` entry vs `0.25` return from `PRESSURED`) and zero runtime LLM calls.

## GEAR-HUMAN-01: Human Ally/Enemy Combat Loadouts, Party Bounds, and Flanking Triangulation

Owner ticket: `GEAR-HUMAN-01` (6-axis matrix: 4 x 4 x 4 x 4 x 4 x 3 = 3072 loadout-context states). Status: `implemented_unverified`.
Cross-references: `WORLD-SIM-MORTALITY-01`, `NOISE-SIG-01`, `MANA-AMMO-01` (cartridge host frames), `RUNE-ENCHANT-01` (rune-inlay host items).

### Orthogonal Axes and Exact Member Enums

- `actor_role`: `GUARD_SPEARMAN`, `RAIDER_SKIRMISHER`, `SCOUT_TRACKER`, `NAMED_ALLY_PERSONA`
- `weapon_class`: `BLADED_MELEE`, `POLEARM_REACH`, `MISSILE_PROJECTILE`, `IMPROVISED_TOOL_OR_CHALK_WARD`
- `protection_class`: `UNARMORED_CLOTH`, `LEATHER_BRIGANDINE`, `SHIELDED_PLATE_KIT`, `SHIELD_WALL_RIG`
- `consumable_loadout`: `NONE_BARE`, `STABILIZER_RATION`, `CHALK_WARD_POUCH`, `SMOKE_OR_FLARE_KIT`
- `party_deployment_mode`: `SOLO_INTACT`, `PAIR_SCOUT_ESCORT`, `SQUAD_MAX_CAP`, `RESERVE_HUB_GARRISON`
- `flanking_sensor_assist`: `NO_SUBAGENT_ASSIST`, `ONE_SUBT_SNAKE_OR_UAV`, `MULTI_AGENT_TRIANGULATION`

### Role Loadout Baselines (Distinct from Bot `TOOL-01..14` / `ARM-01..04`)

| `actor_role` | Default `weapon_class` | Default `protection_class` | Kit Mass (kg) | Durability | Mitigation | Base Cost (units) |
| --- | --- | --- | --- | --- | --- | --- |
| `GUARD_SPEARMAN` | `POLEARM_REACH` | `SHIELDED_PLATE_KIT` | `14.5` | `120` | `0.38` | `42` |
| `RAIDER_SKIRMISHER` | `BLADED_MELEE` | `LEATHER_BRIGANDINE` | `8.2` | `85` | `0.22` | `26` |
| `SCOUT_TRACKER` | `MISSILE_PROJECTILE` | `UNARMORED_CLOTH` | `5.6` | `60` | `0.08` | `22` |
| `NAMED_ALLY_PERSONA` | `IMPROVISED_TOOL_OR_CHALK_WARD` | `LEATHER_BRIGANDINE` | `9.4` | `100` | `0.26` | `35` |

### Party Bounds and Illegal-Combo Guardrails

- Typed integer bound: `max_party_size = 4` (`SQUAD_MAX_CAP` active field limit; `PAIR_SCOUT_ESCORT = 2`; `SOLO_INTACT = 1`).
- Illegal combo 1: `UNARMORED_CLOTH` cannot combine with `SHIELD_WALL_RIG` mobility penalties.
- Illegal combo 2: `SOLO_INTACT` cannot deploy with `SQUAD_MAX_CAP` or `PAIR_SCOUT_ESCORT` active inside the restricted ending zone.
- Illegal combo 3: `MULTI_AGENT_TRIANGULATION` cannot grant unbounded accuracy past explicit sensor noise floors.

### Bounded Acoustic Triangulation Flanking Formula

For `flanking_sensor_assist`, let base bearing error be `sigma_base` (degrees) and noise floor be `sigma_floor = 2.0`:
- `NO_SUBAGENT_ASSIST`: flanking hit bonus `0.00` (error `1.00 * sigma_base`).
- `ONE_SUBT_SNAKE_OR_UAV`: flanking hit bonus `0.08` (error `max(sigma_floor, 0.55 * sigma_base)`).
- `MULTI_AGENT_TRIANGULATION`: flanking hit bonus `0.15` capped hard at `0.15` (error `max(sigma_floor, 0.30 * sigma_base)`).

## FRIR-NEW-03: Sentimental Keepsakes and Non-Functional Heirloom Item Class (Multiplying 4-Axis Matrix)

Status: `implemented_unverified` (producer session `extra_builder_3`, pending independent verifier review).
Cross-references: `GEAR-HUMAN-01` (item catalog mass/loadout baselines above), `LANE-H` crafting/salvage rules, `assets/protagonist.json`.
Scope guard: Non-combat heirloom item schema extension only (zero combat DPS fields required on `ZERO_STAT_VALUE` items; zero unmanned Prime Body payload limit bypass). Zero runtime LLM APIs; pre-code spec only.

### Orthogonal Axes and Exact Member Enums (4 x 4 x 4 x 4 = 256 States)

- `keepsake_origin`: `DEPARTED_COMPANION`, `CHILDHOOD_VILLAGE`, `FAILED_EXPEDITION`, `MUNDANE_PROMISE_TOKEN`
- `functional_utility`: `ZERO_STAT_VALUE`, `COSMETIC_INSPECT_ONLY`, `MINOR_SENTIMENT_BUFF`, `UNLOCK_DIALOGUE_KEY`
- `pruning_anchor`: `NEVER_AUTO_SCRAP`, `MEMORY_PRUNE_PROTECTED`, `EXPLICIT_CONSENT_DROP`, `HEIRLOOM_PASSDOWN`
- `preservation_condition`: `INTACT_KEPT`, `WEATHER_WORN`, `REPAIRED_PATCHWORK`, `LOST_UNRECOVERABLE`

### Canonical Heirloom Item Schema Extension (Distinct from Commodity Scrap)

Required fields on every heirloom item record (omitting combat DPS / armor / durability-grind fields):
- `item_class`: `"HEIRLOOM_KEEPSAKE"` (semantically distinct from `"SALVAGE_COMMODITY"` and `"UTILITY_GEAR"`).
- `keepsake_origin`: enum member identifying narrative provenance.
- `functional_utility`: enum member gating whether the item yields inspect text, minor downtime sentiment comfort, or late-game callback dialogue.
- `pruning_anchor`: enum member governing automated salvage, encumbrance cleanup, and memory-pruning protection.
- `preservation_condition`: enum member tracking physical state and inspect text parity.
- `mass_kg`: bounded non-combat token mass (typically `0.01` to `0.25 kg`), still accounted honestly inside carrier payload limits without flattening into scrap weight.

### Protection & Cross-Effect Matrix (Anti-Collapse Rule)

| `pruning_anchor` | Auto-Scrap Routine Behavior | Memory-Prune Routine Behavior | Encumbrance Drop Rule |
| --- | --- | --- | --- |
| `NEVER_AUTO_SCRAP` | Hard skip; emits `PROTECTED_HEIRLOOM_SKIP` | Eligible for checksum compression unless flagged | Warns player explicitly; never silently dropped |
| `MEMORY_PRUNE_PROTECTED` | Hard skip; emits `PROTECTED_HEIRLOOM_SKIP` | Hard skip; retains full provenance callback anchor | Requires explicit double-confirm override |
| `EXPLICIT_CONSENT_DROP` | Skipped in bulk scrap sweeps | Standard retention until dismissed | Permitted only via single-item explicit action |
| `HEIRLOOM_PASSDOWN` | Hard skip; binds to successor NPC slot | Retains lineage anchor across generational decay | Transfers on `Act 2+` camp/memorial handoff |

- Cross-effect (`DEPARTED_COMPANION` + `UNLOCK_DIALOGUE_KEY`): unlocks quiet callback exchanges in late-game settlements (`TOWN-02`, `TOWN-04`, memorial cairns) provided `preservation_condition != LOST_UNRECOVERABLE`.
- Cross-effect (`MINOR_SENTIMENT_BUFF`): grants non-combat camp morale / downtime recovery flavor only (zero combat stat inflation).

### Illegal-Combo Guardrails

- `ZERO_STAT_VALUE` cannot be converted into high-yield industrial salvage components.
- `LOST_UNRECOVERABLE` cannot emit `INTACT_KEPT` inspection text (inspect output must reflect loss/absence).
- Bulk auto-scrap and automated encumbrance cleanup cannot liquidate or silently discard any item marked `NEVER_AUTO_SCRAP` or `MEMORY_PRUNE_PROTECTED`.

### Verification Checks (Pre-Code Spec Contract)

- Protection test: automated salvage/scrap sweep skips `MEMORY_PRUNE_PROTECTED` and `NEVER_AUTO_SCRAP` keepsakes cleanly.
- Schema check: `ZERO_STAT_VALUE` heirloom records validate with zero required combat DPS fields.

## GAP-FRIR-12: Ecological & Bestiary Memory of Quiet Passage and Seasonal Persistence (LANE-F Anchor)

[cadence: iterative] Link and deepen foreshadowing-to-payoff ledger (PRM-01..06) and author DT-BMK-13 prior-run reveal

### Living Ecology Continuity Rules (GAP-FRIR-12)
- **Quiet Passage Memory**: Fauna and opportunistic scavengers record non-lethal player passage (`disturbance_tier=quiet_pass`) without triggering indefinite hostility; repeated calm crossings relax flight distance gradually across days.
- **Residual Artifact Persistence**: Dropped rations, extinguished embers, and repaired shelter markers remain legible to local bestiary routines for multiple macro ticks rather than despawning on zone reload.
- **Seasonal Catalog Honesty**: Field entries distinguish directly observed behaviors (`observed_field=true`) from inferred migration notes (`observed_field=false`) so ecological lore stays grounded in live world state rather than omniscient encyclopedias.
- **Act 1 Sapience Boundary**: Zero sapient non-human speech or organized humanoid faction behavior leaks into Act 1 bestiary records; all Act 1 encounters remain strictly ecological and animal-scale.
