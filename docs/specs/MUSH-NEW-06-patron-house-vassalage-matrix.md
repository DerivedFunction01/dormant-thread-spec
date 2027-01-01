# MUSH-NEW-06: Noble/Patron House Lineage, Succession Feuds and Vassalage Obligation Graph

Owner ticket: `MUSH-NEW-06` (3-axis matrix: 4 x 4 x 4 = 64 states). Status: `implemented_unverified`.
Cross-references: `REZERO-NEW-10`, `assets/coverage/factions.json`, `assets/coverage/personas.json`, `docs/lanes/LANE-E-HUMAN-PERSONAS-FACTIONS.md`.

## Orthogonal Axes and Exact Member Enums

- `HouseStanding`: `DECLINING_MINOR`, `STABLE_REGIONAL`, `RISING_CHALLENGER`, `PARAMOUNT_COURT`
- `SuccessionPhase`: `SETTLED_HEIR`, `CONTESTED_SIBLINGS`, `REGENCY_VACUUM`, `CIVIL_DISPUTE`
- `ObligationKind`: `TAX_AND_LEVY`, `MILITARY_RETINUE`, `PATRONAGE_SCHOLAR`, `MARRIAGE_ALLIANCE`

## Illegal-Combo Guardrails

- `DECLINING_MINOR` cannot unilaterally levy `PARAMOUNT_COURT` empire-wide military decrees.
- `REGENCY_VACUUM` cannot simultaneously hold undisputed `SETTLED_HEIR` decree stability.
- Lineage graph MUST be strictly acyclic (zero cyclic parent-child edges).

## Patron House Standing and Succession Matrix (Anti-Collapse Baseline)

| `HouseStanding` | `SuccessionPhase` | `ObligationKind` | Political / Contract Rule |
| --- | --- | --- | --- |
| `DECLINING_MINOR` | `REGENCY_VACUUM` | `TAX_AND_LEVY` | Local levies only; zero empire-wide decree authority |
| `STABLE_REGIONAL` | `SETTLED_HEIR` | `PATRONAGE_SCHOLAR` | Reliable stipends and steady contract posting |
| `RISING_CHALLENGER` | `CONTESTED_SIBLINGS` | `MARRIAGE_ALLIANCE` | Factional alliance shifts alter checkpoint politics |
| `PARAMOUNT_COURT` | `CIVIL_DISPUTE` | `MILITARY_RETINUE` | Splits allied villages along rival vassalage edges |
