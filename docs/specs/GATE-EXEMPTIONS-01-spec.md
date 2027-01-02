# GATE-EXEMPTIONS-01: Gate Scope-Exemption Reporting Contract

Owner ticket: `GATE-EXEMPTIONS-01` (`governance`, `unrated` awaiting triage). Status: `implemented_unverified`.
Source: `blind reconciliation 2027-01-01, F-15`.

## Required Exemptions Output Face

| Lint Leg | Exempted Surface | Governing Record |
| --- | --- | --- |
| `L-24` | `docs/lanes/` | Explicit exemption entry required (no comment-only exemptions) |
| `CE-09` | `ledger/verification/` | `ADR-017` |
| `L-03S` / `L-16S` | `tests/fixtures/` | Negative-fixture isolation rule |

## Invariants

- Every gate run reporting `blocking findings: 0` MUST also print its active `exemptions:` section naming each exempted surface and governing record.
- Silent or comment-only scope exemptions are disallowed; undocumented exemptions fail review.
