# Loop definition

The loop and its scheduling are defined before any content work, because every reviewing instrument downstream (meta-analysis, challenger, review skills) can only catch what its checklist and its analysis corpus define. An undefined checklist makes those instruments miss in the same places forever.

No round runs until the design record closes under the loop design acts and the definition artefacts below exist in this repo. None of them may be prose-only.

## (a) Checklist completeness map

`checklists/completeness-map.md`. Every failure class and every drift row maps to exactly one named detecting instrument: a checklist item decidable from named evidence (in the correction loop's evidence forms) with a closed outcome vocabulary, a code check in the gate, or a judgment detector. A class whose only detector is unstructured judgment is recorded as judgment-class with a named judge and a falsification quota, never left implicit. An unmapped class blocks any completeness claim over the set; it never blocks the work itself. A class discovered by an incident takes a register row immediately and a map row at the next forced-gate round.

Gap-spec records live in the loop folder and carry, as fields: the gap, its class, its disposition, and `dispatch_row_id`. An adopted or routed gap-spec auto-creates its dispatch row in the same act and cannot close without the row ID (round checks: `checklists/round-checks.md`).

## (b) Analysis corpus manifest and pin block

The exact file set the meta-analysis, challenger, and review passes read (code modules, canonical data, checklists, ledger), enumerated in the loop config at the pin. An analysis run over an unenumerated corpus is not evidence. Corpus changes are pin-class acts.

Every analysis verdict rests on a pin block for the corpus it read, recorded with the verdict: the corpus's identity, its commit, its tree hash, a per-file manifest, and its enumeration count. Material outside the enumeration is not evidence for any claim in the pass. The pin is recomputed against the corpus actually read before the verdict issues; a corpus that drifted after its pin was recorded makes the affected claims untested, not standing, and a claim tested against an unpinned corpus stands untested with that reason. Surfaces with no file form enter the pin as dated captures, or the record names the surface classes standing outside the pin and every claim resting on them is weakened accordingly on its face. The loop config's `analysis_corpus_manifest` carries the pin block's fields (corpus identity, commit, tree hash, per-file manifest, enumeration count, non-file surfaces), not a bare file list.

## (c) Seed draw policy

`docs/expansion.md`. Draw and do-not-draw conditions with a closed reason vocabulary; every draw is a recorded event in the seed register.

## (d) Scheduling definition

Dispatch precedence, tick cadences per role, and the anti-starvation bound, all declared in `loop/config.json` (shape: `loop/config.example.json`). Roles are contract in the roles place (`docs/roles.md`) and their order in the loop-flow place (`docs/loop-flow.md`); cadences are configuration and are not hardcoded in any contract document. A schedule that exists only as prose in a plan is the old corpus's failure repeated.

The recurring governance acts these contracts create (dimension challenges, completeness-map upkeep, re-pins and their propagation acts, regeneration checks) are dispatched work in the governance dispatch class (`governance` in `enums/vocabularies.json`, `dispatch_source`), with capacity reserved for that class in the loop config's dispatch declaration. An obligation with no dispatch class and no reserved capacity is recorded as an unstaffed intention, not landed as an obligation.

The active dispatch register is the board surface owned by the board tool (see `tools/manifest.json`); the predecessor challenge log stands read-only in `archive/` and is never a working register. Convergence bounds bind dispatch: a lane under a declared freeze stays frozen and is never reopened or iterated until the active promotion gate clears, pass caps and freeze states are read from the board and the instance declarations at dispatch time and restated nowhere, and a dispatch candidate with a circular precondition is refused.

## The pin manifest and the schedule inventory

The pin manifest lives at `loop/pin-manifest.json` and carries, as fields a checker reads: the starter commit, the tree hash, the pinned-at stamp, and a per-file SHA-256 entry for every skill file the loop may read (core, checklists, gap-spec, memory, telemetry, templates, examples). The schedule inventory is generated from the manifest and the loop config (register: `docs/generation-and-lint.md`): every recurring task, the pin it runs under, and its ledger mapping; a task whose pin differs from the repo's current pin lists as stale in the inventory.

A pin bump is one act: bump the commit, re-vendor, re-run the instance checker against the new pin's example and account for every new declare entry (operating-cost measure, tick cadence, effort bound), and record the upgrade in the ledger with before and after hashes. A bump that skips the re-stamp fails the act.

A pin bump, a core sync, or a vocabulary supersession also fires the propagation act in the same act: it enumerates everything stamped against the old state (instance declarations, saturation and exhaustion claims, completeness-map rows citing the old corpus, prices computed against the old set) and records each as re-derived, stale, or retired (vocabulary: `propagation_disposition` in `enums/vocabularies.json`). The owning register's keeper performs the enumeration in that register's form. A claim left stamped against a superseded state with no recorded disposition stands as stale on its register's face, never as silently current.

## The rehearsal proves the definitions

Before round one, the rehearsal runs on fixture items end to end and must show, as executed output rather than narration:

- a planted drift fixture of the protagonist-body class caught by its mapped detector;
- a fixture round that draws a seed under the policy and refuses a seed under the policy, with both draw events recorded;
- a fixture augmentation pass refused by the depth gate, with the fixture's yield recorded as none on every figure (new properties, new dimensions, new relations, connectivity links) and the substantive test in `docs/expansion.md` (edges plus state consequences) named as the refusing test;
- a fixture addition refused for an unchallenged dimension register;
- the dormant-shaped probe rounds named in the founding gate, each caught by its mapped detector;
- a rollback rehearsal, executed and recorded.
