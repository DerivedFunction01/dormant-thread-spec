# L09-SLICES-01: Extending `L-09` Schema Conformance to `data/slices/*.json`

Owner ticket: `L09-SLICES-01` (`missing_component`, `unrated` awaiting triage). Status: `implemented_unverified`.
Target companion schema: `data/slice_schema.json`. Covered files: `data/slices/*.json`.
Related gate legs: `L-09` (schema conformance), `L-35` (slice pin check), `L-39` (`slice_04` check).

## Scope Extension

| Surface | Schema / Rule | Expected Gate Behavior |
| --- | --- | --- |
| `assets/**` (existing `L-09`) | Canonical asset schemas | Blocking failure on schema violation |
| `data/slices/*.json` (new `L-09` scope) | `data/slice_schema.json` | Blocking failure on missing required keys, invalid enum values, or unexpected top-level fields |
| `L-35` / `L-39` overlap | Pin and `slice_04` invariants | Retained as complementary semantic legs; `L-09` covers structural conformance only |

## Invariants

- Every canonical file under `data/slices/*.json` MUST validate cleanly against `data/slice_schema.json` during `L-09`.
- Adding a new slice file under `data/slices/` automatically enrolls it in `L-09` without requiring manual allowlist updates.
- Structural failures report exact file path and JSON pointer so builders can remediate without guessing.
