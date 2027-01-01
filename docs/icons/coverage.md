# Icon coverage and entity sources

**This sweep is of the first addon, as it was on 2026-12-14.** `addons/remapster/img` and `addons/remapster/metadata` below are folders of that addon. They are not in this repository, so the scripts named here that read them run only where somebody has put those folders back ([docs](../README.md)).

This is a sweep of every marker icon in Remapster, with a category for each, and a check of how a gatherer could find the entities behind it. The machine-readable rules are in [`entity-rules.yaml`](entity-rules.yaml). This page is the evidence and the numbers.

Data used (all read-only):

- The first addon: `addons/remapster/metadata/markers/` (104 files), `addons/remapster/metadata/markers/transitions/` (350), `addons/remapster/img/markers/` (92 + 350 in `transitions/` + 21 in `big/`), `addons/remapster/metadata/zones/*.json` (4,122 placed markers), `addons/remapster/metadata/debug/`.
- Retail client DATs on the owner's install (tables dated 2026-11-27): 332 zone entity-name lists (133,219 records) and the RID chunks of 256 zone model DATs.
- LandSandBoat `base` at `fafc134a` (2026-12-13): `data/zones/*/npcs.yaml` (37,770 NPCs, 19,048 with a position), `zone.yaml` zone lines, helm and treasure point tables, NPC scripts.

`tools/icons/inventory.py` regenerates the Remapster half of the sweep: `python3 -I tools/icons/inventory.py > inventory.json` from the repo root.

## Totals

| | keys | used in zone files | placed markers |
|---|---|---|---|
| all icons | 462 | 285 | 4,122 |
| entity-backed | 118 | 105 | 2,503 |
| static | 298 | 134 | 1,375 |
| mixed | 46 | 46 | 244 |

462 keys = 454 metadata files + 6 keys used in zone files without metadata + 2 images without metadata. 307 keys are zone transitions and map links (`zone_*`, `map_*`, `drop_*`, `land_*`, `teleporter_*`). Of the other 155, 118 are entity-backed, 32 mixed and 5 static.

By how a gatherer would get positions (counting placed markers): 2,597 come from entities, 717 from the zone RID chunk without any entity, 55 from LSB Lua tables and 753 stay hand-placed.

## What the retail DATs hold

**Entity-name lists have no positions.** File `6720 + zone` (zones 0-255), `86235 + zone` (256-299) and `66911 + zone` (sub-zones 1000-1032). Each record is 28 bytes of name and a u32 id. Nothing else.

**The zone RID chunk has positions for zone lines, doors and Mog House entrances.** The zone model DAT (`100 + zone`, or `83891 + zone - 256`) holds one or more chunks of type 0x36. After a 0x30-byte header come 0x40-byte boxes: centre x, height, z at +0x10, rotation at +0x1C, size at +0x28, a 4-character id at +0x34 and a linked id at +0x38. Evidence:

- All 844 zone lines in LSB `zone.yaml` have a RID box with the same id in the same zone, at the same position (every coordinate within 0.5). So zone-line markers can be placed from the client alone.
- Mog House entrances are RID boxes `zmr*`/`zms*` in 21 zones. Every zone with a hand-placed `residential` marker is among them.
- 3,531 of the 3,795 LSB door-type NPCs (script `_xxx`) have a RID box with the same id; 2,857 sit at the same position. 99 RID boxes give a position where LSB has none.
- Id prefixes seen: `_` 3,928 (doors and door-like objects), `z` 1,687 (zone lines, both ends), `e` 545, `m` 370 (sub-areas), `f` 119 (Escha), `@` 16 (lifts).

The RID chunk does not hold NPCs, gathering points, chests or anything else from the name list. I did not decode the MZB (0x1C) placements or the event DAT for positions; the MZB places models, not entities.

**Gathering points and chests move.** A zone lists a few `Harvesting Point` (or `Treasure Chest`) entities that jump between a fixed pool of spots. LSB keeps those pools, marked "retail-captured", in `scripts/globals/hobbies/helm/data.lua` (902 spots over 42 zone/type pairs) and `scripts/globals/treasure.lua` (474 spots, 45 pairs). Remapster's markers are the pool, not the entities, so rules for these icons read the pool.

**Empty names.** 5,571 records have the name `""`. Joined to LSB they are 4,500 `blank` NPCs (cutscene props, decoration), 121 conquest banners, and scattered quest objects. No gathering point has an empty name: every helm and treasure entity in LSB maps to a named DAT record (`Harvesting Point`, `Logging Point`, `Mining Point`, `Excavation Point`, `Treasure Chest`, `Treasure Coffer`). The one icon I found on `""` entities is `geyser` (Dangruf Wadi, LSB `blank`), and that rule is low confidence. If the owner has seen unnamed gathering points in a capture, the rule needs that capture: the DATs and LSB do not show them.

## Joining LSB to retail

LSB ids drift from retail. Of 33,773 LSB NPCs whose id exists in the DAT, 29,336 carry the same name and 4,437 do not; 3,997 LSB ids are not in the DAT at all. The worst zones are GM Home (210), La Theine (102), Batallia (105), Beaucedine (111), Qufim (126) and Jugner (104). In La Theine, Konschtat and Tahrongi LSB is off by exactly one index: LSB `Telepoint` sits on the DAT's `Dimensional Portal` id, which sits on the DAT's `Shattered Telepoint` id. A gatherer must therefore join LSB to the DAT **by name within the zone**, and use the id only to break ties. The validation below does that.

