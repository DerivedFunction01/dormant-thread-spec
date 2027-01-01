# MUSH-NEW-01: Skill/Mastery Progression Ladder and Guild Rank Certification State Machine

Owner ticket: `MUSH-NEW-01` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `CAST-HUMAN-01`, `TECH-TREE-01`, `assets/coverage/crafting.json`, `docs/lanes/LANE-B-RUNE-MAGIC-SPEC.md`, `docs/lanes/LANE-H-CRAFTING-EXPERIMENTATION-RECIPES.md`.

## Orthogonal Axes and Exact Member Enums

- `CraftDiscipline`: `RUNE_SCRIBE`, `FIELD_ENGINEER`, `HERBAL_ALCHEMIST`, `CARTOGRAPHER_SCOUT`
- `CertificationTier`: `UNRANKED_NOVICE`, `APPRENTICE_LICENSE`, `JOURNEYMAN_SEAL`, `MASTER_CHARTER`
- `CredentialScope`: `LOCAL_TOWN_ONLY`, `REGIONAL_GUILD`, `CROSS_POLITY_ACCEPTED`, `BLACKLISTED_INVALID`
- `ExamOutcome`: `PASSED_CLEAN`, `CONDITIONAL_PROVISIONAL`, `FAILED_GAP_FEEDBACK`, `REVOKED_MISCONDUCT`

## Illegal-Combo Guardrails

- `UNRANKED_NOVICE` cannot claim `CROSS_POLITY_ACCEPTED` `MASTER_CHARTER` contract escrows.
- `REVOKED_MISCONDUCT` cannot remain valid inside `REGIONAL_GUILD` without formal reinstatement; `CredentialScope` flips to `BLACKLISTED_INVALID`.
- Distinct disciplines and tiers MUST gate distinct job boards, fee rates, and exam requirements; flat XP levels fail the gate.

## Certification Ladder and Revocation Matrix (Anti-Collapse Baseline)

| `CraftDiscipline` | `CertificationTier` | `CredentialScope` | `ExamOutcome` | Guild Rule |
| --- | --- | --- | --- | --- |
| `RUNE_SCRIBE` | `UNRANKED_NOVICE` | `LOCAL_TOWN_ONLY` | `FAILED_GAP_FEEDBACK` | Records missing sub-skills for targeted retest |
| `FIELD_ENGINEER` | `APPRENTICE_LICENSE` | `REGIONAL_GUILD` | `CONDITIONAL_PROVISIONAL` | Scoped regional jobs with supervisor co-sign |
| `HERBAL_ALCHEMIST` | `JOURNEYMAN_SEAL` | `REGIONAL_GUILD` | `REVOKED_MISCONDUCT` | Flips scope to `BLACKLISTED_INVALID` |
| `CARTOGRAPHER_SCOUT` | `MASTER_CHARTER` | `CROSS_POLITY_ACCEPTED` | `PASSED_CLEAN` | Full cross-polity archive and tariff access |
