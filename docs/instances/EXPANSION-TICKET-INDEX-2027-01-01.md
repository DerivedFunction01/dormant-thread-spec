# Expansion Ticket Index (2027-01-01)

Index and multiplying dimensions matrix for all 14 `todo` tickets filed on top of patch chain `3f33bd3` -> `0b21cfe` -> `84d7ad4` -> `ccf59f2` -> `841f68a` -> `616f1b2`.
Every ticket remains `todo` with `anti_shallow_gate: true`, zero self-grading, and zero closures.
All 12 domain tickets mirror the orthogonal multiplying standard set by `OPEN-PREOP-01` and `OPEN-WAKE-MATRIX-01`.
Owner lock: the mana architecture (`MANA-ECON-01`, `CAST-HUMAN-01`) is strictly HYBRID (small human internal biological driver/pool plus external mined crystals, chalk/ink substrates, and rune circuits; Option 3 player bot stays mana-inert with zero internal pool).

## Ticket Summary (14 Filed, All `todo`)

1. `MANA-DISC-01` (owner: `narrative`, priority: `P1`, severity: `blocking`, deps: `OPEN-PREOP-01, OPEN-WAKE-MATRIX-01`): Replaces 8 pending authored log stubs, authors the hybrid Act 1 mana-discovery beat, and unifies mana_discovery_origin and flag.mana_compute_origin across SSOT and storyline graph using 5 orthogonal multiplying dimensions.
2. `MANA-ECON-01` (owner: `systems`, priority: `P1`, severity: `blocking`, deps: `MANA-DISC-01`): Owner-locked HYBRID mana model (human small internal bio driver + external crystals/chalk/circuits; Option 3 mana-inert bot) with closed-loop supply-line economy.
3. `CAST-HUMAN-01` (owner: `systems`, priority: `P1`, severity: `blocking`, deps: `MANA-ECON-01, GAP-FRIR-10`): Owner-locked HYBRID human casting limits (internal bio driver + external crystal/chalk substrates; Option 3 mana-inert bot), folk-vs-guild parity, Pod compile drift, and LANE-B:483-487 letter fix.
4. `TECH-TREE-01` (owner: `systems`, priority: `P1`, severity: `blocking`, deps: `MANA-ECON-01, CAST-HUMAN-01`): Expands the 7-node tech_tree_graph into a fully costed, acyclic prerequisite DAG linked bidirectionally to LANE-H recipes, LANE-B spells, and SAL-07 offload triggers.
5. `BESTIARY-WIRE-01` (owner: `world_merger`, priority: `P1`, severity: `blocking`, deps: `GATE-XWIRE-01, NOISE-SIG-01`): Wires 7 unwired Act 1 mana-reactive fauna species into slice discovery trails and cures 20 thin and 10 empty stubs in assets/coverage/bestiary.json using 5 orthogonal dimensions.
6. `SITE-ARCH-01` (owner: `world_merger`, priority: `P1`, severity: `blocking`, deps: `TRACE-DECAY-01, SALVAGE-ECON-01`): Replaces generic RUIN-01..09 and CAMP-01..07 framing with a 6-archetype multiplying matrix linking decay states, physical mana clues, hazards, and salvage profiles.
7. `GEAR-HUMAN-01` (owner: `systems`, priority: `P1`, severity: `blocking`, deps: `WORLD-SIM-MORTALITY-01, NOISE-SIG-01`): Authors human weapon/armor/shield/consumable stat blocks, numeric max_party_size caps, and resolves the LANE-J:203 Subagent-Assisted Flanking Bonus across 6 orthogonal dimensions.
8. `WORLD-SIM-MORTALITY-01` (owner: `systems`, priority: `P1`, severity: `blocking`, deps: `MANA-ECON-01`): Reconciles permanent named-ally mortality vs forced envoy retreat in LANE-E and couples off-screen simulation ticks to real loadouts, supplies, depletion, and fauna blooms.
9. `GATE-XWIRE-01` (owner: `sim_harness`, priority: `P1`, severity: `blocking`, deps: `none`): Adds a deterministic cross-lane validator catching declared entities that are absent from authored slices or stuck in thin/empty coverage stubs.
10. `SALVAGE-ECON-01` (owner: `systems`, priority: `P2`, severity: `non_blocking`, deps: `MANA-ECON-01`): Models non-renewable precursor salvage vs renewable extraction, repair bottlenecks, and convoy ambush risks across 4 orthogonal economic dimensions.
11. `NOISE-SIG-01` (owner: `systems`, priority: `P2`, severity: `non_blocking`, deps: `MANA-ECON-01`): Unifies EM, acoustic, thermal, and mana-flux emissions into one shared detection field read differently by fauna (B-02, B-05, B-09, B-25) and Act 2+ factions.
12. `TRACE-DECAY-01` (owner: `world_merger`, priority: `P2`, severity: `non_blocking`, deps: `WORLD-SIM-MORTALITY-01`): Translates elapsed_time_band and off-screen ticks into deterministic physical scars, shifted market prices, and degraded rumors across 4 orthogonal dimensions.
13. `OPEN-MATRIX-P2-01` (owner: `narrative`, priority: `P2`, severity: `non_blocking`, deps: `OPEN-PREOP-01, OPEN-WAKE-MATRIX-01`): Closes the 4 minor P2 polish notes carried forward from the Round 3 Critic review on 616f1b2.
14. `MOB-SOC-01` (owner: `world_merger`, priority: `P1`, severity: `blocking`, deps: `BESTIARY-WIRE-01, NOISE-SIG-01, SITE-ARCH-01`): Defines sub-intelligent, pack, mimic, and proto-tool mob ecology bridging dumb fauna and human towns under the Act 1 zero-sapient rule across 4 orthogonal dimensions.