## How the hit counts were measured

For every rule I listed the matching DAT entities, joined LSB positions by name (or took the helm, treasure or RID positions), projected them onto the Remapster map with `addons/remapster/metadata/bounds.json`, and counted the hand-placed markers of that key with a candidate within 60 px (map space 2048 px; about 15-40 yalms depending on the map scale).

- **DAT ents / zones**: matching records in the retail name lists, and in how many zones.
- **LSB pos.**: candidate positions found (LSB `at`, pool spots or RID boxes).
- **markers matched**: hand-placed markers with a candidate nearby / all hand-placed markers of the key.

Two caveats. A map's `id` in a zone file is the game's 1-based floor and `bounds.json` keys are 0-based (`bounds key = id - 1`); multi-floor zones without ids are matched by list order, which is a guess. And misses are not always rule errors: some markers sit beside the object on purpose, some LSB positions are stale, and some floors do not project. Read a low ratio as "look here", not "wrong".

## Icons by category

Columns: image file (from metadata), metadata present, label, layer, placed markers / zones in `addons/remapster/metadata/zones`, kind, gather source, rule confidence, and the hit counts above.

### Travel

| key | image | meta | label | layer | uses / zones | kind | gather | conf. | DAT ents / zones | LSB pos. | markers matched |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `airship` | airship.png | yes | Airship Dock | services | 7 / 4 | mixed | entity | low | 14 / 4 | 14 | 4 / 7 |
| `bivouac` | bivouac.png (missing) | yes | - | travel | 0 / 0 | entity | entity | medium | 35 / 7 | 27 | - |
| `climbing` | climbing_v2.png | yes | Climbing Hook | travel | 32 / 7 | entity | entity | high | 64 / 7 | 64 | 32 / 32 |
| `eschan_portal` | eschan_portal_v2.png | yes | Eschan Portal | travel | 2 / 1 | entity | entity | medium | 1 / 1 | 0 | 0 / 2 |
| `eschan_portal_1` | eschan_portal_1.png | yes | Eschan Portal 1 | travel | 3 / 3 | entity | entity | high | 3 / 3 | 3 | 3 / 3 |
| `eschan_portal_10` | eschan_portal_10.png | yes | Eschan Portal 10 | travel | 2 / 2 | entity | entity | high | 2 / 2 | 2 | 1 / 2 |
| `eschan_portal_11` | eschan_portal_11.png | yes | Eschan Portal 11 | travel | 1 / 1 | entity | entity | high | 1 / 1 | 1 | 1 / 1 |
| `eschan_portal_12` | eschan_portal_12.png | yes | Eschan Portal 12 | travel | 1 / 1 | entity | entity | high | 1 / 1 | 1 | 1 / 1 |
| `eschan_portal_13` | eschan_portal_13.png | yes | Eschan Portal 13 | travel | 1 / 1 | entity | entity | high | 1 / 1 | 1 | 1 / 1 |
| `eschan_portal_14` | eschan_portal_14.png | yes | Eschan Portal 14 | travel | 1 / 1 | entity | entity | high | 1 / 1 | 1 | 1 / 1 |
| `eschan_portal_15` | eschan_portal_15.png | yes | Eschan Portal 15 | travel | 1 / 1 | entity | entity | high | 1 / 1 | 1 | 1 / 1 |
| `eschan_portal_2` | eschan_portal_2.png | yes | Eschan Portal 2 | travel | 3 / 3 | entity | entity | high | 3 / 3 | 3 | 3 / 3 |
| `eschan_portal_3` | eschan_portal_3.png | yes | Eschan Portal 3 | travel | 3 / 3 | entity | entity | high | 3 / 3 | 3 | 3 / 3 |
| `eschan_portal_4` | eschan_portal_4.png | yes | Eschan Portal 4 | travel | 3 / 3 | entity | entity | high | 3 / 3 | 3 | 3 / 3 |
| `eschan_portal_5` | eschan_portal_5.png | yes | Eschan Portal 5 | travel | 3 / 3 | entity | entity | high | 3 / 3 | 3 | 3 / 3 |
| `eschan_portal_6` | eschan_portal_6.png | yes | Eschan Portal 6 | travel | 3 / 3 | entity | entity | high | 3 / 3 | 3 | 3 / 3 |
| `eschan_portal_7` | eschan_portal_7.png | yes | Eschan Portal 7 | travel | 3 / 3 | entity | entity | high | 3 / 3 | 3 | 2 / 3 |
| `eschan_portal_8` | eschan_portal_8.png | yes | Eschan Portal 8 | travel | 3 / 3 | entity | entity | high | 3 / 3 | 3 | 2 / 3 |
| `eschan_portal_9` | eschan_portal_9.png | yes | Eschan Portal 9 | travel | 2 / 2 | entity | entity | high | 2 / 2 | 2 | 1 / 2 |
| `ferry` | ferry.png | yes | Ferry Docks | travel | 10 / 7 | mixed | dat_rid | low | 1687 / 198 | 1687 | 0 / 10 |
| `geomagnetic_fount` | geofount_v2.png | yes | Geomagnetic Fount | travel | 24 / 24 | entity | entity | high | 39 / 39 | 39 | 18 / 24 |
| `geomagnetic_reservoir` | - | no | - | - | 1 / 1 | entity | entity | high | 30 / 27 | 30 | 1 / 1 |
| `geomantic_reservoir` | - | no | - | - | 2 / 2 | entity | entity | high | 30 / 27 | 30 | 1 / 2 |
| `homepoint` | homepoint_v2.png | yes | Homepoint 1 | travel | 1 / 1 | entity | entity | medium | 1 / 1 | 1 | 0 / 1 |
| `homepoint_1` | homepoint_1_v2.png | yes | Homepoint 1 | travel | 67 / 65 | entity | entity | high | 67 / 67 | 66 | 59 / 66 |
| `homepoint_2` | homepoint_2_v2.png | yes | Homepoint 2 | travel | 27 / 27 | entity | entity | high | 67 / 67 | 27 | 25 / 27 |
| `homepoint_3` | homepoint_3_v2.png | yes | Homepoint 3 | travel | 17 / 17 | entity | entity | high | 67 / 67 | 17 | 16 / 17 |
| `homepoint_4` | homepoint_4_v2.png | yes | Homepoint 4 | travel | 8 / 8 | entity | entity | high | 67 / 67 | 8 | 7 / 8 |
| `homepoint_5` | homepoint_5_v2.png | yes | Homepoint 5 | travel | 3 / 3 | entity | entity | high | 67 / 67 | 3 | 2 / 3 |
| `maw_abyssea_left` | maw_abyssea_v2.png | yes | Cavernous Maw - Abyssea | travel | 11 / 11 | entity | entity | medium | 21 / 19 | 21 | 11 / 11 |
| `maw_abyssea_right` | maw_abyssea_v2.png | yes | Cavernous Maw - Abyssea | travel | 4 / 4 | entity | entity | medium | 21 / 19 | 21 | 4 / 4 |
| `maw_past_left` | maw_past_v2.png | yes | Cavernous Maw - Shadowreign Era | travel | 4 / 4 | entity | entity | high | 17 / 11 | 9 | 4 / 4 |
| `maw_past_right` | maw_past_v2.png | yes | Cavernous Maw - Shadowreign Era | travel | 5 / 5 | entity | entity | high | 17 / 11 | 9 | 5 / 5 |
| `maw_present_left` | maw_present_v2.png | yes | Cavernous Maw - Present | travel | 4 / 4 | entity | entity | medium | 19 / 9 | 11 | 4 / 4 |
| `maw_present_right` | maw_present_v2.png | yes | Cavernous Maw - Present | travel | 5 / 5 | entity | entity | medium | 19 / 9 | 11 | 5 / 5 |
| `pincerstone` | pincerstone_v2.png | yes | Undulating Confluence | travel | 10 / 1 | entity | entity | high | 10 / 1 | 10 | 10 / 10 |
| `promyvion` | promyvion_v2.png | yes | Shattered Crystal | travel | 3 / 3 | entity | entity | medium | 3 / 3 | 3 | 3 / 3 |
| `promyvion_exit` | teleporter_v2.png | yes | Return to previous floor | - | 22 / 5 | entity | entity | low | 0 / 0 | 0 | 0 / 22 |
| `protowaypoint` | waypoint_v2.png | yes | Proto-Waypoint | travel | 4 / 4 | entity | entity | high | 5 / 5 | 5 | 3 / 4 |
| `rune_of_transfer` | rune_of_transfer_v2.png | yes | Rune of Transfer | travel | 0 / 0 | entity | entity | medium | 8 / 1 | 3 | - |
| `survival_guide` | survivalguide_v2.png | yes | Survival Guide | travel | 83 / 83 | entity | entity | high | 98 / 98 | 98 | 78 / 83 |
| `swirling_vortex` | swirling_vortex_v2.png | yes | Swirling Vortex | travel | 8 / 6 | entity | entity | high | 27 / 6 | 26 | 8 / 8 |
| `telepoint` | telepoint_v2.png | yes | Telepoint | travel | 7 / 7 | entity | entity | high | 9 / 9 | 9 | 7 / 7 |
| `translocator` | eschan_portal_v2.png | yes | Translocator | travel | 8 / 1 | entity | entity | low | 0 / 0 | 0 | 0 / 8 |
| `undulating_confluence` | undulating_confluence_v2.png | yes | Undulating Confluence | travel | 8 / 8 | entity | entity | medium | 8 / 8 | 8 | 8 / 8 |
| `unity_arrival` | - | no | - | - | 49 / 49 | static | lsb_table | medium | - | - | - |
| `unity_junction` | unitynm_v2.png | yes | Ethereal Junction | spawns | 120 / 40 | entity | entity | high | 156 / 52 | 156 | 107 / 120 |
| `verdical_conflux` | verdical_conflux_v2.png | yes | Verdical Conflux | travel | 8 / 5 | entity | entity | medium | 7 / 6 | 7 | 3 / 8 |
| `verdical_conflux_00` | verdical_conflux_00.png | yes | Verdical Conflux 00 | travel | 3 / 3 | entity | entity | high | 3 / 3 | 3 | 3 / 3 |
| `verdical_conflux_1` | verdical_conflux_1.png | yes | Verdical Conflux 1 | travel | 15 / 9 | entity | entity | high | 11 / 10 | 11 | 9 / 15 |
| `verdical_conflux_10` | verdical_conflux_10.png | yes | Verdical Conflux 10 | travel | 2 / 1 | entity | entity | high | 2 / 1 | 2 | 2 / 2 |
| `verdical_conflux_11` | verdical_conflux_11.png | yes | Verdical Conflux 11 | travel | 2 / 1 | entity | entity | high | 2 / 1 | 2 | 2 / 2 |
| `verdical_conflux_12` | verdical_conflux_12.png | yes | Verdical Conflux 12 | travel | 2 / 1 | entity | entity | high | 2 / 1 | 2 | 2 / 2 |
| `verdical_conflux_13` | verdical_conflux_13.png | yes | Verdical Conflux 13 | travel | 2 / 1 | entity | entity | high | 2 / 1 | 2 | 2 / 2 |
| `verdical_conflux_14` | verdical_conflux_14.png | yes | Verdical Conflux 14 | travel | 2 / 1 | entity | entity | high | 2 / 1 | 2 | 2 / 2 |
| `verdical_conflux_15` | verdical_conflux_15.png | yes | Verdical Conflux 15 | travel | 2 / 1 | entity | entity | high | 2 / 1 | 2 | 2 / 2 |
| `verdical_conflux_2` | verdical_conflux_2.png | yes | Verdical Conflux 2 | travel | 15 / 9 | entity | entity | high | 11 / 10 | 11 | 9 / 15 |
| `verdical_conflux_3` | verdical_conflux_3.png | yes | Verdical Conflux 3 | travel | 15 / 9 | entity | entity | high | 11 / 10 | 11 | 9 / 15 |
| `verdical_conflux_4` | verdical_conflux_4.png | yes | Verdical Conflux 4 | travel | 13 / 9 | entity | entity | high | 11 / 10 | 11 | 9 / 13 |
| `verdical_conflux_5` | verdical_conflux_5.png | yes | Verdical Conflux 5 | travel | 13 / 9 | entity | entity | high | 11 / 10 | 11 | 9 / 13 |
| `verdical_conflux_6` | verdical_conflux_6.png | yes | Verdical Conflux 6 | travel | 11 / 9 | entity | entity | high | 11 / 10 | 11 | 9 / 11 |
| `verdical_conflux_7` | verdical_conflux_7.png | yes | Verdical Conflux 7 | travel | 9 / 8 | entity | entity | high | 11 / 10 | 11 | 9 / 9 |
| `verdical_conflux_8` | verdical_conflux_8.png | yes | Verdical Conflux 8 | travel | 9 / 8 | entity | entity | high | 11 / 10 | 11 | 9 / 9 |
| `verdical_conflux_9` | verdical_conflux_9.png | yes | Verdical Conflux 9 | travel | 2 / 1 | entity | entity | high | 2 / 1 | 2 | 2 / 2 |
| `verdical_conflux_a` | verdical_conflux_a.png | yes | Verdical Conflux A | travel | 0 / 0 | entity | none | - | - | - | - |
| `verdical_conflux_b` | verdical_conflux_b.png | yes | Verdical Conflux B | travel | 0 / 0 | entity | none | - | - | - | - |
| `verdical_conflux_c` | verdical_conflux_c.png | yes | Verdical Conflux C | travel | 0 / 0 | entity | none | - | - | - | - |
| `verdical_conflux_d` | verdical_conflux_d.png | yes | Verdical Conflux D | travel | 0 / 0 | entity | none | - | - | - | - |
| `verdical_conflux_e` | verdical_conflux_e.png | yes | Verdical Conflux E | travel | 0 / 0 | entity | none | - | - | - | - |
| `verdical_conflux_f` | verdical_conflux_f.png | yes | Verdical Conflux F | travel | 0 / 0 | entity | none | - | - | - | - |
| `watercraft` | watercraft_v2.png | yes | Watercraft | travel | 9 / 4 | mixed | none | low | - | - | - |
| `waypoint` | waypoint_v2.png | yes | Waypoint | travel | 0 / 0 | entity | entity | medium | 1 / 1 | 1 | - |
| `waypoint_1` | waypoint_1.png | yes | Waypoint 1 | travel | 9 / 9 | entity | entity | medium | 9 / 9 | 9 | 9 / 9 |
| `waypoint_2` | waypoint_2.png | yes | Waypoint 2 | travel | 9 / 9 | entity | entity | medium | 9 / 9 | 9 | 9 / 9 |
| `waypoint_3` | waypoint_3.png | yes | Waypoint 3 | travel | 9 / 9 | entity | entity | medium | 9 / 9 | 9 | 9 / 9 |
| `waypoint_4` | waypoint_4.png | yes | Waypoint 4 | travel | 6 / 6 | entity | entity | medium | 6 / 6 | 6 | 6 / 6 |
| `waypoint_5` | waypoint_5.png | yes | Waypoint 5 | travel | 3 / 3 | entity | entity | medium | 3 / 3 | 3 | 3 / 3 |
| `waypoint_6` | waypoint_6.png | yes | Waypoint 6 | travel | 2 / 2 | entity | entity | medium | 2 / 2 | 2 | 2 / 2 |
| `waypoint_7` | waypoint_7.png | yes | Waypoint 7 | travel | 2 / 2 | entity | entity | medium | 2 / 2 | 2 | 2 / 2 |
| `waypoint_8` | waypoint_8.png | yes | Waypoint 8 | travel | 2 / 2 | entity | entity | medium | 2 / 2 | 2 | 2 / 2 |
| `waypoint_9` | waypoint_9.png | yes | Waypoint 9 | travel | 2 / 2 | entity | entity | medium | 2 / 2 | 2 | 2 / 2 |
| `waypoint_fs` | waypoint_fs.png | yes | Frontrer Station | travel | 7 / 7 | entity | entity | medium | 7 / 7 | 7 | 7 / 7 |

