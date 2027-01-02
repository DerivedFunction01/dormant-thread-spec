# CHAL-09: Staleness & Morphological Cadence Clock-Keeper Contract

Owner ticket: `CHAL-09` (`missing_component`, `unrated` awaiting triage). Status: `implemented_unverified`.
Source: `loop-shape challenge 2027-01-01, F-10`.

## Clock-Keeper Assignments

| Cadence Family | Config Source | Owning Clock-Keeper | Firing Step |
| --- | --- | --- | --- |
| Staleness cadences (10 surfaces) | `loop/config.json` | `meta_audit` | Check last-verified round/date per surface at every round open; emit rederivation ticket on expiry |
| Morphological assessment cadences (2) | `loop/config.json` | `meta_audit` | Count elapsed rounds against declared interval; convene assessment round when due |

## Invariants

- Every declared cadence entry in `loop/config.json` MUST map to a single owning clock-keeper role and firing check.
- Unfired overdue cadences record an explicit `OVERDUE` status rather than failing silently.
