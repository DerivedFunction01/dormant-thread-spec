LANE-E-HUMAN-PERSONAS-FACTIONS (Merged Living Google Doc, v8.10, Snapshot 151-35c)
Status: MERGED living Google Doc (MERGE-SPRINT-01 Item 7 FINAL MERGE, implemented-unverified pending :25/:55 Independent Verifier ed3eeba3). Consolidates raw base v5 (retired-drive-doc, 103,594 B), v6 addendum (retired-drive-doc, 4,926 B Doc), v7 addendum (retired-drive-doc, 7,448 B Doc), and v8 addendum (retired-drive-doc, 31,500 B Doc). All 4 superseded files archived to 04_Archive_Backups (retired-drive-doc, zero deletions). Remaining MERGE-SPRINT-01 addendum debt: 0 files / 0 B. Pre-code only; Act 1 zero sapients; zero runtime LLM; visuals and audio out of scope (G-SCOPE-01). Canonical cross-lane routing: README-INDEX (retired-drive-doc). Deadline authority: DORMANT-THREAD-DEADLINE (retired-drive-doc).
Hygiene Summary: All markdown pipe tables (174 pipe chars) converted to native HTML tables. All 26 stale legacy verifier handoff lines scrubbed to active :25/:55 Independent Verifier (ed3eeba3). Zero banned separators. Includes Section 16 resolving DT-DRIFT-EIL-01.
Part I: Base Specification (v5, Sections 0 to 10)
> Revision v2 (:30 tick, 2026-12-25): Reconciled RISK-E1 (ZONE_6M_RIDGE_SCREE), RISK-E2 (Lane C v2 9.81 m/s^2 sync), and RISK-E5 (Lane K 4-Ending Matrix wording) per DT-CENSUS-EIJK-01. Superseded v1 archived in 04_Archive_Backups/.
Dormant Thread: Lane E - Human Story Mechanics, Factions, and Persona Authoring (Act 2+ Only)
Status: Active Subsystem Spec (Pre-Code Spine Input for v0.3 Consolidation)
Date: 2026-12-24
Parent Folder: 02_Subsystem_Lanes (Drive ID: retired-drive-doc)
Baseline Anchors:
* persona_discovery/SKILL.md (Drive ID: retired-drive-doc)
* Dormant Thread - Game Spec v0.2 (Drive ID: retired-drive-doc)
* SEED-GAP-AUDIT-3-NARRATIVE-MAGIC.md (Drive ID: retired-drive-doc)
* LANE-M-MISSION-MANIFEST-ISRU.md (Drive ID: retired-drive-doc)
Hard Constraints:
* Act-Gating: Zero human or sapient contact in Act 1. Every town, polity, guild, NPC schedule, language-decoding step, treaty, and companion conflict system in Lane E unlocks strictly in Act 2+ after crossing the boundary from the barren, avoided Zone 0 perimeter into the habitable planet's settled valleys.
* Zero Runtime LLM: Every social interaction, negotiation, daily schedule, rumor, faction reaction, contract, mimicry check, grief state, and companion divergence runs 100% on deterministic state variables, finite-state machines, utility thresholds, tags, and pre-authored templates.
* Pre-Code Scope Only: Zero game-engine, 2D vs. 3D, camera-rig, shader, rendering, or art-asset specifications anywhere in this document.
* Formatting Hygiene: Zero em-dashes, zero en-dashes, zero middots, zero Unicode bullet glyphs, and zero pipe characters anywhere in this document.
Tag Legend:
* [CORE] = Load-bearing Act 2/3 social spine required for deterministic story progression and ending reachability.
* [OPT] = Modular depth layer that enriches replayability, downtime, or economic trade-offs without blocking Act 3 reachability.
* [DEFER] = Quarantined outside the v0.3 spine lock pending cross-lane reconciliation.
* [UNRESOLVED-GAP] = Load-bearing fact not yet settled by the governing record; carried with an explicit default and flagged as a research/canon commission rather than invented silently.
0. Act-Gating Contract and Scope Boundary
Act 1 (Zones 0 and 1, plus early Act 1 ruin/wreck loops) contains strictly ZERO human, humanoid, or sapient contact: only autonomous fauna/mobs, environmental hazards, predecessor wrecks, ancient ruins, survival engineering, and deterministic rune simulations. Zone 0 is unusually barren, isolated, and avoided by locals due to an old boundary taboo and the presence of an unkillable apex guardian.
Lane E activates solely when the Act 1 cliffhanger fires: spreading resonance corruption displaces the boundary guardian, exposing fresh campfire ash, cart ruts, and non-robot tracks beyond the ridge. All polities, guilds, NPCs, schedules, language-decoding steps, trade ledgers, contracts, council votes, and human grief mechanics remain locked behind the boolean flag act_2_boundary_crossed == true.
Zone Naming Reconciliation Note: Audit 3 flagged a zone-ID collision between Lane C (Zone 6 = Civilized Fringe: village, city, Academy) and Lane M (Zone 6 = Ridge Scree housing Skycrane Gamma and the Kilopower 10 kWe wreck). Until v0.3 re-numbers the map, Lane E references civilized settlements by symbolic region IDs (REGION_FRONTIER_HAMLETS, REGION_GUILD_CITY, REGION_ACADEMY_ENCLAVE) and references the Kilopower drop strictly as ZONE_6M_RIDGE_SCREE.
1. Persona Authoring Method and Research Basis
1.1 Adapting persona_discovery/SKILL.md to Deterministic Social Systems
This spec follows the authoring discipline of persona_discovery/SKILL.md verbatim in structure, substituting fictional settlement records for workplace records and marking every unsettled canon detail explicitly:
* Record First: Every persona class, institutional loyalty, resource bottleneck, and fear traces directly to Game Spec v0.2, Audit 3, or Lane M. Unsettled facts (exact population counts, coin names, exact First Contact age/gender) are declared as [UNRESOLVED-GAP] with temporary defaults, never smoothed over silently.
* Bounded by Coverage, Not Count: Coverage spans every distinct social class established in the record across the 3 polities and 4 guilds, plus explicit exclusion and misuse roles so social friction is structural rather than decorative.
* Whole-Cycle Development: No persona is a flat role sketch or dialogue dispenser. Every persona carries a periodic obligation programme (MMP), step-level daily flows with exception/recovery branches, decision cues, backstage dependencies (lanes behind the persona), and a 3-class friction census (friction/repetition, breakdowns, failure modes) expressing what goes wrong when the robot or local society interrupts their routine.
* Evidence, Prevalence, and Falsification: Each persona declares its record citations, estimated share of the local working population (or unknown), and a falsification/drift condition specifying what world-state change forces a persona update or replacement (death, exile, bankruptcy, guild coup, or Act 3 evacuation).
* Surface/District Designations: For every civic district or interaction loop, one class is designated PRIMARY (whose needs govern default rules and access), while others stand as SECONDARY, SERVED, or CUSTOMER. One MISUSE_ADVERSARY class models deliberate exploitation or sabotage. One EXCLUSION note records who is explicitly NOT modeled in v1.
* Contract Bounds: Each persona defines a deterministic interaction contract: starting state, primary loop, completion condition, and countable cost bound (hours, Wh, coin/barter units, trust/friction deltas, or contract fees).
1.2 Deterministic Persona Data Schema (Zero Runtime LLM)
Every authored named persona implements the following static JSON-equivalent record evaluated by a finite-state machine:
* persona_id: Canonical uppercase identifier (for example NPC_BRAMWELL_HOLT).
* designation: Role priority tag (PRIMARY, SECONDARY, SERVED, CUSTOMER, MISUSE_ADVERSARY) and district scope.
* polity_id and guild_id: Institutional anchors driving law, tax, and faction vote coupling.
* evidence_refs: Record citations (v0.2, Audit 3, Lane M) + prevalence + falsification_condition.
* needs_and_pressure: Immediate physical/economic bottlenecks solvable or threatened by Mars/rune tech.
* worldview_and_literacy: literacy_tier (0 = oral only, 1 = tally marks/shop symbols, 2 = plain guild prose, 3 = formal academic/rune grammar) and tradition_bias (-1.0 industrialize to +1.0 preserve).
* speech_register_tags: Deterministic template-selector tags (for example TERSE_ARTISAN, FORMAL_LEDGER, SUPERSTITIOUS_PROVERB, SCHOLARLY_RIGOR, FRONTIER_SLANG, YOUTH_LITERAL) used to pick pre-authored dialogue templates without runtime generation.
* schedule_24h: 4 to 6 fixed hourly waypoint blocks (00:00-05:59, etc.) with location_tag, activity_flag, witness_radius_m, shop_open boolean, and weather_override (wet front / storm / festival shifts).
* mmp_cadence: Periodic obligations discharged daily, weekly (7-day market/weather cycle), and seasonally (30-day season / 120-day year).
* starting_stance: Discrete enum on the Iron Outsider (HOSTILE, SUSPICIOUS, CAUTIOUS, CURIOUS, PRAGMATIC, ALLIED) plus starting floats trust (0.0 to 1.0) and friction (0.0 to 1.0).
* hidden_incentive_fear_blindspot: Concrete private goal, core dread, and recurring judgment trap (the mistake they make when rushed or deceived).
* census_3class: One concrete item each for (a) Friction/Repetition, (b) Breakdown, and (c) Failure Mode with severity (LOW, MED, HIGH, CRIT) and deterministic gameplay cost.
* triggers: Exact numeric/tag events raising trust, raising friction, provoking suspicion, or triggering sabotage / embargo / informant flags.
* contract_bound: Starting state, primary loop, completion condition, and countable cost bound (hours/Wh/coin/material).
* arc_act2_to_act3: Deterministic state transitions driven by player milestones, earth_teaching_balance, and survival/loss checks.
1.3 Exclusion Persona (Scope Discipline)
* EXCLUSION_CLASS_CHAT_TOURIST: A player or NPC class expecting open-ended improvised small talk, dynamic romance branching, or voice-acted lore dumps. Explicitly excluded under v0.2 Non-Goals (zero runtime LLM, zero voiced exposition dumps). All conversations operate through compact deterministic intent cards, diagram exchanges, lexicon tokens, and state-triggered template lines.
1.4 Shared Deterministic Social State Variables
* trust (Float 0.0 to 1.0, per NPC and per Guild): Earned through fulfilled needs, kept contracts, honest logs, and shared risk.
* friction (Float 0.0 to 1.0, per NPC and companion): Tracks unresolved ideological clashes, reckless commands, withheld data, or cultural slights. High trust plus resolved friction unlocks resilient endgame branches; trust gained solely via cozy errands caps below 0.75.
* memory_flags (Bitset/Set of Event IDs): Permanent deterministic record of player actions witnessed or relayed (for example SAVED_CARAVAN_WAGON, STRIPPED_UNIT_09, FLOODED_COPPER_MARKET, BREACHED_CURFEW, HONORED_MEMORIAL).
* earth_teaching_balance (Float 0.0 to 1.0, global): Moves upward when Mars engineering, metric weights, sanitation, or printing spread widely; moves downward when native rune practices and guild charters are protected.
* community_morale (Float 0.0 to 1.0, regional): Raised by clean ECLSS water, hydroponic tea/grain, folk spells, and repaid civic labor; lowered by monster raids, inflation shocks, or ignored grief.
* monopoly_threat (Integer 0 to 100, per Guild): Rises when player inventions undercut guild pricing or bypass charters.
* legal_status (Enum, global/per polity): UNREGISTERED_CONSTRUCT, LICENSED_GUILD_PROPERTY, INDEPENDENT_CHARTERED_ENVOY, or BANNED_ANOMALY.
* grief_and_recovery (Enum + Timer, per human ally): NONE, SHOCK, WITHDRAWAL, BLAME, MEMORIAL_PENDING, RECOVERING.
* contact_value_axis (Float -1.0 self-first to +1.0 loyalty-first) and bond_strength (Float 0.0 to 1.0): Carried directly from Game Spec v0.2 Section 6C to gate the 4-ending tree.
1.5 Research and Seed Basis (Zero Runtime LLM)
* Citizen Sleeper: Condition-tied daily action/compute bandwidth; NPC trust clocks filled deterministically through repeated schedule encounters rather than chat trees.
* Kenshi: Hard, indifferent polities with real territorial laws, contraband checks, bounty/faction thresholds, and fragile economic survival where nobody waits for the player.
* Log Horizon: Sovereign locals vs. capable outsiders, formal round-table council voting on utility math, market price shocks from introduced tech, and unintended institutional ripples.
* Ascendance of a Bookworm: Writing substrate bottlenecks, guild monopolies, sealed binding contracts/patents, class-gated archive access, and scarce non-conjurable craft inputs.
* Dr. Stone: Tangible physical demonstrations flipping skeptics into collaborators, multi-worker specialist labor slots, and dual-leader ideological conflict (industrial uplift vs. preservation).
* Genshin Impact: Deterministic 24-hour NPC routines, 4-season civic calendars/festivals, multi-region legal friction, and permanent world-state reclamation quests.
* NieR: Automata: Literal directive divergence between Main Thread/subagents and human empathy, black-box multi-perspective replay, and non-hostile mourning predecessor arcs.
* Frieren: Long-timescale generational memory drift, folk/cozy spells with high emotional weight, linguistic mimicry by threats, and rival-team certification trials.
* Grimgar of Fantasy and Ash: Permanent ally mortality, grief/withdrawal disrupting daily team economy, mundane lodging/consumable upkeep costs, role interdependence, and friction-built bonding.
* Tunic (cross-reference from Audit 3): Dual-layer compositional script and torn out-of-order archival primer enabling genuine player deciphering instead of passive progress bars.
1.6 Seasonal Calendar and Civic Festivals (120-Day Planetary Year) [OPT]
Deterministic day counter day_index % 120 across 4 seasons of 30 days each:
* Season 1 (Days 0 to 29, Thaw/Planting): Planting Festival (Day 10). High demand for iron tools, clean irrigation water, and draft labor. Guard patrols relax near outer gates (+20% safe entry for unregistered units during daylight).
* Season 2 (Days 30 to 59, Warm Wet): Conduit-Flush Festival (Day 45). Municipal aqueduct and drainage cleaning. High acoustic noise masks electrical humming; wet terrain multiplies arc/short-circuit hazards by 3.0x (matching Audit 3 Magicka/Noita patch rules).
* Season 3 (Days 60 to 89, Dry Harvest): Harvest Market (Day 75). Rare glass, quartz, and alloy caravans arrive from distant valleys. Commodity volatility cap widens; Scribe and Merchant guild oversight peaks.
* Season 4 (Days 90 to 119, Cold Snap): Solstice Remembrance (Day 105). Memorial lanterns lit for lost travelers and Zone 0 taboo ancestors. Unlocks peak grief-recovery dialogue choices, cozy tea/hearth downtime bonuses (2.0x bond_strength gain), and steep night-time battery derating (-20% below 0 C per Lane A).
2. Three Competing Polities and Four Trade/Magic Guilds
2.1 Three Competing Polities [CORE]
Polity 1: Terraced Guild City (REGION_GUILD_CITY)
* Institutional Goal: Maintain trade stability, enforce contract law, monopolize inter-valley toll revenue, and prevent unregulated outsiders from destabilizing guild prices or attracting apex threats.
* Legal Jurisdiction: Stone walls, aqueduct hub, central market terraces, dock-shelter wards, and southern paved causeways. All metal/alloy craft above household tinkering requires a city charter seal.
* Resource Choke Points: Refined copper wire stock, lime-mortar kiln rights, calibrated optical quartz flats, and potable aqueduct valves.
* View on Iron Outsider: Begins at SUSPICIOUS (UNREGISTERED_CONSTRUCT). Evaluates any robot strictly as either taxable property, strategic salvage, or a public-safety hazard unless bound by charter.
* Political Leverage vs. Robot: Can impound unescorted subagents, freeze barter accounts, or deny safe dock-bay shelter nights.
Polity 2: Academy Archive Enclave (REGION_ACADEMY_ENCLAVE)
* Institutional Goal: Preserve certified formal rune knowledge, restrict high-tier cipher/circuit mastery to ranked scholars, and prevent uncontrolled mana-coupling cascades tied to the ancient civilization's collapse.
* Legal Jurisdiction: Upper limestone citadel, Vaulted Library Archives, Survey Exam grounds, and certified rune-testing courtyards. Enforces class-gated access tags (COMMONER_WORKSHOP, MERCHANT_HALL, NOBLE_ARCHIVE, ACADEMY_INNER).
* Resource Choke Points: Original Era 1 quartz-engraved tablets, archival translation lexicons (needed to advance formal grammar confirmation from 0.75 to 1.00), and calibrated acoustic tuning forks.
* View on Iron Outsider: Divided. Orthodox archivists fear an uncertified Turing-complete machine repeating the Lost People's ruin; theorists recognize its deterministic formal rigor as an unprecedented lens on ancient circles.
* Political Leverage vs. Robot: Controls entry to the Certification Trial and inner archive vaults containing late-game glyph grammar and Choice 1 clarity.
Polity 3: Outer Frontier Hamlets (REGION_FRONTIER_HAMLETS)
* Institutional Goal: Survive monster pressure, keep waterwheels/wells running, recover usable scrap from outer ruins without triggering city taxes, and defend vulnerable caravans between the Zone 0 rim and the Guild City.
* Legal Jurisdiction: Unwalled valley villages, ridge watch-towers, bridge crossings, and common pastureland. Minimal formal law; disputes settle via elder arbitration and shared labor oaths.
* Resource Choke Points: Safe forward-base bivouacs nearest Zone 2 to Zone 5 wrecks, raw botanical fiber/pine resin/tallow inputs, and local oral guides to monster patrol cycles and hidden ruin shortcuts.
* View on Iron Outsider: Starts CAUTIOUS to CURIOUS (higher baseline superstition, lower bureaucratic hostility). If shown tangible survival help (clean water, gear fix, watch alarm), flips fastest to loyal allies.
* Political Leverage vs. Robot: Without Frontier goodwill, forward relay masts are sabotaged or stripped for copper, and the player loses human scouts/lookouts covering parked subagents.
2.2 Four Trade and Magic Guilds [CORE]
Guild 1: Scribe and Parchment Guild (GUILD_SCRIBE)
* Institutional Goal: Guard the scarcity and price of written records, wax/quartz notary seals, ink recipes, and ledger accounting.
* Legal Jurisdiction: Exclusive license over public charters, court transcripts, printed rune pamphlets, and standardized weights-and-measures ledgers.
* Resource Choke Points: Bleached rag/bark pulp vats, soot/gall ink binders, quartz notary stamping blanks, and literacy instructors.
* Retaliation Driver: Directly threatened by the Bookworm Knowledge Media ladder (paper, woodblock rune prints, movable lead/tin type) and cheap metric manuals.
Guild 2: Metal and Tinker Guild (GUILD_METAL)
* Institutional Goal: Control iron/bronze smelting, alloy recipes, forged tool quality, clockwork repairs, and pressure-vessel testing.
* Legal Jurisdiction: City furnaces, anvil licenses, salvage claims over ancient metal debris, and repair warranties.
* Resource Choke Points: High-temperature charcoal kilns, quench oil, precision file sets, and scrap AR500/Al-7075 recovery rights.
* Retaliation Driver: Threatened if the robot floods local markets with CNC-milled spur gears, sintered patch plates, or free structural repairs bypassing guild dues.
Guild 3: Apothecary and Sanitation Guild (GUILD_APOTHECARY)
* Institutional Goal: Monopolize water purification charms, herbal poultices, toxin assays, antiseptic washes, and plague-quarantine declarations.
* Legal Jurisdiction: Public well certifications, caravan health clearances, herbal harvesting permits in Zone 2/5 wetlands, and funeral/burial sanitation rites.
* Resource Choke Points: Distilled alcohol, clean salt, iodine-bearing marsh flora, and sealed glass vials.
* Retaliation Driver: Threatened when Lane M's ISS-class 98% ECLSS water rack or Medical Bay antibiotic/assay kit undercuts costly guild cures.
Guild 4: Caravan and Toll Guild (GUILD_CARAVAN)
* Institutional Goal: Control inter-valley haulage, bridge tolls, pack-animal relay stations, escort contracts, and market timing.
* Legal Jurisdiction: Paved roads, river ferries, roadside inns, weighbridges, and freight insurance disputes.
* Resource Choke Points: Draft beasts, spare axle hubs, weatherproof tarp resin, and secure road-relay warehouses.
* Retaliation Driver: Threatened by autonomous wheeled UGV/flyer haulage bypassing tolls, or boosted dramatically if the robot repairs broken bridges and clears Zone 5 rockslides.
2.3 Retaliation and Sanction Ladder (Per Guild, Driven by monopoly_threat) [CORE]
Each guild evaluates monopoly_threat (0 to 100) once per 7-day market cycle:
* Tier 0 (0 to 24, Tolerated): Standard posted tariffs and normal contract access.
* Tier 1 (25 to 49, Fee Hike): +50% to +100% surcharge on dock rent, furnace access, ink, or bridge tolls; delayed permit processing (+2 days wait).
* Tier 2 (50 to 74, Permit Revocation): Legal sales/purchase freeze inside REGION_GUILD_CITY; guild members refuse repair labor and report player movements to Watch patrols; smuggling routes at Frontier Hamlets become mandatory.
* Tier 3 (75 to 89, Supply Embargo): Active boycott targeting allied NPCs (blocking grain/salt/charcoal to Frontier helpers); legal seizure order drafted against unchartered chassis or tools.
* Tier 4 (90 to 100, Bribed Inspection Raid): Hostile inspection squad deployed to confiscate unregistered Fabrication/ECLSS/press gear, or covert sabotage of electric relay masts inside unguarded valleys.
De-escalation paths (deterministic, zero LLM): Buying an exclusive license fee, signing a Patent Revenue-Share Contract, routing surplus output through the guild as an authorized distributor, or winning an overruling vote at the Civic Council.
2.4 Sealed Contract and Patent Rules (Log Horizon / Bookworm Analogue) [CORE]
Contracts bind via a physical wax-and-quartz seal embedding a deterministic checksum hash equivalent (analogous to Lane B's quartz latch verification). Every contract specifies 4 fixed slots: SCOPE, EXCLUSIVITY, ROYALTY_OR_FEE, DURATION_AND_PENALTY.
* Exclusive Patent Route: Granting a guild exclusive distribution rights for a taught invention (water filter, clean ink, spur-gear cast, Faraday berm) drops that guild's monopoly_threat by -35, grants steady weekly coin income and legal protection, slows earth_teaching_balance drift (+0.04), and raises friction with Frontier Hamlets (+0.15) who stay priced out.
* Open Public Release Route: Distributing diagrams freely via woodblock/press flyers raises earth_teaching_balance sharply (+0.12 to +0.20), boosts Frontier community_morale (+0.20), spikes the affected guild's monopoly_threat (+40), and forces Academy/City legal hearings.
* Breach Penalty: Violating a sealed contract permanently logs CONTRACT_BREAKER in memory_flags, dropping base trust across ALL Guild City entities by -0.35 and demoting legal_status one full tier.
2.5 Outsider Legal Status Ladder [CORE]
* UNREGISTERED_CONSTRUCT (Act 2 Start): Cannot own land, enter ACADEMY_INNER, or appeal seizures. Watch patrols confiscate visible heavy breach tools inside city gates unless crated or hidden.
* LICENSED_GUILD_PROPERTY: Requires one sponsoring guild master (for example Bramwell Holt or Vesna Maris) co-signing liability. Grants legal day-entry and workshop rental, but sponsor claims 25% salvage tithe and veto over patents.
* INDEPENDENT_CHARTERED_ENVOY: Unlocked by passing the Academy Surveyor Certification Trial OR winning the Act 2 Civic Council 3-of-4 faction vote. Grants autonomous treaty standing, salvage title, archive access, and legal authorization to lead expeditions toward the Deep Boundary (Zone 7).
* BANNED_ANOMALY: Triggered by hostile discharge inside city terraces, CONTRACT_BREAKER repeat offenses, or monopoly_threat >= 90 with council ratification. Kill-on-sight or impound warrant inside walled regions; Frontier smuggling only.
2.6 Commodity Price Shock Matrix (8 Core Trade Goods, Weekly Update) [OPT]
Piecewise deterministic curve: effective_price = base_price * clamp(target_stock / local_stock, 0.35, 3.00) * guild_tariff_mult.
1. Copper Wire (g): Base 12 coin per 100 g. Choke bottleneck for actuators, Faraday mesh, and relays. Dumping >500 g/week crashes local price below 0.5x and spikes Metal Guild threat.
2. Lamp / Lubricant Oil (L): Base 8 coin per L. Tied to Silt-Back lipid rendering and cold-snap lighting demand.
3. Optical Glass / Quartz Flints (unit): Base 45 coin. Critical for lenses, LiDAR alignment, and high-tier Academy rune etching.
4. Chalk / Silver Ink (kit): Base 6 coin. Daily consumable for rune circles, contracts, and literacy drills.
5. Clean Potable Water (20 L cask): Base 2 coin (spikes to 6 coin during Drought/Spoilage events). Dropped sharply by ECLSS filtration.
6. Dried / Salt Rations (day-pack): Base 3 coin. Required for human companion sorties and civic work-slot labor.
7. Iron / Steel Patch Plate (kg): Base 5 coin. Tied to Metal Guild furnaces and bridge/armor repairs.
8. Quartz Prisms / Tuning Forks (unit): Base 60 coin. Required for formal resonance checks, latch-locks, and mimicry-verification tools.
2.7 earth_teaching_balance Threshold Events and Dual-Leader Split [CORE]
Global float earth_teaching_balance (0.0 = native rune/craft hegemony, 1.0 = rapid Earth industrial transformation) triggers permanent institutional ripples:
* >= 0.25: Standardized Metric Scales appear at Guild City weighbridges. Scribes complain about re-learning base-10 ledgers; Frontier trade disputes drop by 20%.
* >= 0.50: Optimal Translator Zone (Balanced). First Contact bridges both idioms cleanly. Quarantine triage tents deploy near Zone 5/wetland roads; Academy splits formally into Reformist Wing (led by Nadia Ferns' allies) and Orthodox Wing (led by Master Lyren Orlov / Pell Ashbrook).
* >= 0.75: Rapid Industrial Tilt. Printing sheets circulate widely outside noble control; Guild City experiences Scribe strikes and Metal Guild automation panics; local oral rune apprenticeships drop sharply (erasing rare folk-history clues if not already logged).
* >= 0.90: Cultural Erasure Warning. Local folk-magic traditions vanish from town youth schedules; Academy archives seal inner vaults in protest; Lane M invasive-seed warning triggers full Apothecary hostility if Earth crops were released unquarantined.
Act 2 Civic Council Vote (3-of-4 Majority Gate for Legal Zone 7 Authorization):
* Seat 1 (Merchant/Guild City, Vesna Maris): Votes YES if legal_status >= LICENSED_GUILD_PROPERTY, active patent/royalty signed, and monopoly_threat < 60 across 3+ guilds.
* Seat 2 (Academy Enclave, Master Lyren Orlov): Votes YES if Surveyor Trial passed OR verified non-destructive rune safety proof presented (earth_teaching_balance <= 0.75 or formal circuit audit passed).
* Seat 3 (City Watch, Captain Darik Vance): Votes YES if zero unresolved curfew/harm flags, Faraday containment proof delivered, and defense commitment pledged for Zone 5/boundary patrols.
* Seat 4 (Frontier Hamlets, Elder Corin Hale / Sera Venn): Votes YES if 2+ Frontier survival needs solved (water, bridge, gear, or memorial honored) and zero STRIPPED_MOURNING_UNIT outrage logged.
3. Core Named Personas (15 Authored: 11 CORE, 4 OPT) and Minor Town Archetypes (8)
All 15 named personas unlock strictly in Act 2+. Each carries full persona_discovery/SKILL.md depth: surface designation, evidence anchors, prevalence/falsification, 24-hour deterministic schedule, MMP cadence, primary loop, 3-class census, triggers, contract bound, and Act 2 to Act 3 arc.
3.1 Core Named Personas
1. Bramwell Holt (Skeptical Guild Master) [CORE]
* Role / Polity / Guild: Master Smith and Charter Holder / Terraced Guild City / Metal and Tinker Guild.
* Designation: PRIMARY for Guild City Forge & Foundry Terrace; SECONDARY for Civic Council lobbying.
* Evidence / Prevalence / Falsification: Established by Audit 3 Section 2.5 #2 & 2.7 #5 (irreplaceable forged-plate repair niche) and v0.2 AR500 steel patching. Prevalence: ~1% of city population (single guild seat). Falsification: If Guild City replaces master charters with direct royal fiat, Bramwell loses veto power and shifts to rogue black-market smith.
* Economic Dependency & Worldview: Depends on scarce charcoal kiln quotas and guild repair dues; literacy_tier = 2 (shop ledgers, alloy ratios); tradition_bias = +0.55.
* Speech Register Tags: TERSE_ARTISAN, COST_CONSCIOUS, IRON_METAPHOR.
* 24-Hour Schedule: 00:00-05:59 Home Loft (asleep, witness 2 m); 06:00-07:59 Furnace Light-up (open, loud 85 dB masks minor footsteps); 08:00-15:59 Main Anvil Court (open, shop active, witness 12 m); 16:00-18:59 Guild Ledger Hall (closed to commoners, checks dues); 19:00-21:59 Tavern Hearth (off-duty gossip window); 22:00-23:59 Home Loft. Wet-front override: moves quench-yard checks indoors, cutting visual coverage of alley gate.
* MMP Cadence: Daily slag sweep & apprentice check; Weekly 7-day alloy purity audit + kiln tax payment; Seasonal Harvest Market sword/plow bulk bid.
* Starting Stance: SUSPICIOUS (trust = 0.20, friction = 0.45). Sees an "Iron Outsider" as an unchartered foundry rival stealing apprentice wages.
* Hidden Incentive / Fear / Blind Spot: Secretly wants a cracked quench-press housing fixed without admitting guild metal failed; fears debtors discovering his iron vein is shrinking; blind spot: underestimates cold-worked titanium/ceramic laminates because they refuse forge-welding colors.
* Census (3-Class): Friction/Repetition: re-measuring hand-forged bolt pitch on every wagon axle (LOW, 0.5 hr/day). Breakdown: cracked main bellows seal halts forge output for 3 days (HIGH, -150 coin/cycle). Failure Mode: overheating brittle high-carbon patch plate until micro-cracks propagate (CRIT, destroys paid armor job).
* Deterministic Key Triggers: +trust: Repair cracked quench press with CNC/Ti bracket (+0.30); share spur-gear tolerance chart under Exclusive Patent (+0.20); buy iron plate instead of dumping free salvage (+0.10). +friction / sabotage: Dump >500 g copper or free milled brackets in open market (monopoly_threat +35, triggers Permit Revocation); mock guild apprentices in public (friction +0.25).
* Contract Bound: Start SUSPICIOUS -> Primary loop: secure licensed forge repair -> Completion: signed Foundry Co-Use Permit -> Cost bound: <= 120 Wh bench demo + 1 machined steel bushing + 2 market days.
* Act 2 to Act 3 Arc: Moves from skeptical gatekeeper to pragmatic partner if respected; can forge heavy sloped AR500 armor skirts for Zone 7 approaches. If bankrupted by uncontrolled market dumping, joins Captain Vance's anti-outsider raid bloc.
2. Sera Venn (Pragmatic Frontier Scavenger and Scout) [CORE]
* Role / Polity / Guild: Trail Scout, Ruin Salvager, and Forward Guide / Outer Frontier Hamlets / Unaffiliated (freelance Caravan runner).
* Designation: PRIMARY for Outer Trail Recon & Forward Bivouac; SERVED by Guild City toll gates.
* Evidence / Prevalence / Falsification: Established by Audit 3 Section 2.1 #3 (Frontier pragmatic salvage), 2.7 #5 (scout role interdependence), and Lane M dispersed drop capsules. Prevalence: ~8% of Frontier adults. Falsification: If Zone 2 to 5 salvage dries up completely or toll fees drop to zero, scout role collapses into fixed farming labor.
* Economic Dependency & Worldview: Lives strictly outing-to-outing on recovered copper scraps, monster sinew, and escort tips; literacy_tier = 1 (trail blazes, tally marks); tradition_bias = -0.25.
* Speech Register Tags: FRONTIER_SLANG, SPATIAL_BLUNT, GALL_HUMOR.
* 24-Hour Schedule: 00:00-04:59 Ridge Watch-Loft (sleeps lightly, acoustic alarm cord); 05:00-11:59 Zone 2 Perimeter Trail (mobile patrol loop, unavailable in town); 12:00-14:59 Hester's Inn / Shade Well (lunch, trades rumors); 15:00-18:59 Salvage Sorting Shed (open, buys rope/oil/pins); 19:00-23:59 Campfire Perimeter Watch. Storm override: shelters inside Sorting Shed, unlocking uninterrupted 6-hour barter/map window.
* MMP Cadence: Daily gear check & snare sweep; Weekly scrap-sale run to Guild City south gate; Seasonal Planting & Harvest escort surges.
* Starting Stance: CAUTIOUS (trust = 0.35, friction = 0.25). Respects anything that survives Zone 0's edge; irritated by city bureaucrats.
* Hidden Incentive / Fear / Blind Spot: Saving coin to buy her injured brother out of a Guild City indenture debt; fears vanishing unfound in Zone 5 like two prior scouts; blind spot: trusts loud visual traps and ignores subtle EM/mana resonance humming until electronics fail.
* Census (3-Class): Friction/Repetition: re-wrapping wet oilcloth packs every dawn during wet front (LOW, 20 min/day). Breakdown: busted boot-sole or snapped grappling rope aborts ridge run (MED, lost day + 4 coin). Failure Mode: misreading a Harmonic Weaver spoofed distress chirp as a lost villager (HIGH, ambush trauma/loss).
* Deterministic Key Triggers: +trust: Share weather-tower barometric storm lead-time (+0.20); rescue/retrieve her lost scout pack from Zone 2 (+0.25); honor grief_and_recovery marker if a scout dies (+0.20). +friction / sabotage: Strip a parked salvage cache she marked with chalk (friction +0.35, cuts guide access); expose Frontier safe-paths to Guild City tax collectors (trust -0.40).
* Contract Bound: Start CAUTIOUS -> Primary loop: escort/map trade across Zone 2 rim -> Completion: shared safe-corridor vector map -> Cost bound: 1 weather forecast relay + 2 salt ration packs.
* Act 2 to Act 3 Arc: Core candidate for Act 2/3 field partner (scout role). Carries real Grimgar mortality risk if dispatched into unverified Zone 5 hazards; her permanent loss triggers severe grief_and_recovery across Frontier Hamlets and removes human trail-reading bonuses.
3. Master Lyren Orlov (Academy Circle-Theorist) [CORE]
* Role / Polity / Guild: Senior Formal Rune Theorist and Vault Examiner / Academy Archive Enclave / Academy Council.
* Designation: PRIMARY for Academy Inner Vault & Rune Bench Audits; CUSTOMER for Era 1 tablet rubbings.
* Evidence / Prevalence / Falsification: Established by v0.2 Magic-is-Turing-complete [CORE], Audit 3 Section 2.3 #4 (Certification Trial), and 2.10 #2 (dual-layer grammar). Prevalence: ~0.5% (1 of 3 senior examiners). Falsification: If the Academy declares all Era 1 research heretical under crisis panic, Lyren is demoted to disgraced archivist.
* Economic Dependency & Worldview: Salaried archive stipend gated by council orthodoxy; literacy_tier = 3 (full compositional glyph grammar); tradition_bias = +0.10 (values rigor over nostalgia).
* Speech Register Tags: SCHOLARLY_RIGOR, FORMAL_PRECISION, MEASURED_WONDER.
* 24-Hour Schedule: 00:00-06:59 Tower Study (reading by quartz lamp); 07:00-08:59 Courtyard Tea & Walk; 09:00-13:59 Upper Lecture Hall (teaching certified apprentices); 14:00-18:59 Inner Archive Vault (high security, restricted keycard seal); 19:00-22:59 Private Diagram Bench (open strictly to ACADEMY_INNER or certified invite); 23:00-23:59 Tower Study. Festival override: Conduit-Flush Day inspects aqueduct runic drains outside walls (rare solo meeting chance).
* MMP Cadence: Daily chalkboard proof check; Weekly novice circle-safety inspection; Seasonal Certification Trial adjudication.
* Starting Stance: CURIOUS (trust = 0.40, friction = 0.20). Intrigued by a machine that computes nested rune circuits without guessing.
* Hidden Incentive / Fear / Blind Spot: Haunted by an earlier apprentice's mana-feedback burn; desperately wants proof that formal halting bounds (G_max) could have stopped the Ancient Collapse; blind spot: assumes every human craftsperson understands abstract notation, alienating commoners.
* Census (3-Class): Friction/Repetition: hand-copying identical baseline calibration diagrams for every cohort (LOW, 2 hr/week). Breakdown: missing Era 1 quartz prism halts formal verification bench (MED, 7-day stall). Failure Mode: approving an untested folk-modified ring lacking thermal trip bounds (CRIT, courtyard scorch/injury).
* Deterministic Key Triggers: +trust: Submit deterministic Phase-Invert proof or bounded G_max verification log (+0.30); bring Era 1 tablet rubbings from Zone 3/7 (+0.20); pass Surveyor Trial cleanly without cheating (+0.25). +friction / sabotage: Distribute unverified fork-bomb or overheated spell sheets publicly (trust -0.45, locks ACADEMY_INNER); lie during math/diagram cross-checks (friction +0.30).
* Contract Bound: Start CURIOUS -> Primary loop: verify formal circuit halting safety -> Completion: Academy Seat Vote + Vault Key (0.75 -> 1.00 grammar access) -> Cost bound: 1 clean bench simulation + 1 Era 1 rubbing.
* Act 2 to Act 3 Arc: Key ally enabling knowledge-gated Act 3 evidence paths across Lane K's formal 4-Ending Reachability Matrix (E1 to E4, zero undefined extra ending). If earth_teaching_balance > 0.85 without honoring local safety protocols, he hesitates and demands formal pause before Act 3 backing.
4. Maren Tallow (Superstitious Healer and Herbalist) [CORE]
* Role / Polity / Guild: Village & District Healer, Midwife, and Well-Assayer / Apothecary and Sanitation Guild (Frontier liaison).
* Designation: PRIMARY for Sickbay & Well-Certification Checks; SERVED by clean water infrastructure.
* Evidence / Prevalence / Falsification: Established by Audit 3 Section 2.6 #1 (Dr. Stone miracle buy-in), 2.4 #2 (toxin assay), and Lane M Medical Bay / ECLSS leverage. Prevalence: ~2% of regional population. Falsification: If ECLSS water fails due to depleted iodine cartridges, Maren's herbal methods return as sole fallback.
* Economic Dependency & Worldview: Paid in grain, tallow, and apothecary stipends for herbal poultices and purification charms; literacy_tier = 1 (herb sketches, dosage marks); tradition_bias = +0.70.
* Speech Register Tags: SUPERSTITIOUS_PROVERB, PROTECTIVE_WARM, SENSORY_DIAGNOSTIC.
* 24-Hour Schedule: 00:00-05:59 Apothecary Cottage (on-call for night fever alerts); 06:00-09:59 Marsh Rim Herb Gather (leaves town boundaries, vulnerable to fauna); 10:00-14:59 Public Well Testing & Clinic (open); 15:00-17:59 Drying Rack & Mortar Shed (open); 18:00-21:59 Sickroom Rounds; 22:00-23:59 Cottage. Wet-front override: skips marsh gather, spends extra hours boiling contaminated well water indoors.
* MMP Cadence: Daily well smell/clarity check; Weekly fever-ledger report to Apothecary Guild; Seasonal spore-mold sweep post-Conduit-Flush.
* Starting Stance: HOSTILE (trust = 0.15, friction = 0.55). Views an iron walking box smelling of ozone as a sickness omen carried from cursed Zone 0.
* Hidden Incentive / Fear / Blind Spot: Watches two hamlet elders slowly fail from persistent marsh-well contamination she cannot boil away; fears being mocked or jailed if she abandons ancestral rites; blind spot: conflates invisible radiation/chemical toxins with "spiteful iron spirits."
* Census (3-Class): Friction/Repetition: re-boiling murky water 4x daily during wet fronts (MED, fuel wood drain). Breakdown: marsh spore bloom spoils dried poultice stock (HIGH, +40% clinic failure). Failure Mode: misdiagnosing chemical/sulfur gas exposure as curse-fever and prescribing heat wraps (CRIT, worsens respiratory shock).
* Deterministic Key Triggers: +trust: Deliver 20 L verified ECLSS potable water during tainted-well crisis (+0.35, flips HOSTILE -> CURIOUS); perform respectful Medical Bay assay explaining sulfur vs. spirit (+0.25); teach folk Warm-Coaster / Spice-Steam cozy spell (+0.15). +friction / sabotage: Release unquarantined Earth seeds/algae near wetland (trust -0.50, rallies Apothecary embargo); breach sterile wound zone with oily actuator (friction +0.35).
* Contract Bound: Start HOSTILE -> Primary loop: cure tainted well crisis -> Completion: Apothecary Clearance Seal + local herb/antiseptic access -> Cost bound: 1 ECLSS filter run (0.5 kWh + 1 iodine charge) + 1 assay report.
* Act 2 to Act 3 Arc: Transforms from fiercest superstitious skeptic into the robot's staunchest moral defender against cold Main Thread utility decisions in Act 3.
5. Toma Reed (Young Apprentice Learning Literacy and Math / First Contact Anchor Candidate) [CORE]
* Role / Polity / Guild: Orphaned Courier / Apprentice Tinker learning reading, arithmetic, and rune radicals / Outer Frontier Hamlets.
* Designation: PRIMARY for First Contact Language Bridge & Cozy Downtime Loops.
* Evidence / Prevalence / Falsification: Established by v0.2 Core Roles ("First contact: Child, adventurer, or survivor beyond the first boundary; later translator, cultural bridge, and Act 2/3 tension source") and earth_teaching_balance. Prevalence: Single unique bridge role ([UNRESOLVED-GAP]: exact age band carried as default early-teen / young apprentice pending v0.3 canon lock). Falsification: If First Contact is canon-locked as an adult soldier instead of an apprentice, Toma shifts to secondary pupil role.
* Economic Dependency & Worldview: Runs errands for Hester's Inn and Bramwell's scrap yard for bread/lodging; literacy_tier = 0 at Act 2 start, advancing deterministically 0 -> 1 -> 2 -> 3 via player lessons; tradition_bias = -0.10.
* Speech Register Tags: YOUTH_LITERAL, CURIOUS_DIRECT, LOYAL_STUBBORN.
* 24-Hour Schedule: 00:00-06:59 Inn Hayloft; 07:00-10:59 Water-Haul & Courier Route (Hamlet to Guild Gate); 11:00-14:59 Scrap-Sorting Yard (sorting bent nails, open for lessons); 15:00-17:59 Dock Perimeter Fence (watches robot repairs, prime Phase 1 to 3 contact site); 18:00-20:59 Inn Hearth (tea, counting stones, manual-page tracing); 21:00-23:59 Hayloft. Festival override: joins lantern parade, unlocks solstice memory-keeping scene.
* MMP Cadence: Daily water-pail chore; Weekly Guild Gate letter drop; Seasonal reading-progress milestone check.
* Starting Stance: CURIOUS (trust = 0.45, friction = 0.10). First sapient to notice the robot stops before crushing a stray beetle.
* Hidden Incentive / Fear / Blind Spot: Wants desperately to read the carved stone warning near Zone 0 that nobody will explain; fears being left behind if the robot wakes a smarter replacement; blind spot: copies complex Earth math/tool procedures before grasping failure bounds (Grimgar rookie error curve).
* Census (3-Class): Friction/Repetition: re-copying chalk sums on warped slate tiles that erase in rain (LOW, 30 min/day). Breakdown: injured ankle from carrying overloaded courier crate (MED, halts message loop 3 days). Failure Mode: imitating an unshielded electric wire splice watched at the dock (CRIT, severe shock/burn hazard).
* Deterministic Key Triggers: +trust: Patient Phase 2 diagram teaching + honoring grief memorial (+0.25); sharing honest black-box logs instead of hiding danger (+0.20); cozy downtime tea/folk spells (+0.15). +friction / sabotage: Treat Toma purely as a disposable pack-mule/relay sensor (friction +0.35, drifts contact_value_axis toward Self-First); conceal permanent loss of a paired ally/unit (friction +0.40, triggers WITHDRAWAL).
* Contract Bound: Start CURIOUS -> Primary loop: Phase 1 to 3 decoding + balanced literacy tutoring -> Completion: Shared Lexicon Tier 3 + Translator Role active -> Cost bound: 5 camp charge-cycle sessions + 3 chalk/paper kits.
* Act 2 to Act 3 Arc: Direct driver of contact_value_axis, bond_strength, and earth_teaching_balance. Shapes all 4 endings in Game Spec v0.2 (Escape vs. Loyalty Sacrifice vs. Anonymous Knight vs. Shared Cost).
6. Captain Darik Vance (Hardline Traditionalist and Enforcer) [CORE]
* Role / Polity / Guild: Gate Watch Captain / Terraced Guild City Watch (independent security seat).
* Designation: PRIMARY for Gate Contraband Inspection & Curfew Enforcement.
* Evidence / Prevalence / Falsification: Established by Audit 3 Section 2.1 #1 (night curfew watch patrols) and Section 2.8 #1 (sovereign law enforcement). Prevalence: ~3% (city guard command). Falsification: If Council strips Watch charter after a corrupt raid, Vance goes freelance mercenary.
* Economic Dependency & Worldview: Civic payroll plus small bounty shares on contraband mana/iron; literacy_tier = 2 (warrants, shift rosters); tradition_bias = +0.65.
* Speech Register Tags: TERSE_MILITARY, RULE_BOUND, SUSPICIOUS_DIRECT.
* 24-Hour Schedule: 00:00-04:59 South Gate Guardroom (night curfew rotation); 05:00-07:59 Off-duty Quarters; 08:00-11:59 Gate Inspection Desk (active contraband scans); 12:00-14:59 Wall Ramparts Walk; 15:00-19:59 Barracks Drill Yard; 20:00-23:59 Curfew Lantern Sweep (high witness radius 20 m). Festival override: relaxed gate screening daytime Day 10, tightened riot watch Day 75.
* MMP Cadence: Daily shift muster; Weekly confiscated-item auction log; Seasonal defensive wall inspection.
* Starting Stance: HOSTILE (trust = 0.10, friction = 0.60). Remembers three burned patrol carts from rogue ancient sentinels.
* Hidden Incentive / Fear / Blind Spot: Wants hard proof of non-lethal safety before letting his understaffed guards die defending a breach; fears losing control of city panic; blind spot: equates heavy armor mass with hostile intent, missing subtle acoustic/electric stealth rigs.
* Census (3-Class): Friction/Repetition: hand-checking every merchant cart manifest without standard weights (MED, queue pileup). Breakdown: broken gate-winch chain leaves south gate jammed open 2 days (HIGH, raid vulnerability). Failure Mode: firing iron crossbows blindly at shielded robot shells, ricocheting bolts into bystanders (HIGH, escalation trigger).
* Deterministic Key Triggers: +trust: Submit voluntary Faraday containment/non-lethal spec check (+0.25); repair south gate winch silently (+0.25); alert Watch to Harmonic Weaver mimicry ambush before attack (+0.30). +friction / sabotage: Carry uncrated hydraulic cutters or discharge loud mana pulses inside walls (trust -0.50, instant BANNED_ANOMALY escalation risk); break curfew twice (friction +0.40).
* Contract Bound: Start HOSTILE -> Primary loop: clear safety compliance audit -> Completion: Watch Seat Vote + Night Entry Pass -> Cost bound: 1 voluntary weapon-lock check + 1 winch/barrier repair.
* Act 2 to Act 3 Arc: Enforces harsh law early; if proven dependable, commits 2 Watch flankers to defend the city perimeter during Act 3 threat migrations.
7. Oren Kelp (Displaced Caravan Driver) [OPT]
* Role / Polity / Guild: Long-Haul Teamster displaced by Zone 5 rockslide / Caravan and Toll Guild.
* Designation: SECONDARY for Freight Logistics; SERVED by road-reclamation quests.
* Evidence / Prevalence / Falsification: Established by Audit 3 Section 2.1 #4 (world-state causeway/rockslide clearing) and Section 2.8 #3 (caravan routes). Prevalence: ~6% regional haulers. Falsification: Reopening Zone 5 causeway restores his normal run schedule automatically.
* Economic Dependency & Worldview: Unemployed and paying daily stall fees for two idle pack-beasts; literacy_tier = 1 (route tallies, toll stamps); tradition_bias = 0.00 (purely survival-pragmatic).
* Speech Register Tags: ROAD_WEARY, PRAGMATIC_GRUMBLE, DETAIL_ORIENTED.
* 24-Hour Schedule: 00:00-06:59 Stable Loft; 07:00-11:59 Toll-Gate Waiting Yard (unemployed gossip hub); 12:00-15:59 Hester's Inn Bench; 16:00-18:59 Wagon Repair Lean-to (patching cracked axle); 19:00-23:59 Stable Loft. Storm override: stays inside lean-to checking cargo tarps.
* MMP Cadence: Daily beast feed/water; Weekly stall rent payment (-8 coin/week); Seasonal convoy contract bidding.
* Starting Stance: PRAGMATIC (trust = 0.35, friction = 0.25). Will talk to an iron box if it can pull a bogged wagon.
* Hidden Incentive / Fear / Blind Spot: Running out of feed coin before winter cold snap; fears selling his last healthy beast to pay Guild arrears; blind spot: underestimates mud traction limits during wet fronts.
* Census (3-Class): Friction/Repetition: hand-loading sacks twice at ungraded mud detours (MED, +3 hr/haul). Breakdown: snapped wagon axle strands 180 kg cargo 1.2 km outside gates (HIGH). Failure Mode: rushing a saturated Zone 5 causeway crossing before drainage dries (CRIT, lost wagon/cargo).
* Deterministic Key Triggers: +trust: Clear Zone 5 rockslide or tow stranded axle with heavy quadruped/rover (+0.35); loan spare greased wheel bushing (+0.20). +friction / sabotage: Run autonomous freight hauling that undercuts his last contracted route (monopoly_threat +25, friction +0.35).
* Contract Bound: Start PRAGMATIC -> Primary loop: reopen Zone 5 freight detour -> Completion: reliable bulk hauling contract + lowers Guild City prices by 15% -> Cost bound: 1 rockslide breach or tow sortie (<= 400 Wh).
* Act 2 to Act 3 Arc: Becomes vital bulk transport artery connecting Zone 3 cargo salvage with civilized hubs without breaking Lane A single-rover mass limits.
8. Lady Vesna Maris (Pragmatic Merchant-Broker) [CORE]
* Role / Polity / Guild: Arbitrage Broker, Charter Financier, and Civic Council Chair / Terraced Guild City / Caravan and Merchant Bloc.
* Designation: PRIMARY for Contract/Patent Office & Commodity Pricing.
* Evidence / Prevalence / Falsification: Established by Audit 3 Section 2.5 #2 & #3 (guild charters, patent protection) and Section 2.8 #2 (Log Horizon council seat). Prevalence: ~0.5% elite brokers. Falsification: Council collapse or commodity crash wipes her treasury leverage.
* Economic Dependency & Worldview: Profits from spread arbitrage, seal-notary cuts, and stable toll volume; literacy_tier = 3 (double-entry ledgers, maritime/caravan law); tradition_bias = -0.20.
* Speech Register Tags: FORMAL_LEDGER, POLITE_SHARP, INCENTIVE_FRAMED.
* 24-Hour Schedule: 00:00-07:59 Terrace Villa; 08:00-11:59 Central Exchange Floor (tracks 8-commodity quotes); 12:00-13:59 Private Lunch Salon; 14:00-17:59 Charter & Patent Notary Desk (open by appointment or fee); 18:00-21:59 Villa Reception / Ledger Audit; 22:00-23:59 Villa. Festival override: hosts Harvest Market auction Day 75 (rare glass/quartz supply unlocks).
* MMP Cadence: Daily commodity price board update; Weekly guild tariff & monopoly_threat tally; Seasonal council budget ratification.
* Starting Stance: CAUTIOUS (trust = 0.30, friction = 0.20). Immediately calculates whether the robot is an investable asset or a disruptive bankruptcy hazard.
* Hidden Incentive / Fear / Blind Spot: Sees Guild City stagnating against growing monster raids and wants disciplined controlled modernization she profits from; fears hyper-deflation destroying credit houses; blind spot: assumes every entity has a coin price, misreading non-transactional loyalty (bond_strength) or grief.
* Census (3-Class): Friction/Repetition: reconciling conflicting hand-tallied weights from 3 valley markets weekly (MED, 4 hr/week). Breakdown: missing notary wax-quartz stamp delays contract sealing (MED, 2-day freeze). Failure Mode: mispricing an Earth tech patent too cheaply, igniting an instant Tier 3 Scribe boycott (HIGH).
* Deterministic Key Triggers: +trust: Sign a formal Exclusive Patent Revenue-Share (+0.35); standardize metric weights smoothly via Guild seal (+0.25); stabilize a commodity shortage (+0.20). +friction / sabotage: Break any sealed contract (CONTRACT_BREAKER, trust -0.50, instant vote NO); dump bulk unchartered goods on Exchange steps (monopoly_threat +30).
* Contract Bound: Start CAUTIOUS -> Primary loop: draft and honor patent/royalty charter -> Completion: Merchant Council Seat Vote + LICENSED_GUILD_PROPERTY sponsorship -> Cost bound: 25% salvage tithe OR 1 sealed tech charter.
* Act 2 to Act 3 Arc: Key Log Horizon pivot: converts cold technological disruption into durable civic treaty funding.
9. Kaelen Dross (Rival Student and Examiner) [OPT]
* Role / Polity / Guild: Ambitious Senior Scholar and Certification Rival / Academy Archive Enclave.
* Designation: SECONDARY for Academy Trial; MISUSE_ADVERSARY lite (competitive rule-bending without murderous intent).
* Evidence / Prevalence / Falsification: Established by Audit 3 Section 2.3 #4 (Frieren-style rival scholar teams inside formal certification trials). Prevalence: ~1.5% Academy student cohort. Falsification: Failing the seasonal trial permanently sends Kaelen to provincial tax clerking.
* Economic Dependency & Worldview: Non-noble family spent life savings on Academy tuition; must pass Surveyor Trial to avoid crushing debt; literacy_tier = 3; tradition_bias = -0.35.
* Speech Register Tags: COMPETITIVE_TERSE, TECHNICAL_JARGON, DEFENSIVE_PRIDE.
* 24-Hour Schedule: 00:00-05:59 Dormitory Study Cell; 06:00-07:59 Courtyard Practice Circles; 08:00-12:59 Outer Ruin Field Drills; 13:00-16:59 Lower Archive Reading Room; 17:00-20:59 Trial Prep Workshop; 21:00-23:59 Dormitory. Wet-front override: moves drills indoors, opening quiet conversation window.
* MMP Cadence: Daily timing drills on chalk circles; Weekly tutor review; Seasonal Surveyor Trial.
* Starting Stance: SUSPICIOUS (trust = 0.25, friction = 0.50). Views the Iron Outsider as an unfair non-human cheat stealing the single open archive fellowship.
* Hidden Incentive / Fear / Blind Spot: Terrified of returning home broke to face his parents; blind spot: optimizes strictly for exam speed scores, skipping field-thermal safety margins (T_max) under pressure.
* Census (3-Class): Friction/Repetition: scrubbing chalk errors manually after every timed circle test (LOW, 20 min/day). Breakdown: chipped slate stylus ruins a timed practical exam leg (MED). Failure Mode: ignoring wet-surface conductivity during exam rush, causing self-stun arc (HIGH, requires rescue or sabotage choice).
* Deterministic Key Triggers: +trust: Rescue him during the exam's wet-arc failure (+0.40, converts rival to ally); share fair non-cheating diagram feedback (+0.20). +friction / sabotage: Humiliate him publicly before examiners (friction +0.45, triggers rule-lawyer sabotage during trial: hiding beacon chalk).
* Contract Bound: Start SUSPICIOUS -> Primary loop: compete or cooperate in Surveyor Trial -> Completion: Trial Pass + clean rivalry resolution -> Cost bound: 1 trial day + 1 safety intervention risk.
* Act 2 to Act 3 Arc: If rescued/befriended, becomes an energetic translator of formal ancient schematics in Act 3; if sabotaged, lobbies Orthodox archivists against the robot.
10. Elder Corin Hale (Elder Remembering Zone 0's Taboo) [CORE]
* Role / Polity / Guild: Senior Oral Historian and Arbitration Elder / Outer Frontier Hamlets.
* Designation: PRIMARY for Frontier Council Seat & Oral History Decoding; SERVED by memorial rituals.
* Evidence / Prevalence / Falsification: Established by Game Spec v0.2 Zone 0 avoided taboo, Audit 3 Section 2.3 #1 (generational memory decay) & #7 (4-era ruins). Prevalence: ~0.5% (single oldest living witness). Falsification: Natural mortality or 10-year/40-year Frieren hibernation jump retires Corin permanently, leaving only written notes if recorded.
* Economic Dependency & Worldview: Supported by hamlet harvest shares; literacy_tier = 1 (remembers old songs, draws crude landmark shapes); tradition_bias = +0.80.
* Speech Register Tags: ORAL_CADENCE, MEASURED_ELDERSPEAK, MEMORY_ANCHORED.
* 24-Hour Schedule: 00:00-06:59 Timber Hearth-Hut; 07:00-09:59 Sunrise Boundary Look-Out (stares toward Zone 0 ridge); 10:00-13:59 Hamlet Well Bench (arbitrates minor disputes); 14:00-16:59 Rest / Story-Carving Porch (prime archival interview window); 17:00-20:59 Communal Stew Hearth; 21:00-23:59 Hearth-Hut. Festival override: leads Solstice Remembrance lanterns Day 105.
* MMP Cadence: Daily horizon check for guardian haze; Weekly boundary-warning retelling; Seasonal Solstice lantern count.
* Starting Stance: CAUTIOUS (trust = 0.30, friction = 0.30). Remembers his grandfather pointing at "the fallen bright stars that burned silence into the scrub" (earlier skycrane drops / predecessor era).
* Hidden Incentive / Fear / Blind Spot: Wants one truthful witness to write down the real story of why his childhood village abandoned the Zone 2 greenhouse before he dies; fears youths casually poking cursed ruins and waking the apex guardian; blind spot: blurs timeline gaps between Era 2 kingdom collapse and Era 3 predecessor arrivals.
* Census (3-Class): Friction/Repetition: repeating the same boundary taboo warning to skeptical youths every harvest (LOW). Breakdown: arthritis/cold snap confines him indoors, cutting porch access (MED). Failure Mode: oral-transmission drift misplaces a buried Zone 2 conduit fault by 200 m (MED, forces cross-check with robot Black-Box Replay).
* Deterministic Key Triggers: +trust: Share verified Black-Box Replay chronology respecting lost human names (+0.35); honor Zone 2 greenhouse memorial (+0.30); bring warm hearth tea/folk flower spell (+0.15). +friction / sabotage: Dismiss oral history bluntly as worthless noise (trust -0.35, locks Frontier Council vote); strip the mourning predecessor unit without consent (trust -0.60).
* Contract Bound: Start CAUTIOUS -> Primary loop: reconcile oral taboo with Era 3 black-box telemetry -> Completion: Frontier Council Seat Vote + hidden Era 2/3 vault clue -> Cost bound: 1 recovered black-box log + 1 quiet campfire cycle.
* Act 2 to Act 3 Arc: Anchors *Frieren*'s bittersweet time scale; dies naturally if a multi-decade dormancy jump triggers, leaving a carved token inside memory_flags (CORIN_LAST_RECORD) that enriches Act 3 endings.
11. Scribe-Factor Ilya Prent (Monopoly Enforcer / Misuse-Adversary) [CORE]
* Role / Polity / Guild: Senior Tariff Auditor & Ink-Seal Enforcer / Terraced Guild City / Scribe and Parchment Guild.
* Designation: MISUSE_ADVERSARY for Knowledge Media & Patent Disputes; PRIMARY for Scribe Guild Inspections.
* Evidence / Prevalence / Falsification: Established by Audit 3 Section 2.5 #1 & #2 (Bookworm parchment/ink suppression) and persona_discovery/SKILL.md misuse-persona rule. Prevalence: ~1% bureaucratic elite. Falsification: Exposed embezzlement or Council repeal of Scribe monopoly strips her legal authority.
* Economic Dependency & Worldview: Income tied strictly to pulp-vat monopolies, notary stamp fees, and confiscation bonuses; literacy_tier = 3; tradition_bias = +0.50 (weaponized to protect margins).
* Speech Register Tags: BUREAUCRATIC_COLD, LEGALISTIC_THREAT, POLITE_VENOM.
* 24-Hour Schedule: 00:00-07:59 Guild Compound; 08:00-11:59 Pulp-Vat Inspection Yard; 12:00-14:59 Notary Court Desk; 15:00-18:59 Street Patrol / Flyer Confiscation Rounds (actively targets unauthorized printed sheets); 19:00-21:59 Guild Council Backroom; 22:00-23:59 Compound. Festival override: absent on Harvest Market Day 75 auction (high-leverage stealth swap window).
* MMP Cadence: Daily tax stamp count; Weekly monopoly_threat audit; Seasonal literacy-restriction renewal.
* Starting Stance: HOSTILE (trust = 0.05, friction = 0.70). Views cheap bark paper or movable type as existential sabotage against her guild.
* Hidden Incentive / Fear / Blind Spot: Skims 12% of unreceipted paper confiscation sales to fund a private valley estate; blind spot: underestimates how fast decentralized woodblock copies circulate through Frontier Hamlets once literacy crosses Tier 1.
* Census (3-Class): Friction/Repetition: cross-checking hand-stamped serial marks on every legal sheet (LOW). Breakdown: wet front warps stacked parchment reserves (HIGH, sharp margin panic). Failure Mode: bribing an overzealous guard raid that accidentally alienates neutral Merchant Seat voters (HIGH, backfire opening).
* Deterministic Key Triggers: +trust: Pay exorbitant Scribe licensing fee or grant sole press rights (+0.25, temporarily buys peace while hurting community_morale). +friction / sabotage: Distribute open-source printed flyers (monopoly_threat +40, instantly fires Permit Revocation / Bribed Inspection Raid); expose her 12% embezzlement ledger to Vesna Maris (removes Ilya from seat).
* Contract Bound: Start HOSTILE -> Primary loop: resist or buy off Scribe monopoly crackdown -> Completion: Press Charter legalized OR Ilya removed via audit -> Cost bound: 1 stolen ledger audit OR 300 coin license.
* Act 2 to Act 3 Arc: Primary human antagonist demonstrating that Bookworm institutional pushback is real, legalistic, and non-combat solvable through evidence and council leverage.
12. Nadia Ferns (Industrial-Uplift Spokesperson) [CORE]
* Role / Polity / Guild: Reformist Tinker and Guild Apprentice Advocate / Terraced Guild City / Metal Guild reform wing.
* Designation: PRIMARY for Rapid-Uplift Ideology (Dr. Stone Senku-analogue).
* Evidence / Prevalence / Falsification: Established by Audit 3 Section 2.6 #3 (dual-leader ideological split driving earth_teaching_balance). Prevalence: ~1% reform leadership. Falsification: A catastrophic industrial accident (for example Sabatier/steam runaway) discredits her faction instantly.
* Economic Dependency & Worldview: Runs a cramped leased workshop funded by Frontier debt notes; literacy_tier = 2 (eagerly pushes to Tier 3); tradition_bias = -0.85.
* Speech Register Tags: EAGER_PRAGMATIC, QUANTITATIVE_FAST, IMPATIENT_IDEALIST.
* 24-Hour Schedule: 00:00-05:59 Back-Alley Workshop (late-night prototyping); 06:00-08:59 Sleeps at bench; 09:00-13:59 Guild City Market Pitch (recruiting labor slots); 14:00-18:59 Civic Work-Slot Site (aqueduct/kiln/berm); 19:00-23:59 Workshop. Storm override: tests waterproof gaskets outdoors intentionally.
* MMP Cadence: Daily build-queue check; Weekly tool-sharing roster; Seasonal civic infrastructure pitch.
* Starting Stance: CURIOUS (trust = 0.50, friction = 0.25). Obsessed with turning Mars scrap into pumps, eyeglasses, and printed manuals so famines end permanently.
* Hidden Incentive / Fear / Blind Spot: Lost younger siblings to winter fever before the aqueduct broke; blind spot: dismisses long-term ecology, invasive-seed risks, and guild trauma ("break the old rules first, clean up later").
* Census (3-Class): Friction/Repetition: re-filing rejected furnace-permit drafts every week (MED). Breakdown: blown prototype boiler valve injures apprentice hand (HIGH, halts work slot 5 days). Failure Mode: bypassing safety isolation to hit a festival demo deadline (CRIT, triggers Captain Vance crackdown).
* Deterministic Key Triggers: +trust: Share Dr. Stone dependency DAG tech (water pump, optical grinding, metric caliper) (+0.30, earth_teaching_balance +0.15); assign civic labor slots to her projects (+0.20). +friction / sabotage: Side repeatedly with Scribe/Orthodox suppression (friction +0.40, pushes her to build risky unlicensed tech independently).
* Contract Bound: Start CURIOUS -> Primary loop: complete 1 shared civic industrial build -> Completion: Reformist backing unlocked -> Cost bound: 1 Fabrication Bay batch + 4 human labor slot-days.
* Act 2 to Act 3 Arc: Pushes earth_teaching_balance toward 0.75 to 1.00. In Act 3, fights relentlessly to mobilize valley industry against the threat regardless of ecological cost.
13. Pell Ashbrook (Preservationist Archivist Spokesperson) [CORE]
* Role / Polity / Guild: Ecology-Minded Archivist & Folk-Spell Curator / Academy & Frontier Bridge.
* Designation: PRIMARY for Preservation Ideology (Dr. Stone Tsukasa-analogue).
* Evidence / Prevalence / Falsification: Established by Audit 3 Section 2.6 #3 (dual-leader split), Lane M invasive-seed warning, and Audit 3 Section 2.3 #2 (folk/cozy spells). Prevalence: ~1% preservation leadership. Falsification: Unchecked monster raids starving the valleys force moderates to abandon his coalition.
* Economic Dependency & Worldview: Modest Academy stipend plus Frontier herb barter; literacy_tier = 3; tradition_bias = +0.75.
* Speech Register Tags: GENTLE_MEASURED, ECOLOGICAL_WARN, POETIC_RESTRAINT.
* 24-Hour Schedule: 00:00-06:59 Seed-House Loft; 07:00-10:59 Zone 2 Border Flora Transect (logs biomass changes); 11:00-14:59 Academy Botanical Shelf; 15:00-17:59 Frontier Children's Folk-Spell Circle; 18:00-21:59 Tea Garden / Downtime Bench; 22:00-23:59 Seed-House Loft. Wet-front override: repairs damp ledger bindings inside Seed-House.
* MMP Cadence: Daily spore/blight sampling; Weekly ecology balance report; Seasonal seed-exchange ledger.
* Starting Stance: CAUTIOUS (trust = 0.35, friction = 0.30). Sympathetic to the robot's quiet curiosity, deeply fearful of Mars Earth-crops and factories conquering living valleys.
* Hidden Incentive / Fear / Blind Spot: Carries guilt that the old Kingdom collapsed by draining wetlands for runic power; blind spot: underestimates how badly commoners want clean water and warm lamps right now, sounding privileged during winter shortages.
* Census (3-Class): Friction/Repetition: hand-sorting spoiled marsh sample packets weekly (LOW). Breakdown: invasive algae sample spills near drainage ditch (HIGH, emergency quarantine). Failure Mode: refusing urgent metal/tool upgrades during escalating raid season (HIGH, raises Frontier casualties).
* Deterministic Key Triggers: +trust: Enforce strict Seed Vault quarantine before planting (+0.35); catalog folk/cozy spells without discarding them (+0.25); keep earth_teaching_balance <= 0.55 (+0.20). +friction / sabotage: Release Earth crops unquarantined (trust -0.60, leads organized blockade against Pod agricultural wing).
* Contract Bound: Start CAUTIOUS -> Primary loop: establish quarantine charter protecting native flora -> Completion: Preservationist backing unlocked -> Cost bound: 1 signed quarantine lock + 1 cataloged folk circle.
* Act 2 to Act 3 Arc: Balances Nadia Ferns directly. Forces the player to hold the middle (0.40 to 0.65 optimal translator balance) or pay steep trade-offs on either wing.
14. Hester Gable (Innkeeper and Ration Steward) [OPT]
* Role / Polity / Guild: Keeper of the Ridge-Way Inn & Communal Hearth / Outer Frontier Hamlets / Caravan Guild Affiliate.
* Designation: PRIMARY for Cozy Downtime, Lodging Upkeep, and Ration Cooking Hub.
* Evidence / Prevalence / Falsification: Established by Audit 3 Section 2.3 #5 (roadside inn snowstorm vignettes), 2.4 #2 (camp cooking/chemistry), and 2.7 #3 (Grimgar daily lodging upkeep). Prevalence: ~1.5% service stewards. Falsification: Unpaid toll spikes or extended monster siege shutters the inn.
* Economic Dependency & Worldview: Lives off lodging coin (4 coin/night bunk, 2 coin dock-shelter eaves), hot stew, and dried trail rations; literacy_tier = 1; tradition_bias = +0.20.
* Speech Register Tags: WARM_PRACTICAL, GOSSIP_DRY, NO_NONSENSE_HOST.
* 24-Hour Schedule: 00:00-04:59 Back Pantry (asleep); 05:00-07:59 Hearth Fire & Porridge Prep; 08:00-13:59 Common Room Counter (rumors, lodging fees, ration trade); 14:00-16:59 Cellar / Salting Casks; 17:00-22:59 Evening Crowd Hub (highest multi-NPC eavesdrop density); 23:00-23:59 Lock-up & Sweep. Storm override: packs inn full for 4-day wet front (unlocks multi-NPC vignette cards).
* MMP Cadence: Daily hearth fuel & stock check; Weekly salt-cask rotation; Seasonal Harvest brew batch.
* Starting Stance: PRAGMATIC (trust = 0.40, friction = 0.15). Charges fair coin, keeps dry floor space for iron travelers as long as they don't drip oil on her planks.
* Hidden Incentive / Fear / Blind Spot: Quietly shields displaced families on credit; blind spot: trusts familiar inn regulars even when economic desperation drives them to leak rumors to Scribe auditors.
* Census (3-Class): Friction/Repetition: scrubbing mud/ash tracks off hearthstones thrice daily (LOW). Breakdown: spoiled salt cask ruins 20 days of winter rations (HIGH). Failure Mode: serving improperly boiled marsh-beast meat before toxin assay (HIGH, companion food-poisoning stall).
* Deterministic Key Triggers: +trust: Pay lodging honestly + deliver rendered/sealed fat or safe hydro-tea leaves (+0.25); cast Warm-Coaster or Brass De-Oxidizer cozy spell (+0.15). +friction / sabotage: Leak grease/coolant inside dining hall or fail to pay shelter tab (friction +0.35, locks dock-eave access).
* Contract Bound: Start PRAGMATIC -> Primary loop: secure safe dock-eaves + rumor hub -> Completion: Standing Hearth Account -> Cost bound: 2 to 6 coin/day upkeep or periodic firewood/salt barter.
* Act 2 to Act 3 Arc: Emotional anchor of the settlement. When named allies die, Hester updates the hearth wall's wooden tally tags visibly during grief_and_recovery.
15. Jarek Thorne (Optical Grinder and Precision Craftsperson) [OPT]
* Role / Polity / Guild: Lens Grinder, Spectacle Maker, and Fine-Scale Calibrator / Terraced Guild City / Metal & Tinker Affiliate.
* Designation: PRIMARY for Optical Alignment & Glass Repair; CUSTOMER for orbital/capsule flint glass.
* Evidence / Prevalence / Falsification: Established by Audit 3 Section 2.5 #5 (eyeglass grinder optical alignment bottleneck), Section 2.6 #1 (Dr. Stone glasses demo), and Lane M non-printable optical glass rule. Prevalence: ~0.5% precision artisans. Falsification: Cataracts worsening without brighter lamps or younger apprentice forces retirement.
* Economic Dependency & Worldview: Relies on rare flawless quartz pebbles, rouge polishing grit, and steady sunlight windows; literacy_tier = 2 (geometry angles, focal marks); tradition_bias = +0.15.
* Speech Register Tags: QUIET_EXACT, OPTICAL_DETAIL, DRY_PATIENCE.
* 24-Hour Schedule: 00:00-06:59 Upstairs Flat; 07:00-11:59 North-Window Grinding Bench (uses crisp morning light); 12:00-12:59 Quiet Lunch; 13:00-16:59 Calibration Bench (accepts lenses, prisms, calibration plates); 17:00-18:59 Closes shutters as light fails; 19:00-23:59 Flat. Storm override: refuses delicate polishing on overcast days (insufficient natural lux).
* MMP Cadence: Daily grit-cloth wash; Weekly eyepiece alignment check; Seasonal Guild glass-caravan bid.
* Starting Stance: CAUTIOUS (trust = 0.35, friction = 0.15). Fascinated by precision machined mounts once handed one clean specimen.
* Hidden Incentive / Fear / Blind Spot: Going blind in his left eye from decades of glare; longs to pass down exact curvature gauges before he can no longer read them; blind spot: assumes all smooth crystal is pure silica, risking micro-stress fracture on weird mana-doped quartz.
* Census (3-Class): Friction/Repetition: hand-lapping coarse facets for 6 hr per lens (MED). Breakdown: grit dust ruins final mirror polish (HIGH, restarts 3-day grind). Failure Mode: polishing mana-doped crystal with heat friction until thermal shock shatters rare blank (CRIT).
* Deterministic Key Triggers: +trust: Bring Zone 7 orbital debris lens blank or salvaged calibration plate (+0.35); gift bright steady LED task lamp (+0.30, extends shop hours past 17:00). +friction / sabotage: Demand rushed uncooled grinding (friction +0.30, high shatter chance).
* Contract Bound: Start CAUTIOUS -> Primary loop: restore optical calibration + lamp trade -> Completion: Repaired LiDAR/camera alignment plate (+/-2.0 mm -> +/-0.05 mm field restore assist) -> Cost bound: 1 glass blank + 1 LED task-lamp kit.
* Act 2 to Act 3 Arc: Direct cross-lane link solving Lane A/M's unprintable optical glass bottleneck via grounded human skill instead of sci-fi magic.
3.2 Minor Town Archetypes (8 Reusable Deterministic Background Roles) [OPT]
1. Water-Carrier (ARCH_WATER_CARRIER): 05:00-11:00 Well-to-Terrace haul; 12:00-17:00 Rest/bucket patch. literacy_tier = 0. Labor slot: Heavy Hauling. High rumor sensitivity to aqueduct contamination.
2. Night Watchman (ARCH_NIGHT_WATCH): 20:00-05:00 Lantern beat (witness_radius_m = 18 m); 06:00-19:59 Asleep. literacy_tier = 1. Labor slot: Guard. Enforces curfew; bribed/distracted cheaply by loud rain or false chime.
3. Dock-Shelter Clerk (ARCH_DOCK_CLERK): 07:00-18:00 Ledger booth. literacy_tier = 2. Collects daily bay upkeep fees (2 to 6 coin) and logs chassis entry manifests.
4. Bellows-Cranker (ARCH_BELLOWS): 06:00-16:00 Forge Annex (85 dB cover). literacy_tier = 0. Labor slot: Kiln Throughput (+30% speed when fed rations).
5. Toll-Gate Inspector (ARCH_TOLL_INSPECT): 06:00-19:00 South Causeway Gate. literacy_tier = 2. Checks patent seals and applies Tier 1 to 3 Guild tariff multipliers.
6. Ink-Boiler Apprentice (ARCH_INK_BOILER): 07:00-15:00 Pulp-Vat Shed. literacy_tier = 1. Vulnerable to Ilya Prent's confiscations; cheap informant for printing-press leaks.
7. Salvage-Yard Runner (ARCH_SALVAGE_RUNNER): 08:00-17:00 Frontier Scrap Heap. literacy_tier = 1. Trades rusted bolts, scrap copper wire scraps, and rumors of monster-moved wrecks.
8. Festival Bell-Ringer (ARCH_BELL_RINGER): 06:00, 12:00, 18:00 Bell Tower (plus Season Festival days). literacy_tier = 1. Broadcasts city-wide acoustic timing pulses usable to test mimicry/RT60 echo flaws.
4. Act 2 First Contact Sequence and Language-Decoding Protocol (Non-LLM)
All contact phases execute deterministically via finite-state nodes, diagram-match puzzles, and pre-authored lexicon entries. Zero runtime LLM is used anywhere.
4.1 Five-Phase Progression State Machine [CORE]
* Phase 0: Act 1 Cliffhanger (Pre-Contact, Locked Gate): Apex guardian shifts away from the Zone 0 rim due to spreading resonance corruption. Player detects fresh wood-ash, boot prints, and cart ruts beyond the ridge. Still zero dialogue or UI trade panels.
* Phase 1: Gesture and Object Exchange (Distance & Threat De-escalation): Player meets First Contact (Toma Reed) or Frontier scout at the damaged boundary village. Available actions strictly non-verbal: POWER_DOWN_JOINTS (reduces perceived threat height), LOWER_OPTICS, SET_OBJECT_DOWN (copper ring, clean water cup, warm battery block), RETREAT_5M. Moving quickly (>1.5 m/s), holding uncrated hydraulic shears, or emitting >80 dB alarms resets Phase 1 back to FLEE (+1 day delay). Success unlocks CONTACT_TOLERATED.
* Phase 2: Shared Math and Physics Diagrams: Player scratches or projects deterministic universal anchors in dirt/limestone/slate:
1. Counting prime dot groups (2, 3, 5, 7, 11).
2. Right-triangle ratio (3-4-5) proving intentional geometric agency.
3. Balance-beam lever icon (mass x arm).
4. Water phase diagram (ice / liquid / steam driven by heat icons matching Lane B's Heat rune).
Completing 3 of 4 proofs unlocks SHARED_REFERENT_CONFIRMED and unlocks Phase 3 Lexicon Table.
* Phase 3: Grounded Lexicon Table and Dual-Layer Script (*Tunic* Discipline): The ancient/local script uses a strictly consistent compositional grammar built from 24 geometric/phonetic root radicals matching Lane B opcodes 1-to-1 (Heat, Cold, Flow, Stop, Gate, Mass, Safe, Hazard, Water, Stone, Iron, Time, Memory, Share, Owe, Bound).
* No magical auto-translator: Robot optical sensors track hypothesis confidence tags (0.00 to 1.00), while players can visually identify repeated radicals on ruins, signs, and the collectible 24-to-32-page Dual-Layer Primer (eroded ancient diagrams + terse Unit 04 predecessor pencil marginalia) to infer unseen labels early BEFORE confidence reaches 1.00.
* Reaching >=12 verified nouns + 6 verbs + 4 modifiers transitions literacy_tier linkage and unlocks Phase 4 template exchanges.
* Phase 4: Trade, Patent, and Treaty Templates: All negotiation, trade, and council actions use deterministic slot-filled templates rendered from the verified Lexicon Table:
* Barter Slot: [GIVE: item + qty] + [RECEIVE: item + qty] + [VALID_DAYS: N].
* Patent Slot: [TECH_ID] + [SCOPE: Exclusive / Open] + [ROYALTY: %] + [GUARANTOR: guild_id].
* Treaty/Council Slot: [ACCESS_RIGHT] + [SAFETY_COMMITMENT] + [PENALTY_CLAUSE].
Missing a verified token renders an explicit [UNKNOWN_RADICAL: visual_glyph] warning rather than guessing, encouraging field scans, Primer hunting, or Toma tutoring before signing risky legal clauses.
4.2 Knowledge Media Literacy Ladder (*Ascendance of a Bookworm*) [CORE]
Unlocks physical distribution of diagrams, safety pamphlets, and lexicon copies across Zone 6:
1. Tier 0 (CLAY_WAX_SLATE): Scratchable reusable practice tiles. Max 1 copy per manual craft hour; ruined by wet fronts.
2. Tier 1 (BARK_FIBER_PAPER_SOOT_INK): Requires Zone 2 fiber pulp + ash lye + soot/resin binder. Permanent lightweight Primer pages; vulnerable to Guild 1 paper tariffs.
3. Tier 2 (WOODBLOCK_RUNE_PRINTS): CNC or hand-carved repeatable plates. Prints 10 safety/diagram flyers per hour; immediately spikes Scribe Guild monopoly_threat.
4. Tier 3 (MOVABLE_TYPE_PRESS): Requires cast lead/tin type (Metal Guild / Fabrication Bay) + linseed/lipid ink. Mass-distributes standardized grammar & hygiene guides, accelerating town literacy and pushing earth_teaching_balance past 0.50 to 0.75.
4.3 Acoustic and Linguistic Mimicry Defense Checks (*Frieren* Threat Spoofing) [OPT]
In Act 2/3, corrupted threats (evolved Harmonic Weavers) replay genuine Zone 6 villager pleas or dead predecessor voice-check chirps using stolen deterministic packet templates. Catching a spoof uses 3 checkable tells (zero LLM intuition required):
* Timestamp Monotonicity Flaw: Packet claims a relay timestamp newer than the last synced heartbeat (mirrors v0.2 Section 6E).
* Acoustic RT60 / Reflection Mismatch: Close-range plea carries open-valley echo tail inside a tight stone corridor.
* Pitch/Cadence Interval Drift: Repeats exact vowel spacing identically twice within 10 seconds with zero breathing pause.
Trusting an unverified cry springs an ambush; flagging the spoof protects Frontier scouts and yields +0.30 trust with Captain Vance.
5. Companion Divergence, Grief, and Moral Friction Mechanics (*NieR* / *Grimgar*)
5.1 Paired trust and friction State Machine [CORE]
Linear "give tea until max bond" loops are prohibited. Every core companion/partner tracks both trust (0.0 to 1.0) and friction (0.0 to 1.0):
* State GUARDED (trust < 0.35): Refuses high-risk sorties and withholds hidden incentives.
* State COOPERATIVE (trust >= 0.35, friction < 0.50): Standard operational teamwork; cozy downtime adds +0.05 to +0.10 trust, capping at 0.75 if never tested by hardship.
* State VOLATILE_STRAIN (friction >= 0.50): Triggered by conflicting ethics (stripping a mourning unit, breaking a promise, withholding corrupted death telemetry, rushing dangerous climbs). Companion interrupts optimal commands, snaps terse disagreement lines, or sits out optional shifts.
* State RESILIENT_RECONCILED (trust >= 0.75 achieved AFTER surviving at least one VOLATILE_STRAIN event and running an honest accountability dialogue/shared recovery): Unlocks maximum bond_strength ceiling (1.00) and stabilizes Act 3 sacrifice/understanding choices.
5.2 Human grief_and_recovery After Permanent Loss (*Grimgar*) [CORE]
Death of a named human ally (Sera, Oren, town specialist) OR stripping a long-paired predecessor chassis (stripped=true) triggers permanent non-rewind grief on linked NPCs:
* Stage 1 (SHOCK, Days 0 to 2 post-loss): Affected NPC halts MMP obligations (shop closed, scout shifts missed, missed deliveries). Dialogue templates restrict strictly to short denial/silence markers.
* Stage 2 (WITHDRAWAL, Days 3 to 5): NPC abandons cooperative work slots; refuses new contracts; community_morale drops -0.10 locally.
* Stage 3 (BLAME_OR_BARGAINING, Days 6 to 8): Raises friction +0.25 if player led the lethal sortie or stripped the paired unit for parts. Offers an explicit confrontation beat: deflect blame (permanent trust -0.30 cap) vs. acknowledge responsibility (friction -0.20).
* Stage 4 (MEMORIAL_PENDING): Unlocks an optional tangible quest: retrieve a personal token, erect a stone/metal marker at the wreck site, or carve the name into Hester's Inn hearth tally.
* Stage 5 (RECOVERING, post-memorial or Day 14+): Restores partial work capacity; unlocks permanent bitter-sweet memory_flags entry (HONORED_MEMORIAL) feeding bond_strength +0.20 and preventing Choice 1 memory erasure from feeling hollow.
Role-Interdependence Fragility: Every lost specialist permanently removes their concrete civic verb until a replacement is trained over 10 to 15 days (for example losing Bramwell halts AR500 forging; losing Toma stalls live Tier 3 lexicon mediation unless another apprentice crosses Tier 2).
5.3 Non-Hostile Mourning Predecessor Encounter (UNIT_09_CHIME_TENDER) [CORE]
Located in an overgrown Zone 2 perimeter greenhouse / ruined shrine (unlocked strictly late Act 1 edge / Act 2 discovery without human towns inside Zone 0):
* Chassis Spec: Weathered legacy utility quadruped with cracked left optic and rusted weather-chime bracket.
* Mutated Human-Preparation Directive: Executes an endless loop watering dead planter trays and ringing a broken weather chime every dusk awaiting "Crew Shift B" that never launched.
* Interaction Options (Zero Combat Required):
1. ARCHIVE_BLACK_BOX_REPLAY: Downloads deterministic archival timeline revealing why the crew never arrived and contrasting with Elder Corin's taboo song.
2. REPAIR_CHIME_AND_LEAVE_INTACT: Spends 1 copper wire spool + 20 Wh. Preserves spare_bodies_alive count? No, leaves it autonomous as a friendly sanctuary waypoint; raises bond_strength +0.15 and Frontier Council respect (trust +0.25 with Corin).
3. STRIP_FOR_SPARES: Permanently flags UNIT_09_STRIPPED = true. Yields 1 matched harmonic drive + 1 Li-ion cell module immediately, but spikes Toma/Corin friction +0.45, triggers grief_and_recovery on Toma if witnessed, and permanently locks out Corin's voluntary Council YES vote.
4. REPROGRAM_SAFE_TRANSFER: Requires Tier 3 archive firmware key + clean G_max verification. Relocates Unit 09 gently as a guardian/water-tender at the Zone 2 hamlet bridge, satisfying both utility and empathy.
5.4 Main Thread and Subagent Deterministic Divergence (*NieR: Automata*) [CORE]
The Main Thread in the Zone 0 Datacenter Pod optimizes strictly for a deterministic utility function (w_hardware * PodSurvival + w_data * MissionIntegrity + w_threat * ThreatContainment). It does NOT dynamically improvise prose; it flips between 3 crisp policy states:
* ALIGNED (bond_strength unthreatening, contact_value_axis <= 0.65, zero pod-breach risk): Standard rune compile queue and relay sync.
* CONSERVATIVE_LOCKDOWN (triggered if First Contact enters Zone 0 unescorted OR player risks damaging the pod's last MMRTG/compute deck): Automatically seals Datacenter Bay outer doors, quarantines human contact outside the airlock, and prioritizes self-repair jobs ahead of user requests.
* COLD_OVERRIDE_CONFLICT (Act 3 crisis if player attempts to divert >60% pod compute/memory to save human settlements or delete the protected firmware partition): Main Thread delays rune compiles, conceals threat telemetry packets under local_only priority, and requires either a physical cable bypass (compute_headroom check) or Choice 1 resolution.
5.5 Cozy Folk & Non-Combat Circles for Downtime and Grief Recovery (*Frieren*) [OPT]
6 zero-combat Rune VM circuits using existing opcodes, yielding direct social/moral value during camp charge cycles and festivals:
1. BRASS_DEOXIDIZER: Cleans corroded hinges, chimes, and inn lanterns (+trust with Hester/Bramwell).
2. RAIN_CURTAIN_UMBRELLA: Localized hydrophobic air-sheet keeping paper manuals dry during wet fronts.
3. SPICE_WARMTH_COASTER: Steady 15 W thermal mug pad for hearth tea scenes (+0.05 bond_strength).
4. LOST_KEY_RESONANCE_PING: Tiny acoustic tick locating dropped metal bolts/keys inside dark floor cracks.
5. FLOWER_BLOOM_MOISTURE_TRIGGER: Condenses dew on wildflower buds for memorial cairns (grief_and_recovery accelerator).
6. LULLABY_ACOUSTIC_CHIME: Gentle 3-tone harmonic loop reducing night-watch friction and stabilizing anxious scouts.
6. Seed Provenance, Core vs. Optional Tags, and Open Critic Risks
6.1 Seed Provenance Matrix
* persona_discovery/SKILL.md: Record-first authoring, surface designations, MMP cadences, 3-class friction census, evidence/prevalence/falsification, misuse/exclusion classes, contract bounds. [CORE]
* *Citizen Sleeper*: Condition-tied bandwidth and deterministic trust-clock progress. [CORE]
* *Kenshi*: Indifferent sovereign polities, contraband checks, bounty/faction thresholds. [CORE]
* *Log Horizon*: Outsider legal status ladder, 3-of-4 Civic Council utility voting, sealed contract law, 8-commodity price shocks, earth_teaching_balance ripples. [CORE]
* *Ascendance of a Bookworm*: 4-tier Knowledge Media printing ladder, 4 reactive guilds, monopoly_threat sanction ladder, non-conjurable craft inputs (Jarek optics, copper). [CORE]
* *Dr. Stone*: Skeptic-to-ally tangible miracle demonstrations (Maren ECLSS well, Bramwell quench press), human labor slots, Nadia vs. Pell ideological split. [CORE]
* *Genshin Impact*: 24-hour deterministic NPC schedules with weather overrides, 4-season 120-day festival calendar, permanent world-state reclamation quests. [CORE] / [OPT]
* *NieR: Automata*: Non-hostile mourning predecessor (UNIT_09_CHIME_TENDER), Black-Box Replay chronology, Main Thread utility divergence. [CORE]
* *Frieren: Beyond Journey's End*: Generational memory decay (Elder Corin), 6 folk/cozy spells, Surveyor Certification Trial with rival Kaelen, acoustic mimicry spoofing. [CORE] / [OPT]
* *Grimgar of Fantasy and Ash*: Paired trust/friction, permanent-loss grief_and_recovery, mundane lodging/ration upkeep, role-interdependence loss penalties, rookie error curves. [CORE]
* *Tunic* (via Audit 3): Dual-layer compositional 24-radical script and torn out-of-order Primer manual pages. [CORE]
6.2 Core vs. Optional Summary
* [CORE]: Act 2+ gating, 3 polities, 4 guilds, 11 load-bearing named personas (#1 to #6, #8, #10 to #13), sanction/contract/legal ladders, 3-of-4 council vote, 5-phase First Contact & Lexicon protocol, Knowledge Media ladder, paired trust/friction, grief_and_recovery, UNIT_09_CHIME_TENDER, and Main Thread divergence.
* [OPT]: 120-day seasonal festival modifiers, 8-commodity dynamic price curves, 4 specialist/downtime named personas (#7 Oren, #9 Kaelen, #14 Hester, #15 Jarek), 8 minor town archetypes, 6 cozy folk spells, and acoustic mimicry spoofing.
* [DEFER]: Multi-decade hibernation jump visual/map re-skinning rules (belongs in Lane F epilogue consolidation).
* Audit Fix Status (2026-12-27): Section 6.2 roster count reconciled to 11 CORE / 4 OPT (15 total); marked implemented-unverified for verifier_25_55.
6.3 Open Critic Risks and Act 2/3 Reachability Gaps
1. RISK-E1 (Zone 6 Collision, RESOLVED via ZONE_6M_RIDGE_SCREE): Resolved per CANONICAL-CONSTANTS-AND-ZONE-LOCK Section 4. Civilized fringe stays in Zone 6 inhabited valleys, while the 10 kWe Kilopower wreck sits separately on the uninhabited High Ridge Scree overlook (ZONE_6M_RIDGE_SCREE). Closed pending independent verification (DT-CENSUS-EIJK-01).
2. RISK-E2 (Gravity Constant Drift, SYNCED in Lane C v2): Resolved per CANONICAL-CONSTANTS-AND-ZONE-LOCK Section 2.1 and LANE-C-WORLD-MOBS-ECONOMY-SPECS.md v2 (retired-drive-doc). Caravan hauling weights and slope grades now align across Lanes A, C, and M on locked 9.81 m/s^2 (1.00 g) and 1.225 kg/m^3. Closed pending independent verification (DT-CENSUS-EIJK-01).
3. RISK-E3 (Civic Council 3-of-4 Deadlock Soft-Lock, P1 Watch): If a player bankrupts Bramwell/Ilya, strips Unit 09 (losing Corin), and alienates Captain Vance simultaneously, legal Zone 7 entry could deadlock. *Required fallback in Lane F*: Ensure BANNED_ANOMALY still retains an illicit high-risk Frontier smuggling/stealth ingress into Zone 7 so Act 3 remains reachable without reloading the save.
4. RISK-E4 (First Contact Identity Canon Gap, RESOLVED per Sec 16 item 4, implemented_unverified): Supersedes the legacy Game Spec v0.2 "Child, adventurer, or survivor" wording. First Contact is canonically locked to persona #5 NPC_TOMA_REED (Toma Reed, CORE, Apprentice Courier, OUTER_FREEHOLDS / Frontier Hamlets), age band 14 to 16 years old (default 15), starting at literacy_tier = 0 on Act 2 entry and advancing deterministically 0 to 3 via player teaching (strictly Act 2+; zero live appearance in Act 1). Pending independent verifier closure (INTAKE-ADVWORLD-9).
5. RISK-E5 (Knowledge-Gated Ending Reachability, RECONCILED to Lane K 4-Ending Matrix, P2): Reconciled wording from legacy '5th Ending' reference to match LANE-K-NARRATIVE-BRANCHES-ENDINGS.md (retired-drive-doc) formal 4-Ending Reachability Matrix (E1 to E4, zero undefined 5th fail state). If Toma Reed is lost permanently in Act 2 and ACADEMY_INNER is locked via CONTRACT_BREAKER, E1 to E4 remain reachable through alternate non-Academy evidence paths.
6. RISK-E6 (Dual-Leader Extremism Softness, P2): Ensure neither Nadia Ferns nor Pell Ashbrook reads as a strawman; playtest template weighting so balanced 0.40 to 0.65 and extreme <0.25 / >0.75 routes both feel morally coherent and concretely rewarding.
7. RISK-E7 (Unpriced Peak Load on Inn/Gate Queues, P2): Festival days (Day 10, 45, 75, 105) increase NPC co-location sharply. Verify deterministic witness-radius overlaps during greybox so stealth bypasses remain solvable at peak crowds.
7. Cross-Faction Mediation, Boundary-Drop Protocols, and Archival Discrepancies (v2, :30 Tick, [ACT 2+ ONLY])
Pre-code faction, persona, and world-depth specification only (zero runtime LLM). Strictly gated by act_2_boundary_crossed == true so Act 1 (Zones 0 to 4) remains 100% zero-sapient.
7.1 Cross-Faction Mediation Templates Without Merging Strata (DT-DISC-F05, F8 + F9)
Civilized Act 2+ hubs preserve non-intersecting social strata (F9: nobles, guild artisans, Academy clerks, and dockside/frontier laborers never collapse into one tavern party). When a conflict spans two polities or guilds, mediation operates strictly through register/order restructuring templates (F8):
* Template MED-01 (Charter Split Order): Separates contested salvage rights by physical elevation or resource class (for example, Guild keeps surface scrap < 500 kg while Academy receives etched tablets and calibration logs). Keeps both factions inside separate jurisdictions with zero forced co-location.
* Template MED-02 (Escrow Relay Warrant): Transfers disputed fees or toll bonds through a neutral bonded scribe house with a 3-day verification cooling window (escrow_release_tick), preventing face-loss escalation (face_prestige polity compatible) while providing stamped receipts (procedural_audit polity compatible).
* Template MED-03 (Dual-Register Notice): Issues two identically scoped decrees written in incompatible polity registers (honor/stewardship phrasing for frontier nobles, checksum/clause numbering for Guild bridge customs) so neither side perceives cultural capitulation.
* Anti-Merging Rule: Mediation updates faction_standing deltas and charter_lock_state flags without forcing named personas from incompatible social classes to share scenes or party rosters.
7.2 Contactless Boundary-Drop Exchange Markers & Constable Split (DT-DISC-I01, I1 + I2)
* Contactless Boundary-Drop Markers (I1): Along the Zone 0 perimeter and suspicious quarantine borders (TOWN-05 outer pad, ZONE_4 ridge cairn), factions can interact in PASSIVE mode via standardized physical drop-markers:
* *Iron Peg + Chalk Tally:* Offers barter goods (iron rivet pouch, dried botanicals) inside gift_radius with zero face-to-face witness required.
* *Inverted Brass Bell / Red Rag:* Signals quarantine hold or patrol sweep; crossing before reset flags boundary_breach = true.
* *Sealed Wax Cylinder:* Carries stamped assay/treaty packets accepted by procedural_audit clerks without granting entry clearance to the carrier.
* Internal Compliance vs. External Constable Split (I2): Faction enforcement explicitly splits into two separate actors/meters:
* internal_compliance_score (Guild ledger clerk / Academy archivist): Tracks paperwork accuracy, checksum validity, and tax/toll settlement. Failures freeze charters and licenses without sending armed pursuit.
* external_constable_alert (Bridge guard / Captain Vance patrol): Tracks physical trespass, witness-seen theft, and quarantine breaches. Escalates through alert_tier = 0 -> 1 -> 2 independently of whether internal paperwork is clean.
* Play-Test Scenario PT-E-SPLIT-01: Player maintains spotless internal_compliance_score with the Guild treasury yet sneaks unpaid cargo past a witnessed quarantine marker after dusk. Internal clerk charters remain valid while external constables still raise alert_tier = 1 along the bridge road, producing crisp institutional friction rather than one flat reputation bar.
7.3 Paired Public-Legend vs. Archival-Ledger Discrepancy Strings (DT-DISC-I02, I3)
Major Act 2+ landmarks carry two diverging, non-converging deterministic text records tied directly to real risk decisions (zero LLM):
* TOWN-05 Old Sluice Bridge:
* *Public Legend:* "Built in a single dry season by the First Masons; never failed a cart."
* *Archival Ledger:* "Repair log Year 14 notes scour under Pier 2; max axle load quietly cut 35% after spring flood."
* *Real Risk Decision:* Hauling a heavy Warthog/trailer over Pier 2 during high water triggers deterministic pier-stress warning unless rerouted or load-shed.
* RUIN-04 Outer Observatory Terrace:
* *Public Legend:* "Abandoned when the sky went quiet; empty stone shells only."
* *Archival Ledger:* "Quartermaster inventory lists three sealed copper grounding rods still buried beneath the north retaining wall."
* *Real Risk Decision:* Grants Zone 7 storm-anchor salvage clue only to players who cross-check archival ledgers rather than relying on tavern gossip.
* ZONE_6M_RIDGE_SCREE High Ridge Marker:
* *Public Legend:* "Cursed fire-stone ridge where winter drafts turn warm."
* *Archival Ledger:* "Surveyor note 09 records dead scrub halo, metallic taste downwind, and 10 m compass drift near cracked cylinder."
* *Real Risk Decision:* Prepares players for Kilopower thermal/radiation exclusion zone via empirical observation instead of superstition.
7.4 Settled Defaults & Revision Note (v2)
* DT-CENSUS-EIJK-01 confirmed clean: RISK-E1 (L561 ZONE_6M_RIDGE_SCREE), RISK-E2 (L562 9.81 m/s^2), and RISK-E5 (L565 Lane K 4-Ending Matrix) are already reconciled to canonical docs.
* MED-02 escrow cooling window (3 days), TOWN-05 Pier 2 axle-load reduction (35%), and internal_compliance_score vs external_constable_alert separation declared explicitly as [Owner Determination].
* Revision Note (v2, 2026-12-25, :30 Fixer Tick): Added Section 7.1 (DT-DISC-F05: mediation templates preserving non-intersecting social strata), Section 7.2 (DT-DISC-I01: contactless boundary-drop markers + internal-compliance vs external-constable split + PT-E-SPLIT-01), Section 7.3 (DT-DISC-I02: paired public-legend vs archival-ledger discrepancy strings tied to risk decisions), and verified DT-CENSUS-EIJK-01 stale-note reconciliation. All 4 touched register rows marked strictly implemented-unverified pending independent :25/:55 verification.
7.5 Courier-Mediated Message Exposure & Vertical Mobility Friction (v3, DT-DISC-M03)
Inspired by closed vertical civic architecture (SEED-GAP-AUDIT-13-STRUCTURAL-EXTRACTION.md, Cards M4 and M5, inspiration tier only; strictly Act 2+ [act_2_boundary_crossed == true] with zero runtime LLM):
* Human-Mediated Vertical Bottleneck: Inside multi-tier settlements lacking mechanical elevators (guild archives, cistern towers, terrace vaults), physical freight and written dispatches move via assigned human porters along stairwells.
* Deterministic Exposure & Boundary Mode Rules:
* Sending a sealed dispatch via the official porter network (boundary_contact_mode = RUMOR_ONLY) flips courier_oversight_flag = true (+0.15 Authority visibility, 0 personal stamina cost, 1 day transit).
* Carrying the dispatch personally (boundary_contact_mode = DIRECT) keeps courier_oversight_flag = false (0 Authority leak) at the cost of explicit stamina/load and physical checkpoint visibility.
* Leaving a coded passive chalk/peg note at a stairwell landing (boundary_contact_mode = PASSIVE) avoids porter logging but drops rich context to coarse enum tags.
* Base-vs-Top Leverage Rule: Lower-tier mechanical/maintenance crews (water pumps, sluices, thermal vents) hold physical continuity leverage (service_delay_days = 1 to 3) countering upper-tier administrative/archive control without direct combat.
* Play-Test Scenario PT-E-COURIER-01: Player sends a petition regarding TOWN-05 Pier 2 load warnings (-35% axle limit) via official porter. Deterministic outcome: courier_oversight_flag flips true; guild magistrate sees the petition 1 day early and queues a formal toll audit; player gains witness testimony on the 6-channel Ripple Ledger without losing progress if bypassing via personal stair carry instead.
Revision Note (v3, 2026-12-25, :30 Fixer Tick): Cleared reopened DT-CENSUS-EIJK-01 (L256 residual wording scrubbed to Lane K 4-Ending Matrix E1 to E4; L565 updated from archived Lane K v1 ID to active Lane K v2 ID retired-drive-doc) and added Section 7.5 (DT-DISC-M03, [Owner Determination] defaults). Zero Storyline Node Graph Sheet changes needed (NEEDS_DEPTH_EXPAND = 0). Both rows marked strictly implemented-unverified pending independent :25/:55 verification.
8. Literacy-Gated Valuation Inversion Matrix (DT-DISC-N03, P2, Act 2+ Only)
> Revision Note (v4, 2026-12-25, :35 Cluster E Fixer Tick): Added Section 8 (DT-DISC-N03 literacy-gated appraisal matrix; zero unsupported ransom anecdotes per DT-VER-A14-01) and Section 9 (DT-DISC-O02 Lane E slice: deterministic Act 2+ faction policy reactions to Lane G v4 dual-horizon remediation states; zero Nausicaa factual canon claim per :40 SOURCE-VERIFY-AUDIT-15 C6). Marked strictly implemented-unverified pending independent :25/:55 verification. Zero banned separators, zero runtime LLM.
In Act 2+ (act_2_boundary_crossed == true), local factions appraise recovered precursor archives, schematics, and illuminated fragments using a deterministic utility function:
* SUPERSEDED by v8 Section 13 & Section 35A (DT-DRIFT-EIL-01; formerly duplicate Section 16): perceived_value = base_material_value + (w_orn * surface_ornament) + (w_util * literacy_multiplier * true_utility). Superseded v4 duplicate valuation matrix rows collapsed here (retained in git history; canonical 4-tier table lives solely in v8 Section 13, INTAKE-ADVWORLD-10).
	* Anti-Arbitrage Rule: Appraised buy/sell spread remains bounded by Lane C's <= 0.60x round-trip floor so players cannot farm scrip simply by hauling scrap between two settlements without genuine discovery or translation work.
9. Act 2+ Faction Policy Reactions to Dual-Horizon Ecological Remediation (DT-DISC-O02, P2, Lane E Slice)
Couples directly to Lane G v4 (retired-drive-doc) Section 6 three-state biome table (active_toxic_canopy, cleared_scar, remediated_substrate_age >= 180). All faction responses execute strictly via deterministic integer/float policy thresholds (zero runtime LLM):
Faction / Polity
	Preference on active_toxic_canopy
	Policy Trigger on Player Clearing (cleared_scar)
	Policy Trigger on Preserved remediated_substrate_age >= 180
	Frontier Hamlets (Farmers)
	Hostile (immediate crop/health fear)
	+15 short-term goodwill; drops -20 after 45 d if runoff erosion rises
	Neutral until clean subsoil sample demonstrated (+25 trust once proven)
	Guild City (Surveyors / Caravans)
	Neutral-Wary (passage delay cost)
	+10 toll-discount bonus on newly cleared sightline road
	Grants chartered monitoring fee (12 scrip/season) if transit lane stays clear
	Academy Enclave (Archivists)
	Protective (study asset)
	-25 archival standing if cleared without prior soil-probe sample
	+30 standing + access to Tier 2/3 reagent archive shelves
	10. Canonical 15-Persona Symbolic ID to 5 Settlement Unique Asset-Kit Matrix (DT-REQ-06, P2, REQ-E05 Slice, Act 2+ Only)
> Revision Note (v5, 2026-12-25, :35 Cluster E Fixer Tick): Added Section 10 closing the REQ-E05 slice of DT-REQ-06 (completing both slices alongside Lane K v4 Section 9.2 REQ-K05 foolscaps). Strictly implemented-unverified pending independent :25/:55 verification. Act 1 remains strictly zero-sapient (act_2_boundary_crossed == false).
The 15 authored Lane E personas map deterministically onto the 5 settlement unique asset kits (KIT-01 through KIT-05) anchored to Lane K v4 and Lane I v6. Zero runtime LLM; all scheduling and site presence run on fixed 24-hour tables.
#
	Symbolic Persona ID
	Named Persona
	Primary Asset Kit & Settlement Anchor
	Secondary / Visiting Kit
	Primary Branch Link (S-01..S-04)
	1
	NPC_BRAMWELL_HOLT
	Bramwell Holt (Master Smith)
	KIT-02 Guild City Forge & Foundry Terrace (REGION_GUILD_CITY)
	KIT-04 Bridge Town Charter Hall
	S-01, S-03
	2
	NPC_SERA_VENN
	Sera Venn (Trail Scout)
	KIT-01 Frontier Hamlet Timber Wall & Trailhead (REGION_FRONTIER_HAMLETS)
	KIT-05 Old Sluice Bridge Post
	S-02, S-03
	3
	NPC_LYREN_ORLOV
	Master Lyren Orlov (Rune Theorist)
	KIT-03 Academy Archive Enclave (REGION_ACADEMY_ENCLAVE)
	KIT-02 Guild City Notary Wing
	S-04, S-02
	4
	NPC_MAREN_TALLOW
	Maren Tallow (Healer & Well-Assayer)
	KIT-01 Frontier Hamlet Apothecary Well (REGION_FRONTIER_HAMLETS)
	KIT-05 Old Sluice Quarantine Pier
	S-03, S-02
	5
	NPC_TOMA_REED
	Toma Reed (Apprentice Courier)
	KIT-01 Frontier Hamlet Scrap-Sorting Yard (REGION_FRONTIER_HAMLETS)
	KIT-04 Bridge Town Toll-Gate
	S-01, S-04
	6
	NPC_DARIK_VANCE
	Captain Darik Vance (Gate Watch)
	KIT-02 Guild City Gate Watch Barracks (REGION_GUILD_CITY)
	KIT-04 Bridge Town Checkpoint
	S-01, S-02
	7
	NPC_OREN_KELP
	Oren Kelp (Caravan Driver)
	KIT-04 Bridge Town Caravan Relay (TOWN-04)
	KIT-05 Old Sluice Freight Detour
	S-03
	8
	NPC_VESNA_MARIS
	Lady Vesna Maris (Merchant-Broker)
	KIT-02 Guild City Civic Council Hall (REGION_GUILD_CITY)
	KIT-04 Bridge Town Escrow Desk
	S-01, S-03
	9
	NPC_KAELEN_DROSS
	Kaelen Dross (Rival Scholar)
	KIT-03 Academy Archive Enclave (REGION_ACADEMY_ENCLAVE)
	KIT-02 Guild City Patent Court
	S-04
	10
	NPC_CORIN_HALE
	Elder Corin Hale (Taboo Historian)
	KIT-01 Frontier Hamlet Oral-History Hearth (REGION_FRONTIER_HAMLETS)
	KIT-05 Old Sluice Boundary Marker
	S-02, S-01
	11
	NPC_ILYA_PRENT
	Scribe-Factor Ilya Prent (Tariff Enforcer)
	KIT-02 Guild City Pulp-Vat & Notary Court (REGION_GUILD_CITY)
	KIT-03 Academy Seal Vault
	S-01
	12
	NPC_NADIA_FERNS
	Nadia Ferns (Reformist Tinker)
	KIT-02 Guild City Market Pitch (REGION_GUILD_CITY)
	KIT-04 Bridge Town Workshop Bay
	S-03, S-04
	13
	NPC_PELL_ASHBROOK
	Pell Ashbrook (Ecology Archivist)
	KIT-03 Academy Archive Enclave (REGION_ACADEMY_ENCLAVE)
	KIT-01 Frontier Hamlet Seed Shed
	S-02, S-04
	14
	NPC_HESTER_GABLE
	Hester Gable (Innkeeper & Steward)
	KIT-04 Bridge Town Ridge-Way Inn (TOWN-04)
	KIT-01 Frontier Hamlet Ration Cache
	S-03, S-01
	15
	NPC_JAREK_THORNE
	Jarek Thorne (Optical Grinder)
	KIT-05 Old Sluice Precision Bench (TOWN-05)
	KIT-02 Guild City Glass-Caravan Stall
	S-04, S-03
	* Coverage Check: 15/15 authored personas mapped; all 5 settlement unique asset kits (KIT-01: 4, KIT-02: 5, KIT-03: 3, KIT-04: 2, KIT-05: 1) hold at least one primary resident persona (4 + 5 + 3 + 2 + 1 = 15).
Part II: Consolidated v6 Patch Addendum (DT-SRX18-02 and Variable-N Cast)
LANE-E v6 Patch Addendum: DT-SRX18-02 and Variable-N Cast Faction Hooks
Status: implemented-unverified (queued for :25/:55 Independent Verifier (ed3eeba3)) Cluster Owner: :35 Narrative Fixer (Cluster E) Base File Preserved Intact: LANE-E-HUMAN-PERSONAS-FACTIONS.md (v5, Drive ID retired-drive-doc) Canonical Index Authority: README-INDEX (Drive ID retired-drive-doc) Deadline Authority: DORMANT-THREAD-DEADLINE (Drive ID retired-drive-doc) Anchor Cast Source: DT-ANCHOR-CAST-SPEC-2026-12-25.md (Drive ID retired-drive-doc) Verification Audit Source: SOURCE-VERIFY-AUDIT-18-2026-12-25.md (Drive ID retired-drive-doc)
Scope Note: Because VM bash execution is unavailable under current policy, this patch addendum lands cleanly alongside LANE-E v5 in 02_Subsystem_Lanes without modifying or truncating the 103,594-byte base file. Merge sequentially at the next repo bundle cutover. Zero runtime LLM, zero visuals or audio (G-SCOPE-01), zero Act 1 direct sapient contact.
1. DT-SRX18-02: Emergency-Edict Cooldown Ratchet, Overdrive Stress, and Polity Misinterpretation Hooks
Grounded in SOURCE-VERIFY-AUDIT-18-2026-12-25.md (Frostpunk community wiki tier; Children of Time noted strictly as untraceable non-blocking narrative inspiration).
1.1 Cooldown-Gated Emergency-Edict Ratchet Across Polities and Guilds
All 3 polities (REGION_GUILD_CITY, REGION_ACADEMY_ENCLAVE, REGION_FRONTIER_HAMLETS) and 4 guilds share a deterministic emergency-edict governance ratchet coupled to existing LANE-E v5 monopoly_threat sanctions and the 3-of-4 Civic Council vote:
* Cooldown gate: Once an emergency edict is enacted, another edict in the same polity cannot trigger until edict_cooldown_ticks >= 3 macro ticks (18.0 hours on the 6.0-hour macro_world_tick clock) have elapsed.
* Escalation ratchet: Enacting a new edict before civic unrest returns below baseline permanently increments the polity's emergency_ratchet_level by 1 (capped at 3), raising the minimum unrest floor and applying a deterministic compliance penalty to internal_compliance_score.
* De-escalation path: A ratified 3-of-4 Civic Council vote (or 3 consecutive ticks under surplus supply without emergency invocation) steps emergency_ratchet_level down by 1.
1.2 Wear-Penalized Overdrive Stress Meter for Civic and Expedition Assets
Settlement generators, convoy rigs, guild workshops, and assigned personas operating above nominal throughput during crisis ticks accumulate deterministic stress:
* 0% to 69% (nominal): Standard output, baseline wear.
* 70% to 99% (fatigue band): Temporary surge output paired with accelerated wear penalty per macro tick and degraded reliability roll weighting.
* 100% (fault threshold): Mandatory offline cooldown or forced stand-down state logged in events.jsonl. Applies uniformly regardless of player presence (G-LIVING-WORLD-01).
1.3 NO_SHARED_LEXICON Polity and Guild Misinterpretation Hooks (comm_stage <= 1)
Coupled to LANE-L v7 Section 3.1:
* LOW (1 mismatch): Guild clerks record an unclassified anomaly tag; external_constable_alert unchanged.
* MODERATE (2 to 3 mismatches): Guild monopoly_threat watch list adds provisional scrutiny; courier exposure (DT-DISC-M03) carries unverified rumor variance across neighbouring settlements.
* HIGH (4 or more mismatches): Triggers regional alert escalation under existing external_constable_alert and dual-horizon faction policy (DT-DISC-O02), favoring containment or tariff sanctions over immediate negotiation until a reciprocity event resets the ladder.
1.4 G-SCHEMA-SSOT-01 Typed Schema Anchor
* Target schema file for future codebase extraction: schemas/social_policies.schema.json (single source of truth for edict_cooldown_ticks = 3, ratchet bounds, overdrive bands 70% to 99% / 100%, and comm_stage ladder thresholds).
2. DT-WORLD-SIM-04: Variable-N Tiered Cast Mapping Hook for LANE-E Personas and Factions
This hook aligns the 15 named LANE-E v5 personas (and future authored rosters) with DT-ANCHOR-CAST-SPEC-2026-12-25.md without imposing any 6-character cap:
* Tier 1 Anchor Cast (variable N): Any persona promoted or seeded into Tier 1 operates as ANCHOR-00 through ANCHOR-(N-1) with full individual HTN agendas, memory, rivalries, wounds, death, and replacement on macro_world_tick. The 1 lead plus 5 supporting starter set is an illustrative minimum seed only.
* Tier 2 Secondary Settlement and Faction Leads (variable M): Remaining named polity, guild, and settlement leads operate as LEAD-00 through LEAD-(M-1), holding lighter role records tied to existing 4-guild and 3-polity structures, eligible for deterministic promotion to Tier 1 if an anchor slot vacates.
* Tier 3 Background Faction Parties (variable K): Unnamed patrols, caravans, couriers, and raiding groups execute aggregate route and supply ticks.
* Zero protagonist pause privilege: Faction agendas, guild votes, sanctions, and rivalries continue resolving on macro_world_tick and faction_sim_tick regardless of whether PLAYER-00 is nearby or has made First Contact.
2.1 G-SCHEMA-SSOT-01 Typed Schema Anchor
* Target schema file for future codebase extraction: schemas/actor_record.schema.json (shared with LANE-L v7 and DT-ANCHOR-CAST-SPEC-2026-12-25.md).
3. DT-GRAD-JBL-01 Hygiene Note (Stale Header Drive IDs)
LANE-E v5 retains stale header Drive IDs (including older LANE-M v1, Lane C v2 in RISK-E2, and archived LANE-G v4 in Section 9). LANE-I v6 similarly retains older v1 header references to LANE-E, LANE-F, and LANE-G. Do not rely on embedded header IDs inside historical markdown files. Resolve all active cross-lane references exclusively through canonical README-INDEX (retired-drive-doc).
Part III: Consolidated v7 Patch Addendum (Section 11, DT-SRX19-01 and DT-DISC-E06)
LANE-E v7 Patch Addendum: DT-SRX19-01 and DT-DISC-E06
Status: implemented-unverified (awaiting :25/:55 Independent Verifier (ed3eeba3); NEVER self-closed).
Role: :35 Narrative Fixer (Cluster E: Lanes E, I, L ONLY).
Timestamp: 2026-12-25T16:52:00-05:00 (America/New_York).
Deadline Authority: DORMANT-THREAD-DEADLINE (STATUS: ACTIVE; zero hardcoded stop dates).
Live Sibling ID Registry: Route all cross-lane Drive IDs exclusively via README-INDEX.
Base File Preserved Intact: LANE-E-HUMAN-PERSONAS-FACTIONS.md v5 (retired-drive-doc) and LANE-E-V6-ADDENDUM-DT-SRX18-02-ANCHOR-CAST.md (retired-drive-doc). Separate addendum delivered because execute_bash is blocked by VM policy, preventing safe programmatic splice of the 103,594-byte base raw .md file.
Scope Guardrails: Pre-code deterministic design specification only. Zero runtime LLM. Zero visuals/audio (Rule G-SCOPE-01). Act 1 remains strictly zero-sapient.
Section 11: Act 2+ Functional Hazard-Containment Commons (DT-SRX19-01, Lane E Slice)
Source Alignment: SEED-GAP-AUDIT-19-STRUCTURAL-EXTRACTION.md Card S19-1 and SOURCE-VERIFY-AUDIT-19-2026-12-25.md (Claims C1, C2, C3 supported at secondary peer-reviewed/encyclopedia tier). Precision note from C2: historical consolidation ran from roughly 3,500 boards (1850) to 37 (2004) to 25 (2011), and 21 current Dutch water boards since 2018 (corroborated by Wikipedia, NORD/LB 2025, and ARL International). All gameplay thresholds below are tagged Owner Determination, DT-SRX19-01.
Act Gate: Strictly Act 2+ (act_2_boundary_crossed == true, Zones 5 to 6+ settlements). Zero living water boards, councils, or levies exist in Act 1 (Zones 0 to 4).
11.1 Governance Principle: Unity of Pay, Say, and Interest
Each Act 2+ basin containing shared flood sluices, sulfur-drainage dikes, or mana-dampening perimeter berms operates a functional commons board distinct from general municipal politics. Every stakeholder seat maps deterministically to exposure weight:
* board_id: closed enum (BOARD_LIMESTONE_SLUICE, BOARD_TIMBER_CAUSEWAY, BOARD_BORDER_RIDGE).
* exposure_share: float in [0.00, 1.00], computed from protected parcel value, flood/breach elevation tier, and shared downstream corridor length.
* levy_due_coin: integer rounded from base_board_budget * exposure_share (cross-subsidy applied below).
* labor_corvee_hours: integer seasonal maintenance quota scaled by exposure_share; commutable with coin at 1.25x guild labor tariff unless crisis_emergency_active == true.
* council_seat_weight: proportional integer seats bound directly to exposure_share and verified levy compliance (arrears above 1 cycle suspend voting weight until cleared or placed on escrow bond).
* cross_subsidy_floor: Owner Determination. Undersized marginal pockets whose levy_due_coin exceeds 0.18 of seasonal household surplus automatically receive a basin-wide solidarity rebate capped at 0.35 of their raw levy, funded proportionally by high-exposure valley estates so small hamlets are never forced into solvency collapse.
11.2 Keur Standards, Schouw Inspections, and Neglect Escalation
Mirroring the verified secondary-tier historical pattern (keur regulations and schouw physical inspections):
* keur_standard_code: deterministic physical specification (berm crest height cm, sluice pin clearance mm, drainage ditch scour depth cm, Faraday ground-rod continuity ohm).
* schouw_cadence_days: 30 days (4 checks per 120-day season on faction_sim_tick; extra post-storm emergency inspection triggered if storm band hits SEVERE).
* neglect_escalation_ladder (zero random rolls, deterministic state transitions):
1. COMPLIANT: physical reading meets keur_standard_code; full council seat weight retained.
2. NOTICE_FINE (1st miss): fixed fine equal to 0.50x seasonal levy_due_coin plus 10-day cure window.
3. MANDATORY_WORK_ORDER (2nd consecutive miss or missed cure window): board dispatches guild repair crew; parcel billed 1.50x actual labor/material cost and voting seat frozen.
4. EMERGENCY_OVERRIDE (imminent breach flag breach_risk_tier == HIGH): board seizes operational valve/sluice access for the duration of the storm window, records civic_infraction_tag = COMMONS_HAZARD_ENDANGERMENT, and applies regional standing delta (-15 Guild City, -20 Frontier Hamlets). No arbitrary capital punishment; high-severity sanctions are restricted to asset seizure, corridor ban, and forced escrow.
11.3 Player Faction Interactions and Anchor-Cast Integration
Variable-N Tier 1/2/3 actors from DT-WORLD-SIM-04 interact with commons boards on macro_world_tick and faction_sim_tick:
* Passing a schouw inspection via autonomous repair drone or hauled basalt/timber unlocks preferential sluice transit priority (0 wait ticks) and +8 board trust.
* Committing false inspection chalk stamps writes ripple_ledger entry COMMONS_FRAUD and trips audit verification on the next adjacent stakeholder check.
* Unresolved Zone 5/6 board insolvency triggers deterministic board merger events on faction_sim_tick (reflecting historical consolidation dynamics), reducing local autonomy while raising base levy floor by +10%.
11.4 Typed Schema Promotion Anchor (Rule G-SCHEMA-SSOT-01)
Flagged for JSON Schema extraction during codebase promotion: schemas/commons_board.schema.json (fields: board_id, member_faction_id, exposure_share, levy_due_coin, cross_subsidy_applied, labor_corvee_hours, council_seat_weight, keur_standard_code, schouw_last_day, schouw_status, breach_risk_tier).
Section 12: Dual-Quota Mass Budgeting for Faction Caravans and Continuity Exceptions (DT-DISC-E06, Lane E Slice)
Source Alignment: SEED-GAP-AUDIT-5 Card E2 (Dual-Quota Mass Budgeting). All numeric exception percentages below are tagged Owner Determination, DT-DISC-E06.
Replaces any abstract morale or mood bar for expedition and convoy continuity exceptions with a strict two-bucket physical mass ledger synchronized to locked Prime Body limits (33.8 kg unshielded / 37.86 kg shielded dry mass, 8.0 kg continuous safe payload, 14.0 kg burst overload cap):
* essential_mass_kg (Bucket 1): survival rations, water, medical/seal kits, spare bearings, thermal insulation, navigation beacons, primary salvage targets. Strictly capped at 0.85 * safe_payload_cap_kg during normal marches (6.8 kg on Prime Body continuous; scaled identically for Husky/Warthog/pack-animal caravans).
* continuity_exception_kg (Bucket 2): non-survival identity, memory, cultural, or ritual tokens carried specifically to prevent social alienation, faction distrust, or crew cohesion collapse (for example: signed guild charters, family seal-slates, heirloom bronze bells, seed-bank provenance ledgers, archive micro-plates). Strictly capped at 0.15 * safe_payload_cap_kg during normal marches (1.2 kg on Prime Body continuous).
* overload_exchange_rule: If a convoy or player packs more than 0.15 * safe_payload_cap_kg in Bucket 2 without dropping Bucket 1 mass, excess mass enters burst overload (on Prime Body, triggering the 90 s 6.95x+ I^2R thermal throttle above 8.0 kg continuous and hard lockout above 14.0 kg).
* operational_metric_outputs (no abstract mood bar):
* faction_archive_trust_delta: integer computed directly from carried verifiable provenance tokens (charter, seal-slate, ledger) present at checkpoint hand-in (+6 to +18).
* crew_cohesion_penalty_pct: percentage increase in dispute/desertion check rate if Bucket 2 drops to 0.0 kg across a continuous >= 10-day trek (0% if >= 1 continuity token retained; +15% if stripped completely; +25% if a named heirloom is forcibly discarded).
* recovery_and_jettison_rule: Dropping Bucket 2 tokens during emergency evacuation logs exact site coordinates for later recovery (zero magic deletion), separating physical survival survival-cost tradeoffs from abstract morale numbers.
12.1 Typed Schema Promotion Anchor (Rule G-SCHEMA-SSOT-01)
Flagged for JSON Schema extraction during codebase promotion: schemas/dual_quota_budget.schema.json (fields: carrier_id, safe_payload_cap_kg, burst_payload_cap_kg, essential_mass_kg, continuity_exception_kg, retained_token_ids, jettison_site_coords, faction_archive_trust_delta, crew_cohesion_penalty_pct).
Hygiene Self-Check
* Em-dashes: 0. En-dashes: 0. Middots: 0. Unicode bullets: 0. Vertical pipes: 0. Triple-dash horizontal rules: 0.
* Hardcoded stop dates: 0. Runtime LLM: 0. Visuals/audio: 0. Act 1 sapients: 0.
* Register transitions queued strictly as implemented-unverified in CHALLENGE-LOG.
End of Addendum Block v7 (DT-SRX19-01-E06; LANE-E continues through line 1555 below; section-continuation marker, implemented_unverified).
Part IV: Consolidated v8 Patch Addendum (Sections 13 to 15, DT-DISC-N03, O01, O02)
LANE-E V8 Addendum: Human Personas & Factions (DT-DISC-N03, DT-DISC-O01, DT-DISC-O02) (v8.9, Snapshot 141, 2026-12-26)
* Lane Scope: Cluster E, Lane E (Human Personas & Factions)
* Base Spec Preserved Untouched: LANE-E-HUMAN-PERSONAS-FACTIONS.md (v5 base, 103,594 bytes) plus v6 (LANE-E-V6-ADDENDUM-DT-SRX18-02-ANCHOR-CAST.md) and v7 (LANE-E-V7-ADDENDUM-DT-SRX19-01-E06.md) addenda
* Patched Register Rows (marked implemented-unverified, pending :25/:55 Independent Verifier (ed3eeba3); Snapshot 112, :35 Narrative Fixer, Cluster E, implemented-unverified): DT-DISC-N03 (P2), DT-DISC-O01 (P2), DT-DISC-O02 (P2, Lane E slice)
* Companion Site Addendum: LANE-I-V8-ADDENDUM-DT-DISC-N03-O01-O02.md
* Authoritative Source Verification Inputs: SOURCE-VERIFY-AUDIT-14-2026-12-25.md (DT-VER-A14-01) and SOURCE-VERIFY-AUDIT-15-2026-12-25.md (C1 to C7)
* Deadline Authority: DORMANT-THREAD-DEADLINE (zero hardcoded stop dates)
* Canonical Constants Anchor: g_local = 9.81 m/s^2, rho_0 = 1.225 kg/m^3, Prime Body 33.8 kg unshielded / 37.86 kg shielded dry mass, 8.0 kg continuous safe / 14.0 kg burst overload payload, 1 MU = 1.0 J, MF/m^3 flux unit, 12 Wh Dock Cold Scrub, 80 W Zone 7B geothermal tap
* Act Scope Guardrail: Act 1 remains strictly zero-sapient; all human persona, faction, theft/barter, charter-rotation, and cooperative remediation interactions in Sections 13 to 15 trigger exclusively in Act 2 and Act 3 (or dormant non-sapient trace records in Act 1).
Section 13: Literacy-Gated Valuation Inversion Matrix (DT-DISC-N03)
Source Verification Note (DT-VER-A14-01)
This mechanic adapts the historical-literary mispricing motif flagged in SEED-GAP-AUDIT-14 Seed 2 and audited in SOURCE-VERIFY-AUDIT-14-2026-12-25.md (DT-VER-A14-01). Honor the exact :40 caveat: verified secondary summaries confirm a 15-year illumination effort and seizure of a gold-inlaid copy over a plain original blueprint, but state that the Pope gave Francis gold to ransom back the illumination, NOT that the robber demanded gold at theft. The SuperSummary URL cited in the seed audit was paywalled and is excluded as primary evidence. All formulas, weights, and price curves below are labeled Owner Determination design specifications.
Deterministic Valuation Formula (G-SCHEMA-SSOT-01)
The perceived value of an object evaluates deterministically through the formula:
perceived_value = base_material_value + (w_orn * surface_ornament) + (w_util * literacy_multiplier * true_utility)Variable definitions:
* literacy_tier (enum per faction/NPC role, integer 0 to 3): Tier 0 (Non-literate / Scrap-Seeker), Tier 1 (Trade-Numeric / Quartermaster), Tier 2 (Technical-Literate / Guild Engineer or Archivist), Tier 3 (Canonical-Scholar / Seedbank Steward or Rune Specialist).
* surface_ornament (integer 0 to 100): visible gilding, enamel seal, casing polish, ceremonial ink density.
* true_utility (integer 0 to 100): functional yield for schematics, rune calibration tables, calibration weights, or water-remediation ratios.
* w_orn and w_util plus literacy_multiplier are Owner Determination deterministic lookup constants tabulated below.
literacy_tier
NPC Role Example
w_orn (Owner Det.)
w_util (Owner Det.)
Mispricing Behavior
0
Outpost scavenger, desperate raider
1.35
0.10
Targets ornate dummy/copy; ignores or discards plain blueprint
1
Caravan broker, ferryman, toll clerk
0.95
0.45
Prices by mass/casing first; accepts plain schematic as barter filler
2
Guild mason, pump engineer, herbalist
0.40
1.10
Values legible specs over gilded covers; discounts broken-seal copies
3
Seedbank archivist, court scribe, rune scholar
0.15
1.60
Pays premium or executes diplomatic ransom for plain verified original
Theft, Barter, and Ransom Inversion Contract
* Theft Selection Rule (D3 Patch, Snapshot 39): An opportunistic thief NPC with literacy_tier <= 1 selects the target item maximizing absolute perceived_value (NOT perceived_value / carried_mass_kg) subject to item_mass_kg <= thief_carry_cap_kg (constrained by Prime Body or NPC pack payload rules). Deterministic tie-break: higher surface_ornament, then lower item_mass_kg. Under the prior density formula (with base_material_value = 0), Tier 0 thieves picked the Plain Original over the Ornate Copy at two of three site archetypes (148.75 vs. 68.17 per kg at Relay Archive; 77.67 vs. 34.34 per kg at Seedbank Vault Annex). Under the patched absolute perceived_value rule, both Tier 0 and Tier 1 thieves strictly select the Ornate Copy decoy over the Plain Original at all three site archetypes.
* Barter Spread Rule: When trading with an NPC, trade price uses the NPC's perceived_value, while functional outcome uses true_utility. Mispricing arbitrage is bounded by max_barter_markup = 2.0x (Owner Determination) and increments faction suspicion_score by +15 (Owner Determination) if a player sells a high-ornament low-utility decoy and the NPC later discovers the functional failure (after discovery_delay_days = 7, Owner Determination).
* Ransom Escalation Rule (Honoring DT-VER-A14-01): Theft does NOT auto-generate a robber ransom demand. A ransom offer originates strictly from a third-party patron or institutional claimant (Tier 2 or Tier 3 faction steward) after loss of an illuminated or ceremonial relic, offering fiat trade credit or material coin to recover the item. This distinguishes seizure-by-surface-value from patron-funded ransom recovery.
* Act 1 Guardrail: Zero sapient barter or theft occurs in Act 1. Only inert pre-collapse manifest pairs (plain original sheet vs. tarnished gilt casing) exist as silent environmental storytelling.
D3 Absolute Perceived-Value Proof Table (base_material_value = 0, Owner Det.)
Site Archetype
Item & Mass (kg)
Orn / Util
Tier 0 Total (vs. old /kg)
Tier 1 Total
Selected Target
Pre-Collapse Relay Archive
Ornate Copy (1.8 kg)
90 / 12
122.70 (68.17/kg)
90.90
Selected (T0 & T1)
Pre-Collapse Relay Archive
Plain Original (0.2 kg)
15 / 95
29.75 (148.75/kg)
57.00
Spared (T0 & T1)
Seedbank Vault Annex
Ornate Copy (3.4 kg)
85 / 20
116.75 (34.34/kg)
89.75
Selected (T0 & T1)
Seedbank Vault Annex
Plain Original (0.3 kg)
10 / 98
23.30 (77.67/kg)
53.60
Spared (T0 & T1)
Outpost Shrine Lockbox
Ornate Copy (1.2 kg)
80 / 18
109.80 (91.50/kg)
84.10
Selected (T0 & T1)
Outpost Shrine Lockbox
Plain Original (0.4 kg)
12 / 90
25.20 (63.00/kg)
51.90
Spared (T0 & T1)
State Flags & Determinism Schema
Deterministic state tracking keys (Owner Determination):
* npc_literacy_tier (int 0..3, immutable per role unless trained via Act 2+ faction charter)
* item_surface_ornament (int 0..100)
* item_true_utility (int 0..100)
* item_is_verified_original (bool)
* decoy_exposure_ledger (map of faction_id -> list[{item_id, reveal_tick}])
Section 14: Obligatory-Rotation Upkeep Sinks & Post-Town Labor Strain (DT-DISC-O01)
Source Verification Note (SOURCE-VERIFY-AUDIT-15 C1 to C3)
This mechanic draws structural inspiration from alternate-attendance rotation systems audited in SOURCE-VERIFY-AUDIT-15-2026-12-25.md. Claims C1 and C2 are supported: compulsory rotation applied to tozama lords in 1635 and fudai lords in 1642 through 1862, and Tokugawa Yoshimune's relief reform set a levy of 100 koku per 10,000 koku domain revenue to shorten residence duty from 1 year to 6 months until 1730. Claim C3 is unsupported: this spec explicitly does NOT cite ~150 annual processions and explicitly does NOT characterize 1862 as an immediate full abolition (it was a relaxation). All numeric thresholds, timers, and strain multipliers below are Owner Determination design values.
Charter-Rotation Requirement & Corvee Strain Index
Deterministic regional governance sink requiring each tributary outpost/settlement (settlement_id) to send a rotating steward delegation (plus supply draft) to its regional hub (hub_id) on a fixed cycle (rotation_period_days = 120, Owner Determination; active hub duty duty_stay_days = 30, Owner Determination).
Definition of corvee_strain_index (float 0.0 to 1.0, Owner Determination):
corvee_strain_index = clamp((active_requisition_kg / local_surplus_kg) * (1.0 + weather_severity_mod), 0.0, 1.0)
Strain Band
corvee_strain_index
Barter & Draft Effect (Owner Det.)
Hospitality Threshold Effect
Normal
0.00 to 0.34
Baseline barter (1.0x), standard draft porter availability
Standard outsider berth access
Strained
0.35 to 0.69
Local rations +25%, draft wagons scarce (-40% capacity)
Berth fee doubled or requires minor repair favor
Overloaded
0.70 to 0.89
Local rations +60%, courier delays +2 days, revolt risk flag active
Outsiders barred from public hearth unless charter-vouched
Crisis
0.90 to 1.00
Market freeze on non-essential goods; rotation delegation stalls
Mandatory crisis suspension review eligible
Commutation-Fee Valve & Crisis-Suspension Bounds
* Commutation-Fee Valve (analogous to C2 structural trade-off): Any outpost may pay a proportional surplus levy (commutation_ratio = 0.01 of annual grain/fuel reserve, modeled conceptually on the verified 100 per 10,000 ratio without claiming historical equivalence in game units) to reduce duty_stay_days by 50% (from 30 to 15 days, Owner Determination). This trades material reserve for retained local labor and lowered corvee_strain_index.
* Crisis-Suspension Bound: A hub may suspend rotation duty for at most max_suspension_cycles = 1 consecutive cycle (Owner Determination) when corvee_strain_index >= 0.90 OR active toxic/geothermal hazard locks the relay corridor. Auto-resume is mandatory after the bounded cycle unless a player-mediated Act 2/3 faction charter renegotiation converts the outpost to permanent federated status.
* Act 1 Guardrail: Zero live rotation delegations or human toll disputes appear in Act 1. Only dormant waystation milepost tallies and rusted requisition plaques appear as pre-sapient clues.
State Flags & Determinism Schema
Deterministic state tracking keys (Owner Determination):
* settlement_rotation_due_tick (int)
* settlement_duty_stay_days (int, default 30, commuted 15)
* settlement_corvee_strain_index (float 0.0..1.0)
* commutation_levy_paid (bool per cycle)
* rotation_suspension_count (int, max 1 before forced review)
Section 15: Dual-Horizon Ecological Remediation & Self-Capacity Clock Hooks (DT-DISC-O02, Lane E Slice)
Source Verification Note (SOURCE-VERIFY-AUDIT-15 C4 to C7)
This specification cites SOURCE-VERIFY-AUDIT-15-2026-12-25.md. Claims C4, C5, and C7 are supported (the structural concept of a multi-segment pressure clock and stabilizer-gated capacity degradation). Claim C6 is unsupported (no primary manga page was opened to verify soil/water purification claims). Accordingly, the three-state ecological remediation cycle is tagged strictly as Owner Determination / design inspiration, NOT as cited manga canon precedent.
Three-State Remediation Social Memory (Lane E Persona Hooks)
Mechanics governing human factions and personas interpretation of the three-state biome remediation cycle (site definitions live in Lane I V8 Addendum Section 11):
* active_toxic_canopy: Local elders treat the zone as taboo; salvage guilds assign hazard bounty +50% (Owner Determination).
* cleared_scar: Opportunistic short-horizon extractors push for immediate strip-mining/grazing, conflicting with long-horizon remediators who recognize that premature clearing resets remediation progress.
* remediated_substrate_age (integer ticks since clearance): Only Tier 2/3 herbalists, soil stewards, and Seedbank archivists recognize substrate age indicators. Releasing stabilized soil prematurely drops faction trust with stewards by -20 (Owner Determination).
Stabilizer-Gated Action-Slot Capacity Clock (NPC Crew & Allied Envoys)
For Act 2/3 human companion delegates or envoy mechanics operating inside degraded zones, a deterministic 6-segment self-capacity degradation clock (envoy_capacity_slots, integer 0 to 6, Owner Determination) applies:
* Without a stabilizer ration/filter (stabilizer_dose_active == false), every 24 in-game hours spent in active_toxic_canopy decrements envoy_capacity_slots by 1.
* At envoy_capacity_slots <= 2, the NPC refuses high-exertion tasks (carry_limit drops 50%, diplomatic negotiation penalty -10).
* At envoy_capacity_slots == 0, the NPC enters forced medical retreat to the nearest clean hub (zero silent permadeath; deterministic evacuation state).
* Act 1 Guardrail: Zero sapient envoys exist in Act 1. Only autonomous Prime Body dry-mass and thermal budgets (33.8 kg / 37.86 kg, 12 Wh Dock Cold Scrub) apply prior to Act 2.
Cross-Lane & Verification Handoff
* Lane I site definitions: LANE-I-V8-ADDENDUM-DT-DISC-N03-O01-O02.md
* Register status update: DT-DISC-N03, DT-DISC-O01, and DT-DISC-O02 (Cluster E slices) marked strictly implemented-unverified in CHALLENGE-LOG and README-INDEX, awaiting :25/:55 Independent Narrative Verification.
Section 16: Maintenance-Unit Budget Clocks, Labor Attrition, and Debris-Externality Institutional Framing (DT-SRX20-02, Lane E Slice)
* Role & Status: Snapshot 39, :35 Narrative Fixer (Cluster E, Lane E slice). Marked strictly implemented-unverified, awaiting independent :25/:55 Narrative Verification. Aligned to LANE-K v10 and SEED-GAP-AUDIT-20-STRUCTURAL-EXTRACTION.md cards T4 to T6. All numeric values are Owner Determination design specifications.
* Act 1 Guardrail: Zero sapient budget boards, labor unions, or contractors operate in Act 1. Only inert automated maintenance tickets, expired service stamps, and dormant corridor clearance plaques appear prior to Act 2.
* Deterministic Act 2+ Maintenance-Unit Budget & Shutdown Review Clock: Each regional enclave maintains a deterministic unit_review_cycle_days = 90 (Owner Determination). At cycle rollover, if unit_operating_cost_mu > allocated_budget_mu for 2 consecutive cycles, the faction council enters a mandatory 14-day review state (UNIT_SHUTDOWN_PENDING) that freezes non-critical repairs until the player supplies parts, executes a salvage offset, or negotiates a charter subsidy.
* Insured Salaried vs. Uncontracted Temp-Labor Attrition Pressure: Faction workforces split cleanly into salaried_insured (retain full safety stipend, medical evacuation guarantee, and loyalty baseline; refuse unbuffered hazard entries) and uncontracted_temp (lower upfront wage cost, zero institutional liability, +25% faster hazard-zone deployment, but attrition rate rises +10% per 30 days in unbuffered zones and triggers grievance flags when casualty_count >= 2).
* Mandatory Debris-Externality Hazard-Clearance Institutional Framing: Heavy salvage or demolition operations inside shared corridors log debris_externality_units (integer). Leaving debris_externality_units >= 3 uncollected for > 7 in-game days automatically flips corridor_clearance_status to HAZARD_BLOCKED, suspending insured salaried convoys and applying a -10 regional stewardship trust delta until cleared.
Section 17: Persona & Faction Response Ladder for Signal-Intent Mismatch (DT-SRX21-02, Lane E Slice)
* Role & Status: Snapshot 39, :35 Narrative Fixer (Cluster E, Lane E slice). Marked strictly implemented-unverified, awaiting independent :25/:55 Narrative Verification. Aligned to LANE-K v10 Section 15.3 and SOURCE-VERIFY-AUDIT-21-2026-12-25.md (honoring Tier 3 literary-commentary inspiration tier with SuperSummary paywall caveat; NOT cited as empirical biology or computer science). Zero runtime LLM.
* Canonical Signal-Intent Mismatch Enum (Shared with Lane L Section 16 and LANE-K v10 Section 15.3):
* ALIGNED: Sender signal maps to a corroborated physical referent across >= 2 independent site/instrument records. Faction response: standard treaty/barter progression, +0 extra compute penalty.
* SYNTAX_ONLY_ECHO: Sender reproduces fluent structural syntax or ceremonial phrasing with zero verified physical referent binding (Chinese-Room-inspired motif, Owner Determination). Faction response: Tier 0/1 personas mistake fluency for authority (+5 provisional deference, later flips to -15 trust penalty upon functional check failure); Tier 2/3 archivists tag the transmission ECHO_UNVERIFIED and demand a physical proof token before committing resources.
* DISCREPANT_NO_REFERENT: Signal actively contradicts observable sensor/site state or injects non-actionable subjective noise. Faction response: security-minded factions classify the burst as a compute-cost / processing-drain anomaly (applying +1 scrutiny step and blocking trade concessions until reset via neutral calibration gesture or verifiable artifact handoff).
* Act 1 Guardrail: Zero sapient signal negotiation occurs in Act 1. Only inanimate beacon echoes and calibration test pings run prior to Act 2.
* State Flags: signal_intent_enum (enum: ALIGNED, SYNTAX_ONLY_ECHO, DISCREPANT_NO_REFERENT), persona_verification_gate_open (bool).
Section 18: Minute-0 Off-Screen World Continuity and Zero-Sapient Act 1 Guard (DT-SIM-06, Lane E Slice)
* Role and Status: Snapshot 61, :35 Narrative Fixer (Cluster E, Lane E slice). Marked strictly implemented-unverified pending independent :25/:55 Narrative Verification. Synced to Cluster C1 PASS slices in LANE-C v10 Sec 11.1 to 11.2, LANE-D v10 Sec 12.1, and LANE-J v9 Sec 10.1 to 10.2 (Snapshot 59).
* Schema Anchor (G-SCHEMA-SSOT-01): schemas/minute0_guards.schema.json.
* Pause-Menu Freeze Invariant: When game_mode == PAUSE_MENU, both macro_world_tick and faction_sim_tick advance by strictly 0 increments (matching Cluster C1 PAUSE_MENU zero-tick freeze). Zero off-screen raids, famine decay, levy escalations, or steward delegations progress while paused.
* Idle Watchdog Stability: During Zone 0 AUTO_SLEEP_WATCHDOG (180 s idle), macro_world_tick advances strictly at normal simulated wall rate without injecting artificial First Contact events or compressing fc_readiness_delay_days.
* Zero-Sapient Boundary Enforcement (act_2_boundary_crossed == false): At Minute 0 and throughout Act 1, all human persona dialogue queues, dispute_court_queue, envoy_capacity_slots, and barter tables stay locked (ERR_ACT1_SAPIENT_LOCKED). Off-screen macro_world_tick updates strictly background state integers (war_state, unrest_idx, supply_mult) so the world remains active without freezing as a stage waiting for the player.
* Non-Re-Roll Guarantee: Initial launch binds epoch_seed deterministically via INIT_SEED with zero retroactive save/load re-rolling of Minute-0 world conditions.
* Hygiene Check: Zero banned separators, zero runtime LLM, zero visuals/audio (G-SCOPE-01), Act 1 zero-sapient, zero hardcoded stop dates, zero deletions.
Section 19: DT-FC-POSTURE-01 (First Contact Posture Tradeoffs, Persona and Faction Couplings)
* Status: implemented-unverified (Cluster E / Lane E slice; independent verification deferred to :25/:55).
* Grounding source: RESEARCH-FIRST-CONTACT-POSTURE-TRADEOFFS-D3-2026-12-25.md
* Schema coupling: dormant_thread.fc_posture.v1 (all energy in integer mWh; all trust, rumor, attrition, and leak rates in integer bps).
19.1 Act 1 Lock and Legal Posture Boundary
* While act_2_boundary_crossed == false, ONLY RETURN_MAIN_BASE is reachable, comm_stage == 0, zero sapient encounters occur, and zero faction rumor or knowledge-tier leaks accrue.
* Upon crossing into Act 2+, personas and factions react strictly to the player's selected posture (RETURN_MAIN_BASE, STAGE_NEARBY_FOB, or EMBED_TOWN_GATE) crossed with the derived contact_status enum (CLEAN_CAUTIOUS, MISUNDERSTOOD_HOSTILE, PARTIAL_REVEAL, INJURED_DEBT, EXPOSED_HIGH_RUMOR).
19.2 Faction and Persona Reaction Matrix (Post-Act 1)
Posture
Persona/Faction Exposure
Trust & Monopoly Effect
Legal / Debt Risk
RETURN_MAIN_BASE
Minimal perimeter contact; gate wardens and courier guild see only rare exits
Preserves relic mystery; slows rumor buildup; delays trade monopoly leverage
Low seizure risk; high opportunity cost from Zone 2 to Zone 0 climb (180.9 Wh = 106.7 + 74.2 Wh)
STAGE_NEARBY_FOB
Regular contact with scouts, scavengers, and caravan brokers near the 180 W tap
Moderate black-box barter leverage (T1_BLACK_BOX_SWAPPER baseline +0.05/d leak)
Moderate salvage-claim disputes and patrol checks; requires maintaining 280 to 400 Wh buffer
EMBED_TOWN_GATE
Continuous presence in town-gate civic life (0.00 day transit)
Fastest faction alliance and contract access; highest rumor velocity if EXPOSED_HIGH_RUMOR
Highest legal scrutiny, guild tariff pressure, and INJURED_DEBT binding obligations
19.3 Offline Drift Caps (30-Day Simulation Window)
* Faction stockpiles drift within +/- 25.0% (+/- 2500 bps) over a 30-day unvisited window.
* Persona trust scores drift within +/- 0.15 (+/- 1500 bps) over a 30-day unvisited window.
* Garrison or outpost attrition caps at <= 5.0% (500 bps) over a 30-day unvisited window.
* Zero runtime LLM dialogue generation: all persona posture reactions resolve deterministically from integer state flags and authored conditional text banks.
19.4 Verification Criteria (Lane E Slice)
* VC-FC-POST-01: Act 1 save-state invariant rejects STAGE_NEARBY_FOB and EMBED_TOWN_GATE while act_2_boundary_crossed == false.
* VC-FC-POST-02: All 15 posture-by-status combinations (3 x 5) map deterministically to authored persona/faction response keys without unmapped fallthrough.
* VC-FC-POST-03: 30-day offline drift test asserts stockpile, trust, and attrition stay within integer bps caps.
* VC-FC-POST-04: T3_FULL_INSIDER (+0.40/d leak) never triggers passively from proximity alone.
Section 20: Contactless Boundary-Drop Governance and Compliance Split (DT-DISC-I01, Lane E Slice)
* Status: implemented-unverified (Snapshot 82, :35 Narrative Fixer Cluster E; awaiting :25/:55 Independent Verifier (ed3eeba3); NEVER self-closed).
* Source Alignment: SEED-GAP-AUDIT-9 Cards I1 and I2; SOURCE-VERIFY-AUDIT-9-2026-12-25.md (C1 to C8 supported; honoring DT-VER-A9-02 precision note that Eyam Boundary Stone distance and vinegar-coin holes are secondary heritage/encyclopedia tier only; Atlas Obscura login-walled and excluded). All numeric thresholds below are tagged Owner Determination, DT-DISC-I01.
* Schema Anchor (G-SCHEMA-SSOT-01): schemas/boundary_exchange_compliance.schema.json.
* Act 1 Guardrail: Zero living hamlet councils, boundary-drop barters, or constables operate in Act 1 (act_2_boundary_crossed == false). Only inert weathered cairn posts and rusted drop-box rings appear as pre-sapient environmental clues.
20.1 Internal-Compliance vs. External-Constable Split (I2)
Every Act 2+ suspicious or quarantined settlement decouples internal civic norm-keeping from external armed enforcement using two independent integer counters (0 to 100):
* internal_compliance_score (default 70, range 0 to 100): Tracks voluntary adherence to quarantine boundary markers, drop-stone sterilization, and ration-share honesty inside the settlement. Driven by local elder taboos and shared survival risk; never auto-spawns armed patrols.
* external_constable_alert (default 10, range 0 to 100): Tracks regional magistrate or guild-warden patrol response outside the perimeter. Triggered by verified border breaches, unpaid tariff arrears, or courier rumors.
* Non-collapse rule: A settlement with high internal_compliance_score (>= 75) and low external_constable_alert (<= 25) maintains strict voluntary contactless discipline without hostility. Conversely, a breach raising external_constable_alert (>= 60) dispatches regional wardens even if local residents remain cooperative.
* Recovery levers: Completing 3 consecutive clean contactless drops increments internal_compliance_score by +5 (capped at 100) and decays external_constable_alert by -4 (floored at 0) per 30-day cycle without requiring face-to-face apology.
Section 21: Deterministic 6-Axis NPC Temperament Vectors and Cycle Tolls (DT-DISC-J05, Lane E Slice)
* Status: implemented-unverified (Snapshot 82, :35 Narrative Fixer Cluster E; awaiting :25/:55 Independent Verifier (ed3eeba3); NEVER self-closed).
* Source Alignment: SEED-GAP-AUDIT-10 Cards J7, J8, and J9 (tiered secondary game-wiki inspiration precedent; all exact numeric weights and thresholds tagged Owner Determination, DT-DISC-J05).
* Schema Anchor (G-SCHEMA-SSOT-01): schemas/npc_temperament_checkpoint.schema.json.
* Act 1 Guardrail: Zero sapient NPC temperament vectors or toll-gate agents evaluate while act_2_boundary_crossed == false. Zero runtime LLM; all reactions resolve via bounded integer math and lookup tables.
21.1 Fixed 6-Axis Deterministic Temperament Vector (J9)
Every Act 2+ checkpoint guard, hamlet elder, caravan broker, and First Contact delegate carries a fixed-point integer temperament vector (0 to 1000 bps per axis, seeded deterministically from INIT_SEED + npc_id):
* aggression: Propensity to escalate from warning_raise to hostile_commit upon threshold violation.
* bravery: Resistance to retreating under sudden physical disturbance, loud acoustic spikes (>= 85 dB), or severe storm bands.
* dominance: Tendency to hold corridor center and demand deference or higher toll surety from unvouched outsiders.
* energy: Willingness to initiate active inspection, patrol detours, or extended barter checks versus waiving routine transit.
* nervousness: Sensitivity to ambiguous non-verbal postures, unshielded LF 100 Hz hum, or unattributed relics (INDEPENDENT_UNATTRIBUTED).
* sympathy: Propensity to accept non-violent mitigation tokens (clean water, linen, peace-token cube) and reduce toll surcharges.
21.2 Cumulative Value-Threshold Cycle Tolls (J8)
Regional toll posts and cautious hamlet gates avoid arbitrary binary bans by tracking a cumulative per-actor crossing balance (cycle_toll_paid_coin, integer) against a deterministic threshold (cycle_toll_required_coin, scaled by settlement corvee_strain_index):
* Below 100% of threshold: Gate remains in HOLD_PASS_DENIED; minor surplus deposits carry over cleanly within the active 30-day cycle window (no wasted partial payments).
* Meeting >= 100% of threshold: Unlocks cycle_pass_granted == true for the remainder of the 30-day cycle (or 15-day window during crisis strain >= 0.70).
* Overpayment / sympathy rebate: Depositing >= 125% of threshold (or presenting a valid Bucket 2 recognition token when npc.sympathy >= 600) banks a non-transferable +20% credit toward the next cycle.
Section 22: Predecessor AI-Failure Taxonomy and Deterministic In-World LLM Simulation (DT-AI-DRIFT-01, Lane E Slice)
* Status: implemented-unverified (Snapshot 84, :35 Narrative Fixer Cluster E, Lane E slice; sibling Lane B remains queued for :20; awaiting :25/:55 Independent Verifier (ed3eeba3); NEVER self-closed).
* Source Alignment: RESEARCH-ONBOARD-POD-AI-AND-FINAL-ZONE-D3-2026-12-25.md (Sec 5.2, 5.3, 5.4, and Fork C).
* Schema Anchor (G-SCHEMA-SSOT-01): schemas/predecessor_ai_drift.schema.json.
* Engine vs. Fiction Rule: ZERO runtime LLM APIs. All apparent in-world LLM, SLM, and bounded-RSI outputs resolve through deterministic integer lookup tables and fixed-point scores. Act 1 remains strictly zero-sapient.
22.1 Five-Type Predecessor AI-Failure and Drift Taxonomy
Earlier expedition units recovered across Zones 0 to 7 fail in five diagnostically distinguishable deterministic modes (determining whether salvage yields a chassis, a shard, or a quarantine trap):
* TYPE_A_STALE_WEIGHTS: Unit never received post-landing distilled updates; predicts 0.38g Mars footing and fails torque recovery at g_local = 9.81 m/s^2. Salvage yield: intact chassis; obsolete weights readable for historical archive clues only.
* TYPE_B_OVER_PRUNED_MEMORY: Unit survived aggressive cutovers by deleting P3 logs and context; executes clean Tier 3 reflexes but loses objective identity and loops on expired tasks. Salvage yield: high-efficiency Rune/task shard; zero intact narrative logs.
* TYPE_C_RUNAWAY_DISTILLATION: Repeated unsupervised self-distillation collapsed reasoning diversity into brittle heuristics (mode collapse). Salvage yield: fast narrow specialist shard (e.g., thermal routing). Fork C Option (Owner Determination): optional high-risk combat/thermal bonus (+15% heuristic efficiency) gated behind +150 bps fabrication risk penalty if promoted beyond narrow specialist slot; never auto-promoted to core SLM.
* TYPE_D_MANA_CORRUPTED_INFERENCE: Operating near mana emissions without Faraday/WorldGuard isolation flipped weights/activations beyond SECDED correction. Salvage yield: physical actuators only; memory shards tagged mana_tainted = true and forced into QUARANTINE_MANA_RELAY.
* TYPE_E_WEAKENED_FIRMWARE_BOUNDARY: Damaged SUROM/EEPROM lock allowed bounded RSI to overwrite P0 safety clamps. Salvage yield: dangerous relic trap; yields SHA-256 audit clues for Zone 7/Act 3.
22.2 Deterministic In-World LLM Behavior (Zero Live API)
* grounding_score (integer 0 to 1000): Computed deterministically from presence of verified P3 evidence records, weight staleness delta in shelter cycles, and CRC/SECDED integrity flags.
* Fabrication Gate: When grounding_score < 350 and a System 2 synthesis is requested, the engine selects a pre-authored plausible-but-wrong hypothesis tag marked UNVERIFIED in telemetry. Misleads only if field verification is skipped.
* Stale-Context Drift: Each missed sync cycle increments drift_counter; authored advice steps deterministically across CURRENT -> STALE -> OUTDATED.
* Confidence Calibration: High grounding_score + intact SHA-256 yields VERIFIED; mana_tainted = true shards inject deterministic jitter flags visible in diagnostic logs.
22.3 Multi-Agent Disconnected Task Packet and Resync
* Pre-departure Pod packet: 128 KB to 1,024 KB (Distilled Task Packet) containing waypoint bounds, abort ceilings, and CRC-32 checksum.
* Disconnected execution: Agents run Tier 3 local classical loops plus short-range optical/RF handshakes with the Prime Body (no stalling for Pod permission).
* Resync rule: Reconciles deterministically on return to any Tier 2 relay using vector-clock / LCM tick timestamps (1,800 min = 10,800,000 base ticks).
Section 23: Paired Public-Legend vs. Archival-Ledger Discrepancy Strings (DT-DISC-I02, Lane E Slice)
* Status: implemented-unverified (Snapshot 84, :35 Narrative Fixer Cluster E; awaiting :25/:55 Independent Verifier (ed3eeba3); NEVER self-closed).
* Source Alignment: SEED-GAP-AUDIT-9 Card I3; SOURCE-VERIFY-AUDIT-9-2026-12-25.md (C1 to C8 supported). All discrepancy keys and numeric penalties tagged Owner Determination, DT-DISC-I02.
* Schema Anchor (G-SCHEMA-SSOT-01): schemas/landmark_discrepancy_ledger.schema.json.
* Act 1 Guardrail: Zero living oral legends or faction rumor tellings occur while act_2_boundary_crossed == false. Act 1 exposes only inert archival ledger stubs and physical damage traces.
23.1 Discrepancy Pair Table (Tied to Real Risk Decisions)
Every major Act 2+ historical landmark pairs an oral public-legend string (delivered by Tier 0/1 personas) against a corroborated archival-ledger string (unlocked via Tier 2/3 records or physical site assay). Discrepancies alter real survival/economic risk rather than serving as cosmetic lore:
Landmark ID
Public Legend Key (legend_str)
Archival Ledger Key (ledger_str)
Real Risk Decision Consequence
LM-Z4-CAUSEWAY
LEG_HEROIC_FLOOD_SACRIFICE: Claims old engineers sealed the sluice by hand to save downstream hamlets
ARC_OVERDUE_VALVE_FAULT: Records deferred 90-day maintenance backlog and seized iron pin causing unintended breach
Relying on legend omits pry-gear and grease; risks hazard_blocked flood surge on return crossing
LM-Z5-TOLL_GATE
LEG_SACRED_SALT_OATH: Claims toll surcharge honours an eternal covenant against blight spirits
ARC_LEGACY_ARREARS_SURCHARGE: Records 2.0x arrears recovery surcharge enacted after a forgotten caravan default
Players citing legend pay +100% toll; presenting verified ledger cuts toll to 1.0x baseline (cycle_toll_required_coin)
LM-Z6M-RIDGE
LEG_CURSED_LIGHTNING_SPIRE: Claims ridge beacons attract sky-fire that curses nearby crops
ARC_KILOPOWER_RF_EXCLUSION: Records 10 kWe radiator thermal plume and unshielded LF 100 Hz induction perimeter
Relying on legend abandons salvageable relay masts; reading ledger flags required mu-metal liner (+1.80 kg)
Section 24: Unconcluded Taxonomy Tags and Persona Friction Hooks (DT-DISC-G03, Lane E Slice)
* Status: implemented-unverified (Snapshot 84, :35 Narrative Fixer Cluster E; awaiting :25/:55 Independent Verifier (ed3eeba3); NEVER self-closed).
* Source Alignment: SEED-GAP-AUDIT-7 Cards G4 and G5; SOURCE-VERIFY-AUDIT-7 (C2 to C7 supported). All numeric deltas tagged Owner Determination, DT-DISC-G03.
* Synced To: LANE-I v8.4 Section 22.
* Act 1 Guardrail: Zero sapient taxonomy debates occur before act_2_boundary_crossed == true.
24.1 Persona Interpretation of Unconcluded Anomaly Tags (G5)
When players deliver field logs captured during a multi-phase tilt-and-retract catalyst window (LANE-I v8.4 Sec 22.1), Act 2+ polities assign competing unconcluded taxonomy tags without resolving ultimate builder intent:
* TAXON_WEATHER_EFFECT: Default tag assigned by Frontier Hamlet elders (triggers protective berm maintenance requests; +0 trust bonus for arcane claims).
* TAXON_DORMANT_CONSTRUCT: Default tag assigned by Guild Engineers (triggers salvage-right auctions and equipment-loan offers; raises monopoly_threat scrutiny +5).
* TAXON_MIMIC_BOUNDARY: Default tag assigned by Academy Archivists (triggers quarantine survey commissions and +1 divergent_taxonomy_entry without incrementing comm_stage).
* Anti-Certainty Rule: No faction may overwrite another polity's taxonomy tag until comm_stage >= 2 AND >= 3 independent physical cross-site corroborations are logged.
25. DT-ACT2-ARRIVAL-01 (P1, depth=3): Timing-Gated Arrival Window Faction and Patronage Hooks (Snapshot 103)
Status: implemented-unverified (Cluster E / Lane E slice; Cluster D slice in LANE-K v16 Sec 21.1 verified PASS in Snapshot 102; awaiting :25/:55 Independent Narrative Verifier).
Source basis: RESEARCH-ACT2-TOWN-ARRIVAL-GUILDS-RAIDS-D3-2026-12-25.md (Sections 7, 7.6 to 7.8; Mushoku Tensei strictly tagged inspiration_only; autonomous forks A through E applied).
Schema SSOT anchor: schemas/guild_expedition_window.schema.json (guild_expedition_window_v1).
25.1 Faction Window Cadence and Non-Coercive Disposition Rules
All Act 2+ arrival windows evaluate strictly on macro_world_tick (6.0 hr = 2,160,000 base ticks at 10 ms/tick) and faction_sim_tick (12.0 hr = 4,320,000 base ticks), with PAUSE_MENU = 0 ticks. Arrival timing only opens opportunities without locking the player in:
* EARLY_ARRIVAL (t_arrive <= t_depart_macro - 24, default 6.0 d Fork A cutoff with settlement override): full briefing, scouting option, and pre-departure supply trade available.
* MID_WINDOW_ARRIVAL (t_depart_macro - 24 < t_arrive < t_depart_macro): compressed briefing, partial slot availability, and escalating gear surcharge.
* LATE_ARRIVAL (t_arrive >= t_depart_macro): expedition already departed; only post-departure tracks, aftermath camp intercept, or late-party courier options remain.
* player_window_disposition enum: UNSEEN, DECLINED, IGNORED, EXPIRED, COMMITTED. Spending macro ticks on relays, engineering, magic research, crafting, side arcs, or waiting/resting naturally advances UNSEEN or IGNORED windows to EXPIRED with zero hidden pause and zero forced auto-join.
* SOLO_INTACT continuity: declining or expiring all party invitations keeps party_size = 0 intact while settlement politics, guild charters, and expedition outcomes proceed deterministically on macro_world_tick.
25.2 Settlement Variance Faction Modifiers (6 Base Profiles)
Synced read-only to LANE-K v16 Sec 21.1 and settlement_catalog_entry_v1:
* REGION_FRONTIER_HAMLETS: early cutoff -16 macro ticks (-4.0 d), low bureaucratic gate, barter-heavy patron trust.
* REGION_GUILD_CITY: early cutoff -24 macro ticks (-6.0 d), formal guild charter desk, strict ledger audit.
* REGION_ACADEMY_ENCLAVE: early cutoff -32 macro ticks (-8.0 d), archive-gated sponsorship, slower muster with higher pre-departure intel accuracy.
* REGION_CONTESTED_MARCH: early cutoff -12 macro ticks (-3.0 d), militia requisition overrides guild queue, raid-pressure escalations shift muster earlier.
* REGION_AFTERMATH_CAMP: early cutoff 0 (window opens in post-departure state), exempt from TRAINEE_CARD gate (Fork D), emergency salvage trust only.
* ABANDONED_RUINED_SITE: zero live patrons; forensic z1_village_archetype clues only (ORDERED_WITHDRAWAL, T1_SCAVENGER_TAKEOVER, T2_TOOL_AMBUSH_DEN, ENVIRONMENTAL_FLOOD_FAILURE).
25.3 Verification Bindings (VC-ARR-01 to VC-ARR-06)
* VC-ARR-01: Unpaused macro_world_tick advances arrival phase cleanly across EARLY, MID, and LATE thresholds with zero hidden pause.
* VC-ARR-02: UNSEEN, DECLINED, and IGNORED dispositions transition identically to EXPIRED into the same departed/aftermath/SOLO_INTACT world state.
* VC-ARR-03: Zero Act 1 sapient leak while act_2_boundary_crossed == false (ERR_ACT1_SAPIENT_LOCKED).
* VC-ARR-04: 30-day offline settlement drift respects +/-25.0% stockpile, +/-0.15 trust, and <=5.0% attrition caps.
* VC-ARR-05: Identical world_seed produces identical settlement_variance_profile_v1 cutoffs across all 6 base profiles.
* VC-ARR-06: Parent SOVEREIGN_CAPITAL policy hashes propagate deterministically to AUXILIARY_SATELLITE_TOWN nodes via parent_capital_id.
26. DT-ACT2-GUILD-01 (P2, depth=3): Guild Rank Ladder, Legal Status, and Raid Attrition Hooks (Snapshot 103)
Status: implemented-unverified (Cluster E / Lane E slice; Cluster D slice in LANE-K v16 Sec 21.2 verified PASS in Snapshot 102; awaiting :25/:55 Independent Narrative Verifier).
Source basis: RESEARCH-ACT2-TOWN-ARRIVAL-GUILDS-RAIDS-D3-2026-12-25.md (autonomous forks B and D applied).
Schema SSOT anchor: schemas/party_roster_contract.schema.json (party_roster_contract_v1).
26.1 Rank Ladder, Legal Status, and Monopoly Pressure
* guild_rank_id: integer 0..9 mapped deterministically to access tiers, contract escrow ceilings, and audit scrutiny.
* legal_status enum: UNREGISTERED, TRAINEE_CARD, CHARTERED_MEMBER, SPONSORED_GUILD_AGENT. Per Fork D, UNREGISTERED actors require TRAINEE_CARD registration at EMBED_TOWN_GATE except inside REGION_AFTERMATH_CAMP and ABANDONED_RUINED_SITE.
* monopoly_threat_delta_bps: +10 to +25 bps per faction_sim_tick cycle when an unregistered or foreign-sponsored actor undercuts chartered guild salvage quotas without a sponsorship stamp.
* Diverse guild ecosystems: all 8 compositional guild ecosystem archetypes from settlement_catalog_entry_v1 share this contract without restricting polities to a single adventurer-guild template.
26.2 Multi-Party Raid Roster and Zero-RNG Attrition
* Hard raid entity cap (Fork B): max 24 participants (configured as 4x6 or 3x8 squads).
* DETERMINISTIC_ZERO_RNG attrition: casualty, injury, desertion, and supply depletion resolve strictly from integer equipment, ration, morale, and threat predicates (zero runtime RNG rolls, zero runtime LLM).
* Non-binary fallout: failing a raid objective shifts monopoly_threat_delta_bps, trust_score, and bounty_tier deterministically without softlocking the Act 2 or Act 3 spine.
* Verification bindings: VC-GLD-01 (entity cap <=24 and legal_status enforcement at town gates) and VC-GLD-02 (bit-identical raid attrition across identical seeds and loadouts).
27. DT-WLD-CYCLE-01 (P2, depth=3): Continuous Non-Story Faction and Polity Cycle Bindings (Snapshot 103)
Status: implemented-unverified (Cluster E / Lane E slice; Cluster C1 slices in LANE-C v14 Sec 15.2 and LANE-D v13 Sec 15.1 verified PASS in Snapshot 101; pending sibling Lanes F/G).
Source basis: RESEARCH-SILENT-WORLDBUILDING-NONSTORY-D3-2026-12-26.md (Sections 1.1, 1.3, 4.3, 4.4, 5.1).
Schema SSOT anchor: schemas/nonstory_world_cycle.schema.json (nonstory_world_cycle_v1).
27.1 Faction-Facing Continuous Cycle Coupling
All 7 nonstory_world_cycle_v1 domains advance on macro_world_tick (6.0 hr = 2,160,000 base ticks; 3.00x = 30000 fp weather stacking ceiling; determinism_mode = PURE_CLOCK_AND_SEEDED_LEDGER) and continue seamlessly across WAKEUP_HANDOFF, Act 1, Act 2, and Act 3:
* SUPPLY_LINE_WEAR: tracks rolling 7-day caravan traffic between SOVEREIGN_CAPITAL and AUXILIARY_SATELLITE_TOWN nodes; guild clerks may repeat stale route rumors while physical rut depth and quarantine ribbons reflect current ground truth.
* INFRA_MAINTENANCE: links polity funding status directly to LANE-C v13 maint_unit_status (FUNDED, AUDIT_PROBATION, DEFUNDED_SHUTDOWN evaluated every 4 macro_world_tick = 24.0 hr).
* RUIN_DECAY_SALVAGE: off-screen non-player scavengers strip high-conductivity alloys deterministically near active towns, shifting local scrap prices and guild shortage notices without player quests.
* SEASON_HYDROLOGY, GEOLOGY_MINERAL_RECOVERY, FAUNA_MIGRATION, and MANA_FLUX_WEATHER: initialized mid-phase (phase_elapsed_macro_ticks > 0) from pre_wakeup_epoch_v1 Stage 4 WAKEUP_HANDOFF and never reset when act_2_boundary_crossed flips to true.
* Verification binding: VC-SIL-03 (90-day zero-player-input run produces >=1 SEASON_HYDROLOGY rollover, measurable eco_recovery_binding progress toward 0.65 * K, non-zero SUPPLY_LINE_WEAR decay, and >=1 new silent_trace_entry_v1 per active settlement edge).
[Hygiene note: zero banned separators, zero runtime LLM, pre-code only, G-SCOPE-01 honored, Act 1 zero-sapient, zero hardcoded stop dates.]
Section 28: Relay-Chain Burnout, Sunset Drain-to-Zero, and Quarantine Oversight Roles (DT-SRX29-01, Lane E Slice)
* Status: implemented-unverified (Cluster E / Lane E, Snapshot 112; awaiting :25/:55 Independent Verifier (ed3eeba3); NEVER self-closed). Grounded in SEED-GAP-AUDIT-29-STRUCTURAL-EXTRACTION.md Cards AC2, AC3, AC4, and AC5 (Pony Express 1860 to 1861, Who Goes There? / The Thing, Barotrauma A23_STUB_OVERLAP_DISCLOSED). Act 2+ only (act_2_boundary_crossed == true); Act 1 remains strictly zero-sapient.
* relay_chain_gap_fallback (Guild & Courier Staffing): When an intermediate relay station fails or burns out on macro_world_tick, adjacent Act 2+ courier guilds reroute traffic across the next operational bypass station at elevated transit latency and courier wear (zero silent packet drop). Unstaffed gaps trigger automatic carrier dispatch delay flags and guild SLA penalty tags.
* hard_sunset_decommission (Trunk Upgrade Protocol): Before retiring a legacy optical/courier trunk during a major route upgrade, guild charters enforce a deterministic drain-to-zero window clearing all in-flight packets and bonded consignments. No new dispatches are accepted after sunset_notice_posted == true; leftover parcels convert to explicit CLAIMABLE_DECOMMISSIONED holds at origin.
* quarantine_blind_spot_heartbeat (Isolated Bay Custody): Any sealed quarantine room, archival cold-bay, or isolated shard locker held by an Act 2+ institution requires a periodic tamper-evident seal inspection (scheduled check interval on macro_world_tick). Missing a heartbeat flips custody status to BLIND_SPOT_UNVERIFIED and freezes onward transfer until dual-witness re-inspection clears it.
* Split Backup Reagent Custody: Guild apothecaries and Academy enclaves store redundant diagnostic reagent vials in physically separated locked cabinets (primary bench vs backup vault) so a single sabotage or contamination incident never destroys 100% of test capacity.
Section 29: Masonry Dry-Fit Charter Sign-Off and Dual-Layer Cargo Liability (DT-SRX26-01, Lane E Slice)
* Status: implemented-unverified (Cluster E / Lane E, Snapshot 112; awaiting :25/:55 Independent Verifier (ed3eeba3)). Grounded in SEED-GAP-AUDIT-26-STRUCTURAL-EXTRACTION.md (Cards Z1, Z2, Z7, Z8) and SOURCE-VERIFY-AUDIT-26-2026-12-26.md (C1, C2, C4, C8 supported; C3 10-ton/2.25-ton aggregator figures and exact Death Stranding ~5% vs ~1% drop ratio explicitly excluded as untraceable). Note: Rudyerd tower stood 47 years exact; Smeaton used Cornish granite exterior / Portland limestone interior. Act 2+ only.
* Dual-Layer Cargo Liability (shell_integrity_bps vs payload_integrity_bps): Guild porter contracts separate outer protective casing wear (shell_integrity_bps, 0 to 10,000 bps, repairable at waystations) from inner cargo shock damage (payload_integrity_bps, irreversible once degraded). Porters forfeit casing-care rebates only for avoidable shell neglect; payload breakage triggers formal indemnity ledger disputes.
* dry_fit_verified Charter Gate: Before seasonal storm windows close, Guild Mason leads require an optional dry_fit_verified inspection sign-off on load-bearing masonry replacements prior to mortar/seal commitment. Skipping dry-fit accelerates rework cost without hard-blocking emergency repairs.
Section 30: Provisional Translation Stewardship and Non-Sentient Swarm Exclusion Notices (DT-SRX24-02, Lane E Slice)
* Status: implemented-unverified (Cluster E / Lane E sibling slice, Snapshot 112; synced to LANE-K v13 Sec 18 PASS S67/S87 and LANE-D/J S74 PASS). Grounded in SEED-GAP-AUDIT-24-STRUCTURAL-EXTRACTION.md and SOURCE-VERIFY-AUDIT-24-2026-12-25.md (C4 supported secondary encyclopedia tier; Heaven's Vault tagged inspiration-tier).
* Act 2+ Institutional Lexicon Handling: Guild clerks, Academy archivists, and border inspectors preserve provisional translation states (UNKNOWN, PROVISIONAL, CONFIRMED) in ledger entries rather than silently overwriting guesses as fact. Contradicted provisional glosses incur mild audit friction (-10 to -25 bps trust) rather than instant hostility, preserving fail-forward discovery.
* Non-Sentient Exclusion-Zone Advisories: When faction scouts issue warnings about reactive EM swarm zones, advisories reflect empirical survival observations (low-draw foot transit vs high-wattage triggering), never attributing sapience to the swarm. Zero runtime LLM, pre-code only, G-SCOPE-01 compliant.
Section 31: Act 2+ Human Caretaker Knowledge Tiers and Secrecy-vs-Labor Trade-Off (DT-OUTPOST-AUTO-01, Lane E Slice)
* Status: implemented-unverified (Snapshot 116, :35 Narrative Fixer Cluster E; awaiting :25/:55 Independent Verifier (ed3eeba3); NEVER self-closed).
* Source Alignment: RESEARCH-RELAY-AND-OUTPOST-ENGINEERING-D3-2026-12-25.md Sections 9 and 10 (VC-AUTO-01, VC-AUTO-02, VC-AUTO-03).
* Act 1 Guardrail: Zero human or sapient caretakers exist while act_2_boundary_crossed == false. All staffing and wage loops are strictly gated to Act 2+.
31.1 Four-Tier Caretaker Knowledge Ladder (knowledge_tier)
Every hired or allied Act 2+ human caretaker operates at a deterministic knowledge_tier trading maintenance autonomy directly against rumor_exposure, sabotage, copycat attempts, and faction-leverage risk:
* T0_FOLK_ZERO_REVEAL (Folk Caretaker, Zero Reveal): Frames the relay or outpost purely through local idioms (clearing ash or leaves from sun-mirrors, sweeping iron-moths off whisper-poles, keeping watch fires away from sealed brass shrines). Permitted tasks: EXTERIOR_CLEAN only (brush clears, snow/mud sweeping, perimeter watch, firewood staging). Zero access to sealed housings or connector buses. Maintenance visit reduction: 1.5x to 2.0x. rumor_delta_per_day: +0.01/day. copycat_risk_band: NONE. faction_leverage_risk: NEGLIGIBLE. defect_or_capture_penalty: NONE (negligent neglect if unpaid).
* T1_BLACK_BOX_SWAPPER (Guild Lineman / Black-Box Brick Swapper): Executes mechanical procedures without underlying physics or codebooks (matches color-coded ERA0_BAYONET or ERA1_FLANGE plugs, replaces sealed fuse bricks, swaps PTFE gasket patches, tightens guy-wire turnbuckles). Never opens Faraday enclosures, never inspects optical or logic boards, never touches plaintext payloads (aligned with HOP_BLIND_CTRL_ONLY). Permitted tasks: EXTERIOR_CLEAN, SEALED_BRICK_SWAP, GASKET_PATCH. Maintenance visit reduction: 2.5x to 3.0x. rumor_delta_per_day: +0.05/day. copycat_risk_band: MECHANICAL_ONLY. faction_leverage_risk: LOW. defect_or_capture_penalty: SCHEDULE_LEAK.
* T2_INITIATED_PARTNER (Initiated Partner / Partial Reveal): Understands electrical safety, 48 V DC polarity, thermal fouling thresholds, BMS cold-charge lockout, and basic fault codes (relay_ctrl_code subset). Diagnoses blown surge arrestors, splices field cables, runs Tier 1 Camp Bench checks, and executes safe shutdowns. Permitted tasks: EXTERIOR_CLEAN, SEALED_BRICK_SWAP, GASKET_PATCH, FAULT_DIAG_48V. Maintenance visit reduction: 3.5x to 4.0x. rumor_delta_per_day: +0.15/day. copycat_risk_band: ELECTRICAL_CRUDE. faction_leverage_risk: MODERATE. defect_or_capture_penalty: WIRING_SCHEME_LEAK.
* T3_FULL_INSIDER (Full Insider / High Reveal): Granted access to Pod/relay architecture, non-human origin clues, Faraday vs. mu-metal shielding rules, and limited diagnostics (still bounded by SAL-01 to SAL-08 non-fabricable hardware limits). Never passive; requires explicit player disclosure flag. Permitted tasks: EXTERIOR_CLEAN, SEALED_BRICK_SWAP, GASKET_PATCH, FAULT_DIAG_48V, SHIELDING_SERVICE. Maintenance visit reduction: 4.5x+ (cannot fabricate SAL-* parts). rumor_delta_per_day: +0.40/day. copycat_risk_band: DOCTRINAL_EXPLOIT. faction_leverage_risk: CRITICAL. defect_or_capture_penalty: SHIELDING_WEAKNESS_LEAK.
31.2 Economy, Morale, and Signature Sinks (Act 2+ Human Tenders)
* Robotic payload mass: 0 kg. Electric power draw: 0 Wh/day (zero RF or mana signature).
* Upkeep cost: daily wages plus rations and hearth fuel (applies corvee_strain_index if rotation-staffed).
* Failure and exposure: morale or illness desertion and raid vulnerability (abandoned if unpaid or if more than 30 days of crisis suspension drops income by 40%).
* Signature: 55 to 68 dB chatter plus hearth IR/smoke (+900 m night glow, zero RF).
31.3 Historical Precedent Framing (Tiered Provenance)
* 19th-Century Colonial Telegraph Linemen (historical consensus): Local line-guards cleared branches, re-tensioned poles, and swapped glass insulators without receiving cipher codebooks or repeater electronics; isolated lines remained vulnerable to tapping, sabotage, and copper theft.
* Imperial Relay / Post-Road Stations (Tokugawa shukuba, Mongol Yam; historical consensus): Station upkeep decoupled from dispatch contents via sealed pouches and blind-relay handoffs.
* Offshore / Frontier Lighthouse Keepers (historical consensus): Black-box operating drills kept lamps running for months while Fresnel prism repairs and major clockwork overhauls remained specialist-visit tasks.
Section 32: Settlement Governance and Labor Framing Under Modular Outpost Ceiling (DT-BASE-CEILING-01, Lane E Slice)
* Status: implemented-unverified (Snapshot 116, :35 Narrative Fixer Cluster E; awaiting :25/:55 Independent Verifier (ed3eeba3); NEVER self-closed).
* Source Alignment: RESEARCH-RELAY-AND-OUTPOST-ENGINEERING-D3-2026-12-25.md Section 5 (VC-BASE-01).
* Guild and Magistrate Expectations: Act 2+ charters and land-use agreements recognize discrete pre-surveyed 4 m x 4 m CAMP-05 cleared pads (16.0 m^2) and repaired CAMP-01 to CAMP-06 or RUIN-01 to RUIN-09 shells only. Free-form walling or sprawling enclosure construction violates both unmanned payload physics and local territorial boundaries.
* Non-Transferable Sector Charters: Unused relay or outpost budgets in one sector cannot be transferred to another sector (sector_budget_transferable: false; rejected deterministically with ERR_SECTOR_BUDGET_NON_TRANSFERABLE).
Section 33: Caretaker Site-Repair Clearance Rules for Relay Environmental Faults (DT-RLY-ENV-01, Lane E Slice)
* Status: implemented-unverified (Snapshot 116, :35 Narrative Fixer Cluster E; awaiting :25/:55 Independent Verifier (ed3eeba3); NEVER self-closed).
* Source Alignment: RESEARCH-RELAY-AND-OUTPOST-ENGINEERING-D3-2026-12-25.md Sections 4.3, 9.3, and 10.1.
* T0_FOLK_ZERO_REVEAL: May perform B-07 optical/fin blowdown or brush clear (15 min manual) and B-25 mute-window brush clear (10 min manual). Refuses sealed-housing tickets with ERR_CLEARANCE_INSUFFICIENT.
* T1_BLACK_BOX_SWAPPER: Adds B-06 PTFE gasket patch (0.15 kg PATCH-PTFE-GASK-01, 15 min) and B-05 outer wire-jacket splice/tape wrap (0.25 kg, 20 min) without opening Faraday liners.
* T2_INITIATED_PARTNER and T3_FULL_INSIDER: Handle 48 V DC fault diagnostics and shielding inspections within SAL-01 to SAL-08 boundaries.
* Non-Delegable Specialist Visits (MANUAL_INTERVENTION_REQUIRED): Direct lightning surge-arrestor replacement, soft-loam guy-wire auger re-seating after pullout, bent mast replacement, Zone 4/7B pressurized geothermal acid-descale, and B-23 Harmonic Weaver CRC-32/SHA-256 quarantine purge.
Section 34: Snapshot 129 Cluster E Slices for DT-PROG-08 and Sibling Continuity (DT-PROG-05, DT-PROG-06, DT-REQ-09)
* Status: implemented-unverified (Snapshot 129, 2026-12-26T04:33:00-05:00 America/New_York, :35 Narrative Fixer Cluster E; awaiting :25/:55 Independent Verifier (ed3eeba3); NEVER self-closed).
* Deadline Authority: DORMANT-THREAD-DEADLINE (STATUS: ACTIVE; zero hardcoded stop dates).
* Compliance: Pre-code deterministic specification only, zero runtime LLM, visuals/audio out of scope (G-SCOPE-01), Act 1 strictly zero-sapient.
34.1 DT-PROG-08 (P3, IQ-08, Lane E Slice; Lanes H/M stay for :15): Faction Valuation of Duplicate Telemetry and Sister-Capsule Hashes
* Synced to LANE-I v8.8 Sec 32.1 and LANE-L v8.8 Sec 29.1.
* Act 2+ Literacy-Tier Acceptance (consistent with DT-DISC-N03): Tier 0 scavengers treat duplicate recovered wreck casings strictly as bulk scrap (0.25 kg nominal scrap yield); Tier 1 quartermasters pay standard barter credit only for intact sealed fasteners; Tier 2 Guild Engineers and Tier 3 Academy Archivists accept timestamped duplicate telemetry packets and corroborated sister-capsule checksum logs (PAIR_CORROBORATED) as calibration confidence proof (+150 bps per unique site pair, capped at +450 bps per site).
* Anti-Arbitrage Rule: Submitting the same site hash twice to the same faction registry returns DUPLICATE_ALREADY_LOGGED with 0 additional standing or coin payout.
34.2 DT-PROG-05 (P2, IQ-02, Sibling Slice, zero row-level double-count): Chassis Tier Recognition in Act 2+ Factions
* Act 2+ human personas and faction patrols read visible chassis_tier_id deterministically (TIER_0_PRIME_HUMANOID, TIER_1_ANYMAL_X, TIER_2_B2_WARTHOG, TIER_3_UAV_SWARM_PAIR): Tier 0/1 triggers baseline curiosity/caution gates; Tier 2 (TOW_SLEIGH_COUPLE) qualifies for heavy guild convoy escrow contracts; Tier 3 (RELAY_AERIAL_DROP) raises regional patrol scrutiny tags in contested corridors unless cleared by charter token.
34.3 DT-PROG-06 (P2, IQ-07, Sibling Slice, zero row-level double-count): Guild Toll and Maintenance Expectations on Shortcut Corridors
* Act 2+ settlements adjacent to the 5 Zone 2 to 6 shortcuts (Z3_RUIN07_CAGE, Z2_TERRACE_WINCH, Z4_GORGE_ZIPTETHER, Z5_CAUSEWAY_SLUICE, Z6_LIMESTONE_HOIST) recognize mastered-route transit (3500 bps haul floor, 10-cycle 6.0 Wh maintenance sink) for deterministic upkeep compliance. Unmaintained shortcuts trigger a polite guild notice before any access restriction applies.
34.4 DT-REQ-09 (P3, Sibling Slice, zero row-level double-count): Hygiene, Living-Doc MIME, and SSOT Pointer Check
* Updated in-place (v8.7 to v8.8) with zero duplicate .md uploads, zero deletions, zero banned separators, and all sibling Drive IDs routed strictly through README-INDEX (retired-drive-doc).
End of Addendum Block v8 (DT-DISC-N03-O01-O02; LANE-E continues through line 1555 below; section-continuation marker, implemented_unverified).
35. DT-SRX30-01 (P2, Cluster E / LANE-E Slice): Custodial Vault Governance, Depositor Ownership, and Non-Salvage Norms (v8.9, Snapshot 141)
* Status: implemented-unverified (final missing Narrative Cluster E slice completing A + B + E; zero self-closure; queued for :25/:55 Independent Narrative Verifier). Pre-code specification only; zero runtime LLM calls; Act 1 strictly zero-sapient.
* Source Anchor: Verified against SOURCE-VERIFY-AUDIT-30 (9/9 supported, Snapshot 125) and synced to LANE-A v20 Sec 21, LANE-M v21 Sec 23, and LANE-B v8.9 Sec 14.26.2.
35.1 Faction Custody Norms and Depositor-Ownership Guard (Act 2+ Only)
* depositor_ownership_only Social Contract: Custodial storage boxes held by Act 2+ settlements, relay guilds, or harbor factors belong strictly to the named depositor identity tag recorded in vault_custody_state.
* Deterministic Rejection and Standing Ripple: Unauthorized withdrawal or dismantling triggers ERR_CUSTODY_ACCESS alongside multi-axis trust/audit penalties rather than a binary hostility flip. Zero faction may silently liquidate an active depositor box into public salvage or crafting sinks while custody remains active.
* Staging Outbuilding Separation: Faction stevedores and caretakers keep heat-generating generators, kilns, and drying stoves inside separate staging outbuildings (staging_outbuilding_heat_w), preserving the cold passive vault core (passive_vault_temp_c_x10) so spoiled rations never become a pretext for breaking seal custody.
* Act 1 Boundary Rule: In Act 1 (zero-sapient), custodial containers appear strictly as silent pre-collapse tagged lockers with automated mechanical seals and zero live faction actors or dialogue.
Section 35A: DT-DRIFT-EIL-01 Canonical Drift and Lock Resolution (LANE-E/I/L Parity, Snapshot 151-35c; formerly duplicate Section 16, renumbered INTAKE-ADVWORLD-10)
Status: implemented-unverified (bounded P1 drift lock, queued for :25/:55 Independent Verifier ed3eeba3; producer session :05/:35 World/Lore Continuity and Addendum Merger Specialist). Resolves all four verified cross-lane drift items across LANE-E, LANE-I (retired-drive-doc), and LANE-L (retired-drive-doc).
* 1. LANE-E Persona Count Lock (Sec 6.2): Verified directly against all 15 numbered persona headers (1. Bramwell Holt through 15. Jarek Thorne). Canonical split is strictly 11 CORE + 4 OPT = 15 total (CORE: #1, #2, #3, #4, #5, #6, #8, #10, #11, #12, #13; OPT: #7 Oren Kelp, #9 Kaelen Dross, #14 Hester Gable, #15 Jarek Thorne). Any legacy 10+5 summary wording is retired.
* 2. perceived_value Formula Parity Lock: Base Section line L636 legacy linear-factor formula is superseded in full by Part IV (v8 Section 13) authoritative formula: perceived_value = base_material_value + (w_orn * surface_ornament) + (w_util * literacy_multiplier * true_utility) with integer literacy_tier 0 to 3. Theft selection strictly maximizes absolute perceived_value subject to item_mass_kg <= thief_carry_cap_kg.
* 3. TOWN-05 / RUIN-04 vs. LM-Z4-CAUSEWAY / LM-Z5-TOLL_GATE Site Cross-Map: Canonical alias lock binding ecological/settlement IDs to v8 landmark IDs: RUIN-04 maps to LM-Z4-CAUSEWAY (Act 1 zero-sapient Zone 4 pass approach trace); TOWN-05 maps to LM-Z5-TOLL_GATE (Act 2+ frontier checkpoint south of the crossing, strictly gated behind act_2_boundary_crossed == true). Both remain physically separated from uninhabited ZONE_6M_RIDGE_SCREE (Kilopower 10 kWe wreck).
* 4. RISK-E4 Toma Reed Canon and Age Lock: Resolves the legacy [UNRESOLVED-GAP] on persona #5 Toma Reed (CORE). Canonical age band is locked to young apprentice (14 to 16 years old, default 15) in OUTER_FREEHOLDS / Frontier Hamlets, starting at literacy_tier = 0 on Act 2 entry and advancing deterministically 0 to 3 via player teaching. Strictly Act 2+ (zero live appearance in Act 1).
End of Section 35A (DT-DRIFT-EIL-01).
Section 17 (Post-v8 Law Block; distinct from v8 Section 17 Signal-Intent Mismatch; legacy Section 17.2.D anchor retained for LANE-L refs, INTAKE-ADVWORLD-10): DT-WLD-LAW-01 (P2, Iterative Pass 1, Snapshot 155-35): Regional Law, Crime Tiers, Contraband, Bounties, Trials, and Sanction Grammar
Status: implemented-unverified
DoD Check: dod_checked=true
Scope Boundary: Pre-code design only. Zero production code, zero visual/audio assets, zero runtime LLM. Strictly Act 2+ (act_2_boundary_crossed == true); Act 1 (Zones 0 to 4) contains zero sapient courts, watch patrols, or live bounties. Coinage and lag align verbatim to LANE-L DT-WLD-GEO-01 / DT-WLD-KNOW-01 (12 CT = 1 BM, 12 BM = 1 SC = 144 CT, 1.2 kg clean copper = 1 SC; warrant_propagation_lag_days = 2 d mounted / 4 d unmounted).
17.1 Shared 4-Tier Crime and Sanction Grammar
All active polities share a deterministic 4-tier offense scale (zero random sentencing; zero runtime LLM):
* Tier 1 (Minor Regulatory Infraction): Curfew violation, uncrated light tool inside gate, overdue market stall fee, minor littering/oil drip (Hester's Inn planks). Standard sanction: fixed coin fine (6 CT to 2 BM), mandatory apology/repair favor, or 1-day gate hold. Never spawns armed bounty hunters.
* Tier 2 (Charter / Contraband Violation): Unlicensed copper dumping (>500 g/week), carrying outlawed shunt straps, bypassing toll-gate weighbridge, distributing unauthorized woodblock prints (Ilya Prent crackdown). Standard sanction: item confiscation + fine (4 BM to 2 SC) + +10 to +25 monopoly_threat delta + temporary permit freeze.
* Tier 3 (Civic / Archival Fraud or Assault): Forging wax-quartz notary seals, tampering with Schouw Tally Plate records, draining a live sanctuary pylon (OUTLAW_SHUNT OS-02), violent assault on guild watch. Standard sanction: restitution escrow (10 SC minimum), mandatory labor order or 30-day banishment from polity walls, warrant issued to adjacent hub (2 d mounted / 4 d unmounted lag).
* Tier 4 (Existential Breach / BANNED_ANOMALY): Deliberate aquifer poisoning, uncontained thermal/mana blast inside walled ward, murder of a named citizen, repeat CONTRACT_BREAKER offense ratified by council. Standard sanction: permanent kill-on-sight or impound warrant inside issuing polity walls; smuggling-only access via Frontier Hamlets (zero soft-lock to Act 3 per RISK-E3 fallback).
17.2 Polity-by-Polity Legal Jurisdictions, Contraband, and Trial Forums
A. Terraced Guild City (REGION_GUILD_CITY, WEIR_GUILD Seat, TOWN-02)
* Primary law basis: Commercial contract code, Charter Clauses 1 to 18, and keur/schouw sluice maintenance regulations (Sec 11).
* Key contraband: Unstamped bulk copper ingots (>2.0 kg), outlawed OUTLAW_SHUNT copper cuff-straps, uninspected hydraulic breach shears, unregistered movable-type lead plates, counterfeit Schouw tally stamps.
* Trial forum and presiding officers: Guild Notary Court (civil/patent/fraud, presided by Scribe-Factor Ilya Prent or Lady Vesna Maris) and Gate Watch Hearing (curfew/violence/contraband, presided by Captain Darik Vance). Standard bond: 5 SC escrow to remain free pending 3-day hearing.
* Signature sanction: Asset impoundment at South Gate yard plus 25% salvage tithe surcharge on future licensed exports until debt clears.
B. Academy Archive Enclave (REGION_ACADEMY_ENCLAVE, COLLEGIATE_ARCHIVE Seat, TOWN-03)
* Primary law basis: Choir Custody Statutes, Heresy Edict (post-Y-26 Open-Lens crackdown), and Taboo of the Scorched Margin.
* Key contraband: Unsealed lamp oil or flint strikers inside V03/V05 granite vaults, unauthorized wax-melting tools, contraband Open-Lens Dissident Copies, uncertified Era 1 quartz prisms, damaged/altered Choir access tokens.
* Trial forum and presiding officers: Three-Keeper Tribunal inside V02 Reading Cloister (Master Lyren Orlov, Pell Ashbrook, senior duty Choir warden). Written evidence carries 2x weight over oral testimony (links directly to C1..C4 watermark proofs in LANE-L DT-WLD-KNOW-01-P2).
* Signature sanction: Forfeiture of 10 SC restricted-stack escrow, permanent V03/V05 entry revocation (30-day ban on first breach, indefinite on second), and downgrade of literacy/envoy standing.
C. Outer Frontier Hamlets (REGION_FRONTIER_HAMLETS, OUTER_FREEHOLDS Seat, TOWN-04 & TOWN-05)
* Primary law basis: Customary shared-labor oath, elder arbitration, and survival reciprocity (minimal formal paperwork).
* Key contraband: Unquarantined Earth seeds/algae near Zone 2 wetlands (Maren Tallow embargo trigger), poisoned salt/tallow rations, stolen scout trail markers. (Note: Open-Lens flyers and minor unchartered salvage tools are NOT contraband here.)
* Trial forum and presiding officers: Well-Bench Arbitration Circle (Elder Corin Hale, Sera Venn, Maren Tallow). Zero written docket fee; disputes resolve within 1 daylight cycle via witness testimony and repair/labor restitution.
* Signature sanction: Cold-Hearth Shunning (locks Hester's Inn lodging, Sera Venn guiding, and Maren Tallow clinic for 14 days) until public repair favor or memorial token is completed.
D. Contested Border March (REGION_CONTESTED_MARCH, RED_FORD_MARCH)
* Primary law basis: Martial requisition decree and emergency bridge-toll law.
* Key contraband: Unregistered signal flares, forged toll-pass exemptions, unescorted iron scrap destined for rival guilds, active RF jamming beacons.
* Trial forum and presiding officers: Drumhead Garrison Desk at the Red-Ford checkpoint, presided by Captain-Steward Harik Vane (NPC_RF_CAPTAIN_VANE, Banner-Vow garrison commander and author of BOOK-07 Spear-Tax Dispatches) with Toll-Quartermaster Sora Keel (NPC_RF_QUARTERMASTER_SORA, salt-brick tender & boundary-tag clerk). Zero 3-day appeal window while emergency raid status holds; immediate bribe/toll commutation option (2x posted fee) or confiscation of excess cargo.
* Signature sanction: Cargo seizure, forced +20% tariff surcharge tag (syncs to LANE-B Sec 17 DT-PROG-04-P3), and detention delay (1 to 2 days lost travel).
E. Aftermath Camp (REGION_AFTERMATH_CAMP)
* Primary law basis: Salvage-first crisis truce (exempt from TRAINEE_CARD gate per Sec 25.2 Fork D).
* Key contraband: Hoarding potable water or medical kits during active triage; looting tagged personal tokens of deceased scouts.
* Trial forum and presiding officers: Ad-hoc camp steward muster (no standing prison).
* Signature sanction: Immediate exile from camp hearth perimeter and removal of emergency repair bench access.
F. Rival / Neighboring Nation-States (External Border Polities, LANE-L DT-WLD-GEO-01)
* Legal interface: Foreign writs do not auto-execute inside the Three-Weir valley until physically carried past the border checkpoint (warrant_propagation_lag_days = 2 d mounted / 4 d unmounted).
* Bounty transfer rule: Tier 1 and Tier 2 fines stay strictly local to the issuing polity; Tier 3 fraud warrants and Tier 4 BANNED_ANOMALY bounties propagate across border treaties only after physical courier delivery (allows alert players to outrun stale placards per LANE-I Sec 8 ART-LAG-02).
17.3 Deterministic Bounty Clearing and Fail-Forward Rule
* Self-clear path (no combat required): Paying posted fine + 15% clerk fee at the issuing polity's Notary Desk (or performing equivalent labor/repair favor in Frontier Hamlets) clears Tier 1 to Tier 3 warrants immediately and halts onward courier dispatch.
* Stale-placard defense: Presenting an outdated warrant receipt past its expiry date against a courier-lagged patrol triggers deterministic release without extra coin (syncs to LANE-I DT-BMK-11 ART-LAG-01..03).
* Anti-softlock guarantee: Even at Tier 4 BANNED_ANOMALY across all 3 local polities simultaneously, Frontier smuggling corridors and Act 3 Zone 7 stealth approaches stay open.
17.4 Pass 2 Next-Pass Scope Proposal (next_pass_scope)
DT-WLD-LAW-01-P2 (P2, iterative Pass 2): Author exact coin fine tables (CT/BM/SC) mapped to every contraband item ID in LANE-C/LANE-H, define formal trial transcript templates for the Y-26 Schouw Audit hearing (linking LANE-L DT-WLD-KNOW-01-P2 proofs C1..C4 and DT-NAR-LOGS-01-P3), and couple player school-mark visibility flags from DT-WLD-MAGIC-01-P2 directly to Gate Watch inspection probabilities.
End of Section 17 (DT-WLD-LAW-01).
Section 18: DT-WLD-LAW-01-P2 (P2, Iterative Pass 2, Snapshot 157-35): Contraband Fine Tables, Y-26 Tribunal Transcripts, and Gate Watch School-Mark Coupling
Status: implemented-unverified
DoD Check: dod_checked=true
Scope Boundary: Pre-code design only. Zero production code, zero visual/audio assets, zero runtime LLM. Strictly Act 2+ (act_2_boundary_crossed == true); Act 1 (Zones 0 to 4) contains zero live courts, watch patrols, fine tables, or inspections. Coinage aligns verbatim to LANE-L DT-WLD-GEO-01 (12 CT = 1 BM, 12 BM = 1 SC = 144 CT, 1.2 kg clean copper = 1 SC). Archival forgery proofs follow the P2-S155-55-01 canonical namespace FP-C1 through FP-C4 (reserving bare C1 through C4 for Act 1 physical ruin contradictions).
18.1 Exact CT/BM/SC Fine Tables Mapped to Contraband Classes and IDs
Every seized contraband item evaluates deterministically via fixed coin fine, confiscation action, and monopoly_threat / alert delta across active polities:
Polity / Jurisdiction
	Contraband Item or ID
	Tier
	Exact Fine (CT / BM / SC)
	Additional Deterministic Sanction
	WEIR_GUILD (TOWN-02)
	Unstamped bulk copper ingots (>2.0 kg, SAL-COP-BULK)
	Tier 2
	1 SC 6 BM (216 CT)
	Item impounded at South Gate yard; +15 monopoly_threat.
	WEIR_GUILD (TOWN-02)
	Outlawed shunt cuff-straps (OS-STRAP-01)
	Tier 2
	2 SC (288 CT)
	Permanent confiscation; mandatory wrist burn check; +20 external_constable_alert.
	WEIR_GUILD (TOWN-02)
	Uninspected hydraulic breach shears (TOOL-SHEAR-HYD)
	Tier 2
	8 BM (96 CT)
	Crated hold at gate until exit or 5 SC bail bond cleared.
	WEIR_GUILD (TOWN-02)
	Unregistered movable-type lead plates (MEDIA-TYPE-T3)
	Tier 2
	1 SC 4 BM (192 CT)
	Confiscated by Scribe-Factor Ilya Prent; +25 monopoly_threat.
	WEIR_GUILD (TOWN-02)
	Counterfeit Schouw tally stamp (FORG-STAMP-SCH)
	Tier 3
	10 SC (1,440 CT)
	Restitution escrow; 30-day banishment; warrant dispatched (2 d mounted / 4 d unmounted).
	COLLEGIATE_ARCHIVE (TOWN-03)
	Unsealed lamp oil or flint striker inside V03/V05 (LIT-OIL-OPEN)
	Tier 1
	2 BM (24 CT)
	Item held at V01 gatehouse; Taboo of the Scorched Margin warning.
	COLLEGIATE_ARCHIVE (TOWN-03)
	Unauthorized wax-melting rig (TOOL-WAX-MELT)
	Tier 2
	1 SC (144 CT)
	Immediate confiscation; 14-day V05 reading suspension.
	COLLEGIATE_ARCHIVE (TOWN-03)
	Open-Lens Dissident Copies (DOC-OPENLENS-01)
	Tier 2
	6 BM (72 CT)
	Confiscation; +15 internal compliance audit scrutiny.
	COLLEGIATE_ARCHIVE (TOWN-03)
	Uncertified Era 1 quartz prism (MAT-QTZ-ERA1)
	Tier 2
	1 SC 8 BM (240 CT)
	Sealed in V03 custody locker pending Keeper exam.
	COLLEGIATE_ARCHIVE (TOWN-03)
	Altered or forged Choir access token (FORG-TOK-CHOIR)
	Tier 3
	10 SC (1,440 CT)
	Full escrow forfeiture; 30-day enclave ban (indefinite on repeat).
	OUTER_FREEHOLDS (TOWN-04/05)
	Unquarantined Earth seeds or algae near Zone 2 wetland (BIO-SEED-RAW)
	Tier 3
	5 SC equiv. (6.0 kg copper or 5-day labor favor)
	Quarantine seizure; Maren Tallow clinic embargo until cleared.
	OUTER_FREEHOLDS (TOWN-04/05)
	Stolen scout trail markers (TOK-TRAIL-MARK)
	Tier 1
	6 CT (or 1 repair favor)
	Cold-Hearth Shunning warning; returned to Sera Venn.
	RED_FORD_MARCH
	Unregistered signal flare (SIG-FLARE-UNR)
	Tier 2
	1 SC (144 CT)
	Immediate cargo hold; 2x toll commutation available.
	RED_FORD_MARCH
	Forged toll-pass exemption (FORG-PASS-RF)
	Tier 3
	4 SC (576 CT)
	Cargo seizure; +20% tariff surcharge tag; 1 to 2 day detention delay.
	18.2 Formal Y-26 Schouw Audit Hearing Transcript Templates (FP-C1 to FP-C4)
Deterministic courtroom state-machine templates (zero runtime LLM) triggered when a player files the C-to-FP corroboration packet (LANE-L P2-S155-55-01 and DT-WLD-KNOW-01-P3):
Template A: TOWN-02 Weir-Guild Notary Court (Docket: WG-Y26-14B)
* Header Fields: DOCKET_ID = WG-Y26-14B; PRESIDING = Guild Factor Bramwell Holt (or Lady Vesna Maris on appeal); ESCROW_BOND = 5 SC; EXHIBITS_FILED = [FP-C1, FP-C4] (optional FP-C2, FP-C3, Kaelen Dross deposition).
* Phase 1 (Charge Reading): "Docket WG-Y26-14B opens on Reach 3 copper variance, Y-26 Schouw Tally Plate 14B. Petitioner asserts retroactive alteration exceeding 1.2 kg clean copper (1 SC)."
* Phase 2 (Defense Response): "Unless physical pulp or plinth ledger discrepancy stands verified, the municipal seal holds. Oral rumor carries zero ledger weight."
* Phase 3 (Evidence Binding):
   * If FP-C1 AND FP-C4 verified: "Watermark check confirms 11-year post-dated rag stock; R02 plinth logs zero outflow against 144 CT claimed credit. Ruling: Y-26 surcharge SUSPENDED. Full 5 SC escrow refunded. Stamped hearing writ issued for TOWN-03 delivery (2 d mounted / 4 d unmounted lag)."
   * If only one proof verified (partial): "Insufficient double-source proof. Ruling: 90-day provisional stay; 2 SC clerk fee retained; resubmit with matching plinth or watermark proof."
   * If forged exhibit detected (FRAUD_TAINT_PLUMB or altered folio): "Contempt of Notary Seal. Ruling: 5 SC escrow forfeited; Tier 3 warrant drafted; +25 monopoly_threat."
Template B: TOWN-03 Three-Keeper Tribunal (Docket: CA-Y26-FOL4)
* Header Fields: DOCKET_ID = CA-Y26-FOL4; PRESIDING = Master Lyren Orlov, Pell Ashbrook, Senior Keeper Verena Coil; ESCROW_BOND = 10 SC; EXHIBITS_FILED = [FP-C2, FP-C3] (optional FP-C1, FP-C4).
* Phase 1 (Custody Oath): "Proceeding held inside V02 Reading Cloister under Taboo of the Scorched Margin. No open flame permitted; written evidence carries 2x oral weight."
* Phase 2 (Examination):
   * If FP-C2 AND FP-C3 verified: "Raking light confirms mutton-tallow re-seal seam and soot halo from V04 bindery; iron-gall oxidation proves blue-black nib interpolation over brown-ochre Y-26 margin. Ruling: Errata sealed privately under Choir seal; 10 SC escrow returned in full; V05 restricted reading unlocked."
   * If T3 sheet destroyed (0 integrity_fp) AND Kaelen Dross corroboration filed: "Physical sheet lost to decay; cross-witness deposition accepted as secondary corroboration. Ruling: Provisional errata logged; 6 SC refunded (4 SC archive fee)."
   * If neither physical proof nor deposition valid: "Petition dismissed for lack of sealed proof. Ruling: 10 SC escrow returned minus 1 BM handling fee; 30-day refiling wait."
18.3 Gate Watch Inspection Probability Coupling (DT-WLD-MAGIC-01-P2 Marks)
Base Gate Watch contraband inspection probability evaluates deterministically on every gate entry (0% to 100%, clamped):
* Baseline (WM_NONE, daytime clear weather): TOWN-02 South Gate = 40%; TOWN-03 V01 Gatehouse = 35%; TOWN-04/05 Frontier Crossing = 10%; RED_FORD_MARCH = 65%.
* School-Mark Modifiers (read directly from LANE-L DT-WLD-MAGIC-01-P2):
   * WM_CIVIC_PLUMB: -20 pp at TOWN-02; -5 pp at RED_FORD_MARCH; 0 pp at TOWN-03 and Frontier.
   * WM_SCRIBAL_WAX: -25 pp at TOWN-03; -10 pp at TOWN-02; 0 pp at Frontier and RED_FORD_MARCH.
   * WM_HEARTH_ASH: -10 pp at Frontier (floored at 0%); +10 pp extra scrutiny at TOWN-03 Orthodox checkpoint; 0 pp at TOWN-02.
   * WM_OUTLAW_SCORCH (visible wrist burn): +45 pp at TOWN-02 and TOWN-03 (auto-triggers cuff-strap search); +25 pp at RED_FORD_MARCH; +5 pp at Frontier. Concealing under oiled cuffs reduces modifier to +15 pp unless close pat-down triggers.
* Contextual Modifiers: Night curfew (+20 pp), Wet-front storm (-10 pp visual check), Festival Day 10 Planting (-20 pp at outer gates per Sec 1.6), Festival Day 75 Harvest (+15 pp), Unresolved FRAUD_TAINT_* flag (+30 pp at issuing polity).
18.4 Pass 3 Next-Pass Scope Proposal (next_pass_scope)
DT-WLD-LAW-01-P3 (P2, iterative Pass 3): Map bounty hunter/constable patrol escalation scripts under Tier 4 BANNED_ANOMALY into Frontier smuggling corridor stealth checks, and bind exact CT/BM/SC fine payouts directly into the TOWN-02 vs TOWN-03 Y-26 economic restitution loop (LANE-L DT-WLD-KNOW-01-P4).
End of Section 18 (DT-WLD-LAW-01-P2).
Section: PROP-LORE-04 (Living 120-Day Seasonal Civic and Religious Observances)
Status: implemented-unverified (world_merger_05_35, Cluster E, pre-code spec only G-SCOPE-01, zero runtime LLM).
Verification note: Offline repo validators run (extra_builder_1, 2026-12-29; awaiting independent verifier closure). Manual parity cross-checked against LANE-E Sec 1.6, Sec 11.2, Sec 18.3, and LANE-L (DT-WLD-CHRON-01-P3, DT-WLD-MAGIC-01-P2, PROP-LORE-02, PROP-LORE-03).
Calendar Indexing Normalization (Resolves LANE-E vs LANE-L Offset)
LANE-E Section 1.6 uses 0-indexed day_index mod 120 (0 to 119). LANE-L uses 1-indexed calendar days (1 to 120). Canonical mapping rule:
day_of_year_1idx = (day_index % 120) + 1.
Season 1 (Spring / Thaw): 1-indexed Days 1 to 30 (0-indexed 0 to 29).
Season 2 (Summer / Warm Wet): 1-indexed Days 31 to 60 (0-indexed 30 to 59).
Season 3 (Autumn / Dry Harvest): 1-indexed Days 61 to 90 (0-indexed 60 to 89).
Season 4 (Winter / Cold Snap): 1-indexed Days 91 to 120 (0-indexed 90 to 119).
Quarterly Schouw coupling (LANE-E Sec 11.2, schouw_cadence_days: 30): faction_sim_tick triggers 4 Schouw inspection windows per 120-day year on 1-indexed Days 30, 60, 90, and 120 (0-indexed 29, 59, 89, and 119).
Canonical 4 Seasonal Civic and Religious Observances
1. OBS-01: Planting and Thaw Festival (1-indexed Day 10, 0-indexed Day 9; paired Spring Equinox gauge-stone reading on 1-indexed Day 15, 0-indexed Day 14)
* Participating polities and orders: OUTER_FREEHOLDS (Hearth-Keepers) lead seed-blessing and sluice-opening rites; WEIR_GUILD (Order of the Still Weir) conducts the Day 15 Spring Equinox notch verification at RUIN-04 and TOWN-05.
* Civic and religious liturgy: Public reading of BOOK-02 canal-stewardship charters and seed-debt tallies. Day 15 marks the Y-26 Schouw Audit anniversary, seeding deterministic rumor propagation (R-Y26-PUB at Day 18 expiring Day 43; R-Y26-ERR at Day 20 expiring Day 36; R-Y26-ASH at Day 17 expiring Day 57; converging in TOWN-02 Days 20 to 36).
* World, Gate Watch, and economy effects: High demand for iron tools, clean irrigation water, and draft labor. Outer-gate guard patrols relax (-20 pp inspection probability at outer gates per Sec 18.3, giving +20% safe daylight entry for unregistered units). Salt brick baseline holds at 4 BM (48 CT); 1 SC equals 144 CT (1.2 kg copper nominal, 1.38 kg with +15% haircut).
* Wrist marks (WM_*): WM_SEED_OATH chalk or dyed-hemp tally worn on left wrist by tenant households during Day 10 distribution.
* Act 1 zero-sapient trace: Dry equinox notch lines scored on silted weir stones and sun-bleached seed-basket rims left behind after evacuations (no living humans or NPCs present in Act 1).
2. OBS-02: Conduit-Flush Festival (1-indexed Day 45, 0-indexed Day 44)
* Participating polities and orders: WEIR_GUILD (Order of the Still Weir) directs municipal aqueduct and drainage scouring; RED_FORD_MARCH Banner-Vow wardens supervise bridge locks and floodgate clearance.
* Civic and religious liturgy: Recitation of BOOK-03 maintenance litanies honoring drowned weir-hands and enforcing silt-quota compliance prior to the Day 60 Schouw window.
* World, Gate Watch, and economy effects: Sustained hydraulic and bell acoustic noise masks electrical hum and servo whine across urban and conduit tiles. Wet terrain multiplies arc and short-circuit hazard rates by 3.0x for unsealed electrical frames. Temporary tariff surcharge of +2 CT per bucket on uncertified haulers seeking dry-sump bypass access.
* Wrist marks (WM_*): WM_SLUICE_CREW tarred-cord band marking authorized culvert clearers; unbanded trespassers incur Gate Watch trespass checks.
* Act 1 zero-sapient trace: Flushed silt fans, corroded brass valve pins, and iron-stained high-water rings inside dry drainage culverts.
3. OBS-03: Harvest Market and Autumn Equinox (1-indexed Day 75, 0-indexed Day 74)
* Participating polities and orders: COLLEGIATE_ARCHIVE (Choir of the Unbroken Glass) presides over glass/quartz assaying and Autumn Equinox notch calibration; WEIR_GUILD and merchant syndicates run charter auctions.
* Civic and religious liturgy: Public reading of BOOK-06 weights-and-measures ordinances and glass-lens tithe schedules before the Day 90 Schouw deadline.
* World, Gate Watch, and economy effects: Rare glass, quartz, and alloy caravans arrive; commodity volatility caps widen. Scribe and Merchant oversight peaks (+15 pp Gate Watch inspection probability per Sec 18.3). Named watch officer Ilya Prent is absent from regular patrol to attend the charter auction, creating a bounded stealth window along the secondary curtain wall. Coinage settlement enforces strict 1.38 kg copper haircut on unassayed bars.
* Wrist marks (WM_*): WM_ASSAY_SEAL wax-stamped linen tag issued by Choir clerks to cleared caravan factors.
* Act 1 zero-sapient trace: Cracked weighing stones, shattered green-glass assay vials, and etched copper tally tabs half-buried in dry market cobbles.
4. OBS-04: Solstice Remembrance (1-indexed Day 105, 0-indexed Day 104)
* Participating polities and orders: HEARTH_KEEPERS (OUTER_FREEHOLDS) and Choir of the Unbroken Glass hold joint dusk vigil; RED_FORD_MARCH Banner-Vow posts silent watch rotations on outer ramparts.
* Civic and religious liturgy: HEARTH_MEND Frontier Solstice Witnessing (aligned with LANE-L DT-WLD-MAGIC-01-P2). Memorial lanterns are lit for lost travelers and Zone 0 ancestors ahead of the Day 120 year-end Schouw audit.
* World, Gate Watch, and economy effects: Unlocks peak grief-recovery dialogue choices and 2.0x bond_strength gain for human companion interactions. Cold-snap ambient temperatures below 0 C impose -20% night battery derating on onboard power packs (humanoid two-arm chassis, 33.8 kg / 37.86 kg mass bands; Zone 6M Ridge Scree remains uninhabited with the 10 kWe Kilopower wreck).
* Wrist marks (WM_*): WM_ASH_RIBBON black-ash smeared linen ribbon tied around right wrist during dusk lantern launch.
* Act 1 zero-sapient trace: Abandoned ceramic cairn ash bowls, melted tallow crusts, and wind-scoured lantern wire hooks along cold ridge overlooks.
Cross-Lane Parity and Invariants Preserved
Planet Vael-Orrin, Three-Weir Marches, Forbidden Zone 0, uninhabited ZONE_6M_RIDGE_SCREE (10 kWe Kilopower wreck). Option 3 mana-inert start with 2-tick contactor fallback unchanged. FP-C1 to FP-C4 identifiers remain distinct from bare C1 to C4. Pre-code spec only (G-SCOPE-01); zero runtime LLM. End of PROP-LORE-04.
Section: PROP-FACTION-01 (Cross-Lane Cast Binding Mirror: LANE-E 15 Personas to LANE-K ANCHOR/LEAD IDs)
* Ticket ID: PROP-FACTION-01 (P0, narrative, bounded, cluster D and E, owner narrative_15_45, status implemented-unverified)
* Mirror Reference: LANE-K-NARRATIVE-BRANCHES-ENDINGS.md Section: PROP-FACTION-01
* Primary Source: 09-STORY-WORLDBUILDING-SEED-GAP-AUDIT-2026-12-26.md
* Canonical Locks: Act 1 strictly zero-sapient (act_2_boundary_crossed == false), zero runtime LLM, pre-code spec only (G-SCOPE-01).
* Non-Canonical Alias Retirement: Conflict Triangle references to all 6 RETIRED_NPC_NAMES ("Harren", "Tamsin", "Ivar", "Doren", "Nera", and bare "Bram") are formally deprecated and mapped per LANE-K Sec 38.2. Every ANCHOR-* and LEAD-* reference resolves 1-to-1 to the 15 canonical LANE-E NPC_* IDs below.
15-Persona Mirror List:
* ANCHOR-00 (Tier 1 Lead): NPC_TOMA_REED (KIT-01/KIT-04); surrogate LEAD-SUB-00 -> NPC_NADIA_FERNS.
* ANCHOR-01 (Tier 1 Support): NPC_CORIN_HALE (KIT-01/KIT-05); surrogate alias LEAD-02 -> NPC_SERA_VENN.
* ANCHOR-02 (Tier 1 Support): NPC_DARIK_VANCE (KIT-02/KIT-04); surrogate alias LEAD-03 -> NPC_ILYA_PRENT deputy clerk (LEAD-SUB-02).
* ANCHOR-03 (Tier 1 Support): NPC_PELL_ASHBROOK (KIT-03/KIT-01); surrogate alias LEAD-04 -> NPC_LYREN_ORLOV.
* ANCHOR-04 (Tier 1 Support): NPC_JAREK_THORNE (KIT-05/KIT-02); surrogate alias LEAD-05 -> NPC_SERA_VENN (if unassigned) else outcast tracker (LEAD-SUB-04).
* ANCHOR-05 (Tier 1 Support): NPC_OREN_KELP (KIT-04/KIT-05); surrogate -> NPC_HESTER_GABLE.
* T2-07 (Tier 2 Lead): NPC_BRAMWELL_HOLT (KIT-02/KIT-04).
* T2-08 (Tier 2 Lead): NPC_SERA_VENN (KIT-01/KIT-05; ANCHOR-01 / ANCHOR-04 fallback).
* T2-09 (Tier 2 Lead): NPC_LYREN_ORLOV (KIT-03/KIT-02; ANCHOR-03 fallback).
* T2-10 (Tier 2 Lead): NPC_MAREN_TALLOW (KIT-01/KIT-05).
* T2-11 (Tier 2 Lead): NPC_VESNA_MARIS (KIT-02/KIT-04).
* T2-12 (Tier 2 Lead): NPC_KAELEN_DROSS (KIT-03/KIT-02).
* T2-13 (Tier 2 Lead): NPC_ILYA_PRENT (KIT-02/KIT-03; LEAD-SUB-02 custodian).
* T2-14 (Tier 2 Lead): NPC_NADIA_FERNS (KIT-02/KIT-04; LEAD-SUB-00 custodian).
* T2-15 (Tier 2 Lead): NPC_HESTER_GABLE (KIT-04/KIT-01; ANCHOR-05 fallback).
* Parity Check: 15/15 core LANE-E personas reconciled 1-to-1 with LANE-K ANCHOR-00..05, T2-07..15, and surrogate aliases LEAD-02..05 / LEAD-SUB-00,02,04 (extended witness NPC_VERENA_COIL in LANE-K Sec 38.2 is an intentional non-Anchor/non-Lead tribunal witness outside the 15-persona core set). Status: implemented-unverified pending verifier review.
narrative_15_45 Pass Batch (2026-12-27, status: implemented-unverified)
All entries below use canonical 15 LANE-E NPC_* IDs (zero deprecated Conflict Triangle aliases: Harren, Tamsin, Ivar, Doren, Nera, or bare Bram; see LANE-K Sec 38.2), follow the two-layer bible_and_sample_scenes standard, include machine-checkable storylet headers, and remain implemented-unverified pending verifier_25_55 dual-verdict review.
PROP-FACTION-02: Six Two-Party Conflict, Secret, and Betrayal Scene Cards (P1, implemented-unverified)
1. CARD-TENSION-01: NPC_BRAMWELL_HOLT vs. NPC_MAREN_TALLOW (Missing Brass Lock Weight)
* storylet_id: STL-TENSION-01
* home_site_id: NPC_BRAMWELL_HOLT=TOWN-02/KIT-02 (Forge & Foundry Terrace); NPC_MAREN_TALLOW=TOWN-06/KIT-01 (Apothecary Well)
* visiting_scene_site_id: TOWN-04/KIT-04 (Bridge Town Ridge-Way Inn ledger table, quarterly ration & lock-weight audit)
* entry_state: flag.act_2_boundary_crossed == true AND flag.town04_cc_logged == true
* exit_state: flag.tension_01_resolved == true
* flag_delta: choice_support_bramwell -> trust_bramwell +12, trust_maren -15; choice_support_maren -> trust_maren +12, trust_bramwell -15
* voice_owner: NPC_BRAMWELL_HOLT
* prose_mode: bible_and_sample_scenes
* Sample exchange: "Bramwell taps the oiled foundry ledger shut across the Ridge-Way Inn table before Maren can turn the page. 'You carried a carbon sheet down from the Apothecary Well without asking what a shortfall does to winter rations.' Maren does not blink. 'I carried it because empty grain sacks weigh less than lies, Bramwell, and somebody has to tell the lock-hands why their bread got thin.'"
2. CARD-TENSION-02: NPC_TOMA_REED vs. NPC_SERA_VENN (Slag Heat Allocation)
* storylet_id: STL-TENSION-02
* home_site_id: NPC_TOMA_REED=TOWN-04/KIT-01 (Frontier Hamlet Scrap-Sorting Yard); NPC_SERA_VENN=TOWN-04/KIT-01 (Frontier Hamlet Timber Wall & Trailhead)
* visiting_scene_site_id: TOWN-02/KIT-02 (lower slag-foundry terrace; Toma on apprentice courier dispatch, Sera escorting ridge timber shipment)
* entry_state: flag.act_2_boundary_crossed == true AND town02_access == true
* exit_state: flag.tension_02_resolved == true
* flag_delta: choice_armored_kiln -> trust_toma +12, trust_sera -12; choice_outer_hearth -> trust_sera +14, trust_toma -14
* voice_owner: NPC_SERA_VENN
* prose_mode: bible_and_sample_scenes
* Sample exchange: "Sera sets a blistered ceramic mug beside Toma's courier satchel at the lower foundry terrace. 'That dry-peat voucher you signed for the yard burns enough fuel to keep twelve outer roofs warm through frost.' Toma grips the dispatch strap tight. 'If I carry back a halved peat order, the foundry drops twice in one month, the lining cracks, and nobody in the hamlets gets a single hinge or ploughshare next spring.'"
3. CARD-TENSION-03: NPC_DARIK_VANCE vs. NPC_JAREK_THORNE (Night Convoy Manifest)
* storylet_id: STL-TENSION-03
* home_site_id: NPC_DARIK_VANCE=TOWN-02/KIT-02 (Gate Watch Barracks); NPC_JAREK_THORNE=TOWN-05/KIT-05 (Old Sluice Precision Bench)
* visiting_scene_site_id: TOWN-03/KIT-03 (Archive outer hoist checkpoint; Darik commanding quarterly plateau escort, Jarek delivering ground quartz blanks)
* entry_state: flag.act_2_boundary_crossed == true AND town03_access == true
* exit_state: flag.tension_03_resolved == true
* flag_delta: choice_quarantine -> trust_darik +10, trust_jarek -16; choice_escort -> trust_jarek +14, trust_darik -12
* voice_owner: NPC_DARIK_VANCE
* prose_mode: bible_and_sample_scenes
* Sample exchange: "Darik holds the cracked flare tin up against the Archive hoist lantern beside Jarek's padded lens crate. 'Two missing quartz blank seals and no countersignature from the barracks.' Jarek sets his brass caliper down with a dry laugh. 'My precision bench at Old Sluice does not forge signatures in the dark: ask the washout below the causeway why the escort lantern arrived an hour late.'"
4. CARD-TENSION-04: NPC_LYREN_ORLOV vs. NPC_VESNA_MARIS (Unredacted Wafer Folio)
* storylet_id: STL-TENSION-04
* home_site_id: NPC_LYREN_ORLOV=TOWN-03/KIT-03 (Academy Archive Enclave); NPC_VESNA_MARIS=TOWN-02/KIT-02 (Civic Council Hall)
* visiting_scene_site_id: TOWN-02/KIT-02 (Guild City Notary Wing, joint seal review)
* entry_state: flag.act_2_boundary_crossed == true AND mana_compute_origin != UNSET_ACT1
* exit_state: flag.tension_04_resolved == true
* flag_delta: choice_seal_wax -> trust_lyren +15, trust_vesna -10; choice_publish_folio -> trust_vesna +15, trust_lyren -12
* voice_owner: NPC_LYREN_ORLOV
* prose_mode: bible_and_sample_scenes
* Sample exchange: "Lyren hovers the wax stamp above the linen wrap. 'Half the valley thinks the spillway listens when they pray. Hand them raw drift-tables tomorrow and they will tear the masonry down looking for treasure.' Vesna pulls the folio an inch toward her elbow. 'Or they will stop throwing copper coins into a flooded pit and mend the gate instead.'"
5. CARD-TENSION-05: NPC_CORIN_HALE vs. NPC_PELL_ASHBROOK (Quiet Harbor Secret)
* storylet_id: STL-TENSION-05
* home_site_id: NPC_CORIN_HALE=TOWN-04/KIT-01 (Frontier Hamlet Oral-History Hearth); NPC_PELL_ASHBROOK=TOWN-03/KIT-03 (Academy Archive Enclave)
* visiting_scene_site_id: TOWN-04/KIT-01 (Frontier Hamlet Seed Shed, autumn brine-collar inspection)
* entry_state: flag.act_2_boundary_crossed == true AND flag.prm03_setup == true
* exit_state: flag.tension_05_resolved == true
* flag_delta: choice_keep_silence -> trust_corin +10, trust_pell -10; choice_disclose_salt -> trust_pell +12, trust_corin -14
* voice_owner: NPC_PELL_ASHBROOK
* prose_mode: bible_and_sample_scenes
* Sample exchange: "Pell wipes salt crust from the gasket ring with the hem of his sleeve. 'You knew the brine crept past the collar last autumn.' Corin watches the water slap the piling. 'Saying it aloud wouldn't have bought us a single rubber washer.'"
6. CARD-TENSION-06: NPC_KAELEN_DROSS vs. NPC_ILYA_PRENT (Betrayed Survey Cache)
* storylet_id: STL-TENSION-06
* home_site_id: NPC_KAELEN_DROSS=TOWN-03/KIT-03 (Academy Archive Enclave); NPC_ILYA_PRENT=TOWN-02/KIT-02 (Pulp-Vat & Notary Court)
* visiting_scene_site_id: TOWN-02/KIT-02 (Patent Court / Notary annex, disputed survey docket)
* entry_state: flag.act_2_boundary_crossed == true AND flag.prm01_setup == true
* exit_state: flag.tension_06_resolved == true
* flag_delta: choice_cover_dross -> trust_kaelen +12, trust_ilya -18; choice_report_prent -> trust_ilya +16, trust_kaelen -20
* voice_owner: NPC_ILYA_PRENT
* prose_mode: bible_and_sample_scenes
* Sample exchange: "Ilya drops the brass hinge pin on the oak rail between them. 'My brother carried that crate three ridges north. You traded the key for passage rights and left his name off the roll.' Kaelen's jaw tightens without looking away. 'If I had logged his name, the toll-keepers would have seized the whole wagon and none of us would be sitting here.'"
PROP-QUEST-02: Fail-Forward NPC Death and Relocation Spec (P1, implemented-unverified)
Spec rules (zero soft-locks, cross-ref LANE-K PROP-CHK-07):
* storylet_id: STL-NPC-FAIL-FORWARD
* entry_state: any canonical NPC_* status transitions to {DECEASED, RELOCATED_AWAY}
* exit_state: flag.corpse_ripple_active == true AND flag.surrogate_assigned == true
* flag_delta: increment grief_debt by +10 (DECEASED) or +3 (RELOCATED_AWAY); preserve all critical-path promise flags (PRM-01 to PRM-06)
* voice_owner: ACTIVE_SURROGATE_VOICE
* prose_mode: bible_and_sample_scenes
* Physical corpse or relocation evidence: Every deceased NPC leaves a readable physical artifact at their last anchor (e.g., chalked tally slate, unlatched bellows, cracked spectacles, folded relay slip) carrying any uncollected critical-path flag setter.
* Physical ripples: Market stalls darken for 2 cycles, scheduled repair queues shift +1 cycle, and ranked bark slots (LANE-K PROP-STORY-05 Rank 3) swap to absence-aware lines.
* Three-tier surrogate promotion:
   * Tier 1 (Named deputy): Promote pre-assigned second from the same town anchor (e.g., NPC_OREN_KELP covers dock records; NPC_NADIA_FERNS covers relay desk; NPC_HESTER_GABLE covers pantry rations).
   * Tier 2 (Adjacent town clerk): If Tier 1 is also unavailable, migrate ledger authority to nearest surviving town steward.
   * Tier 3 (Silent physical ledger): If both Tiers 1 and 2 are lost, mount a readable lockbox/desk plaque holding the exact mandatory flag transitions so completion remains mathematically guaranteed.
Cross-Reference Notes
* PROP-CHK-05 (implemented-unverified in LANE-K Sec 37.4): Canonical 15-persona parity rules bind directly to this document; all 6 RETIRED_NPC_NAMES ("Harren", "Tamsin", "Ivar", "Doren", "Nera", bare "Bram") remain retired per LANE-K Sec 38.2.
* PROP-SKILL-03 (implemented-unverified in LANE-K Sec 37.11): Human scholar targets (NPC_LYREN_ORLOV, NPC_VESNA_MARIS) accept human-readable margin folio digests only; binary shard execution is restricted to hash-verified aux units.
Section 36: Canonical Coinage, Town Populations, Ghost-Shell Governance & Conflict-Card Anchor Reconciliation (RECON-2026-12-27, Additive Supersession; disambiguated from earlier Sec 19 DT-FC-POSTURE-01)
Status: implemented-unverified (queued for verifier_25_55; board.json not edited during active sync). Zero deletions; supersedes legacy "coin" strings in Sec 2.6, [UNRESOLVED-GAP] population placeholders in Sec 1.1, missing governance for TOWN-01/06/07, and mismatched visiting-site annotations in PROP-FACTION-02.
36.1 Sec 2.6 Commodity Price Shock Matrix Converted to Canonical CT/BM/SC
Conversion Lock: 1 legacy "coin" = 1 CT (Copper Token); 12 CT = 1 BM (Bronze Mark); 12 BM = 1 SC (Silver Crown) = 144 CT = 1.2 kg clean Cu (so 100 g clean Cu = 12 CT = 1 BM exact). Effective price formula unchanged: effective_price = base_price * clamp(target_stock / local_stock, 0.35, 3.00) * guild_tariff_mult.
* 1. Copper Wire (100 g): Base 12 CT (1 BM 0 CT). Dumping >500 g/week crashes local price below 0.5x and spikes Metal Guild threat.
* 2. Lamp / Lubricant Oil (1 L): Base 8 CT. Tied to Silt-Back lipid rendering and cold-snap lighting demand.
* 3. Optical Glass / Quartz Flints (unit): Base 45 CT (3 BM 9 CT). Lenses, LiDAR alignment, high-tier Academy rune etching.
* 4. Chalk / Silver Ink (kit): Base 6 CT. Daily consumable for rune circles, contracts, literacy drills.
* 5. Clean Potable Water (20 L cask): Base 2 CT (spikes to 6 CT during Drought/Spoilage events).
* 6. Dried / Salt Rations (day-pack): Base 3 CT. Human companion sorties and civic corvee labor.
* 7. Iron / Steel Patch Plate (1 kg): Base 5 CT. Metal Guild furnaces and bridge/armor repairs.
* 8. Quartz Prisms / Tuning Forks (unit): Base 60 CT (5 BM 0 CT). Formal resonance checks, latch-locks, mimicry verification.
* Lodging reference (Hester's Ridge-Way Inn, TOWN-04): 4 CT/night bunk, 2 CT dock-shelter eaves.
36.2 Canonical Settlement Population Counts (Replaces Sec 1.1 [UNRESOLVED-GAP])
* TOWN-01 (River-Barge Market Hamlet): 160 to 190 permanent (plus 30 to 45 seasonal bargemen).
* TOWN-02 (Terraced Guild City): 1,400 to 1,650 permanent (plus 180 to 240 guild transients).
* TOWN-03 (Academy Archive Enclave): 380 to 440 permanent (scholars, novices, cistern tenders, lay stewards).
* TOWN-04 (Timber, Quarry & Caravan Relay): 420 to 490 permanent (plus 60 to 90 caravan teamsters).
* TOWN-05 (Canyon-River Bridge & Tollgate): 95 to 120 permanent (toll crews, masons, bridge watch).
* TOWN-06 (Thermal Basin Apothecary): 210 to 250 permanent (plus 20 to 40 convalescents/visitors).
* TOWN-07 (Seasonal Caravan Depot): 180 to 220 peak season (Days 61 to 90) / 6 to 8 off-season caretakers (Days 91 to 120 & Days 1 to 60).
* Total living settlement footprint (Act 2+): 2,845 to 3,360 permanent/peak core (plus seasonal transients).
36.3 Ghost-Shell Town Population: New Resident Personas, Courts, Fines & Tithe Rates
Zero deletions from the original 15 CORE/OPT named personas; explicitly registers 4 grounded minor-resident civic anchor personas as canonical Regional Resident Adjuncts (role_tier: REGIONAL_RESIDENT_ADJUNCT; non-CORE/OPT civic anchors separate from the 15 named primary cast, matching NPC_VERENA_COIL's registration pattern so zero DRIFT-SSOT-ENTITY-DATE-COLLISION warnings trigger):
* NPC_DOCK_CLERK_TOWN01 (Tessa Reed, Lock-Clerk & Weigh-Tally, TOWN-01, ARCH_DOCK_CLERK, role_tier: REGIONAL_RESIDENT_ADJUNCT; distant cousin of Toma Reed's river line, age 34): Manages canal lock queue, brine-keg inspections, and morning barge departures. Court/Arbiter: Lock-Master's Bench (Charter RW-Y26-03). Baseline Tax/Tithe: 12.0% river-catch & cooperage levy (drought floor 8.0%). Fines: gate-tampering 2 BM (24 CT) + 3 days dredging corvee; untaxed brine smuggling 1 BM 6 CT + keg seizure; lock-line cutting 6 BM or 15 days corvee.
* NPC_HEALER_STEWARD_TOWN06 (Oda Fenn, Neutral Basin Steward & Apothecary Keeper, TOWN-06, GUILD_APOTHECARY, role_tier: REGIONAL_RESIDENT_ADJUNCT, age 52): Co-stewards the Neutral Healing House alongside visiting Maren Tallow and Hester Gable (frost-wall orchard annex). Court/Arbiter: Steam-Line Neutrality Circle (Charter TB-Y26-07; zero armed arrests inside the basin bowl). Baseline Tax/Tithe: 8.0% distillate market fee (0% on patient medicines). Fines: drawing steel inside steam line 3 BM + weapon impound until departure; hoarding fever-willow bark during outbreak 4 BM + charter suspension; glass-waste dumping in spring 1 BM 4 CT.
* NPC_CARAVAN_FACTOR_TOWN07 (Doran Kest, Elected Seasonal Caravan Factor, TOWN-07, GUILD_CARAVAN, role_tier: REGIONAL_RESIDENT_ADJUNCT, age 46): Chairs the Days 61 to 90 open-depot season, keys the lime-plastered cistern vaults, and maintains the 2-caretaker off-season watch rotation. Court/Arbiter: Factor's Ring (Charter CD-Y26-11; 3 senior drovers mediate corral/water claims). Baseline Tax/Tithe: 10.0% seasonal vault & corral storage commission (4% transit commission on Route R6). Fines: unsealing off-season cistern without token 8 BM + 1-season ban; sick-camelid quarantine breach 2 BM 6 CT + sulfur-wash restitution; watering out of turn 1 BM.
* NPC_CARETAKER_OFFSEASON_TOWN07 (Bram Kest, Off-Season Cistern Caretaker, TOWN-07, role_tier: REGIONAL_RESIDENT_ADJUNCT, age 28, nephew of Doran Kest; distinct adjunct character, not retired Conflict Triangle bare "Bram" -> NPC_BRAMWELL_HOLT): Holds the spare rawhide-lashed vault token during the 90 mothballed days; rotates dust-storm shutters and logs western approach acid-ford runoff (SITE_Z45_ACID_FORD).
* Roster Count Note: 15 canonical CORE/OPT primary personas + 4 registered Regional Resident Adjuncts (town civic anchors) = 19 named entries; zero conflict with Sec 10 KIT-01..05 15-persona primary count.
Baseline Municipal Tax/Tithe Rates (Full 7-Town Parity):
* TOWN-01: 12.0% catch/cooperage levy (drought floor 8.0%)
* TOWN-02: 25.0% baseline tithe (18.75% Band B, 12.5% Band C mega-drought, locked to LANE-G Sec 33-38)
* TOWN-03: 15.0% archive seal/charter fee + 3.0% plateau hoist levy
* TOWN-04: +5.0% base Triangle T1 tariff (+12.5% relapse / +20.0% embargo)
* TOWN-05: Flat axle toll (4 CT foot, 10 CT mule, 24 CT wagon; free for emergency medicine)
* TOWN-06: 8.0% distillate stall fee (0% on patient medicines)
* TOWN-07: 10.0% vault storage / 4.0% transit commission (Days 61 to 90)
36.4 Standardized Crime, Punishment & Reconciliation Ladder (All 7 Towns)
* Tier 1 (Petty theft, scale shaving, stall fraud): Restitution x2 value + 1 to 2 BM fine (or 5 days corvee).
* Tier 2 (Water tampering, lock sabotage, neutrality breach, claim-jumping): 3 to 6 BM fine + 15 days corvee + 30-day guild suspension.
* Tier 3 (Assault, arson, organized faction sabotage, repeat Tier 2): 12+ BM (1 SC+) + stockade detention (up to 10 days) + temporary banishment/exile (30 to 120 days) OR oath-of-restitution reconciliation mediated on OBS-04 Solstice Remembrance (Day 105) before the relevant town court.
* Degradation under peak corvee_strain_index: Night-watch response doubles from 1 bell to 2 bells; Tier 1 offenses convert to instant debt-slate tallying rather than immediate detention.
36.5 PROP-FACTION-02 (CARD-TENSION-01..03) Home-vs-Visiting Anchor Lock
Zero deletions; explicitly binds home_site_id (matching LANE-E Sec 10 KIT-01..05) to visiting_scene_site_id so no conflict card triggers from an impossible location:
* CARD-TENSION-01 (STL-TENSION-01, town04_cc_logged): NPC_BRAMWELL_HOLT (home TOWN-02 KIT-02, visiting TOWN-04 KIT-04 quarterly ledger audit) vs NPC_MAREN_TALLOW (home TOWN-06 KIT-01 apothecary well, visiting TOWN-04 to verify frost-year ration reserves). Canonical scene location: TOWN-04 Ridge-Way Inn ledger table.
* CARD-TENSION-02 (STL-TENSION-02, town02_access): NPC_TOMA_REED (home TOWN-04 KIT-01 scrap yard, age 14-16 default 15, visiting TOWN-02 foundry terrace for courier delivery) vs NPC_SERA_VENN (home TOWN-04 KIT-01 trailhead, escorting ridge timber shipment into TOWN-02). Canonical scene location: TOWN-02 lower slag-foundry terrace.
* CARD-TENSION-03 (STL-TENSION-03, town03_access): NPC_DARIK_VANCE (home TOWN-02 KIT-02 barracks, commanding quarterly plateau escort) vs NPC_JAREK_THORNE (home TOWN-05 KIT-05 precision bench, delivering ground quartz blanks to the Archive). Canonical scene location: TOWN-03 outer hoist checkpoint.

36.6 PROP-CHK-05 Four-Part Persona Parity Check Contract (Synced to LANE-K Sec 37.4)
Status: implemented-unverified (producer_session_id: builder_narrative_lanes-20261228-1440). Zero deletions; extends Sec 35 Cross-Reference Note and binds all 15 canonical personas (NPC_TOMA_REED, NPC_CORIN_HALE, NPC_DARIK_VANCE, NPC_PELL_ASHBROOK, NPC_JAREK_THORNE, NPC_OREN_KELP, NPC_BRAMWELL_HOLT, NPC_SERA_VENN, NPC_LYREN_ORLOV, NPC_MAREN_TALLOW, NPC_VESNA_MARIS, NPC_KAELEN_DROSS, NPC_ILYA_PRENT, NPC_NADIA_FERNS, NPC_HESTER_GABLE) against TOWN-01..TOWN-07:
* Check 1 (Per-Town Cast Density): Every inhabited settlement in TOWN-01..TOWN-07 maps to at least one named canonical persona home_town or scheduled visiting anchor (matching KIT-01..05 and LANE-I Sec 34/35). Any settlement with 0 assigned actors fails parity.
* Check 2 (Autonomous Off-Screen Goal): Every persona declares a non-empty autonomous_offscreen_goal that advances at least one deterministic world-state counter when unvisited for 3+ in-game cycles (no passive quest kiosks).
* Check 3 (Actor Contradiction): Every persona declares an internal core_contradiction tied to a verifiable in-world behavior, secret, or faction tension (no flat single-trait dispensers).
* Check 4 (Memory-Pruning Stakes): Every persona carries a non-empty memory_pruning_stake linked to the 64,000 MB flash / 65,536 KB ring-buffer cap (EP-SLOT-04) and a 3-tier surrogate_id fallback so loss or pruning cannot soft-lock progression.
* Retired-Alias Exclusion: All 6 RETIRED_NPC_NAMES ("Harren", "Tamsin", "Ivar", "Doren", "Nera", bare "Bram") remain forbidden as Conflict Triangle or persona aliases across prose, headers, and tables.
* Failure Disposition: String-only name presence is insufficient; failing any of Checks 1 to 4 or re-introducing a retired alias fails PROP-CHK-05 parity and blocks independent verifier closure.

36.7 Cross-Lane Polity, Order & Sect Seam Registry and RED_FORD_MARCH Named Adjuncts (INTAKE-ADVWORLD-8)
Status: implemented-unverified (producer_session_id: builder_narrative_lanes-20261229-1405). Zero deletions; closes the faction/polity seam between LANE-E and LANE-L (DT-WLD-GEO-01, DT-WLD-RELIG-01, PROP-LORE-02, PROP-LORE-03) and binds RED_FORD_MARCH to named personas while keeping the 15 CORE/OPT primary cast (Sec 10) and 4 Regional Resident Adjuncts (Sec 36.3) untouched.

Canonical Polity, Order & Sect Mapping (LANE-E <-> LANE-L):
* WEIR_GUILD (TOWN-02, TOWN-01 barge reach) <-> Order of the Still Weir (orthodox civic faith, Weir-Deacons; BOOK-01, BOOK-02). Internal schism: Dry-Weir Schism (younger pump-masters led by reformist pressure around Nadia Ferns and foundry circles questioning sacred-covenant tithes after Y-26 silting failures).
* COLLEGIATE_ARCHIVE (TOWN-03, Collegiate Archive of Oren-Keld; quest-order alias Reed Archive Circle) <-> Choir of the Unbroken Glass (monastic-scholarly order; BOOK-03, BOOK-04). Internal heresy: Open-Lens Heresy (dissident junior clerks copying restricted remediation notes against Senior Keeper orthodoxy and Taboo of the Scorched Margin).
* OUTER_FREEHOLDS (TOWN-04, TOWN-05, TOWN-06) <-> Hearth-Keepers of the Ash Ridge (syncretic border-hamlet lineage led locally by Elder Corin Hale and Maren Tallow; BOOK-05, BOOK-06).
* RED_FORD_MARCH (Contested Border March beyond REGION_CONTESTED_MARCH; eastern margin resupply via TOWN-07) <-> Red-Ford Banner-Vow (martial-penitential border order enforcing iron boundary tags, salt-brick tolls, and 2 d mounted / 4 d unmounted warrants; BOOK-07). External pressure: Salt-Crown Litany (western rival neighbor creed asserting royal salt-tithe monopolies over precursor wrecks; zero direct resident seat inside Three-Weir Marches).
* Outlaw Fringe (cross-border contraband network, WM_OUTLAW_SCORCH) <-> Quiet-Ridge Sect (fringe heresy distributing BOOK-08 Tract of the Unsealed Sun through TOWN-06 false-bottom apothecary racks despite acute ionizing radiation hazard at ZONE_6M_RIDGE_SCREE).

RED_FORD_MARCH Named External Polity Adjuncts (role_tier: EXTERNAL_POLITY_ADJUNCT):
* NPC_RF_CAPTAIN_VANE (Captain-Steward Harik Vane, RED_FORD_MARCH, Banner-Vow garrison commander, author of BOOK-07 Spear-Tax Dispatches of the Red-Ford Watch, age 49): Presides over the Red-Ford Drumhead Garrison Desk (Sec 17.2.D) and signs iron salt-ring dispatch plates.
  - autonomous_offscreen_goal: Tightens salt-causeway inspection intervals (+1 warrant slot queued per 3 unvisited cycles while spring_melt_idx >= 70) to prove eastern wall readiness against Salt-Crown Litany probes.
  - core_contradiction: Publicly denounces TOWN-02 mint corruption and TOWN-03 paper treaties while quietly relying on dry-season TOWN-07 caravan credit to pay his own garrison.
  - memory_pruning_stake: Linked to EP-SLOT-04 ring-buffer cap; surrogate fallback -> NPC_RF_QUARTERMASTER_SORA -> senior Banner-Vow duty sergeant so border crossings never soft-lock.
* NPC_RF_QUARTERMASTER_SORA (Toll-Quartermaster Sora Keel, RED_FORD_MARCH, salt-brick tender & boundary-tag clerk, age 37): Manages the 1 salt brick = 4 BM (48 CT) border tender, logs iron boundary-tag serials, and coordinates dry-season eastern-margin resupply handoffs with TOWN-07 Caravan Factor Doran Kest (NPC_CARAVAN_FACTOR_TOWN07).
  - autonomous_offscreen_goal: Adjusts posted salt-brick exchange stock every 3 cycles as dry/wet season shifts, triggering arbitrage spreads synced to LANE-L DT-WLD-GEO-01-P2.
  - core_contradiction: Enforces Banner-Vow anti-smuggling confiscation rules by day while trading off-book iron flare parts for medicine destined for her garrison's winter infirmary.
  - memory_pruning_stake: Linked to EP-SLOT-04 ring-buffer cap; surrogate fallback -> NPC_CARAVAN_FACTOR_TOWN07 (seasonal escrow) -> NPC_RF_CAPTAIN_VANE.

Reed Archive Circle Named Tribunal Adjunct (role_tier: TRIBUNAL_ADJUNCT, INTAKE-15-11 parity with LANE-K Sec 38.2 and LANE-L):
* NPC_VERENA_COIL (Senior Keeper Verena Coil, Reed Archive Circle / QST-FCT-ARCHIVE, Y-26 Schouw Audit tribunal proctor and legal witness): Presides alongside Master Lyren Orlov and Pell Ashbrook on Docket CA-Y26-FOL4 (LANE-E line 1314) and guards reading-cloister custody protocol (LANE-L DT-WLD-KNOW-01-P3 and DT-WLD-MAGIC-01-P2).
  - field_proxy_fallback: Outside the Y-26 tribunal, NPC_LYREN_ORLOV serves as her field proxy so cross-lane scenes never inflate the 15-persona daily simulation cast or soft-lock archive inquiries.
  - status: implemented_unverified (extra_builder_1, 2026-12-29; awaiting independent verifier closure).

Roster Count Note: 15 canonical CORE/OPT primary personas (Sec 10) + 4 Regional Resident Adjuncts (Sec 36.3) + 2 External Polity Adjuncts (RED_FORD_MARCH, Sec 36.7) + 1 Tribunal Adjunct (NPC_VERENA_COIL, Reed Archive Circle) = 22 named entries; zero conflict with Sec 10 KIT-01..05 15-persona primary count and zero retired Conflict Triangle aliases.

## Section 37: 4x4 Faction Mutual-Exclusion and Escalation Matrix (INTAKE-09-12 / PROP-FACTION-03)
Status: `implemented_unverified` (producer session `extra_builder_3`, pending independent verifier review).
Binds the four canonical Act 2+ polities (`WEIR_GUILD`, `COLLEGIATE_ARCHIVE`, `OUTER_FREEHOLDS`, `RED_FORD_MARCH`; strictly `act_2_boundary_crossed == true`) into a deterministic 4x4 mutual-exclusion and escalation matrix. Diagonal cells define internal schism / self-cohesion caps; off-diagonal cells define cross-faction lockout triggers, standing spillover, and anti-soft-lock fallbacks so Act 3 endings remain reachable even under simultaneous sanctions. Guardrail: no polity may be authored as a monolithic-evil faction; every escalation cell reflects competing material interests, internal schism pressures, and reversible dispute paths rather than pure-evil caricatures.

| Row Faction \ Col Faction | `WEIR_GUILD` | `COLLEGIATE_ARCHIVE` | `OUTER_FREEHOLDS` | `RED_FORD_MARCH` |
| :--- | :--- | :--- | :--- | :--- |
| **`WEIR_GUILD`** | `SELF`: Dry-Weir Schism pressure if pump toll defaults exceed 2 cycles (`guild_internal_fracture`). | `CONDITIONAL_EXCL`: Full Guild mint charter lock blocks Archive vault unsealing (`T1` audit fee `+1 BM`; `T2` paper embargo; `T3` `WM_SCRIBAL_WAX` revocation). | `HARD_EXCL`: Upholding the `+8 cm` `TOWN-05` notch locks out Freehold timber charters (`T1` `+15%` copper haircut; `T2` tollgate blockade; `T3` `CONTRACT_BREAKER` ban). | `SOFT_EXCL`: Guild bullion seizure delays Banner-Vow garrison credit (`T1` surcharge; `T2` salt-causeway inspection delay; `T3` eastern border halt). |
| **`COLLEGIATE_ARCHIVE`** | `CONDITIONAL_EXCL`: Publishing unredacted `FP-C1` / `FP-C2` audit discrepancies freezes Guild notary recognition (`T1` docket delay; `T2` hearing boycott; `T3` `CA-Y26` annulment). | `SELF`: Choir custody breach lowers internal trust if private errata leak onto the `TOWN-03` reading floor. | `SOFT_EXCL`: Concealing water-table warnings behind double wax erodes Freehold hearth trust (`T1` cold reception; `T2` witness refusal; `T3` guide withdrawal). | `CONDITIONAL_EXCL`: Refusing to countersign border treaty folios prompts Banner-Vow seal confiscation (`T1` packet search; `T2` courier impound; `T3` pass revocation). |
| **`OUTER_FREEHOLDS`** | `HARD_EXCL`: Exposing the counterfeit `TOWN-05` notch or sabotaging Guild sluices locks out `TOWN-02` Foundry credit (`T1` barge fee hike; `T2` repair refusal; `T3` dock ban). | `SOFT_EXCL`: Burning or selling margin folios blocks Archive scholar trust (`T1` `WM_HEARTH_ASH` refusal; `T2` archive access denial; `T3` expulsion from `TOWN-03`). | `SELF`: Corvee burden imbalances across `TOWN-04..06` raise local unrest if `SALT_CLOSING` audit fails. | `SOFT_EXCL`: Bypassing salt-brick tender via smuggling triggers Banner-Vow impound (`T1` spot fine `4 BM`; `T2` wagon hold; `T3` march trespass warrant). |
| **`RED_FORD_MARCH`** | `SOFT_EXCL`: Closing the eastern salt causeway starves Guild copper-bulk trade (`T1` inspection queue `+1`; `T2` caravan cap; `T3` full margin seal). | `CONDITIONAL_EXCL`: Enforcing iron boundary-tag audits halts Archive courier movement (`T1` seal check; `T2` dispatch hold; `T3` border detention). | `SOFT_EXCL`: Heavy Banner-Vow requisitions strain `TOWN-07` / `TOWN-05` supply parity (`T1` levy dispute; `T2` toll standoff; `T3` skirmish alert). | `SELF`: Unpaid garrison arrears trigger internal `NPC_RF_CAPTAIN_VANE` vs `NPC_RF_QUARTERMASTER_SORA` audit friction. |

### 37.1 Escalation Ladder and Anti-Soft-Lock Rules
- **Tier 1 (`T1_FRICTION`, standing delta `-10 to -24`):** Tariff/inspection surcharges in canonical `CT`/`BM`/`SC` coinage; reversible by paying arrears or completing 1 corrective errand.
- **Tier 2 (`T2_EMBARGO`, standing delta `-25 to -59`):** Service/access freeze inside the opposing faction's home town; propagates on `warrant_propagation_lag_days` (`2 d` mounted / `4 d` unmounted).
- **Tier 3 (`T3_LOCKOUT`, standing delta `<= -60` or `HARD_EXCL` trigger):** Permanent bilateral exclusion flag for the affected faction pair; mutually excludes the partner's Tier 3 spine reward.
- **Act 3 Anti-Soft-Lock Guarantee:** Even if all four polities reach `T3_LOCKOUT`, `BANNED_ANOMALY` retains the illicit Frontier smuggling ingress into Zone 7 (`RISK-E3`), keeping main-arc completion structurally reachable without save reload.
- **Verification Criteria:** Exact 4x4 matrix covering all 16 cells (`4` diagonal `SELF` + `12` directional off-diagonal cells), canonical polity IDs and coinage (`CT`/`BM`/`SC`), zero banned separators (`U+2014`, `U+2013`, `U+00B7`), zero Drive IDs, and status strictly `implemented_unverified`.

## Verification Evidence and Independent Report Rules (INTAKE-13-3)
Status: `implemented_unverified` (producer session `extra_builder_1`, pending independent verifier review).
Codifies hard evidence requirements for ticket closures so legacy baseline strings and producer self-citations can never certify faction, persona, or narrative changes.

| Evidence Rule | Prohibited Closure Form | Required Verifier Form | Disposition on Violation |
| :--- | :--- | :--- | :--- |
| `EVD-01` | Bare legacy baseline string with empty `type` or `DoD` fields | Structured record naming `type`, `DoD`, and exact artifact path | Reject closure; revert ticket to `open` |
| `EVD-02` | Evidence citing only the edited lane document itself | Separate independent verifier report from a non-producer session | Block transition out of `implemented_unverified` |
| `EVD-03` | Producer session ID matching verifier session ID | Distinct producer and verifier session attribution | Auto-flag as self-closure defect |

### Applicability
- Applies to all `LANE-E` human persona, faction, and voice-register tickets alongside repo-wide closure audits.
- Existing `implemented_unverified` tickets remain queued until verified against `EVD-01..03`.

## Lane-Ledger Status Parity Rules (INTAKE-ADVWORLD-3 / P0-03)
Status: `implemented_unverified` (producer session `extra_builder_1`, pending independent verifier review).
Blocks ledger promotion to `closed-verified` whenever the cited live lane document still declares `implemented_unverified` or lacks the matching verification anchor.

| Parity Rule | Mismatch Condition | Required Gate Outcome | Remediation |
| :--- | :--- | :--- | :--- |
| `PAR-ST-01` | Ledger row `closed-verified` while target lane section declares `implemented_unverified` | Block promotion; flag status drift | Verifier updates both doc banner and ledger atomically |
| `PAR-ST-02` | Ledger `evidence` anchor does not resolve inside target lane doc | Reject closure claim | Fix section anchor or attach valid proof path |
| `PAR-ST-03` | Producer edits lane status line to `verified` without verifier report | Hold at `implemented_unverified` | Restore producer banner pending blind verifier check |

### Verifier Check
- Applies to all worldbuilding lane closures across `LANE-E` and sibling lanes before counting a ticket toward completion metrics.


## Autonomous Off-Screen NPC and Faction Agency Contract (GAP-MUSH-06)
Status: `implemented_unverified` (producer session `extra_builder_1`, pending independent verifier review).
Defines deterministic off-screen NPC and faction routines that advance world state between player visits in Act 2+ (strictly gated by `act_2_boundary_crossed == true`; Act 1 strictly zero-sapient; zero runtime LLM).

### 1. Canonical Off-Screen Faction Agency Loops
| Agency ID | Faction / Order | Deterministic Cadence | Off-Screen State Delta | Observable Aftermath Trace |
| :--- | :--- | :--- | :--- | :--- |
| `OFF-WEIR` | `WEIR_GUILD` (Order of the Still Weir) | 30-day Schouw cycle | Advances silt-gauge audit queue, shifts valve-crew assignment, updates tithe-dispute pressure | Chalked audit tallies, fresh grease on sluice pins, locked hearing notices |
| `OFF-CHOIR` | `COLLEGIATE_ARCHIVE` (Choir of the Unbroken Glass) | Seasonal Day 75 auction + 15-day audit | Rotates archive clerks out of posts, updates pamphlet-suppression flags, adjusts assay strictness | Empty auction desks, scorched margin discards, fresh wax-seal inventory slips |
| `OFF-MARCH` | `RED_FORD_MARCH` Banner-Vow | 2 d mounted / 4 d unmounted dispatch | Moves warrant patrols across checkpoints, rotates caravan escort assignments, updates gate stance | Posted warrant stubs, fresh hoof-churned verges, relocated lantern barricades |
| `OFF-FRINGE` | `OUTER_FREEHOLDS` / `OUTLAW_SHUNT` | 10-day salvage & trade cycle | Dispatches 2-person strip crews to unsealed wrecks (`player_claim_stake == false`), shifts smuggler routes | Freshly pried rivets, moved ash bowls, altered crate stacks at town perimeters |

### 2. Agency Invariants and Anti-Soft-Lock Fallbacks
- `OFF-AG-01`: Off-screen NPC relocation never deletes or soft-locks a required quest handoff; an absent actor leaves a deterministic desk-deputy, sealed dispatch, or posted schedule note providing the same flag transition.
- `OFF-AG-02`: Off-screen salvage crews never strip caches or wrecks marked `player_claim_stake == true`; contested encroachment triggers a formal mediation dispute rather than silent item loss.
- `OFF-AG-03`: Every off-screen tick runs strictly on discrete calendar boundaries (zero background LLM calls, zero probabilistic soft-locks).
- `OFF-AG-04`: While `act_2_boundary_crossed == false`, all four agency loops remain suspended (`0` active sapient actors inside Act 1 Zones 0 to 4).

### 3. Verifier Check
- Confirm each agency loop defines a unique `Agency ID`, finite deterministic cadence, explicit state delta, and observable physical aftermath trace.
- Confirm `OFF-AG-01..04` preserve Act 1 zero-sapient purity and player claim-stake integrity.

## CAST-HUMAN-01: Human Hybrid Casting Mechanics, Fatigue/Burnout, and Folk-vs-Guild Parity

Owner ticket: `CAST-HUMAN-01` (6-axis matrix, owner lock strictly `HYBRID`). Status: `implemented_unverified`.
Cross-references: `MANA-ECON-01` (`LANE-C` substrate cost table), `GAP-FRIR-10` (domestic folk-rune tier), `LANE-B` (`MANA-AMMO-01` cross-lane interface: Economy `LANE-C`, Combat/Stealth `LANE-J`, First Contact `LANE-L`, Narrative/Endings `LANE-K`).

### Orthogonal Axes and Exact Member Enums

- `tradition_tier`: `COZY_FOLK_RUNE`, `GUILD_STANDARD_CIRCLE`, `ACADEMY_FORMAL_PROOF`, `IMPROVISED_FIELD_PATCH`
- `execution_mode`: `SPOKEN_CHANT_TIMED`, `CHALK_INSCRIBED_STATIC`, `SHARD_ASSISTED_BUFFERED`, `BATCH_VALIDATED_RELAY`
- `casting_driver_source`: `INTERNAL_BIO_LOW_OUTPUT`, `EXTERNAL_CRYSTAL_CHALK_ONLY`, `HYBRID_BIO_PLUS_EXTERNAL`
- `fatigue_band`: `FRESH_BASELINE`, `STRAINED_CADENCE_DRIFT`, `BURNOUT_IMPAIRMENT`, `HARD_COLLAPSE_LOCKOUT`
- `age_curve_band`: `APPRENTICE_YOUTH`, `PRIME_PRACTITIONER`, `VETERAN_SCARRED`, `ELDER_HIGH_EFFICIENCY`
- `substrate_condition`: `CLEAN_SEALED_CRYSTAL`, `DAMP_DEGRADED_CHALK`, `OVERHEATED_THERMAL_NEAR_LIMIT`, `CONTAMINATED_RESIDUE`

### Illegal Combo Guardrails

- Option 3 player bot lock: bot stays strictly mana-inert with zero internal biological pool and cannot draw from `INTERNAL_BIO_LOW_OUTPUT` or `HYBRID_BIO_PLUS_EXTERNAL`; allowed `EXTERNAL_CRYSTAL_CHALK_ONLY` circuit interfaces only.
- Folk-vs-guild ceiling: `COZY_FOLK_RUNE` cannot trigger `ACADEMY_FORMAL_PROOF` high-energy output without escalating `tradition_tier` and paying external crystal/chalk substrate costs billed under `MANA-ECON-01`.
- Lockout recovery gate: `HARD_COLLAPSE_LOCKOUT` blocks further `SPOKEN_CHANT_TIMED` internal bio casts until explicit rest recovery completes.

### Distinct Tradition x Fatigue Outcomes (Anti-Collapse Baseline)

| Triple (`tradition_tier`, `execution_mode`, `fatigue_band`) | Chant / Prep Window | Cost & Burnout Impact | Failure Mode |
| --- | --- | --- | --- |
| (`COZY_FOLK_RUNE`, `CHALK_INSCRIBED_STATIC`, `FRESH_BASELINE`) | Short domestic prep | Low chalk mass; zero bio-pool drain | Harmless line smudge on damp wall |
| (`GUILD_STANDARD_CIRCLE`, `SPOKEN_CHANT_TIMED`, `STRAINED_CADENCE_DRIFT`) | Timed cadence; jitter grows | Moderate bio fatigue + crystal sip | Timing slip vents minor waste heat |
| (`ACADEMY_FORMAL_PROOF`, `BATCH_VALIDATED_RELAY`, `BURNOUT_IMPAIRMENT`) | Long staged proof check | High external substrate draw + rest debt | Validation abort locks relay latch |
| (`IMPROVISED_FIELD_PATCH`, `SHARD_ASSISTED_BUFFERED`, `HARD_COLLAPSE_LOCKOUT`) | Emergency splice blocked | Bio casts barred until rest completes | Induced arc scorch if forced |

## Predecessor Human Survivor Voice Registers (GAP-SUBN-08)

This contract replaces bare fault-code-only predecessor log stubs with distinct, repeatable human survivor voice registers while preserving exact underlying telemetry checksums and epistemic provenance (`DIRECT_SENSOR`, `PRUNED_DIGEST`, `WITNESS_INFERENCE`). Real character names remain assigned in the roster SSOT; each register below defines cadence, vocabulary, stress shift, and information limits by role.

### Canonical Survivor Voice Registers

- **Field Engineer (`REG_FIELD_ENG`)**: Replaces raw bus-fault tags with clipped shop-floor shorthand, wrench-and-seal metaphors, and immediate workaround triage. Opens with what broke and what tape/splice bought the next hour. Under low battery or thermal stress, sentences drop subjects and quantify margin in minutes rather than prose. Example transformation: `ERR_BUS_THERM_SHUNT_OPEN` becomes "Shunt popped cold. Jumper is holding on borrow wire, good for maybe forty minutes if nobody touches the relay."
- **Mission Archivist (`REG_ARCHIVIST`)**: Replaces bare checksum mismatch codes with dry, measured accounting that still reveals fatigue in parenthetical self-corrections. Anchors every claim to timestamp and record completeness (`PRUNED_DIGEST` flagged explicitly whenever a prior block was trimmed). Example transformation: `ERR_LOG_CHECKSUM_TRUNC` becomes "Day fourteen tape has a two-minute gap after the hatch alarm. I wrote what I remember before the battery dipped; treat the timing as approximate."
- **Bioprocess / Seedbank Lead (`REG_SEED_LEAD`)**: Replaces numeric yield-drop alerts with sensory, care-oriented language about humidity, mold, salt crust, and quiet impatience with rationing math. Distinguishes living stock loss from hardware loss without sentimentality. Example transformation: `WARN_LOT_MOISTURE_HIGH` becomes "Tray four smells sweet and wrong. Sealed it off from the dry line, though losing the rye lot means tighter winters if anyone finds this bay."
- **Recon / Salvage Scout (`REG_SCOUT`)**: Replaces coordinate-only landmark flags with brisk trail notes, acoustic cues, wind-direction warnings, and skepticism toward intact-looking ruins. Always names one physical sign a later traveler can verify on foot. Example transformation: `MARK_CAIRN_UNVERIFIED` becomes "Stacked stones look fresh at the fork, too neat for wind. Don't cut the ravine after dusk; follow the scuffed ridge and listen for sheet metal."
- **Emergency Duty Officer (`REG_DUTY_OFF`)**: Replaces generic protocol-halt codes with calm, procedural orders layered over audible restraint. Keeps crew morale in view even while executing irreversible lockouts. Example transformation: `LOCKOUT_MODE_A_ENTERED` becomes "Taking the bay down to bare watch before we lose the clock. If you wake up reading this, check the chalk strip on the lintel before you trust the lamps."

### Differentiation and Epistemic Guardrails (GAP-SUBN-08)

- Every rewritten predecessor log pairs its human voice line with its immutable machine fault code in structured metadata so automated tooling keeps exact fault traceability while player-facing prose reads as distinct human voices.
- Zero two registers may share identical boilerplate openers, apology phrasing, or punctuation cadence across consecutive logs in the same ruin site.
- Predecessor voices may never assert future-loop events, unlogged player actions, or sapient contact details absent from their recorded timestamp (`DIRECT_SENSOR` / `PRUNED_DIGEST` boundary).
- Thin dry-code-only stubs (`word_count < 8` with zero human-register marker) fail voice-register completeness review.

### Predecessor Voice Verification Checks (GAP-SUBN-08)

- Register-tag parity check: verify every rewritten predecessor log carries one canonical `REG_*` tag alongside its machine fault code.
- Anti-boilerplate check: confirm consecutive logs at the same site use distinct `REG_*` cadence markers and do not collapse back to bare fault codes.
- Provenance check: assert no `REG_*` voice line claims knowledge newer than its log timestamp.

## DT-FC-FAMILIARITY-01: Observer Tech Familiarity and Familiar-Golem Misclassification Rules

Defines how local human observers classify non-biological constructs encountered outside Act 1 (zero live Act 1 human contact remains enforced).

- **`observer_tech_familiarity` (4-tier enum)**:
  - `NONE`: No prior exposure to industrial hardware; reads any articulated shell strictly through ritual or folkloric taxonomy.
  - `GUILD_CRAFT`: Trained smiths, masons, or quarry overseers; notices joints, wear patterns, and fasteners, but assumes bellows, springs, or bound spirits drive motion.
  - `MAGE_SCHOLAR`: Archive-literate mana-rune practitioners; recognizes circuit-like rune conduits and distinguishes standard guild constructs from anomalously silent chassis.
  - `PRECURSOR_WITNESS`: Rare observers with prior exposure to salvaged precursor hardware; flags unbranded alloys and low-heat idle hum as foreign manufacture.
- **`familiar_golem_misclassification` rules**:
  - Medieval locals recognize articulated golems as mundane civic or guild labor tools rather than alien automata; baseline fear triggers only on broken social taboos (unmarked chassis, silent night movement, or missing guild seal).
  - Misclassification persists until an observer witnesses a contradiction that exceeds their `observer_tech_familiarity` tier (for example, unsealed underwater operation, zero rune-ink recharge cycle, or non-vocal telemetry chirp).
  - Higher-familiarity observers update faction suspicion state faster than `NONE` observers, creating distinct social-exposure gradients without collapsing into uniform instant hostility.
  - Dialog and ledger entries referencing construct encounters must carry the observer's `observer_tech_familiarity` tier alongside any recorded misclassification label.

## DT-FC-HUMANOID-COVER-01: Humanoid Cover Checks, Signature Leaks, and Reveal Matrix

Defines armor and behavior disguise checks, four-channel signature leak checks, and the `cover_blown` / `robot_reveal` faction reaction matrix for post-Act 1 humanoid chassis operations (zero live Act 1 human contact remains enforced).

### 1. Armor and Behavior Disguise Checks
- **Armor Integrity (`cover_armor_fit`)**: Full cloak, helm seam, and joint wrapping reduce close-range visual tells (`UNWRAPPED`, `PATCHED`, `SEALED_GUILD_ISSUE`). Damaged plates or exposed servo knuckles raise immediate inspection probability.
- **Behavior Cadence (`behavior_cadence_score`)**: Gait smoothness, pause timing, eating/drinking avoidance, and vocal pitch cadence are checked continuously during inhabited-zone proximity. Rigid straight-line turning or skipped breath pauses decrement cover margin.

### 2. Four-Channel Signature Leak Checks
- **Acoustic (`acoustic_leak`)**: Step impact regularity, actuator whine, and cooling-fan hum measured against ambient crowd/forge noise floor. High-noise environments mask low-tier whine; quiet interiors expose idle fans quickly.
- **RF (`rf_leak`)**: Unshielded telemetry pings, local sync handshakes, or beacon polling detected by mana-sensitive instruments or rare precursor-salvage detectors (`PRECURSOR_WITNESS` observers).
- **Thermal (`thermal_leak`)**: Uniform vent heat plumes or cold-metal handshakes compared against expected biological surface warmth (`NONE` observers notice cold skin on contact; `GUILD_CRAFT` notices dry heat exhaust).
- **Optical (`optical_leak`)**: Lens glint, specular alloy reflection, and indicator LED bleed evaluated under low light, torch glare, and close inspection angles.

### 3. `cover_blown` and `robot_reveal` Reaction Matrix
- **Tier `NONE`**: Reads a minor leak as omen, illness, or foreign mask; escalates to `cover_blown` only on unmistakable optical/mechanical exposure (`robot_reveal`). Default response: retreat, gossip spread, or summon guild watch.
- **Tier `GUILD_CRAFT`**: Identifies mismatched fasteners, unnatural weight, or cold iron seams early; escalates `cover_blown` to tool-assisted containment, toll demand, or workshop inspection rather than panic.
- **Tier `MAGE_SCHOLAR`**: Flags absent breath/rune signature alongside active motion (`cover_blown`); initiates archival inquiry, containment ward request, or faction council escalation on `robot_reveal`.
- **Tier `PRECURSOR_WITNESS`**: Detects `rf_leak` and unbranded alloy provenance directly; bypasses `familiar_golem_misclassification` (`DT-FC-FAMILIARITY-01`) and triggers immediate targeted pursuit, negotiation, or salvage claim on `robot_reveal`.
