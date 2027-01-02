# DT-FC-HUMANOID-COVER-01: Humanoid Disguise, Leak Checks, and Robot-Reveal Reaction Matrix

Owner ticket: `DT-FC-HUMANOID-COVER-01` (P0, `systems`, `blocking`). Status: `implemented_unverified`.
Target companion lanes: `docs/lanes/LANE-J-COMBAT-STEALTH-DETECTION.md`, `docs/lanes/LANE-E-HUMAN-PERSONAS-FACTIONS.md` (Iron Outsider prose timing note).

## Disguise Integrity Checks

- Armor silhouette check: verifies worn outer shell matches local faction profile without exposed servos or actuator seams.
- Behavior cadence check: verifies gait periodicity, greeting response latency, and tool handling remain within human variance bounds.
- Cover state transitions: `INTACT_DISGUISE` -> `SUSPICION_ELEVATED` -> `COVER_BLOWN` -> `ROBOT_REVEAL` (irreversible per witness cell without memory/record wipe).

## Multi-Channel Leak Checks

| Channel | Leak Trigger | Detection Surface | Escalation Effect |
| --- | --- | --- | --- |
| Acoustic | Unshielded servo whine, metallic footstep resonance | Close-range guards, quiet interiors | Raises `SUSPICION_ELEVATED` |
| RF | Active transponder ping, unmasked telemetry burst | Scanner arrays, faction relay posts | Logs anomaly; triggers sweep |
| Thermal | Exhaust vent spike, cold-chassis mismatch in snow/hearth | IR optics, close tactile contact | Forces inspection check |
| Optical | Optic glint, seam gap, abnormal joint hyperextension | Daylight sightline, headlamp sweep | Triggers `COVER_BLOWN` check |

## `cover_blown` and `robot_reveal` Reaction Matrix

| Witness Class | `COVER_BLOWN` (Ambiguous) | `ROBOT_REVEAL` (Confirmed) |
| --- | --- | --- |
| Civilian Commoner | Distance widening, rumor seed | Flight, alarm bell, superstition spike |
| Guild / Militia Guard | Challenge halt, weapon ready | Arrest/containment protocol, backup call |
| Scholar / Artificer | Probing technical questions | Capture/study priority, faction report |
| Automated Sentinel | Secondary sensor lock | Immediate protocol classification flip |

## LANE-E Iron Outsider Timing Note

- Iron Outsider prose in `docs/lanes/LANE-E-HUMAN-PERSONAS-FACTIONS.md` must gate confirmed mechanical identity references strictly behind a `ROBOT_REVEAL` event flag so early Act 1 encounters preserve `INTACT_DISGUISE` ambiguity.
