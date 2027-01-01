# MUSH-NEW-05: Border Checkpoint, Transit Permit, Tariff Inspection and Contraband State Machine

Owner ticket: `MUSH-NEW-05` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `MUSH-NEW-04`, `REZERO-NEW-07`, `docs/lanes/LANE-B-RUNE-MAGIC-SPEC.md`, `docs/lanes/LANE-C-WORLD-MOBS-ECONOMY-SPECS.md`.

## Orthogonal Axes and Exact Member Enums

- `BorderPostState`: `OPEN_ROUTINE`, `HEIGHTENED_AUDIT`, `QUARANTINE_LOCK`, `MILITARY_CLOSURE`
- `DocumentStatus`: `VALID_PERMIT`, `EXPIRED_STAMP`, `FORGED_PASS`, `NONE_UNREGISTERED`
- `CargoCategory`: `APPROVED_TRADE`, `TAXED_CRYSTAL_RAW`, `RESTRICTED_PRECURSOR`, `BANNED_CONTRABAND`
- `CrossingResolution`: `CLEARED_TARIFF_PAID`, `HOLD_INSPECTION`, `SEIZURE_AND_FINE`, `DENIED_TURNBACK`

## Illegal-Combo Guardrails

- `MILITARY_CLOSURE` cannot resolve `BANNED_CONTRABAND` + `NONE_UNREGISTERED` as routine `CLEARED_TARIFF_PAID`.
- `FORGED_PASS` caught under `HEIGHTENED_AUDIT` cannot refund tariff deposits.
- `TAXED_CRYSTAL_RAW` MUST deduct exact duty rate; alternative smuggling or permit-appeal routes prevent soft-locking progression.

## Border Checkpoint Inspection Matrix (Anti-Collapse Baseline)

| `BorderPostState` | `DocumentStatus` | `CargoCategory` | `CrossingResolution` | Inspection Rule |
| --- | --- | --- | --- | --- |
| `OPEN_ROUTINE` | `VALID_PERMIT` | `TAXED_CRYSTAL_RAW` | `CLEARED_TARIFF_PAID` | Deducts exact duty rate on manifest |
| `HEIGHTENED_AUDIT` | `VALID_PERMIT` | `RESTRICTED_PRECURSOR` | `HOLD_INSPECTION` | Holds cargo even with valid permit |
| `HEIGHTENED_AUDIT` | `FORGED_PASS` | `APPROVED_TRADE` | `SEIZURE_AND_FINE` | Zero tariff deposit refund; seizure logged |
| `MILITARY_CLOSURE` | `NONE_UNREGISTERED` | `BANNED_CONTRABAND` | `DENIED_TURNBACK` | Blocks routine clearance; reroute/appeal only |
