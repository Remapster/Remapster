# Map pack and packages

Builds the packages that players install (`addons/remapster/tools/package.sh`), and for them the map pack: what [`addons/remapster`](../../addons/remapster/README.md) draws from, each map's shapes, labels, exits and markers, and where the world falls on it. It reads only what git has. The pack itself is never committed.

```sh
PACK="uv run -q --python $(cat tools/mapgen/python-version) --with-requirements tools/addon/requirements.txt python"
$PACK -m tools.addon.pack                      # composes every finished map (`mg compose-addon`), writes build/maps-pack/; stops when one is missing
$PACK -m tools.addon.pack --composed DIR       # takes the files of `mg compose-addon --out DIR`
$PACK -m unittest discover -s tools/addon/tests -t .
```

In zsh write `${=PACK}`. `./mgpy` does not do: it has no zstd, which Python 3.13 lacks too.

The format is `addons/remapster/crates/core/src/pack.rs`. The same input gives the same bytes. The build prints the size of each map, and how many markers of each kind it leaves out and why.

| file | what it is |
|---|---|
| `rules.py` | which marker is on which map, where exits lead, the checks |
| `kinds.py` | which kinds of markers the map shows, from [`markers.toml`](../../addons/remapster/data/markers.toml), and which it leaves out and why |
| `pack.py` | reads the composed files, writes the pack |
| `areas.py` | the areas of Nyzul Isle, whose rooms the addon hides until somebody can reach them: `$PACK -m tools.addon.areas 77` writes `zones/77/areas.generated.json` |
| `package.py` | builds the zips for Windower and Ashita from one commit |
| `packsjson.py` | `packs.json`, the list of the zips in a folder: also for the packs of `mg pack` |
| `release.py` | checks the zips of a release and puts them into a draft on GitHub, never further ([docs/release.md](../../docs/release.md)) |
| `paper.py` | makes the paper of each theme from `assets/paper/sheet.webp` and `assets/style/tokens.json`, with mapgen's own code: `paper-<theme>.jpg`, 1024 by 1024 |
| `ships.py` | makes the pictures of the ships in the paper theme (`addons/remapster/themes/paper/paper/icons/ship-*.svg`) from the stencils of the maps, `assets/stencils/ship-*.svg`: `$PACK -m tools.addon.ships`, after a stencil changed. The finished maps show a ship at its dock; their files for the addon do not ([SPEC 41](../../docs/mapgen/SPEC.md)) |
| `sky.py` | makes the two background pictures of the theme midnight, `stars.jpg` and `mist.jpg`, out of random numbers: `$PACK -m tools.addon.sky` |
| `leaks.py` | refuses a zip with something in it that must not leave: the game's data, pictures, names and folders of the computer that built it. `$PACK -m tools.addon.leaks ZIP...` looks into finished packages, whose commit has to be in the repository |
| `licences.py` | collects the licences of the crates and of Rust's library |

## Rules

The markers and exits are in `zones/<zone>/`, each with its place in the world and the game's number of its map ([docs/zone-data.md](../../docs/zone-data.md)). Until 2026-12-24 the build read the old addon's files and converted their floors and pixels itself. Nothing here reads files of the old addon any more. The build stops where no rule fits.

