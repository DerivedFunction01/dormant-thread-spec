Dormant Thread: Lane H Living Specification (Merged v10, Single Source of Truth)
Merge Note (MERGE-SPRINT-01 Item #1, Snapshot 147, 2026-12-26, :35 World/Lore Continuity & Addendum Merger Specialist): This living Google Doc consolidates raw base file LANE-H-CRAFTING-EXPERIMENTATION-RECIPES.md (v7, 77,704 B, archived to 04_Archive_Backups ID retired-drive-doc) and addendum LANE-H-V8-ADDENDUM-DT-CMB-ASYM-01-ECON-05.md (v8/v9/v10 Snapshots 110, 123, 137, 9,629 B Doc / 14,009 chars exported, archived to 04_Archive_Backups ID retired-drive-doc) with zero lost content. Status of newly merged rows remains implemented-unverified (no self-closure; queued for :25/:55 Independent Clean-Context Verifier (ed3eeba3) and Promotion Gate).
Revision v6 (2026-12-25, :15 Cluster A Fixer Tick): Resolved DT-GRAD-H02 (clarified RAD750 198 MHz / 435 DMIPS and 5 W chip nominal vs. 12.2 W 3U CompactPCI board draw per BAE CS-16-F76, plus 70% deep-survival Li-ion EoL vs. typical 80% commercial EoL note) and DT-GRAD-JBL-01 Cluster A slice (removed 4 hardcoded stale sibling Drive IDs in header, routing to README-INDEX as sole live Drive-ID registry). Marked strictly implemented-unverified pending independent :45 / :50 verification. Zero banned separators.
Revision v4 (:20 tick, 2026-12-25): Added Section 7.2 Two-Tier Prototype vs. Simplified Field-Copy Recipe Split (DT-DISC-N02, cross-checked against :40 SOURCE-VERIFY-AUDIT-14 C1 to C4 supported verdicts; zero banned separators). Superseded v3 archived in 04_Archive_Backups/.
Revision v2 (:20 tick, 2026-12-25, implemented-unverified): Closed Lane H slices of DT-ESC-MATH-02 (locked g = 9.81 m/s^2 and rho_0 = 1.225 kg/m^3) and DT-ESC-MATH-04 (MF/m^3 flux unit sync).
Dormant Thread: Lane H Specification (v3: SAL-07 Hybrid Offload & DT-REQ-05 Test Cases)
Crafting, Experimentation, Assay, and Recipe-Discovery Spec
Status: Wave 2 Candidate Draft (Pre-Code Spine Input for v0.3 Consolidation) Date: 2026-12-24 Parent Folder: 02_Subsystem_Lanes (Drive ID: retired-drive-doc) Project Root: Dormant Thread (Drive ID: retired-drive-doc)
Anchors Read (Canonical filenames; see README-INDEX retired-drive-doc for sole live Drive-ID registry per DT-GRAD-JBL-01 class cure): - LANE-F-BESTIARY-ECOLOGY-ITEM-CATALOG.md (active Drive ID resolved via README-INDEX) - LANE-G-SYSTEMIC-FLORA-ECOLOGY.md (active Drive ID resolved via README-INDEX) - LANE-B-RUNE-MAGIC-SPEC.md (active Drive ID resolved via README-INDEX) - LANE-M-MISSION-MANIFEST-ISRU.md (active Drive ID resolved via README-INDEX)
Hard Constraints Honored: - Zero runtime LLM in any crafting, experimentation, assay, substitution, or recipe-discovery loop. All resolution runs on deterministic property vectors, lookup tables, bounded state machines, and fixed physics/chemistry equations. - Strictly grounded in real-world materials science, classical chemistry, thermodynamics, electrical engineering, and aerospace ISRU boundaries. - Strictly pre-code scope: zero game-engine, 2D vs. 3D, camera-rig, shader, UI rendering, or art-asset specifications anywhere in this document. - Zero banned separators: no em-dash, no en-dash, no middot, no Unicode bullet glyph, and no vertical pipe character anywhere in this document. All structured matrices use clean indented key-value blocks compatible with raw text/markdown parsers and pre-code schema ingestion.
Tag Legend: - [CORE] = Load-bearing crafting/discovery spine required for v0.3 deterministic simulation lock. - [OPT] = Modular depth layer, alternate recipe, or extended assay probe behind clean schema interfaces. - [DEFER] = Quarantined outside v0.3 spine lock pending cross-lane reconciliation. - [UNRESOLVED-GAP] = Load-bearing cross-lane detail carried with an explicit default and flagged for Wave 3 reconciliation.
0. Scope Boundary, Act-Gating Invariant, and Cross-Lane Constant Flags
0.1 Core Act 1 Design Invariant (No Humans, Full Experimentation)
Act 1 contains strictly zero live humans, zero sapient NPCs, zero towns, and zero biological eating/tasting mechanics for the robot player. That absence does NOT suppress crafting, experimentation, or organic material processing: - Mob parts (carapace, lipid sacs, copper dust, sap-gum, hide, sinew, fangs, dermis, electrocyte organs, bioluminescent gel, harmonic filaments) and flora parts (needles, resin, moss, spores, brambles, piezo reeds, kelp, acid latex, rubber vine) are fully harvestable, assayable, combinable, and craftable starting in Zone 0/1. - The player discovers properties by deterministic robotic assay and destructive stress-testing rather than tasting or eating. - Abandoned structures (Zone 2 fungal-overrun hamlet, Zone 3 sunken conduit ruins, Zone 4 boundary shrines/caches) yield location-unlocked human-authored recipes written for human bodies and artisanal workshops. In Act 1, those archives remain readable as mechanical/chemical protocols: storable intact for Act 2+ trade/aid, OR immediately adaptable into robotic utility via deterministic material substitution.
0.2 Pending Cross-Lane Canonical Constants Flag [UNRESOLVED-GAP]
Consistent with Lanes D, F, and G, Lane H explicitly flags active anchor disagreements rather than hiding them: - Gravity and Air Density (LOCKED in v2): Reconciled across all lanes to g_local = 9.81 m/s^2 (1.00 g) and rho_0 = 1.225 kg/m^3 per CANONICAL-CONSTANTS-AND-ZONE-LOCK. Lane H chemistry, mass (kg), temperature (C), Wh energy, pH, and conductivity (S/m) equations are gravity-invariant; boiling points assume sea-level 1.0 atm (101.3 kPa, ~100 C water). Payload lift/press force checks note Lane C baseline with +4.1% bracket check if 9.81 m/s^2 is locked. - Zone ID Collision (C vs. M): Throughout Lane H, zone tags default to Lane C/F/G Ecological Biome numbering (Z0 to Z7). Any precursor wreck landmark explicitly cites (Lane-M Wreck: <Site Name>). - Pod Solar / Storage Drift: Lane A/M cite 8 TB NVMe RAID and 1,200 to 1,800 W peak ROSA wings; Lane C cites 10 GB archive and 400 W peak early degraded array. Lane H recipe energy budgets use exact Wh per batch so either power baseline gates crafting cleanly without rewriting recipes. - Mana Coupling Units: 1 MU = 1.0 J ideal conversion per Lane B. Conversion of ambient MF/m^3 field density into harvested J inside coils remains tracked under Lane F/G reconciliation.
0.3 Shared Crafting Units and Tick Cadence
* Mass: kg (or g where noted for trace copper/reagents).
* Volume: L (1 L = 0.001 m^3).
* Energy and Power: Wh (1 Wh = 3,600 J) and W.
* Temperature: degrees Celsius (C); Lower Heating Value (LHV) in MJ/kg dry basis.
* Time: 10 ms fast tick (100 Hz) for exothermic spikes, arc shorts, and dust-flash ignition; 1.0 s (100-tick) biological/process tick for boiling, drying, curing, smelting, and rendering.
1. Cross-Game Crafting and Discovery Synthesis (7 Seeds)
Every seed below is evaluated specifically for a non-human robotic player in Act 1 with zero runtime LLM and zero gacha randomness.
Seed 1: Breath of the Wild / Tears of the Kingdom (Free-Form Chemistry & Fusing) [CORE]
* Borrowed Rule: Every item carries real physical tags that interact uniformly (flammability, conductivity, adhesion, thermal resistance, kinetic weight) rather than bespoke hard-coded pair scripts. Field improvisation mounts let the player bolt a Silt-Back plate (MAT-15) or B-10 chitin scythe onto existing chassis/tool hardpoints immediately without a factory.
* What Works Without Humans: Open-ended combining of mob/flora/salvage parts at a camp bench or in the field. Emergent failures (grease smoking, acid etching rubber, conductive kelp shorting exposed traces).
* What Changes for a Robot: No stomach, taste buds, or "Dubious Food" health penalty. Failed free-form batches output deterministic impure slag, soot, corrosive sludge, or fouling waste instead of edible joke meals. No magic instant-weld Fuse: mechanical mounts add mass (kg), shift center of mass, impose +/-0.8 mm calibration wobble (per Lane F ARM-02), and consume fasteners or resin.
* Zero Gacha / Zero LLM Guarantee: Combining inputs evaluates strictly through the Section 2 property combinator function. Identical inputs, ratios, and station settings always produce bit-exact outputs.
Seed 2: Skyrim (Alchemy Trait Discovery by Testing) [CORE]
* Borrowed Rule: Unknown organic reagents hide 4 distinct functional property slots until discovered. Combining two items that share a hidden matching trait reveals that trait on both items and produces the corresponding functional effect.
* What Works Without Humans: The core epistemic loop: collect unfamiliar flora/mob matter, test it, log permanent trait knowledge in the journal, and unlock stronger synergistic blends.
* What Changes for a Robot: Zero eating to discover traits. Replacing Skyrim's "eat giant's toe" shortcut, the robot runs deterministic destructive assay probes (mass/density, multimeter conductivity, pH/corrosion dip, hot-plate TG ramp, mechanical indent/shear, oscillograph mana sweep) that consume a tiny sample fraction (5 to 25 g) plus Wh.
* Zero Gacha / Zero LLM Guarantee: Trait slots are fixed deterministic physical properties (e.g., DIELECTRIC_HIGH, ALKALINE_BUFFER, PIEZO_ACTIVE, HYDROPHOBIC_SEAL). Failed bench combos always reveal at least one bounding clue (for example, ignition below 250 C) so trial-and-error is monotonically informative.
Seed 3: Minecraft (Pattern & Station Tier Progression) [CORE]
* Borrowed Rule: Hard tool-tier and station-tier gates enforce world progression: bare manipulators harvest twigs and dry crust; shears cut fibrous brambles; carbide/AR500 cutters harvest silica grass; heavy pneumatic/hydraulic tools breach Starship-class bulkheads; higher-tier benches unlock smelting, sintering, and precision machining.
* What Works Without Humans: Clear, readable spatial progression from Field Kit to Camp Bench to Salvaged Mars Fab Bay to Hybrid Bio/Chem/Rune Bench.
* What Changes for a Robot: No abstract 3x3 floating crafting-grid shapes or instant zero-energy teleportation of stacks. Every station demands real power (Wh / W), real processing time (s), mass limits (kg), thermal dissipation, and cleanroom/sealing prerequisites.
* Zero Gacha / Zero LLM Guarantee: Exact stoichiometric mass balance (conservation of mass: inputs = output + byproduct + vented gas/ash).
Seed 4: Subnautica (Scan-to-Blueprint + Fabricator + Seal Gating) [CORE]
* Borrowed Rule: Scanning intact or wrecked precursor hardware extracts deterministic blueprints; advanced recipes require both blueprint unlock AND physical environmental sealing (IP54 -> IP65 -> IP67 Ex-proof) to harvest ingredients safely inside sulfur, wet, or high-EMI biomes.
* What Works Without Humans: Perfectly aligned with an uncrewed Mars mission fleet of scattered skycranes and drop capsules (Lane M). Optical/LiDAR scanning of wrecks directly replaces NPC tutorial quests.
* What Changes for a Robot: No single magical universal Fabricator that prints microchips, rubber gaskets, and batteries out of raw titanium ore. Lane H enforces the strict non-fabricable bottleneck firewall (Section 4.5): local machines print metal brackets and refractory bricks, NOT rare-earth magnets, silicon wafers, optical glass, or Viton O-rings.
* Zero Gacha / Zero LLM Guarantee: Fixed fragment-scan thresholds (1 to 3 intact scans per precursor blueprint, deterministic checksum recovery at the Datacenter Pod).
Seed 5: Valheim (Station Upgrades, Shelter/Comfort Analog, and Zero-Cost Repair) [CORE]
* Borrowed Rule: Adding physical modular upgrades around a core bench (condenser, ventilation hood, anvil/kiln, cleanroom tarp, Faraday screen) unlocks higher recipe tiers and batch efficiency without replacing the core bench. Basic maintenance repairs (sharpening blades, wiping fouling, tightening bolts) happen at the bench using time and power rather than burning rare raw ingots every cycle.
* What Works Without Humans: Physical outpost engineering around Zone 0 or Zone 3 forward bases.
* What Changes for a Robot: Human "Comfort / Rested" buffs are translated into measurable Bench Condition Factors: cleanroom_class (dust/spore fouling rate), thermal_stability_C (cooling margin for electronics and smelting), faraday_dB (EMI shielding for rune/assay work), and calibration_jitter_mm (machining precision).
* Zero Gacha / Zero LLM Guarantee: Repairing structural wear costs Wh + time + minor consumables; replacing destroyed non-fabricable components (cracked lens, blown cell, torn Viton ring) always consumes finite salvage.
Seed 6: Terraria (Tier Escalation & NPC-Free Recipe Guide) [CORE]
* Borrowed Rule: Given ANY material already in inventory, the player can instantly inspect every known or partially hinted recipe/property cluster referencing that material without hunting down a town NPC or external wiki.
* What Works Without Humans: Essential for Act 1 isolation. The Datacenter Pod's onboard deterministic database plays the role of Terraria's Guide NPC.
* What Changes for a Robot: The Pod Guide ONLY displays verified facts, scanned blueprints, location-unlocked archives, and discovered property traits (plus tagged [UNKNOWN] gaps with recommended assay probe IDs). It never spoils unassayed mob/flora physics or invents speculative LLM suggestions.
* Zero Gacha / Zero LLM Guarantee: Pure relational index lookup over unlocked IDs and verified trait tags.
Seed 7: Delicious in Dungeon (Mob/Flora Material Processing & Zero Waste) [CORE]
* Borrowed Rule: Every creature and plant is a multi-fraction engineering resource with specific tool-gated harvest fractions and mandatory prep steps (gutting toxic discharge organs, boiling silica grit out of flank meat, peeling spore sheaths, neutralizing acid latex with chalk, double-boiling sulfur steaks). Nothing is abstract vendor trash.
* What Works Without Humans: Processing B-01 beetles into structural dorsal plate + lipid lubricant + rare tympanum gland, while preserving the boiled flank meat recipe cleanly for Act 2+ human companions or emergency adhesive extraction.
* What Changes for a Robot: Spoilage timers (hr/days dependent on ambient C and sealed storage) govern organic chemical feedstocks (lipid rancidity, sap polymerization, luciferin dimming) even when the player has zero hunger bar.
* Zero Gacha / Zero LLM Guarantee: Fixed tool-fraction yield tables inherited verbatim from Lane F (e.g., clean pry/shear = 100% carapace; pneumatic shatter = 55% shards; thermal lance chars lipid to 30% sludge).
2. Deterministic Material-Property and Experimentation Engine
2.1 Unified 10-Axis Physical Property Vector [CORE]
Every harvestable mob part, flora part, mineral, salvage component, and chemical reagent in Lanes B, F, G, and M carries a single canonical 10-axis property struct (MaterialProps). Zero special-case scripts are allowed outside this struct:
1. tensile_shear_MPa (float >= 0.0)
2. Measures load-bearing/cordage/plate strength (MPa equivalent, paired with rated N for twine/straps).
3. Reference anchors: MAT-10 sinew cordage (1,200 N rated); MAT-11 dragline silk (~1.1 GPa, 8,000 N rated); MAT-06 mild steel/AR500 (~400 to 1,250 MPa).
4. hardness_HV (float >= 0.0, mapped to Mohs 1 to 10 cue)
5. Measures abrasion, cutting-edge retention, and tool wear multiplier against steel blades.
6. Reference anchors: dry linen/chitin (~20 HV); basalt aggregate (MAT-01, ~600 HV); Quartz-Vein Piezo Reed phytoliths & Ash-Glass Cinder Grass (700 to 900 HV, dulls mild steel in 3 cuts); SAL-08 SiC ceramic (~2,500 HV).
7. thermal_rating_C (struct: T_soft_C, T_max_C, LHV_MJ_kg)
8. Governs safe operating ceiling before spalling, melting, boiling, or thermal shock fracture (dT/dt > 40 C/s on quartz).
9. Reference anchors: chalk (T_max = 120 C); basalt + brine (T_max = 95 C to 97 C); parchment/resin ink (T_max = 180 C); silver-copper ink (T_max = 420 C); mana-quartz (T_max = 680 C); sintered brick MAT-18 (+1,100 C).
10. conductivity_S_m (float >= 0.0, log-scale range 1e-12 to 6e7 S/m)
11. Governs electrical continuity, short-circuit risk across 48 V DC buses, and ground-spike shunt efficiency.
12. Reference anchors: bone-dry wood/cured rubber (1e-11 to 1e-8 S/m); damp moss (1e-4 to 1e-2 S/m); Copper-Vein Moss dry mat (0.02 to 0.4 S/m); Brine-Weep Conduit Kelp (0.35 to 1.2 S/m); smelted copper MAT-04 (5.96e7 S/m).
13. pH_corrosivity (struct: pH in [0.0, 14.0], nbr_etch_pct_hr, viton_etch_pct_hr, metal_pit_mm_10hr)
14. Governs seal swelling, aluminum/steel pitting, copper PCB bridging, and acid-base neutralization matching.
15. Reference anchors: Vitriol Latex Creeper (pH 2.1 to 3.4, NBR +3.2%/hr, Viton +0.35%/hr); Sulfur-Skin Vent Lichen (pH 4.2); Pitch-Pine Resin / Gum-Seal Rubber Vine (pH 5.5 to 6.8, zero etch); limestone chalk buffer (pH 8.5 to 9.5 slurry).
16. viscosity_adhesion (struct: visc_class enum, tack_index in [0.0, 1.0], lube_wear_mult)
17. Distinguishes lubricants (lube_wear_mult <= 1.25), adhesives/binders (tack_index >= 0.6), and blade/lens fouling gums.
18. Reference anchors: SAL-01 PFPE grease (1.00x wear, -60 to +250 C); MAT-13 rendered lipid (1.25x wear, rancidifies 30 to 60 days); Pitch-Pine resin (high tack, +25% saw torque drag until solvent wipe).
19. volatility_ignition_C (struct: T_ign_C, dust_flash_flag, soot_k_factor)
20. Aligned directly with Lane G pyrolysis stages (180 C to 230 C outgassing; flaming T_ign 218 C to 440 C).
21. Reference anchors: Loom-Flax lint (218 C); Basalt Needle-Grass (225 C); Iron-Spore dry dust (235 C, dust_flash_flag = true); Pitch-Pine resin (248 C, 31.5 MJ/kg, heavy black soot); Ash-Glass (415 C).
22. dielectric_mana_impedance (struct: dielectric_kV_mm, alpha_dB_m, lambda_leak_tick, piezo_V_per_N, cap_uF_m3)
23. Direct interface to Lane B Rune VM.
24. Reference anchors: chalk (alpha = 18.0, lambda_leak = 0.14); charcoal ink (6.5, 0.04); Copper-Vein Moss powder (2.8, 0.019); Brine-Weep slurry (1.9); guild silver ink (0.9, 0.008); Piezo-Reed core (lambda_leak = 0.004, T_max = 210 C); Resonance-Chord Mycelium (alpha = 0.45, 180 to 220 uF/m^3); mana-quartz (0.08, 0.0002).
25. biocompatibility_toxicity (struct: toxin_idx in [0.0, 1.0], spore_foul_flag, human_kcal_kg, human_hydration_mL_kg)
26. Ignored by robot metabolism in Act 1, EXCEPT spore_foul_flag clogs radiators (-18% to -40% rejection) and toxin_idx governs Act 2+ human companion safety, medical bay assays, and quarantine flags (bio_quarantine_state per Lane G).
27. moisture_mc_pct (float >= 0.0, dry basis per Lane G)
   * MC = ((m_wet - m_dry) / m_dry) * 100%. Above MC_ext (25% grass, 30% wood, 35% resin), direct flame ignition is blocked and heat pins surface temp near 100 C until water evaporates (2.26 MJ/kg latent heat).
2.2 Deterministic Combinator Equations (Process Engine) [CORE]
Every experimentation or crafting attempt evaluates a single pure function:
CraftResult = evaluate_process(inputs[], mass_ratios[], process_mode, station_state, T_proc_C, duration_s)
Supported process_mode primitives (11 fixed modes): - GRIND: Particle size reduction (mortar, mill). Raises reactivity and surface area; flags dust_flash_flag hazard if T_ign <= 250 C near sparks. - MIX_COLD: Mechanical blending, wiping, lashing, or cold-press extraction. Zero thermal load; preserves heat-sensitive traits (luciferin, volatile elastomers). - HEAT_RENDER: Low-temp melt/render (70 C to 130 C). Separates lipids/waxes from solid tissue; drives off excess moisture below T_ign. - BOIL_LEACH: Aqueous extraction/detoxification (95 C to 105 C). Removes grit/water-soluble toxins, softens bast fibers, sterilizes mild pathogens. - DISTILL: Closed condenser fractionation (110 C to 260 C). Separates light volatile solvents (e.g., turpentine) from heavy binders (e.g., rosin). - ROAST_SMELT: High-temp reduction (450 C to 1,100 C, Tier 2 kiln/furnace). Reduces mineral oxides or Copper-Vein Moss / MAT-03 copper dust + charcoal into workable metal + slag. - SINTER: Thermal compaction of refractory/ceramic powders (950 C to 1,250 C, Tier 2 kiln). - NEUTRALIZE: Acid-base reaction checking abs(pH_weighted - 7.0). Generates exothermic delta-T proportional to molar acid-base delta, precipitating neutral salts or hardened elastomer gums. - CURE_COAT: Polymerization, drying, or resin sealing over substrates (MC drops to target equilibrium; upgrades IP moisture resistance). - CNC_MACHINE: Subtractive/additive mechanical fabrication (Tier 2 Fab Bay). Precision bounded by station calibration_jitter_mm. - RUNE_BIND: Integrating conductive, dielectric, or piezoelectric material into a Lane B circle substrate; runs immediate deterministic Rune VM pre-check (alpha, lambda_leak, T_max, G_max).
2.3 Deterministic 4-Outcome Resolution State Machine
Zero random roll tables. Outcomes resolve strictly by checking threshold intervals in priority order:
1. OUTCOME_HAZARD_FAIL (checked FIRST for safety realism):
2. Triggered if T_proc_C >= min(T_ign_C) - safety_margin in open O2 air with MC < MC_ext -> Flaming Ignition / Dust-Flash (burns batch to ash, emits HRR spike, EO/LiDAR smoke occlusion, 85+ dB pop if spore dust).
3. Triggered if abs(pH_A - pH_B) > 5.0 added rapidly uncooled -> Exothermic Boilover / Acid Plume (acidic vapor etches exposed IP54 seals, damages probe tip, produces pH 2 to 4 sludge).
4. Triggered if conductivity_S_m >= 0.05 wet slurry contacts uninsulated live bench lead -> Arc Short / Watchdog Trip (trips 48 V breaker, injects LFSR sensor jitter).
5. Triggered if spore_foul_flag == true agitated dry without Tier 3 cleanroom hood -> Spore Fouling Burst (radiator/intake delta-P spike +2.8 kPa/hr).
6. Epistemic Guarantee: Every hazard fail logs at least 1 hard boundary inequality in the player's Pod journal (e.g., T_ign_C <= 240 C, pH < 4.0).
7. OUTCOME_PARTIAL_IMPURE:
8. Triggered if inputs satisfy core compatibility, BUT process deviates outside optimal band (e.g., T_proc_C 15% to 35% off window, MC slightly elevated, ratio skewed 20% to 45%, or calibration_jitter_mm > 0.5 mm).
9. Result: Deterministic degraded item with purity_p scaled linearly from 0.45 to 0.84 (shorter durability, higher alpha attenuation, faster rancidity, or reduced yield fraction).
10. OUTCOME_BYPRODUCT:
11. Fires alongside SUCCESS or PARTIAL_IMPURE whenever conservation of mass splits fractions (e.g., pine sap distillation -> turpentine solvent + rosin binder; moss roast -> copper powder + refractory slag; lipid rendering -> clear grease + cracklings/char). Zero magic disappearance of excess mass.
12. OUTCOME_SUCCESS:
13. Triggered when all required property gates, mass ratios (within +/-15%), station tier, energy Wh, and thermal bounds match.
14. Result: Nominal item with purity_p in [0.85, 1.00]. Automatically promotes recipe status to VERIFIED_RECIPE in the Pod Guide index for one-click repeatable batching.
2.4 Robotic Assay and Trait-Discovery Log (Skyrim Alchemy Adaptation) [CORE]
Every material starts with 4 discrete high-level Trait Slots (UNKNOWN [conf: 0.00]) computed deterministically from its MaterialProps struct (for example: THERMAL_BARRIER, LOW_LEAK_DIELECTRIC, ACID_CORROSIVE, ALKALINE_BUFFER, HYDROPHOBIC_SEAL, CONDUCTIVE_TRACE, PIEZO_ACTIVE, BIOLUM_COLD, HIGH_LHV_FUEL, SPORE_HAZARD, EMULSIFIER_SOLVENT, HUMAN_NUTRITIVE).
Instead of eating raw monster guts, the player discovers traits via 6 Deterministic Robotic Assay Probes:
1. ASSAY_MASS_DENSITY (Tier 0+, Field Scale + Caliper)
2. Cost: 0 Wh (manual) or 0.5 Wh; 0 g consumed; 10 s.
3. Reveals: bulk density (kg/L), moisture_mc_pct estimate (+/-8%).
4. ASSAY_RESISTANCE_HV (Tier 0+, Multimeter / Megger Probe)
5. Cost: 2 Wh; 0 g consumed; 15 s.
6. Reveals: conductivity_S_m, dry dielectric standoff (kV/mm), basic CONDUCTIVE_TRACE / INSULATOR trait.
7. ASSAY_PH_CORROSION (Tier 1+, Strip / Sacrificial Foil Dip; consumable strip or wipe)
8. Cost: 5 Wh + 5 g sample consumed; 30 s.
9. Reveals: pH (+/-0.3), elastomer/metal etch tier, ACID_CORROSIVE / ALKALINE_BUFFER trait.
10. ASSAY_THERMAL_TG (Tier 1+, Controlled Hot-Plate Ramp with NTC Thermistor)
11. Cost: 25 to 60 Wh + 10 to 20 g destructive sample; 60 s.
12. Reveals: T_soft_C, T_max_C, T_ign_C, LHV_MJ_kg, dust_flash_flag, HIGH_LHV_FUEL / THERMAL_BARRIER trait.
13. ASSAY_MECHANICAL_STRESS (Tier 1+ Bench Vise / Tier 2 Tensile Jig)
14. Cost: 15 to 40 Wh + 15 g sample (destructively cracked/bent); 45 s.
15. Reveals: tensile_shear_MPa, hardness_HV, brittle/ductile curve, tool-wear rating.
16. ASSAY_MANA_RESONANCE (Tier 0+ with TOOL-14 Oscillograph; Tier 3 for precision phase)
17. Cost: 12 Wh (8 W probe draw); 0 g consumed (shielded test box mandatory above 50 mT-eq!); 30 s.
18. Reveals: alpha_dB_m, lambda_leak_tick, piezo_V_per_N, cap_uF_m3, PIEZO_ACTIVE / LOW_LEAK_DIELECTRIC trait.
Bonus: Tier 3 Medical/Diagnostic Bay Assay adds ASSAY_BIO_TOXIN (microscopy + centrifuge, 40 Wh, 5 g sample, 120 s), which reveals exact toxin_idx, bio_quarantine_state risk, and human_kcal_kg for Act 2+ safety without risking human poisoning.
Cross-Material Synergy Rule (Skyrim-Style Payoff): - Combining two unassayed items that share a hidden matching trait inside evaluate_process() reveals that shared trait at [conf: 1.00] on BOTH items simultaneously even before buying a full bench assay.
3. The 4 Recipe-Discovery Paths (No Human Needed in Act 1)
Path 1: Empirical Experimentation [CORE]
* Mechanism: Free-form combination of harvested mob parts, flora parts, minerals, and salvage using Section 2's combinator + 6 assay probes.
* Player Guidance (Zero NPC / Zero LLM): Datacenter Pod runs Terraria-style relational queries over verified traits (e.g., query ALKALINE_BUFFER when looking for a counter to Vitriol Latex, or query CONDUCTIVE_TRACE when out of MAT-04 copper wire).
* Act Availability: Act 1 Start (Zone 0 onward).
Path 2: Precursor and Mission Scanning [CORE]
* Mechanism: Subnautica-style optical/LiDAR/telemetry blueprint extraction from scattered Mars skycranes, drop capsules, heavy lander wrecks, and SAL-14 predecessor black-boxes (Lane M).
* Degraded Archive Twist: Some scans return partial checksummed blueprints (e.g., missing temperature window or fastener torque spec), resolvable either by finding a matching sister capsule OR running Path 1 empirical verification at the bench.
* Act Availability: Act 1 Start (Zone 0 Pod) through Act 3 (Zone 7 orbital debris streak).
Path 3: Location-Unlocked Human-Authored Recipes [CORE]
* Mechanism: Physical archival artifacts discovered inside abandoned or ruined spaces: Zone 2 overgrown hamlet kitchens, apothecaries, potter's kilns, dye vats, and bakeries; Zone 3 conduit mason workshops; Zone 5/6 shrines and guild halls.
* Act 1 Tone & Forensic Recency Cue (Zero Over-Engineered Translation Minigame): At first glance, overgrown workshops and silent ruins feel like the remains of vanished "ancient beings." Simple physical clues (shallow dust, mild oxidation, still-legible notes, non-fossilized wood/leather/paper) show the builders disappeared relatively recently (months, years, or a few decades ago, not millennia). Finding a readable recipe card unlocks it directly without forcing an over-engineered "SI translation minigame" on top of normal crafting and recipe discovery.
* Strict Act 1 Zero-Human-Contact Preservation: Reading an old recipe card, carved clay kiln board, or stained kitchen ledger does NOT introduce any live human or sapient contact. It is pure environmental discovery.
* Dual-Use Architecture (Solving Human-Body Authorship for a Robot Player):
* As-Is Mode (Human Target): Preserves exact artisanal steps written for human digestion, warmth, or healing (e.g., boiling grit out of B-01 flank meat, steeping Clear-Bark willow tea, fermenting sourdough mash). Zero direct robotic consumption value in Act 1, massive Act 2+ social, medical, trade, and morale leverage once humans enter the story (connecting Lane E civic trust and earth_teaching_balance).
* Robotic Substitution / Adaptation Mode: Every human-authored recipe decomposes into generic unit operations (BOIL, FILTER, FERMENT, RENDER, CALCINE) in the Pod archive. Once the player assays local mob/flora substitutes with matching properties, the recipe unlocks an immediate Act 1 robotic utility branch (examples: kitchen fat-skimming -> chassis bearing grease; apothecary willow tannin wash -> mild acid-buffer rinse; bakery yeast mash -> distilled ethanol lens solvent; kiln slip recipe -> refractory crucible sealant).
Path 4: Rune-Circle Hybridization [CORE]
* Mechanism: Integrating assayed conductive, dielectric, or piezoelectric mob and flora parts directly into Lane B physical circle substrates (RUNE-01 to RUNE-10), tested safely inside the Pod's deterministic Rune VM pre-bench simulator before field deployment.
* Quantitative Gate: Substituted medium must satisfy T_sub < T_max, alpha_dB_m within link power budget, and lambda_leak_tick low enough to hold latch state across required execution ticks (10 ms base clock).
* Discovery Ladder Sync: Tracks Lane B Stages 1 to 5 ([conf: 0.00] to [conf: 1.00]). Early Act 1 supports exact recipe copies and resin-weatherproofed chalk; late Act 1/2/3 unlocks piezo reed latches, copper-moss inks, and harmonic filament dampeners.
4. Station and Upgrade Tier Ladder
Aligned strictly with Lane M precursor hardware mass/power budgets and Valheim-style modular outpost upgrades.
4.1 Tier 0: Field Kit (Mobile / Unanchored) [CORE]
* Hardware: Chassis manipulators + TOOL-01..05 (wrench, pry-bar, scalpel, shears, air blowdown) + TOOL-14 oscillograph + chalk/mortar pouch.
* Power & Thermal Load: 0 to 20 W (drawn from Prime Body pack; 0 to 20 Wh per task).
* Bench Condition: Open air (cleanroom_class = NONE, full dust/spore fouling, rain washes out chalk/powders, faraday_dB = 0 unless inside paused chassis shell).
* Unlocked Processes: GRIND (coarse), MIX_COLD, basic field lashing/bolt-on ARM-02, ASSAY_MASS_DENSITY, ASSAY_RESISTANCE_HV, ASSAY_MANA_RESONANCE (coarse).
* Maintenance / Repair (Valheim Rule): Field dust blowdown and bolt tightening cost 0 spare ingots (uses time + air burst).
4.2 Tier 1: Rover / Camp Bench (Deployable Outpost) [CORE]
* Hardware: Fold-out workbench + electric hot plate / camp hearth + mechanical screw press + glass distillation condenser + mortar/sieve set.
* Power & Thermal Load: 50 to 400 W (supported by Zone 0 MMRTG 110 W + buffer battery, damaged ROSA wing, or parked rover bus). Batch cost typically 15 to 120 Wh.
* Modular Upgrades (Valheim-Style Add-Ons):
* Canvas / Tarp Windbreak: Halves drying loss and prevents rain washout.
* Carbon/Reed Pre-Screen Hood: Cuts spore/soot fouling by -30%.
* Calibration Vise & Jig: Tightens bench tolerances to +/-0.3 mm; unlocks ASSAY_MECHANICAL_STRESS.
* Copper Grounding Bus (TOOL-12): Shunts 65% capacitive bleed during wet/mana assays.
* Unlocked Processes: HEAT_RENDER, BOIL_LEACH, DISTILL, NEUTRALIZE, CURE_COAT, ASSAY_PH_CORROSION, ASSAY_THERMAL_TG.
* Zero-Cost Routine Repair: Sharpening steel blades/shears, cleaning resin-gummed saws with solvent wipe, and clearing clogged filter mesh.
4.3 Tier 2: Salvaged Mars Fabrication Bay (Zone 3 Forward Base or Disassembled Modules) [CORE]
* Hardware (Per Lane M Section 3.2, 2,400 kg total skid split into removable modules):
* CNC Mill (650 kg)
* Wire-EDM (420 kg)
* Metal DMLS Printer (580 kg)
* Sintering Kiln (220 kg, up to 1,100 C+, pairable with MOXIE 800 C stack as furnace helper)
* Tooling & metal powder drums (530 kg)
* Power & Thermal Load: 2.5 to 12 kWe peak (CANNOT run on Zone 0 MMRTG alone! Requires Lane M Kilopower 10 kWe, FSP 40 kWe, or large charged UN 38.3 battery banks dumping burst power). Batch cost typically 250 to 4,500 Wh.
* Bench Condition: Enclosed bay with forced-air radiator cooling; requires active heat rejection to prevent thermal trip during continuous DMLS/kiln cycles.
* Unlocked Processes: ROAST_SMELT (copper dust, magnetite/oxide reduction), SINTER (MAT-18 refractory bricks, ceramic dies), CNC_MACHINE (brackets, pins, spur gears, tool shanks, heatsink fins, nozzle tips).
* Byproducts: Metal swarf (recyclable at 85% efficiency), kiln slag, CO2/CO exhaust requiring venting.
4.4 Tier 3: Hybrid Bio / Chem / Rune Bench (Act 2/3 Integrated Cleanroom) [CORE / OPT]
* Hardware: Integration of Lane M Airlock/Suitport Positive-Pressure Cleanroom (150 to 400 W), Medical & Diagnostic Bay (autoclave, centrifuge, lab-on-a-chip, 250 to 800 W), ECLSS 98% Purified Water Tap, Capsule 14 Sealed Hydroponics/Fermentation Interface (quarantine-locked), and Lane B Pre-Bench Rune VM Simulator (Pod-linked, Faraday >85 dB vault).
* Power & Thermal Load: 600 to 2,200 W continuous active suite; typical batch 80 to 600 Wh.
* Bench Condition: cleanroom_class = ISO-7 (zero spore fouling), faraday_dB > 85 dB (zero ambient bit-flips during compilation), bio_quarantine_state stays strictly at AIRLOCK_CULTURED (State 1) per Lane G.
* Unlocked Processes: Precision RUNE_BIND with harmonic filaments/piezo crystals, ASSAY_BIO_TOXIN, sterile medical/antiseptic decoctions, high-purity solvent distillation, quarantine-safe Earth yeast/algae fermentation, and Act 3 RUNE-10 threat-core dampener assembly.
4.5 Strict Non-Fabricable Bottleneck Firewall [CORE]
Preserving the Bookworm / Dr. Stone hardware fragility rule across Lanes A, F, and M, NO station tier (0 through 3) can print, brew, or substitute away these 8 finite salvage classes: 1. SAL-01: PFPE / Braycote aerospace grease (local lipid oils cap at 1.25x wear and rancidify). 2. SAL-02: Harmonic-drive flexsplines and matched precision ceramic bearing balls. 3. SAL-03: UN 38.3 matched Li-ion cells and polymer separators (bio-electrolyte gel only patches degraded cells with -5% to -15% cycle life). 4. SAL-04: Optical-grade crown/flint/quartz glass lenses (silica ash polishes lenses, cannot cast defect-free optics). 5. SAL-05: Vulcanized IP67 Viton/PTFE chemical seals (natural rubber patches reach IP54/IP65 only and fail faster in acid). 6. SAL-06: Neodymium rare-earth magnet nodes. 7. SAL-07: Silicon wafers, CPUs, ASICs, and rad-hard MRAM/NAND chips. 8. Precision-insulated high-temp magnet wire (DIY drawn MAT-04 handles field buses and Faraday mesh, not compact multi-layer BLDC actuator stator coils without thermal risk).
4.6 Gated SAL-07 Hybrid Fallback & Offload Tiers (v3, DT-DISC-SILICON-02, partial DT-DISC-SILICON-03)
SAL-07 continues to forbid fabricating replacement Mars-grade silicon wafers, CPUs, ASICs, or rad-hard MRAM/NAND chips across Tiers 0 through 3. However, to prevent an unplayable hard cliff when finite Mars-origin electronics hit fault or P/E exhaustion thresholds, hybrid mineral-refined rune-lattice co-processors unlock strictly behind an explicit silicon-degradation gate (silicon_fault_ratio >= 0.15 OR nand_pe_wear >= 0.80 OR mram_retention_days < 30). All quantitative fallback ratios below are marked [Owner Determination, DT-DISC-SILICON-02] pending cross-lane alignment with Lanes A and B.
Fallback Tier
	Crafting Substrate & Energy Cost
	Throughput (DMIPS)
	Volatile / Latch RAM
	Pct of RAD750 (435 DMIPS)
	Pct of HPSC1000 (26K DMIPS)
	Hard Limit / Failure Mode
 
	Tier 1 Piezo-Quartz Latch Array (10 cm^3)
	R-19 piezo pad + refined quartz + copper-moss bus (85 Wh)
	0.008
	64 B
	0.0018%
	0.000031%
	Watchdog, beacon, and simple relay logic only; drifts under >50 mT-eq unshielded flux
	Tier 2 Rune-Opto Relay Bus (100 cm^3)
	Faceted mana-quartz + MAT-04 drawn Cu + R-17 ink (420 Wh)
	0.15
	4,096 B
	0.0345%
	0.000577%
	Offloads telemetry ring buffering and assay state machines; 1.8x thermal derate if Faraday mesh bypassed
	Tier 3 Hybrid Bio-Quartz Lattice (1,000 cm^3)
	Cleanroom-grown quartz lattice + brine electrolyte + silver ink (2,100 Wh)
	2.5
	262,144 B
	0.5747%
	0.009615%
	Supports degraded autonomous survival loop and Zone 7B beacon decode; zero replacement for native HPSC1000 2 TOPS INT8 vision
	Firewall Invariant: Hybrid offload tiers NEVER grant zero-scarcity upgrades, NEVER substitute for native RAD750/HPSC1000 burst compute, and require continuous mineral-refining upkeep (quartz re-doping every 200 active cycles). Salvaging intact SAL-07 modules from Zones 1 to 6M remains strictly superior on energy-per-op and density.
5. Worked Recipes and Mob/Flora Experiments (22 Complete Entries)
All recipes use exact IDs from Lane F (MAT-, SAL-, TOOL-, ARM-, RUNE-, CON-, B-) and species names from Lane G.
Category A: Tools and Structural Hardware (3 Recipes)
R-01: Silt-Back Composite Fairing Plate (ARM-02) [CORE]
* Discovery Path: Path 1 (Empirical) OR Path 2 (Pod improvised fairing note)
* Station Tier: Tier 0 (Field Kit) or Tier 1 (cleaner bolt alignment)
* Inputs: 1x MAT-15 Silicate Carapace Plate (6.5 kg, clean pry B-01) + 4x mixed Ti/steel bolts & bracket scraps (0.4 kg) + 0.1 L MAT-12 resin bed (optional damper)
* Process & Load: MIX_COLD (bolt/strap mount); 5 Wh (driver); 120 s
* Success Output: ARM-02 (6.5 kg external plate; 295 J straight-on, 416 J at 45 deg oblique; thermal barrier + dielectric; +0.8 mm calibration wobble)
* Partial/Impure & Byproduct: Shattered B-01 carapace (from pneumatic strike) yields 55% patched mosaic plate (210 J rated, +1.4 mm wobble) + 0.4 kg silicate grit byproduct
* Failure Hazard: Over-torquing dry bolts cracks carapace edge cleanly, dropping mount stiffness by 30% (ASSAY_MECHANICAL_STRESS limit learned)
* Robotic Utility (Act 1+): High. Cheap renewable dorsal/flank kinetic and thermal armor
* Human Utility (Act 2+): Mountable as heavy pack-cart splash/shield panel
R-02: Serrated Chitin Field Cutter Tip [OPT]
* Discovery Path: Path 1 (Empirical)
* Station Tier: Tier 2 (CNC shank pin) or Tier 1 (lash prototype)
* Inputs: 1x B-10 Spore-Mantis chitin scythe blade (0.9 kg, clean joint shear) + 0.4 kg MAT-05 alloy shank + 0.2 kg MAT-10 sinew lash OR 2x steel dowel pins
* Process & Load: CNC_MACHINE (Tier 2) or MIX_COLD (Tier 1); 180 Wh (CNC) / 0 Wh (manual); 240 s
* Success Output: Field harvesting cutter head (+40% durability vs. mild steel against tough vines/bark; still dulls quickly on Ash-Glass phytoliths)
* Partial/Impure & Byproduct: Lashed Tier 1 prototype slips after 25 heavy cuts (+0.1 mm play); yields 0.05 kg chitin trimmings
* Failure Hazard: Cutting silica reeds above 700 HV snaps brittle chitin tip cleanly (sharp flying shard risk to exposed lenses)
* Robotic Utility (Act 1+): Extends TOOL-04 shear life without draining finite mission blade stock
* Human Utility (Act 2+): Tradeable high-efficiency brush sickle for Zone 6 terrace harvesting
R-03: Refined Copper Wire Draw Batch (MAT-04 Renewable Branch) [CORE]
* Discovery Path: Path 1 (Empirical) + Path 2 (Fab Bay draw-plate spec)
* Station Tier: Tier 2 (Sintering Kiln + draw die)
* Inputs: 6x MAT-03 Copper-Mite dust (90 g) OR 8.0 kg dry Copper-Vein Moss (~120 g Cu-oxide equiv) + 0.8 kg charcoal (Pitch-Pine / reed) + 0.1 kg alkali ash flux (Wire-Tuft Scrub)
* Process & Load: ROAST_SMELT at 1,085 C (Cu melting point) + wire draw die; 1,800 Wh; 900 s
* Success Output: ~1.0 m equiv drawn low-purity copper wire (scaled to 0.85 kg MAT-04 spool per ~10 batches; 48 V DC bus & Faraday mesh repair grade)
* Partial/Impure & Byproduct: Under-temperature roast (<980 C) leaves brittle sintered sponge (high resistance, +25% heat loss) + 0.6 kg glassy slag byproduct
* Failure Hazard: Unvented indoor smelt builds CO gas + >65 C bench thermal throttle; blowing moisture into molten Cu causes steam splatter
* Robotic Utility (Act 1+): Essential renewable patch wire countering B-05 Copper-Mite grazing
* Human Utility (Act 2+): High-value barter metal with Zone 6 guild smiths
Category B: Armor Patches and Dielectric Wraps (3 Recipes)
R-04: Dielectric Pulse-Ray Boot Gaiter (ARM-04) [OPT]
* Discovery Path: Path 1 (Empirical)
* Station Tier: Tier 1 (Camp Bench)
* Inputs: 0.9 kg B-18 Pulse-Ray dielectric dermis + 0.15 L Gum-Seal Rubber Vine coagulated latex (or MAT-12 seam seal) + 0.2 kg MAT-10 cordage
* Process & Load: CURE_COAT at 45 C dry air; 40 Wh; 300 s cure
* Success Output: ARM-04 set (0.9 kg, 30 days wet immersion, insulates 650 V to 1,000 V aquatic pulses from B-18 eels)
* Partial/Impure & Byproduct: Curing above 25% MC leaves pinhole moisture seams (insulation drops to 280 V rating) + trimmed rubber edge scraps
* Failure Hazard: Heating dermis above 110 C shrinks and cracks dielectric film irreversibly
* Robotic Utility (Act 1+): Eliminates B-18 water short-circuit brownouts in flooded Z3/Z5 crossings
* Human Utility (Act 2+): Waterproof insulated fishing/salvage waders
R-05: Field-Improvised Faraday Umbrella Shield (ARM-03) [OPT]
* Discovery Path: Path 1 (Empirical) + Path 2 (Pod EMI shielding manual)
* Station Tier: Tier 1 (Camp Bench)
* Inputs: 2.0 kg MAT-09 seasoned timber frame + 1.5 kg MAT-04 copper wire mesh (or double-layer SAL-10 foil scrap) + 0.1 kg MAT-12 resin + grounding clip (TOOL-12)
* Process & Load: MIX_COLD + CURE_COAT frame; 30 Wh; 360 s
* Success Output: ARM-03 (3.8 kg mast/arm clamp; blocks 80 J blunt; adds +18 dB EMI shielding in high-noise zones!)
* Partial/Impure & Byproduct: Loose mesh weave gaps (>15 mm) drop shielding from +18 dB down to +7 dB above 1 GHz
* Failure Hazard: Uninsulated contact between live 48 V chassis lead and umbrella frame arcs cleanly during storm transients
* Robotic Utility (Act 1+): Extends vented-chassis thermal margin inside Zone 3 EMI vaults without full Faraday shell heat trapping
* Human Utility (Act 2+): Rain shield and novelty anti-mana ward prototype for Academy scholars
R-06: Acid-Hardened Hose Sleeve [CORE]
* Discovery Path: Path 1 (Empirical, classic Skyrim/BotW pH discovery payoff!)
* Station Tier: Tier 1 (Camp Bench, ceramic/glass vessel mandatory)
* Inputs: 0.6 L Vitriol Latex Creeper raw corrosive sap (pH 2.1 to 3.4) + 0.25 kg crushed limestone chalk (RUNE-05 / Z3 lime dust, pH 9.0) + 0.1 kg Loom-Flax / Swamp-Cord liner
* Process & Load: NEUTRALIZE (slow staged pour) -> CURE_COAT; 35 Wh; 420 s
* Success Output: Acid-resistant elastomer hose/cable sleeve (0.7 kg; cuts Vitriol/sulfur seal corrosion rate by 70% vs. bare IP54 NBR!)
* Partial/Impure & Byproduct: Under-neutralized batch (pH < 5.0) still slowly etches mild steel clips (+0.02 mm/10 hr) + white calcium-salt crust byproduct
* Failure Hazard: Dumping dry chalk all at once causes violent exothermic CO2 foam boilover (pH 2.8 splash etches unsealed bench gaskets at +3.2%/hr!)
* Robotic Utility (Act 1+): Critical Zone 4 sulfur-gorge gasket protection when SAL-05 Viton kits run low
* Human Utility (Act 2+): Chemical-resistant apothecary gloves and dye-vat apron strips
Category C: Lubricants, Sealants, and Solvents (4 Recipes)
R-07: Rendered Silt-Back Bearing Grease (MAT-13) [CORE]
* Discovery Path: Path 1 (Empirical)
* Station Tier: Tier 1 (Camp Bench hot plate)
* Inputs: 1.2 L raw B-01 Silt-Back lipid sac (clean blade harvest) + 0.05 kg fine ash/chalk clarifier
* Process & Load: HEAT_RENDER at 95 C to 110 C; 85 Wh; 480 s
* Success Output: 1.0 L MAT-13 (0.9 kg; 1.25x wear rate vs. OEM PFPE SAL-01; keeps bearings from dry-galling 30 to 60 days sealed)
* Partial/Impure & Byproduct: Rendering with residual water/grit produces emulsified sludge (1.55x wear!) + 0.18 kg crisp organic residue/grit cake
* Failure Hazard: Heating above 210 C reaches smoke/flash point, emitting dense oil soot that fouls nearby EO optics (-25% clarity)
* Robotic Utility (Act 1+): Essential emergency bearing buffer preserving finite SAL-01 PFPE drums
* Human Utility (Act 2+): Boot waterproofing tallow and lamp-oil stock
R-08: High-Temp Vent-Stalker Cold Grease [OPT]
* Discovery Path: Path 1 (Empirical)
* Station Tier: Tier 1 (Camp Bench)
* Inputs: 0.5 L B-08 Vent-Stalker fat + 0.08 kg MAT-08 crystalline sulfur powder (EP extreme-pressure additive!)
* Process & Load: HEAT_RENDER at 115 C -> MIX_COLD sulfur whip; 70 Wh; 360 s
* Success Output: 0.52 L sulfurized extreme-pressure grease (1.15x wear vs. PFPE; resists cold thickening down to -10 C)
* Partial/Impure & Byproduct: Un-sieved sulfur chunks score bearing races (+1.8% wear/100 km)
* Failure Hazard: Exceeding 160 C ignites sulfurized vapor, releasing choking blue SO2 flame (seal-etching hazard + respiratory warning for Act 2+ humans)
* Robotic Utility (Act 1+): Higher-load substitute for hip/knee joints under 1.0 g gravity thermal spikes
* Human Utility (Act 2+): Cart-axle heavy grease for Zone 6 limestone roads
R-09: Distilled Turpentine Lens Solvent and Rosin Binder [CORE]
* Discovery Path: Path 1 (Empirical) + Path 2 (CON-09 cleaning note)
* Station Tier: Tier 1 (Camp Bench + glass distillation condenser)
* Inputs: 1.0 L crude Pitch-Pine Resin Cedar sap + 0.2 L clean water (steam assist)
* Process & Load: DISTILL at 155 C to 175 C (vapor trap); 160 Wh; 600 s
* Success Output: 0.35 L light turpentine solvent (crafts 5x CON-09 lens-wipe packs clearing sticky resin/latex soot!)
* Partial/Impure & Byproduct: Mandatory dual-fraction Byproduct: 0.58 kg hard Rosin Binder (MAT-12 feedstock for waterproof Lane B chalk & sealants!)
* Failure Hazard: Condenser leak sprays flammable 160 C turpentine vapor (T_ign = 248 C, thick black soot fire inside 1 s of spark!)
* Robotic Utility (Act 1+): Solves Zone 2/5 optical & radiator resin fouling (cannot be cleared with compressed air!)
* Human Utility (Act 2+): Painting varnish, bowstring wax, and apothecary wood-seal
R-10: Field IP-Patch Sealant (CON-10) [CORE]
* Discovery Path: Path 1 (Empirical)
* Station Tier: Tier 0 (cold mash) or Tier 1 (smooth heated blend)
* Inputs: 0.25 L MAT-12 distilled rosin/resin + 0.15 L B-06 Silica-Weevil sap-gum elastomer + 0.05 kg B-06 chitin dust filler
* Process & Load: MIX_COLD (Tier 0) or HEAT_RENDER 75 C (Tier 1); 25 Wh; 180 s
* Success Output: CON-10 (0.4 kg kit; temporarily restores +1 IP rating tier for 48 hr on cracked gaskets/grommets)
* Partial/Impure & Byproduct: Skipping chitin filler leaves tacky slow-cure putty (lasts only 18 hr before oozing)
* Failure Hazard: Uncapped air exposure solidifies entire kit solid in 36 hr (wasted charge)
* Robotic Utility (Act 1+): Rapid emergency ingress seal after B-06 chewing or storm puncture
* Human Utility (Act 2+): Boat-hull caulk and ceramic jar lid cement
Category D: Baits, Lures, and Repellents (3 Recipes)
R-11: Sulfur-Resin Seal Repellent Wipe (CON-07) [CORE]
* Discovery Path: Path 1 (Empirical)
* Station Tier: Tier 1 (Camp Bench)
* Inputs: 0.15 kg MAT-08 crystalline sulfur + 0.15 L MAT-12 resin + 0.05 kg dry rag/flax strip
* Process & Load: HEAT_RENDER 85 C -> CURE_COAT strips; 30 Wh; 150 s
* Success Output: CON-07 (0.2 kg; 72 hr non-conductive seal barrier repelling B-06 Silica-Weevils)
* Partial/Impure & Byproduct: Uneven coating drops effective duration to 24 hr
* Failure Hazard: Sulfur dust near open flame emits SO2 plume (corrosive + toxic to Act 2+ allies)
* Robotic Utility (Act 1+): Protects finite SAL-05 Viton seals at Zone 0/1 parking pads (note B-06 counter-adapts after 3 cycles!)
* Human Utility (Act 2+): Livestock tick/parasite barn border rub
R-12: Wet Algae Mineral Lure Brick (CON-01) [CORE]
* Discovery Path: Path 1 (Empirical, ecological food-web cue from Lane G!)
* Station Tier: Tier 0 (Field Kit)
* Inputs: 0.4 kg Silt-Mat Cyanocrust wet scrape + 0.1 kg MAT-01 crushed basalt grit + pinch alkali ash
* Process & Load: MIX_COLD compression mold; 0 Wh; 60 s
* Success Output: CON-01 (0.5 kg brick; draws B-01 Silt-Back Beetles 6 m off-axis to clear blocked washes/ramps)
* Partial/Impure & Byproduct: Dried-out crust (<15% MC) loses olfactory draw (radius drops 6 m -> 1.5 m)
* Failure Hazard: Spoils in 48 hr above 20 C (emits sour fermentation slime attracting pests)
* Robotic Utility (Act 1+): Non-lethal stealth path-clearing without expending breaker blows or alerting packs
* Human Utility (Act 2+): Compost starter or aquaculture feed cake
R-13: Cold Luciferin Marker Gel (CON-08) [OPT]
* Discovery Path: Path 1 (Empirical)
* Station Tier: Tier 1 (Camp Bench, dark/cool shade)
* Inputs: 0.18 L B-24 Lumen-Jelly gel OR 0.35 kg Pale-Lantern Cave Mycelium + 0.05 L weak sugar/yeast broth stabilizer (optional longevity)
* Process & Load: MIX_COLD gentle scoop + glass dark-capped vial; 0 Wh; 120 s
* Success Output: CON-08 (0.3 kg; 36 hr at 45 lm cold 505 nm green-cyan glow, 0 W battery draw, 0 dB hum, zero IR thermal signature)
* Partial/Impure & Byproduct: Crushed rough harvest kills enzymatic glow inside 15 min (useless clear goo)
* Failure Hazard: Direct sunlight >200 W/m^2 bleaches glow irreversibly in 20 min; popping live B-24 gas sac near spark ignites flammable gas puff!
* Robotic Utility (Act 1+): Silent draft/path marking inside Zone 3 vaults without attracting thermal Vent-Stalkers
* Human Utility (Act 2+): Safe mine/cellar lantern with zero open flame or CO buildup
Category E: Thermal, Fire, and Countermeasure Reagents (3 Recipes)
R-14: Oily Smoke Pot, LiDAR Blind (CON-05) [CORE]
* Discovery Path: Path 1 (Empirical) + Path 2 (Pod concealment note)
* Station Tier: Tier 1 (Camp Bench)
* Inputs: 0.35 L MAT-13 lipid oil + 0.15 kg MAT-08 sulfur + 0.1 kg Swamp-Cord / Basalt Needle-Grass wick + tin can casing
* Process & Load: MIX_COLD pack -> CURE_COAT seal lid; 0 Wh; 120 s
* Success Output: CON-05 (0.6 kg; burns 120 s producing dense 8 m smoke cloud; Beer-Lambert attenuation blinds EO/LiDAR lock on B-26 / BOSS-05!)
* Partial/Impure & Byproduct: Wet wick (MC > 25%) stalls at Stage 1 white smoke (only 50% LiDAR occlusion)
* Failure Hazard: Accidental ignition indoors clogs radiator fins (-30%/hr dissipation) and forces 65 C compute throttle
* Robotic Utility (Act 1+): Tactical optical/LiDAR screen against armed autonomous sentinels
* Human Utility (Act 2+): Daytime rescue signal flare or insect smudge pot
R-15: Iron-Spore Flash-Smudge Pellet [OPT]
* Discovery Path: Path 1 (Empirical, emergent dust-explosion lesson!)
* Station Tier: Tier 1 (Camp Bench, NO open spark!)
* Inputs: 0.25 kg dried Iron-Spore Shelf Fungus powder (MC < 10%) + 0.1 kg fine Basalt Needle-Grass tinder + 0.05 L pine resin wax coat
* Process & Load: GRIND (dry fine) + MIX_COLD pellet press; 10 Wh; 180 s
* Success Output: 2x Dual-mode pellets (dry crush-burst + spark -> instant 85 dB dust-flash pop + 4 m blinding spore cloud for 40 s; dampened -> slow smolder marker)
* Partial/Impure & Byproduct: Grinding above 18% MC clumps into harmless heavy soot biscuit
* Failure Hazard: Dust-Flash Detonation (T_ign = 235 C, dust_flash_flag = true) if ground near hot plate or chalk-rune spark; scorches bench & triggers +4.5%/hr filter fouling!
* Robotic Utility (Act 1+): Distraction/escape flashbang and radiator-clogging trap against pursuing chassis
* Human Utility (Act 2+): Signal puff or pest-clearing burrow smudge
R-16: Saltpeter-Carbon Igniter Charge [OPT]
* Discovery Path: Path 1 (Empirical) + Path 3 (ruined mason/quarry blasting note)
* Station Tier: Tier 2 (or Tier 1 carefully shielded)
* Inputs: 0.35 kg MAT-17 Cliff-Screamer nitrate guano (leached/crystallized) + 0.08 kg dry reed charcoal + 0.07 kg MAT-08 sulfur
* Process & Load: BOIL_LEACH (purify nitrate) -> dry -> GRIND separately -> MIX_COLD dampened paste; 120 Wh; 600 s
* Success Output: 0.45 kg slow-burn thermal lance primer / quarry breaker charge (high-energy ignition booster for clearing rockfalls or controlled invasive-weed firebreaks)
* Partial/Impure & Byproduct: Poorly leached nitrate produces weak sputtering fizz + 0.12 kg brown organic cake
* Failure Hazard: Dry grinding nitrate + sulfur + charcoal together triggers premature friction/spark deflagration (destroys bench, 95+ dB aggro flare!)
* Robotic Utility (Act 1+): Ignites damp backfire strips cleanly and primes controlled containment burns (Lane G Section 3.4)
* Human Utility (Act 2+): Quarry clearing and signal rocket propellants
Category F: Rune Inks, Substrates, and Capacitors (3 Recipes)
R-17: Weatherproof Resin-Chalk and Copper-Moss Conductive Ink (RUNE-06 Variant) [CORE]
* Discovery Path: Path 4 (Rune-Circle Hybridization) + Path 1 (Empirical)
* Station Tier: Tier 1 (Camp Bench)
* Inputs: 0.06 kg roasted Copper-Vein Moss powder (or 3x MAT-03 dust) + 0.04 kg fine charcoal + 0.08 L MAT-12 rosin binder + 0.02 L turpentine/water carrier
* Process & Load: GRIND + MIX_COLD -> RUNE_BIND VM check; 25 Wh; 240 s
* Success Output: 0.12 L RUNE-06 renewable conductive ink (alpha = 2.8 dB/m, lambda_leak = 0.019/tick, T_max = 310 C; +40% fog humidity resistance vs. bare chalk!)
* Partial/Impure & Byproduct: High charcoal ratio (>50%) raises alpha to 6.5 dB/m and lowers T_max to 180 C (scorches parchment!)
* Failure Hazard: Applying live current before solvent dries shorts adjacent rings via ionic film (RUNE_ERR_OPEN_LOOP or arc pop)
* Robotic Utility (Act 1+): Renewable high-durability ink bridging Zone 1 chalk up toward guild silver (alpha = 0.9 dB/m)
* Human Utility (Act 2+): High-value trade ink for Zone 6 Academy scribes
R-18: Brine-Weep Basalt Channel Electrolyte [CORE]
* Discovery Path: Path 4 (Rune-Circle Hybridization) + Path 2 (Zone 3 ruin scan)
* Station Tier: Tier 0/1 (etched basalt trough)
* Inputs: 1.5 kg Brine-Weep Conduit Kelp wet ribbon + carved MAT-01 basalt stone channel
* Process & Load: MIX_COLD crush/press slurry -> pour groove -> RUNE_BIND check; 10 Wh; 180 s
* Success Output: Organic electrolyte rune channel (alpha = 1.9 dB/m, superior to plain brine 2.2 dB/m; high ionic sigma = 0.35 to 1.2 S/m; boosts ground-spike efficiency to 82%)
* Partial/Impure & Byproduct: Drying below 40% MC cracks crust, breaking continuity
* Failure Hazard: Boils away violently at T_max = 97 C (RUNE_ERR_THERMAL_OPEN); wet splash onto unsealed 48 V ankle harness shorts motors within 10 to 30 s!
* Robotic Utility (Act 1+): Stationary Act 1 late vault power/ward conduit with renewable filler
* Human Utility (Act 2+): Village well-heater and forge-perimeter alarm channel maintenance
R-19: Bio-Piezo Latch and Harmonic Dampener Pad [CORE]
* Discovery Path: Path 4 (Rune-Circle Hybridization) + Path 2/1
* Station Tier: Tier 3 (Hybrid Bio/Chem/Rune Bench, Faraday >85 dB mandatory)
* Inputs: 0.4 kg Quartz-Vein Piezo Reed pith OR 0.8 kg RUNE-07 B-02 antler tine + 0.5 kg Resonance-Chord Mycelium (or B-23 RUNE-10 filament shard) + SAL-10 Faraday tin sleeve
* Process & Load: CURE_COAT (dry to 12% MC) -> RUNE_BIND Rune VM sim verify; 220 Wh; 540 s
* Success Output: Organic capacitor/latch module (lambda_leak = 0.004/tick, cap = 180 to 220 uF/m^3, alpha = 0.45 dB/m, T_max = 210 to 340 C; stabilizes high-flux Act 3 harmonic circuits!)
* Partial/Impure & Byproduct: Leaving outside Faraday tin drops alignment 10%/day
* Failure Hazard: Active harvest/bind unshielded injects +0.06 bit-flips/s, attracts B-23 Harmonic Weavers within 45 m, and chars with violet ozone crackle at 330 C
* Robotic Utility (Act 1+/3): Endgame stabilizer for BOSS-06 shutdown and zero-Wh Piezo-Mana Harvest trickle circuits
* Human Utility (Act 2+): Stabilizes Academy master ward scrolls without consuming rare faceted mana-quartz
Category G: Location-Unlocked Human-Authored Recipes (3 Recipes)
R-20: Ruined-Kitchen Boiled Silt-Back Flank Broth (CON-11) [CORE]
* Discovery Path: Path 3 (Location-Unlocked, Zone 2 overgrown hamlet kitchen ledger, zero live humans)
* Station Tier: Tier 1 (Camp Bench boiler)
* Inputs: 2.4 kg B-01 Silt-Back flank meat + 1.0 L clean water (CON-16) + pinch salt/alkali scrub ash
* Process & Load: BOIL_LEACH (100 C, 20 min mandatory to strip silicate grit!) -> skim; 110 Wh; 1,200 s
* Success Output (As-Is Human Use): CON-11 (6x 0.4 kg bowls; +450 kcal, +300 mL hydration, warmth, 0 toxin; spoils 18 hr warm / 7 days sealed)
* Robotic Adaptation Branch (Act 1 Utility): Skimmed boiled collagen/lipid fraction yields 0.25 L light organic adhesive/seal grease (temporary lens-hood caulk or dry-joint buffer)
* Partial/Impure & Byproduct: Boiling <10 min leaves sharp silicate grit (toxin/gut abrasion for humans; abrasive paste byproduct)
* Failure Hazard: Raw meat spoils inside 18 hr above 15 C; burning dry chars pot and triggers bitter smoke fouling
* Robotic Utility (Act 1+): Low direct energy value; high value for skimmings & stockpiled archive mastery
* Human Utility (Act 2+): Core First Contact hospitality/aid meal boosting trust without risking Earth-tech teaching shock
R-21: Apothecary Willow-Bark Fever Decoction [OPT]
* Discovery Path: Path 3 (Location-Unlocked, Zone 2/6 apothecary recipe folio)
* Station Tier: Tier 1 (boil) or Tier 3 (ASSAY_BIO_TOXIN verified purity)
* Inputs: 0.45 kg dried Clear-Bark Fever Willow inner bark strips + 1.0 L CON-16 purified water
* Process & Load: BOIL_LEACH (steep 90 C, 15 min) + cloth strain; 90 Wh; 900 s
* Success Output (As-Is Human Use): Verified salicin-rich analgesic/antipyretic decoction (zero pathogen risk once Medical Bay assayed)
* Robotic Adaptation Branch (Act 1/2 Utility): Filtered tannin-rich liquor serves as mild organic rust/oxide passivation rinse on corroded bare steel fasteners (slows surface pitting 35% in wet Zone 5!)
* Partial/Impure & Byproduct: Bark harvested in wrong season drops active salicin concentration by 40% + spent bark mulch byproduct
* Failure Hazard: Boiling over 105 C degrades salicin; unsterilized river water feed injects microbial hazard for human patients
* Robotic Utility (Act 1+): Niche metal-wash utility
* Human Utility (Act 2+): High-leverage compassionate medical aid during Act 2 First Contact diplomacy
R-22: Kiln-Master's Bread-Yeast Mash and Distilled Solvent [OPT]
* Discovery Path: Path 3 (Location-Unlocked, Zone 2 ruined bakery/kiln vault) + optional Lane M Capsule 14 yeast upgrade
* Station Tier: Tier 1 (ferment) + Tier 1 condenser (DISTILL); Tier 3 Airlock mandatory for Earth yeast (bio_quarantine_state lock!)
* Inputs: 1.0 kg crushed starch (Terrace Silver-Barley or Marrow-Root Tuber) + 1.5 L warm water + dormant native sap yeast (OR Capsule 14 Saccharomyces analog inside Airlock!)
* Process & Load: BOIL_LEACH (mash) -> anaerobic hold (28 C, 48 hr coarse macro-tick) -> optional DISTILL (78.4 C ethanol cut); 140 Wh (distill); 48 hr hold
* Success Output (As-Is Human Use): Cozy hearth mash/fermented drink & bread starter (high morale + First Contact bond event)
* Robotic Adaptation Branch (Act 1/2 Utility): Redistilled 0.28 L clean ethanol solvent (cleans resin, solder flux, and Bog-Miasma biofilm off EO/LiDAR lenses with zero residue, superior to oily turpentine!)
* Partial/Impure & Byproduct: Unvented cellar fermentation accumulates hazardous CO2 pocket + nutrient spent-grain cake (usable animal lure/compost)
* Failure Hazard: Invasive Ecology Breach! Dumping unsterilized Earth yeast into Zone 2/6 cellars flips bio_quarantine_state -> BREACH_TRACE / LOCALIZED_OUTBREAK, halving Marrow-Root shelf life from 90 days to 45 days (per Lane G Section 3.2!)
* Robotic Utility (Act 1+): Cleanest optical/PCB flux solvent in the entire tech tree
* Human Utility (Act 2+): Cultural bridge, tavern/camp downtime anchor, and high-margin trade good
6. Seed Provenance, Core vs. Optional Ledger, and Open Critic Risks
6.1 Seed Provenance Matrix (Lane H Pins)
* BotW / TotK: Uniform physical property tuples driving emergent crafting/chemistry outcomes and field-improvised armor/tool mounts (ARM-02). [CORE]
* Skyrim: Hidden 4-trait reagent discovery matrix unlocked permanently via deterministic matching/testing (re-mapped from eating to robotic assay probes). [CORE]
* Minecraft: Tool-tier and station-tier progression ladder with strict mass conservation. [CORE]
* Subnautica: Wreck/capsule fragment scanning into blueprints + IP-rating environmental gating. [CORE]
* Valheim: Modular bench upgrades, condition factors (cleanroom_class, faraday_dB, calibration_jitter_mm), and zero-ingot routine maintenance repairs. [CORE]
* Terraria: NPC-free Datacenter Pod relational recipe/property guide over discovered facts only. [CORE]
* Delicious in Dungeon: Multi-fraction creature/flora harvests with mandatory prep steps (boiling grit, gutting shock organs, neutralizing acid, double-boiling sulfur). [CORE]
* Real-World Engineering & Chemistry Anchors: 10-axis SI property structs; copper smelting (1,085 C) & rosin/turpentine distillation (155 to 175 C); ethanol distillation (78.4 C); limestone/acid neutralization stoichiometry; dust-flash limits; NBR vs. Viton compatibility; Lane B Q16.16 Rune VM substrate parameters (alpha, lambda_leak, T_max); NASA/DRA 5.0 non-fabricable ISRU bottlenecks. [CORE]
6.2 Core vs. Optional Ledger (Lane H Scope)
CORE (Required for v0.3 spine lock): - Unified 10-axis MaterialProps struct covering all Lane F/G/B/M items. - Deterministic evaluate_process() combinator (11 process modes, 4-outcome state machine, mass conservation). - 6 Robotic Assay Probes replacing eating/tasting + monotonic failure-clue guarantee. - All 4 Discovery Paths (Empirical, Precursor Scan, Human-Authored Location Archives with As-Is + Robotic Adaptation dual use, Rune-Circle Hybridization). - 4-Tier Station Ladder (Field Kit -> Camp Bench -> Zone 3 Mars Fab Bay -> Hybrid Bio/Chem/Rune Cleanroom) + Strict 8-Class Non-Fabricable Bottleneck Firewall. - Minimum 16 core worked recipes covering tools, armor patches, lubricants/sealants, baits/lures, smoke/flash reagents, rune inks/electrolytes/latches, and ruined-location archives.
OPTIONAL (Modular plug-in depth behind clean interfaces): - Full 22-recipe roster plus expanded Act 2/3 specialty items (R-02, R-04, R-05, R-08, R-13, R-15, R-16, R-21, R-22). - ASSAY_BIO_TOXIN advanced Medical Bay curves and multi-stage kinetic smelting purity curves. - Batch automation scripts at Tier 2/3 stations (still zero runtime LLM, purely queued deterministic recipes).
DEFER / CUT (Excluded from Lane H): - Game engine integration, UI grid layouts, 2D/3D crafting animations, shader fluids, or art-asset pipelines. - Runtime LLM free-form recipe invention or natural-language potion naming. - RNG/gacha drop purity rolls, critical-craft luck stats, or eating mechanics for the Act 1 robot. - Unlimited printing of silicon chips, magnets, optical lenses, or IP67 Viton seals.
6.3 Open Blind Critic Risks (Targets for Wave 3 Review)
1. Risk H-CRIT-1 (MITIGATED in v3, implemented-unverified per DT-REQ-05 Section 6.4 - Assay Tedium vs. Discovery Joy): Requiring 6 separate manual assay probes on every single new material across 28 beasts + 24 flora (52+ items) could feel like spreadsheet busywork. Mitigation needed: allow batch scanning in Tier 3, auto-reveal shared traits on successful empirical combines (Skyrim shortcut), and group common species materials by shared family tags (e.g., lipid oils share baseline oil profile).
2. Risk H-CRIT-2 (P1 - Act 1 Human-Recipe Leakage): Confirm that discovering ruined-kitchen or apothecary cards in Zone 2 (R-20, R-21, R-22) never displays live-human rumors, NPC names, or active village references that break the strict Act 1 zero-human-contact invariant.
3. Risk H-CRIT-3 (P1 - Combinator Balance / Infinite Copper & Rubber Loop): Verify combined renewable copper (MAT-03 mites + Copper-Vein Moss via R-03) and natural rubber (Gum-Seal + Vitriol Latex neutralized via R-06) do not trivialize Zone 1 to 3 wire/seal salvage urgency.
4. Risk H-CRIT-4 (MITIGATED in v3, implemented-unverified per DT-REQ-05 Section 6.4 - Thermal / Exothermic Soft-Lock Fairness): Confirm OUTCOME_HAZARD_FAIL (dust-flash, acid boilover, SO2 plume) damages bench components repairably via Tier 0/1 maintenance rather than permanently destroying unique mission hardware like the Datacenter Pod or Medical Bay.
5. Risk H-CRIT-5 (P2 - Mass-Balance Storage & Inventory Overhead): Handling byproducts (slag, grit, cracklings, rosin, spent mash) at every step adds realism but risks inventory clutter. Specify a clean default vent/discard byproduct toggle on Tier 1/2 benches so casual players never choke on slag heaps.
6. Risk H-CRIT-6 (MITIGATED in v2, implemented-unverified): g_local locked to 9.81 m/s^2 and rho_0 to 1.225 kg/m^3; Zone 6M / 7A-7B split aligned with CANONICAL-CONSTANTS-AND-ZONE-LOCK (Capsule 14 at Zone 7A Approach Ridge) prior to v0.3 freeze so R-22 Earth-yeast timing aligns cleanly with Act 2 First Contact diplomacy.
6.4 Closed Test Cases for H-CRIT-1 and H-CRIT-4 (v3, DT-REQ-05)
H-CRIT-1 Mitigation: Deterministic Batch Assay & Family Auto-Tagging
To keep 52+ materials across 28 beasts and 24 flora from collapsing into repetitive manual probe clicking: - Shared Family Baseline Inheritance: Each material declares one family_tag (for example: LIPID_OIL, RESIN_SAP, BASALT_MINERAL, FIBER_CELLULOSE, CHITIN_PLATE, SPORE_DUST). Running ASSAY_MASS_DENSITY and ASSAY_RESISTANCE_HV on ANY first member of a family auto-populates baseline trait priors at [conf: 0.60] for sibling materials sharing the same family_tag. - Tier 3 Automated Batch Queue: Once Tier 3 is powered, players can queue up to 8 distinct samples for unattended sequential assay at +10% energy overhead (zero manual clicking per probe). - Zero-Probe Empirical Shortcut: Successful evaluate_process() combines preserve the Section 2.4 Skyrim-style payoff, jumping shared matching traits straight to [conf: 1.00].
Test Case ID
	Input Condition
	Expected Deterministic Output
 
	TC-H-ASSAY-01
	Assay first LIPID_OIL item (ASSAY_MASS_DENSITY + ASSAY_RESISTANCE_HV)
	First item resolves exact readings; sibling LIPID_OIL items jump to [conf: 0.60] baseline priors
	TC-H-ASSAY-02
	Queue 8 samples on Tier 3 batch bench with sufficient Wh
	All 8 execute sequentially with +10% energy cost and zero per-probe modal interrupts
	TC-H-ASSAY-03
	Combine two unassayed items sharing hidden HYDROPHOBIC_SEAL trait
	Both items flip HYDROPHOBIC_SEAL to [conf: 1.00] in a single step
	H-CRIT-4 Mitigation: OUTCOME_HAZARD_FAIL Repairability Guarantee
Every OUTCOME_HAZARD_FAIL branch (Flaming Ignition/Dust-Flash, Exothermic Boilover/Acid Plume, Arc Short/Watchdog Trip, Spore Fouling Burst) obeys a strict Non-Permanent-Loss Contract: - Protected Unique Hardware: OUTCOME_HAZARD_FAIL is NEVER permitted to permanently destroy the Skycrane Alpha Datacenter Pod, Medical/Diagnostic Bay, or unique SAL-07 core boards. Faults latch onto replaceable sacrificial subsystems (48 V breaker, probe tip, IP54 bench gasket, intake filter mesh). - Guaranteed Tier 0/1 Recovery Path: Every damaged sacrificial part repairs using Tier 0 or Tier 1 common stock (MAT-04 wire, R-10 sealant, boiled cloth/filter rinse, or Pod breaker reset costing 12 Wh Cold Scrub equivalent) within <= 30 min in-game work.
Test Case ID
	Triggered Hazard
	Damaged Sacrificial Surface
	Guaranteed Tier 0/1 Repair Cost
	Unique Hardware Intact?
 
	TC-H-HAZ-01
	Dust-Flash (T_proc_C >= min(T_ign_C) - safety_margin)
	Intake filter mesh + batch ash
	Brush/rinse + 5 Wh fan purge
	YES
	TC-H-HAZ-02
	Acid Boilover (abs(pH_A - pH_B) > 5.0 uncooled)
	Probe tip + bench gasket
	1x R-10 patch + 0.2 L rinse
	YES
	TC-H-HAZ-03
	Arc Short (conductivity_S_m >= 0.05 wet slurry)
	48 V bench breaker + LFSR jitter
	Breaker reset + 12 Wh scrub
	YES
	TC-H-HAZ-04
	Spore Fouling Burst (dry agitation outside Tier 3 hood)
	Radiator fin delta-P (+2.8 kPa/hr)
	Manual fin brush + 8 Wh blow-off
	YES
	7.2 Two-Tier Prototype vs. Simplified Field-Copy Recipe Split (DT-DISC-N02)
Provenance Cross-Check (:40 Gate): Inspired by the prototype-to-commodity manufacturing lag documented in SEED-GAP-AUDIT-14-STRUCTURAL-EXTRACTION.md Seed 1 (Harrison H4 precision original finished 1759 and trialed Nov 1761 to Jan 1762 vs. later simplified marine chronometers), verified as supported in SOURCE-VERIFY-AUDIT-14-2026-12-25.md (C1 to C4, carrying precision notes that H2 completion dates vary 1739/1740/1741 and H4 was built in 1759 rather than 1761). All numerical balance ratios below are [Owner Determination, DT-DISC-N02: pre-code engineering trade-off bounds, zero runtime LLM].
Systemic Balance Contract (Anti-Averaging & Closed Flow)
* Tier 1 (TIER1_BESPOKE_PROTOTYPE): Recovered fragile precision original or one-off calibration craft. Highest peak efficiency (1.00x) and longest bench calibration stability, paired with non-standard spares (SPARE_CLASS_CUSTOM), elevated repair energy (30 to 48 Wh per service event), and high maintenance mass cost (2.6 to 4.1 kg dedicated jig/consumables when servicing off-Pod).
* Tier 2 (TIER2_FIELD_COPY): Simplified reproduced recipe unlocked after inspecting a working Tier 1 artifact once on the bench (has_schematic_blueprint == true). Trades 10% to 18% peak efficiency (0.82x to 0.90x) for standard interchangeable stock (MAT-04 Cu wire, R-10 sealant, common fasteners), 83% to 86% lower upkeep energy/mass (0.40 to 0.65 kg equivalents), and <= 18 min field repair without returning to Skycrane Alpha Pod.
* Anti-Dominance Rule: Tier 1 NEVER beats Tier 2 on spare availability or field repair cost; Tier 2 NEVER matches Tier 1 peak efficiency or drift stability. Disassembling a Tier 2 copy yields at most 60% of input common stock (0.60x salvage sink), blocking zero-friction craft/scrap arbitrage loops.
Craft Class
	Tier 1 Peak Eff
	Tier 2 Peak Eff (Retention)
	Tier 1 / Tier 2 MTBF (h)
	Tier 1 Mass/Upkeep Cost
	Tier 2 Standard-Spare Cost
	Upkeep Ratio (T1/T2)
	Field Repair Time (T1 / T2)
 
	Precision Bearing / Bushing
	1.00x
	0.88x (88.0%)
	1200 / 900
	3.8 units (SPARE_CLASS_CUSTOM)
	0.55 units (MAT-04 + bushing stock)
	6.91x
	42 min / 14 min
	Timing / Optical Relay
	1.00x
	0.90x (90.0%)
	1500 / 1100
	2.9 units (SPARE_CLASS_CUSTOM)
	0.40 units (MAT-04 + glass shim)
	7.25x
	36 min / 12 min
	Faraday Vent Module
	1.00x
	0.85x (85.0%)
	1800 / 1400
	4.1 units (SPARE_CLASS_CUSTOM)
	0.65 units (R-10 + mesh patch)
	6.31x
	48 min / 18 min
	Piezo-Trickle Harvester Coil
	1.00x
	0.82x (82.0%)
	800 / 640
	2.6 units (SPARE_CLASS_CUSTOM)
	0.50 units (MAT-04 + bobbin wire)
	5.20x
	30 min / 10 min
	Note: Piezo-Trickle Harvester Coil Tier 1 and Tier 2 outputs both remain strictly hard-capped by the canonical 4.0 W per-camp bus ceiling and 10 m depletion radius locked in CANONICAL-CONSTANTS-AND-ZONE-LOCK Section 3.3.
Deterministic Regression Contract (PT-H-TIER2-01)
Test Case ID
	Input Condition
	Expected Deterministic Output
 
	TC-H-T2-01
	Inspect intact Tier 1 Precision Bearing on bench
	Unlocks TIER2_FIELD_COPY schematic (has_schematic_blueprint = true); Tier 1 retains 1.00x efficiency
	TC-H-T2-02
	Repair failed Tier 1 Faraday Vent away from Pod with only R-10 + mesh stock
	Repair blocked (MISSING_CUSTOM_SPARE); player must swap in a TIER2_FIELD_COPY (0.85x eff, 18 min install)
	TC-H-T2-03
	Scrap newly crafted Tier 2 Timing Relay on bench
	Returns <= 0.60x common stock; net round-trip yield strictly negative (no arbitrage)
	TC-H-T2-04
	Deploy 3x Tier 2 Piezo-Trickle Coils on one outpost bus
	Aggregate output clamps strictly at 4.0 W canonical ceiling (no bypass via copy tier)
End of Core Lane H v4 Specification (document continues through addenda Sections 2 to 8 and PROP-SKILL-02 below; section-continuation marker, implemented_unverified).
7.3 Equivalent Compute & Storage Progression Table by Refinement Tier (DT-DISC-SILICON-03, P1, Cluster A Slice)
Revision Note (v5, 2026-12-25, :15 Cluster A Fixer Tick): Added Section 7.3 closing the Cluster A (Lanes A and H) slice of DT-DISC-SILICON-03 (implemented-unverified pending independent verifier). Cross-referenced to Lane A v5 (RAD750 435 DMIPS, 1 GB SDRAM, 256 KB EEPROM; PIC64-HPSC1000 26,000 DMIPS, 2 TOPS INT8). Lane B coupling intentionally left untouched (owned by Cluster B :20 tick). Zero banned separators, zero runtime LLM.
All values below are deterministic pre-code simulation bounds [Owner Determination, DT-DISC-SILICON-03] benchmarked directly against untouched Mars-origin silicon in Lane A. Mineral-refined substrates never match factory sub-100 nm CMOS density on mass or J/op; they unlock sustainable, repairable local headroom as Mars silicon ages out.
Tier / Substrate Class
	Act / Timeline
	Effective Clock (Hz)
	Throughput (kOPS / DMIPS / TOPS)
	Volatile / Non-Volatile Density
	Gate / Latch Density (per m^2)
	Energy / Thermal (J/op)
	Bit Retention Time
 
	Baseline A: RAD750 (Mars Prime)
	Day 0 (intact)
	198 MHz
	435 DMIPS (0.0004 TOPS)
	1 GB SDRAM / 256 KB EEPROM (sealed chip)
	~10^11 CMOS-eq (factory)
	~2.8e-8 J/op (5 W chip nom; 12.2 W 3U cPCI board per BAE CS-16-F76)
	> 10 yr (< 65 C)
	Baseline B: PIC64-HPSC1000 (Pod)
	Day 0 (intact)
	~1.0 GHz class
	26,000 DMIPS (2.0 TOPS INT8)
	8 TB NVMe (10 GB quota)
	~10^12+ FinFET-eq (factory)
	~1.0e-11 J/op (INT8)
	1 to 3 yr unpowered @ 40 C
	Tier 0: Crushed Limestone Chalk Ring
	Act 1 (Month 0 to 1)
	0.5 to 2 Hz (acoustic clock)
	0.001 kOPS (0 DMIPS)
	0 B volatile / 2 B static glyph state
	~10 latches/m^2
	~1.0 J/op (high loss)
	hours (moisture sensitive)
	Tier 1: Charcoal / Resin Parchment Bus
	Act 1 (Month 1 to 3)
	10 to 50 Hz
	0.02 kOPS (0 DMIPS)
	8 B volatile / 64 B static LUT
	~150 latches/m^2
	~0.10 J/op (< 180 C max)
	days (dry storage)
	Tier 2: Silver-Salt / Etched Basalt Slate
	Act 2 (Month 3 to 12)
	500 Hz to 5 kHz
	2.5 kOPS (0.001 DMIPS)
	1 KB volatile / 64 KB non-volatile
	~4,000 latches/m^2
	~5.0e-3 J/op
	1 to 5 yr (sealed slate)
	Tier 3: Faceted Mana-Quartz Lattice
	Act 2 to 3 (Year 1 to 3)
	50 kHz to 1 MHz
	500 kOPS (0.28 DMIPS, 0 TOPS)
	256 KB volatile / 16 MB crystal block
	~2.5e5 latches/m^2 (3D facets)
	~2.0e-4 J/op (+12% leakage > 65 C)
	5 to 20 yr (low-leakage dielectric)
	* Deterministic Offload Coupling Rule (Aligned with Lane H Section 4.6 SAL-07):
* Tier 0 to 1 handles strictly scalar interlocks, trip latches, and beacon cadence (< 100 B).
* Tier 2 handles deterministic BMS scheduling, relay routing, and low-rate archive indexes (<= 64 KB).
* Tier 3 handles finite-state navigation tables, recipe LUTs, and fallback sensor voting (<= 16 MB), still ~1,550x slower than an intact RAD750 (435 / 0.28 = 1,553.6x) so preserving intact Mars silicon remains strategically critical.
* Hard Purity Gate: Tier 3 requires refined silica/quartz purity >= 99.5% (Zone 3/7 furnace + reagent wash) and copper/silver-salt trace interconnects; zero runtime LLM or autoregressive weights permitted on any tier.
* RAD750 Power & Li-ion EoL Precision Note (DT-GRAD-H02, v6): 435 DMIPS applies at 198 MHz. System power budgets must use the 12.2 W 3U CompactPCI board draw (BAE CS-16-F76), not the 5 W bare chip nominal. For paired storage/power budgets, deep-survival Li-ion end-of-life is pinned at 70% remaining capacity (extended duty envelope) rather than the typical 80% commercial EV/consumer EoL threshold.
7.4 Standardized-vs.-Interchangeable Fabrication & Upstream Lead-Time Buffers (v7, DT-DISC-Q01, P2)
Revision Note (v7, 2026-12-25, :15 Cluster A Fixer Tick): Added Section 7.4 resolving the Lane H slice of DT-DISC-Q01 (SOURCE-VERIFY-AUDIT-17 verified 12/12 supported) and normalizing file MIME type from text/plain to raw text/markdown per DT-REQ-09. All cross-lane Drive IDs remain routed through README-INDEX (retired-drive-doc). Zero deletions; pre-code specification only.
Sub-Assembly Class
	Fit Requirement
	Bay Time / Unit
	Summer (11.0 hr) Cap
	Winter (6.0 hr) Cap
	Cross-Unit Swap Allowed
 
	standardized_kit
	Trim/fit + shim
	1.50 hr
	7 units
	4 units
	No (class-bound only)
	interchangeable_part
	Drop-in zero-fit
	0.25 hr
	44 units
	24 units
	Yes (all units in tier)
	* Upstream Lead-Time Stock Buffer (Python-Verified [Owner Determination]):
* Long-lead cured components (sintered insulators, seasoned ash frames, quartz lenses) carry an 18-day fabrication/curing lead time at nominal 2 units/day repair burn.
* Minimum safety floor: 18 * 2 = 36 stocked units (lead_days * daily_burn).
* Surge target (14-day storm cushion): 36 + (14 * 2) = 64 units.
* Falling below 36 units flips supply_buffer_state = STARVED, forcing fallback to standardized_kit field rework (6.0x slower bay time) and capping daily repair orders.
LANE-H-V8-ADDENDUM-DT-CMB-ASYM-01-ECON-05.md
Document Version: v10 Addendum (Snapshot 137, 2026-12-26, :15 Systems Fixer Cluster A; companion to raw text/plain base file LANE-H-CRAFTING-EXPERIMENTATION-RECIPES.md v7, left intact per Drive preservation rule).
Pipeline Snapshot: Snapshot 110 (2026-12-26).
Owning Role: :15 Systems Fixer (Cluster A: Mechanics, Hardware, Power, Crafting, Economy).
Status of Covered Rows: DT-CMB-ASYM-01 (implemented-unverified, final sibling slice), DT-CMB-ECON-05 (implemented-unverified).
Primary Research Reference: RESEARCH-ACT1-ASYMMETRIC-COMBAT-AND-RELICS-2026-12-25.md and CANONICAL-CONSTANTS-AND-ZONE-LOCK.
Pre-code specification only. Zero runtime LLM, zero visuals/audio (G-SCOPE-01), Act 1 zero-sapient rule enforced.
1. Scope & Sibling Closure (DT-CMB-ASYM-01, Final Lane H Slice)
DT-CMB-ASYM-01 sibling slices in Cluster A (Lanes A and M) passed S90, and Cluster C1 (Lanes C and J) passed S93. This Lane H v8 addendum delivers the final crafting, reagent, bolt/spike fabrication, trap construction, and mana-relic containment recipe slice mapped to schemas/act1_asymmetric_tools.schema.json. All tool classes remain constrained to the Prime Body 8.00 kg continuous safe / 14.00 kg burst payload envelope and 564.0 Wh nominal battery (120.0 Wh hard reserve; 19.66 W MMRTG conservative floor, 12.5 W nominal avionics draw, 12.0 Wh Dock Cold Scrub = 120 s @ 360 W).
1.1 Schema Tool Class Contract (schemas/act1_asymmetric_tools.schema.json)
* CHEMICAL_PAYLOAD: 0.8 to 1.8 kg kit mass. Reference kit is 1.20 kg (6 x 0.10 kg sealed vials + 0.40 kg injector + 0.20 kg neutralizer). Unshaded solar pressure climb is +12.0 kPa/hr; automatic relief vents 25% of vial charge at 250 kPa. Sub-classes: bio-toxins (biological targets only), solvents (biofilm and grease dissolution), and corrosive acids (effective against mild steel, copper, and limestone mortar; weak against SiC, AR500, Viton, and PTFE).
* CAPACITOR_PULSE: Opto-isolated stun unit draws 11.2 Wh/shot (+0.42 kg, 18 s recharge, 0.5% SDC, +8 dBm signature). Detached capacitor spike draws 6.0 Wh (0.35 kg unit mass, 40% to 85% recoverable = 0.14 to 0.30 kg recovered mass, 0.0% SDC, +18 dBm signature; 4 spikes = 1.40 kg locker total).
* MECH_LAUNCHER: Four approved kinetic platforms (Jarvis USSS-21 excluded at 16.6 to 17.5 kg and 353.5 N recoil):
* Compact Pistol Crossbow: 15 g bolt @ 67.1 m/s = 33.7 J (1.4 to 1.8 kg launcher mass).
* Slow-Winch Torsion/Spring: 35 g bolt @ 70.0 m/s = 85.8 J (2.8 to 3.6 kg launcher mass).
* Light Field Crossbow: 26 g bolt @ 90.0 m/s = 105.3 J (2.2 to 2.9 kg launcher mass).
* Pneumatic/CO2 Bolt Gun: 28 g bolt @ 105.0 m/s = 154.3 J (3.4 to 4.4 kg launcher mass, 92 to 98 dB acoustic band).
* DEPLOYABLE_TRAP: Snare (0.9 to 1.6 kg), deadfall trigger (0.4 to 1.2 kg), tension spikes/caltrops (1.2 to 2.2 kg, 85% to 95% recoverable), shock plate (1.8 to 2.6 kg, 60 to 120 J discharge), acoustic/chemical lures (0.3 to 0.9 kg), steam baffle (0.5 to 1.5 kg). MOB-SCRUB-01 sweeps any unanchored deployable < 45.0 kg unless anchored with >= 2,200 N anchor bolt rating.
* MANA_RELIC: 1.1 to 1.6 kg relic module. Activation predicate: (has_active_mana_core == true) OR (is_biological_living == true). Optional mu-metal containment liner adds +1.80 kg and -18.42 dB signature attenuation. Charge allowance per 12.0 Wh Dock Cold Scrub: 3 pulses unlined or 6 pulses lined.
2. Closed-Loop Faucet-Sink Economy & Reagent Crafting (DT-CMB-ECON-05)
All asymmetric combat consumables, reagents, bolts, spikes, and traps follow strict mass-conservation and closed-loop faucet-sink accounting to prevent infinite ammo arbitrage or risk-free farming.
2.1 Kinetic Bolt & Spike Recovery/Loss Bands
* Soft tissue or timber hit: 70% to 85% recoverable; 15% to 30% permanent net sink (bent shaft, stripped fletching, lost tip).
* Rocky or oblique surface miss: 40% to 70% permanent loss (shattered/ricochet beyond search cone); 30% to 60% recoverable as bent scrap only.
* Tension spikes/caltrops: 85% to 95% recoverable when retrieved manually before MOB-SCRUB-01 sweep; unrecovered spikes swept to the reclamation bin undergo the 12.0 hr purge cycle returning only 0.45x to 0.50x raw scrap mass.
* Detached capacitor spikes: 40% to 85% recoverable mass (0.14 to 0.30 kg per 0.35 kg unit); dielectric/fuse loss prevents zero-cost infinite reuse and requires copper/capacitor rebuild feedstock at dock.
2.2 Ecological Reagent Faucets & Sustainability Caps
* ECO-Z2-01 (Mycelial Sump Mat): Managed trim yields 2.1 kg per 30-day regrowth cycle (strict <= 35% trim cap). Full strip yields 6.0 kg once but collapses node regeneration until slow ecological recovery completes. Feedstock supports bio-toxin precursors and organic solvent distillation.
* ECO-Z3-01 (Brine-Weep Kelp Conduit Shunt): Harvest must preserve >= 40% holdfast mass. Stripping below threshold causes a 1.2 S/m film conductivity drop along the conduit shunt, degrading electrical grounding/harvest yield. Feedstock supports solvent/chelating reagent crafting.
* Zone 4 Sulfur Vents: Primary faucet for sulfuric acid precursors used in corrosive mortar-dissolving brines. Transport and storage enforce cold-storage / shaded containment because unshaded solar heating drives +12.0 kPa/hr pressure rise with 25% automated vent loss at 250 kPa.
* Copper-Mite Hives: Primary biological/mineral faucet for fine copper dust required to repair capacitor spikes, stun-unit contacts, and anchor/baffle wire harnesses. Over-harvesting triggers hive depletion and shifts players toward lower-yield scrap reclamation (0.45x to 0.50x).
2.3 Hard Anti-Arbitrage & Reclamation Sink Rules
* Zero infinite ammo arbitrage: Re-smelting recovered bolts, caltrops, or MOB-SCRUB-01 purged scrap yields strictly <= 0.50x original mass (0.45x to 0.50x band after 12.0 hr reclamation bin purge), requiring continuous input from Zone 2/3/4 faucets or mission manifest stock.
* Thermal and storage sink on chemical vials: Every unshaded hour above ambient threshold adds +12.0 kPa vial pressure; hitting 250 kPa automatically vents 25% of vial payload irreversibly unless kept in shaded/cold dock storage.
* Energy sink parity: Crafting, distilling reagents, recharging stun units (11.2 Wh/shot) or capacitor spikes (6.0 Wh), and resetting mana-relic liners all bill deterministically against the 564.0 Wh pack or 19.66 W MMRTG daily budget (472.0 Wh/day) and cannot be bypassed via idle exploits.
* Structural anchor sink: Unanchored traps < 45.0 kg are swept by MOB-SCRUB-01 unless pinned with >= 2,200 N anchor bolts, enforcing real steel/fastener consumption per fortified corridor.
3. Deterministic Verification Checklist (For :25/:55 Independent Verifier ed3eeba3)
* DT-CMB-ASYM-CHK-H1: All 5 tool classes match schemas/act1_asymmetric_tools.schema.json mass, energy, pressure, and acoustic envelopes; Jarvis USSS-21 remains excluded.
* DT-CMB-ASYM-CHK-H2: MANA_RELIC activation predicate enforces (has_active_mana_core == true) OR (is_biological_living == true), with mu-metal +1.80 kg / -18.42 dB and 3 unlined vs 6 lined scrub-cycle pulses.
* DT-CMB-ECON-CHK-01: Bolt recovery/loss enforces 70%-85% soft-target recovery (15%-30% net sink) and 40%-70% permanent loss on rocky/oblique miss.
* DT-CMB-ECON-CHK-02: Zero infinite ammo arbitrage holds: scrap/reclamation bin purge (12.0 hr) yields 0.45x to 0.50x mass only.
* DT-CMB-ECON-CHK-03: ECO-Z2-01 (<= 35% trim cap, 2.1 kg/30-day vs 6.0 kg full strip) and ECO-Z3-01 (>= 40% holdfast, 1.2 S/m drop on strip) enforce ecological renewal caps.
* DT-CMB-ECON-CHK-04: Chemical vials enforce +12.0 kPa/hr unshaded solar climb and 25% irreversible vent loss at 250 kPa.
Section 4: DT-SRX30-02 Cluster A Hazard-Ordered Salvage Teardown and Commons-Debris Economic Cutoff (v9 Addendum, Snapshot 123)
Status: implemented-unverified (Cluster A crafting/economy slice; pending :25/:55 Independent Verifier (ed3eeba3) and Promotion Gate). Cross-lane sync: Cluster C1 Lanes C/D/J v15 (PASS S121) and LANE-M Sec 9.2 (1,000.0 kg reference salvage module conservation baseline). Superseded raw v7 base file archived to 04_Archive_Backups (ID retired-drive-doc); this living Google Doc is the single authoritative Lane H spec. Note: no :40 SOURCE-VERIFY-AUDIT-30 report exists yet; gameplay thresholds below are explicitly marked [Owner Determination].
4.1 Hazard-Ordered Teardown FSM and Strict Mass Conservation (AD4, AD5, AD7)
* Mandatory safe sequence: VENT -> ISOLATE -> CUT. Wreck state persists deterministically across shifts (zero save-scum or zone-reset clearing of partial teardown or triggered hazards).
* Ordered baseline (1,000.0 kg reference module, matching LANE-M Sec 9.2): INTACT 650.0 kg, REFINE 220.0 kg, MELT 130.0 kg, SCRAP 0.0 kg (sum = 1,000.0 kg, 100.0% conserved).
* Out-of-order baseline (LANE-M Sec 9.2): INTACT 487.5 kg, REFINE 220.0 kg, MELT 162.5 kg, SCRAP 130.0 kg (sum = 1,000.0 kg, 100.0% conserved; INTACT drops 162.5 kg or -25.0%, shifting +32.5 kg to MELT and +130.0 kg to SCRAP).
* Skipping VENT (108 dB decompression event, synced to C1 v15): destroys 35% to 65% of INTACT recovery mass (650.0 kg drops to 227.5 to 422.5 kg INTACT), downgrading the lost mass into MELT and SCRAP with zero mass vanishing. At the 50% midpoint: INTACT 325.0 kg, REFINE 220.0 kg, MELT 292.5 kg (130.0 + 162.5), SCRAP 162.5 kg (sum = 1,000.0 kg).
* Skipping ISOLATE (+28 dBm arc cascade, synced to C1 v15): 15.0% burn loss applied to salvageable pools (INTACT + REFINE = 870.0 kg nominal -> 130.5 kg burned directly to SCRAP). Resulting pools: INTACT 552.5 kg, REFINE 187.0 kg, MELT 130.0 kg, SCRAP 130.5 kg (sum = 1,000.0 kg).
* Combined worst-case (CUT first, skipping both VENT and ISOLATE [Owner Determination]): apply decompression loss first, then 15.0% arc burn on remaining INTACT + REFINE. At the 50% VENT midpoint: (325.0 + 220.0) = 545.0 kg salvageable, less 15.0% (81.75 kg burned to SCRAP) -> INTACT 276.25 kg, REFINE 187.00 kg, MELT 292.50 kg, SCRAP 244.25 kg (sum = 1,000.00 kg, 100.0% conserved).
4.2 Economic Commons-Debris Cutoff and Externality Budget (AD8, AD9)
* Decoupled viability vs blockage registers (synced to C1 v15): economic_viability_bps (base 10,000 bps = 100.0%) and physical_blockage_bps (independent physical obstruction metric).
* Externality rule: each unrecovered persistent wreck in a shared corridor applies -150 bps/wreck to economic_viability_bps.
* Cutoff example: at 20 unrecovered wrecks, externality reaches 20 * (-150 bps) = -3,000 bps, driving economic_viability_bps to 7,000 bps. Against an illustrative 7,500 bps ECONOMIC_LOCKOUT threshold [Owner Determination], salvage operations become economically non-viable before physical blockage hits 75% (7,500 bps).
* Closed faucet/sink remediation: clearing a persistent wreck removes its -150 bps penalty and returns only its downgraded mass-conserved fractions (MELT/SCRAP) to low-tier refining sinks, preventing profitable wreck-farming loops.
4.3 Pre-Commit Scouting vs Optional Act 2+ Salvage Bay Overhead
* Pre-commit scouting: 0 Wh bay overhead and 0 material fee (read-only hazard tag survey of VENT/ISOLATE/CUT readiness).
* Active teardown commitment: optional Act 2+ powered salvage bay overhead activates strictly upon committing a wreck to teardown (illustrative 12.0 Wh Dock Cold Scrub-equivalent overhead per cycle [Owner Determination]), drawn against the 564.0 Wh nominal battery (120.0 Wh hard reserve) or stationary base rail without forcing uncompensated Act 1 penalties.
4.4 Verification Checklist for :25/:55 Independent Verifier (ed3eeba3)
* Verify all five mass-conservation scenarios sum to exactly 1,000.00 kg (ordered, out-of-order, skip VENT midpoint, skip ISOLATE, combined worst-case midpoint).
* Verify -150 bps/wreck math (20 * 150 = 3,000 bps; 10,000 - 3,000 = 7,000 bps) matches C1 v15.
* Verify pre-commit scouting remains 0 Wh / 0 fee and Act 2+ bay overhead activates only on commit.
* Verify all Audit 30 gameplay constants remain flagged [Owner Determination] until a :40 SOURCE-VERIFY-AUDIT-30 report exists.
5. Cluster A Crafting and Repair Recipes: Conduit Splice Servicing, Tier-Gated Tooling, and Shortcut Upkeep (v10 Addendum, Snapshot 137)
Status: implemented-unverified (Cluster A slice; zero self-closure; queued for :25/:55 Independent Verifier (ed3eeba3)). Pre-code specification only; zero runtime LLM calls.
5.1 DT-SRX31-01 (P2, Recipe Slice): Dielectric Sleeve Patch and Buoyed Cable Splice Recipes
* Dielectric Conduit Patch Recipe: Consumes 1 dielectric sleeve unit plus field labor during calm/nominal cycles to restore conduit insulation_health_bps degraded by 72 V overdrive (400 bps/hr burnout rate). Cannot be executed live under 72 V overdrive; operator must step down to 48 V DC nominal or de-energize first.
* Buoyed Dual-Trunk Splice Recipe: Requires the 3.80 kg recovery kit (grapple shackle 1.80 kg, splice collar 0.65 kg, dielectric sleeve set 0.40 kg, buoy marker 0.95 kg) paired with an active BUOY_MARKED wreck pointer. Converts a recovered legacy line into a parallel backup trunk raising corridor availability from 90.0 percent to 99.0 percent.
* Deterministic Failure Guard: Incomplete or out-of-order splicing halts safely with zero random cable-loss rolls and preserves recoverable hardware.
5.2 DT-PROG-05 and DT-PROG-06 (P2, Recipe and Upkeep Slice): Tier-Gated Tooling and 10-Cycle Shortcut Reset
* Tier-Gated Fabrication (DT-PROG-05): Advanced recovery and tow adapters gate strictly on chassis_tier_id capability flags (TIER_0_PRIME_HUMANOID optical assay probes, TIER_1_ANYMAL_X winch anchor bolts, TIER_2_B2_WARTHOG heavy sleigh hitches, TIER_3_UAV_SWARM_PAIR lightweight relay harness) so crafted gear couples directly to physical carrier limits.
* Shortcut Preventive Reset Recipe (DT-PROG-06): Restores any of the 5 Zone 2 to Zone 6 shortcuts (Z3_RUIN07_CAGE, Z2_TERRACE_WINCH, Z4_GORGE_ZIPTETHER, Z5_CAUSEWAY_SLUICE, Z6_LIMESTONE_HOIST) using 6.00 Wh electrical budget plus standard maintenance consumables every 10 cycles, sustaining the 146.00 Wh versus 400.00 Wh (63.5 percent saved) haul floor without creating infinite free automation.
6. PROP-PERC-02 (P1, Bounded, Storage/Archive Slice): Ring-Buffer Eviction, Pod Flush Parity, and Non-Fabricable Flash Wear Guard
Status: implemented-unverified (Producer: systems_05_35, Snapshot 160-36, 2026-12-26).
Cross-Reference: Companion byte-budget contract in LANE-A-HARDWARE-COMPUTE-SPECS.md (retired-drive-doc), Section 20.
Verification Basis: Static spec consistency walkthrough plus offline repo validator run (extra_builder_3, 2026-12-29; awaiting independent verifier closure).
Scope Lock: Pre-code design specification only (G-SCOPE-01). Zero runtime LLM, zero visual/audio assets, zero production code.
6.1 Pod Flush and Cold-Archive Contract (8 TB NVMe RAID vs. 10 GB Working Set)
* Docking at Zone 0 Datacenter Pod (180 W idle / 650 W peak DC; 8 TB NVMe RAID physical / 10 GB active indexed working-set quota) enables lossless flush of uncompacted raw metric keyframes from the Prime Body 32.0 GB flash staging buffer and cold sortie ring flushes (12.0 GB) before field eviction discards them.
* Flushed raw keyframes stay in Pod cold archival storage (8 TB pool) outside the 10 GB active working-set quota so they do not starve live recognition/recipe indexes.
* Once flushed and checksum-verified, the player may clear the Prime Body 32.0 GB staging buffer back to 0% fill while retaining full offline bundle-adjustment replay capability at the Pod.
* Out-of-range eviction penalty: if a sortie triggers the 80% / 95% auto-compaction watermark before returning to Pod, evicted raw keyframes flag KEYFRAME_COMPACTED_OFFLINE_BA_LOST and cannot be reconstructed from the 768 B full or 192 B pruned topological nodes.
6.2 SAL-07 Flash Wear Coupling (8.0 GB Over-Provisioning Guard)
* Preserving the 8.0 GB (12.50%) wear-leveling reserve inside the 64.0 GB raw flash ceiling prevents premature nand_pe_wear >= 0.80 escalation into SAL-07 hybrid offload tiers (Section 4.6 / Section 7.3).
* Sustained writes above the 95% hard cap (30.4 GB raw keyframes or 15,564 KB P1-B graph) are throttled rather than consuming the 8.0 GB over-provisioning reserve.
* All byte limits and watermark percentages above are [Owner Determination] pre-code engineering defaults matching LANE-A Section 20.
End of Section 6.
7. PROP-SKILL-01 (P1, Bounded, Storage/Crafting Interface Slice): Shard Byte Budgets, Working-Set Slot Caps, and Pod Flash Wear Coupling
Status: implemented-unverified
Owner: systems_05_35
Ticket: PROP-SKILL-01 (P1, bounded, systems, pass_n=0, lanes LANE-A and LANE-H)
Cross-Lane Canonical Authority: LANE-A-HARDWARE-COMPUTE-SPECS.md (ID retired-drive-doc, Section 22)
Source Spec: 08-SLAM-TRAINING-RSI-RECOGNITION-EXPLORATION.md (Doc 08, ID retired-drive-doc, Section 7)
Scope Guard: Pre-code specification only (G-SCOPE-01). Zero production code, zero visual or audio assets, zero runtime LLM.
7.1 Synced Shard and Skill Pack Byte Budgets (Parity with LANE-A Sec 22.1)
* vector_shard entry: 640 B exact (512 B INT8 embedding + 128 B header, provenance, label, CRC32). Batch anchors: 1,000 entries = 625.00 KB (640,000 B); 10,000 entries = 6,250.00 KB (6,400,000 B, 6.1035 MB).
* compiled_skill_pack: 64 B exact header (including mandatory parent_backbone_hash, regression_delta_f32, watt_overhead_mw_u32, legibility_score_f32, and Zone 7B lock bit) plus Rank-8 W8A16 LoRA delta:
   * MobileFaceNet ArcFace: 64 KB delta (65,600 B total)
   * BirdNET+ V3.0 pruned: 1,191,168 B delta (1.1360 MB, 18,612 blocks of 64 B; 1,191,232 B total with 64 B header)
   * BioCLIP ViT-B/16: 2.75 MB delta (2,883,648 B total)
   * Hard ceiling per pack: <= 4.0 MB (4,096 KB)
7.2 Sortie Ring Buffer P2 Working-Set Slots and Overflow Rules
* P2 total remains 20,480 KB (20.0 MB) inside the 64.0 MB (65,536 KB) sortie ring buffer (boot wake 18.0 MB, headroom 46.0 MB).
* active_vector_shard_pool: 8,192 KB (8.0 MB), capped operationally at 10,000 active entries (6,250.0 KB) + 1,942.0 KB IVF-flat index/scratch.
* compiled_skill_pack_slots: 8,192 KB (8.0 MB), capped at 2 Tier-A max-size slots (default loadout: BioCLIP 2.75 MB + BirdNET+ 1.14 MB + up to 4 MobileFaceNet micro-packs 0.25 MB = 4.14 MB used, 3.86 MB spare outside Zone 7B).
* perception_frame_and_rune_scratch: 4,096 KB (4.0 MB).
* Overflow spills evicted cold vector_shard pages into P3 (12,288 KB / 12.0 MB, LRU eviction only). P0 (8,192 KB), P1 (24,576 KB), and locked P2 active slots are never evicted by P3 overflow.
7.3 Crafting, Pod Consolidation, and NAND Wear Coupling
* Promoting a cluster of vector_shard entries into a compiled_skill_pack requires a Pod Tier 0 consolidation pass (180 W idle / 650 W peak DC, 10 GB active working-set quota inside 8 TB NVMe RAID).
* During consolidation, P2 ACTIVE_RUNE_AND_TASK_SHARDS on the prime body 64.0 GB flash (16,384 MB / 16.0 GB) strictly preserves the 8.0 GB (12.50%) wear-leveling over-provisioning reserve.
* High-churn vector_shard compaction and repeated compiled_skill_pack rewrites contribute to NAND program/erase cycles; when nand_pe_wear >= 0.80, trigger SAL-07 wear-mitigation protocol (batch writes at macro_world_tick = 2,160,000 / 6.0 hr cadence instead of per-sortie flushing).
* In Zone 7B (link_tier = NONE), crafting/compiling and hot-swapping compiled_skill_pack slots are locked out; only local vector_shard append up to the 10,000-entry P2 cap (overflow to P3) is permitted until link restoration.
7.4 Verification Tag
* Automated Script Verification: Offline repo validators run (extra_builder_3, 2026-12-29; arithmetic matches LANE-A Sec 22; awaiting independent verifier closure).
* Status: implemented-unverified (awaiting verifier_25_55 audit and manager_00_30 board sync).
Section 8: PROP-SKILL-02 Lossy Pod Compilation, Generalization Tradeoffs, and Rollback Contract
Status: implemented-unverified (producer handoff by systems_05_35, pending verifier_25_55 review)
Ticket Reference: PROP-SKILL-02 (P1, systems, Cluster B, lanes LANE-B and LANE-H)
Spec Anchor: Doc 08 and CANONICAL-CONSTANTS-AND-ZONE-LOCK
Cross-Reference: LANE-B-RUNE-MAGIC-SPEC Section 24 (PROP-SKILL-02)
8.1 Generalization Gain vs. Provenance and Memory Loss Contract
Compiling raw vector_shard records (640 B each) into a Rank-8 W8A16 LoRA compiled_skill_pack on Pod Tier 0 is an explicitly lossy operation. Players and designers trade exact episodic provenance for bounded out-of-distribution (OOD) recall with explicit storage break-even thresholds (task-head specialization packs expand storage below break-even). Exact break-even shard counts (N_breakeven = ceil(pack_bytes / 640 B)): MobileFaceNet = 103 shards; BirdNET+ = 1,862 shards (1.86x expansion at N_max = 1,000 raw shards); BioCLIP = 4,506 shards (4.51x expansion at N_max = 1,000 raw shards). Deterministic calibration lift follows a single baseline formula [Owner Determination, tunable post-v0.3 playtest]: lift_bps = min(1500, floor(base_lift_bps * (N_shards / N_breakeven)^0.5 * entropy_factor)), with pre-code default `entropy_factor = 1.00` (clamped to `[0.50, 1.25]`).
1. MobileFaceNet ArcFace (N_target = 200 shards, 128,000 B raw to 65,600 B pack, 1.95x compression):
   1. Generalization gain: Governed by the Section 8.1 lift_bps formula with MobileFaceNet `base_lift_bps = 600` (pre-code default).
   2. Provenance and memory loss: Individual source_tick, actor_or_site_id, and exact per-encounter CRC32 links are collapsed. legibility_score_f32 drops proportionally when fewer than 30% of source shards remain cold-archived.
2. BirdNET+ V3.0 pruned (N_max = 1,000 shards, 640,000 B raw to 1,191,232 B pack with 1,191,168 B delta, task-head specialization):
   1. Generalization gain: Governed by the Section 8.1 lift_bps formula with BirdNET+ `base_lift_bps = 900` (pre-code default).
   2. Provenance and memory loss: Exact recording site timestamps and single-event acoustic callbacks are erased from the active sortie ring buffer P2 (20,480 KB total).
3. BioCLIP ViT-B/16 (N_max = 1,000 shards, 640,000 B raw to 2,883,648 B pack, task-head specialization):
   1. Generalization gain: Governed by the Section 8.1 lift_bps formula with BioCLIP `base_lift_bps = 1200` (pre-code default).
   2. Provenance and memory loss: Fine-grained specimen tags and companion dialogue callback anchors are lost unless backed up outside the 10 GB (10,240 MB) active working-set quota.
4. Companion sub-shard impact (Option C unified budget; bound inside canonical 10,240 MB Pod partition, mirrored to LANE-M Sec 25.1 PROP-PERC-03):
   1. TACTICAL_COUNTER (128 to 512 MB) and MEDICAL_CONSTRAINT (128 to 384 MB) packs reside strictly inside STAGED_MODEL_SHARD_LIB (2,048 MB hot cap; max combined 896 MB <= 2,048 MB) and permit lossy compilation only after deterministic regression_delta_f32 stays non-negative.
   2. SHARED_BOND (1,024 to 4,096 MB) episodic anchors occupy at most 1,152 MB hot inside STAGED_MODEL_SHARD_LIB (leaving zero over-commitment above 2,048 MB) with any remainder (up to 2,944 MB) pinned in the 8 TB NVMe RAID cold archive outside the 10,240 MB active working-set quota. SHARED_BOND anchors are never implicitly deleted by compilation; purging source shards linked to SHARED_BOND requires explicit player confirmation because deletion permanently severs callback dialogue provenance.
8.2 Three-State Retention, Deletion, and Rollback Policy
Every compiled_skill_pack records a retention state tied to Pod cold storage. Single canonical Pod 10,240 MB (10.0 GB) active working-set partition (shared verbatim with LANE-M Sec 25.1 PROP-PERC-03, zero double-allocation across lanes): PINNED_OS_FW_SCHEMA = 1,024 MB; PINNED_ACTIVE_ZONE_STATE = 2,048 MB; QUARANTINE_MANA_RELAY = 1,024 MB; LRU_RECENT_LOGS_INDEX = 2,048 MB; DISTILL_SCRATCH_BUFFER = 2,048 MB; STAGED_MODEL_SHARD_LIB = 2,048 MB; exact sum = 10,240 MB / 10.0 GB. All cold provenance logs, raw sortie history, inactive shard archives, and SHARED_BOND cold overflow spill exclusively to the 8 TB NVMe RAID outside the 10,240 MB active working-set quota:
1. COLD_ARCHIVED_REVERSIBLE: All constituent raw vector_shard entries remain intact in Pod 8 TB NVMe RAID cold storage. Rollback restores the prior uncompiled shard pool (up to 10,000 entries / 6,250.00 KB active ceiling), evicts the compiled_skill_pack slot, and rebuilds the IVF-flat scratch index inside the 1,942.0 KB overhead budget.
2. PRUNED_IRREVERSIBLE: Source shards were deleted by player hygiene, quota eviction, or explicit purge after compilation. The compiled_skill_pack remains executable for inference if parent_backbone_hash matches, but exact episodic provenance and k-NN recovery are permanently lost.
3. ROLLBACK_BLOCKED_MISSING_SOURCE: Rollback is requested on a pack whose constituent shards are missing or failed CRC32 verification. System fails closed, preserves the current active pack, emits ERR_SOURCE_SHARDS_PURGED, and flags legibility_score_f32 degradation without crashing or synthesizing fabricated shards.
8.3 Canonical Error Codes and Hardware Guardrails
1. ERR_INSUFFICIENT_SHARDS: Batch size < N_min (64 entries, 40.00 KB).
2. ERR_SOURCE_SHARDS_PURGED: Rollback attempted when source shards are deleted or CRC32-corrupt.
3. ERR_COMPILE_LINK_NONE: Compile or hot-swap attempted in Zone 7B (link_tier = NONE, 80 W geothermal tap).
4. ERR_BACKBONE_HASH_MISMATCH: Pack parent_backbone_hash diverges from the active perception backbone.
5. SAL-07 wear guard: When nand_pe_wear >= 0.80 inside the 64.0 GB raw flash (8.0 GB / 12.50% wear-leveling reserve), compilation writes and archive flushes batch at macro_world_tick = 2,160,000 (6.0 hr at 100 Hz).
8.4 Verification Tag and Locked Invariants
Status: implemented-unverified (no self-closing; pending verifier_25_55 review).
Locked invariants preserved: humanoid two-arm prime body, Option 3 mana-inert start with 2-tick (20 ms) contactor fallback (LANE-B Sec 23), Act 1 (Zones 0-4) strictly zero-sapient, zero runtime LLM, pre-code specification scope only (G-SCOPE-01).
Automated Python check: Offline repo validators run (extra_builder_3, 2026-12-29; arithmetic cross-checked inline; awaiting independent verifier closure).
End of Section 8 (PROP-SKILL-02).
Section: ADVERSARIAL-AUDIT-FIX-2026-12-27
Status: implemented-unverified (pending verifier_25_55 review).
Audit Items Applied: F-01 (Section 8.2 Pod 10,240 MB quota reconciled to canonical additive partition mirrored from LANE-A), F-06 (Section 7.1 and 8.1 BirdNET+ W8A16 LoRA delta aligned to 64-byte block exact 1,191,168 B, 1,191,232 B total), and F-07 (Section 8.1 storage expansion break-even thresholds and unified deterministic lift_bps formula applied). Pre-code specification scope preserved, zero banned separators.

## Bidirectional Cross-Lane Entity Parity Rules (GOV-A03 / T1-ENTITY-01)
Status: `implemented_unverified` (producer session `extra_builder_3`, pending independent verifier review).
Defines the bidirectional reconciliation contract for shared entity IDs referenced across `docs/lanes/`, `assets/`, and `data/slices/` so neither forward references nor reverse orphan entries drift silently.

- `ENT-FWD-01`:
  - source_set: Crafting/item references in `LANE-H`
  - target_set: Canonical ID definitions in `LANE-F` / `assets/`
  - failure_condition: Referenced item, reagent, or station ID lacks a defining record
- `ENT-REV-01`:
  - source_set: Normative item/station records in `LANE-F`
  - target_set: Recipe, loot, or site usage in `LANE-H` / `LANE-I`
  - failure_condition: Defined ID has zero downstream usage and zero `reserved` tag
- `ENT-UNIT-01`:
  - source_set: Recipe mass, energy, and time units
  - target_set: Canonical unit table in `assets/constants.json`
  - failure_condition: Unit mismatch or unscaled conversion between lanes

### Verifier Reconciliation Contract
- Run both `ENT-FWD-01` and `ENT-REV-01` on every cross-lane ticket closure; one-way existence checks never satisfy `T1-ENTITY-01`.
- Flag orphan definitions for explicit `reserved` tagging or removal rather than silent carry-over.


## Engine-Question Quarantine Rules (GOV-B08)
Status: `implemented_unverified` (producer session `extra_builder_3`, pending independent verifier review).
Names the quarantine check keeping engine-specific locks, camera rigs, shader models, and mesh topology out of the engine-agnostic core spine (`docs/lanes/`, `assets/`, `data/slices/`).

| Quarantine ID | Prohibited Core-Spine Spec | Allowed Location | Remediation |
| :--- | :--- | :--- | :--- |
| `ENG-Q-01` | Engine lock (named runtime, plugin API, or proprietary save format) | Adapter or prototype notes outside core spine | Replace with abstract data contract |
| `ENG-Q-02` | Camera rig or FoV/projection parameters | Presentation/UX reference docs | Strip numeric camera lock from rule tables |
| `ENG-Q-03` | Shader graph, render pass, or mesh LOD/polycount budget | Visual benchmark appendix | Express requirement as material/visibility intent only |

### Verifier Check
- Scan normative core-spine edits for `ENG-Q-01..03` violations and reject closure if an engine-bound specification enters `docs/lanes/`, `assets/`, or `data/slices/`.

## Post-Closure Scope Check and Anti-Proxy Rules (INTAKE-11-11 / PROP-CHK-10)
Status: `implemented_unverified` (producer session `extra_builder_3`, pending independent verifier review).
Replaces dispatch-share proxy metrics with structural post-closure scope checks verifying that closed tickets actually changed their named target artifact within authorized lane boundaries.

| Check ID | Rejected Proxy Metric | Required Structural Post-Closure Check | Failure Outcome |
| :--- | :--- | :--- | :--- |
| `PCS-01` | Ticket dispatch share or wake count | Non-empty diff touching the ticket's declared target path | Reopen ticket as unfulfilled |
| `PCS-02` | Raw commit or line count | Change lands strictly inside authorized role lane scope | Flag cross-lane scope drift |
| `PCS-03` | Producer self-declared pass string | Matching verifier verdict anchor plus validator exit code 0 | Hold at `implemented_unverified` |


## Multiplicative Chemistry and Physics State-Transition Matrix (GAP-BOTW-07)
Status: `implemented_unverified` (producer session `extra_builder_3`, pending independent verifier review).
Defines a deterministic, zero-runtime-LLM pairwise reaction matrix for crafting, improvisation, and field experimentation across `LANE-H` (compatible with Option 3 mana-inert start and Act 1 zero-sapient scope).

### 1. Pairwise Material / Stimulus Transition Matrix
State tokens: `DRY`, `WET`, `OIL_COATED`, `ENERGIZED`, `FROZEN`, `CHARRED`. Stimuli evaluate in fixed priority order: `ARC` -> `HEAT` -> `COLD` -> `WATER` -> `FORCE`.

| Current State | Stimulus | Resulting State | Deterministic Effect / Hazard Multiplier |
| :--- | :--- | :--- | :--- |
| `DRY` | `WATER` | `WET` | Suppresses ignition; lowers electrical resistance for subsequent `ARC` |
| `WET` | `ARC` | `ENERGIZED` | Multiplies arc/short fault hazard by `3.0x`; flashes minor steam puff |
| `WET` | `COLD` | `FROZEN` | Rigidly locks moving latches/valves; increases brittle shatter susceptibility (`1.5x` `FORCE`) |
| `OIL_COATED` | `HEAT` | `CHARRED` | Sustains rapid burn cycle; emits dense soot plume masking sightline |
| `OIL_COATED` | `WATER` | `OIL_COATED` | Hydrophobic separation; runoff spreads flammable slick downslope |
| `FROZEN` | `HEAT` | `WET` | Thaw transition; releases trapped valve pin after latent-heat delay tick |
| `FROZEN` | `FORCE` | `DRY` (fractured) | Brittle fracture; cracks ceramic/timber seal without high torque |
| `ENERGIZED` | `WATER` (grounded) | `DRY` (quenched) | Safe discharge only when copper ground strap is bonded; otherwise spikes `ARC` |

### 2. Conservation and Determinism Invariants
- `CHEM-MX-01`: Every reaction consumes a measurable stimulus delta (Wh, heat ticks, force impulse, or reagent mass); zero net energy gain or perpetual-motion loops.
- `CHEM-MX-02`: Ambiguous simultaneous stimuli resolve strictly by fixed precedence (`ARC` > `HEAT` > `COLD` > `WATER` > `FORCE`), guaranteeing identical outputs across platforms.
- `CHEM-MX-03`: Unlisted `(State, Stimulus)` pairs remain explicit no-ops leaving material state unchanged and emitting a concise diegetic feedback cue.
- `CHEM-MX-04`: Reactions operate purely on physical/chemical state tags (`0` mana draw on Option 3 player chassis; zero runtime LLM).

### 3. Verifier Check
- Confirm every row in the transition table specifies a distinct `(Current State, Stimulus)` key, concrete `Resulting State`, and deterministic hazard/effect rule with zero banned separators.

## RUNE-ENCHANT-01: Weapon and Armor Rune-Inlay Enchantment System

Owner ticket: `RUNE-ENCHANT-01` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `GEAR-HUMAN-01` (host items), `CAST-HUMAN-01` (human biological spark vs bot external crystal feed), `MANA-ECON-01` (crystal, chalk, and mineral ink substrate costs).

### Orthogonal Axes and Exact Member Enums

- `circuit_function`: `THERMAL_ROUTING`, `ARC_DELIVERY`, `SHOCK_DAMPING`, `WARD_SCATTER`
- `host_item_class`: `BOT_TOOL_MELEE`, `HUMAN_WEAPON`, `ARMOR_PLATE_SHIELD`, `BOOTS_OR_RIG_FRAME`
- `inlay_mode`: `PASSIVE_GEOMETRY`, `ACTIVE_CRYSTAL_FED`, `HYBRID_SPARK_ASSISTED`, `OVERCLOCKED_SINGLE_USE`
- `wear_state`: `FRESH_ETCHED`, `DERATED_DRIFT`, `BURNOUT_SCORCHED`, `SCRAPPED_RE_ETCH`

### Deterministic Mode Separation and Illegal Transitions

- Passive vs active budgets: `PASSIVE_GEOMETRY` routes thermal, shock, or interference flux purely via trace geometry with zero finite charge drain and graceful degradation under nicking, whereas `ACTIVE_CRYSTAL_FED` draws finite crystal charge per activation and falls back to inert metal when depleted.
- Hybrid spark parity: `BOT_TOOL_MELEE` cannot execute `HYBRID_SPARK_ASSISTED` via an internal biological spark; bot-mounted inlays run on external crystal or electric feed only (Option 3 mana-inert lock).
- Overclock transition: `OVERCLOCKED_SINGLE_USE` cannot remain `FRESH_ETCHED` after firing its single overclock discharge; it transitions deterministically to `BURNOUT_SCORCHED` or `SCRAPPED_RE_ETCH`.
- Scrapped gate: `SCRAPPED_RE_ETCH` cannot deliver nominal active `ARC_DELIVERY` or `WARD_SCATTER` output prior to bench re-etch maintenance billed under `MANA-ECON-01`.

### Wear Cycle Progression (Anti-Shallow Baseline)

| `wear_state` | Performance & Routing | Heat / Shock Coupling | Maintenance Action (`MANA-ECON-01`) |
| --- | --- | --- | --- |
| `FRESH_ETCHED` | 100% nominal circuit efficiency | Tight bleed path, minimal stray arc | Routine chalk wipe and dry check |
| `DERATED_DRIFT` | Reduced output, slight timing jitter | Partial hotspot along chipped groove | Light trace dress and ink touch-up |
| `BURNOUT_SCORCHED` | Active feed locked out; passive routes at reduced margin | Elevated back-heat or recoil spike | Full groove grind and crystal swap |
| `SCRAPPED_RE_ETCH` | Inert; zero nominal `ARC_DELIVERY` or `WARD_SCATTER` | Discontinuous path, fault-arc risk | Complete strip, re-etch, and bench proof |

## BOTW-NEW-08: Companion Ration/Elixir Buff Stacking, Overwrite Precedence and Rest-Tick Decay (Multiplying 4-Axis Matrix)

Status: `implemented_unverified` (producer session `extra_builder_3`, pending independent verifier review).
Cross-references: `GEAR-HUMAN-01` (`LANE-F` loadout baselines), `LANE-C` economy supply reserves, `assets/coverage/economy.json`.
Scope guard: Human companion consumables and downtime rations/elixirs only (Act 2+ sapient companions; zero unmanned Prime Body biological digestion). Zero runtime LLM APIs; pre-code spec only.

### Orthogonal Axes and Exact Member Enums (4 x 4 x 4 x 4 = 256 States)

- `buff_channel`: `THERMAL_INSULATION`, `STAMINA_RECOVERY`, `STEALTH_QUIET`, `RESIST_TOXIN`
- `input_quality_band`: `CRUDE_FIELD_MIX`, `STANDARD_RECIPE`, `REFINED_PURIFIED`, `SPOILED_RISK`
- `stacking_policy`: `HIGHEST_TIER_WINS`, `EXTEND_DURATION_CAP`, `LATEST_OVERWRITE`, `MUTUALLY_EXCLUSIVE`
- `time_passage_mode`: `REALTIME_ACTIVE`, `SHORT_REST_CAMP`, `FULL_SLEEP_DAWN`, `FAST_TRAVEL_JUMP`

### Canonical Quality Scaling & Buff Precedence Table

| `buff_channel` | `CRUDE_FIELD_MIX` (0.65x) | `STANDARD_RECIPE` (1.00x) | `REFINED_PURIFIED` (1.35x) | `SPOILED_RISK` (hazard) | Default `stacking_policy` |
| --- | --- | --- | --- | --- | --- |
| `THERMAL_INSULATION` | Tier 1 (+3 C margin, 900 s) | Tier 2 (+6 C margin, 1,800 s) | Tier 3 (+9 C margin, 2,700 s) | Tier 0 (no bonus; mild chill penalty) | `MUTUALLY_EXCLUSIVE` |
| `STAMINA_RECOVERY` | Tier 1 (+10% regen, 600 s) | Tier 2 (+20% regen, 1,200 s) | Tier 3 (+30% regen, 1,800 s) | Tier 0 (-10% regen; nausea flag) | `HIGHEST_TIER_WINS` |
| `STEALTH_QUIET` | Tier 1 (-2 dB footstep, 600 s) | Tier 2 (-4 dB footstep, 1,200 s) | Tier 3 (-6 dB footstep, 1,800 s) | Tier 0 (+2 dB cough alert risk) | `EXTEND_DURATION_CAP` |
| `RESIST_TOXIN` | Tier 1 (+15% filter, 900 s) | Tier 2 (+30% filter, 1,800 s) | Tier 3 (+45% filter, 2,700 s) | Tier 0 (+10% toxin tick risk) | `LATEST_OVERWRITE` |

### Stacking Policy Semantics (Anti-Collapse Rule)

- `HIGHEST_TIER_WINS`: Overlapping buff in the same `buff_channel` retains the strictly higher tier magnitude; on tie, keeps the longer remaining duration. Zero additive or multiplicative stacking beyond a single active slot.
- `EXTEND_DURATION_CAP`: Overlapping buff of equal or lower tier adds its remaining duration up to a hard cap of `3,600 s` (1.0 hr), never unbounded infinity.
- `LATEST_OVERWRITE`: Newly consumed elixir replaces the prior entry in that channel deterministically (including replacing a higher tier if the player deliberately swaps formulas).
- `MUTUALLY_EXCLUSIVE`: A channel group holds at most 1 active buff at a time; attempting to apply a second concurrent buff replaces or rejects according to the channel lock.

### Proportional Rest-Tick and Fast-Travel Decay

- `remaining_s_after = max(0, remaining_s_before - elapsed_ticks_seconds)` across all 4 `time_passage_mode` regimes:
  - `REALTIME_ACTIVE`: deducts exact wall-sim elapsed seconds per base tick (`10 ms/tick`).
  - `SHORT_REST_CAMP`: deducts `1,800 s` (30 min camp pause); expires Tier 1/2 short buffs deterministically.
  - `FULL_SLEEP_DAWN`: deducts `21,600 s` (6.0 hr macro world tick slot); expires all standard consumables cleanly.
  - `FAST_TRAVEL_JUMP`: deducts exact route travel duration in seconds (zero timer freeze exploit; buffs shorter than route duration arrive expired).

### Illegal-Combo Guardrails

- `SPOILED_RISK` cannot output `REFINED_PURIFIED` maximum tier bonus without passing an explicit decontamination recipe step first.
- `MUTUALLY_EXCLUSIVE` channels cannot hold two active simultaneous buffs in companion state.
- `FAST_TRAVEL_JUMP` cannot preserve `remaining_s_after == remaining_s_before` when route duration is strictly positive.

### Verification Checks (Pre-Code Spec Contract)

- Stacking test: consuming two `STAMINA_RECOVERY` elixirs obeys `HIGHEST_TIER_WINS` (no unbounded stacking) and `STEALTH_QUIET` obeys `EXTEND_DURATION_CAP` (`<= 3,600 s`).
- Decay test: `FAST_TRAVEL_JUMP` with elapsed duration exceeding `remaining_s_before` transitions buff state cleanly to expired (`remaining_s_after == 0`).

## SUBN-NEW-05: Partial Fragment-Scan State, Scan-Exposure Risk and Duplicate-to-Salvage Conversion (4 x 4 x 4 x 4 = 256 States)

Models multi-part blueprint fragment scanning where incomplete scans carry partial knowledge, scanning exposes the bot to hazards, and duplicates yield salvage.

### Fragment-Scan and Salvage Axes (SUBN-NEW-05)

- `exposure_profile`: `SAFE_SHELTERED`, `LOW_PATROL_RISK`, `ACTIVE_HAZARD_TICK`, `LINE_OF_SIGHT_AMBUSH`
- `fragment_integrity`: `INTACT_CLEAN`, `SCORCHED_PARTIAL`, `CORRODED_FRAGILE`, `SEALED_OBSTRUCTED`
- `recovery_disposition`: `LOG_ONLY_CLUE`, `PARTIAL_BLUEPRINT`, `FULL_RECIPE_UNLOCK`, `DUPLICATE_TO_SALVAGE`
- `scan_completion_band`: `UNSCANNED_0`, `PARTIAL_33_TO_66`, `NEAR_COMPLETE_90`, `UNLOCKED_100`

### Cross-Axis Mechanics and Guardrails (SUBN-NEW-05)

- fragment_integrity x scan_completion_band determines how many physical fragments complete a blueprint.
- DUPLICATE_TO_SALVAGE prevents redundant late-game scans from feeling dead by yielding bounded precursor material.

### Illegal-Combo Guardrails (SUBN-NEW-05)

- UNSCANNED_0 cannot grant FULL_RECIPE_UNLOCK without completing required fragment threshold.
- SEALED_OBSTRUCTED cannot complete high-speed silent scanning under zero tool prep.

### Fragment-Scan Verification Checks (SUBN-NEW-05)

- State test confirms duplicate scan after UNLOCKED_100 emits DUPLICATE_TO_SALVAGE.
- Exposure test verifies ACTIVE_HAZARD_TICK progresses during scan channel.
