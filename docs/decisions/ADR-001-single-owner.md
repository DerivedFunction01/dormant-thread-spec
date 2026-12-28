# ADR-001: Single owner per fact class, generated surfaces

## Decision

Every fact, constant, enum, and content class has exactly one writable owner in the repo. Constants and machine-consumed facts live in typed JSON under schema in `assets/`; closed vocabularies live in `enums/vocabularies.json`; the storyline graph lives in one JSON under `graph/`; the register lives in one ledger under `ledger/`. Every other surface is generated from its owner by a named tool and stamped. Prose references canonical values by sentinel and never restates them.

## Basis

The predecessor corpus held its constants under three owners with no declared precedence, its board in four formats with incompatible tallies, and its storyline flags in a sheet with no machine-readable twin. Drift between copies was the corpus's dominant defect class, and content-hash dedup was structurally blind to its dominant duplication form (same entity, edited copy, new name).

## Consequences

The citation direction reverses: generated views cite the owner, never the reverse. The gate enforces single ownership through the repo graph's owns edges, the sentinel scans, and the fingerprint stamps, per `checklists/completeness-map.md` rows D1, D2, D4, D5, and F2, F7, F10.
