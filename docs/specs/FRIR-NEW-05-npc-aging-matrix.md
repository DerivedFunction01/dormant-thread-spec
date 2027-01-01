# FRIR-NEW-05: Asymmetric Lifespan and Multi-Decade NPC Aging Progression

Owner ticket: `FRIR-NEW-05` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `WORLD-SIM-MORTALITY-01`, `assets/coverage/personas.json`, `docs/narrative_bible/actor_depth_profiles.md`, `docs/lanes/LANE-E-HUMAN-PERSONAS-FACTIONS.md`.

## Orthogonal Axes and Exact Member Enums

- `age_cohort_state`: `YOUTH_APPRENTICE`, `PRIME_PRACTITIONER`, `ELDER_RETIRED`, `LEGACY_DESCENDANT`
- `physical_capability_shift`: `GROWING_POTENTIAL`, `PEAK_ENDURANCE`, `FRAIL_SLOWER_PACE`, `INHERITED_LIMITS`
- `memory_of_bot`: `FIRST_MEETING`, `CLEAR_RECOLLECTION`, `NOSTALGIC_FRAGMENT`, `HEARD_FROM_GRANDPARENT`
- `relationship_reframe`: `PEER_MENTEE`, `OLD_COMRADE`, `GUARDIAN_WARD`, `LIVING_LEGEND_STRANGER`

## Illegal-Combo Guardrails

- `YOUTH_APPRENTICE` cannot legitimately hold `HEARD_FROM_GRANDPARENT` memory of an event occurring yesterday.
- `ELDER_RETIRED` cannot retain uncapped youth sprinting endurance without specialized aid.
- Transitions are strictly monotonic across `age_cohort_state`; descendant inheritance preserves family surname and keepsake hooks (`FRIR-NEW-03`) cleanly.

## Multi-Decade Aging Progression Table (Anti-Collapse Baseline)

| `age_cohort_state` | `physical_capability_shift` | `memory_of_bot` | `relationship_reframe` | Return-Visit Framing |
| --- | --- | --- | --- | --- |
| `YOUTH_APPRENTICE` | `GROWING_POTENTIAL` | `FIRST_MEETING` | `PEER_MENTEE` | Curious student learning alongside static-age bot |
| `PRIME_PRACTITIONER` | `PEAK_ENDURANCE` | `CLEAR_RECOLLECTION` | `OLD_COMRADE` | Shared pace, crisp memory of early camp trials |
| `ELDER_RETIRED` | `FRAIL_SLOWER_PACE` | `NOSTALGIC_FRAGMENT` | `GUARDIAN_WARD` | Slower escort tempo; softens old disagreements |
| `LEGACY_DESCENDANT` | `INHERITED_LIMITS` | `HEARD_FROM_GRANDPARENT` | `LIVING_LEGEND_STRANGER` | Surname/keepsake handoff replaces first-hand familiarity |
