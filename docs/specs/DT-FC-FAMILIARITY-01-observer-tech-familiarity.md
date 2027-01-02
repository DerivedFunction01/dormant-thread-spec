# DT-FC-FAMILIARITY-01: Observer Tech Familiarity and Golem Misclassification Rules

Owner ticket: `DT-FC-FAMILIARITY-01` (P1, `narrative`, `blocking`). Status: `implemented_unverified`.
Target companion lane: `docs/lanes/LANE-E-HUMAN-PERSONAS-FACTIONS.md`.
Cross-references: `DT-FC-HUMANOID-COVER-01`, `DT-SUMMON-SQUAD-CAP-01`, `DT-SUMMON-VM-OPCODES-01`.

## Core Rule Fields

- `observer_tech_familiarity`: `FOLK_SUPERSTITIOUS`, `GUILD_PRACTICAL`, `ARTIFICER_SCHOLAR`, `ANCIENT_ARCHIVE_KEEPER`.
- `familiar_golem_misclassification`: boolean flag controlling whether an observer interprets an unfamiliar autonomous construct as a known guild/artificer golem rather than an alien machine.

## Classification Matrix: Locally Built Golems vs. Electronic Drones

| Observed Entity | `FOLK_SUPERSTITIOUS` | `GUILD_PRACTICAL` | `ARTIFICER_SCHOLAR` | Reaction / Cover Effect |
| --- | --- | --- | --- | --- |
| Limestone/Basalt Golem (`20-500 kg`) | `familiar_golem_misclassification=true` (summoner construct) | `familiar_golem_misclassification=true` (licensed artificer work) | Inspects rune trace quality; notices unusual efficiency | Plausible artificer/summoner cover preserved |
| Mana-Inert Electronic Drone (`<5-15 kg`) | Unfamiliar anomaly / heresy alarm | Suspicious contraband / spyware report | Immediate anomaly escalation (no mana signature) | Breaks golem cover; triggers investigation/alarm |

## Invariants

- Medieval locals have an established mental model for rune-bound golems, providing plausible cover for stone/ceramic constructs.
- Silent, mana-inert electronic drones lack a local mental model and MUST NOT inherit `familiar_golem_misclassification=true` cover.
- `DT-FC-HUMANOID-COVER-01` `ROBOT_REVEAL` flags override misclassification permanently for witnesses present at reveal.
