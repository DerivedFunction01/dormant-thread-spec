# Dimension Challenge

## Purpose and when to use

- Use when a content class receives an addition, and on the class's declared cadence: this skill runs the dimension-challenge pass on that class, per `checklists/dimension-challenge.md` and the dimension register contract in `docs/expansion.md`.
- Do not use to price a candidate bundle (that is `combination_pricing`), to draw seeds (that is `seed_draw`), or to verify the completeness map (that is `completeness_audit`).
- Owner role: World-Merger, for the register. Narrative proposes candidate axes.

## Governing rules

- Temporal contract: continuous.
- Every addition to a class fires this pass on that class in the same dispatch. An addition landing in a round with no challenge record for its class raises the unchallenged-dimension finding named in `checklists/completeness-map.md`.
- Placement is per item, from the item itself, never narrated for a batch from intake labels.
- Candidate outcomes use the closed vocabulary the checklist names, owned in `enums/vocabularies.json`; this skill points at that owner and restates no value from it.
- A challenge run by the register's maintainer alone carries its claims as unverified; the independent-challenge route in `docs/expansion.md` governs.

## Inputs

- The class's dimension register, its instances, its seed rows, and sibling class registers.

## Procedure

- Rotation: classes are challenged in the dispatch that adds to them, and any class whose declared cadence has fired is challenged before further additions to it dispatch without the challenge attached.
- Stopping: a pass on one class ends when every candidate carries an adopted or refused outcome with its reason and the challenge stamp is written; a pass with no candidate is a recorded result, not an omission.

1. **Check enumeration currency.** If the enumeration is past its staleness date or its re-derivation trigger has fired, record it as stale and re-derive it before proceeding.
2. **Place the item.** Place the added item on every dimension of the enumeration, from the item itself, or record it as having no home on each named dimension it does not fit.
3. **Re-enumerate existing axes.** Re-derive the axes from the class's current instances and from its seed rows, not from the register's previous state.
4. **Propose candidates.** Propose candidate new axes from the seeds and from analogous classes, naming the seed or analogue each candidate came from; audit axis values present in seeds but absent from the register.
5. **Decide each candidate.** Adopt each candidate (register updated, cross product extended) or refuse it with a reason recorded on the register.
6. **Stamp and record.** Update the register's challenge stamp (round, challenger identity, outcome per candidate) and, where the whole-space cadence has fired, record the morphological cross-consistency assessment on the register in the form `docs/expansion.md` declares.

## Outputs

- An updated dimension register with per-candidate outcomes and reasons, and the challenge stamp.

## Verification

- Recompute: every addition in the round has a challenge record for its class in that round, every candidate on the record carries an outcome and a reason, and the stamp names the round and the challenger.
- A challenge with no candidates and no enumeration evidence attached is a non-result, not a pass.

## Anti-patterns

- Batch placement narrated from intake labels instead of per-item placement.
- Copying the previous enumeration forward instead of re-deriving it from instances and seed rows.
- Refusing a candidate with no reason recorded.
- Treating an empty challenge as an omission instead of recording its outcome.
