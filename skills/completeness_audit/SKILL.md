# Completeness Audit

## Purpose and when to use

- Use when the checklist completeness map must be verified against reality, as founding-gate checklist evidence and at the forced-gate rounds the loop definition declares.
- Do not use to produce or edit the map: a map whose only verifier is its producer carries its claims as unverified, and this audit is run by a challenger who did not produce the map.
- Owner role: Verifier.

## Governing rules

- Temporal contract: continuous.
- One verdict per completeness-map row. A row with no verdict stands unaudited, and no completeness claim reads over unaudited rows.
- An unmapped class blocks any completeness claim over the set; it never blocks the work itself, per `docs/loop-definition.md`.
- Judgment-class rows carry a named judge and a falsification quota; a judgment-class row missing either fails its verdict on that ground.
- Detector kinds and finding classes are owned in `enums/vocabularies.json` and in `checklists/completeness-map.md`; this skill points at those owners and restates no value from them.

## Inputs

- `checklists/completeness-map.md`, the checklists and gate checks it names, and the failure and drift rows recorded in the ledger.

## Procedure

- Rotation: the audit walks every row of the completeness map in map order, failure classes and drift rows alike, so no row escapes audit by standing late in the map.
- Stopping: the audit ends when every row carries its verdict and every unmapped class found stands recorded with its effect on the completeness claim stated.

1. **Take the map.** Read every row of `checklists/completeness-map.md` with its named detector, kind, and running place.
2. **Check each detector exists.** For each row, confirm the checklist item, gate check, or judgment detector it names exists and is the instrument the row describes.
3. **Check judgment-class rows.** For each judgment-class row, confirm a named judge and a falsification quota stand recorded for it.
4. **Check coverage.** Compare the failure and drift rows recorded in the ledger against the map: a class with ledger rows and no map row is unmapped.
5. **Record verdicts.** Record one verdict per map row as founding-gate checklist evidence, and record each unmapped class as blocking any completeness claim over the set.

## Outputs

- One verdict per completeness-map row, recorded as founding-gate checklist evidence; unmapped classes recorded as blocking any completeness claim over the set, never as blocking the work itself.

## Verification

- Recompute: every map row carries exactly one verdict, every detector named on the map resolves to an existing checklist item or gate check, and every ledger failure or drift class either maps to a row or stands recorded as unmapped.
- An audit whose verdict count does not match the map's row count, recomputed from the map itself, fails verification.

## Anti-patterns

- Auditing a map the auditor produced.
- Recording an unmapped class as blocking the work instead of the completeness claim.
- Passing a judgment-class row with no named judge or quota on record.
- Verdicts stated in a report with no checklist evidence behind them.
