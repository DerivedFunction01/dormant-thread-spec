# FRIR-NEW-09: Structured Mentorship, Apprenticeship Arcs and Legacy Transfer

Owner ticket: `FRIR-NEW-09` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `FRIR-NEW-05` (multi-decade aging), `docs/narrative_bible/actor_depth_profiles.md`, `docs/lanes/LANE-K-NARRATIVE-BRANCHES-ENDINGS.md`, `docs/lanes/LANE-E-HUMAN-PERSONAS-FACTIONS.md`.

## Orthogonal Axes and Exact Member Enums

- `apprenticeship_stage`: `OBSERVE_AND_CHORE`, `GUIDED_FIRST_ATTEMPT`, `INDEPENDENT_TRIAL`, `PEER_SURPASS_MOMENT`
- `lesson_transfer_type`: `TECHNICAL_DISCIPLINE`, `MORAL_RESTRAINT`, `FIELD_IMPROVISATION`, `ARCHIVE_STEWARDSHIP`
- `friction_mode`: `GENERATIONAL_IMPATIENCE`, `RISK_TOLERANCE_CLASH`, `SILENT_EXPECTATION_GAP`, `STYLE_DIVERGENCE`
- `legacy_handoff`: `TOOL_INHERITANCE`, `NAMED_TECHNIQUE_PASS`, `OPEN_QUEST_TRANSFER`, `AUTONOMOUS_DEPARTURE`

## Illegal-Combo Guardrails

- `OBSERVE_AND_CHORE` cannot skip directly to `PEER_SURPASS_MOMENT` without passing `GUIDED_FIRST_ATTEMPT` and `INDEPENDENT_TRIAL`.
- `AUTONOMOUS_DEPARTURE` cannot occur while an unresolved mandatory mentorship lockout remains active.
- Every `legacy_handoff` value persists into epilogue flags and keepsake/heirloom links (`FRIR-NEW-03`).

## Four-Stage Mentorship Progression Table (Anti-Collapse Baseline)

| `apprenticeship_stage` | `lesson_transfer_type` | Representative `friction_mode` | Eligible `legacy_handoff` | Autonomy Gate |
| --- | --- | --- | --- | --- |
| `OBSERVE_AND_CHORE` | `TECHNICAL_DISCIPLINE` | `GENERATIONAL_IMPATIENCE` | None (locked) | Apprentice shadows only; zero solo command |
| `GUIDED_FIRST_ATTEMPT` | `MORAL_RESTRAINT` | `RISK_TOLERANCE_CLASH` | `TOOL_INHERITANCE` | Supervised execution with mentor veto |
| `INDEPENDENT_TRIAL` | `FIELD_IMPROVISATION` | `SILENT_EXPECTATION_GAP` | `NAMED_TECHNIQUE_PASS` | Solo field check unlocks named passdown |
| `PEER_SURPASS_MOMENT` | `ARCHIVE_STEWARDSHIP` | `STYLE_DIVERGENCE` | `OPEN_QUEST_TRANSFER` or `AUTONOMOUS_DEPARTURE` | Full autonomy; durable epilogue legacy flag |