## Multiplying Dimensions Matrix (12 Domain Tickets)

Each domain ticket defines orthogonal enum axes, combinatorial cross-effects, illegal-combo guardrails, and an anti-collapse rule requiring distinct mechanical outcomes across combinations.

### `MANA-DISC-01`
- Orthogonal axes (5): `attribution_frame` (4), `discovery_channel` (4), `origin_flag_target` (4), `route_slot_reveal` (8), `signal_confidence` (3)
- Theoretical Cartesian cardinality: 1536 states (bounded by explicit illegal-combo guardrails)
- Adjacent system interactions: lanes `narrative`, `systems`, `world_merger`
- Anti-collapse rule: Each distinct (discovery_channel, signal_confidence, attribution_frame) combination must emit a distinct telemetry artifact, diagnostic hypothesis tag, and flag transition; collapsing all 8 route reveal slots into generic placeholder or identical sensor-beep logs fails the gate.

### `MANA-ECON-01`
- Orthogonal axes (6): `actor_class` (4), `logistics_stage` (5), `mana_architecture_model` (1), `scarcity_regime` (4), `substrate_form` (4), `driver_channel` (3)
- Theoretical Cartesian cardinality: 960 states (bounded by explicit illegal-combo guardrails)
- Adjacent system interactions: lanes `systems`, `world_merger`, `narrative`
- Anti-collapse rule: Switching driver_channel or scarcity_regime must produce measurably different unit costs, depletion rates, and settlement solvency flags across guild, village, caravan, and mana-inert bot actors; treating humans and the mana-inert bot as using identical mana pools fails the gate.

### `CAST-HUMAN-01`
- Orthogonal axes (6): `age_curve_band` (4), `execution_mode` (4), `fatigue_band` (4), `substrate_condition` (4), `tradition_tier` (4), `casting_driver_source` (3)
- Theoretical Cartesian cardinality: 3072 states (bounded by explicit illegal-combo guardrails)
- Adjacent system interactions: lanes `systems`, `narrative`
- Anti-collapse rule: At least 4 distinct (tradition_tier, execution_mode, fatigue_band) triples must yield different chant-timing windows, energy/burnout costs, and misfire failure modes; folk runes may not be strictly dominated cosmetic flavor nor free bypasses of guild/Pod budgets.

### `TECH-TREE-01`
- Orthogonal axes (5): `chassis_tier` (4), `pod_fleet_tier` (4), `power_tier` (4), `sal07_offload_state` (4), `station_tier` (4)
- Theoretical Cartesian cardinality: 1024 states (bounded by explicit illegal-combo guardrails)
- Adjacent system interactions: lanes `systems`, `world_merger`
- Anti-collapse rule: Every expanded node beyond the 7 bare seeds in graph/storyline.json:6548-6663 must specify explicit Wh, kg, material input costs, tier prerequisites across all 5 axes, SAL-07 offload trigger behavior, and bidirectional links to LANE-H and LANE-B; nodes that share identical placeholder costs or omit reverse links fail the gate.

### `BESTIARY-WIRE-01`
- Orthogonal axes (5): `behavioral_state` (4), `mana_cue_channel` (4), `player_interaction_outcome` (4), `slice_band` (6), `species_id` (8)
- Theoretical Cartesian cardinality: 3072 states (bounded by explicit illegal-combo guardrails)
- Adjacent system interactions: lanes `world_merger`, `narrative`, `systems`
- Anti-collapse rule: Every one of the 7 named unwired species (B-24, B-02, B-25, B-27, B-21, B-18, B-05) must carry unique species-specific physical/sensory mana cues and distinct behavioral triggers across slices; replacing 'thin'/'empty' stubs with copy-pasted template sentences fails the gate.

