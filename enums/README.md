# Enums

`vocabularies.json` is the single owner of every cross-cutting closed vocabulary the contract uses: class kinds, work modes, temporal modes, maturity levels, item states, reopen triggers, seed draw and no-draw reasons, seed provenance classes, dispatch sources (including the governance class), revisit kinds, dispositions, propagation dispositions, finding classes (including semantic drift), detector kinds, dimension-challenge outcomes, branch states, document types, seed source kinds, axis forms, representation forms, creative transforms, completeness statuses, coverage cell states, and draw decisions.

Two scoped exceptions, each with its own single owner. Per-class axis values are owned by that class's dimension register (`assets/dimensions/<class_id>.json`), because they are that class's data, not a contract-wide vocabulary; the settlement register's vocabularies in `docs/schema-evolution.md` are the founding example and land in the settlement register when the class is founded. JSON Schemas in `data/schemas/` mirror the enum values they constrain; the mirror is a generated copy, checked by the vocabulary-closure check against this file, which remains the owner.

Rules:

- A value used anywhere in the repo but absent from this file fails the gate.
- A vocabulary gains a value only by editing this file in the same act as the ADR or ledger ruling that motivates it.
- No document, checklist, or tool declares a local vocabulary. A tool that needs a value reads it from this file.
- Open vocabularies (free text, names, seed sources) are not listed here and are never silently treated as closed.
