# ADR-002: Protagonist body form is bipedal humanoid

## Decision

The player Prime Body is a bipedal humanoid: two articulated arms, progressing to an armored knight silhouette so it can look and pass as human from Act 2 onward. At minute zero it is mana-inert. Quadrupeds are valid only as separate auxiliary bots or drones, never as the Prime Body. The canonical value lives in `assets/protagonist.json`; `quadruped` within Prime Body scope is a superseded-term pair declared in that file and scanned for everywhere else.

## Basis

Owner ruling, restated in the predecessor corpus's starting-body one-pager (2026-12-26), which locked the humanoid form, named quadruped player-body text as superseded drift, and flagged the drift lines by file and line in three lane specs. The scrub never landed on the executing faces: the storyline graph's opening node still woke a quadruped, both validator copies carried the drift, and the staged corpus contained no occurrence of the canonical term. A prose ruling with no downstream obligation and no check is the failure this ADR's enforcement exists to close.

## Consequences

The one-pager enters this repo as this ADR, a decision record, not as a living spec. The graph seed and every lane face are checked against the canonical file by the superseded-term scan (completeness map, D7). Any future change to the body form lands as a change to `assets/protagonist.json` plus an ADR superseding this one, in the same act.