### `SITE-ARCH-01`
- Orthogonal axes (6): `elapsed_decay_state` (4), `hazard_profile` (4), `mana_clue_class` (4), `salvage_tier` (4), `site_archetype` (6), `site_series_origin` (3)
- Theoretical Cartesian cardinality: 4608 states (bounded by explicit illegal-combo guardrails)
- Adjacent system interactions: lanes `world_merger`, `narrative`, `systems`
- Anti-collapse rule: Each of the 6 site_archetype values must exhibit distinct mana clues, distinct hazard mitigation requirements, and distinct salvage yield distributions across decay states; renaming one generic town template 6 times fails the gate.

### `GEAR-HUMAN-01`
- Orthogonal axes (6): `actor_role` (4), `consumable_loadout` (4), `flanking_sensor_assist` (3), `party_deployment_mode` (4), `protection_class` (4), `weapon_class` (4)
- Theoretical Cartesian cardinality: 3072 states (bounded by explicit illegal-combo guardrails)
- Adjacent system interactions: lanes `systems`, `world_merger`
- Anti-collapse rule: Guards, raiders, scouts, and named personas must each produce distinct combat/skirmish stat vectors and consumption rates; replacing human equipment with copied bot TOOL-01..14 stats or leaving flanking bonuses qualitative fails the gate.

### `WORLD-SIM-MORTALITY-01`
- Orthogonal axes (5): `calamity_tick_state` (4), `deployment_context` (4), `mortality_regime` (3), `offscreen_tick_resolution` (4), `supply_reserve_band` (3)
- Theoretical Cartesian cardinality: 576 states (bounded by explicit illegal-combo guardrails)
- Adjacent system interactions: lanes `systems`, `narrative`, `world_merger`
- Anti-collapse rule: Running identical off-screen ticks under FULL_PROVISIONS vs DEPLETED_NO_CHALK_OR_WATER or CALM_BASELINE vs FAUNA_BLOOM_SURGE must yield numerically distinct patrol attrition, supply reserves, and retreat/casualty records; static scripted events regardless of loadouts and stocks fail the gate.

### `SALVAGE-ECON-01`
- Orthogonal axes (4): `bottleneck_type` (4), `extraction_site_type` (4), `resource_class` (4), `route_risk_band` (4)
- Theoretical Cartesian cardinality: 256 states (bounded by explicit illegal-combo guardrails)
- Adjacent system interactions: lanes `systems`, `world_merger`
- Anti-collapse rule: Non-renewable precursor salvage and renewable extraction must follow mathematically distinct depletion/recovery curves, and ambush risk must alter net delivered price and faction contention rather than acting as cosmetic flavor.

### `NOISE-SIG-01`
- Orthogonal axes (4): `emitter_source` (5), `receiver_class` (5), `signal_channel` (4), `terrain_attenuation` (4)
- Theoretical Cartesian cardinality: 400 states (bounded by explicit illegal-combo guardrails)
- Adjacent system interactions: lanes `systems`, `world_merger`
- Anti-collapse rule: Switching emitter_source or terrain_attenuation must produce measurably different detection radii across at least 3 receiver_class targets; collapsing all sensors into one scalar 'alert_level' fails the gate.

### `TRACE-DECAY-01`
- Orthogonal axes (4): `economic_drift` (4), `elapsed_band` (4), `rumor_fidelity` (4), `scar_surface` (4)
- Theoretical Cartesian cardinality: 256 states (bounded by explicit illegal-combo guardrails)
- Adjacent system interactions: lanes `world_merger`, `narrative`
- Anti-collapse rule: Advancing elapsed_band or off-screen tick count must deterministically mutate at least one physical scar state, one price/stock index, and one rumor fidelity tier; static flavor text that ignores elapsed time fails the gate.

### `MOB-SOC-01`
- Orthogonal axes (4): `cognition_tier` (4), `social_structure` (5), `mana_relation` (5), `player_interaction` (5)
- Theoretical Cartesian cardinality: 500 states (bounded by explicit illegal-combo guardrails)
- Adjacent system interactions: lanes `world_merger`, `narrative`, `systems`
- Anti-collapse rule: At least 4 distinct (cognition_tier, social_structure, mana_relation, player_interaction) vectors must produce distinct AI/encounter routines, habitat placements in SITE-ARCH-01 sites, and NOISE-SIG-01 reaction thresholds; treating all non-human fauna as undifferentiated combat mobs fails the gate.

## Concrete Utility and Polish Tickets (Non-Dimensional)

