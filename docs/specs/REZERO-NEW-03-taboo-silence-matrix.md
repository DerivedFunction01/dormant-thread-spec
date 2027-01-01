# REZERO-NEW-03: Non-Disclosure and Taboo-Knowledge Silence Constraints

Owner ticket: `REZERO-NEW-03` (P0, 4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `REZERO-NEW-01`, `docs/narrative_bible/actor_depth_profiles.md`, `docs/lanes/LANE-K-NARRATIVE-BRANCHES-ENDINGS.md`, `docs/lanes/LANE-L-FIRST-CONTACT-SEEDBANK-CULTURE.md`.

## Orthogonal Axes and Exact Member Enums

- `forbidden_topic`: `OFFWORLD_ORIGIN`, `FAILED_LOOP_KNOWLEDGE`, `RUNE_COLLAPSE_MECHANISM`, `PREDECESSOR_COMPLICITY`
- `disclosure_channel`: `PLAIN_DIRECT`, `ANALOGY_CIRCUMLOCUTION`, `ANON_PHYSICAL_DROP`, `SEALED_COUNCIL_EVIDENCE`
- `audience_threshold`: `SUPERSTITIOUS_VILLAGE`, `GUILD_CENSOR`, `ACADEMY_ORTHODOX`, `WATCH_QUARANTINE`
- `breach_penalty`: `DISMISSAL_AS_MAD`, `SOCIAL_EXCLUSION`, `IMPOUND_AND_SILENCE`, `MOB_PANIC_LOCKDOWN`

## Illegal-Combo Guardrails

- `ANON_PHYSICAL_DROP` cannot trigger direct personal `DISMISSAL_AS_MAD` unless a sender forensic trace links back to the bot.
- `SEALED_COUNCIL_EVIDENCE` cannot address `SUPERSTITIOUS_VILLAGE` directly without an institutional intermediary.
- Unrestricted Act 1/2 offworld confession via `PLAIN_DIRECT` MUST transition to a concrete lockdown/impound penalty state rather than flavor text.

## Taboo Disclosure and Penalty Matrix (Anti-Collapse Baseline)

| `forbidden_topic` | `disclosure_channel` | `audience_threshold` | `breach_penalty` | State Transition |
| --- | --- | --- | --- | --- |
| `OFFWORLD_ORIGIN` | `PLAIN_DIRECT` | `SUPERSTITIOUS_VILLAGE` | `MOB_PANIC_LOCKDOWN` | Zone alert + immediate quarantine lock |
| `FAILED_LOOP_KNOWLEDGE` | `ANALOGY_CIRCUMLOCUTION` | `ACADEMY_ORTHODOX` | `DISMISSAL_AS_MAD` | Credibility dip; plot remains open |
| `RUNE_COLLAPSE_MECHANISM` | `ANON_PHYSICAL_DROP` | `WATCH_QUARANTINE` | `SOCIAL_EXCLUSION` | Trace check required before personal blame |
| `PREDECESSOR_COMPLICITY` | `SEALED_COUNCIL_EVIDENCE` | `GUILD_CENSOR` | `IMPOUND_AND_SILENCE` | Confiscated pending external corroboration |
