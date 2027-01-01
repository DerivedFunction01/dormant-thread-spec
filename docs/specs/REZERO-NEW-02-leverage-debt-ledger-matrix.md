# REZERO-NEW-02: Underpowered-Protagonist Leverage, Favors and Bilateral Debt Ledger

Owner ticket: `REZERO-NEW-02` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Priority: `P0` (`blocking`, wave 1). Seed: `Re:Zero`. Dependencies: `MANA-ECON-01`.
Anchors: `docs/lanes/LANE-C-WORLD-MOBS-ECONOMY-SPECS.md:1266`, `docs/lanes/LANE-E-HUMAN-PERSONAS-FACTIONS.md:1537`, `assets/coverage/economy.json:1`.
Lanes: `systems`, `world_merger`.

## Orthogonal Axes and Exact Member Enums

- `leverage_instrument`: `SURVIVAL_FAVOR`, `IMPOUND_COLLATERAL`, `BLACK_BOX_SECRET`, `CHARTER_CO_SIGN`
- `power_asymmetry_band`: `BOT_HELPLESS`, `MUTUAL_DEPENDENCE`, `FACTIONS_OUTGUNNED`, `INSTITUTIONAL_MONOPOLY`
- `settlement_term`: `IMMEDIATE_BARTER`, `DEFERRED_PROMISSORY`, `CONDITIONAL_ESCORT`, `THREE_PARTY_SWAP`
- `default_consequence`: `TRUST_LOSS_ONLY`, `ACCOUNT_FREEZE`, `BOUNTY_OR_SEIZURE`, `RIVAL_COALITION_FLIP`

## Bilateral Debt Ledger Schema Contract

Each active bilateral debt entry tracks:

- `contract_id`: unique contract identifier (non-empty string)
- `creditor_id`: issuing faction or actor ID
- `debtor_id`: obligated faction or actor ID
- `leverage_instrument`: enum value from `leverage_instrument`
- `power_asymmetry_band`: enum value from `power_asymmetry_band`
- `settlement_term`: enum value from `settlement_term`
- `collateral_lock_units`: non-negative numeric collateral lock (distinct per triple)
- `maturity_tick`: non-negative integer tick deadline (`0` for `IMMEDIATE_BARTER`)
- `default_consequence`: enum value from `default_consequence`
- `linked_rival_faction_id`: optional faction ID required when `settlement_term == THREE_PARTY_SWAP` or `default_consequence == RIVAL_COALITION_FLIP`
- `active_default_timer`: boolean (must be `false` for `IMMEDIATE_BARTER`)

## Cross-Effects

- `leverage_instrument x power_asymmetry_band` bounds which `settlement_term` clauses an NPC faction accepts.
- `DEFERRED_PROMISSORY` paired with `INSTITUTIONAL_MONOPOLY` escalates unpaid debt from `TRUST_LOSS_ONLY` to `ACCOUNT_FREEZE` or `BOUNTY_OR_SEIZURE`.
- `THREE_PARTY_SWAP` couples bilateral ledger entries across two distinct `TOWN`/`GUILD` ledgers so defaulting flips rival coalitions (`RIVAL_COALITION_FLIP`).

## Illegal-Combo Guardrails

- `BOT_HELPLESS` cannot enforce `BOUNTY_OR_SEIZURE` against `INSTITUTIONAL_MONOPOLY` via `SURVIVAL_FAVOR` alone.
- `IMMEDIATE_BARTER` cannot leave an active `DEFERRED_PROMISSORY` default timer open on the same `contract_id`.

## Bilateral Bargaining Matrix (Anti-Collapse Baseline)

| `leverage_instrument` | `power_asymmetry_band` | `settlement_term` | `collateral_lock_units` | `maturity_tick` offset | Required `default_consequence` | Downstream Ledger Effect |
| --- | --- | --- | --- | --- | --- | --- |
| `SURVIVAL_FAVOR` | `BOT_HELPLESS` | `IMMEDIATE_BARTER` | `0` | `0` | `TRUST_LOSS_ONLY` | Instant close; zero open default timer |
| `SURVIVAL_FAVOR` | `MUTUAL_DEPENDENCE` | `CONDITIONAL_ESCORT` | `15` | `12` | `TRUST_LOSS_ONLY` | Escort window expires; standing drop with creditor |
| `IMPOUND_COLLATERAL` | `INSTITUTIONAL_MONOPOLY` | `DEFERRED_PROMISSORY` | `120` | `24` | `ACCOUNT_FREEZE` | Freezes debtor credit and triggers price freeze in `LANE-E` |
| `IMPOUND_COLLATERAL` | `FACTIONS_OUTGUNNED` | `DEFERRED_PROMISSORY` | `85` | `18` | `BOUNTY_OR_SEIZURE` | Seizes impounded gear or issues recovery bounty |
| `BLACK_BOX_SECRET` | `MUTUAL_DEPENDENCE` | `CONDITIONAL_ESCORT` | `40` | `16` | `TRUST_LOSS_ONLY` | Disclosure risk degrades witness trust vector |
| `BLACK_BOX_SECRET` | `INSTITUTIONAL_MONOPOLY` | `DEFERRED_PROMISSORY` | `200` | `30` | `BOUNTY_OR_SEIZURE` | Escalated monopoly enforcement plus seizure order |
| `CHARTER_CO_SIGN` | `MUTUAL_DEPENDENCE` | `THREE_PARTY_SWAP` | `60` | `20` | `RIVAL_COALITION_FLIP` | Updates both creditor and rival standing flags across two ledgers |
| `CHARTER_CO_SIGN` | `FACTIONS_OUTGUNNED` | `THREE_PARTY_SWAP` | `95` | `28` | `RIVAL_COALITION_FLIP` | Breaks co-sign charter and shifts coalition alignment |

## Anti-Collapse Rule

Distinct `(leverage_instrument, power_asymmetry_band, settlement_term)` triples must yield numerically distinct `collateral_lock_units`, `maturity_tick` offsets, and `default_consequence` penalties; universal flat favor points fail the gate.

## Acceptance Criteria and Pre-Code Verification Checks

- Bilateral debt ledger tracks creditor, debtor, instrument, maturity tick, and default consequence.
- Cross-faction defaults trigger downstream price freezes or coalition flips in `LANE-E`.
- Anti-shallow gate: default simulation under `BOT_HELPLESS` vs `MUTUAL_DEPENDENCE` produces distinct enforcement outputs.
- Schema check verifies all 4 enum axes and non-negative settlement terms (`collateral_lock_units >= 0`, `maturity_tick >= 0`).
- Default test confirms `RIVAL_COALITION_FLIP` updates both creditor and rival standing flags.
