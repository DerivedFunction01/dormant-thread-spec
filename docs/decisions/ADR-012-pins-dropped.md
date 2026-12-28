# ADR-012: The pin apparatus is dropped; spec files arrive by sync

## Decision

The starter-pin layer is removed from this repo, whole:

- `loop/pin-manifest.json` is deleted. No manifest records a starter commit, a tree hash, or per-file hashes for the skill copies.
- The pin-bump act is struck from `docs/loop-definition.md`. No act bumps a pin, re-vendors against one, or records before-and-after pin hashes in the ledger.
- Pin verification is retired: lint row L-28 is struck from the register in `docs/generation-and-lint.md` and its check is removed from the gate. The identifier L-28 is reserved and never reused for a different check, under the removal rule in `docs/schema-evolution.md`.
- Pin fields are struck from the surfaces that carried them: the `spec_pin` block in the loop config shape, the design record's pin fields, the schedule inventory's derivation (it derives from the loop config and the schedule records alone), and the seed register schema's unused `remainder_as_of_pin` field (no register row ever carried it; remainder claims carry their staleness date alone).
- The founding gate's Pin section is struck; its one surviving item, the instance re-stamp rehearsal, stands restated under Instance discipline, because the re-stamp is the instance checker's own mechanism, not the pin layer's. Drift row D3's detector is restated to its surviving half, the out-of-repo pointer scan.

In the pin layer's place, the intake form for spec files is the sync: spec-owned files (the starter's catalogued skills and contract surfaces) arrive by the starter's sync down into the homes the sync registry entry registers, the same mechanism the other spec-synced repos carry. Repo-own files are this repo's alone. No local vendoring procedure is instituted in place of the pins. The copies standing in the tree are versioned by git like every other file; no manifest, re-stamp act, or drift audit is owed against them.

Not the pin apparatus, and untouched by this ruling: the instance checker's sentinel hashes inside `docs/instances/` (the checker's own mechanism), the generated surfaces' configuration fingerprints, the tasks index's computed hashes (the export-identity mechanism), and the analysis corpus pin block in `docs/loop-definition.md` section (b) (the corpus-identity record an analysis verdict rests on, owned by the meta-analysis instrument).

The ledger's pin records' obligations are extinguished by this act: PIN-NOTICE-2026-12-28 closes (the twelve vendored-drift items it named stand against no pin), and PIN-BUMP-2026-12-28 stands as evidence of an act executed under the retired apparatus, its record unaltered in substance.

## Basis

Owner direction: the pins are dropped; the pinning machinery does not need to stand in this repo. The intake route for spec files is the sync down from the spec starter, the same mechanism the other repos carry; no local vendoring procedure replaces the pins.

## Consequences

Every living surface that named the pin layer is cured in this act: the loop definition, the generation and lint register, the gate runner, the founding gate and round checks, the completeness map's D3 row, the canonical form's read-form declarations, the organization record, the roles place, the skills register and its ownership file, the loop ownership file, the design record, the tools manifest, the seed register schema, and the expansion contract. Earlier records that cite the pin (ADR-006, ADR-007, ADR-010, the founding merge record, the closed ledger rows) stand as the history they are; their pin statements are superseded by this record wherever they would otherwise govern a living surface.

This repo's entry in the starter's sync registry still declares the vendored form (`vendored: true`, flat destination overrides, and override consumers naming the vendored skills register). Its conversion to the sync-carried form the other repos carry is the spec seat's act; this repo's programme report asks for it and enumerates the entry language the conversion retires.
