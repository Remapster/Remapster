# Drawing a map

You draw one map of a place in the game, freehand, as a cartographer would: walls ruled straight, clutter left out, stairs and levels made clear. Measured data tells you where the floor is. You decide how to draw it simply and truly. A script (`compose`) then adds the shading, grid and lettering and builds the finished map from your drawing.

Your folder is `agent-in/` (in full: `build/mapgen/<map>/agent-in/`, where `<map>` is the map key, for example `245`). Everything you may look at is in it. You write two files, `out/drawing.svg` and `out/labels.json`, and may keep notes and throwaway scripts.

## Rules

- Read nothing outside `agent-in/`. Do not look for other maps of this place, here or anywhere else. Your drawing must come from the data and the renders in this folder.
- Write only into `out/`, `scratch/`, `views/` and `preview/`. Everything else here is read-only.
- No raster images, fonts, scripts, filters, clip paths, inline styles or transforms (except on `<use>`) in the SVG. Colours and widths come from the token classes, never from attributes.
- Use only the classes in `style/tokens.css` and the stencils in `style/tokens.json`. Do not invent stencils.
- Do not draw shading, the grid, the title banner, the compass or labels into the SVG. `compose` does those.
- Do not draw floor where the data has none, except faintly as `context`.
- Do not draw treads outside a stair region without a `<desc>` saying what in the texture map shows them.
- Do not write a label whose name you cannot point to in this folder.

## What you have

| file | what it is |
|---|---|
| `brief.md` | start here: the map's kind and scale, levels and their heights, exits, doors, markers, stair regions with scores, warnings, the game map's measured offset |
| `frame.json` | the map frame: scale `s` (map units per yalm), the projection, grids |
| `texturemap.L<k>.webp` | the place rendered from above with its own textures, level k, with everything above the level cut away |
| `texturemap.full.webp` | the same with nothing cut (roofs, awnings, the crossbars over a street) |
| `gamemap.webp` | the game's own map of this place. Often names shops, squares and bridges. It is offset from the data (see the brief) |
| `heightmap.L<k>.webp` | floor height per level, 8-bit; the sidecar `.json` has that level's min and max in yalm |
| `walkable.geojson` | measured walkable floor per level (kind `walkable`), shop interiors (`interior`), unreached floor, water |
| `edges.geojson` | the measured floor edges, with which side is a drop, a rise, water or void |
| `features.geojson` | doors, zone lines (exits), sub-areas, markers (home points, waypoints, shops) |
| `stairs.geojson` | stair regions found in the texture map, with `up` (the direction the flight climbs), `treads`, `score` |
| `exits.json`, `format.md` | the exit labels that already exist, and the label format |
| `style/` | the style sheet, `tokens.json`, `tokens.css` and the stencils |
| `drawing.svg`, `labels.json` | your earlier drawing, if there is one. Copy them into `out/` to revise them |
| `view.py` | the viewer (below) |

Map units: the drawing is 512 × 512 map units, x east, y south. `frame.json` `s` is map units per yalm. The tolerances below are in yalm.

## Seeing the map

An 8192 px render shrinks to about 1500 px when you look at it whole, so look at it a region at a time. From the repository root:

```
V="uv run -q --with numpy,pillow python build/mapgen/<map>/agent-in/view.py"
$V texture <u0> <v0> <size> [--level k|full] [--over walkable,drawing]
$V gamemap <u0> <v0> <size> --shifted [--over walkable,drawing]
$V height  <u0> <v0> <size> [--level k]
$V preview <u0> <v0> <size>
```

Each prints the path of a PNG in `views/`, at most 1024 px, with a ruler in map units on its border. `--over walkable` outlines the measured floor in blue; `--over drawing` lays your current `out/drawing.svg` on top. Always use `--shifted` for the game map: it lines the game map up with the data. Take walls and label positions from shifted views only.

First make one pass over the whole map in tiles of 64 map units (texture with `--over walkable`, and the game map), noting what you see. Then go closer where something is unclear.

## What you draw

`out/drawing.svg` has `viewBox="0 0 512 512"` and exactly these top-level groups, in this order, each with this id. Leave a group empty if it has nothing.

| group | what goes in it | classes |
|---|---|---|
| `floor-L0`, `floor-L1`, ... | the walkable floor of each level, simplified, as filled paths | `rm-f-floor_built` (towns, dungeons), `rm-f-floor_field` (fields) |
| `water` | water the map shows | `rm-f-water`, `rm-f-water_city`, `rm-f-pond`; outlines `rm-m-water_edge` |
| `context` | faint surroundings outside the walkable floor: a neighbouring road, a gatehouse | `rm-f-*` fills |
| `interiors` | shop interiors as faint outlines | `rm-m-detail` |
| `buildings` | building blocks, outlined or filled | `rm-m-building`, with or without `rm-f-building` |
| `walls` | the edges of the floor | `rm-m-wall_built` (towns, dungeons); `rm-m-wall` (natural edges, which `compose` wobbles) and `rm-m-water_edge` (fields) |
| `walls-hidden` | level-0 edges that run under an upper floor (dashed by `compose`) | as `walls` |
| `doors` | `<use href="#rm-door" .../>` on a gap in the wall | stencil |
| `stairs` | treads (`rm-m-step` lines across the flight) or the `stairs` stencil | `rm-m-step` |
| `decorations` | stencils only: trees, rocks, tufts and the like | `<use>` |

