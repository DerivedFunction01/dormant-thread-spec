# Schema evolution: when keys and dimensions appear

Contracts change by criteria, not by a producer's discretion in a round. This document states the admission criteria for new keys in a canonical data file or spec, for new values in a closed vocabulary, and for new dimensions in a class register. Every admission is an act recorded with its criterion cited.

## Admitting a new key to a canonical file or spec

A new key is admitted when all of the following hold:

1. Recurrence: the fact the key would carry appears in at least two independent places (two instances of the class, or two seed references, or one instance and one seed reference). A fact seen once is instance detail and lives in the instance, not the schema.
2. A named consumer: code, a validator, a checklist item, or the pricing machinery reads the key. A key nobody reads is prose wearing a field's clothes and is refused.
3. Not derivable: the value cannot be computed from keys already present. A derivable value is a generated view, not a key.
4. Single owner assignable: the key belongs to exactly one canonical file, and every other surface reaches it by reference.
5. Type and vocabulary statable: the key's type is declared in the schema, and if its values are closed, the vocabulary lives in `enums/vocabularies.json`.

Admission lands as: schema change, canonical file change, and the admission record citing the criterion evidence, in one act. A key appearing in data without a schema change fails the gate.

## Removing or renaming a key

A key is removed when its named consumer is gone or its fact is superseded by an ADR. Removal is the same act shape as admission, with the reference scan run first: a key with live references is migrated, never deleted under its referents.

A rename is a removal plus an admission, decided as both, with the supersession recorded so every referencing surface can be scanned for the retired identifier. A removal reserves the identifier permanently: a removed key, value, dimension, or class identifier is never reused for a different meaning. Reservation binds identifier spaces only; prose carries no marker of a removal, and the decision stands in the change record.

## Changing a meaning

A change to what an existing element means, its structure untouched, is its own change kind and the most dangerous one: it is decided as a breaking change whatever its form. It is admitted only with every carrier of the old meaning enumerated and migrated or retired in the same act, and it is recorded as a meaning change, never as an edit. A meaning change that lands as a quiet edit is the semantic-drift specimen (completeness row F12).

## Admitting a new value to a closed vocabulary

Per `enums/README.md`: the value is motivated by an ADR or ledger ruling, lands in `enums/vocabularies.json` in the same act, and is used nowhere before it is listed.

## Admitting a new dimension to a class register

A variation becomes a dimension (an axis of the class's coverage grid and cross product) when all of the following hold:

1. Independent variation: instances can differ on it independently of the existing axes. A variation fully determined by an existing axis is a value or a derived field on that axis, not a new axis.
2. Cross-instance presence: it appears, or is meaningfully absent, across multiple instances of the class or across the class's seed references. Seed references are the primary enumeration source: an axis several seeds vary on is a candidate even if current instances do not vary on it yet.
3. Pricing consequence: pricing or coverage changes when the axis is added (new cells appear, bridge or divergence value changes). An axis that changes nothing the machinery computes is annotation, not a dimension.
4. Constraint surface: the axis interacts with canonical constraints (some combinations are impossible or priced differently). An axis that combines freely with everything and constrains nothing is suspect under criterion 1.

A variation that fails criterion 1 but recurs becomes a new value on the axis it varies with. A variation that fails criterion 2 stays instance detail. Both refusals are recorded on the register with the criterion that failed, in the dimension-challenge record.

## Admitting a new content class

A new class is admitted by a ruling act that lands, together: its class register row (kind, work modes, representation form, owner role), its dimension register if it is open, its coverage grid if it is open, and its completeness-map coverage (every failure class that can occur in it names its detector for it). A class with instances but no register row fails the gate.

## Admitting a new value on a register-held axis

Axis values are owned by the class's dimension register, not the enums file (see `enums/README.md`). A new value on an existing axis is admitted when it recurs under the key criteria (recurrence across instances or seed references, with the seed citation as evidence) and is recorded in the register's challenge record. Set-valued axes (the settlement `buildings` axis is the founding case) admit values the same way: the value is an enumerable member of the set vocabulary, its consumer is the coverage and pricing machinery that reads the set, and its owner is the register. A value that only ever describes one instance is instance detail and is refused as a register value.

## Removing or renaming a dimension axis

An axis is removed when no live instance varies on it and the coverage grid recomputes without it. A rename is a removal plus an admission under the rule above: the supersession is recorded in the challenge record, every instance and cell migrates in the same act, the retired axis identifier is reserved and never reused for a different axis, and the cross product is regenerated in the same act; an axis removed from the register while instances still carry it fails schema conformance.

## How these criteria are enforced

Compatibility vocabulary (backward, forward, full, and their transitive forms) is used only where a named checker mechanically enforces it: in this repo, the instance checker's sentinel resolution over catalogued skill cores, the closed-set vocabulary checks, and the gate's lint register (the check catalog in `docs/generation-and-lint.md`). Everywhere else, including every criterion in this document that no named check enforces, the criteria stand as judgment criteria and are labeled as such wherever they are cited; a judgment recorded in compatibility vocabulary manufactures a mechanical rigor no checker produced.

## Worked contract: settlement dimensions

A settlement class illustrates the criteria. Its register's axes, each enumerable from seed references before any settlement instance is written:

- `size_tier`: camp, hamlet, village, town, city (vocabulary).
- `founding_reason`: resource site, crossing, refuge, trade post, garrison, exile (vocabulary, seed-enumerated).
- `water_source`: river, well, spring, cistern, none (vocabulary).
- `defense_form`: none, palisade, wall, garrison detachment, terrain (vocabulary).
- `economic_base`: farming, craft, trade, salvage, seed monopoly (multi-value).
- `buildings`: a set-valued axis over the building vocabulary below. A settlement is partly its building set; coverage and pricing read the set, so it is an axis, not prose.
- `external_relation`: independent, guild chartered, contested, tributary (vocabulary).

Building vocabulary (enumerated from seed references; admission of a new building type follows the key criteria above, with the seed citation as recurrence evidence): dwelling, hearth hall, granary, seed vault, mill, smithy, workshop, market stall row, inn, stable, watch post, wall segment, gate, cistern, shrine, guild house, warehouse, dock, bridge toll post, infirmary, school, archive, bath house, tannery, kiln, beacon.

This register is a contract: it names the axes, their value forms, and their admission criteria. It contains no settlement. Instances live in the class's owning data, written against these axes.
