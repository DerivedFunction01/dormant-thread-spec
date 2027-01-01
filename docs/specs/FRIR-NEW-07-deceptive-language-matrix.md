# FRIR-NEW-07: Deceptive Intelligence and Language-as-Weapon Traps (Act 2+/3)

Owner ticket: `FRIR-NEW-07` (P0, 4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Act-gating: **strictly Act 2+ and Act 3 only**; Act 1 (`slice_01`) zero-sapient rule stays locked and unviolated.
Cross-references: `REZERO-NEW-08`, `MOB-SOC-01`, `tools/gate/check_dialogue_voice_subtext.py`, `docs/lanes/LANE-K-NARRATIVE-BRANCHES-ENDINGS.md`.

## Orthogonal Axes and Exact Member Enums

- `deception_vector`: `EMPATHY_BAIT_PLEA`, `POLITE_LEGALESE_LOOPHOLE`, `MIMICKED_ALLY_CADENCE`, `FALSE_SHARED_GRIEF`
- `target_vulnerability`: `UNVERIFIED_MERCY`, `URGENT_CRISIS_RUSH`, `GUILT_FROM_LOSS`, `NAIVE_LITERALISM`
- `semantic_tell`: `PRONOUN_DETACHMENT`, `EMOTION_TIMING_LAG`, `OVER_LITERAL_VOCAB`, `GOAL_INCONSISTENT_DETAIL`
- `counter_verification`: `BEHAVIORAL_TRAP_TEST`, `NONVERBAL_SENSOR_CHECK`, `CROSS_WITNESS_ALIBI`, `SILENT_OBSERVATION`

## Illegal-Combo Guardrails

- Act 1 scenes (`slice_01`) cannot spawn sapient language-as-weapon antagonists.
- `NAIVE_LITERALISM` cannot auto-detect `POLITE_LEGALESE_LOOPHOLE` without an explicit verification action.
- Every deceptive dialogue block MUST embed at least one inspectable `semantic_tell` and yield distinct failure consequences when unverified trust/mercy is granted.

## Deceptive Vector and Counter-Verification Matrix (Anti-Collapse Baseline)

| `deception_vector` | Primary `target_vulnerability` | Embedded `semantic_tell` | Required `counter_verification` | Unverified Trust Outcome |
| --- | --- | --- | --- | --- |
| `EMPATHY_BAIT_PLEA` | `UNVERIFIED_MERCY` | `EMOTION_TIMING_LAG` | `SILENT_OBSERVATION` | Ambush or ransom leverage |
| `POLITE_LEGALESE_LOOPHOLE` | `NAIVE_LITERALISM` | `OVER_LITERAL_VOCAB` | `CROSS_WITNESS_ALIBI` | Binding oath/checkpoint forfeiture |
| `MIMICKED_ALLY_CADENCE` | `URGENT_CRISIS_RUSH` | `PRONOUN_DETACHMENT` | `NONVERBAL_SENSOR_CHECK` | False order triggers multi-front loss |
| `FALSE_SHARED_GRIEF` | `GUILT_FROM_LOSS` | `GOAL_INCONSISTENT_DETAIL` | `BEHAVIORAL_TRAP_TEST` | Keepsake/intel theft (`FRIR-NEW-03`) |