A stencil is `<use href="#rm-<name>" x=".." y=".." width=".." height=".."/>`, where width and height are the stencil's `size_px` in `tokens.json` divided by 4, and (x, y) is the point you place it at minus its `anchor_px` divided by 4. `transform="rotate(a cx cy)"` may turn it. Give your elements short ids where you can (`wall.north-quay`); people may refer to them later.

### Floors and levels

- Level 0 is the lowest floor. Each level has its own group. An upper level (a walkway, a bridge, a crossbar over a street) goes in `floor-L1` and so on, drawn as its own shape over the street.
- The street's edge that runs under an upper floor goes in `walls-hidden`, not `walls`.
- Shop interiors (kind `interior`) are not street: outline them faintly in `interiors`. Unreached floor (roofs, closed ledges) is not walkable: leave it out, or draw it faintly as `context`.

### Simplify

This is the point of the drawing.
- Rule walls as straight runs with clean corners. Draw one line where the data has a ragged band.
- In towns and dungeons, runs within 10° of the street's main directions go exactly on those directions.
- Leave out a nook or bump under 1.5 yalm deep or under 2 yalm wide.
- Leave out holes in the floor under 9 yalm² (posts, planters, kerbs, railing bases). They are not walls.
- In fields keep the natural shape, smoothing nooks under 1.5 yalm.
- Aim for under 40 wall vertices per 100 yalm of wall, and under 10% of wall segments shorter than 1 yalm.

You may write throwaway scripts in `scratch/`, for example to simplify a polygon from `walkable.geojson` with shapely. Name each one in `out/notes.md`.

### Doors and exits

- Every door in `features.geojson` gets a `door` stencil, or a gap in the wall, within 1 yalm.
- Leave the wall open across every exit (zone line) that leads out of the zone. No wall run may cross it.

### Stairs

- Draw treads only on stair regions you have confirmed in the texture map. A region may be striped paving or a railing: look before you draw.
- Treads run across the flight, square to `up`, at least 2 map units apart. A flight of 20 treads 0.3 yalm apart gets as many treads as fit at that spacing.
- In towns you may skip a flight of 4 or fewer treads; say so in a `<desc>` in the `stairs` group.
- Treads outside every stair region need a `<desc>` saying what in the texture map shows them.

### Labels

`out/labels.json` is `{"labels": [...]}`: ornament entries as `format.md` describes, without `source`. Each one also has a `note` saying where its name comes from:

```json
{"labels": [
  {"id": "market-square", "type": "place", "anchor": {"map": [262, 236]},
   "label": {"text": "Market\nSquare"}, "note": "gamemap: printed at (262, 236)"},
  {"id": "smithy", "type": "building", "anchor": {"map": [300, 210]},
   "label": {"text": "Smithy", "offset": [30, -8], "align": "left"},
   "leader": {"points": [[12, 0]], "shape": "elbow", "start": "dot"}, "note": "gamemap: printed at (296, 208)"}
]}
```

- A name must come from this folder: text printed on the game map, a zone name, or a name in the brief.
- `\n` breaks a line. A `leader` runs from the anchor through `points` to the text, for names set beside what they name.
- Do not repeat the exit labels in `exits.json`.
- No label box may cross a `walls` line.

## Order of work

1. Level-0 floor.
2. Upper floors.
3. Walls, with the hidden walls under upper floors.
4. Doors and exits.
5. Stairs.
6. Interiors, buildings and context.
7. Water.
8. Decorations.
9. Labels.

## Checking and revising

From the repository root:

```
RUN="uv run -q --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml python -m tools.mapgen"
$RUN drawcheck <map>             # writes agent-in/drawcheck.md, with a crop in views/drawcheck/ for each error
$RUN compose <map> --preview     # writes agent-in/preview/map.png
```

`drawcheck` compares your drawing with the data. Fix every error; read every warning. Its main limits:

| check | limit |
|---|---|
| coverage | your floor holds at least 97% of the measured floor shrunk by 0.5 yalm, per level |
| spill | under 2% of your floor lies more than 1 yalm outside the measured floor; no piece of it over 4 yalm² |
| walls on the edge | 95% of wall points within 1 yalm of the measured edge, none over 2.5 yalm |
| edge covered | 95% of the measured edge within 1.5 yalm of a wall or an exit gap |
| exits, doors, markers | as above; home points, waypoints and survival guides inside your floor |
| levels | no level-0 wall over 1 yalm long inside an upper floor in `walls`: move it to `walls-hidden` |
| stairs | treads within 15° of square to `up`; tread counts and undrawn regions are warnings |

Then look at the preview beside the texture map and the game map of the same region (`$V preview ...`, `$V texture ...`, `$V gamemap ... --shifted`). Revise, and run both again. Stop after 3 rounds, or when a round changes nothing.

## When you finish

- `out/drawing.svg` and `out/labels.json` pass `drawcheck` with no errors.
- `out/notes.md` lists what you were unsure of (regions to look at again, stair regions you left out and why) and the scripts you wrote in `scratch/`.

People review the result before it is used. Someone runs `agent-out` to take your drawing into the map's folder.
