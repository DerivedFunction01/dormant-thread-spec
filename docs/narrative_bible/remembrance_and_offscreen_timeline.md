# Remembrance and Off-Screen Timeline (Headless Sub-Register 3)

Status: `implemented_unverified` (pending independent `verifier` review).
Scope: Pure text-and-system calendar-driven off-screen evolution and physical remembrance props across the nine canonical zones in `assets/zones.jsonl`. Visual and audio cues carry zero credit.

## Canonical SSOT References (Zero Restated Magic Numbers)

- Diurnal clock slots and zone identifiers: `sim/dormant_thread_ssot.py` (`TimeSlot`: `DAWN`, `DAY`, `DUSK`, `NIGHT`; `ZoneId`: all 9 zones from `ZONE_0_CRATER` through `ZONE_7B_CALDERA`).
- Ending terminal anchors: `sim/dormant_thread_ssot.py` (`EndingId`).
- Per-zone spatial spine: `assets/zones.jsonl` (names and act anchors referenced by ID, never restated as competing prose definitions).
- Per-zone abandonment baselines and actor profiles: `docs/narrative_bible/zone_vignettes.md` and `docs/narrative_bible/actor_depth_profiles.md`.
- Benchmark provenance: `assets/seeds.json` (`SEED-FRIEREN-CORE`, transfer limit: altered landmarks, letters, and delayed commemorations readable strictly as persistent text state and physical props).
- Related matrix specs under `docs/specs/`: `FRIR-NEW-01` (landmark decay), `FRIR-NEW-02` (travel vignettes), and `FRIR-NEW-03` (heirloom keepsakes).

## Transfer Rule (Frieren Core Constraint)

Off-screen time passes whether or not the player visits a zone. Commemoration never plays as an unrequested cinematic or exposition dump; it lands strictly through changed physical props, dated chalk/ink markings, moved cairns, uncollected letters, and shifted actor routines verified against `TimeSlot` progression and elapsed-day counters.

## Diurnal Clock Coupling (`TimeSlot`)

- `DAWN`: Fresh dew marks, re-staked cairns, unlatched shutters, and cooling ember counts record overnight transit before direct questioning opens.
- `DAY`: Active labor, ledger balancing, kiln runs, and relay handoffs expose current institutional friction and trade priorities.
- `DUSK`: Canister returns, shutter closures, and late chalk tallies document who missed a scheduled arrival or swapped a courier slot.
- `NIGHT`: Silent structural drift, thermal sag, uncollected lantern stubs, and wind-scoured marker wear advance without witness dialogue.

## Per-Zone Off-Screen Evolution and Remembrance Props

### `ZONE_0_CRATER`
- Actor anchor: Salvage Marker (`docs/narrative_bible/actor_depth_profiles.md`).
- Off-screen progression: Each thaw cycle shifts ash-basin footing lines; rim cairns are re-staked after storms while loose copper fasteners thin quietly at the scorched floor.
- Remembrance prop: Re-tied cairn cloth strips and scratched rim-elevation tallies marking safe descent lines that disappear if early survey logs are pruned.

### `ZONE_1_APPROACH`
- Actor anchor: Gatekeeper Apprentice (`docs/narrative_bible/actor_depth_profiles.md`).
- Off-screen progression: Winter damp lifts chalk lines from cracked lintels; western shutter latches show irregular wear matching off-book salt crossings.
- Remembrance prop: Copied wax-tablet lintel tallies preserving superseded road-tax rates after the stone originals weather away.

### `ZONE_2`
- Actor anchor: Quarry Clerk (`docs/narrative_bible/actor_depth_profiles.md`).
- Off-screen progression: Council-audit cycles force kiln-crew grain ledgers forward; penciled zeros quietly propagate shortfalls onto upstream water wardens.
- Remembrance prop: Iron-gall ledger margins showing two ink shades where corrected allocations were later erased or carried forward into autumn grain notices.

### `ZONE_3`
- Actor anchor: Sluice Foreman (`docs/narrative_bible/actor_depth_profiles.md`).
- Off-screen progression: Lower-flume patching consumes cracked clay seal tabs across maintenance cycles while pried-seal wear diverges from seasonal erosion.
- Remembrance prop: Dated clay seal stubs bundled on twine and workshop-stamped spare key impressions kept in circulation past charter retirement.

### `ZONE_4`
- Actor anchor: Conduit Mason (`docs/narrative_bible/actor_depth_profiles.md`).
- Off-screen progression: Mineral crust accumulates inside unglazed ceramic sleeves toward solstice-load pressure checks; cold-sag stress narrows crossing margins along the ridge.
- Remembrance prop: Chalked heat-loss division scraps tucked inside a dry tool roll, preserving baseline arithmetic across successive seasonal clears.

### `ZONE_5`
- Actor anchor: Relay Runner (`docs/narrative_bible/actor_depth_profiles.md`).
- Off-screen progression: Ridge-to-valley canister runs synchronize grain prices before dusk; unlogged mid-route courier swaps widen cadence gaps over repeated cycles.
- Remembrance prop: Scratched brass-canister rim ticks and delayed arrival slips recording which message arrived after the price window had already closed.

### `ZONE_6`
- Actor anchor: Archive Binder (`docs/narrative_bible/actor_depth_profiles.md`).
- Off-screen progression: Damp rot creeps across unbleached linen spines; land deeds shift quietly behind broken hinge boards between faction disputes.
- Remembrance prop: Shelved pioneer inventory indexes and folded charter slips pinned with twine tags linking old grants to present boundary claims.

### `ZONE_7A_APPROACH`
- Actor anchor: Ridge Outrider (`docs/narrative_bible/actor_depth_profiles.md`).
- Off-screen progression: Wind-scoured scree drops reset upper switchbacks each season; the stone windbreak is repaired on schedule each spring despite zero returning traffic.
- Remembrance prop: Spring repair timestamps chipped into leeward shelter stone for an earlier survey party that never logged a return.

### `ZONE_7B_CALDERA`
- Actor anchor: `docs/narrative_bible/actor_depth_profiles.md` (`ZONE_7B_CALDERA` entry).
- Off-screen progression: Ash fall buries prior ridge markers between cycles until high-energy events or terminal-branch transitions expose underlying strata.
- Remembrance prop: Weathered terminal-marker shards paired with the branch state governing `EndingId` resolution.

## Letters and Delayed Commemorations Rule

- Unclaimed letters and delayed notices carry a creation day, owning zone, and recipient role; they never self-deliver in the middle of combat or cutscenes.
- Reading a letter after its named season or deadline flips its status from actionable request to historical commemoration without retroactively unlocking expired choices.
- Pruning a remembrance log entry deletes the player's local cross-reference only; the physical prop remains in its zone until natural wear or an explicit world event alters it.

## Out-of-Scope Boundaries

- This register defines pure text narrative continuity and prop state semantics only.
- It does not modify `sim/dormant_thread_ssot.py`, `assets/zones.jsonl`, or runtime clock schedulers.
- Verification of prop-to-zone closure and prose hygiene belongs to an isolated `verifier` session.
