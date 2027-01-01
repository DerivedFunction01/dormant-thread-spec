# REZERO-NEW-09: Sacrifice / Pruning Regret and Cost of Winning a Bad Loop

Owner ticket: `REZERO-NEW-09` (4-axis matrix: 4 x 4 x 3 x 4 = 192 states). Status: `implemented_unverified`.
Cross-references: `WORLD-SIM-MORTALITY-01`, `REZERO-NEW-04`, `assets/ending_epilogues.json`, `docs/lanes/LANE-K-NARRATIVE-BRANCHES-ENDINGS.md`.

## Orthogonal Axes and Exact Member Enums

- `sacrifice_category`: `ALLY_LIFE_OR_SAFETY`, `BOT_MEMORY_OR_BOND`, `SETTLEMENT_INFRASTRUCTURE`, `PUBLIC_OATH_INTEGRITY`
- `necessity_frame`: `PREVENTABLE_SHORTCUT`, `HARD_TRIAGE_FORCED`, `UNFORESEEN_COLLATERAL`, `DELIBERATE_SCORCHED_EARTH`
- `visibility_to_others`: `HIDDEN_BOT_SECRET`, `KNOWN_TO_WITNESS`, `PUBLIC_CHRONICLE_SCAR`
- `aftermath_lock`: `TRUST_CEILING_CAP`, `ENDING_BRANCH_LOCK`, `MEMORIAL_DEBT_TAX`, `REWIND_TEMPTATION_FLAG`

## Illegal-Combo Guardrails

- `HIDDEN_BOT_SECRET` cannot immediately impose `PUBLIC_CHRONICLE_SCAR` penalties without an explicit leak event.
- `PREVENTABLE_SHORTCUT` cannot claim `HARD_TRIAGE_FORCED` immunity from trust ceiling caps.
- `DELIBERATE_SCORCHED_EARTH` with `PUBLIC_CHRONICLE_SCAR` enforces both `ENDING_BRANCH_LOCK` and `TRUST_CEILING_CAP`, blocking uncosted golden-ending collapse.

## Sacrifice Aftermath Matrix (Anti-Collapse Baseline)

| `sacrifice_category` | `necessity_frame` | `visibility_to_others` | Required `aftermath_lock` | Persistent Ledger Effect |
| --- | --- | --- | --- | --- |
| `ALLY_LIFE_OR_SAFETY` | `HARD_TRIAGE_FORCED` | `KNOWN_TO_WITNESS` | `MEMORIAL_DEBT_TAX` | Permanent memorial obligation and grief callback |
| `BOT_MEMORY_OR_BOND` | `PREVENTABLE_SHORTCUT` | `HIDDEN_BOT_SECRET` | `REWIND_TEMPTATION_FLAG` | Drops callback recognition vector; telemetry scar remains |
| `SETTLEMENT_INFRASTRUCTURE` | `UNFORESEEN_COLLATERAL` | `PUBLIC_CHRONICLE_SCAR` | `MEMORIAL_DEBT_TAX` | Regional salvage/repair debt across subsequent acts |
| `PUBLIC_OATH_INTEGRITY` | `DELIBERATE_SCORCHED_EARTH` | `PUBLIC_CHRONICLE_SCAR` | `ENDING_BRANCH_LOCK` + `TRUST_CEILING_CAP` | Blocks clean golden ending flag permanently |
