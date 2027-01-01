# Map ornament survey

**This survey is of the hand-drawn maps of the first addon, as they were on 2026-12-14.** `addons/remapster/img` and `addons/remapster/metadata` below are folders of that addon. They are not in this repository, so the scripts named here that read them run only where somebody has put those folders back ([docs](../README.md)).

The hand-drawn maps carry a lot on top of the floor plan: a title ribbon, a compass, the lettered grid, exit names with arrows, shop names on leader lines, puzzle hints, sea names in spaced capitals, handwritten notes. Generated SVG maps will need the same things. This page lists every kind I found, how often it appears, and whether a generator can produce it from game data, can produce half of it, or has to leave it to a person.

The format for storing ornaments is in [`format.md`](format.md). The machine-readable generator rules are in [`ornament-rules.yaml`](ornament-rules.yaml).

## How I looked

- **By eye: 75 hand-drawn maps and 4 stand-ins.** Towns (230, 231, 234, 238_1, 245, 248, 252, 50, 256, 26_1), fields (100, 103, 106, 110, 111, 116, 120, 123, 130, 51, 261, 265, 5_1, 7, 33), dungeons and multi-floor dungeons (141, 143_1, 147_1, 149, 151_1, 151_2, 151_4, 157_1, 159_1, 159_3, 167_2, 173_1, 174_2, 176_1, 192_1, 195_1, 195_2, 196_1, 197_1, 200_2, 9_1, 9_5), [S] zones (80, 82, 87, 99_1), Abyssea (15, 45, 132, 215), Adoulin (258, 259_1, 268_1, 274_1), instanced and endgame areas (4_1, 77_1, 72_1, 54_1, 37_1, 38_1, 38_3, 182_1, 279_3, 16, 288, 291_1, 292_1, 292_8, 185, 209_1), and the ship and airship stand-ins (220, 223, 3, 46). Detail crops at full size for each type below.
- **By script: all 437 hand-drawn maps** (every 2048 px image in `addons/remapster/img/maps` except `123_OLD` and `no_map`). [`scan_art.py`](../../tools/ornaments/scan_art.py) runs Tesseract over each map, groups words into labels, samples the ink colour of each label, and template-matches the compass, the banner's scroll end and the floor-stack diamond against Castle Oztroja map 1. It also records the edge style and paper colour. Run it from the repo root with `python3 -I tools/ornaments/scan_art.py <Windower>/res/zones.lua > scan.json`; it takes about 50 s and prints the summary used below.
- **Against Remapster.** I compared the OCR'd exit labels with the transition markers in `addons/remapster/metadata/zones/*.json`, and listed what the addon already draws at runtime (markers, overlays, margins, legend) so the ornaments don't duplicate it.
- **Against the client.** I read the RID chunks of all zone model DATs (zones 0-299) and the entity-name lists of a few zones on the retail install, to check which texts and positions the client holds.

OCR misses decorative text (spaced-capital sea names, handwriting, some light italics), so OCR counts are lower bounds. The 291 stand-in maps (about 512 px, in-game style) have no ornaments of their own and are left out.

## Totals

| | count |
|---|---|
| hand-drawn maps scanned | 437 (178 zones; 325 maps belong to multi-map zones) |
| torn edge / clean edge | 380 / 57 |
| title banner found | 425 (409 top, 16 bottom) |
| compass found | 375 (302 bottom-right, 68 bottom-left, 5 elsewhere) |
| floor-stack indicator | 95 maps in 18 zones |
| labels OCR'd | 1,518 on 437 maps |
| of which exit labels (text is a zone name) | 381 on 182 maps; 342 name a destination of a transition marker on the same map |
| of which "Residential Area" | 21 labels on 15 maps |
| of which door, gate or wall names | 32 on 26 maps |
| of which puzzle callouts (password, lever) | 5 on 4 maps |
| of which named floor links (elevator, ramp, stairs) | 12 on 12 maps |
| of which "The Kingdom of ..." headers | 7 (9 by eye) |
| other names (buildings, streets, regions, water, relief) | 741: 427 in dark ink, 286 in the light italic, 21 blue, 7 red |
| unfinished (in-game map pasted on parchment, no banner, no compass) | 12: the cloisters 201-211 and 292_8 |

