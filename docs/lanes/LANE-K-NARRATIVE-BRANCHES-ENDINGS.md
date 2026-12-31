

## 38.8 Expanded Verbatim Act 1 Logs (LOG-Z1-A..Z3-B Linked to Concrete RUIN/CAMP IDs, Zero-Sapient)


Each log preserves Act 1 strict zero-sapient framing (historical abandoned artifacts only, zero living humans present) and pairs a concrete RUIN/CAMP anchor with a voice-distinct verbatim archive entry:
- LOG-Z1-A linked to RUIN-02 (Era A, Terse Quartermaster): "Count: four cans lard, two bolts hemp, zero dry matches, one spare brass lock-pin bent like a fishhook. If the sluice leaks again before Tuesday, pull the bottom plug and blame the river. Do not ask the clerks upriver for pitch; they charge twice when the barrels smell of damp. Left the chalk slate under the loose flagstone so nobody washes the tally off by mistake."
- LOG-Z1-B linked to CAMP-01 (Era B, Homesick Apprentice): "I tried drawing the spillway arches on the back of my boot-bill while the stew cooled, but the pencil snapped before I got the curve right. Mother always said I pressed too hard when my knuckles were cold. Maybe I did. Someone left a dry wool mitten wedged behind the rain-barrel stave; it smells like wet peat and juniper smoke, and I put it back before sunrise because whoever lost it probably has colder hands than mine."
- LOG-Z2-A linked to RUIN-05 (Era B, Skeptical Hydrologist): "Stop calling the hum a singing stone. Put your palm flat on the wet sluice beam when the wheel drops to twelve turns a minute and tell me it is not just soaked oak fighting iron. We chalked the evacuation headcount on the hearth board at dusk and came up one lantern short; nobody bothered wiping the blank space clean before we left the kettle cooling on the grate."
- LOG-Z2-B linked to CAMP-04 (Era C, Weary Medic): "Boiled linen thrice today and still ran short of clean strips before noon. Nobody left on this bench has a fever worth panicking over, only cracked knuckles, split nails, and worse tempers from eating cold barley straight out of the tin. If the next crew finds the amber glass bottle tucked inside the salt tin, leave the cork tight. Vinegar keeps longer than patience."
- LOG-Z3-A linked to RUIN-07 (Era A, Methodical Machinist): "Tolerance drifted half a hair after the frost split the brass collar along the seam. Shimmed the gap with hammered copper scrap; do not tighten past a quarter-turn or you will snap the ear right off the housing and wait a month for a replacement. Wrote the bolt pitch twice on the doorjamb because the last man painted right over my scratch marks."
- LOG-Z3-B linked to CAMP-06 (Era C, Quiet Archivist): "Left the wax box dry beneath the third stair tread where the rain drips clear of the stone. Whoever unwraps it next, read the crossed-out margins before you burn the pages for tea-water; the mistakes tell more honest truth than the clean ink ever did. The wax seal holds nine winters of damp without cracking if nobody pries it open with a knife."
- Remaining blocker: Automated JSON update in regression_cases.json requires manager_00_30 / verifier_25_55 repo sync.

### 38.9 Deterministic Bridge Rules
- **No Unlinked Rumors:** Every rumor emitted in `TOWN-01..TOWN-07` resolves to exactly one handcrafted quest/beat ID above while `act_2_boundary_crossed == true`.
- **Single Expiry Decay Step:** Rumors transition `ACTIVE -> STALE (days_remaining <= 3, -50% bonus reward) -> EXPIRED (days_remaining == 0, triggers fallback column)`.
- **Zero Soft-Lock Guarantee:** Expiring a rumor never locks a main-arc or faction-spine ending; every expired row exposes either a direct NPC witness or physical-artifact substitute.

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

# Section 38: Structural Hygiene, Status Reconciliation & Skill Binding (INTAKE-ADVSTORY-10, INTAKE-12-11)
Status: `implemented-unverified` (producer session `builder_narrative_lanes-20261229-1415`).
- **Premature EOF Cleared:** Replaced the stranded mid-file closing sentinel previously at line 2315 (`# Section 39: Emotional Weight, Moral Stakes & Multi-Loop Payoff Matrix (INTAKE-ADVSTORY-7)
Status: `implemented-unverified` (producer session `extra_builder_1`, pending independent verifier review).
Addresses `INTAKE-ADVSTORY-7`: adds explicit betrayal, guilt, shame, regret, permanent NPC death consequences, and multi-loop dramatic payoff scenes grounded in the canonical cast (`Sera Venn`, `Ilya Prent`, `Maren Tallow`, `Darik Vance`, `NPC_LYREN_ORLOV`, `NPC_VESNA_MARIS`) and unified `EP-SLOT-01..06` schema (Sec 38.1).
