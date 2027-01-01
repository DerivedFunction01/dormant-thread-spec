# REZERO-NEW-02: Underpowered-Protagonist Leverage, Favors and Bilateral Debt Ledger

Owner ticket: `REZERO-NEW-02` (P0, 4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `MANA-ECON-01`, `assets/coverage/economy.json`, `docs/lanes/LANE-C-WORLD-MOBS-ECONOMY-SPECS.md`, `docs/lanes/LANE-E-HUMAN-PERSONAS-FACTIONS.md`.

## Orthogonal Axes and Exact Member Enums

- `leverage_instrument`: `SURVIVAL_FAVOR`, `IMPOUND_COLLATERAL`, `BLACK_BOX_SECRET`, `CHARTER_CO_SIGN`
- `power_asymmetry_band`: `BOT_HELPLESS`, `MUTUAL_DEPENDENCE`, `FACTIONS_OUTGUNNED`, `INSTITUTIONAL_MONOPOLY`
- `settlement_term`: `IMMEDIATE_BARTER`, `DEFERRED_PROMISSORY`, `CONDITIONAL_ESCORT`, `THREE_PARTY_SWAP`
- `default_consequence`: `TRUST_LOSS_ONLY`, `ACCOUNT_FREEZE`, `BOUNTY_OR_SEIZURE`, `RIVAL_COALITION_FLIP`

## Illegal-Combo Guardrails

- `BOT_HELPLESS` cannot enforce `BOUNTY_OR_SEIZURE` against `INSTITUTIONAL_MONOPOLY` via `SURVIVAL_FAVOR` alone.
- `IMMEDIATE_BARTER` cannot leave an active `DEFERRED_PROMISSORY` default timer open on the same contract ID.
- Distinct `(leverage_instrument, power_asymmetry_band, settlement_term)` triples MUST yield distinct collateral locks, expiry ticks, and default penalties; flat favor points fail validation.

## Bilateral Debt and Default Enforcement Matrix (Anti-Collapse Baseline)

| `leverage_instrument` | `power_asymmetry_band` | `settlement_term` | `default_consequence` | Downstream Ledger Effect |
| --- | --- | --- | --- | --- |
| `SURVIVAL_FAVOR` | `BOT_HELPLESS` | `IMMEDIATE_BARTER` | `TRUST_LOSS_ONLY` | Local favor deficit; zero seizure authority |
| `IMPOUND_COLLATERAL` | `INSTITUTIONAL_MONOPOLY` | `DEFERRED_PROMISSORY` | `ACCOUNT_FREEZE` | Escrow lock + LANE-E trade freeze |
| `BLACK_BOX_SECRET` | `MUTUAL_DEPENDENCE` | `CONDITIONAL_ESCORT` | `BOUNTY_OR_SEIZURE` | Escort breach triggers timed bounty notice |
| `CHARTER_CO_SIGN` | `FACTIONS_OUTGUNNED` | `THREE_PARTY_SWAP` | `RIVAL_COALITION_FLIP` | Updates both creditor and rival standing flags |