### Services

| key | image | meta | label | layer | uses / zones | kind | gather | conf. | DAT ents / zones | LSB pos. | markers matched |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `auctionhouse` | auctionhouse.png | yes | Auction House | services | 15 / 15 | entity | entity | high | 47 / 11 | 47 | 6 / 15 |
| `chocobonpc` | chocobostables.png | yes | Chocobo Porter | services | 4 / 4 | entity | entity | medium | 0 / 0 | 12 | 3 / 4 |
| `chocobostables` | chocobostables.png | yes | Chocobo Stables | services | 7 / 7 | mixed | entity | medium | 0 / 0 | 17 | 1 / 7 |
| `coalition_couriers` | coalition_couriers.png | yes | Couriers' Coalition | guilds | 1 / 1 | mixed | lsb_table | medium | - | - | - |
| `coalition_inventors` | coalition_inventors.png | yes | Inventors' Coalition | guilds | 1 / 1 | mixed | lsb_table | medium | - | - | - |
| `coalition_mummers` | coalition_mummers.png | yes | Mummers' Coalition | guilds | 1 / 1 | mixed | lsb_table | medium | - | - | - |
| `coalition_peacekeepers` | coalition_peacekeepers.png | yes | Peacekeepers' Coalition | guilds | 1 / 1 | mixed | lsb_table | medium | - | - | - |
| `coalition_pioneers` | coalition_pioneers.png | yes | Pioneers' Coalition | guilds | 1 / 1 | mixed | lsb_table | medium | - | - | - |
| `coalition_scouts` | coalition_scouts.png | yes | Scouts' Coalition | guilds | 1 / 1 | mixed | lsb_table | medium | - | - | - |
| `colosseum` | colosseum.png | yes | The Colosseum | services | 1 / 1 | static | none | - | - | - | - |
| `field_manual` | field_manual_v2.png | yes | Field Manual | services | 1 / 1 | entity | entity | high | 76 / 30 | 76 | 1 / 1 |
| `gobbiebox` | gobbiebox_v2.png | yes | Gobbie Mystery Box | services | 11 / 11 | entity | entity | medium | 16 / 13 | 13 | 9 / 11 |
| `grounds_tome` | field_manual_v2.png | yes | Grounds Tome | services | 13 / 4 | entity | entity | high | 120 / 30 | 120 | 5 / 13 |
| `inn` | inn.png | yes | Inn | services | 6 / 6 | mixed | none | low | - | - | - |
| `moogle_ephemeral` | moogle_ephemeral_v2.png | yes | Ephemeral Moogle | services | 0 / 0 | entity | entity | high | 10 / 8 | 9 | - |
| `moogle_magian` | moogle_magian_v2.png | no | - | - | 0 / 0 | entity | entity | high | 4 / 1 | 3 | - |
| `moogle_nomad` | moogle_nomad_v2.png | yes | Nomad Moogle | services | 3 / 3 | entity | entity | high | 20 / 9 | 18 | 3 / 3 |
| `pit` | pit.png | yes | The Pit | services | 1 / 1 | static | none | - | - | - | - |
| `residential` | residential.png | yes | Mog House | services | 19 / 18 | static | dat_rid | high | 46 / 21 | 46 | 10 / 19 |
| `synergyfurnace` | synergyfurnace_v2.png | yes | Synergy Furnace | services | 19 / 10 | entity | entity | high | 75 / 19 | 71 | 19 / 19 |

