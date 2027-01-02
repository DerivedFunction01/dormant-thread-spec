# BEGIN-06: Round Ledger Per-Class Addition Fields (`F11`)

Owner ticket: `BEGIN-06` (`defect`, `unrated` awaiting triage). Status: `implemented_unverified`.
Related legs: `F11` (per-round leg + register sweep leg), `L-16S` (mechanical subset), `BEGIN-02`.

## Extended Round Entry Form

| Field | Type | Meaning |
| --- | --- | --- |
| `round_id` | string | Unique round identifier (monotonic) |
| `challenged_classes` | string[] | Classes whose registers were actively challenged in this round |
| `additions_by_class` | object (`class -> string[]`) | Exact IDs added per class during this round |
| `unverified_additions` | string[] | Derived set: additions whose class is absent from `challenged_classes` |

## Invariants

- Whenever `unverified_additions` is non-empty, `F11`'s per-round leg MUST flag the unchallenged class for sweep in the next round.
- Empty rounds record `additions_by_class: {}` explicitly rather than omitting the field, preserving schema parity with `L-16S`.
