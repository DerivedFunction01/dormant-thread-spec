# Actor Depth Profiles (Headless Light-Novel Standard)

Pure text and system actor profiles aligned to the nine canonical zones in assets/zones.jsonl. No visual or audio credit is assumed. Each zone defines one autonomous local role with an off-screen goal, an internal contradiction, and an explicit memory-pruning stake.

## ZONE_0_CRATER

Role: Salvage Marker.
Off-screen goal: Re-stake the rim cairns after every thaw so passing haulers do not lose their bearings in the ash basin.
Actor contradiction: Warns strangers away from the scorched floor while returning alone each month to pry loose intact copper fasteners.
Memory-pruning stake: Discarding early rim survey logs erases the safe footing line and leaves the actor unable to verify whether the crater slope has shifted.

## ZONE_1_APPROACH

Role: Gatekeeper Apprentice.
Off-screen goal: Copy the cracked lintel tallies before winter moisture lifts the remaining chalk lines from the stone.
Actor contradiction: Enforces the curfew strictly for outsiders yet leaves the western shutter unlatched for a cousin who carries contraband salt.
Memory-pruning stake: Pruning the apprentice's prior tally notes severs the only proof that the road tax was raised twice in one season.

## ZONE_2

Role: Quarry Clerk.
Off-screen goal: Balance the iron-gall ledger before the council audit so the kiln crew keeps their grain stipend through the dry autumn.
Actor contradiction: Protects the crew from fines by entering penciled zeros that quietly shift the shortfall onto the upstream water wardens.
Memory-pruning stake: Forgetting the clerk's hand-corrected entries removes the player's quiet negotiation leverage prior to the council vote.

## ZONE_3

Role: Sluice Foreman.
Off-screen goal: Keep the cracked clay seal tabs in circulation long enough to finish one last emergency patch on the lower flume.
Actor contradiction: Preaches reverence for the aqueduct charter while carrying a spare key ring stamped with the workshop mark found on pried seals.
Memory-pruning stake: Dropping the foreman's seal comparison prevents proving the breach was intentional rather than seasonal wear.

## ZONE_4

Role: Conduit Mason.
Off-screen goal: Clear mineral crust from the unglazed ceramic sleeves so the cooling channel holds pressure through the solstice load.
Actor contradiction: Dismisses old pioneer myths as superstition yet preserves a fragment of chalked arithmetic inside his dry tool roll.
Memory-pruning stake: Pruning the mason's truncated division deletes the Wh heat-loss baseline needed to price late-game power allocations.

## ZONE_5

Role: Relay Runner.
Off-screen goal: Deliver sealed brass canisters between ridge cairns before dusk so the valley markets stay synchronized on grain prices.
Actor contradiction: Swears never to open a canister in transit yet weighs every cylinder in his palm to guess which rumors are worth hoarding.
Memory-pruning stake: Losing the runner's cadence record erases the timing discrepancy that exposes an unlogged mid-route courier swap.

## ZONE_6

Role: Archive Binder.
Off-screen goal: Re-sew frayed linen spines using unbleached twine before damp rot reaches the pioneer inventory indexes.
Actor contradiction: Claims neutrality among the town factions while quietly shelving unfavorable land deeds behind broken hinge boards.
Memory-pruning stake: Pruning the binder's shelf index eliminates cross-references between early charter grants and current boundary disputes.

## ZONE_7A_APPROACH

Role: Ridge Outrider.
Off-screen goal: Mark wind-scoured scree drops before pack trains commit to the upper switchbacks.
Actor contradiction: Tells travelers the caldera approach is abandoned yet repairs the stone windbreak every spring for someone who has not returned.
Memory-pruning stake: Forgetting the outrider's spring repair timestamps removes evidence that an earlier survey party descended without reporting back.

## ZONE_7B_CALDERA

Role: Final Watch Keeper.
Off-screen goal: Maintain the last dry tally board documenting thermal vent intervals so no crew steps onto unstable crust unwarned.
Actor contradiction: Insists the thread should stay dormant forever while leaving clean chalk beside the board for whoever arrives next.
Memory-pruning stake: Pruning the keeper's vent interval sequence removes the final numeric margin separating an intact extraction from irreversible loss.

## Low-Noise Subtext, Multi-Turn Dialogue, and Ranked Contextual Barks (`GAP-FRIR-09`)