### Shops

| key | image | meta | label | layer | uses / zones | kind | gather | conf. | DAT ents / zones | LSB pos. | markers matched |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `armorshop` | armorshop.png | yes | Armor Shop | shops | 5 / 5 | mixed | entity | low | 0 / 0 | 245 | 3 / 5 |
| `furniture` | furniture.png | yes | Furniture Shop | shops | 1 / 1 | mixed | entity | low | 0 / 0 | 245 | 1 / 1 |
| `garmentsshop` | garmentsshop.png | yes | Garments Shop | shops | 4 / 4 | mixed | entity | low | 0 / 0 | 245 | 2 / 4 |
| `hatter` | hatter.png | yes | Hatter | shops | 1 / 1 | mixed | entity | low | 0 / 0 | 245 | 0 / 1 |
| `itemshop` | itemshop.png | yes | Item Shop | shops | 10 / 10 | mixed | entity | low | 0 / 0 | 245 | 4 / 10 |
| `jewelryshop` | jewelryshop.png | yes | Jeweler | shops | 2 / 2 | mixed | entity | low | 0 / 0 | 245 | 2 / 2 |
| `magicshop` | magicshop.png | yes | Magic Shop | shops | 13 / 11 | mixed | entity | low | 0 / 0 | 245 | 6 / 13 |
| `medicine` | medicine.png | yes | Medicine Shop | shops | 2 / 2 | mixed | entity | low | 0 / 0 | 245 | 0 / 2 |
| `musicshop` | musicshop.png | yes | Music Shop | shops | 1 / 1 | mixed | entity | low | 0 / 0 | 245 | 1 / 1 |
| `restaurant` | restaurant.png | yes | Restaurant | shops | 9 / 8 | mixed | entity | low | 0 / 0 | 245 | 5 / 9 |
| `weaponshop` | weaponshop.png | yes | Weapon Shop | shops | 9 / 9 | mixed | entity | low | 0 / 0 | 245 | 3 / 9 |

