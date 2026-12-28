# Expansion

Expansion is gap-priced before it is written, seed-driven by default, priced in combination, and gated on dimension challenge.

## The seed register

Every seed reference is a row in the seed register: source, what it supplies, what has been extracted, what remainder is unextracted. The register has one source and one home: `assets/seeds.json`, validated against `data/schemas/seed-register.schema.json`. No lane file, plan, or round record keeps its own seed list; those surfaces reference seed rows by `seed_id`. Remainders are computed from the register, not estimated, and a seed named anywhere in the repo but absent from the register fails the gate.

Each row carries a provenance class (vocabulary: `seed_provenance_class` in `enums/vocabularies.json`: `external`, `self_generated`, `adversarially_supplied`), a required field distinct from the source's medium kind. A draw on a `self_generated` seed is recorded as one in its draw event, and self-generated material never counts toward a diversity-stretching pass or a saturation claim. Remainder claims stand as of the register's pin, with a staleness date carried on the row.

Saturation is claimed only in the split form: code-level saturation (no new properties or relations) and meaning-level saturation (no new dimensions of interpretation) reported separately, each claimed at a pin over a full diversity-stretching round whose composition stands recorded, and each carrying its staleness date. Classes with no terminal state (discovery, augmentation) stand outside saturation and exhaustion claims by construction (see `docs/lifecycle.md`); no claim of either kind is made over them.

Owner: the Manager role. Joins: the dimension registers and coverage grids (seed supplies feed both), and the draw policy below. Independent-challenge route: the JSON exhaustiveness challenge (`checklists/json-exhaustiveness.md`) run by a challenger who did not produce the register; a register whose only verifier is its producer carries its claims as unverified.

## The coverage grid

Each open class carries a coverage grid over its dimension register's axes, owned as `assets/coverage/<class_id>.json` under `data/schemas/coverage-grid.schema.json` and maintained by the World-Merger role. Empty and thin cells are the candidate work. Grid coverage and the per-cell quality sum are telemetry, computed from the round ledger by a named producer.

## What an addition must name

A proposed addition names, before dispatch:

- the grid cell or seed remainder it fills;
- the seed rows it draws on, with the extraction in structural form (the mechanism or relational pattern the source uses, with its transfer limit stated), never a surface reskin;
- for a creative dispatch, the transform it applies, from the closed `creative_transform` vocabulary in `enums/vocabularies.json`, named in advance alongside the cell and the seed;
- the dimension-challenge record for its class (below).

An addition that names none of these is not dispatched.

## The depth gate

An addition counts as substantive only when it changes the corpus's connected state:

- at least one new edge to existing content (a node, faction, flag, or place already in the corpus), and
- at least one state consequence (a flag written, a return state altered, a price or route changed).

A free-standing entry with no edges is trivial by construction and fails verification regardless of prose length. Extraction depth is the yield per draw, recorded on the draw event and scored by the verifier: new properties, new dimensions, and new relations the extraction adds, and the connectivity links it adds, with `none` an admissible recorded yield on any figure. A pass whose yield is none on every figure is a non-advancing disposition, whatever its prose volume. (Decision delta is round-substance telemetry, recorded at round close under completeness row F4; it is never a depth measure for a seed-driven pass.)

Depth compounds across passes: a later pass on the same item draws down the same seed row's remainder further, the remainder shrinks measurably in the register, and the item's maturity rises only when its yield figures rise.

## Priced in combination

A candidate's value is computed over the bundle it lands with and the corpus it lands in.

- Bridge value: a node whose edges connect two previously separate subgraphs (two ending branches, two regions, two factions) is a story node whose value derives from both sides it joins. Connectivity delta is computed on the whole graph before and after the bundle, not per item.
- Divergence is kept and differentiated, not discarded: when a branch forks, endings above all, both branches persist and each carries a declared strengths-and-weaknesses profile against the other. A branch marked dead is a defect unless a recorded ruling kills it with its reason.
- Dimension-first: the candidate space is the cross product of the dimension register's axis values, filtered by canonical constraints, and cells are selected in combination for coverage and bridge value, not filled one at a time.

