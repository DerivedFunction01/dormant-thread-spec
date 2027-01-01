# Dormant Thread Headless Narrative Bible (Canonical Anchor)

Strict headless (light-novel / pure text-and-system) narrative bible anchoring world texture, pacing, and character voice directly to typed code and data SSOT. Visual and audio cues carry zero credit.

## Canonical SSOT References (Zero Restated Magic Numbers)

- Typed constants, endings, and cognitive budgets: `sim/dormant_thread_ssot.py` (`CognitionBudgetSpec`, `EndingId`)
- Canonical 9-zone spatial spine: `assets/zones.jsonl`
- Canonical 8-edge inter-zone routes: `assets/routes.jsonl`
- Playable Act 1..3 clue graph: `graph/storyline.json` (65 nodes, 101 edges, 124 flags)
- Flagship benchmark provenance: `assets/seeds.json` (`SEED-BOTW-CAPTURED-MEMORIES`, `SEED-SUBNAUTICA-DATABANK`, `SEED-FRIEREN-CORE`, `SEED-MUSHOKU-TENSEI-CORE`)

## Required Sub-Registers (Pending Authoring, Never Fabricated)

1. `zone_vignettes.md`: Per-zone abandonment vignettes for all 9 zones in `assets/zones.jsonl` (BOTW transfer limit: placed physical remains and clutter readable in pure text, no exposition dumps).
2. `discovery_pacing_curve.md`: Out-of-order diegetic log discovery curve across Zones 0 through 7B (Subnautica transfer limit: physical range, power, thermal, or shielding gates govern revelation order).
3. `remembrance_and_offscreen_timeline.md`: Calendar-driven off-screen evolution and physical remembrance props across the living world clock (Frieren transfer limit: altered landmarks, letters, and delayed commemorations).
4. `protagonist_and_cast_voice.md`: Dialogue register, internal monologue, regret, and social-debt consequences paired with `data/slices/slice_02..04*.json` and `WT-4da9eed405d7` (Mushoku Tensei transfer limit: irreversible interpersonal stakes rather than stat inflation).
5. `OPENING-MATRIX-WINNING-CANDIDATES.md`: Enum built-in prose vs pure state map across all 14 orthogonal dimensions (`OPEN-PREOP-01` and `OPEN-WAKE-MATRIX-01`) plus full hand-authored pre-opener and Day-0 wakeup scenes for the top 4 winning combinations (`FALSE_NOMINAL_CRASH`, `HOT_BOUNDARY`, `GRAVEYARD_RELAY`, `PREDECESSOR_INHERITANCE`) and excluded `ALL_SAFE_SANDBOX` anti-pattern note (`implemented_unverified`, pending independent critic/verifier review).

## Status

- Structure initialized strictly from verified repo artifacts. Items 1 through 4 remain **pending authoring** until written and reviewed by an isolated `verifier` session. Item 5 (`OPENING-MATRIX-WINNING-CANDIDATES.md`) is `implemented_unverified` (Round 2 draft) pending independent critic/verifier review.

## REZERO-NEW-05: Hidden-Motive Trust Reversals and Delayed Betrayals

Owner ticket: `REZERO-NEW-05` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `REZERO-NEW-02`, `assets/foreshadowing_payoff_ledger.json`, `LANE-E` (faction trust), `LANE-K` (epilogue ownership flags).

### Orthogonal Axes and Exact Member Enums

- `reversal_driver`: `PRIDE_AND_STATUS`, `DEBT_OR_BLACKMAIL`, `SURVIVAL_FEAR`, `IDEOLOGICAL_CONSCIENCE`
- `signal_telegraph`: `MICRO_CONTRADICTION`, `OFFSCREEN_ABSENCE`, `ALTERED_LEDGER_ENTRY`, `THIRD_PARTY_TIP`
- `trigger_timing`: `EARLY_TEST_DEFECT`, `PRE_VOTE_FLIP`, `MID_CRISIS_ABANDONMENT`, `POST_VICTORY_DOUBLE_CROSS`
- `betrayal_visibility`: `OPEN_HOSTILITY`, `PASSIVE_WITHHOLD`, `COVERT_SABOTAGE`, `RELUCTANT_CONFESSION`

### Anti-Collapse Law and Illegal Combos

- Every betrayal branch must bind a verifiable `signal_telegraph` foreshadowing entry in `assets/foreshadowing_payoff_ledger.json`; arbitrary untelegraphed heel-turns are illegal.
- `RELUCTANT_CONFESSION` cannot execute simultaneously with unflagged `OPEN_HOSTILITY` combat state on the same beat.
- `POST_VICTORY_DOUBLE_CROSS` cannot fire before crisis resolution state completes.

### Driver-to-Telegraph Fallout Matrix

| `reversal_driver` | Default `signal_telegraph` | Typical `trigger_timing` | Distinct Fallout (`betrayal_visibility`) |
| --- | --- | --- | --- |
| `PRIDE_AND_STATUS` | `MICRO_CONTRADICTION` | `PRE_VOTE_FLIP` | `PASSIVE_WITHHOLD` drops coalition vote count |
| `DEBT_OR_BLACKMAIL` | `ALTERED_LEDGER_ENTRY` | `EARLY_TEST_DEFECT` | `COVERT_SABOTAGE` drains resource ledger if unaudited |
| `SURVIVAL_FEAR` | `OFFSCREEN_ABSENCE` | `MID_CRISIS_ABANDONMENT` | `OPEN_HOSTILITY` or retreat under acute danger |
| `IDEOLOGICAL_CONSCIENCE` | `THIRD_PARTY_TIP` | `POST_VICTORY_DOUBLE_CROSS` | `RELUCTANT_CONFESSION` flips epilogue ownership flag |
