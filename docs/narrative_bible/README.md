# Dormant Thread Headless Narrative Bible (Canonical Anchor)

Strict headless (light-novel / pure text-and-system) narrative bible anchoring world texture, pacing, and character voice directly to typed code and data SSOT. Visual and audio cues carry zero credit.

## Canonical SSOT References (Zero Restated Magic Numbers)

- Typed constants, endings, and cognitive budgets: `sim/dormant_thread_ssot.py` (`CognitionBudgetSpec`, `EndingId`)
- Canonical zone spatial spine: `assets/zones.jsonl`
- Canonical inter-zone routes: `assets/routes.jsonl`
- Playable Act 1..3 clue graph: `graph/storyline.json` (tallies carried in its counts field)
- Flagship benchmark provenance: `assets/seeds.json` (`SEED-BOTW-CAPTURED-MEMORIES`, `SEED-SUBNAUTICA-DATABANK`, `SEED-FRIEREN-CORE`, `SEED-MUSHOKU-TENSEI-CORE`)

## Required Sub-Registers

1. `zone_vignettes.md`: Per-zone abandonment vignettes for all 9 zones in `assets/zones.jsonl` (BOTW transfer limit: placed physical remains and clutter readable in pure text, no exposition dumps).
2. `discovery_pacing_curve.md`: Out-of-order diegetic log discovery curve across Zones 0 through 7B (Subnautica transfer limit: physical range, power, thermal, or shielding gates govern revelation order).
3. `remembrance_and_offscreen_timeline.md`: Calendar-driven off-screen evolution and physical remembrance props across the living world clock (Frieren transfer limit: altered landmarks, letters, and delayed commemorations) (`implemented_unverified`, pending independent `verifier` review).
4. `protagonist_and_cast_voice.md`: Dialogue register, internal monologue, regret, and social-debt consequences paired with `data/slices/slice_02..04*.json` and `WT-4da9eed405d7` (Mushoku Tensei transfer limit: irreversible interpersonal stakes rather than stat inflation) (`implemented_unverified`, pending independent `verifier` review).
5. `OPENING-MATRIX-WINNING-CANDIDATES.md`: Enum built-in prose vs pure state map across all 14 orthogonal dimensions (`OPEN-PREOP-01` and `OPEN-WAKE-MATRIX-01`) plus full hand-authored pre-opener and Day-0 wakeup scenes for the top 4 winning combinations (`FALSE_NOMINAL_CRASH`, `HOT_BOUNDARY`, `GRAVEYARD_RELAY`, `PREDECESSOR_INHERITANCE`) and excluded `ALL_SAFE_SANDBOX` anti-pattern note (`implemented_unverified`, pending independent critic/verifier review).

## Status

- Structure initialized strictly from verified repo artifacts. Items 1 and 2 remain present pending isolated `verifier` review; items 3 (`remembrance_and_offscreen_timeline.md`) and 4 (`protagonist_and_cast_voice.md`) are `implemented_unverified` (authored under `BIBLE-REGISTERS-01`) pending isolated `verifier` review; item 5 (`OPENING-MATRIX-WINNING-CANDIDATES.md`) is `implemented_unverified` (Round 2 draft) pending independent critic/verifier review.
