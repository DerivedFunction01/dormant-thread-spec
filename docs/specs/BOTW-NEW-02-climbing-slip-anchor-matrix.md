# BOTW-NEW-02: Weather-Coupled Climbing Slip, Anchor Pitons and Rope-Bail Economy

Owner ticket: `BOTW-NEW-02` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `BOTW-NEW-05`, `assets/coverage/mobility.json`, `assets/coverage/physics.json`, `docs/lanes/LANE-D-MOBILITY-VEHICLES-FAUNA.md`.

## Orthogonal Axes and Exact Member Enums

- `grade_class`: `GENTLE_SCRAMBLE`, `STEEP_FACE`, `VERTICAL_CHIMNEY`, `OVERHANG_CEILING`
- `rock_moisture_state`: `DRY_HIGH_GRIP`, `DEW_PATCHY`, `WET_SLICK`, `ICE_GLAZED`
- `grip_mitigation_mode`: `BARE_HANDS`, `CHALK_OR_TACK`, `PITON_ANCHOR_LINE`, `ROPE_BAIL_ABORT`
- `slip_resolution`: `CLEAN_HOLD`, `MICRO_SLIDE_STAMINA`, `ARRESTED_ANCHOR_CATCH`, `UNCONTROLLED_FALL`

## Illegal-Combo Guardrails

- `OVERHANG_CEILING` + `ICE_GLAZED` + `BARE_HANDS` cannot yield guaranteed `CLEAN_HOLD` across extended climbs.
- `ROPE_BAIL_ABORT` cannot deposit the actor higher than their current anchor elevation (downward-only elevation invariant).
- Finite piton and chalk charges MUST decrement on use and never soft-lock alternate dry/detour paths.

## Climbing Slip and Anchor Economy Matrix (Anti-Collapse Baseline)

| `grade_class` | `rock_moisture_state` | `grip_mitigation_mode` | `slip_resolution` | Economy / Physics Rule |
| --- | --- | --- | --- | --- |
| `GENTLE_SCRAMBLE` | `DRY_HIGH_GRIP` | `BARE_HANDS` | `CLEAN_HOLD` | Minimal stamina tick; zero gear spend |
| `STEEP_FACE` | `WET_SLICK` | `CHALK_OR_TACK` | `MICRO_SLIDE_STAMINA` | Elevated slip rate vs `DRY_HIGH_GRIP`; consumes chalk |
| `VERTICAL_CHIMNEY` | `ICE_GLAZED` | `PITON_ANCHOR_LINE` | `ARRESTED_ANCHOR_CATCH` | Converts fall to catch; consumes piton stock |
| `OVERHANG_CEILING` | `ICE_GLAZED` | `ROPE_BAIL_ABORT` | `ARRESTED_ANCHOR_CATCH` | Downward-only bail preserving anchor invariant |