### `GATE-XWIRE-01`
- Scope: Automated cross-lane validator in `tools/gate/` enforcing declared-vs-slice-wired parity across Act 1 fauna (`B-XX`), site archetypes (`RUIN-01..09`, `CAMP-01..07`), discovery route slots, and `tech_tree_graph` nodes.
- Key blind spot closed: Live check on `616f1b2` confirms 0 `B-XX` matches in `data/slices/slice_01..slice_06`, 20 `thin` and 10 `empty` stubs in `assets/coverage/bestiary.json`, and 8 `pending authored log` lines in `docs/narrative_bible/discovery_pacing_curve.md:7-14`.

### `OPEN-MATRIX-P2-01`
- Scope: Closes the 4 minor P2 notes carried forward from Round 3 Critic on `616f1b2` (`README.md:23` Round 3 label, contiguous `elapsed_time_band` brackets closing days 7 to 30 and months 11 to 12, explicit `flag.mana_compute_origin` writes in Candidate #3 and Candidate #4 `flag_delta`, and Candidate #3 multi-year duty-cycle sleep-draw parameter).

## Mana-Combat Gear Entries (Cross-Seed, Anchor Cure)

### `MANA-AMMO-01`
- Scope: Swappable crystal-core munitions (quartz-core bolts, thermal/exothermic capsules, arc-core darts, endothermic/frost sinks, kinetic impulse shells) fired via mechanical or electric primer instead of internal mana-pool casting (deps: `MANA-ECON-01`, `GEAR-HUMAN-01`, `BOTW-NEW-01`).
- Orthogonal axes (4): `casing_shielding` (4), `payload_element` (4), `primer_trigger` (4), `shot_resolution` (4).
- Lane anchors: `docs/lanes/LANE-B-RUNE-MAGIC-SPEC.md:306`, `docs/lanes/LANE-J-COMBAT-STEALTH-DETECTION.md:532`, `assets/coverage/rune_magic.json:1`.

### `RUNE-ENCHANT-01`
- Scope: Etched or bolted-on rune circuitry on handheld weapons and armor separating passive geometry routing from active crystal-fed inlays with finite charge, burnout, and re-etch maintenance (deps: `GEAR-HUMAN-01`, `CAST-HUMAN-01`, `MANA-ECON-01`).
- Orthogonal axes (4): `circuit_function` (4), `host_item_class` (4), `inlay_mode` (4), `wear_state` (4).
- Lane anchors: `docs/lanes/LANE-B-RUNE-MAGIC-SPEC.md:67`, `docs/lanes/LANE-B-RUNE-MAGIC-SPEC.md:2152`, `docs/lanes/LANE-H-CRAFTING-EXPERIMENTATION-RECIPES.md:833`.

## Execution Wave Order and Dependency Graph

1. Wave 1 (Foundations, Zero Blockers): `GATE-XWIRE-01`, `MANA-DISC-01` (after `OPEN-PREOP-01` and `OPEN-WAKE-MATRIX-01`), `OPEN-MATRIX-P2-01`
2. Wave 2 (Hybrid Mana Economy, Mortality, Detection): `MANA-ECON-01` (depends on `MANA-DISC-01`), `WORLD-SIM-MORTALITY-01` (depends on `MANA-ECON-01`), `NOISE-SIG-01` (depends on `MANA-ECON-01`)
3. Wave 3 (Hybrid Casting, Tech DAG, Scarcity, Decay): `CAST-HUMAN-01` (depends on `MANA-ECON-01`, `GAP-FRIR-10`), `TECH-TREE-01` (depends on `MANA-ECON-01`, `CAST-HUMAN-01`), `SALVAGE-ECON-01` (depends on `MANA-ECON-01`), `TRACE-DECAY-01` (depends on `WORLD-SIM-MORTALITY-01`)
4. Wave 4 (Slice Wiring, Archetypes, Human Loadouts, Social Mobs): `BESTIARY-WIRE-01` (depends on `GATE-XWIRE-01`, `NOISE-SIG-01`), `SITE-ARCH-01` (depends on `TRACE-DECAY-01`, `SALVAGE-ECON-01`), `GEAR-HUMAN-01` (depends on `WORLD-SIM-MORTALITY-01`, `NOISE-SIG-01`), `MOB-SOC-01` (depends on `BESTIARY-WIRE-01`, `NOISE-SIG-01`, `SITE-ARCH-01`)

## Governance Notes

- Pre-flight skills applied: `spec_governance_and_hygiene`, `component_gap_detection`, `completeness_audit`, `systemic_balance_and_limits`.
- Single-writer ledger discipline: all rows remain `todo` until assigned builders implement and an independent verifier closes.
- Zero banned separators, zero inline tables with pipes, zero horizontal rules, and zero external URLs or identifiers.
