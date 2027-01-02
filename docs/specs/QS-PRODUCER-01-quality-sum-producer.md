# QS-PRODUCER-01: Coverage-Cell Quality-Sum Producer Contract

Owner ticket: `QS-PRODUCER-01` (`missing_component`, `unrated` awaiting triage). Status: `implemented_unverified`.

## Producer Contract

| Input / Output | Schema | Rule |
| --- | --- | --- |
| Input: coverage cell | `cell_id`, `dimension_scores` (map of numeric values) | Every declared dimension MUST be present and finite |
| Output: quality sum | `cell_id`, `quality_sum`, `producer_version` | Deterministic sum over verified cell dimensions only |
| Missing/stale guard | `inputs_complete` (boolean) | Producer emits `null` and exits non-zero if any required dimension is missing |

## Invariants

- Quality-sum values are computed solely by the producer from live cell data; hand-edited sums are rejected during gate verification.
- Re-running the producer on unchanged inputs produces identical `quality_sum` outputs.
