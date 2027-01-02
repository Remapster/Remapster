# Zone data

What stands where in each zone, and where its exits lead. One file per kind of data in `zones/<zone>/`, one entry per line.

**These are the files to edit.** They began as a copy of the old addon's data, made on 2026-12-24. The old addon is not in this repository. It reads its own files and does not see changes made here. The new addon reads these, by way of the [map pack](../tools/addon/README.md).

| file | what is in it | who writes it |
|---|---|---|
| `zones/<zone>/markers.json` | everything placed by hand that is not an exit, also the kinds the new addon leaves out (gathering, chests, monsters, quests) | people |
| `zones/<zone>/exits.json` | the exits placed by hand, and where they lead | people |
| `zones/<zone>/exits.generated.json` | the exits that [`tools/gatherers`](../tools/gatherers/README.md) finds in the game's files | the gatherers; a new run replaces it, so never edit it |
| `zones/<zone>/markers.generated.json` | the same for what is not an exit. No zone has one until there are captures | the gatherers |
| `zones/<zone>/seen.json` | what the old addon's debug mode saw in the game (`metadata/debug/auto_data.json`) | nobody now |
| `zones/<zone>/first-addon.json` | the old addon's own file of the zone, as it was: its maps with their pictures and places, and the markers that the files above were copied from. mapgen reads the maps (SPEC 32) | nobody now |
| `zones/<zone>/floors.json` | the floor boxes made by hand, where a zone has them | people |
| `zones/<zone>/moving.json` | the things of a zone that move and that the addon draws as they stand in the game, such as a drawbridge | people |
| `zones/<zone>/moving.generated.json` | where each of them is, from the game's files | [`tools/gatherers/moving.py`](../tools/gatherers/README.md#moving-things); a new run replaces it, so never edit it |
| `zones/<zone>/areas.generated.json` | only Nyzul Isle: the floor between its doors, from the finished maps and the file above | [`tools/addon/areas.py`](../tools/addon/README.md); a new run replaces it, so never edit it |
| `zones/<zone>/jumps.json` | the places that players are carried between, where a zone has them ([SPEC 58](mapgen/SPEC.md)). Mapgen draws them | people |
| `zones/<zone>/geometry_patch.json` | maps of a zone that the game does not have, from 101, and objects moved to another map (SPEC 32) | people, also with `mg cut` |
| `zones/world.json` | the tree of regions, the zones' names, and the `theme` of a zone whose maps have colours of their own (`shadowreign`, `abyssea`, `dynamis`, `escha`, `woe`; SPEC 47) | people |

Every zone also has a `zone.json`, the list of its maps ([zones/README.md](../zones/README.md)). A zone that has none of a kind has no such file.

## Positions

`x` is east, `y` is north and `z` is the height, in yalms, as the old files call them. The height is the game's own value, so a smaller one is higher up.

`map` is the game's number of the map, as in `zones/<zone>/<map>/`. Old floor numbers are never in `map`; they are called `old_floor`.

`position` says how good a position is:

| `position` | what it means | fields |
|---|---|---|
| `exact` | it was read in the game or from its files | `x`, `y`, `z` |
| `calculated` | it comes from a pixel on the old picture, so it is where somebody put the icon. Nobody knows the height | `x`, `y` |
| `not converted` | no map of the game answers to the old floor, or it is not clear which of two does. `map` is `null` | `old_floor`, and `old_x` and `old_y` in px of the old 2048 px picture |

The entries with `"source": "community"` in `markers.json` come from the community mapping effort for the first Remapster, about ten years ago, by way of an import tool that averaged spots closer than 10 px. In the old files they are comments beside the markers.

When you place a marker from a position you read in the game, write `exact` with all three values. When you measure it on a map, write `calculated` and leave `z` out.

From the world to a map, in map units (512 to a side, 4 px each), with the `record` in the map's `frame.json`:

```
u = scale / 5 * x - off_x
v = -scale / 5 * y - off_y
```

## Markers and exits

```json
{"marker": "coffer", "map": 1, "x": 190.735, "y": -30.485, "z": -0.191, "position": "exact", "source": "community"}
{"marker": "map_a", "map": 1, "x": 300.312, "y": -60.938, "position": "calculated", "to": {"zone": 9, "map": 101}, "way": "Elevator to"}
```

| field | what it is |
|---|---|
| `marker` | the kind. How the new addon shows it is in [`markers.toml`](../addons/remapster/data/markers.toml) |
| `map`, `x`, `y`, `z`, `position`, `source`, `old_floor`, `old_x`, `old_y` | see Positions |
| `tooltip` | what a player reads, when that is not the name of the kind |
| `layer` | the old addon's layer, when that is not the one of the kind |
| `note` | something worth knowing that the other fields do not say, for us and not for players |
| `to` | exits only: `zone`, and `map` when the map there is known. `old_floor` stands in its place when no map of the game answers to that floor. With neither, the old file did not say. In the generated file it also gives the second line under an exit's name (SPEC 51) |
| `way` | exits only: how one gets there, as the old addon shows it before the name: `Elevator to`, `Iron Gate (Lamian Fang Key) to` |
| `color` | exits only: the color the old addon draws the icon in, `#rrggbb` |

## Generated exits

The fields above, always `exact`, and where each comes from:

