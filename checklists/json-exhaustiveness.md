# JSON exhaustiveness challenge

Run per canonical JSON on its declared cadence, and over the whole set at founding. The question is never "is this file finished" in the abstract; it is which of the two the file claims to be, and whether the claim survives challenge: exhaustive, or open with a working addition path.

For each canonical JSON:

- [ ] Its completeness status is declared (`x-completeness` in its schema; in-file where the shape allows) and matches how the file is actually treated by its consumers.
- [ ] If `exhaustive_closed`: the ruling or construction that makes it complete is named. A closed file whose completeness rests on "nobody has added to it" is reclassified open on the spot.
- [ ] If `open_enumerable`: the addition sources are named (seed supplies, discovery mode, dimension challenge) and the last challenge round is within cadence. The challenger enumerates candidate additions from those sources and records each as proposed, already present, or refused with a reason.
- [ ] If `instance_rows`: the schema and admission criteria are challenged instead of the rows: what row could exist that the schema cannot express?
- [ ] If `derived_exhaustive`: the input files' statuses are current; the derivation is only as strong as its weakest input.
- [ ] Anticipation check: the schema's `x-extension` anticipated additions are compared against what the sources now suggest. Anticipated-but-still-absent items are named as candidate work or as stale anticipation to strike. Unanticipated candidate additions are recorded as findings, the highest-value output of this challenge.
- [ ] Enum check, for every closed vocabulary the file uses: values in the sources but not in the vocabulary are proposed through admission or recorded as refusals; vocabulary values used nowhere are named as candidates for removal under schema evolution.
- [ ] The challenge record lands with the file's register entry: round, challenger, candidates, outcomes. A challenge with no candidates and no evidence is a non-result, not a pass.

Founding application, named so it cannot be skipped: `assets/classes.json` is challenged against the predecessor corpus's lane set and the seed register's supplies before the founding gate closes; any lane or supply with no corresponding class is a candidate class proposed through the new-class admission act, or a recorded refusal.
