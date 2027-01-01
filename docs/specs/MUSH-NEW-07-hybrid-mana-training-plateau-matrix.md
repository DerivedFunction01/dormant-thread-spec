# MUSH-NEW-07: Non-Lethal Sparring, Deliberate Practice, Mentor Pedagogy and HYBRID-Mana Mastery Plateaus

Owner ticket: `MUSH-NEW-07` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `CAST-HUMAN-01`, `MANA-ECON-01`, `docs/lanes/LANE-B-RUNE-MAGIC-SPEC.md`, `docs/instances/EXPANSION-TICKET-INDEX-2027-01-01.md`.

## Orthogonal Axes and Exact Member Enums

- `TrainingMode`: `SOLO_DRILL`, `NON_LETHAL_SPAR`, `LIVE_FIELD_RECITAL`, `THEORY_ANALYSIS`
- `PedagogyMatch`: `ALIGNED_MENTOR`, `MISALIGNED_STYLE`, `SELF_TAUGHT_SLOW`, `PEER_RECIPROCAL`
- `HybridManaLoad`: `LOW_BIO_ONLY`, `BALANCED_BIO_EXT`, `HIGH_CRYSTAL_DRIVE`, `BOT_INERT_CONTROL`
- `PlateauState`: `LINEAR_GAIN`, `DIMINISHING_GRIND`, `HARD_PLATEAU_WALL`, `BREAKTHROUGH_UNLOCK`

## Illegal-Combo Guardrails

- `BOT_INERT_CONTROL` cannot draw from internal biological mana pools (preserves owner Option 3 HYBRID lock).
- `DIMINISHING_GRIND` cannot jump instantaneously past `HARD_PLATEAU_WALL` via zero-feedback `SOLO_DRILL` alone.
- `ALIGNED_MENTOR` MUST unlock `BREAKTHROUGH_UNLOCK` strictly faster than `SELF_TAUGHT_SLOW`.

## Training, Pedagogy and HYBRID-Mana Matrix (Anti-Collapse Baseline)

| `TrainingMode` | `PedagogyMatch` | `HybridManaLoad` | `PlateauState` | Training Rule |
| --- | --- | --- | --- | --- |
| `SOLO_DRILL` | `SELF_TAUGHT_SLOW` | `LOW_BIO_ONLY` | `DIMINISHING_GRIND` | Cannot bypass hard plateau without feedback |
| `NON_LETHAL_SPAR` | `PEER_RECIPROCAL` | `BALANCED_BIO_EXT` | `LINEAR_GAIN` | Tactical gains; zero lethal mortality flags |
| `LIVE_FIELD_RECITAL` | `ALIGNED_MENTOR` | `HIGH_CRYSTAL_DRIVE` | `BREAKTHROUGH_UNLOCK` | Fastest plateau break via aligned feedback |
| `THEORY_ANALYSIS` | `MISALIGNED_STYLE` | `BOT_INERT_CONTROL` | `HARD_PLATEAU_WALL` | Zero biological mana drain on Option 3 bot |
