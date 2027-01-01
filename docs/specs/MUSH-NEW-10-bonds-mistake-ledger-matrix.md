# MUSH-NEW-10: Pairwise Interpersonal Bonds, Rivalries, Found-Family Networks and Non-Resettable Mistake Ledger

Owner ticket: `MUSH-NEW-10` (P0, 4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `REZERO-NEW-05`, `REZERO-NEW-09`, `assets/coverage/personas.json`, `docs/lanes/LANE-K-NARRATIVE-BRANCHES-ENDINGS.md`.

## Orthogonal Axes and Exact Member Enums

- `BondEdgeType`: `FOUND_FAMILY_LOYAL`, `TRUSTED_PARTNER`, `BITTER_RIVAL`, `FRACTURED_ESTRANGED`
- `MistakeClass`: `BROKEN_CONFIDENCE`, `ABANDONED_IN_NEED`, `HUMILIATING_BETRAYAL`, `NEGLIGENT_HARM`
- `ThirdPartyCascade`: `CONTAINED_PRIVATE`, `ALLY_SPLITS_LOYALTY`, `HOUSE_DISOWNMENT`, `TOWN_SHUN_SPREAD`
- `ReconciliationCap`: `FULL_MEND_POSSIBLE`, `SCARRED_LIMITED`, `FORMAL_TRUCE_ONLY`, `IRREVERSIBLE_RIFT`

## Illegal-Combo Guardrails

- `IRREVERSIBLE_RIFT` cannot return to `FOUND_FAMILY_LOYAL` through mundane coin gifts or favor spam.
- `CONTAINED_PRIVATE` cannot trigger `TOWN_SHUN_SPREAD` without an active gossip leak flag.
- Mistake entries are non-resettable; universal affection meters that erase `NEGLIGENT_HARM` or `HUMILIATING_BETRAYAL` fail validation.

## Pairwise Bond and Mistake Cascade Matrix (Anti-Collapse Baseline)

| `BondEdgeType` | `MistakeClass` | `ThirdPartyCascade` | `ReconciliationCap` | Durable Network Rule |
| --- | --- | --- | --- | --- |
| `FOUND_FAMILY_LOYAL` | `BROKEN_CONFIDENCE` | `CONTAINED_PRIVATE` | `FULL_MEND_POSSIBLE` | Direct apology + time heals edge |
| `TRUSTED_PARTNER` | `ABANDONED_IN_NEED` | `ALLY_SPLITS_LOYALTY` | `SCARRED_LIMITED` | Ripples to connected found-family nodes |
| `BITTER_RIVAL` | `HUMILIATING_BETRAYAL` | `HOUSE_DISOWNMENT` | `FORMAL_TRUCE_ONLY` | Gift spam blocked by ceiling |
| `FRACTURED_ESTRANGED` | `NEGLIGENT_HARM` | `TOWN_SHUN_SPREAD` | `IRREVERSIBLE_RIFT` | Permanent scar persisted in epilogue |
