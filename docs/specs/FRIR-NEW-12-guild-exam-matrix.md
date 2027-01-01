# FRIR-NEW-12: Guild Exam, Certification and Faction-Evaluation Trials

Owner ticket: `FRIR-NEW-12` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `CAST-HUMAN-01`, `assets/coverage/factions.json`, `docs/lanes/LANE-B-RUNE-MAGIC-SPEC.md`, `docs/lanes/LANE-E-HUMAN-PERSONAS-FACTIONS.md`.

## Orthogonal Axes and Exact Member Enums

- `trial_format`: `SOLO_PRACTICAL_BENCH`, `MULTI_TEAM_FIELD_TEST`, `ORAL_DOCTRINE_DEFENSE`, `BLIND_HAZARD_AUDIT`
- `proctor_bias`: `STRICT_ORTHODOX`, `PRAGMATIC_OUTCOME`, `SKEPTICAL_OF_OUTSIDERS`, `POLITICAL_FAVORITISM`
- `rule_edge_case`: `LOOPHOLE_EXPLOIT`, `EQUIPMENT_FAILURE_MID`, `ALLY_RESCUE_DETOUR`, `UNEXPECTED_THIRD_PARTY`
- `certification_outcome`: `FULL_PASS_PRIVILEGE`, `PROVISIONAL_PROBATION`, `FAIL_RETEST_COOLDOWN`, `DISQUALIFIED_SANCTION`

## Illegal-Combo Guardrails

- `DISQUALIFIED_SANCTION` cannot grant immediate `FULL_PASS_PRIVILEGE` without a formal appeal route.
- `SOLO_PRACTICAL_BENCH` cannot fail on `ALLY_RESCUE_DETOUR` unless a rescue target exists in the scenario.
- `FAIL_RETEST_COOLDOWN` sets a finite tick duration offering legitimate retest paths without hard soft-locks.

## Guild Exam Bias and Edge-Case Matrix (Anti-Collapse Baseline)

| `trial_format` | `proctor_bias` | `rule_edge_case` | Resulting `certification_outcome` | Downstream Flag |
| --- | --- | --- | --- | --- |
| `MULTI_TEAM_FIELD_TEST` | `PRAGMATIC_OUTCOME` | `LOOPHOLE_EXPLOIT` | `FULL_PASS_PRIVILEGE` | Grants Act 2 guild archive and escort access |
| `ORAL_DOCTRINE_DEFENSE` | `STRICT_ORTHODOX` | `LOOPHOLE_EXPLOIT` | `FAIL_RETEST_COOLDOWN` | Finite cooldown; retest unlocked after ticks |
| `SOLO_PRACTICAL_BENCH` | `SKEPTICAL_OF_OUTSIDERS` | `EQUIPMENT_FAILURE_MID` | `PROVISIONAL_PROBATION` | Restricted credential pending field audit |
| `BLIND_HAZARD_AUDIT` | `POLITICAL_FAVORITISM` | `UNEXPECTED_THIRD_PARTY` | `DISQUALIFIED_SANCTION` | Blocked from `FULL_PASS_PRIVILEGE` until appeal |
