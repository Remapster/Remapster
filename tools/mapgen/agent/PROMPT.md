# Styling a generated map

You style one map that the scripts in `tools/mapgen` have already built. The scripts own the geometry. You decide
what the shapes they could not explain are, fix a line class where the default is wrong, place stencils and write
labels. You write exactly one file: `metadata/mapgen/<map>.style.json`. You never write SVG and never draw shapes.

The same instructions hold for every map. The map key `<map>` is the image name in `img/maps` without `.png`, for
example `245` or `151_1`. The bundle is `build/mapgen/<map>/`.

## What to read first

| file | why |
|---|---|
| `build/mapgen/<map>/agent/brief.md` | counts, levels, the candidate table (label, id, kind, area, default class, allowed classes), what the check found |
| `build/mapgen/<map>/agent/candidates.png` | every candidate outlined and labelled, on the level-0 render (left) and on the art (right) |
| `build/mapgen/<map>/agent/candidates.geojson` | exact candidate shapes, `allowed` classes, and the edge segments with their default line class |
| `build/mapgen/<map>/render/*.png`, `ref/art.png`, `ref/game.png` | what the place looks like: the top-down render, the original art, the in-game map |
| `build/mapgen/<map>/geometry/*.geojson` | walkable pieces, edges, steps; for placing stencils and labels next to them |
| `docs/style/style-sheet.md`, `docs/style/tokens.json`, `assets/stencils/` | the drawing vocabulary: classes, stencils, sizes |
| `docs/ornaments/format.md`, `metadata/ornaments/<map>.json` | labels: what already exists (exit labels are generated) and how to write one |
| `metadata/mapgen/<map>.style.json` | your previous decisions, if any, with `orphans` listed |

Map units: the SVG is 512 × 512 units (2048 px, 4 px per unit). x runs right, y runs down. Stencil `at` positions and
candidate shapes are in these units. Label anchors use game world coordinates (see below).

## The style file

```json
{
  "format": "remapster-mapstyle/1",
  "map": "245",
  "classes": {
    "unreached.0.3fa91c2e": { "class": "bridge", "note": "crossbar over the street, not reached" },
    "hole.0.77d0be14": { "class": "building" }
  },
  "segments": { "edge.0.5d1e0a77": "cliff" },
  "stencils": [
    { "id": "t001", "stencil": "stairs", "at": [270.4, 300.1], "rotate": 35, "scale": 1.0, "for": "flight.0.a0c3e911" }
  ],
  "labels": [
    { "id": "place:market-bridge", "type": "place", "anchor": { "world": { "x": -20.0, "y": -40.0 } },
      "label": { "text": "Market Bridge", "rotate": -55 } }
  ],
  "orphans": [],
  "notes": "free text for the reviewer"
}
```

The schema is `tools/mapgen/agent/style.schema.json`. Every key except `format` and `map` is optional.

### Classes

Give a class to a candidate by its id (the brief maps the short label, such as `U3`, to the id). The list is fixed
in `tools/mapgen/agent/classes.json`, and each candidate lists the classes it allows:

| class | drawn as | use for |
|---|---|---|
| `building` | building block | a roof or a block standing in a square |
| `bridge` | bridge, the street edge under it dashed | an unreached shape that crosses the walkable area from side to side |
| `walkway` | floor | a level-1 piece, or an unreached shape that is really floor |
| `interior` | faint outline | a sub-area interior (the default for interiors) |
| `cliff`, `mountain`, `rock` | grey wash, `cliff` with a wall line | natural relief |
| `water` | water fill and edge | a hole or water feature that is water |
| `vegetation` | green wash | planters, hedges, groves |
| `context` | faint floor, not walkable | a neighbouring district, a ring road seen from below |
| `drop` | nothing | shapes the art leaves out |
| `unknown` | a plain hole, flagged | you cannot tell; say why in `note` |

Pieces default to `walkway`, interiors to `interior`, water to `water`. Holes and unreached components have no
default: leaving one unclassed is a warning, not an error, and it is not drawn.

### Segments

Edge segments are listed in `candidates.geojson` with kind `edge` and a `default_class`. Change one only where the
default is wrong, to `wall`, `wall_built`, `water_edge`, `cliff`, `door` or `exit`. `cliff` draws the wall line with
`cliff-edge` ticks on the downhill side. `exit` leaves the edge open. Line smoothing and wobble are not yours to set:
town and dungeon lines are straight, natural edges wobble, seeded from the map; the line class is how you steer it.

### Stencils

Place stencils named in `tokens.json` under `stencils`, at map units, rotated in degrees and scaled 0.8 to 1.25. Ids
are `t001`, `t002`, and so on; keep an id once used. `for` names the candidate the stencil belongs to, if any. A
stencil may cover at most 10% walkable floor, except the floor-safe ones: `stairs`, `door`, `bridge`, `tuft`,
`ladder`. A `bridge` stencil must be `for` a candidate that crosses the walkable area.

### Labels

Labels are ornament entries in the format of `docs/ornaments/format.md`, without `source`. Anchors are game
positions in world coordinates (Windower axes: `x` east, `y` north); `map` anchors only for furniture such as a
title. Exit labels already exist as generated ornaments; do not repeat them. `assemble` writes your labels into the
`generated` section of `metadata/ornaments/<map>.json` with ids `agent:<id>` (unless the id already has a `:`) and
`source.rule` `mapgen.agent`. People change them through `overrides`. A label box may not cross a thick line (walls,
cliffs, water edges).

## What you may and may not do

You may:

- set the class of any candidate, including `drop` or `context` on a water feature (the water stays in the geometry
  and in the check)
- class an unreached candidate that crosses the walkable area as `bridge`; the street edge under it becomes hidden
- change an edge segment's line class
- place stencils from `tokens.json`
- write labels in the ornaments format

You may not:

- move, add or remove walkable, interior, water, step or edge geometry
- draw free shapes
- place a non-floor-safe stencil over more than 10% floor
- invent colours, line widths or stencils
- write any file other than `metadata/mapgen/<map>.style.json`

## The loop

Run from the repo root. The commands need `numpy, shapely, scipy, pillow, pyyaml, jsonschema, lxml`:

```sh
RUN="uv run -q --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml python -m tools.mapgen"
$RUN stylecheck <map>      # schema, orphans, classes, stencils, labels; exits 1 on errors
$RUN assemble <map>        # writes build/mapgen/<map>/out/<map>.svg and .png
$RUN check <map>           # build/mapgen/<map>/check/report.md, G7 and G9 among others
```

1. Read the brief and both panels of `candidates.png`. Decide classes for every hole and unreached candidate. Look
   hard at anything the brief lists under G7 crossings: an unreached crossing needs `bridge` or a reason in `note`.
2. Write the style file. Run `stylecheck` and fix every error. Warnings are fine when you meant them.
3. Run `assemble`. Look at `build/mapgen/<map>/out/<map>.png` next to `ref/art.png`. Fix classes, segments,
   stencils and labels that disagree with the art.
4. Repeat 2-3. Stop after 3 rounds, or sooner when a round changes nothing.

**Orphans.** When the geometry changes, ids of changed shapes no longer exist. `stylecheck` moves decisions about
them to `orphans` (with `where`, the old id and the old decision) and writes the file back. For each orphan, find the
candidate that replaced it in the new `candidates.png`, re-place the decision under its new id, and delete the
orphan entry. If nothing replaced it, delete the orphan entry and say so in `notes`. G9 passes only with no orphan
left undecided.

When you finish, put in `notes` what you decided and anything the reviewer should look at first. A person reviews
the map after you.