Remapster markers already on the hand-drawn maps, for comparison: 610 `zone` exits, 439 `map_*` floor links, 49 `drop_*` and 49 `land_*`, 53 `teleporter_*`, 19 `residential`.

## What Remapster already draws at runtime

The ornaments must not draw these a second time.

| runtime feature | what it draws | effect on ornaments |
|---|---|---|
| transition markers (`zone`, `map_*`, `drop_*`, `land_*`, `teleporter_*`, `residential`) | clickable icon at each exit or floor link, tooltip "→ zone - floor" | On generated maps the zone-line exit label replaces the `zone` icon and takes its click and tooltip (owner decision, see below). Floor-link labels are generated hidden where a `map_*` marker exists; the art only labels 12 of them. |
| POI markers (shops, guilds, home points, chests...) | icons | Building callouts name the building; the icon stays a marker. |
| margins (`addons/remapster/metadata/margins`, `addons/remapster/img/margins/*_<style>.png`) | the grid border strips, pinned to the screen edge when panned | The generated grid border must match the margin images per style (default, abyssea, dynamis, escha, shadowreign, woe), or the margins must be rendered from the same theme. |
| overlays (`addons/remapster/img/overlays`, 25 files) | toggleable route lines with names (Beaucedine "Vahzl Trail", Delkfutt "Tower Climb"), Ru'Aun teleport arrows, Delve and Sortie layers | Routes stay overlays, or move to `route` ornaments on the `routes` layer. Not part of the base art. |
| legend (`addons/remapster/mapping/legend.lua`) | key for markers with a `legend` text (chest, coffer) in 6 zones | Art legends are for map-specific symbols ("Monastic Cavern Entrances") only. |
| player, party, NPC dots, cursor, buttons, coords text | | none |

## Catalogue

Each entry: what it looks like, its parts, typical text, where it sits, how often, examples (map and approximate centre in 2048 px), and the verdict. **auto**: data gives position and text. **partial**: data gives one of them, or candidates. **manual**: a person places it. Rule ids refer to [`ornament-rules.yaml`](ornament-rules.yaml). Crops are in [`assets/examples/ornaments/`](../../assets/examples/ornaments/) and are regenerated with [`make_examples.py`](../../tools/ornaments/make_examples.py).

### Map furniture

#### Parchment

![parchment default](../../assets/examples/ornaments/parchment-default.jpg) ![shadowreign](../../assets/examples/ornaments/parchment-shadowreign.jpg) ![abyssea](../../assets/examples/ornaments/parchment-abyssea.jpg) ![escha](../../assets/examples/ornaments/parchment-escha.jpg) ![dynamis](../../assets/examples/ornaments/parchment-dynamis.jpg) ![woe](../../assets/examples/ornaments/parchment-woe.jpg)

Aged paper with stains, under everything. Six palettes: default yellow, [S] grey-beige, Abyssea pink-purple, Escha grey, Dynamis dusky brown, Walk of Echoes/Odyssey brown with a painting (see backdrop). Every map. The palette matches the zone's `style` in `addons/remapster/metadata/zones` (abyssea 9 zones, dynamis 14, shadowreign 25, escha 2, woe 2).
**auto** (`furniture.parchment`): theme from the zone style.

#### Edge

![torn](../../assets/examples/ornaments/grid-corner-torn.jpg) ![clean](../../assets/examples/ornaments/grid-corner-clean.jpg)

Burnt, torn border or a clean straight one with a thin dark frame. 380 torn, 57 clean. All clean maps are towns (230-257, 48, 50, 53, 80, 87, 94, 248, 249, 252, 26), Dynamis town clones (185-188, 294-297, 42), Outer Ra'Kaznar [U1] (275) or unfinished.
**auto** (`furniture.edge`): clean for towns, torn otherwise.

#### Grid

