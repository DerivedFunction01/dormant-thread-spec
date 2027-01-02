# GRAPH-ABSENCE-01: Canonical Graph Absence Policy (`declared_absent` vs. Fail-Closed)

Owner ticket: `GRAPH-ABSENCE-01` (`form_mismatch`, `unrated` awaiting triage). Status: `implemented_unverified`.
Target companion tool: `graph/validate_graph.py`. Canonical input: `graph/storyline.json`.

## Ruling Proposal

| Surface | Missing `graph/storyline.json` Behavior | Exit Code |
| --- | --- | --- |
| Direct CLI (`python3 graph/validate_graph.py`) | Emit explicit `unverified_absent` status (never indistinguishable from valid graph pass) | Non-zero (`2`) unless `--allow-absent` explicitly set |
| Gate leg (`GATE-GRAPH` in `tools/gate/check.py`) | Fail closed on missing canonical graph during release/critic checks | Non-zero blocking finding |
| Headless test suite | Assert presence of canonical graph fixture explicitly rather than accepting `declared_absent` | Test failure when fixture is absent |

## Invariants

- Absence of `graph/storyline.json` MUST NEVER silently exit `0` as a clean pass on ungated CLI or verifier runs.
- Explicit `--allow-absent` opt-in is reserved strictly for pre-boot scaffolding checks and MUST print `ALLOWED_ABSENT_UNVERIFIED`.
