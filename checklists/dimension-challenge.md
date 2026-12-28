# Dimension-challenge checklist

Run on a class in the same dispatch as any addition to it, and on the class's declared cadence. The record lands on the class's dimension register. Outcomes use `dimension_challenge_outcome` from `enums/vocabularies.json`.

- [ ] Enumeration currency checked first: if the enumeration is past its staleness date or its re-derivation trigger has fired, the enumeration is recorded as stale and re-derived before the challenge proceeds.
- [ ] The added item placed on every dimension of the enumeration, from the item itself, or recorded as having no home on each named dimension it does not fit. Placement is per item, never narrated for a batch from intake labels.
- [ ] Existing axes re-enumerated from the class's current instances (not copied from the register's previous state).
- [ ] Existing axes re-enumerated from the class's seed rows: what dimensions do the seeds vary on that the instances do not?
- [ ] Analogous classes checked: axes in sibling classes with no counterpart here are named, one line each.
- [ ] Candidate new axes proposed, each with the seed or analogue it came from.
- [ ] Each candidate axis adopted (register updated, cross product extended) or refused with a reason recorded.
- [ ] Axis values audited: values present in seeds but absent from the register are added or refused with a reason.
- [ ] The register's challenge stamp updated: round, challenger identity, outcome per candidate.
- [ ] If no axis changed, the outcome is recorded as `axes_confirmed_unchanged` with the enumeration evidence attached. An empty challenge is a result, not an omission.
- [ ] Where the enumeration forms a morphological space and the whole-space cadence has fired: cross-consistency assessed over the whole space, and the space's size, excluded count, and consistent count recorded on the register.
