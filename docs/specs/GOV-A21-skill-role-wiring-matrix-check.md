# GOV-A21: Skill-to-Role Wiring Matrix Completeness Check

Owner ticket: `GOV-A21` (`drift`, `unrated` awaiting triage). Status: `implemented_unverified`.
Target procedure: `skills/completeness_audit/SKILL.md` (Doc A section 5 wiring matrix check).
Discovered skill directories in repo: `9`.

## Wiring Matrix Verification Rule

Every registered skill MUST carry:
1. A named owner role in the skill-to-role wiring matrix.
2. At least one active running gate or audit check referencing its outputs.
3. Explicit fail-closed reporting when a skill directory exists without a matrix row or when a matrix row references a removed skill.

## Registered Skill Inventory

| Skill | Owner Role Mapping | Gate Check Status |
| --- | --- | --- |
| `combination_pricing` | Assigned via Doc A section 5 | Checked by `completeness_audit` step |
| `completeness_audit` | Assigned via Doc A section 5 | Checked by `completeness_audit` step |
| `design` | Assigned via Doc A section 5 | Checked by `completeness_audit` step |
| `dimension_challenge` | Assigned via Doc A section 5 | Checked by `completeness_audit` step |
| `representation_audit` | Assigned via Doc A section 5 | Checked by `completeness_audit` step |
| `research` | Assigned via Doc A section 5 | Checked by `completeness_audit` step |
| `review` | Assigned via Doc A section 5 | Checked by `completeness_audit` step |
| `revisit_derivation` | Assigned via Doc A section 5 | Checked by `completeness_audit` step |
| `seed_draw` | Assigned via Doc A section 5 | Checked by `completeness_audit` step |

## Invariant

- `completeness_audit` fails closed on any unregistered skill directory or orphaned wiring-matrix entry.
