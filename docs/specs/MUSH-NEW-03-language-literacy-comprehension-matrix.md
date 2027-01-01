# MUSH-NEW-03: Language, Literacy and Dialect Comprehension Matrix

Owner ticket: `MUSH-NEW-03` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `REZERO-NEW-08`, `assets/coverage/first_contact.json`, `docs/lanes/LANE-L-FIRST-CONTACT-SEEDBANK-CULTURE.md`, `docs/lanes/LANE-K-NARRATIVE-BRANCHES-ENDINGS.md`.

## Orthogonal Axes and Exact Member Enums

- `LanguageId`: `COMMON_TRADE`, `NORTH_BORDER_CANT`, `GUILD_TECH_CIPHER`, `OLD_LITURGICAL`
- `Modality`: `SPOKEN_COLLOQUIAL`, `WRITTEN_LEDGER`, `FORMAL_SEALED`, `GESTURE_SIGNAL`
- `FluencyBand`: `ZERO_OPAQUE`, `PIDGIN_FRAGMENTS`, `FUNCTIONAL_TRADE`, `NATIVE_NUANCE`
- `MediationMode`: `DIRECT_SELF`, `HIRED_INTERPRETER`, `BOT_DICT_LOOKUP`, `PICTOGRAPH_SKETCH`

## Illegal-Combo Guardrails

- `ZERO_OPAQUE` with `DIRECT_SELF` cannot read `FORMAL_SEALED` `OLD_LITURGICAL` clauses with zero error.
- `PICTOGRAPH_SKETCH` cannot reliably transmit dense numeric tariff exemptions without a ledger.
- Zero-cost instant `OLD_LITURGICAL` mastery without study ticks is rejected; `ZERO_OPAQUE` emits redacted/unparsed tokens.

## Language and Mediation Matrix (Anti-Collapse Baseline)

| `LanguageId` | `Modality` | `FluencyBand` | `MediationMode` | Comprehension / Cost Rule |
| --- | --- | --- | --- | --- |
| `COMMON_TRADE` | `SPOKEN_COLLOQUIAL` | `FUNCTIONAL_TRADE` | `DIRECT_SELF` | Trade parity; misses subtle sarcasm/nuance |
| `NORTH_BORDER_CANT` | `GESTURE_SIGNAL` | `PIDGIN_FRAGMENTS` | `PICTOGRAPH_SKETCH` | Basic intent only; fails numeric tariffs |
| `GUILD_TECH_CIPHER` | `WRITTEN_LEDGER` | `NATIVE_NUANCE` | `BOT_DICT_LOOKUP` | High latency lookup; accurate ledger parse |
| `OLD_LITURGICAL` | `FORMAL_SEALED` | `ZERO_OPAQUE` | `HIRED_INTERPRETER` | Recurring wage cost + loyalty distortion risk |
