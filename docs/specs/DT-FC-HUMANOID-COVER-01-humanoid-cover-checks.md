# DT-FC-HUMANOID-COVER-01: Humanoid Disguise, Multi-Channel Leak Checks, and Cover-Blown Transitions

Owner ticket: `DT-FC-HUMANOID-COVER-01` (P0, `systems`, `blocking`). Status: `implemented_unverified`.
Cross-references: `DT-FC-FAMILIARITY-01`, `DT-FC-TOO-EARLY-01`, `DA-SOLO-GATE-01`.

## Armor & Behavior Disguise Check Layers

| Channel | Observable Leak Source | Mitigation / Masking Gear | Threshold Trigger |
| --- | --- | --- | --- |
| Acoustic | Servo whine, relay click, unnatural step cadence | Waxed felt baffling, slow-walk gait profile | Sustained noise above quiet-room floor |
| RF | Unshielded handshake beacons, maintenance telemetry pings | Faraday cloak lining, passive-listen radio mode | Active TX burst within settlement scanner range |
| Thermal | Localized actuator hotspots, exhaust vent plume | Ceramic heat-spread poncho, duty-cycle throttling | Differential signature beyond human skin envelope |
| Optical | Rigid neck/shoulder kinematics, pupil-less visor glint | Hooded matte visor, natural sway idle routine | Close-range gaze or bright direct light check |

## `cover_blown` & `robot_revealed` Transition Rules

- Minor single-channel anomalies increment suspicion without immediately tripping `robot_revealed`.
- Simultaneous breach across two or more channels (or an unmasked close-range inspection while `acoustic`/`RF` leaks are active) latches `cover_blown = true` and escalates town posture to `robot_revealed = true` (permanent for the active settlement branch).
- On `cover_blown = true`, friendly trade dialogues switch cleanly to guarded/interrogation fallbacks; progression to Act 3 remains intact with zero soft-locks.