Lettered frame A-O across, 1-15 down, on all four sides, and faint cell lines over the whole map. 32-unit cells (128 px) from a 16-unit margin, the same as Remapster's coordinate readout. Every map.
The game's own maps have the letters on the same four sides, in the strip outside the grid, with capitals 6 units high (230, 104, 151, 240, 26 and 9 looked at, 2026-12-24). They also have a narrow bar of dark and light half cells between the letters and the grid, and go on with the cell lines through the strip. Generated maps have the letters, the ruler and the lines through the strip (SPEC 44).
**auto** (`furniture.grid`). The runtime margins draw the same border strips again when panning, so the two must share a style.

#### Title banner

![plain banner](../../assets/examples/ornaments/banner-plain.jpg)
![banner with subtitle](../../assets/examples/ornaments/banner-subtitle.jpg)

A scroll ribbon with the zone name in capitals. Multi-map zones add a second, paler ribbon below with "Map #1", "Map #1 - First Floor", "Floor #1", a tower name ("Lily Tower") or an area ("North", "Perdition A-3"). 425 maps; 409 at the top (usually centred, sometimes left or right), 16 at the bottom (Abyssea - Konschtat, Kuftal Tunnel, Outer Ra'Kaznar, Temple of Uggalepih...). Examples: 230 (560, 200), 151_1 (1023, 302), 274_1 (1350, 1750).
**auto** (`furniture.banner`): title from the client zone name, "Map #n" from the map order, placed top centre unless the floor is in the way. Floor names ("First Floor") are not in the client data, so they are overrides. Exceptions: the three Delkfutt's Tower zones share the title DELKFUTT'S TOWER, Inner and Outer Horutoto are HORUTOTO RUINS with the tower as subtitle, Walk of Echoes [P2] is ODYSSEY SHEOL, and Temenos and Apollyon add the wing ("TEMENOS - NORTH").

#### Floor-stack indicator

![floor stack](../../assets/examples/ornaments/floor-stack.jpg)

A column of flat diamonds to the right of the banner, one per level, the current one dark. 95 maps in 18 zones: Castle Oztroja and Oztroja [S], the Delkfutt's Towers, Palborough Mines, Castle Zvahl, Tavnazian Safehold, Pso'Xja, Temenos, Dynamis - Tavnazia, Ra'Kaznar. 1 to 7 levels. Example: 151_1 (1590, 340), 5 levels, the second from the bottom dark (corrected 2026-12-24; it said 4, bottom one dark). Castle Oztroja has 7 maps but shows 5 levels, so a level is a vertical storey, not a map.
**partial** (`furniture.floor_stack`): the collision mesh gives each map's floor height, so a generator can propose the order and count; whether a zone gets a stack, and how maps group into levels, is the artist's call.

#### Compass rose

![compass](../../assets/examples/ornaments/compass.jpg)

Eight-point star in a double ring, north spike longest. 375 maps: 302 bottom-right, 68 bottom-left, 4 top-left (Bastok Markets [S], Sauromugue Champaign...). None on Promyvion, Walk of Echoes, Apollyon, the cloisters and 292_8. The maps of the cloisters and 292_8 are unfinished, with no banner either. Example: 151_1 (1726, 1740).
**auto** (`furniture.compass`): bottom-right unless something is there. mapgen draws it since 2026-12-24 ([its spec](../mapgen/SPEC.md), section 45). Its middle is on a crossing of the grid's lines, two cells from the outer line. mapgen follows the hand-drawn maps and gives Promyvion, Walk of Echoes and Apollyon none. The cloisters get one (Akaden, 2026-12-24): their hand-drawn maps are unfinished.

#### Nation header

![nation header](../../assets/examples/ornaments/nation-header.jpg)

"The Kingdom of / SAN D'ORIA" with the crest in a square below. On the starting-area fields facing the capital: West and East Ronfaure, North and South Gustaberg, West and East Sarutabaruta, and the [S] versions of East Ronfaure, North Gustaberg and West Sarutabaruta. Example: 100 (1690, 450).
**partial** (`furniture.nation_header`): text and crest follow from the zone's nation; the list of zones and the placement are choices.

#### Legend box

![legend](../../assets/examples/ornaments/legend-box.jpg)

A small framed box with a symbol and "Monastic Cavern / Entrances". 6 maps: Davoi (149), Beaucedine Glacier (111), Western Altepa (125), Wajaom (51), Bhaflau Thickets (52_1), Mount Zhayolm (61). Example: 149 (370, 510). Each one explains a symbol drawn at several entrances to one neighbouring zone.
**partial** (`furniture.legend`): a map with three or more zone lines to the same destination is a candidate. Not the same as the runtime legend, which lists chest and coffer icons.

#### Backdrop art

![backdrop](../../assets/examples/ornaments/backdrop-art.jpg)

A painted scene under the parchment: Walk of Echoes (182) and Odyssey (279) show a monster and fire. Those two zones have 38 maps.
**manual**.

#### Context ghost

![context ghost](../../assets/examples/ornaments/context-ghost.jpg) ![unreachable part](../../assets/examples/ornaments/context-ghost-unreachable.jpg)

Faint outlines of things that are not this floor: the Delkfutt's Tower silhouette around map 1 (157_1, 1020, 1030), the unreachable half of Rala Waterways [U] (259_1, 1580, 900), Upper Jeuno's ring roads in Lower Jeuno (245, 1100, 500).
**partial** (`furniture.context`): the collision data can draw any other floor or neighbouring zone faded; which one is a choice.

### Per-map annotations

#### Zone exit label

![exit](../../assets/examples/ornaments/exit-label.jpg) ![field exit from a town](../../assets/examples/ornaments/exit-label-city-field.jpg) ![sublabel](../../assets/examples/ornaments/exit-label-sublabel.jpg) ![tower sublabel](../../assets/examples/ornaments/exit-label-tower-sublabel.jpg)

The neighbouring zone's name in a large serif, one or two lines, with a thin arrow pointing out of the map. The arrow sits between the corridor end and the text. Optional small line below: "(Map #2)" when the destination has several maps, "(Exit)" for a one-way exit, "(Lilac Tower)" for the part of the destination. Ink: dark brown in fields and dungeons; in towns, red for exits to fields and dungeons and dark brown for exits to other town zones. Some cities give the town-side names in a larger size ("Port San d'Oria"). 381 OCR'd on 182 maps; with building callouts, the most common annotation. Label centres sit a median 194 px (48 map units) from the exit, quartiles 157-283 px.
Examples: 151_1 Meriphataud Mountains (420, 1010), 230 West Ronfaure (690, 1360) in red, 261 Sih Gates (Map #2) (870, 1700), 116 Outer Horutoto Ruins (Lilac Tower) (720, 370). Some exits use a long leader line instead of an arrow: 50 Wajaom Woodlands (770, 1610).
**auto** (`exit.zone_line`). The zone line is a RID box in the zone model DAT, and its linked id names the arrival box in the destination zone. Ids are unique across zones: 844 of the client's 845 linked zone lines resolve to exactly one zone, so the destination and its name (EN and JP) come from the client with no third-party data. The style follows from the zone kinds. Placement is a heuristic (48 units out along the exit direction) that people will adjust; the sublabels "(Exit)" and "(Lilac Tower)" are manual.

#### Residential Area

![residential](../../assets/examples/ornaments/exit-label-residential.jpg)

"Residential Area" in blue-grey with a blue arrow, at Mog House entrances. 21 labels on 15 town maps. Example: 230 (1760, 400).
**auto** (`exit.residential`): Mog House entrances are RID boxes `zmr*`/`zms*`, present in exactly 21 zones, all towns.

#### Passage stub

The corridor's double line fading out where it leaves the map, at zone lines and at floor seams. Every exit and floor link in the line-drawn dungeons, for example the three unlabelled stubs on 151_1 (865, 815), (1260, 990), (1150, 1320) that lead to maps 6, 2 and 5.
**auto** (`exit.passage_stub`, `floor_link.passage_stub`). Arguably part of the SVG geometry styling rather than an ornament; I kept it as an ornament so a person can turn one off.

#### Floor link

![ramp](../../assets/examples/ornaments/floor-link-ramp.jpg) ![elevator](../../assets/examples/ornaments/floor-link-elevator.jpg)

Where a passage leads to another map of the same zone. The art rarely labels these (12 OCR'd), because Remapster's lettered `map_*` markers already do. When it does: "↓ Ramp B (Map #2)" with a down-arrow and a leader (26_1, 760, 800), "Elevator (Third Floor)" with a leader to the lift (143_1, 1360, 1000), "Elevators" as an area label (274_1, 1130, 820), stairs on Upper Delkfutt's.
**auto** for the position and "Map #n" (`floor_link.seam`): the collision mesh tags every floor triangle with a map id, and the edges between two map ids are the links. On Oztroja map 1 the three seams land within 10-20 px of the hand-placed `map_a`, `map_c`, `map_d` markers. The label is generated hidden. Names like "Ramp B" are manual. Lifts are **partial** (`floor_link.elevator`): RID `@` boxes give the position (16 in the client, one in Palborough); the floor they reach is manual.

#### Puzzle callout

![password](../../assets/examples/ornaments/callout-password.jpg) ![lever](../../assets/examples/ornaments/callout-lever.jpg)

Dot on the object, thin straight or bent leader, label in serif, smaller sublabel in parentheses: "Password #1 (Fourth Floor)", "Lever Combination (Second Floor)". 5 on 4 maps (Castle Oztroja and Oztroja [S]). Examples: 151_1 (1270, 1110), 151_2 (1400, 1320).
**partial** (`callout.entity`): the object is a named entity (Oztroja has 4 "Brass Statue" entities), so its position comes from a live capture (own data), or from LandSandBoat at build time as fallback 2 where no capture exists yet. The wording explains the puzzle and is a person's.

#### Door, gate and wall names

![door](../../assets/examples/ornaments/door-label.jpg) ![named gate](../../assets/examples/ornaments/door-label-named-entity.jpg)

Light grey italic name with a short leader to a door drawn across the corridor: "Mythril Door", "Gold Door", "Cracked Wall", "Ornamental Door", "Banishing Gate #1". 32 on 26 maps, mostly Sea Serpent Grotto, Garlaige Citadel, Horutoto, Uggalepih, and town gates. Examples: 176_1 (880, 1400), 200_2 (700, 760).
**partial** (`door.named`): the door's RID `_` box gives the position. The text comes from the entity name when the client names the door: Garlaige has exactly "Banishing Gate #1-#3", Inner Horutoto has 5 "Cracked Wall". Sea Serpent Grotto's Mythril, Gold and Silver doors have no such names in the client, so their text is manual.

#### Building and shop callout

![building](../../assets/examples/ornaments/building-callout.jpg)

The towns' main annotation: shop, guild, inn and landmark names in dark serif, stacked in tidy columns beside the town, each with a thin leader that runs horizontally and bends once into the building. Examples: 230 Lion Springs Tavern (1180, 400), Raimbroy's Grocery (210, 550); 238_1 Culinarians' Guild; 248 Mayor's Residence. Roughly 10-20 per town map; OCR found 427 dark labels in all, most of them these.
**partial** (`building.door_name`): many buildings have a named door entity (`Door:"Lion Springs"`, `Door:Chocobo Stables` in Southern San d'Oria) and a RID box for it. The names are often shorter than the art's, and the column layout needs a layout pass.

#### Street, square and district names

![street](../../assets/examples/ornaments/street-name.jpg) ![rotated](../../assets/examples/ornaments/street-name-rotated.jpg)

Italic serif set inside the geometry, sometimes rotated along a street: "Lion Square", "Pikeman's Way", "Victory Square", "Ore Street", "Victory Gate" (vertical), "Laborman's Way". Towns and some dungeons ("Vault", "Quay" in Norg). Examples: 230 Lion Square (1680, 810), 50 Victory Gate (540, 1090, rotated 270°).
**manual**: no client source found. The OCR scan can seed positions and text when migrating a map.

#### Region names

![region](../../assets/examples/ornaments/region-name.jpg) ![outpost](../../assets/examples/ornaments/outpost-callout.jpg)

Light grey italic, two lines, no leader, inside or beside the area it names: "Secret Sands", "Gausebit Mountains", "Brutus's Field", "First Plane", "Celestial Capital". Fields, Promyvion, Apollyon, Al'Taieu. Also conquest outposts: "Outpost" in the same light italic, with a leader to a small square: 100 (700, 1190), 103 (900, 740). Example: 103 Secret Sands (215, 900).
**manual**. Outposts are **partial**: the outpost NPCs give the position, from a live capture or, until one exists, LandSandBoat at build time (fallback 2).

#### Water names

![sea](../../assets/examples/ornaments/sea-name.jpg) ![river](../../assets/examples/ornaments/river-name.jpg)

Seas, bays and straits in an uncial-style face, spaced capitals, often over three lines and curved with the coast: "SEA OF ZAFMLUG", "BASTORE SEA", "PAMTAM STRAITS", "BIBIKI BAY". Rivers, lakes, creeks, springs and ponds in light italic along or beside the water: "Zanbibi River", "Lake Mechieume", "Groaning Pond". 48 OCR'd on 31 maps, more in reality since OCR misses the uncial face. Examples: 103 SEA OF ZAFMLUG (780, 1590), 116 Zanbibi River (1600, 780).
**partial** (`water_name.polygon`): water is a terrain material in the collision mesh, so a generator can find each water body and a place for its name. The names are manual.

#### Mountain and relief names

![mountain](../../assets/examples/ornaments/mountain-name.jpg)

Light italic with wide letter spacing over the drawn mountains: "Mount Yuhtunga", "Bearclaw Pinnacle", "Thousandfall Ridge", "Zegham Hill". 13 OCR'd. Example: 123 (1450, 430).
**manual**.

#### One-way arrows

![one way](../../assets/examples/ornaments/one-way-arrows.jpg)

Tiny red arrows on a path, pointing the way you can go: drops and ledges inside one map. Davoi (149, 900, 1050), Jugner Forest [S], Crawlers' Nest, Sea Serpent Grotto, Temple of Uggalepih, Uleguerand Range, Arrapago Reef, Sih Gates. Not the same as Remapster's `drop_*`/`land_*` markers, which mark drops to another map.
**partial, unverified** (`one_way.drop`): a height step between neighbouring floor triangles that is too high to climb back might find them. Not tested.

#### Pictograms

![pictogram](../../assets/examples/ornaments/landmark-pictogram.jpg)

Small drawings of a landmark: watchtowers and the Judenah signal tower in Wajaom (51, 530, 640), the Spire of Holla in Promyvion - Holla, a torii at Reisenjima Sanctorium, ships and docks. Usually with a light italic name and leader.
**manual**.

#### Terrain stamps

![stamps](../../assets/examples/ornaments/terrain-stamps.jpg)

Trees, palms, grass tufts, ripples, mountain ranges and jungle canopy stamped over and around the fields. Reisenjima and Uleguerand draw scenery mountains outside the walkable area. Nearly every field map; dungeons have none. Example: 100 (930, 660).
**partial, unverified** (`terrain_stamp.scatter`): a scatter by terrain class can fill areas; the hero stamps are the artist's. Whether the collision materials or model placements say "forest" well enough is untested.

#### Dashed trails

Dashed lines for paths through rough ground or snow: Valkurm Dunes, Uleguerand Range. Distinct from the runtime route overlays (red dashes with names), which are not in the base art.
**manual** (`route`).

#### Handwritten note

![note](../../assets/examples/ornaments/handwritten-note.jpg)

A tilted block in a handwriting face with an underlined heading and a red curved leader to the place it explains: "Brass Statue Passwords: Domi, Haqa, ... NOTES: - Case-sensitive, apparently - Changes every day?! - Watch out for the drop!!". One map: 151_4 (1620, 940).
**manual**.

#### Sea route callout

![sea route](../../assets/examples/ornaments/callout-sea-route.jpg)

A callout with a small line above the name: "Sea Route to / Purgonorgo Isle", leader and dot to the dock. Bibiki Bay (4_1, 1460, 1050; 4_2).
**partial** (`callout.sea_route`): the ferry NPC gives the position; the destination is known per dock.

### Not ornaments, but on the art

- **Fills.** Buildings in gold, water in blue-grey or green, grass areas in green, rooms in pale cream. These are SVG geometry styling, not ornaments.
- **Ships and airships** (1, 3, 46, 47, 58, 59, 220, 221, 223-228) are stand-ins: the in-game map with the Square Enix copyright line. Nothing to carry over.
- **Unfinished maps** (201_2, 202, 203_2, 207_2, 209, 211, 292_8): the in-game map pasted on parchment, no banner or compass.

## Verdicts

| type | verdict | rule | data for position | data for text |
|---|---|---|---|---|
| parchment | auto | furniture.parchment | n/a | n/a (theme from zone style) |
| edge | auto | furniture.edge | n/a | n/a (zone kind) |
| grid | auto | furniture.grid | map record | fixed |
| title banner | auto (floor names manual) | furniture.banner | fixed slot, moved off the floor | client zone name; map number |
| floor stack | partial | furniture.floor_stack | fixed slot | levels from floor heights, artist confirms |
| compass | auto | furniture.compass | free corner | n/a |
| nation header | partial | furniture.nation_header | manual | nation of the zone |
| legend box | partial | furniture.legend | free corner | destination zone name |
| backdrop | manual | | | |
| context ghost | partial | furniture.context | collision outline of another floor | n/a |
| zone exit label | auto | exit.zone_line | RID zone-line box | client zone name via the RID link |
| Residential Area | auto | exit.residential | RID `zmr`/`zms` boxes | fixed |
| passage stub | auto | exit.passage_stub, floor_link.passage_stub | RID box, map-id seam | n/a |
| floor link | auto (hidden by default); names manual | floor_link.seam | map-id seam in the collision | map number |
| elevator | partial | floor_link.elevator | RID `@` box | "Elevator"; target floor manual |
| puzzle callout | partial | callout.entity | named entity (live capture; LSB fallback 2) | manual |
| door / gate / wall name | partial | door.named | RID `_` box | entity name when it names the door |
| building callout | partial | building.door_name | RID `_` box of `Door:<name>` | entity name, often shortened |
| street / square name | manual | | | |
| region name | manual (outposts partial) | | outpost NPC | |
| water name | partial | water_name.polygon | water material in the collision | manual |
| relief name | manual | | | |
| one-way arrow | partial, unverified | one_way.drop | height steps in the collision | n/a |
| pictogram | manual | | | |
| terrain stamps | partial, unverified | terrain_stamp.scatter | terrain class | n/a |
| dashed trail | manual | | | |
| handwritten note | manual | | | |
| sea route callout | partial | callout.sea_route | ferry NPC | destination manual |

The auto rules cover the furniture of every map and the exit labels (381 or more), so a generated dungeon map gets most of its art without hand work. The hand work concentrates in towns (street names, and building callouts that need a layout pass) and in the decorative field art (water and relief names, stamps, pictograms).

## Other findings

- **Zone-line destinations are in the client.** The linked id of a RID zone-line box is the id of the arrival box in the other zone, and ids are unique across zones (845 linked lines, 844 resolve). Exit labels and their EN/JP text can be generated without LandSandBoat.
- **The installed map DATs are Remapster's own.** Decoding the in-game map for 103, 151 and 230 from the retail install gives Remapster's parchment art (230 with markers baked in), so this install has the remapster_maps DAT pack in it. The decoded "retail" map cannot serve as a reference for what Square Enix labelled; a clean client copy would be needed for that.
- **"Map #n" in the art is Remapster's map order.** Castle Oztroja's map_id 15 is the client table's first record but Remapster map 7; the art's "Map #1 - First Floor" is map_id 1. Generators should number maps the Remapster way, and that order should be pinned in the zone metadata.
- **Some hand-placed exit markers are off.** Oztroja's `zone` marker sits at (672, 1057) px, 93 px west of the zone-line box (765, 1056), where the art draws the exit stub. A generator should take the RID box.
- **The OCR scan doubles as a migration tool.** For a map being regenerated, `scan_art.py` output gives text, box and ink colour of most labels, which can seed the `manual` list instead of retyping.

## Decisions

The owner answered three of the open questions on 2026-12-14.

1. **File layout.** One ornament file per zone map with `generated`, `manual` and `overrides` sections, stored under `metadata/ornaments/` (since 2026-12-22 in the map's folder of `zones/`). [`format.md`](format.md) now states this as the layout, not a proposal.
2. **Data sources.** Aim for complete autonomy from LandSandBoat and GordianXI, using the owner's own client data and live captures. Fallback 1 is using their tools. Fallback 2 is using their data at build time without publishing anything derived from it. [`ornament-rules.yaml`](ornament-rules.yaml) has a `source_policy` block, a tier on every source, and per rule `sources` (in priority order), `fallback` and `to_remove`. Today:
   - 8 rules need no fallback: parchment, edge, grid, nation header, legend, residential exits, exit passage stubs, elevators. Zone-line exits on single-map zones need none either.
   - 10 rules need fallback 1, because the only collision-mesh decoder is a port of GordianXI code: banner and compass (only the free-space test), floor stack, context, zone-line exits in multi-map zones (which map the line is on), floor-link seams and stubs, water names, terrain stamps, one-way arrows. An own MZB decoder, checked against the port, removes all of them.
   - 4 rules need fallback 2: named doors and city door names (joining a RID box to its door entity name), puzzle callouts and sea routes (entity positions where nobody has captured the zone yet). Live captures remove these.
3. **Exit label or zone icon.** On generated maps the exit label is the click target and replaces the `zone` marker icon; never draw both. The runtime hides a `zone` marker only when an exit ornament on the same map links to the same destination within 80 map units, so unmatched markers keep their icon. See [Exits and the zone marker](format.md#exits-and-the-zone-marker).

## Open questions

For the owner:

1. Floor-link labels: keep them hidden by default and rely on the lettered `map_*` markers, as the art does?
2. Map numbering: confirm that "Map #n" means the Remapster `maps[]` order, and whether to pin that order (zone metadata) before generating.
3. Should runtime margins and toggles learn the new layers (`exits`, `callouts`, `labels`, `notes`...)? They need images in `addons/remapster/metadata/ui/layers`.
4. Outer Ra'Kaznar [U1] (275) has clean edges like a town. Intended, or should it be torn?

For the artist:

1. Fonts: which families are the banner capitals, the sea-name uncial face and the handwriting? The runtime theme uses Constantia; is that the body serif?
2. Colours: the theme palette is measured off the art. Are there exact values (ink, light italic, field-exit red, residential blue) per parchment style?
3. Can the compass, banner ribbons, floor diamonds, crests, legend frames, arrows and stamps be delivered as SVG symbols, so the generated maps reuse the drawn shapes?
4. Exit label colours in towns: red for fields and dungeons, dark for other town zones, blue for the Residential Area. Is that the rule, and do fields ever use red?
5. Floor stack: what counts as a level? Answered 2026-12-24: a storey by height, so Oztroja has 5 for its 7 maps, and an editor corrects a map's level in `zone.json` (mapgen's SPEC 43). Pso'Xja map 5 shows 2 on the hand-drawn map; the heights give 4.
6. Floor names ("First Floor", "Upper Floor", "Lily Tower"): is there a source list, or should they be written per map?
7. Compass and banner placement: any rule beyond "a free corner", for example always bottom-right unless the map is there?
8. Which decorative elements should a generated map get automatically: terrain stamps by terrain type, scenery mountains outside the map, context ghosts? Or are those always hand-placed?
9. One-way arrows: are they meant to mark every one-way drop, or only the ones that matter for routing?
10. Missing compass on Promyvion, Apollyon and Walk of Echoes: deliberate? Answered (Akaden, 2026-12-24): follow the hand-drawn maps, so these zones have none. The cloisters get one.
