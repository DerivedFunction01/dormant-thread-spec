# GOV-A04: Per-Persona Cast Parity Detector (Voice, Allegiance, Schedule)

Owner ticket: `GOV-A04` (`unchallenged_dimension`, `unrated` awaiting triage). Status: `implemented_unverified`.
Target landing: `pillar_breadth_audit` cast parity leg (Doc A `T3-CAST-01`).

## Per-Persona Parity Checks

| Axis | Required Field(s) | Fail Condition |
| --- | --- | --- |
| Voice | `voice_register`, `speech_constraints` | Missing register, empty constraints, or duplicate voice signature across distinct personas |
| Allegiance | `allegiance_faction_id`, `player_window_disposition` | Unknown faction ID or disposition contradicting owning faction record |
| Schedule | `schedule_slot_id`, `presence_window` | Missing schedule block, overlapping exclusive slots, or out-of-range phase window |

## Invariants

- Every active persona row MUST pass all three parity axes (voice, allegiance, schedule) independently; aggregate cast summaries may not mask a failing persona row.
- Detector exits non-zero and prints the offending `persona_id` plus failing axis when any parity leg fails.
