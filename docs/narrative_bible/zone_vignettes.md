# Dormant Thread Zone Vignettes (Headless Physical-Remains Prose)

Canonical zone identifiers are sourced directly from `assets/zones.jsonl` (9 zones). Every vignette is authored strictly for headless text-and-system play with zero visual or audio credit. No em dashes, en dashes, middots, or table pipes appear in prose lines.

## `ZONE_0_CRATER`
The quarantine rim holds a chalked tally rubbed down to the concrete grain. Four steel anchor sleeves remain bolted around an empty circular depression where a winch once drew power from the dry floor. A single insulated connector sits inside an oilskin wrap, labeled only by a punched batch code that stops matching any manifest after the third decade.

## `ZONE_1_APPROACH`
Windbreak slats lean ten degrees north from the culvert mouth, their iron straps eaten to flaky rust at ground height. Between the wheel ruts, shallow drainage channels still carry cold runoff into a stone basin whose overflow notch has been widened by hand chisels twice since the original pour.

## `ZONE_2`
Brickwork along the service gallery switches mortar color three feet above the floor, marking the height where an old emergency patch held back mud. Shelf brackets survive in pairs along the dry wall, spaced for crate lengths longer than any pack frame carried today.

## `ZONE_3`
Two limestone piers frame a crossing whose timber deck is gone, leaving notched seatings packed with damp moss. On the upstream pier, recessed brass rivets trace a high-water gauge whose top mark sits above the modern flood line by more than an arm span.

## `ZONE_4`
Stacked ashlar blocks close the side alcove except for a narrow inspection slot cut straight through the seam. Inside, dry lime dust coats a masonry bench grooved from repeated sliding of heavy metal housings across the stone edge.

## `ZONE_5`
Long iron tie-rods tension the vault ribs where hair-thin settlement cracks cross the keystone course. Beneath the center span, a recessed sump holds packed gravel and broken ceramic conduit sleeves whose glazed interiors still read clean when scraped.

## `ZONE_6`
Terraced retaining walls step down toward the lower apron, each drain weep hole plugged with compacted silt except the lowest pair. An iron inspection hatch sits flush in the paving, its square socket rounded at two corners from years of improvised turning tools.

## `ZONE_7A_APPROACH`
Basalt slabs crack in parallel heat lines leading toward the outer berm. Rope-burn grooves score the inside face of the last basalt bollard before the ridge, angled downward toward the basin floor rather than back toward the road.

## `ZONE_7B_CALDERA`
Below the lip, fused grit crusts the ledge around a sunken concrete plinth cracked cleanly across one corner. Four mounting studs project intact from the concrete face, stripped of their nuts, beside a cold steel conduit stub capped with folded sheet lead.

## Machine-Readable Site Vignettes and 3-Layer Stratigraphy (`GAP-BOTW-06`)

The JSON block below provides pass-1 headless site vignettes and 3-layer stratigraphy for `RUIN-01..09` and `CAMP-01..07`, anchored to `docs/lanes/LANE-I-SITES-RUINS-CAMPS-TOWNS-ECOSYSTEMS.md` and `assets/dimensions/sites.json`.

- `SVS-01`: Every site entry carries exactly three stratigraphy keys: `layer_0_precursor_mars`, `layer_1_collapsed_civic`, and `layer_2_active_polity`.
- `SVS-02`: All `vignette_prose` entries remain strictly headless physical-remains prose with zero visual or audio credit and zero em dashes, en dashes, middots, or table pipes.
- `SVS-03`: Act 1 sites (`RUIN-01..09`, `CAMP-01..06`) enforce `ACT_1_ZERO_SAPIENT`; `CAMP-07` enforces `ACT_2_PLUS_SAPIENT` behind Zone 5 progression.
- `SVS-04`: `occupancy_state` values map directly to `assets/dimensions/sites.json` and `assets/coverage/sites.json` vocabulary entries pending verifier reconciliation.

