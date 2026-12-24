# Map pack

Builds what [`addons/remapster2`](../../addons/remapster2/README.md) draws from: each map's shapes, labels, exits and markers, and where the world falls on it. It reads only what git has. The pack itself is never committed.

```sh
PACK="uv run -q --python $(cat tools/mapgen/python-version) --with-requirements tools/addon/requirements.txt python"
$PACK -m tools.addon.pack                      # composes every finished map (`mg compose-addon`), writes build/maps-pack/
$PACK -m tools.addon.pack --composed DIR       # takes the files of `mg compose-addon --out DIR`
$PACK -m unittest discover -s tools/addon/tests -t .
```

In zsh write `${=PACK}`. `./mgpy` does not do: it has no zstd, which Python 3.13 lacks too.

The format is `addons/remapster2/crates/core/src/pack.rs`. The same input gives the same bytes. The build prints the size of each map, and every marker and floor that it leaves out.

| file | what it is |
|---|---|
| `rules.py` | which old marker goes to which new map, where exits lead, the checks |
| `pack.py` | reads the composed files, writes the pack |

## Rules

A *floor* is a map of the old addon (`addons/remapster/metadata/zones/<zone>.json`), a *map* is one of the game's (`zones/<zone>/<id>/`). `remapster` in `zone.json` links them. The build stops where no rule fits.

**Maps**
- A `same_as` map (zones 133 and 189, which look like 275) and a `part_of` map (50/1) show the file and the frame of the other. Their world is the same one.
- A map without a `map.svg` or without composed files is not in the index. An exit can still lead to it.
- `box` is the part of the sheet that has the floor, the exits and the names. The full map opens on it.
- The name is `null` unless a map has one of its own.

**Zone names.** The index names every zone we know, with or without a map: from `zone.json`, else from the comments of the old addon's files (first line of the zone's own, then `world.json`). The build lists the zones that nothing names.

**Markers**
- A marker goes to the map linked to its floor, at a quarter of its pixels.
- Where one old picture shows two maps, a marker goes to the map whose drawn floor is within 24 px of it. If that is none or both, it goes to neither and is reported. These are zones 9, 29, 30 and 44 (one floor, two maps) and 158 and 205 (two floors with the same picture). They wait until both maps are drawn.
- If a floor has a transform of its own, its picture is converted through world positions. That matters in 205: its floors 7 and 8 both show `205_7.png` in the frame of map 16, and 11 of the 12 markers listed for map 18 stand on map 16.
- Generated markers are added where the gatherers' report calls them `new`.
- A floor that no map answers to is reported with its number of markers.

**Exits**
- Every label with a `link` is an exit. It replaces the nearest old zone icon to the same zone, and others within 250 px that lead to the same map, since mapgen gives neighbouring exits one label.
- A label also replaces the icon of a ferry to its zone. An icon beside a label to the same zone is thus always another way there, such as a cavernous maw; the build lists them.
- All other old markers that lead somewhere are exits with an icon (`kind`). One that is more than a grid cell (32 units) from the drawn floor is left out and listed: an old icon may stand at the end of a passage, but not on empty paper.
- The target map is the marker's `map`. Without one, it is the only map of the target zone, or the only one with a way back. Where that way back is known, it never contradicts a given `map`.

**Labels.** When two overlap, the higher priority stays: exit 6, region 5, area 4, building 3, water 2, door 1. Exits are first because a click on them leads somewhere, then what covers more ground.

**Frame.** Each `frame.json` must put its own `bounds` on the corners of the map. Every home point, survival guide and waypoint must be within 24 px of the drawn floor. The repository has no captured world positions of them; the tests compare the lifts of Pso'Xja, whose places come from the game, with their old markers.
