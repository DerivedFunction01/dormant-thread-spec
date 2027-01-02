# ENTITY-DOMAINS-01: Entity-Uniqueness Domain Expansion

Owner ticket: `ENTITY-DOMAINS-01` (`missing_component`, `unrated` awaiting triage). Status: `implemented_unverified`.
Cross-references: `ADR-021`, `L09-SLICES-01`, `ROUTES-TERRAIN-01`.

## Domain Coverage Matrix

| Domain | Status | Uniqueness Key |
| --- | --- | --- |
| Zones, story nodes, persona cells | Existing | Canonical ID within domain |
| Seeds, classes, epilogues | Added | `id` (strict case-sensitive unique) |
| Both asset ledgers | Added | `asset_id` / `id` across active rows |
| Routes (`assets/routes.jsonl`) | Added | `route_id` (no duplicate directional pairs) |
| Slices (`data/slices/*.json`) | Added | `slice_id` plus node IDs inside slice |
| Coverage grids & dimension registers | Added | `cell_id` / `dimension_id` within owning grid or register |

## Invariants

- Duplicate IDs within any enrolled domain fail closed with exit code non-zero and emit the colliding ID plus both file/line locations.
- Enrolling a new canonical JSON/JSONL domain registers its uniqueness key in the checker table rather than relying on ad-hoc per-file scripts.
