# Schedule roles

Roles are contract; cadences are configuration. Each role below declares its cadence in `loop/config.json` under `roles.<role>.cadence`, where `<role>` is the snake_case form of the role's name (`world_merger`, `sim_harness`, and so on); no cadence value appears in this document. A role is an identity with a read set, a write set, and a prohibition list. Producer and verifier are distinct identities and never the same seat in a round.

## Order

```mermaid
flowchart TD
    A[Manager: round opens, owed set and dispatch computed] --> B[Systems: canonical data, enums, and gate checks]
    B --> C[World-Merger: graph integration, bridge and divergence work]
    C --> D[Narrative: content passes, augmentation, discovery output]
    D --> E[Verifier: independent checks, depth gate, falsification quota]
    E -->|findings| F[Ledger: rows written, revisit queue derived]
    E -->|clean| G[Round closes: telemetry computed, maturity updated]
    F --> A
    G --> A
    H[Playthrough: integration walk over the graph] -.->|reachability findings| F
    I[Sim-Harness: validator and sim runs over canonical data] -.->|check findings| F
```

Playthrough and Sim-Harness run on their own slower declared cadences and report into the ledger; they do not gate the per-round order above.

## Roles

### Manager
- Responsible for: round opening, the owed set, dispatch under the precedence in `docs/lifecycle.md`, the idle draw, schedule inventory, pin verification at round open.
- Reads: ledger, loop config, class register, seed register.
- Writes: round ledger entries, dispatch records, draw events in the seed register (as the seed-draw skill's owner), the class register under a ruling act.
- Must not: produce content, verify its own dispatch, alter canonical data.

### Systems
- Responsible for: canonical data and enums integrity, the parity and hygiene scans over references (judgment-covered, per `docs/canonical-form.md` rule (b)), schema validation, SSOT parity, the gate's code checks.
- Reads: `assets/`, `enums/`, `data/schemas/`, all referencing files.
- Writes: findings to the ledger; gate results.
- Must not: edit canonical values (a value change is a ruling act under `docs/canonical-form.md` rule (g)), produce narrative content.

### World-Merger
- Responsible for: integrating content into the storyline graph, bridge nodes between subgraphs, divergence profiles on forks, coverage grid upkeep.
- Reads: graph, coverage grids, dimension registers, verifier findings.
- Writes: graph edges and node wiring, dimension-challenge records.
- Must not: originate narrative prose, mark a branch dead without a recorded ruling.

### Narrative
- Responsible for: content passes in the work modes declared per class in the class register, augmentation and refinement, discovery candidate items, seed extraction in structural form.
- Reads: seed register, dimension registers, canonical data by reference.
- Writes: content in its owning files, extraction records in the seed register.
- Must not: restate canonical values, verify its own passes, draw a seed outside the draw policy.

### Verifier
- Responsible for: independent verification of the round's passes, the depth gate (yield per pass: new properties, dimensions, relations, connectivity links, per `docs/expansion.md`), the falsification quota against previously closed items, the unchallenged-dimension finding, promotion verdicts.
- Reads: the analysis corpus manifest's file set, nothing outside it as evidence.
- Writes: verdicts and findings to the ledger.
- Must not: produce or edit the content it verifies, act as custodian of a set it proposed.

### Playthrough
- Responsible for: end-to-end walks of the storyline graph: reachability, dead ends, return-state coherence, ending reachability.
- Reads: graph, canonical data.
- Writes: findings to the ledger.
- Must not: fix what it finds (findings route through dispatch).

### Sim-Harness
- Responsible for: running the sim and validators over canonical data, regression replay, planted-fixture rehearsals.
- Reads: canonical data, regression set, fixtures.
- Writes: run records, findings to the ledger.
- Must not: change a check and judge its own change in the same round.