**Maps**
- A `same_as` map (zones 133 and 189, which look like 275, and the ships, such as 221, which is 220) and a `part_of` map (50/1) show the file and the frame of the other. Their world is the same one. A `same_as` map may have a number in the old addon. A marker can be on one only when the drawing is of another zone: the build stops for any other, since nobody would see it.
- A `same_as` map with a `frame` in `zone.json` is a copy of that room at another place of the world, such as an arena that a zone has three times ([SPEC 32](../../docs/mapgen/SPEC.md)). It has the file and the name of the other and its own frame. The build stops when its scale is another one, when `decks` has no box for it, and when that box is not on the sheet.
- A `same_as` map of a zone that has exits or markers of its own shows those, and only the drawing and the names of places from the other zone. The pack then has that drawing a second time, without the exits, their names and their arrows, unless the two come out the same. Two zones of that kind are Walk of Echoes and the Cloisters. A zone with none of its own shows those of the drawing, or those of the zone that `same_as` in `zones/world.json` names. The build stops when the drawing has signs with numbers at its ways out.
- A map without a `map.svg` or without composed files is not in the index. An exit can still lead to it.
- `box` is the part of the sheet that has the floor, the exits and the names. On a map without any floor, such as the pond 291/104, the water counts as the floor. The full map opens on it.
- The name is `null` unless a map has one of its own.
- `number` is the one players know the map by, `visual_id` in the `zone.json` of its own zone, which is not the game's number of the map. A drawing that several zones share thus has the number of each. The picture shows no title, so that no zone reads the name or the number of another. A second line that an editor gave the title (`by_hand` in `title.json`) goes before it within that zone, and any other text there is the name of a map that has no number. A map without a number, in a zone with more maps, gets the next free number, and the build lists it. It also lists the zones where two maps have the same number. A zone with a single map has none, and neither has a map with a name of its own.
- `walls` has the wall lines near each place whose name has a leader, so that the addon can keep the name clear of them. Names of exits need none: they have a plate.
- `arrow` of an exit is the arrow that is drawn beside its name, from its start to its tip. When the addon moves the name in, it stays beyond the tip.
- `decks` in `zone.json` says which place is on which map, only for floors where the game's number is wrong or missing, such as the decks of a ship ([SPEC 32](../../docs/mapgen/SPEC.md)). The index takes it over as it is. A zone whose maps are the `same_as` of a ship's gets the list and the names of that ship, and carries neither. The build stops for a map that the zone does not have, for ends in the wrong order, and for anything that is no number.

**Moving things.** `ships` of a map says what the ships look like that come there: `airship`, `ferry`, `manaclipper`, or `null`. `moving` of a map has the doors of `zones/<zone>/moving.json` that lie on it, in map units: the middle `at` and the `size` of the part that moves. A bridge has `seconds`, how long it moves, `under`, in grid cells, and `arm`, half the length of the door's box in the game's files. A lift has its `turn` in radians and `floors`, the heights where people get on, counted up and not down as in the zone data. One whose platform is a disc is `round`. A gate has its `turn` and `seconds`, and its `size` is how long and how thick it is. Gas has only its `size`. The build stops for a door that `moving.generated.json` does not have, for a field or a ship that it does not know, for two entries of ships, for a bridge that is off the map or turned, for a gate, gas or lift that is off the map, and for a lift that has no `floors` there.

