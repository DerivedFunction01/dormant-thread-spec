# FRIR-NEW-02: Quiet Travel Vignettes and Slice-of-Life Inter-Arc Pacing Slots

Owner ticket: `FRIR-NEW-02` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `OPEN-PREOP-01`, `docs/narrative_bible/discovery_pacing_curve.md`, `docs/narrative_bible/zone_vignettes.md`, `docs/lanes/LANE-K-NARRATIVE-BRANCHES-ENDINGS.md`.

## Orthogonal Axes and Exact Member Enums

- `travel_beat_type`: `ROADSIDE_MEAL_SHARE`, `WEATHER_SHELTER_PAUSE`, `SMALL_LOCAL_ERRAND`, `SILENT_VISTA_STOP`
- `stakes_temperature`: `ZERO_CRISIS_CALM`, `GENTLE_MELANCHOLY`, `SUBTLE_FORESHADOW`, `POST_STORM_DECOMPRESSION`
- `route_context`: `WELL_TRODDEN_HIGHWAY`, `MOUNTAIN_PASS_CAMP`, `COASTAL_FERRY_WAIT`, `BORDER_TIMBER_TRAIL`
- `recall_trigger`: `SHARED_SEASON_SCENT`, `FAMILIAR_TOOL_HABIT`, `REPEATED_TAVERN_SONG`, `DEFERRED_ACT3_CALLBACK`

## Illegal-Combo Guardrails

- `ZERO_CRISIS_CALM` cannot fire mid-combat or during an active lethal curfew tick.
- `DEFERRED_ACT3_CALLBACK` cannot resolve prematurely inside the same Act 1 vignette.
- Every inter-arc vignette slot ships with zero forced combat hooks and registers lightweight callback anchors cleanly.

## Inter-Arc Pacing Slot Matrix (Anti-Collapse Baseline)

| `travel_beat_type` | `stakes_temperature` | Default `route_context` | Registered `recall_trigger` | Callback Consumption Window |
| --- | --- | --- | --- | --- |
| `ROADSIDE_MEAL_SHARE` | `ZERO_CRISIS_CALM` | `WELL_TRODDEN_HIGHWAY` | `FAMILIAR_TOOL_HABIT` | Act 2+ camp check-in |
| `WEATHER_SHELTER_PAUSE` | `POST_STORM_DECOMPRESSION` | `MOUNTAIN_PASS_CAMP` | `SHARED_SEASON_SCENT` | Act 2 late weather shift |
| `SMALL_LOCAL_ERRAND` | `SUBTLE_FORESHADOW` | `COASTAL_FERRY_WAIT` | `REPEATED_TAVERN_SONG` | Act 2->3 harbor return |
| `SILENT_VISTA_STOP` | `GENTLE_MELANCHOLY` | `BORDER_TIMBER_TRAIL` | `DEFERRED_ACT3_CALLBACK` | Act 3 epilogue only |
