# GAP-BOTW-08: Self-Contained Shrine and Micro-Challenge Puzzle Contracts

Ticket: `GAP-BOTW-08` (priority `P1`, severity `blocking`, owner `systems`, state `implemented_unverified`).
Cross-links: `BOTW-NEW-07` reset matrices under `docs/specs/` and `LANE-I` site nodes.

## Contract Schema

Every shrine or micro-challenge node declares six mandatory self-contained fields so reset, entry, and reward paths never depend on global quest state:

- `challenge_id`: stable uppercase identifier bound to a single site node in `LANE-I`.
- `entry_condition`: verifiable local physical state (switch, pressure plate, line-of-sight, or tool verb) with zero Act 1 live-human requirement.
- `core_verb_pair`: two distinct systemic interactions required for completion (for example, conductivity plus elevation, buoyancy plus counterweight, or occlusion plus acoustic decoy).
- `reset_invariant`: deterministic clean reset returning movable props, gates, and emitter states to initial positions on exit or failure without softlocking consumables.
- `failure_exit`: non-lethal escape or safe-respawn anchor guaranteeing the player can always leave mid-attempt.
- `reward_and_flag`: single atomic completion flag and bounded salvage or unlock reward recorded once per save state.

## Seeded Micro-Challenge Archetypes

1. **MC-SPILLWAY-SHUNT (Conductivity and Elevation)**: Reroute runoff energy across a dry ledge using two salvage conductors; resets gate latches on breaker trip.
2. **MC-CISTERN-TRIM (Buoyancy and Counterweight)**: Balance float valves to expose a submerged inspection hatch; drains safely to baseline when the player exits the basin.
3. **MC-RIDGE-RELAY (Occlusion and Acoustic Decoy)**: Break receiver sightlines with mobile baffles while tripping a delayed chime to clear a maintenance corridor; restores chime spring on room reset.
4. **MC-VAULT-COUNTER (Thermal and Pressure Seal)**: Vent trapped warm vapor before engaging mechanical deadbolts; prevents permanent lock-in by exposing an interior manual release latch.
5. **MC-KILN-PENDULUM (Momentum and Timing)**: Latch a suspended weight across two indexed notches without expending irreplaceable ammunition; resets pendulum cradle on miss.
6. **MC-CAIRN-MIRROR (Optics and Terrain Anchor)**: Redirect daylight onto an inactive photodiode across wind-swayed stakes; retains baseline stake anchors inside the entry zone.

## Anti-Collapse Guardrails

- No micro-challenge may require consumables that cannot be regenerated or refunded inside the site boundary.
- Completion flags must be idempotent: re-entering a solved site leaves doors unlocked without duplicating rewards.
- All six archetypes preserve strict Act 1 isolation when placed in pre-contact zones.