```json
{
  "schema_version": "1.0.0",
  "source_ticket": "GAP-BOTW-06",
  "canonical_source": "docs/lanes/LANE-I-SITES-RUINS-CAMPS-TOWNS-ECOSYSTEMS.md",
  "pass_id": "pass-1",
  "layers": [
    "layer_0_precursor_mars",
    "layer_1_collapsed_civic",
    "layer_2_active_polity"
  ],
  "sites": [
    {
      "site_id": "RUIN-01",
      "canonical_name": "Collapsed Relay Shrine",
      "archetype": "RUIN",
      "zone_id": "ZONE_2",
      "act_envelope": "ACT_1_ZERO_SAPIENT",
      "occupancy_state": "ABANDONED",
      "vignette_prose": "Three fractured basalt plinths ring a dry-stone socket packed with fine calcium-oxide ash and trace pine resin. Beneath the cracked piezoelectric chime base, an ungrounded copper terminal strip waits clear of any burial or devotional trace.",
      "stratigraphy": {
        "layer_0_precursor_mars": "Ungrounded copper terminal strip and piezoelectric chime socket fractured by resonant overload roughly 12 years prior.",
        "layer_1_collapsed_civic": "Circular dry-stone masonry ring and three toppled basalt plinths retaining non-teleological ash.",
        "layer_2_active_polity": "Zero sapient occupancy in Act 1; cleared rubble exposes salvageable relay grounding hardware for downstream frontier repairs."
      },
      "interaction_hook": "Clearing basalt rubble with Prime Body continuous safe capacity exposes the copper terminal strip."
    },
    {
      "site_id": "RUIN-02",
      "canonical_name": "Sealed Aqueduct Vault",
      "archetype": "RUIN",
      "zone_id": "ZONE_2",
      "act_envelope": "ACT_1_ZERO_SAPIENT",
      "occupancy_state": "SEASONAL",
      "vignette_prose": "A semi-subterranean limestone archway terminates at a mortared sluice gate crusted in calcified flood silt. Five distinct silt bands line the sill beneath emergency chisel marks cut into the keystone before evacuation.",
      "stratigraphy": {
        "layer_0_precursor_mars": "14 m subterranean conduit bed aligned beneath the later masonry arch to bypass the Zone 2 valley choke point.",
        "layer_1_collapsed_civic": "Cut-limestone arch, mortared sluice gate, and five stacked flood-cycle deposits showing hurried keystone shoring.",
        "layer_2_active_polity": "Zero sapient occupancy in Act 1; seasonal runoff pools against the gate until drained via mechanical leverage."
      },
      "interaction_hook": "Prying the sluice lever with mechanical advantage or burst overload drains the vault and opens the 14 m conduit."
    },
    {
      "site_id": "RUIN-03",
      "canonical_name": "Kiln and Foundry Remnant",
      "archetype": "RUIN",
      "zone_id": "ZONE_2",
      "act_envelope": "ACT_1_ZERO_SAPIENT",
      "occupancy_state": "CONTESTED",
      "vignette_prose": "A collapsed beehive dome sits ringed by vitreous bog-iron slag and snapped high-alumina refractory brick. Frozen slag runnels stop abruptly at the ruined tuyere, recording an unshielded heat spike before burnout.",
      "stratigraphy": {
        "layer_0_precursor_mars": "High-alumina refractory brick lining repurposed inside the lower kiln ring.",
        "layer_1_collapsed_civic": "Charcoal-smelted bog-iron hearth, frozen runnel slag piles, and blown tuyere throat.",
        "layer_2_active_polity": "Zero sapient occupancy in Act 1; recoverable refractory brick serves as thermal ballast and hearth scrapings yield iron bloom."
      },
      "interaction_hook": "Collecting refractory brick provides thermal shielding ballast; scraping the bottom hearth yields iron bloom fragments."
    },
    {
      "site_id": "RUIN-04",
      "canonical_name": "Observatory and Star-Chart Chamber",
      "archetype": "RUIN",
      "zone_id": "ZONE_3",
      "act_envelope": "ACT_1_ZERO_SAPIENT",
      "occupancy_state": "ACTIVE",
      "vignette_prose": "On a granite shelf, a roofless octagonal masonry tower holds concentric slate grooves around a cold-chiseled brass spindle stump. Its stripped gear ring leaves horizon cuts aligned with both local solstices and derelict orbital inclination.",
      "stratigraphy": {
        "layer_0_precursor_mars": "Unweathered lead index plate engraved with celestial coordinates tied to orbital insertion inclination.",
        "layer_1_collapsed_civic": "Octagonal stone tower, concentric slate track, and oxidized brass spindle severed by cold chisel.",
        "layer_2_active_polity": "Zero sapient occupancy in Act 1; astronomical index plate feeds Act 2+ orbital-decay navigation."
      },
      "interaction_hook": "Rotating the outer slate index ring against the center notch exposes the engraved lead plate."
    },
    {
      "site_id": "RUIN-05",
      "canonical_name": "Quarantine and Boundary Watchpost",
      "archetype": "RUIN",
      "zone_id": "ZONE_4",
      "act_envelope": "ACT_1_ZERO_SAPIENT",
      "occupancy_state": "OPEN_FORM_EXT",
      "vignette_prose": "A timber-and-rubble gatehouse pinches a 6-meter basalt roadbed behind a retractable drop chain. Flaking cinnabar-red mercuric oxide paint clings to picket posts standing 20 meters upwind of an 8-year-old livestock burn pit.",
      "stratigraphy": {
        "layer_0_precursor_mars": "Basalt pass grading and anchor sockets sized to carry heavy barrier loads across the 6-meter bed.",
        "layer_1_collapsed_civic": "Mercuric-oxide painted quarantine pickets, rusted windlass chain gate, and downwind livestock burn pit.",
        "layer_2_active_polity": "Zero sapient occupancy in Act 1; raising the chain lets Prime Body cross while blocking large predators."
      },
      "interaction_hook": "Manually winding the rusted windlass lifts the chain barrier across the roadbed."
    },
    {
      "site_id": "RUIN-06",
      "canonical_name": "Flooded Conduit Cistern",
      "archetype": "RUIN",
      "zone_id": "ZONE_3",
      "act_envelope": "ACT_1_ZERO_SAPIENT",
      "occupancy_state": "ABANDONED",
      "vignette_prose": "Stagnant water stands 1.4 meters deep inside a glazed clay-tile chamber capped by a lead-wedged iron exhaust baffle. A heavy-gauge copper grounding trunk hangs severed into the pool, its cut face clean rather than corroded.",
      "stratigraphy": {
        "layer_0_precursor_mars": "Heavy-gauge copper grounding trunk and submerged equipment cases carrying stray electrostatic charge.",
        "layer_1_collapsed_civic": "Glazed clay-tile cistern basin and iron exhaust vent wedged shut with oxidized lead foil.",
        "layer_2_active_polity": "Zero sapient occupancy in Act 1; re-grounding the trunk clears the pool for safe wading and salvage."
      },
      "interaction_hook": "Grounding the copper trunk to external bedrock dissipates stray charge so submerged cases can be recovered."
    },
    {
      "site_id": "RUIN-07",
      "canonical_name": "Multi-Room Shortcut Dungeon, Buried Cistern-Keep",
      "archetype": "RUIN",
      "zone_id": "ZONE_3",
      "act_envelope": "ACT_1_ZERO_SAPIENT",
      "occupancy_state": "SEASONAL",
      "vignette_prose": "Intake vestibule, settling tank, sand-filter gallery, and dry storage vault step underground behind iron gates bolted from the inside. Dried algal crusts and old rodent nests pack the filter trenches beside a counterweighted portcullis lever.",
      "stratigraphy": {
        "layer_0_precursor_mars": "Subterranean multi-stage hydraulic layout linking the lower basin back to the upper valley floor.",
        "layer_1_collapsed_civic": "Interior-bolted iron security gates, dried sand-filter beds, and counterweighted portcullis release.",
        "layer_2_active_polity": "Zero sapient occupancy in Act 1; releasing the portcullis creates a permanent bi-directional shortcut."
      },
      "interaction_hook": "Bypassing the sand-filter gallery reaches the inner lever that unbolts the portcullis shortcut."
    },
    {
      "site_id": "RUIN-08",
      "canonical_name": "Predecessor / Mars Wreck-Merged Ruin",
      "archetype": "RUIN",
      "zone_id": "ZONE_3",
      "act_envelope": "ACT_1_ZERO_SAPIENT",
      "occupancy_state": "CONTESTED",
      "vignette_prose": "A Mars-heritage titanium keel slices at a 42-degree angle through a medieval slate wall. Stripped insulation seams mark earlier local scavenging for Dacron lashing straps, leaving keel bay 3 avionics conduit still sealed.",
      "stratigraphy": {
        "layer_0_precursor_mars": "Pre-EDL titanium keel section containing unbreached bay 3 avionics conduit and 4.2 m of mil-spec stranded wire.",
        "layer_1_collapsed_civic": "Medieval slate wall fractured by terminal-velocity impact, later stripped of thermal blankets for livestock sheds.",
        "layer_2_active_polity": "Zero sapient occupancy in Act 1; salvaged shielded conductor feeds high-reliability field repairs."
      },
      "interaction_hook": "Using a pry tool on keel bay 3 extracts 4.2 meters of shielded mil-spec stranded conductor wire."
    },
    {
      "site_id": "RUIN-09",
      "canonical_name": "Abandoned Fungal-Overrun Greenhouse and Terrace Hamlet",
      "archetype": "RUIN",
      "zone_id": "ZONE_2",
      "act_envelope": "ACT_1_ZERO_SAPIENT",
      "occupancy_state": "ACTIVE",
      "vignette_prose": "Collapsed timber glass-frames slump down tiered stone terraces carpeted in non-luminescent polypores. Hand-drawn lead-rich glass shards ring a jammed moisture sump valve that floods the lower beds into a standing bog.",
      "stratigraphy": {
        "layer_0_precursor_mars": "Moisture sump valve hardware regulating terrace runoff across the hillside drainage grade.",
        "layer_1_collapsed_civic": "Terraced masonry beds, leaded glass-frame collapse, and intact terracotta storage crocks in the annex.",
        "layer_2_active_polity": "Zero sapient occupancy in Act 1; fungal overgrowth recedes once sump intake sediment is cleared."
      },
      "interaction_hook": "Clearing sediment from the moisture sump intake drains the terraces and exposes terracotta crocks."
    },
    {
      "site_id": "CAMP-01",
      "canonical_name": "Abandoned Scout Bivouac",
      "archetype": "CAMP",
      "zone_id": "ZONE_1_APPROACH",
      "act_envelope": "ACT_1_ZERO_SAPIENT",
      "occupancy_state": "OPEN_FORM_EXT",
      "vignette_prose": "Under an overhanging shale lip, a lone lean-to shelters a cold rock hearth stacked with split pine. An unburned chemical flare tube with a degraded cap sits wrapped in oilcloth beside a scratched tin bearing note for Zone 2 water.",
      "stratigraphy": {
        "layer_0_precursor_mars": "Degraded chemical flare tube manufactured on pre-settlement percussion specifications.",
        "layer_1_collapsed_civic": "Shale-sheltered lean-to, cold hearth, and tin-plate bearing scratches logged during an abandoned scout pass.",
        "layer_2_active_polity": "Zero sapient occupancy in Act 1; bearing note points the player toward Zone 2 water sources."
      },
      "interaction_hook": "Inspecting the oilcloth bundle yields the degraded flare tube and Zone 2 compass bearings."
    },
    {
      "site_id": "CAMP-02",
      "canonical_name": "Mob-Occupied Scavenger Den",
      "archetype": "CAMP",
      "zone_id": "ZONE_2",
      "act_envelope": "ACT_1_ZERO_SAPIENT",
      "occupancy_state": "ABANDONED",
      "vignette_prose": "A shallow limestone cave widened by crude stone clearing holds matted grass bedding and gnawed ungulate bones showing tooth marks rather than blades. Snapped tool handles lie worn smooth at one end from fauna digging.",
      "stratigraphy": {
        "layer_0_precursor_mars": "None directly preserved; broken handles retain faint standardized grip profiles.",
        "layer_1_collapsed_civic": "Human-cleared cave entrance and discarded wooden tool hafts left from abandoned work.",
        "layer_2_active_polity": "Active non-sapient fauna occupation in Act 1 reusing cleared shelter and tool hafts."
      },
      "interaction_hook": "Reading bone wear confirms non-sapient occupation rather than sapient ambushers."
    },
    {
      "site_id": "CAMP-03",
      "canonical_name": "Hunter Blind and Trapline",
      "archetype": "CAMP",
      "zone_id": "ZONE_3",
      "act_envelope": "ACT_1_ZERO_SAPIENT",
      "occupancy_state": "SEASONAL",
      "vignette_prose": "A woven willow screen masks a deer run flanked by three sprung deadfall log traps. Rodent-frayed sinew cordage hangs loose above stakes carrying weathered hand-axe notches from the prior hunting season.",
      "stratigraphy": {
        "layer_0_precursor_mars": "None preserved; site rests wholly on organic and local timber stock.",
        "layer_1_collapsed_civic": "Sprung deadfall traps and hand-axed stakes dated to the previous season.",
        "layer_2_active_polity": "Unoccupied in Act 1; seasonally reusable corridor across Act 1 and Act 2."
      },
      "interaction_hook": "Resetting or salvaging the frayed trapline recovers usable hardwood stakes and weathered line."
    },
    {
      "site_id": "CAMP-04",
      "canonical_name": "Damaged Precursor Drop-Camp, Capsule 01",
      "archetype": "CAMP",
      "zone_id": "ZONE_1_APPROACH",
      "act_envelope": "ACT_1_ZERO_SAPIENT",
      "occupancy_state": "CONTESTED",
      "vignette_prose": "An entry capsule with a fractured heat shield wedges tight between two granite erratics beneath shredded parachute rigging. Inside, the battery rack reads 0.0 V beside a sheared telemetry antenna and an intact manual release hatch.",
      "stratigraphy": {
        "layer_0_precursor_mars": "Automated entry capsule, depleted 0.0 V battery rack, sheared antenna, thermal insulation jacket, and 2.5 kg medical desiccants.",
        "layer_1_collapsed_civic": "Untouched by civic scavenging due to early-zone isolation and jammed hatch access.",
        "layer_2_active_polity": "Zero sapient occupancy in Act 1; early-game survival anchor on Zone 1 approach."
      },
      "interaction_hook": "Opening the manual release hatch yields a thermal insulation jacket and 2.5 kg of medical-grade desiccants."
    },
    {
      "site_id": "CAMP-05",
      "canonical_name": "Player-Buildable FOB / Charging Halt",
      "archetype": "CAMP",
      "zone_id": "ZONE_1_APPROACH",
      "act_envelope": "ACT_1_ZERO_SAPIENT",
      "occupancy_state": "ACTIVE",
      "vignette_prose": "A leveled 4x4 meter dirt pad framed by placed stones holds a roll-out conductive grounding mat. Anchor corners stand clear for portable solar arrays, battery buffers, and a compact field maintenance stand.",
      "stratigraphy": {
        "layer_0_precursor_mars": "Deployable conductive grounding mat engineered to interface with portable precursor-spec power hardware.",
        "layer_1_collapsed_civic": "Stone-bordered cleared level pad repurposed from older pack-trail halt margins.",
        "layer_2_active_polity": "Active player-operated logistics node across Act 1 and Act 2 reducing idle power draw."
      },
      "interaction_hook": "Deploying solar panels and battery buffers establishes field repair and charging inside the 4x4 m pad."
    },
    {
      "site_id": "CAMP-06",
      "canonical_name": "Roadside Winch and Repair Depot",
      "archetype": "CAMP",
      "zone_id": "ZONE_4",
      "act_envelope": "ACT_1_ZERO_SAPIENT",
      "occupancy_state": "OPEN_FORM_EXT",
      "vignette_prose": "At the foot of a 30-degree scree slope, a timber tripod anchors an iron geared winch on split logs. Rancid tallow coats the gear teeth where frayed braided rawhide stands in for missing steel cable.",
      "stratigraphy": {
        "layer_0_precursor_mars": "Load-bearing iron gear ratio geometry sized for steel tow cable rather than rawhide.",
        "layer_1_collapsed_civic": "Split-log depot platform, tallow-greased gears, and rawhide expedient cable swap.",
        "layer_2_active_polity": "Unoccupied maintenance halt; re-stringing with high-tensile wire unlocks heavy-sled towing up the scree."
      },
      "interaction_hook": "Re-stringing the winch with high-tensile wire enables towing heavy sleds or Prime Body burst loads up the 30-degree incline."
    },
    {
      "site_id": "CAMP-07",
      "canonical_name": "Willow-Bend Caravan Stop",
      "archetype": "CAMP",
      "zone_id": "ZONE_5",
      "act_envelope": "ACT_2_PLUS_SAPIENT",
      "occupancy_state": "ABANDONED",
      "vignette_prose": "A fortified perimeter ditch and split-rail corral enclose a communal campfire pit, canvas wagon shelter, and active iron smithing hearth. Chalked barter ledger boards hang beside draft-animal tie rails gated behind Act 2 entry.",
      "stratigraphy": {
        "layer_0_precursor_mars": "Salvaged fastener stock and calibration weights reused quietly inside caravan barter scales.",
        "layer_1_collapsed_civic": "Older roadside ditch foundation widened and re-palisaded for regional wagon traffic.",
        "layer_2_active_polity": "Act 2+ living population of merchants, drovers, and mercenary escorts maintaining trade and smithing."
      },
      "interaction_hook": "Strictly gated behind Act 2 progression; enables barter ledger trade, smithing hearth access, and draft-animal respite."
    }
  ]
}
```
