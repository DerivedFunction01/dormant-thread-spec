# Loop flow

## The founding loop

```mermaid
flowchart TD
    A[Manager] --> B[Systems]
    B --> C[World-Merger]
    C --> D[Narrative]
    D --> E[Verifier]
    E -->|findings| F[Ledger]
    E -->|clean| G[Round closes]
    F --> A
    G --> A
    H[Playthrough] -.->|findings| F
    I[Sim-Harness] -.->|findings| F
```

Playthrough and Sim-Harness run on their own declared cadences and report into the ledger; they do not gate the per-round order above.

Governing surfaces: the loop definition (`docs/loop-definition.md`), the loop design record (`loop/design_record.md`), the lifecycle (`docs/lifecycle.md`), and the loop config (`loop/config.json`). The roles stand in the roles place (`docs/roles.md`); each role's cadence intent stands in its task file under `tasks/`.
