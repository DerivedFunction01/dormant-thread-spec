# MUSH-NEW-04: Act 2+ Wage Table, Inn/Lodging Cost-of-Living and Cross-Polity Coinage FX Spread

Owner ticket: `MUSH-NEW-04` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `MANA-ECON-01`, `SALVAGE-ECON-01`, `assets/coverage/economy.json`, `docs/lanes/LANE-C-WORLD-MOBS-ECONOMY-SPECS.md`.

## Orthogonal Axes and Exact Member Enums

- `PolityCurrency`: `HOME_COPPER_STANDARD`, `PORT_GUILD_SILVER`, `BORDER_IRON_SCRIPT`, `TEMPLE_TITHE_TOKEN`
- `ExpenseClass`: `LODGING_FLOOR`, `STAPLE_RATIONS`, `CRAFT_BENCH_RENT`, `ESCORT_PER_DIEM`
- `MarketSeason`: `HARVEST_GLUT`, `NORMAL_BASELINE`, `WINTER_SHORTAGE`, `BLOCKADE_CRISIS`
- `LegalStanding`: `CITIZEN_DISCOUNT`, `REGISTERED_VISITOR`, `UNDOCUMENTED_MARKUP`, `SANCTIONED_CASH_ONLY`

## Illegal-Combo Guardrails

- `BLOCKADE_CRISIS` cannot price `STAPLE_RATIONS` below `HARVEST_GLUT` baseline without explicit price-control subsidy.
- `SANCTIONED_CASH_ONLY` cannot execute deferred guild credit settlements.
- Bidirectional FX spreads MUST enforce round-trip friction so no currency swap cycle yields positive arbitrage profit.

## Wage, Lodging and FX Spread Matrix (Anti-Collapse Baseline)

| `PolityCurrency` | `ExpenseClass` | `MarketSeason` | `LegalStanding` | Cost / FX Rule |
| --- | --- | --- | --- | --- |
| `HOME_COPPER_STANDARD` | `STAPLE_RATIONS` | `HARVEST_GLUT` | `CITIZEN_DISCOUNT` | Baseline floor; lowest seasonal staple price |
| `PORT_GUILD_SILVER` | `LODGING_FLOOR` | `NORMAL_BASELINE` | `REGISTERED_VISITOR` | Standard FX spread + moneychanger commission |
| `BORDER_IRON_SCRIPT` | `CRAFT_BENCH_RENT` | `WINTER_SHORTAGE` | `UNDOCUMENTED_MARKUP` | Seasonal shortage surcharge above baseline |
| `TEMPLE_TITHE_TOKEN` | `ESCORT_PER_DIEM` | `BLOCKADE_CRISIS` | `SANCTIONED_CASH_ONLY` | Cash-only settlement; blocks deferred credit |
