# GOV-B30: Niche-Fitness Profile Rule (No Averaged Scores)

Owner ticket: `GOV-B30` (`unchallenged_dimension`, `unrated` awaiting triage). Status: `implemented_unverified`.
Target landing: `skills/combination_pricing/SKILL.md` niche-profile rule (Doc B section 5.3).

## Profile Evaluation Schema

| Field | Type | Rule |
| --- | --- | --- |
| `profile_id` | string | Unique evaluation profile ID |
| `dimension_scores` | object (`dim -> score`) | Explicit per-dimension scores; composite means are prohibited as gate inputs |
| `dimension_floors` | object (`dim -> floor`) | Minimum acceptable threshold per dimension |
| `failing_dimensions` | string[] | Every dimension where `score < floor` |
| `remediation_owners` | object (`dim -> role`) | Mandatory owner role for each entry in `failing_dimensions` |

## Invariants

- Averaging dimension scores into a single pass/fail mean is prohibited; any single dimension below its floor blocks promotion.
- Every failing dimension MUST carry a named remediation owner before the profile is accepted into a round record.
