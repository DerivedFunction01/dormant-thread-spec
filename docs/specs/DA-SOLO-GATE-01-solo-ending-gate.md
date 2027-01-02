# DA-SOLO-GATE-01: `N-END-SOLO` (`E-99`) Solo-Route History Gate

Owner ticket: `DA-SOLO-GATE-01` (P1, `systems`, `blocking`). Status: `implemented_unverified`.
Cross-references: `DT-FC-TOO-EARLY-01`, `DT-FC-HUMANOID-COVER-01`, `DA-TIMING-MATRIX-01`.

## Gate Predicate

- Ending `N-END-SOLO` (`E-99`) unlocks ONLY when at least one verified solo-route history predicate evaluates true at finale evaluation:
  - `blackout_party_mode == SOLO_INTACT`, OR
  - `fc_return_state == TOO_LATE_SOLO`.
- Unqualified late-game dismissals or companion recalls without a qualifying solo-route history flag MUST NOT satisfy `E-99`.

## Evaluation Matrix

| `blackout_party_mode` | `fc_return_state` | `E-99` (`N-END-SOLO`) Eligible? | Fallback Behavior |
| --- | --- | --- | --- |
| `SOLO_INTACT` | Any | Yes | Unlock `N-END-SOLO` branch |
| Non-solo | `TOO_LATE_SOLO` | Yes | Unlock `N-END-SOLO` branch |
| Non-solo | `TOO_EARLY_UNPREPPED` | No | Keep staging/prep path active |
| Non-solo | Normal / intact party | No | Route to standard party/ending checks |

## Invariants

- Gate checks consume persistent route-history flags (never instantaneous active squad count alone) so docking companions at the finale cannot spoof `N-END-SOLO`.
- `blackout_party_mode == SOLO_INTACT` and `fc_return_state == TOO_LATE_SOLO` remain immutable once latched during the corresponding act transition.