### Guilds

| key | image | meta | label | layer | uses / zones | kind | gather | conf. | DAT ents / zones | LSB pos. | markers matched |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `alchemist` | alchemist.png | yes | Alchemists' Guild | guilds | 2 / 2 | mixed | entity | medium | 0 / 0 | 1 | 0 / 2 |
| `blacksmith` | blacksmith.png | yes | Blacksmiths' Guild | guilds | 4 / 4 | mixed | entity | medium | 0 / 0 | 4 | 1 / 4 |
| `boneworker` | boneworker.png | yes | Boneworkers' Guild | guilds | 2 / 2 | mixed | entity | medium | 0 / 0 | 1 | 1 / 2 |
| `carpenter` | carpenter.png | yes | Carpenters' Guild | guilds | 2 / 2 | mixed | entity | medium | 0 / 0 | 2 | 1 / 2 |
| `culinarian` | culinarian.png | yes | Culinarians' Guild | guilds | 2 / 2 | mixed | entity | medium | 0 / 0 | 1 | 0 / 2 |
| `fisherman` | fisherman.png | yes | Fisherman's Guild | guilds | 3 / 3 | mixed | entity | medium | 0 / 0 | 12 | 1 / 3 |
| `goldsmith` | goldsmith.png | yes | Goldsmiths' Guild | guilds | 3 / 3 | mixed | entity | medium | 0 / 0 | 3 | 1 / 3 |
| `tanner` | tanner.png | yes | Leatherworkers' Guild | guilds | 2 / 2 | mixed | entity | medium | 0 / 0 | 1 | 0 / 2 |
| `weaver` | weaver.png | yes | Weavers' Guild | guilds | 3 / 3 | mixed | entity | medium | 0 / 0 | 3 | 1 / 3 |

