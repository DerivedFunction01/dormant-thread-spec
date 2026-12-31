# ADR-014: Retire legacy ledger status key and standardize priority/severity enums

## Decision

The defect ledger (`ledger/defects.jsonl`) drops the legacy `status` mirror key and adopts closed `priority` and `severity` vocabularies across `tools/gate/data/ledger-enums.json` and `enums/vocabularies.json`:

- `state_status_disagreement_exemptions` in `tools/gate/data/ledger-enums.json` is cleared (`[]`).
- `priorities` closed set: `["P0", "P1", "P2", "P3", "unrated"]`.
- `severities` closed set: `["blocking", "non_blocking", "unrated"]`.
- Required consistency rule enforced by `tools/gate/check.py` (`check_l36`):
  - Legacy `status` key is rejected on every row.
  - Missing or out-of-enum `priority` or `severity` is rejected.
  - `P0` and `P1` require `severity` = `"blocking"`.
  - `P2` and `P3` require `severity` = `"non_blocking"`.
  - `unrated` requires `severity` = `"unrated"`.
- Legacy backfill on existing 253 rows in `ledger/defects.jsonl`:
  - The 63 already-rated rows keep their existing `priority` and receive the mechanical `severity` mapping above.
  - The 190 previously unrated rows receive `"priority": "unrated"`, `"severity": "unrated"`, and `"rating_source": "backfill_unrated_legacy"` (no fabricated ratings).
- `ledger/ledger.py append` accepts optional `--priority` and `--severity` flags, defaulting to `"unrated"`.

## Basis

Batch B-3 (`GAP-BOTW-14`): zero rows in `ledger/defects.jsonl` still carried the legacy `status` key, leaving the founding exemption list obsolete. Formalizing `priority` and `severity` removes implicit unrated nulls and prevents unmapped or mismatched severity claims.

## Consequences

`check_l36` fails closed on legacy `status` keys, missing or out-of-enum `priority`/`severity`, and `priority`/`severity` mismatches. `ledger/STATUS.md` is regenerated from the backfilled `ledger/defects.jsonl`.
