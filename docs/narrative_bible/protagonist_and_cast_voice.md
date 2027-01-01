# Protagonist and Cast Voice Register (Headless Sub-Register 4)

Status: `implemented_unverified` (pending independent `verifier` review).
Scope: Pure text-and-system dialogue register, internal monologue, regret framing, and social-debt consequences paired with `data/slices/slice_02_act1_to_act2_transition.json`, `data/slices/slice_03_act2_regional_loops.json`, `data/slices/slice_04_pioneer_origin_mana_compute.json`, and ticket reference `WT-4da9eed405d7`. Visual and audio cues carry zero credit.

## Canonical SSOT References (Zero Restated Magic Numbers)

- Slice voice profiles (`agency_voice_profile`, `voice`, `motive`, `subtext`, `emotional_register`, `interpersonal_tension`, `loss_stake`):
  - `data/slices/slice_02_act1_to_act2_transition.json` (`SLICE-02-ACT1-TO-ACT2-TRANSITION`)
  - `data/slices/slice_03_act2_regional_loops.json` (`SLICE-03-ACT2-REGIONAL-LOOPS`)
  - `data/slices/slice_04_pioneer_origin_mana_compute.json` (`SLICE-04-PIONEER-ORIGIN-MANA-COMPUTE`)
- Local cast anchors, contradictions, and memory-pruning stakes: `docs/narrative_bible/actor_depth_profiles.md`.
- Origin provenance enum: `sim/dormant_thread_ssot.py` (`ManaComputeOrigin`: `PLAYER_FULL`, `PLAYER_PARTIAL`, `PREDECESSOR_SEEDED`; Act 1 default `UNSET_ACT1`).
- Benchmark provenance: `assets/seeds.json` (`SEED-MUSHOKU-TENSEI-CORE`, transfer limit: irreversible interpersonal stakes rather than stat inflation).

## Voice Discipline (Headless, Zero LLM Runtime)

- Every slice enforces `headless_only: true`, `zero_llm_runtime: true`, and `zero_visual_audio_filler: true` inside `agency_voice_profile`.
- Dialogue lines stay short, role-tagged, and diegetic. Subtext carries dread, leverage, or regret through omitted words, guarded accounting, and delayed answers rather than explicit exposition.
- No character delivers omniscient lore summaries; every claim stops at what that actor can observe, measure, or deduce from local props and logs.

## Arc Register Progression (`slice_02` through `slice_04`)

### Act 1 to Act 2 Transition (`slice_02_act1_to_act2_transition.json`)
- Register key: `terse_telemetry_and_cautious_first_contact`.
- Protagonist voice: Taut expeditionary telemetry under mounting cold-sag stress, narrowing from diagnostic confidence to wary restraint at the First Contact boundary.
- Motive arc: Cross the Zone 4 mountain pass, preserve radio and battery margin through deep cold, and verify whether the signal beyond the ridge is safe to approach.
- Subtext: Routine transmission-budget checks conceal rising dread of brownout isolation and uncertainty over how an unvetted observer will read the chassis.
- Emotional register: Wary vigilance.
- Interpersonal tension: Holding silent observation under cold-sag stress tests whether restraint preserves trust before any live verbal channel opens.
- Irreversible loss stake: Mismanaging transmit power on the Zone 4 pass triggers a cold-sag brownout that compromises crossing safety and forfeits first-impression leverage.

### Act 2 Regional Loops (`slice_03_act2_regional_loops.json`)
- Register key: `institutional_friction_and_practical_tradeoffs`.
- Protagonist and cast voice: Measured civic diplomacy layered over resource-accounting telemetry across competing Zone 5 and Zone 6 settlements.
- Motive arc: Stabilize the regional power ladder, verify seed-bank custody, and advance comm-stage parity without triggering an irreversible edict ratchet.
- Subtext: Polite trade audits and neutral relay handshakes mask sharpening leverage contests over scarce reserves and disputed settlement authority.
- Emotional register: Guarded reciprocity.
- Interpersonal tension: Zone 5 and Zone 6 stewards trade concessions openly while contesting sole custody of the seed bank and relay authority.
- Irreversible loss stake: Allowing an unverified trade audit or tripping the edict ratchet fractures hub trust and locks out the cooperative T2-T4 power ladder.

### Pioneer Origin and Mana-Compute (`slice_04_pioneer_origin_mana_compute.json`)
- Register key: `forensic_epistemic_precision_and_predecessor_echoes`.
- Protagonist and archival voice: Analytical archival awe tempered by hard silicon-wear arithmetic as pioneer-origin logs converge with mana-compute offload.
- Motive arc: Reconcile the true pioneer-origin record, validate SAL-07 offload thermal and fault margins, and unlock the E4 precondition without corrupting provenance.
- Subtext: Technical verification of lattice throughput masks an existential choice between inheriting a predecessor identity and forging an unseeded trajectory.
- Emotional register: Austere resolve.
- Interpersonal tension: Predecessor stewards disagree over whether preserving seeded memory justifies constraining autonomous evolution under silicon decay.
- Irreversible loss stake: Forcing an unverified offload or overwriting the origin checksum irreversibly forfeits the E4 precondition and degrades surviving archival integrity.

## Internal Monologue, Regret, and Social-Debt Rules

- Regret surfaces only after an irreversible decision (`loss_stake` triggered, edict ratchet tripped, or memory log pruned), never as a pre-choice warning label that breaks diegetic framing.
- Social debt tracks who bore the hidden cost of a compromise (for example, shifted kiln shortfalls in `ZONE_2`, bypassed seal checks in `ZONE_3`, or delayed relay slips in `ZONE_5`).
- Pruned memory changes what the protagonist can recall, prove, or cite in dialogue; it never rewrites an NPC's stored memory of the protagonist's past choices.
- Provenance framing aligns with `ManaComputeOrigin`: `PLAYER_FULL` owns the method unassisted, `PLAYER_PARTIAL` credits mixed derivation, and `PREDECESSOR_SEEDED` carries the social weight of an inherited solution.

## Cast Register Mapping (Aligned to `actor_depth_profiles.md`)

- Salvage and field roles (`ZONE_0_CRATER` Salvage Marker, `ZONE_7A_APPROACH` Ridge Outrider): Concrete footing, weather, and count language; zero abstract theorizing.
- Gate and trade stewards (`ZONE_1_APPROACH` Gatekeeper Apprentice, `ZONE_2` Quarry Clerk, `ZONE_5` Relay Runner): Transactional brevity, protective omissions, and ledger-margin phrasing.
- Technical and archival keepers (`ZONE_3` Sluice Foreman, `ZONE_4` Conduit Mason, `ZONE_6` Archive Binder): Seal provenance, thermal/pressure bounds, and cross-reference hedging.

## Out-of-Scope Boundaries

- This register governs narrative voice, subtext discipline, and social-debt semantics only.
- It does not modify `data/slices/*.json`, `sim/dormant_thread_ssot.py`, or runtime dialogue engines.
- Note on `WT-4da9eed405d7`: cited in `agency_voice_profile.ticket_ref` across `slice_02` through `slice_04`; the underlying ticket record is not present as an open row in `ledger/defects.jsonl` at the current tree tip and is referenced strictly as the provenance token carried by those three slices.
- Verification of slice parity and hygiene invariants belongs to an isolated `verifier` session.