| field | what it is |
|---|---|
| `gatherer`, `tier`, `source` | which gatherer made it, from which source ([tiers](../tools/gatherers/README.md#data-sources-and-tiers)) |
| `ref` | the game's name of the thing there, for an exit `<its zone line>-><zone>/<the line there>` |
| `entity` | the game's id, index and name, for what is an entity |
| `map_by` | how the map was chosen, or why there is none (`map` is `null`) |

The head of the file has the `generator` and its `inputs`.

An exit is often in both files. The hand-placed one counts; the map pack adds a generated one only where no hand-placed one stands for it.

## Seen

`marker`, `map`, `x`, `y`, `z`, and `old_floor` where no map answers to it. Some were recorded while the player changed zones and are in the wrong zone: 15 positions occur in several.

## Floors

An entry is a floor of the old addon: `old_floor`, `map` (the game's, or `null`), an optional `note` and its `boxes`. A box has its corners `x1`, `x2`, `y1`, `y2`, `z1`, `z2` in the world, and `scale`, `x_offset`, `y_offset`, which put the world on the old picture, in map units:

```
u = 2 * (scale * x + x_offset)
v = 2 * (-scale * y + y_offset)
```

The boxes of zone 5 that only separate its floors have no scale. Some floors of zones 14, 77 and 205 have a box without corners.

## Moving things

`moving.json` says which doors of the game the addon draws on the map as they stand in the game, and how:

```json
{"door": "_6ke", "move": "bridge", "size": [13, 48.1], "under": [-1, 0], "seconds": 5.1}
```

| field | what it is |
|---|---|
| `door` | its name in the game's files, four letters. `//rmap who doors` prints the names of those nearby, and `./mgpy -m tools.gatherers.moving --list <zone>` those of a zone |
| `move` | `bridge`: two halves that open from the middle. `gas`: gas that is there while the door is closed |
| `size` | the part of it that moves on the map, east by north, in yalms. The longer side of a bridge is the one that opens, that of a gate lies across the way |
| `turn` | only for a gate, in place of the tool's: how far it is turned, clockwise in radians |
| `under` | from how many grid cells away, right and down, the ground comes that shows under the open bridge |
| `seconds` | how long it moves |
| `maps`, `x`, `y` | can be left out: in place of the tool's, where the drawing needs others |

A lift is a door whose name begins with `@`. It needs nothing but its name: `{"door": "@6l0"}`. `maps`, `x`, `y`, `size` and `floors` can be there in place of the tool's. `floors` then has all maps of the lift. `"round": true` says that the platform is a disc: the game's files have only its box.

A door without `move` is a gate: a bar that lies across the way while it is closed. Most need nothing but their name: `{"door": "_472"}`. `seconds` is 0.5 if it is not there. `maps`, `x`, `y`, `turn` and `size` can be there in place of the tool's, for example where the way on the map is wider than the door. A gate goes in only after somebody has seen in the game that its status changes: it is 8 while the way is free and 9 while it is closed. One that lets a single player through, for a key item or a mission, stays out. So do levers and switches: one that matters to players gets a marker.

Gas has `"move": "gas"`: `{"door": "_071", "move": "gas"}`. `maps`, `x`, `y` and `size` can be there in place of the tool's. The addon draws a cloud as wide as the longer side of `size`, and nothing while the door is open. When gas comes and goes is not in the file: the addon shows only what the game says now.

Ships have no name in the game. An entry `{"ship": "airship"}` puts every ship of the zone on its maps, or only on those in `maps`. It says what they look like: `airship`, `ferry` or `manaclipper`. The game says where each is, so a ship is not in the generated file.

`moving.generated.json` has for each `door` its place (`x`, `y`, `z`), its `turn` clockwise in radians, its `size` east by north before the turn, and the `maps` it lies on: those with drawn floor beside it, at its height. A lift also has `floors`: for each map the heights at which the floor beside it lies, where people get on. After a change in `moving.json` run `./mgpy -m tools.gatherers.moving <zone>`. The map pack stops for a door that the generated file does not have.

`areas.generated.json` says which rooms belong together in a zone where the addon hides those that nobody can reach. An area here is the floor of a map between doors: whoever is in it gets everywhere in it without a door. Each entry has the `map`, the number of the `area` on it from the top left on, the `doors` at it, and its floor as `rooms`, boxes in yalms: west, south, east, north. After a change to a drawing of zone 77 or to its `moving.json` run `python -m tools.addon.areas 77`. A test stops a file that is not of the newest drawings.

## World

`regions` is the tree the old addon's menu shows. A branch has a `group` (the name of its icon), a `label` and `children`. A leaf is a `zone` with its `name`, which is `null` where we know none. `other` has the zones that are not in the tree. The `region` of such a zone is the `group` where the full map of the new addon lists it.

`same_as` names the zone whose maps and markers a zone shares: 298 is 279, and 133 is 275. Such a zone has no markers of its own. A way within the other zone is one within this zone.

That is another thing than `same_as` of a map in `zone.json`, which is only about the drawing: a zone with exits and markers of its own keeps them on the drawing of another.

## What was not copied

- `w512_x`, `w1024_y` and the like, which move an icon in a small window of the old addon.
- What only the old addon draws with: how see-through an icon is (`alpha`), zoom limits, styles, legends, buttons, backgrounds, overlays, sizes and picture numbers.
- Markers that are commented out in the old files. The pull request that brought these files lists them.