### Conquest and campaign

| key | image | meta | label | layer | uses / zones | kind | gather | conf. | DAT ents / zones | LSB pos. | markers matched |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `campaign_fort` | campaignfort_v2.png | yes | Campaign Fort | spawns | 17 / 17 | mixed | none | low | - | - | - |
| `outpost` | outpost_v2.png | yes | Outpost | travel | 15 / 15 | entity | entity | high | 139 / 50 | 50 | 15 / 15 |

### Gathering points

| key | image | meta | label | layer | uses / zones | kind | gather | conf. | DAT ents / zones | LSB pos. | markers matched |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `excavating` | - | no | - | - | 41 / 4 | entity | entity | high | 36 / 6 | 163 | 28 / 41 |
| `harvesting` | harvesting_v2.png | yes | Harvesting Point | gathering | 167 / 14 | entity | entity | high | 100 / 16 | 285 | 109 / 167 |
| `logging` | logging_v2.png | yes | Logging Point | gathering | 194 / 17 | entity | entity | high | 122 / 19 | 504 | 176 / 194 |
| `mining` | mining_v2.png | yes | Mining Point | gathering | 294 / 17 | entity | entity | high | 169 / 20 | 325 | 202 / 294 |

### Treasure

| key | image | meta | label | layer | uses / zones | kind | gather | conf. | DAT ents / zones | LSB pos. | markers matched |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `chest` | treasure_chest_v2.png | yes | Chest | treasures | 286 / 27 | entity | entity | high | 36 / 30 | 293 | 202 / 286 |
| `coffer` | treasure_coffer_v2.png | yes | Coffer | treasures | 188 / 19 | entity | entity | high | 123 / 67 | 181 | 131 / 188 |

### Content entrances and objects

| key | image | meta | label | layer | uses / zones | kind | gather | conf. | DAT ents / zones | LSB pos. | markers matched |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `ambuscade` | ambuscade_v2.png | yes | Ambuscade Entrance | dungeons | 1 / 1 | entity | entity | high | 1 / 1 | 1 | 1 / 1 |
| `assault_seal` | assault_seal_v2.png | yes | Assault Seal | travel | 13 / 8 | entity | entity | low | 6 / 5 | 6 | 4 / 13 |
| `bcnm` | bcnm_v2.png | yes | Burning Circle | spawns | 1 / 1 | entity | entity | medium | 16 / 4 | 16 | 1 / 1 |
| `dynamis_d_hourglass` | dynamisdhourglass_v2.png | yes | Hourglass | dungeons | 4 / 4 | entity | entity | low | 8 / 4 | 8 | 4 / 4 |
| `dynamis_hieroglyphics` | dynamis_hieroglyphics_v2.png | yes | Heiroglyphics | dungeons | 10 / 10 | entity | entity | medium | 10 / 10 | 10 | 10 / 10 |
| `dynamis_hourglass` | dynamishourglass_v2.png | yes | Hourglass | spawns | 0 / 0 | entity | none | - | - | - | - |
| `dynamis_threshold` | dynamis_threshold_v2.png | yes | Somnial Threshold | dungeons | 14 / 14 | entity | entity | high | 10 / 10 | 10 | 10 / 14 |
| `martello` | - | no | - | - | 24 / 3 | entity | entity | high | 72 / 9 | 72 | 24 / 24 |
| `memory_receptacle` | memory_receptacle_v2.png | yes | Memory Receptacle | - | 58 / 5 | entity | entity | medium | 56 / 5 | 0 | 0 / 58 |
| `protocrystal` | homepoint_1_v2.png | yes | protocrystal | dungeons | 6 / 3 | entity | entity | high | 24 / 6 | 24 | 1 / 6 |
| `rieve_colonization` | rieve_colonization_v2.png | yes | Colonization Rieve | spawns | 58 / 14 | entity | entity | medium | 117 / 11 | 0 | 0 / 58 |
| `rieve_lair` | rieve_lair_v2.png | yes | Lair Rieve | spawns | 46 / 10 | entity | entity | low | 20 / 4 | 1 | 0 / 46 |
| `voidwatch_arrival` | - | no | - | - | 5 / 5 | static | none | - | - | - | - |
| `voidwatch_rift` | voidwatchnm_v2.png | yes | Planar Rift | spawns | 167 / 56 | entity | entity | high | 202 / 68 | 202 | 150 / 167 |

