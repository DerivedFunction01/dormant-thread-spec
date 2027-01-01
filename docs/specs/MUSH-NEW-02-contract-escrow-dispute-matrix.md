# MUSH-NEW-02: Adventurer/Escort/Bounty Contract Escrow, Party-Split and Default Dispute Loop

Owner ticket: `MUSH-NEW-02` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `MANA-ECON-01`, `REZERO-NEW-02`, `assets/coverage/economy.json`, `docs/lanes/LANE-C-WORLD-MOBS-ECONOMY-SPECS.md`, `docs/lanes/LANE-E-HUMAN-PERSONAS-FACTIONS.md`.

## Orthogonal Axes and Exact Member Enums

- `ContractKind`: `CARAVAN_ESCORT`, `BOUNTY_CAPTURE`, `SITE_SURVEY_COURIER`, `HAZARD_CLEARANCE`
- `EscrowState`: `POSTED_UNFUNDED`, `ESCROW_LOCKED`, `DISPUTE_FROZEN`, `SETTLED_RELEASED`
- `PartySplitRule`: `EQUAL_SHARE`, `ROLE_WEIGHTED`, `LEAD_TAKES_SURPLUS`, `CONTESTED_SPLIT`
- `FailureLiability`: `FORFEIT_DEPOSIT`, `PARTIAL_PRO_RATA`, `GUILD_ARBITRATION`, `BLACKLIST_DEFAULT`

## Illegal-Combo Guardrails

- `POSTED_UNFUNDED` cannot transition directly to `SETTLED_RELEASED` payout without escrow funding.
- `BLACKLIST_DEFAULT` cannot coexist with active equal-trust new contract posting in the same guild.
- Double-entry conservation MUST hold across every transition: `sum(splits) + guild_fee == escrow_total`.

## Contract Escrow, Split and Dispute Matrix (Anti-Collapse Baseline)

| `ContractKind` | `EscrowState` | `PartySplitRule` | `FailureLiability` | Conservation / Dispute Rule |
| --- | --- | --- | --- | --- |
| `CARAVAN_ESCORT` | `POSTED_UNFUNDED` | `EQUAL_SHARE` | `FORFEIT_DEPOSIT` | Blocks payout until escrow funding locks |
| `BOUNTY_CAPTURE` | `ESCROW_LOCKED` | `ROLE_WEIGHTED` | `PARTIAL_PRO_RATA` | Exact coin conservation across splits + fee |
| `SITE_SURVEY_COURIER` | `DISPUTE_FROZEN` | `CONTESTED_SPLIT` | `GUILD_ARBITRATION` | Freezes funds pending deterministic ruling |
| `HAZARD_CLEARANCE` | `SETTLED_RELEASED` | `LEAD_TAKES_SURPLUS` | `BLACKLIST_DEFAULT` | Default bans equal-trust posting in guild |
