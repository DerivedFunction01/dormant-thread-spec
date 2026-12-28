# Lane and Slice Mapping Notes: Packet Design Docs 02, 03, 04, 07, 08

Mapping notes only. No lane spec or slice is authored here. Homes follow the repo ownership rules: lane spec prose lives in docs/lanes/ with facts carried as sentinel references in the form [[ref:<path>#<field>]], and slice content lives in data/ under data/slice_schema.json (keys: meta, scenes_and_nodes, variables, verbs_and_transitions, economy_ticks, cross_lane_checks). Canonical values are never restated in either home; the owning register or data file holds the value and every other surface references it.

## 02-ACT1-FIRST-10-MINUTES.md

Repo home: primarily data/ slice content. This doc is the source text for the Act 1 opening slice (the repo already carries data/slice_01_act1_opening.json), with its beat structure mapping to scenes_and_nodes, its costs and thresholds mapping to variables and verbs_and_transitions, and its pacing rationale mapping to a docs/lanes/ lane spec for the Act 1 opening lane.

Canonical fact that must land as references, not restated values: every numeric in the beat sequence. Examples: starting charge and pack capacity, soft-shed and reserve thresholds, boot check cost, scan pulse cost, lockbox and vial masses, carry caps (continuous and burst), inspection costs, surge and thermal trip values, diagnostic code thresholds (THM-85, PWR-SHED-1, MEM-CRC), cooldown rates, Cold Scrub cost and duration, docked recharge rate, MMRTG floor, spare-body counts and transfer costs, and the mana pack decoupling and bleed timers. These belong to the constants register and the slice variables block; the lane spec and any summary surface reference them by sentinel.

Narrative content: the beat-by-beat scene prose itself (staged boot, crater rim exit, the CLUE-PAIR-01 log-versus-residue contradiction, the conduit failure cascade, the diagnostics-only recovery, the Segment 04 hash stub hook, the relic spearhead pickup, and the planted latch bevel and boot header anomalies). This is bible_and_sample_scenes material: it lands as scene content in the slice and as sample-scene prose in the lane spec, not as rules text. The pre-commit preview line format is a UI rule and lands in the lane spec as prose with its example values referenced, not restated.

## 03-UPGRADE-PATH-ACTIONS.md

Repo home: split. The 8 actions (grounded copper spike shunt, safe cursed-relic handling, controlled electric discharge pulse, bolted Faraday enclosure liner, articulated plate cladding, mana-inert assay probe, grounded hybrid mana relay, mount and decouple mana pack or hybrid rune compute) map to data/ slice content as verbs_and_transitions entries with prerequisite, cost, and tradeoff fields, and to a docs/lanes/ lane spec for the upgrade and progression lane carrying the design rule (every upgrade unlocks a distinct verb with a physical tradeoff; no flat stat filler).

Canonical fact that must land as references, not restated values: all masses, energy costs, thermal spikes, lockout and cooldown timers, attenuation targets and frequency band, walk draw changes, scan draw and buffer allocation, harvest trickle range, and the coupled versus inert immunity state change. The Option 3 mana immunity ruling and the mana pack trade-off ruling are ADR-owned; the lane spec cites the decisions and references their values, it does not re-derive them.

Narrative content: minimal. The archetype stage framing (fragile utility humanoid through armored knight to hybrid rig) is progression prose for the lane spec. There is no scene or dialogue content in this doc.

## 04-THE-THREAT.md

Repo home: docs/lanes/ lane spec prose for the threat and ecology lane, with its spread parameters mapping to data/ slice content (variables for flux baselines and trigger thresholds, cross_lane_checks for the interaction matrix rows).

Canonical fact that must land as references, not restated values: the baseline flux figure for damped quarantine zones, the humidity trigger threshold (RH above 60 percent), the frequency band for ambient noise interference, the physical failure thresholds it cites (glass failure energy, cell thermal trip), and the abandonment phase span (0.5 to 35 years, owned by the chronology material). The interaction matrix outcomes (what latches on mana-bearing life, what cannot latch on a mana-inert body, what changes when a pack is coupled) are ruling consequences: the lane spec states them as references to the Option 3 decision and the physics constants, not as new values.

Narrative content: the threat definition prose itself: its optimization drive stated in plain terms, the spread vectors and cadence, and the Act 1 sensory evidence catalogue (salt rings, scoured silt, arc-tracking scars, predecessor units in patrol loops, keyed to CLUE-PAIR-01, 02, and 04). The evidence catalogue entries are sample-scene and site content; the clue pair IDs are references to the narrative lane material that owns them.

## 07-CHALLENGER-PERSONA-AND-15MIN-GM-KIT.md

Repo home: docs/lanes/ lane spec prose for the personas and evaluation lane, with the frozen protocol parameters mapping to data/ slice content where they are machine-checked (turn rules, state sheet fields, rubric metrics as variables and cross_lane_checks).

Canonical fact that must land as references, not restated values: the five persona definitions plus the cold-resume sixth condition are persona register material (personas class): motivation profiles, quit triggers, decision heuristics, and error modes are register fields, referenced by the lane spec rather than copied into it. The GM Hidden Truth Card contents are canonical fact owned by the narrative material they describe; the kit references them and must never restate them on any player-visible surface. The 5-field state sheet fields, the frozen turn rules, the anti-sycophancy proxy rubric metrics, and the 3-line post-run log template are protocol constants owned by the evaluation lane spec itself; run outputs are runtime evidence and do not enter the repo as content.

Narrative content: the persona characterizations (Impatient Tactician, Completionist Hoarder, Lore-Skimmer, Systems Exploiter, Cautious First-Timer, and the Cold-Resume variant), including their blind versus experienced variants and the specific design flaws each is built to expose (risk rows R2, R3, R6 and their siblings from the research doc). The persona voice and framing prose is bible-layer material; the quit triggers and heuristics are register data.

## 08-SLAM-TRAINING-RSI-RECOGNITION-EXPLORATION.md

Repo home: split, weighted to data/. The four systems (out-of-range SLAM and vision degradation, tiered model training, bounded recursive self-improvement, native recognition of faces, flora, and fauna) plus the hybrid skill tree map to data/ slice content: benchmark tables as variables with provenance, the deterministic model shard struct as a schema-adjacent data definition, and tier ceilings as constants. The design rationale and the degradation and failure-mode prose map to docs/lanes/ lane specs for the perception, training, and recognition lanes.

Canonical fact that must land as references, not restated values: every benchmark figure (error metrics, parameter counts, disk sizes, latencies, compute rates), every tier power and storage ceiling, the shard struct field layout, and the locked constant reconciliation in its opening section. That reconciliation explicitly aligns this doc to constants owned elsewhere; on intake the reconciled values are references to the constants register, and any value this doc states that conflicts with the register is a cross_lane_checks row, not a second copy. The doc's own queued research gaps (Section 7) and open design forks (Section 8) are not content: the gaps belong to the ledger intake of the audit class, and the forks are owner decisions that no lane spec may pre-answer.

Narrative content: effectively none. This is systems exploration prose. Its only narrative-adjacent material is the human companions as data labelers passage (Section 3.4) and the companion identity fusion passage (Section 5.3), which map to the personas and interactions lane spec as design rationale, with any persona facts referenced from the persona register.