### Dungeon mechanisms

| key | image | meta | label | layer | uses / zones | kind | gather | conf. | DAT ents / zones | LSB pos. | markers matched |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `afflictor` | afflictor_v2.png | yes | The Afflictor | mechanisms | 6 / 1 | entity | entity | medium | 6 / 1 | 6 | 2 / 6 |
| `geyser` | geyser_v2.png | yes | Active Geyser | mechanisms | 3 / 1 | entity | entity | low | 0 / 0 | 6 | 3 / 3 |
| `lever` | lever_v2.png | yes | Lever | mechanisms | 6 / 1 | entity | entity | high | 6 / 1 | 6 | 3 / 6 |
| `mute` | mute_v2.png | yes | The Mute | mechanisms | 6 / 2 | entity | entity | medium | 5 / 2 | 5 | 2 / 6 |
| `straneapparatus` | straneapparatus_v2.png | no | - | - | 0 / 0 | entity | entity | high | 10 / 10 | 10 | - |

### Quest and ??? points

| key | image | meta | label | layer | uses / zones | kind | gather | conf. | DAT ents / zones | LSB pos. | markers matched |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `geas_fete_pop` | questionmarks_v2.png | yes | ??? | spawns | 33 / 3 | entity | entity | medium | 68 / 3 | 60 | 30 / 33 |
| `lost_article` | lost_article_v2.png | yes | Lost Article | quests | 45 / 11 | entity | entity | medium | 12 / 12 | 12 | 5 / 45 |
| `pop` | questionmarks_v2.png | yes | ??? | spawns | 30 / 2 | entity | entity | medium | 217 / 10 | 202 | 28 / 30 |
| `questionmarks` | questionmarks_v2.png | yes | ??? | - | 7 / 7 | entity | entity | low | 1775 / 240 | 1084 | 7 / 7 |
| `seed_afterglow` | questionmarks_v2.png | yes | Seed Afterglow | quests | 12 / 3 | entity | entity | medium | 21 / 4 | 21 | 6 / 12 |
| `seed_fragment` | questionmarks_v2.png | yes | Seed Fragment | quests | 3 / 3 | entity | entity | medium | 4 / 4 | 4 | 2 / 3 |

### Zone transitions and map links

| family | label | keys (used) | uses / zones | kind | gather |
|---|---|---|---|---|---|
| `drop_*` | Drop to | 52 (27) | 49 / 11 | static | none |
| `land_*` | Land from | 52 (27) | 53 / 12 | static | none |
| `map_*` | - | 52 (31) | 369 / 40 | static | none |
| `map_from_*` | One-way to | 52 (11) | 27 / 12 | static | none |
| `map_to_*` | One-way from | 52 (13) | 114 / 21 | static | none |
| `teleporter` | Teleport to | 1 (1) | 15 / 6 | mixed | none |
| `teleporter_*` | Teleport to | 13 (13) | 87 / 10 | mixed | none |
| `zone` | - | 1 (1) | 302 / 135 | static | dat_rid |
| `zone_*` | - | 10 (10) | 341 / 81 | static | dat_rid |
| `zone_from` | One-way to | 1 (1) | 7 / 3 | static | dat_rid |
| `zone_from_*` | One-way to | 10 (3) | 13 / 11 | static | dat_rid |
| `zone_to` | One-way from | 1 (1) | 13 / 11 | static | dat_rid |
| `zone_to_*` | One-way from | 10 (4) | 12 / 12 | static | dat_rid |

`zone_*`, `zone_to_*` and `zone_from_*` can take positions from the RID `z` boxes (302 `zone` markers: 156 within 60 px of a box). The number or one-way direction on each is chosen by hand. `map_*`, `drop_*` and `land_*` have no entity and no verified RID box; RID `m` boxes might be the floor-link triggers, which I did not check. `teleporter_*` letters pair a source with a destination; the doors and lamps under them are RID `_` boxes or LSB door NPCs, but the pairing is editorial.

## Mismatches

Referenced in zone files, no metadata (the marker is silently skipped at runtime):

| key | uses / zones | what it is |
|---|---|---|
| `unity_arrival` | 49 / 49 | where a Unity warp drops you |
| `excavating` | 41 / 4 | `Excavation Point` |
| `martello` | 24 / 3 | Abyssea `XX-NN Martello` |
| `voidwatch_arrival` | 5 / 5 | Voidwatch arrival spot |
| `geomantic_reservoir` | 2 / 2 | `Geomantic Reservoir` (27 zones in retail) |
| `geomagnetic_reservoir` | 1 / 1 | same entity, second spelling |