The JSON block below provides pass-1 deterministic subtext, three-turn dialogue, and ranked contextual barks for all 15 canonical named personas from `docs/lanes/LANE-E-HUMAN-PERSONAS-FACTIONS.md` (11 CORE, 4 OPT, zero runtime LLM).

- `SBD-01`: All 15 entries use exact canonical persona identifiers and respect `ACT_2_PLUS_SAPIENT` gating.
- `SBD-02`: Every persona separates surface register from withheld `subtext_tension` with three sequential dialogue turns (`turn_1_opening`, `turn_2_probe`, `turn_3_subtext_reveal`).
- `SBD-03`: Contextual barks are strictly ranked `1..3` by trigger priority to prevent high-noise repetition in headless text output.
- `SBD-04`: Zero em dashes, en dashes, middots, or table pipes appear in prose lines.

```json
{
  "schema_version": "1.0.0",
  "source_ticket": "GAP-FRIR-09",
  "canonical_source": "docs/lanes/LANE-E-HUMAN-PERSONAS-FACTIONS.md",
  "pass_id": "pass-1",
  "act_envelope": "ACT_2_PLUS_SAPIENT",
  "personas": [
    {
      "persona_id": "NPC_BRAMWELL_HOLT",
      "name": "Bramwell Holt",
      "role": "Skeptical Guild Master",
      "tier": "CORE",
      "subtext_tension": "Cites guild assay standards to hide anxiety over missing brass lock weights and shrinking margins.",
      "multi_turn_dialogue": {
        "turn_1_opening": "Weigh it twice on the guild beam before you ask me to sign a tally.",
        "turn_2_probe": "Standards keep the furnace lit. People forget how fast a short ounce empties a town.",
        "turn_3_subtext_reveal": "If the lock weight walked out under Maren's cloak, I need proof before the council asks why I stayed quiet."
      },
      "ranked_contextual_barks": [
        {
          "rank": 1,
          "trigger": "ledger_discrepancy_detected",
          "line": "Keep your thumb off the counterweight."
        },
        {
          "rank": 2,
          "trigger": "guild_audit_active",
          "line": "Assay slips go in the iron box, nowhere else."
        },
        {
          "rank": 3,
          "trigger": "idle_workshop",
          "line": "Good brass holds its edge longer than promises."
        }
      ]
    },
    {
      "persona_id": "NPC_SERA_VENN",
      "name": "Sera Venn",
      "role": "Pragmatic Frontier Scavenger and Scout",
      "tier": "CORE",
      "subtext_tension": "Plays down danger to protect salvage routes while quietly rationing heat credits for Toma.",
      "multi_turn_dialogue": {
        "turn_1_opening": "Dry boots, light pack, one exit planned before you touch a hinge.",
        "turn_2_probe": "Folks who talk loud about the frontier usually leave their pack weight in someone else's ledger.",
        "turn_3_subtext_reveal": "Leave the slag heat share under Toma's mark. He can read the draft numbers better than I can."
      },
      "ranked_contextual_barks": [
        {
          "rank": 1,
          "trigger": "storm_front_inbound",
          "line": "Check the leeward ridge before the dust turns."
        },
        {
          "rank": 2,
          "trigger": "salvage_low_battery",
          "line": "Never burn the last cell just to prove a door opens."
        },
        {
          "rank": 3,
          "trigger": "idle_outpost",
          "line": "Wind shifted south. Good time to mend straps."
        }
      ]
    },
    {
      "persona_id": "NPC_LYREN_ORLOV",
      "name": "Master Lyren Orlov",
      "role": "Academy Circle-Theorist",
      "tier": "CORE",
      "subtext_tension": "Frames every omission as scholarly rigor while guarding unredacted wafer folios from commercial brokers.",
      "multi_turn_dialogue": {
        "turn_1_opening": "Notation without repeatability is merely expensive chalk.",
        "turn_2_probe": "Half the guild masters mistake an empirical habit for a closed theorem.",
        "turn_3_subtext_reveal": "Lady Maris wants the clean folio without its error bars. Hand that over and someone blows a kiln."
      },
      "ranked_contextual_barks": [
        {
          "rank": 1,
          "trigger": "unverified_rune_draw",
          "line": "Your grounding loop is short by a handspan."
        },
        {
          "rank": 2,
          "trigger": "archive_request",
          "line": "Cite the folio margin or wait your turn."
        },
        {
          "rank": 3,
          "trigger": "idle_study",
          "line": "Silence is the only reliable ink blotter."
        }
      ]
    },
    {
      "persona_id": "NPC_MAREN_TALLOW",
      "name": "Maren Tallow",
      "role": "Superstitious Healer and Herbalist",
      "tier": "CORE",
      "subtext_tension": "Uses folk taboos to mask sharp empirical tracking of sump contamination and damp fevers.",
      "multi_turn_dialogue": {
        "turn_1_opening": "Wash the red silt off your wrists before you step past the threshold.",
        "turn_2_probe": "Call it luck if it pleases you. The cough always climbs the hill after the lower sump clogs.",
        "turn_3_subtext_reveal": "I borrowed the brass weight to test the cistern float. Bramwell would rather scold than listen."
      },
      "ranked_contextual_barks": [
        {
          "rank": 1,
          "trigger": "bio_hazard_near",
          "line": "Breathe through linen until the smell clears."
        },
        {
          "rank": 2,
          "trigger": "low_rations",
          "line": "Boil the roots twice. Skip the marrow."
        },
        {
          "rank": 3,
          "trigger": "idle_hearth",
          "line": "Dry herbs keep quiet counsel."
        }
      ]
    },
    {
      "persona_id": "NPC_TOMA_REED",
      "name": "Toma Reed",
      "role": "Young Apprentice Learning Literacy and Math",
      "tier": "CORE",
      "subtext_tension": "Acts eager to copy every mark verbatim while hiding embarrassment over missed arithmetic carries.",
      "multi_turn_dialogue": {
        "turn_1_opening": "Hold the slate flat a second. I am almost done copying the prime dots.",
        "turn_2_probe": "Three, four, five always closes the corner, even when the timber warps.",
        "turn_3_subtext_reveal": "If I drop a digit on the heat tally, nobody asks twice. They just cut Sera's share."
      },
      "ranked_contextual_barks": [
        {
          "rank": 1,
          "trigger": "first_contact_lesson",
          "line": "Look, the balance line matches your notch."
        },
        {
          "rank": 2,
          "trigger": "chalk_low",
          "line": "Save the stubs for margins."
        },
        {
          "rank": 3,
          "trigger": "idle_bench",
          "line": "Two and three make five. Keep going."
        }
      ]
    },
    {
      "persona_id": "NPC_DARIK_VANCE",
      "name": "Captain Darik Vance",
      "role": "Hardline Traditionalist and Enforcer",
      "tier": "CORE",
      "subtext_tension": "Projects iron certainty over gate curfews while covering an unlogged night convoy manifest.",
      "multi_turn_dialogue": {
        "turn_1_opening": "Papers on the rail. Keep your hands where the lantern catches them.",
        "turn_2_probe": "Mercy at the gate turns into a breach before sunrise.",
        "turn_3_subtext_reveal": "Thorne's lenses came through after curfew because the relay tower goes blind without them."
      },
      "ranked_contextual_barks": [
        {
          "rank": 1,
          "trigger": "curfew_violation",
          "line": "Back behind the line before I drop the chain."
        },
        {
          "rank": 2,
          "trigger": "contraband_check",
          "line": "Open the outer crate first."
        },
        {
          "rank": 3,
          "trigger": "idle_watch",
          "line": "Quiet roads still need eyes."
        }
      ]
    },
    {
      "persona_id": "NPC_OREN_KELP",
      "name": "Oren Kelp",
      "role": "Displaced Caravan Driver",
      "tier": "OPT",
      "subtext_tension": "Jokes about mud and broken axles while keeping track of every toll raised after his last crossing.",
      "multi_turn_dialogue": {
        "turn_1_opening": "If your axle clears the north rut, you owe the rain a cup of salt.",
        "turn_2_probe": "Toll clerks move the chalk mark higher every time a bridge loses a plank.",
        "turn_3_subtext_reveal": "I parked near Willow-Bend because the old charter stamp stopped meaning anything past the ford."
      },
      "ranked_contextual_barks": [
        {
          "rank": 1,
          "trigger": "wheel_damage",
          "line": "Ease off the scree before the pin snaps."
        },
        {
          "rank": 2,
          "trigger": "toll_dispute",
          "line": "Check the date on that seal twice."
        },
        {
          "rank": 3,
          "trigger": "idle_corral",
          "line": "Mules know a bad grade before we do."
        }
      ]
    },
    {
      "persona_id": "NPC_VESNA_MARIS",
      "name": "Lady Vesna Maris",
      "role": "Pragmatic Merchant-Broker",
      "tier": "CORE",
      "subtext_tension": "Treats knowledge as clean inventory while hedging against sudden guild monopoly sanctions.",
      "multi_turn_dialogue": {
        "turn_1_opening": "Name the price in coin or transit time. Flattery does not settle freight.",
        "turn_2_probe": "Every sealed folio has two values: what it builds, and who panics when it leaks.",
        "turn_3_subtext_reveal": "Keep Orlov's error bars if you must. Just tell me which supplier fails first in a dry season."
      },
      "ranked_contextual_barks": [
        {
          "rank": 1,
          "trigger": "price_shock_event",
          "line": "Lock the salt contract before noon."
        },
        {
          "rank": 2,
          "trigger": "contract_negotiation",
          "line": "Put the cure window in ink."
        },
        {
          "rank": 3,
          "trigger": "idle_exchange",
          "line": "Freight moves faster than rumor."
        }
      ]
    },
    {
      "persona_id": "NPC_KAELEN_DROSS",
      "name": "Kaelen Dross",
      "role": "Rival Student and Examiner",
      "tier": "OPT",
      "subtext_tension": "Tests outsiders with brittle precision to conceal guilt over a betrayed survey cache.",
      "multi_turn_dialogue": {
        "turn_1_opening": "Show the derivation line by line. Shortcuts fail oral review.",
        "turn_2_probe": "Plenty of clever hands lose their footing when the ink dries.",
        "turn_3_subtext_reveal": "I handed Prent the cache bearing to keep my bench slot. I have checked that ridge every thaw since."
      },
      "ranked_contextual_barks": [
        {
          "rank": 1,
          "trigger": "exam_check",
          "line": "Your decimal slip costs half the mark."
        },
        {
          "rank": 2,
          "trigger": "rival_proximity",
          "line": "Still guessing instead of measuring?"
        },
        {
          "rank": 3,
          "trigger": "idle_academy",
          "line": "Recopy the table cleanly."
        }
      ]
    },
    {
      "persona_id": "NPC_CORIN_HALE",
      "name": "Elder Corin Hale",
      "role": "Elder Remembering Zone 0's Taboo",
      "tier": "CORE",
      "subtext_tension": "Repeats short cautions about the crater rim to avoid naming the earlier party that never returned.",
      "multi_turn_dialogue": {
        "turn_1_opening": "Stop where the grass thins. The ash holds footprints longer than stone.",
        "turn_2_probe": "The taboo is not prayer. It is a fence built by tired people who ran out of rope.",
        "turn_3_subtext_reveal": "Pell locked the harbor page away so the young crews stop asking who signed the first descent order."
      },
      "ranked_contextual_barks": [
        {
          "rank": 1,
          "trigger": "zone_0_mention",
          "line": "Leave the rim cairns where they stand."
        },
        {
          "rank": 2,
          "trigger": "dust_squall",
          "line": "Sit low and count your breath."
        },
        {
          "rank": 3,
          "trigger": "idle_square",
          "line": "Old scars still read wind better than flags."
        }
      ]
    },
    {
      "persona_id": "NPC_ILYA_PRENT",
      "name": "Scribe-Factor Ilya Prent",
      "role": "Monopoly Enforcer and Misuse-Adversary",
      "tier": "CORE",
      "subtext_tension": "Speaks in polite statutory clauses while steadily tightening licensing fines against independent crafters.",
      "multi_turn_dialogue": {
        "turn_1_opening": "A copy without the counter-seal is not thrift. It is trespass.",
        "turn_2_probe": "Order holds because only one ledger decides what counts as a finished weight.",
        "turn_3_subtext_reveal": "Kaelen's bearing slip gave me leverage over two districts. Quiet compliance is cheaper than a hearing."
      },
      "ranked_contextual_barks": [
        {
          "rank": 1,
          "trigger": "unlicensed_salvage",
          "line": "Set that crate down for seal inspection."
        },
        {
          "rank": 2,
          "trigger": "monopoly_sanction",
          "line": "Your grace window closes at dusk."
        },
        {
          "rank": 3,
          "trigger": "idle_office",
          "line": "Ink lasts longer than defiance."
        }
      ]
    },
    {
      "persona_id": "NPC_NADIA_FERNS",
      "name": "Nadia Ferns",
      "role": "Industrial-Uplift Spokesperson",
      "tier": "CORE",
      "subtext_tension": "Champions higher throughput while quietly counting the fuel cost of pushing old masonry too hard.",
      "multi_turn_dialogue": {
        "turn_1_opening": "Show me a pump that saves ten buckets an hour and I will find you three crews.",
        "turn_2_probe": "Caution keeps museums tidy. It does not patch a winter bridge.",
        "turn_3_subtext_reveal": "We can run the new bellows twice as hot, but only if someone tells me before the mortar gives."
      },
      "ranked_contextual_barks": [
        {
          "rank": 1,
          "trigger": "foundry_upgrade",
          "line": "Keep the flue clear and watch the seam."
        },
        {
          "rank": 2,
          "trigger": "preservation_objection",
          "line": "We can honor the past without freezing in it."
        },
        {
          "rank": 3,
          "trigger": "idle_yard",
          "line": "Load the cart square over the axle."
        }
      ]
    },
    {
      "persona_id": "NPC_PELL_ASHBROOK",
      "name": "Pell Ashbrook",
      "role": "Preservationist Archivist Spokesperson",
      "tier": "CORE",
      "subtext_tension": "Defends original bindings as sacred continuity while omitting pages that implicate living town families.",
      "multi_turn_dialogue": {
        "turn_1_opening": "Turn the leaf from the outer corner. Damp skin lifts iron-gall fast.",
        "turn_2_probe": "Once a margin is scraped clean, no future clerk can tell what it cost to write.",
        "turn_3_subtext_reveal": "I buried the harbor sheet behind the cracked board because Corin was right about what the town would do."
      },
      "ranked_contextual_barks": [
        {
          "rank": 1,
          "trigger": "wet_document_risk",
          "line": "Keep that oilcloth away from the spine."
        },
        {
          "rank": 2,
          "trigger": "deed_lookup",
          "line": "Copy only. No originals leave the desk."
        },
        {
          "rank": 3,
          "trigger": "idle_archive",
          "line": "Linen thread lasts if you leave it dry."
        }
      ]
    },
    {
      "persona_id": "NPC_HESTER_GABLE",
      "name": "Hester Gable",
      "role": "Innkeeper and Ration Steward",
      "tier": "OPT",
      "subtext_tension": "Tracks room tallies and soup portions with warm understatement to notice who stopped eating.",
      "multi_turn_dialogue": {
        "turn_1_opening": "Bench by the hearth is open. Bread is still warm from the lower rack.",
        "turn_2_probe": "People lie to the bailiff. They never lie about how much salt is left in their pouch.",
        "turn_3_subtext_reveal": "Two bowls stayed untouched after the last ridge run. I kept them covered until midnight anyway."
      },
      "ranked_contextual_barks": [
        {
          "rank": 1,
          "trigger": "downtime_recovery",
          "line": "Set the wet coat on the peg and eat first."
        },
        {
          "rank": 2,
          "trigger": "ration_shortage",
          "line": "Stretch the barley with leeks tonight."
        },
        {
          "rank": 3,
          "trigger": "idle_inn",
          "line": "Kettle is nearly up."
        }
      ]
    },
    {
      "persona_id": "NPC_JAREK_THORNE",
      "name": "Jarek Thorne",
      "role": "Optical Grinder and Precision Craftsperson",
      "tier": "OPT",
      "subtext_tension": "Complains about coarse grit and rushed orders while nervously covering his share in the night convoy.",
      "multi_turn_dialogue": {
        "turn_1_opening": "Do not breathe on the blank while the polish settles.",
        "turn_2_probe": "A hairline scratch costs you three evenings of grinding and one honest sightline.",
        "turn_3_subtext_reveal": "Vance signed my crate through late because the ridge lamp cracks every hard frost without spare glass."
      },
      "ranked_contextual_barks": [
        {
          "rank": 1,
          "trigger": "precision_work",
          "line": "Keep dust off the pitch lap."
        },
        {
          "rank": 2,
          "trigger": "convoy_delay",
          "line": "No glass leaves wrapped in bare wool."
        },
        {
          "rank": 3,
          "trigger": "idle_lens_bench",
          "line": "Hold it to the north light and look again."
        }
      ]
    }
  ]
}
```