**Areas.** A map of a zone with an [`areas.generated.json`](../../docs/zone-data.md#moving-things) has `areas` in the index, so that they are there before the map shows. `count` says how many there are. `parts` is the whole sheet as boxes `[x, y, width, height]` in map units, each part with the areas it belongs to, `of`. A line between two rooms belongs to both, and what is beyond all rooms to none. `doors` has each door with its place and the two areas that it `joins`, which are the same where another way leads around it. `areas.py` makes the file and these boxes. The build stops at more than 64 areas or 600 boxes of a map, as the addon takes no more.

**Tones.** The index has the tone of each zone (`zones/world.json`, by way of mapgen, where it is called a theme), unless it is the normal one. How a tone looks is in the addon's theme. The pack has the paper of every tone, also of those without a finished map. A map whose `map.svg` has the colours of another theme than its zone stops the build, which says what to run. `leaks.py` makes the papers again from the commit and compares them byte for byte, as a picture could be anything.

**Zone names.** The index names every zone we know, with or without a map: from `zone.json`, else from `zones/world.json`. The build lists the zones that nothing names.

**Routes.** A hand-drawn route in `addons/remapster/routes`, such as `7-0.png` for the map 7/0, goes into the pack as `route-7-0.png`, and its map has `route` in the index. With both an SVG and a PNG, the SVG counts.

**Regions.** `regions` has the areas of `zones/world.json` in their order, each with its regions and the numbers of their zones. The full map offers them to choose from. The groups of an area that have no name are one region with the name of the area. A zone of `other` is in the `region` that it says there, and the build stops for one that says none. Zones that have a map and are in no region are listed.

**Markers**
- A marker goes to its `map`, by way of its place in the world and the map's `frame.json`. One that is off the map, or on a map that is drawn elsewhere, stops the build.
- A marker without a map (`not converted`) is left out, and so is one on a map that `zone.json` marks as `empty`. The build reports how many each zone has.
- Generated markers are added where the gatherers' report calls them `new`.

**Kinds.** `markers.toml` has an entry for each kind that a player sees: its icon, the pixel of it that stands on the place (`anchor`, else the middle), its layer (`travel` or `shops`) and its tooltip. The index takes over the entries that occur in the pack.
- Travel is what takes you somewhere. The auction house, the guilds and the coalitions of Adoulin count as shops.
- All other kinds are in `LEFT_OUT` of `kinds.py` with the reason, and the build lists them with their numbers. A kind that is in neither stops the build. So does an icon that does not exist.
- Six kinds have no definition in the old addon, 122 markers, so it never showed them. All six stay out: `excavating` is gathering, `martello` is something that players repair, `geomantic_reservoir` and `geomagnetic_reservoir` give a geomancer spells, and `unity_arrival` and `voidwatch_arrival` are only the spots where a warp ends.
- `geomagnetic_fount` is travel: a Proto-Waypoint sends you there, one way.
- Where markers have the kind of something else, an entry with `marker` and `zones` gives them their real one: the Dimensional Portals, the Ethereal Ingresses, the Trail Markings and the ways up in Apollyon. A marker with another layer of its own (one, the Echo Disseminator) is left out.
- A marker of a way (`zone`, `map_*`, `drop_*`, `land_*`) that leads nowhere is the far end of a one-way passage and is left out.

**Exits**
- Every label with a `link` is an exit. It replaces the nearest placed zone icon to the same zone, and others within 250 px that lead to the same map, since mapgen gives neighbouring exits one label.
- Where many ways lead into one zone, the map has a number at each in place of the name (mapgen's SPEC 57). The number is then the exit, with the zone and the place that `generated` in `signs.json` has for it, whatever an editor moved. The names in the box of the signs are plain names, no exits.
- A label also replaces the icon of a ferry to its zone. An icon beside a label to the same zone is thus always another way there, such as a cavernous maw; the build lists them.
- All other markers that lead somewhere are exits with an icon (`kind`). Those of the ordinary ways (`zone`, `map_*`, `drop_*`, `land_*`) and the reward chests of Apollyon have no entry in the index's `kinds`; the map has an icon of its own for them. One that is more than a grid cell (32 units) from where players walk is left out and listed: an icon may stand at the end of a passage, but not on empty paper. Players walk on the drawn floor, and in the drawn water where `wade` in `zone.json` is on, as in the Cloister of Tides. An exit that belongs on the map but is listed stands in the wrong place: move it in `exits.json`.
- The target map is `map` in the exit's `to`. Without one, it is the only map of the target zone, or the only one with a way back. An exit to an `old_floor` has no target map.

**Labels.** When two overlap, the higher priority stays: exit 6, region 5, area 4, building 3, water and sea 2, door 1. Exits are first because a click on them leads somewhere, then what covers more ground.

**Frame.** Each `frame.json` must put its own `bounds` on the corners of the map. Every home point, survival guide, waypoint and Proto-Waypoint must be within 24 px of the drawn floor, which is that of `map.svg`: the reached floor of `walkable.geojson` can go on far past the drawing, and leaves out drawn ground that no path in the data reaches. The repository has no captured world positions of them; the tests compare the lifts of Pso'Xja, whose places come from the game, with the hand-placed markers.