Figure discipline for every combination price:

- Every figure in the price is marked computed or judgment-class. The bridge figure is judgment-class always, standing behind a named judge and a falsification quota, never presented as computed.
- No single scalar stands as a combination's price.
- Additivity is a tested property of the specific bundle, never a default: a positively valued item can lower a bundle's value, and a price that assumes otherwise has not been tested.
- A dominated set is selectable only with a recorded reason.
- The price's figures are ledger fields, fixed at pricing time; later recomputation does not rewrite them.
- An override of the recomputed dispatch order stands on the round record as a finding with its reason.
- Rule changes are never priced through this form; a change to the rules themselves is priced, if at all, as a judgment-class figure through the amendment gate.

## The dimension register and its challenge

For each open class, a dimension register enumerates the axes its instances vary on, with the values per axis. The register is owned as `assets/dimensions/<class_id>.json` under `data/schemas/dimension-register.schema.json`, maintained by the World-Merger role. The register is challenged, not merely consulted:

- Every addition to a class fires a dimension-challenge pass on that class, in the same dispatch, recorded on the register: existing axes re-enumerated from the class's instances and seed rows; candidate new axes proposed from the seeds and from analogous classes; each candidate adopted or refused with a reason.
- Placement is per item, from the item itself, never narrated for a batch from intake labels: the challenge entry places the added item on every dimension of the class's enumeration, or records it as having no home on a named dimension, and every candidate dimension the placement surfaces is adopted or refused in the same entry.
- The challenge applies to every domain on the same terms: endings, exploration, physics, interactions, civil engineering, hardware, rune magic, economy, mobility, personas, bestiary, flora, crafting, sites, combat, missions, first contact.
- A class whose register has not been challenged within its declared cadence is stale for expansion: additions to it dispatch only with the challenge attached.
- An addition landing in a round with no challenge record for its class raises the unchallenged-dimension finding (see `checklists/completeness-map.md`).
- The enumeration itself carries a staleness date or a re-derivation trigger, recorded on the register. A challenge run against an enumeration past its staleness date records the enumeration as stale and re-derives it first, before the challenge proceeds.
- Where the enumeration forms a morphological space, cross-consistency is assessed over the whole space at the cadence declared in loop config, not only over the pairs the latest addition touches; the assessment records the space's size, the excluded count, and the consistent count as they stand after it.

Owner: the World-Merger role. Joins: the class register (one register per open class it declares), the coverage grids computed from these registers, and the seed register (candidate axes come from seed supplies). Independent-challenge route: a dimension challenge run by a challenger other than the register's maintainer; a register whose only verifier is its producer carries its claims as unverified.

Specimen: first contact declares a 9-axis profile vector plus catalyst, return-state, and boundary-mode enums in its lane, yet the seeded graph's first-contact nodes exercise only a narrow slice of that space and carry none of the axis fields. Under this contract the first-contact dimension register is those axes and enums, and the unexercised combinations are the priced candidate cells.

## Seed draw policy

Drawing a new seed reference is a priced decision with a closed reason vocabulary (`enums/vocabularies.json`, `draw_reason`), recorded as a draw event in the seed register.

Draw when:

- a coverage cell is empty and no live seed remainder covers it (`empty_cell_no_remainder`);
- the remainder a class draws on is exhausted (`remainder_exhausted`);
- the discovery mode's declared cadence fires (`discovery_cadence`).

Do not draw when:

- an unextracted remainder already covers the cell (`remainder_covers_cell`);
- drawn-but-unextracted seeds stand above the declared bound (`unextracted_above_bound`);
- the class is bounded and in its closing passes (`class_closing`).

New seeds are not a substitute for extracting the ones already held.