Images with no metadata: `moogle_magian_v2.png` (`Magian Moogle`, Ru'Lude Gardens) and `straneapparatus_v2.png` (`Strange Apparatus`, 10 dungeons).

Metadata whose image is missing: `bivouac.json` points to `bivouac.png`, which exists only as `addons/remapster/img/markers/big/bivouac.png`. The runtime looks in `addons/remapster/img/markers/` and `addons/remapster/img/markers/transitions/`, never in `big/`.

`addons/remapster/img/markers/big/` (21 files) is referenced by nothing. It holds larger versions of some icons and art that has no marker yet: six colonization obstacles (`barrier`, `bedrock`, `ice`, `monolithicboulder`, `palm`, `root`) and `lair_rieve`. The colonization art lines up with retail names: Knotted Root, Bedrock Crag, Broadleaf Palm, Icy Palisade, Monolithic Boulder, Grimy Boulders.

Labels that look wrong:

- `pincerstone` tooltip is "Undulating Confluence".
- `waypoint_fs` tooltip is "Frontrer Station".
- `dynamis_hieroglyphics` tooltip is "Heiroglyphics".
- `zone_to` says "One-way from" and `zone_from` says "One-way to" (also in the numbered files). Maybe intended (the label names the far end), maybe swapped.
- `homepoint` says "Homepoint 1"; `protocrystal` says "protocrystal".

Unused: 177 keys have metadata but no placed marker. 169 are transition variants (`drop_*`, `land_*`, `map_*` letters past the ones in use). The other 8: `bivouac`, `dynamis_hourglass`, `moogle_ephemeral`, `rune_of_transfer`, `verdical_conflux_a`..`_f` (no retail conflux has a letter), `waypoint`.

Shared art, by design or not: `chocobonpc` uses `chocobostables.png`; `grounds_tome` uses `field_manual_v2.png`; `pop`, `geas_fete_pop`, `seed_afterglow` and `seed_fragment` use `questionmarks_v2.png`; `translocator` uses the Eschan portal art; `protocrystal` uses `homepoint_1_v2.png`; `promyvion_exit` uses `teleporter_v2.png`. `maw_*_left` and `_right` are one image mirrored by a negative width.

## Gaps

Retail entities with an obvious icon that Remapster places in fewer zones than exist (from the "DAT ents / zones" column against "uses / zones"):

- `field_manual`: 30 zones in retail, 1 placed (`auto_data.json` has 15 live captures waiting to be placed).
- `grounds_tome` 30 / 4, `geomagnetic_fount` 39 / 24, `survival_guide` 98 / 83, `unity_junction` 52 / 40, `voidwatch_rift` 68 / 56, `moogle_nomad` 9 / 3, `synergyfurnace` 19 / 10, `outpost` 17 field zones / 15.
- No icon at all for: Porter Moogle (18 towns), Ergon Locus (12 Adoulin zones), Clamming Point (Bibiki Bay), Runic Portal (Whitegate and 5 zones), Cermet Headstone, Rendezvous Point, the RoE/Unity/Trust NPCs.

## Rules I am least sure of

| key | why |
|---|---|
| `promyvion_exit` | Exits have no DAT name; 0 of 22 markers sit on an LSB NPC. Needs a capture. |
| `translocator` | No retail entity is named Translocator in zone 279 or any sub-zone list. |
| `geyser` | Only "" rule; picks LSB `blank` NPCs in Dangruf Wadi, which includes other props. |
| `rieve_colonization`, `rieve_lair` | Names are right, but LSB has no positions for them (0 matched). RID `_` boxes are a likely source, unverified. |
| `dynamis_d_hourglass` | Chosen because Enigmatic Footprints is the nearest named entity to all 4 markers. |
| `assault_seal` | Right for the five Runic Seal zones; the Salvage remnant markers have no matching entity. |
| `campaign_fort`, `watercraft`, `inn` | No stable entity found; hand placement. |
| shops (11 keys) | The rule finds every vendor (245 positions); splitting by stock type is not implemented and vendor names carry no role. |
| `waypoint_N` | Number = rank of the entity index. All 51 hand-placed markers match an LSB position when LSB joins to the DAT by rank within the name (LSB ids lag by 2 in Yahse). Checked with `tools/gatherers`, 2026-12-14. |
| `maw_abyssea_*` vs `maw_present_*` | Jugner Forest and North Gustaberg have both kinds; the zone list alone cannot tell them apart. |

## Decisions for the owner or the artist

1. Add metadata and art for `excavating`, `martello`, `unity_arrival`, `voidwatch_arrival`, and one key for Geomantic Reservoir (then fix the zone files that use the other spelling).
2. Add metadata for `moogle_magian` and `straneapparatus`, or delete the images.
3. Move or copy `bivouac.png` out of `big/`, or point `bivouac.json` elsewhere. Decide what `big/` is for.
4. `homepoint` (unnumbered, one use in Xarcabard [S]): keep it or switch that marker to `homepoint_1`.
5. `verdical_conflux_a`..`_f`: no retail conflux has a letter. Keep for future use or delete.
6. `left`/`right` maw variants: the gatherer cannot choose; default to `left` and let the artist flip.
7. New icons wanted? Porter Moogle, Ergon Locus, Runic Portal, Clamming Point, RoE/Unity/Trust NPCs.
8. Whether to place `zone_*` markers from RID boxes automatically. The positions are exact; the numbering is not derivable. `tools/gatherers` now writes `zone` markers from the RID into `zones/<zone>/exits.generated.json`. Owner, 2026-12-14: one-way direction (`zone_to`, `zone_from`) and the `zone_N` numbers stay editorial and hand-picked, and at merge the hand-placed position wins.
9. Fix the labels listed under Mismatches.
