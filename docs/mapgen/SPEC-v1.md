# Map generation pipeline: spec v1 (superseded)

Status: **superseded by [SPEC.md](SPEC.md) (v2), 2026-12-14.** Kept because v2 refers to its sections for the data stages that did not change (frame, collision, bake, reach, walkable, features, refs). Built as steps 1-5; Lower Jeuno attempt 1 is in [reports/245-attempt-1.md](reports/245-attempt-1.md).

This spec covers the tooling that turns one Remapster map (a zone and one of its floors) into a layered SVG. The SVG shows the true walkable area and is inked to look like Spalose's parchment maps. Scripts make the exact geometry. An agent does the styling inside fixed limits. An automatic check and a human review decide whether the result is good.

The first target is **Lower Jeuno (zone 245, map_id 0)**. It was picked because it is the hardest case we know. Its street, walkways, crossbars, roofs and a large water plane all share map_id 0 and overlap in 2D, and its shops are interiors in sub-area DATs. In the POC survey it scored "poor": 34% of the outline within 4 px of the art's walls. This spec takes those problems on in attempt 1 and does not defer them.

Related documents:

- POC and survey (read-only, sibling workspace): `remapster-svg-poc/poc/svg/151_1/REPORT.md` and `poc/svg/survey/SUMMARY.md`.
- Style: [`../style/style-sheet.md`](../style/style-sheet.md), [`../style/tokens.json`](../../assets/style/tokens.json), [`../../assets/stencils/`](../../assets/stencils/).
- Labels and ornaments: [`../ornaments/format.md`](../ornaments/format.md), [`../ornaments/ornament-rules.yaml`](../ornaments/ornament-rules.yaml).
- Markers: [`../../tools/gatherers/README.md`](../../tools/gatherers/README.md), `metadata/generated/markers/`.

## 1. Goals and non-goals

### Goals

1. One SVG per map that shows where a player can walk, at the game's own map transform, so the runtime's markers and position dot land on it with no calibration.
2. The SVG follows the style sheet's look and layer contract, and regenerating it never touches what Spalose drew by hand.
3. **What ships is the generated SVG** (later, rasters made from it), built from the owner's own client DATs and our live captures. The tools are build-time only and never ship: not in the Windower addon, not in a release. Recast is fetched at build time and never vendored. Decoders derived from GordianXI (MIT) may run at build time, marked with their origin and MIT notice, inside `tools/` (owner's ruling, 2026-12-14). Nothing from LandSandBoat is used: no xiNavmeshes, no LSB code, no LSB data, and no xi-tinkerer.
4. An automatic check that fails loudly, plus a short report a human can review in a few minutes.
5. Lower Jeuno attempt 1 meets the bar in section 1.3, or its report says exactly which criteria it misses and why.

### Non-goals

- Rasterizing for DAT mods (512 px DXT3). That comes later. The SVG keeps 512 map units as its viewBox so a later rasterizer needs no transform.
- Ships and other maps without a usable map record. The survey showed ships need a fitted transform.
- Runtime changes to the addon. Remapster does not read these SVGs yet.
- Route finding or a runtime navmesh. Recast only decides what is reachable.
- Doing every zone. The tools must not be Lower Jeuno specific, but only 245 and the regression set (section 11) must work in this phase.
- Writing our own MZB/MMB/RID decoders. The GordianXI-derived ones are acceptable as build-time tools (owner's ruling).

### 1.2 Lower Jeuno facts that shape the design

From probes on the real DATs with the POC decoder (spec author and reviewer, 2026-12-14):

- 119,963 collision triangles from 7,193 placements, all map_id 0. 13 sub-areas (454-466). RID: 19 `_` doors, 17 `m`, 8 `z`, 2 `e`.
- Floor heights inside the frame run from −10.8 to +15.0 yalm with floor in every 2-yalm bin. A flat height cut cannot separate levels.
- **The largest flat surface in the frame is water**: a terrain-9 plane of about 8,000 yalm² at h −6 (−6 to −4), spanning u 153-261, v 213-368, directly west of the street and touching it in 2D. The survey's "large plane under Market Bridge" is this plane. The art draws plain parchment there.
- **"Market Bridge" in the art is a place label on the street itself**, not a bridge over it.
- **Street over street is rare**: of 53,149 dry 0.5-yalm columns in the frame, 5,802 (11%) hold two surfaces at least 2 yalm apart and 368 hold three. They form a few **crossbars** across the street, which match bands the art draws, plus a strip along the east wall.
- **The east double-line band is a raised walkway** at h +5 to +7, beside the street at about 0. It overlaps the street only along a narrow strip. Part of the street in the middle drops to about −7.
- **A strip of reached floor west of the art's west wall** runs along the whole street in the survey's diff. Its nature (arcades and shop fronts, or roofs within climb) is unknown.
- Door boxes are 2.4 × 3.1 × 0.2 yalm. Three (`_6t2`, `_6t4`, `_6t6`) are at h +7.7, above other doors at −4.4 and +1.6 in the same 2D area. Shops are stacked: `m6t5` (h +8.4) and `m6t8` (h −3.6) overlap in 2D.
- `zmru`/`zmrr`, a `z`-style pair with param 215, sit at about (323, 137) map units. Unexplained.

### 1.3 What counts as good enough for Lower Jeuno attempt 1

The baseline is the survey's filtered run of 245_0: 33.5% of the outline within 4 px of the art's walls, p90 13.0 px, 11.9% beyond 24 px, IoU 0.37, best shift (10, 3) px. All px values are at 2048.

| # | Criterion | Pass | How it is measured |
|---|---|---|---|
| G1 | Street outline on the art's walls | within 4 px ≥ 0.60, p90 ≤ 8 px, beyond 24 px ≤ 0.05 | `check` edge metric over the walkable outline and inner edges, interiors left out (the art draws them faintly). If the west strip (G11) turns out to be real floor, expect about 0.50 and treat the miss as an art difference, named in the report. |
| G2 | Alignment | best edge shift against the **client map** within ±4 px on both axes | `check` shift search on `ref/game.png`. The art's shift is reported, not gated. Build step 1 found the client-map shift too noisy on cities, so the gate is off: the shift is reported and G4 guards the transform (section 10, metric 2). |
| G3 | Exits reached | each RID zone-line box toward 110, 244 and 246 touches the walkable area | `check` containment |
| G4 | Known walkable points inside | hand-placed `homepoint_1`, `homepoint_2` and `protowaypoint` from `metadata/zones/245.json` lie inside walkable or interiors, with 2 map units (8 px) of slack | `check` containment |
| G5 | No roofs in the walkable fill | review: the reviewer finds no roof in the fill. Reported number: walkable area outside the region enclosed by the art's wall lines, interiors left out. | reviewer, with the number as a pointer |
| G6 | Interiors separate | each of the 13 sub-area bakes reaches floor, and no interior floor is in the street fill | `check` counts |
| G7 | Crossings drawn as crossings | every **crossing** that `check` lists (an overlap region that spans the street from one side to the other, both ends over or beyond the street's outline) is either a reached level-1 piece or an unreached candidate classed `bridge`, and the street edge under each one is in `walls.gen.hidden`. Other overlaps (eaves, awnings, roof edges) are listed with whatever class they have; the reviewer confirms them. | `check` overlap list against the style file |
| G8 | Top-down render usable | R0 (collision render, cut per level) for level 0, with the street visible under the crossbars. R1 is a stretch goal. | reviewer looks at `render/R0_L0.png` |
| G9 | Styling stays inside its limits | `stylecheck` passes with zero errors and lists no orphaned decision that the agent did not re-place | `stylecheck` |
| G10 | Hand work survives | a test element in `buildings.art` and a custom top-level layer survive regeneration (C14N-equal) | unit test plus a run on 245 |
| G11 | Open findings explained | the report explains: the west strip (real floor or roofs), whether the crossbars are walkable, the east walkway's link to the street, the water plane's treatment, and `zmru`/`zmrr` | report section "Findings" |
| G12 | Human review | owner (and Spalose if available) fills the review checklist in the report | report |

Runtime target: everything except the agent runs in under 5 minutes on one core for 245.

G1 and G5 can miss while the run is still useful. The report then has to name the regions that cause the miss.

## 2. Pipeline at a glance

```
 client install (read-only)                  repo (committed)
 ─────────────────────────                   ────────────────
 FFXiMain.dll map records ──┐                metadata/mapgen/<map>.json        settings, seeds, hide hook
 zone DAT 0x1C collision  ──┤                metadata/mapgen/<map>.style.json  agent output
 sub-area DATs            ──┤                metadata/ornaments/<map>.json     labels and ornaments
 zone DAT 0x36 RID        ──┤                metadata/zones, metadata/generated/markers
 zone DAT 0x2E / 0x20     ──┤                img/maps/<map>.png                Spalose's art
 map image DAT            ──┘                docs/style/tokens.json, assets/stencils
            │
            ▼
   frame ─► collision ─► bake (Recast: main + one per sub-area) ─► walkable ─┬─► heights ─► steps
                                                                             ├─► features
                                                                             ├─► render (R0; R1/R2 later)
                                                                             └─► refs
                                                                                   │
                                                                                   ▼
                                                              candidates ─► AGENT ─► stylecheck
                                                                                        │
                                            assemble (SVG, keeps .art layers) ◄─────────┘
                                                       │
                                                       ▼
                                            check ─► report.md ─► human review
```

Everything left of the agent is deterministic and reruns in minutes. The agent's output is a small JSON file that is committed, keyed by stable ids, so a rerun of the scripts keeps its decisions (section 8).

## 3. Conventions

### Map key

A map is named by the stem of its Remapster image: `245` for Lower Jeuno, `151_1` for Castle Oztroja map 1. This matches the ornament files ([format.md](../ornaments/format.md#where-the-files-live)). The frame file records the client `map_id` and the Remapster map number.

### Units and axes

- **Map units**: the 512 space of the client map records and of the SVG `viewBox="0 0 512 512"`. x grows east, y grows south. Areas in map units are written m.u.².
- **px**: pixels at 2048, as in the style sheet. 1 map unit = 4 px.
- **World**: yalms, with named fields `x` (east), `n` (north) and `h` (height, **up is positive**). The client stores height negative-up and calls north `z`. The decoder converts once, at the boundary. Ornament anchors use Windower axes (`z` is the raw negative-up height) and convert at their own boundary.
- **Transform** (from the client map record, `s = scale / 5`):

  ```
  u = s·x − off_x        v = −s·n − off_y        (map units)
  ```

  For 245: scale 4, off_x −288, off_y −208, so `u = 0.8·x + 288`, `v = −0.8·n + 208`. At 2048, 1 yalm is 3.2 px; 1 yalm² is 0.64 m.u.².
- **Raster grids** cover the full 512 frame. A grid of size N has pixel (i, j) centred at map units ((i + 0.5)·512/N, (j + 0.5)·512/N). The default N is 2048, so one pixel is one px.

### Provenance

Every output file records where its data came from in a `tiers` list, using the gatherers' vocabulary (`own`, `fallback_1`, `fallback_2`) plus tool tags:

- `own`: the data comes from the owner's client DATs and our live captures. Every output here is `own`.
- `tool:gordianxi-mit`: a GordianXI-derived decoder ran at build time to read those DATs (Q3, resolved).
- `tool:recast`: Recast ran at build time (Q4, resolved).

A tool tag says which build-time tool touched the data. It does not change the data's source. The gatherers README's claim that it uses no `fallback_1` code stays true: the mapgen tools are a separate package.

## 4. On-disk layout

### Committed

| Path | Written by | What |
|---|---|---|
| `metadata/mapgen/<map>.json` | people | Per-map settings: parameter overrides, extra seeds, `block` boxes, `wade`, `max_drop`, cut-plane offsets, the hide hook (9.4), notes. Optional. |
| `metadata/mapgen/<map>.style.json` | agent, then people | The styling decisions (section 8). |
| `metadata/ornaments/<map>.json` | `assemble` (`generated`), people (`manual`, `overrides`) | Labels and ornaments, in the existing format |
| `img/svg/<map>.svg` | `assemble` (`.gen`), Spalose (`.art`) | The map (Q1). This is what ships. |
| `tools/mapgen/` | | The build-time code and its tests. Never part of the addon. |

### Bundle (not committed, under the gitignored `build/`)

One folder per map, `build/mapgen/<map>/`. Every stage reads and writes only here, plus the committed files above. (Superseded: since [SPEC.md](SPEC.md) section 24 the bundle lives in the work root, `runs/<zone>/map<N>/` and `cache/<zone>/map<N>/`.)

```
build/mapgen/245/
  frame.json                 section 5
  collision.npz              decoded triangles (cache)
  nav/main.spans.npz         Recast compact heightfield of the main bake, flattened
  nav/sa<id>.spans.npz       one per sub-area bake
  nav/reach.npz              per-span reached flag, level, piece, seed
  geometry/walkable.geojson  pieces, interiors, water, hidden edges, unreached components
  geometry/edges.geojson     outline and inner edges as segments with default line classes
  geometry/steps.geojson     steps and stair flights
  geometry/features.geojson  doors, zone lines, lifts, sub-area boxes, markers
  heights/L0.npy, L1.npy     float32 height in yalms, NaN where no floor, grid 2048
  heights/L0.png             preview, coloured by height
  heights/hillshade.png      8-bit, grid 2048
  render/cut_L0.npy          cut surface used for the level-0 render
  render/R0_L0.png, R0_L1.png, R0_full.png    collision renders
  render/R1_*.png, R2_*.png  MMB renders, when built (stretch)
  ref/game.png               the client's 512 map, decoded and upscaled to 2048
  ref/art.png                copy of img/maps/<map>.png (2048)
  agent/candidates.geojson   shapes the agent classifies
  agent/candidates.png       candidates outlined and labelled over render and art
  agent/brief.md             generated facts for this map (counts, levels, warnings)
  out/<map>.svg              assembled SVG before it is copied to img/svg
  out/<map>.png              rsvg-convert render at 2048
  check/check.json, check/report.md, check/overlay.png, check/diff.png
  log.txt                    one line per stage: counts, timings, warnings
```

Geometry files are GeoJSON FeatureCollections in map units (a plain container; no geographic CRS). Coordinates have 3 decimals. Every feature has a stable `id` (9.3) and a `kind`.

Renders and decoded textures are Square Enix data. They stay in `build/` and are never committed or embedded in a committed SVG (Q6).

## 5. The frame file

`frame.json` holds everything needed to place data on the map. Only the `frame` stage writes it, except `levels`, which `walkable` fills in.

```jsonc
{
  "format": "remapster-mapframe/1",
  "map": "245",
  "zone": 245, "map_id": 0, "remapster_map": 1,
  "record": { "scale": 4, "off_x": -288, "off_y": -208, "file_id": 5494 },
  "s": 0.8,                                   // map units per yalm
  "grid": 2048,                               // raster size of heights, renders, masks
  "bounds": {                                 // world box that is baked and rendered: the 512 frame plus a margin
    "x": [-376.0, 296.0], "n": [-396.0, 276.0], "margin_yalm": 16   // frame alone: x -360..280, n -380..260
  },
  "client": { "tables_date": "2026-11-27", "zone_dat": "<path of file 345>", "sub_area_dats": ["<13 paths>"] },
  "params": { /* effective parameters: defaults from tools/mapgen/params.py with metadata/mapgen/<map>.json merged in */ },
  "levels": [                                 // filled by walkable
    { "level": 0, "h": [-10.8, 7.0], "area_u2": 0.0 },
    { "level": 1, "h": [3.9, 15.0], "area_u2": 0.0 }
  ],
  "tiers": ["own", "tool:gordianxi-mit"]
}
```

The bounds are the 512 frame converted back to world, plus `margin_yalm`. Culling by bounds only removes scenery far outside the map. For 245 the bounds are 672 × 672 yalm, and Upper Jeuno's ring and the water plane lie inside them. Scenery inside the frame is handled by reachability (6.3) and the agent's classes (8).

## 6. Scripts

All code lives in `tools/mapgen/`. It runs as `python3 -m tools.mapgen <stage> <map>`, and `all` runs every stage except the agent. Python 3 with numpy, shapely 2, scipy, Pillow and jsonschema, run through `uv run --with ...` as the POC was. The Recast bake is a small C++ program built with g++ against Recast fetched at build time.

DAT access reuses `tools/gatherers/dat.py` (`Client`: VTABLE/FTABLE, RID boxes, map records). `RidBox` gains the `param` field (the sub-area id of `m` records). Nothing else in the gatherers changes.

Each stage logs its counts and timings to `log.txt`, and to stderr with `-v`.

### GordianXI-derived code

`collision.py` (from the POC's `mzb.py`: key table lookup, ZoneDef selection and decryption, triangle decode, map_id bits, `interior_file_id`) and, if built, `mmb.py` are derived from GordianXI (MIT, © GordianXI Team). Each file starts with a header naming the GordianXI source files it follows and carries the MIT notice. `tools/mapgen/THIRD_PARTY.md` lists them. They stay in `tools/` and are never copied into the addon.

### What is ported from the POC and what is rewritten

| POC file | Fate |
|---|---|
| `mzb.py` | **Ported** to `collision.py` (GordianXI-derived, see above). Its `file_path`, `sections` and `interactions` are dropped in favour of `tools/gatherers/dat.py`. Output axes change to x, n, h. |
| `gen_svg.py` | **Partly ported** to `walkable.py`: `floor_mask`, `project`, `_samples`, `in_frame`, and the union, weld, closing, simplify and island filter of `walkable_polygon`. **Rewritten**: `reachable()` is replaced by the Recast bake and flood (6.3). `write_svg` is replaced by `assemble` (9). |
| `compare.py` | **Ported** to `check.py` almost unchanged: art masks (`line`, `field`, `dark`), IoU, both shift searches, edge distance, overlay and diff. **Added**: containment, interiors left out of the edge metric, the client map as the gating reference, the enclosed-region mask for G5, the report. |
| `heights.py` | **Rewritten**. The POC's file is a debug view. The new one writes a height raster per level. |
| `survey.py`, `assemble.py`, `ship_fit.py` | Not ported. The regression set (11) replaces the survey driver. |
| remy's `ffxi_maps.py png` | **Ported** to `refs.py` (PAL8 and DXT3 map decode, bottom-up rows). Our own code. |

### 6.1 `frame`

- **In**: client map records, `metadata/zones/<zone>.json` (to map the Remapster map number to a map_id), `metadata/mapgen/<map>.json`.
- **Out**: `frame.json`.
- **How**: look up the record by (zone, map_id) and take the file id from the record, never from the zone id (some zones borrow maps). Compute the bounds. Merge the parameters.
- **Hard cases**: zone files whose map order differs from map_id order (Oztroja map_id 15 is Remapster map 7), and zones with no record (ships). Those fail with a clear message.
- **Tests**: 245 and 151_1 records match `map-records.tsv`. A map key with no record fails.

### 6.2 `collision`

- **In**: zone model DAT (`100 + zone`), the sub-area DATs named by RID `m` records, `FFXiMain.dll` key table.
- **Out**: `collision.npz` with per-triangle arrays: `a`, `b`, `c` (world, x/n/h), `normal`, `wall` (bit), `terrain` (4 bits), `map_id`, `roofed`, `source` (0 for the zone DAT, else the sub-area id).
- **How**: the POC decoder, unchanged in logic.
- **Tests**: 151_1 triangle count and map_id histogram match the POC (504,257 triangles, mapIds 0-6 and 15). 245 matches the facts in 1.2. A synthetic payload round-trips through `decode_triangles`.

### 6.3 `bake`: Recast reachability, levels and pieces

This replaces the POC flood fill, which is where Lower Jeuno failed: it kept some upper pieces and dropped parts of the street.

**Why Recast, and which part.** Recast (Zlib licence, fetched at build time, never vendored or shipped) voxelizes a triangle soup into a heightfield with proper walkable-height and climb rules. We use it up to the compact heightfield: rasterize the triangles with an area id each, filter low-hanging obstacles, filter spans with too little headroom, then build the compact heightfield with its neighbour links. We do not build regions, contours or a polymesh. The flood, levels and pieces are computed in Python over the spans. That is easier to test than a polymesh graph, and it keeps the exact collision edges for the outline (6.4).

**`tools/mapgen/recast/bake.cpp`** (about 150 lines):

- **In**: a binary file from Python: header (magic `RMTS`, version, counts, bounds, parameters), `float32` vertices (x, h, n, so +y is up as Recast expects), `int32` triangle indices, `uint8` area ids.
- **Out**: a binary file of compact spans. For each span: cell i, cell j, floor height `y`, headroom `h`, area id, and the indices of its 4 neighbours (−1 for none). Compaction drops non-walkable spans, so the file also holds the **obstacle spans**: for each cell, the area-0 spans of the `rcHeightfield` taken before compaction, as (cell i, cell j, bottom, top), unclipped. The file stays small, and wall columns usually have no walkable span of their own, so a clip per cell would drop the spans 6.4 needs. 6.4 reads wall heights from them.
- **More spans than Recast can number** (2026-12-23). `rcCompactCell.index` has 24 bits, so in a bake of more than 16,777,216 walkable spans it starts from 0 again, and the file is wrong. `bake.run_bake` reads the count in the file's head; over the limit it bakes the soup again in strips of rows and joins them. Each strip is baked on the whole grid, with only the triangles near it: Recast rounds against the grid's start and cuts each triangle by itself, so the strip's rows, and their links to the rows beside it, are exactly those of the whole bake. The joined bake must have as many spans and obstacles as the head of the whole one says. A strip that is itself over the limit is halved; at one row the bake stops with an error. A bake under the limit goes the way it always did, byte for byte. Widening the count would have meant a Recast of our own, built again on every computer.
  `reach`, `walkable` and `extract` hold several numbers a span, so their memory grows with it. Since then they read links and triangles in blocks and keep a word a span as a number. On 125, 31.8 million spans, nearly all of them reached, setup peaks at 5.7 GB.
- **Build**: `python3 -m tools.mapgen build-recast` fetches a pinned Recast release into `build/third_party/recastnavigation/` and compiles with g++. No cmake. Nothing from Recast is committed.

**Bakes.** One bake for the main area and one per sub-area:

- **Main bake**: zone-DAT triangles, minus the shop shells' floors. A zone-DAT **floor** triangle is left out when its 2D position lies on a sub-area's floor footprint (the sub-area's floor triangles projected and unioned) and its height is within ±`climb` of that sub-area floor there. Zone-DAT walls are always kept. The `m` boxes play no part in this rule: they straddle the doorways (6-10 yalm wide, against interiors of 12-34 yalm), and most of the floor inside them is street or walkway, so cutting by box would open a hole about 10 × 10 yalm in front of every shop.
- **Sub-area bake**: that sub-area's DAT triangles only, seeded by its `m` boxes and the doors that touch them. Stacked shops such as `m6t5` and `m6t8` are separate bakes, so their stacking needs no special handling.

**Area ids** (assigned per triangle before the bake). Every triangle inside the bounds goes in. Triangles of other map_ids go in as area 0, because they still block headroom.

| id | meaning |
|---|---|
| 0 | not walkable: wall bit set, steeper than ~~50° (POC rule)~~ 44.9° (SPEC 55), facing down, or another map_id. Still blocks. |
| 1 | floor |
| 3 | water (terrain 9) |

**Parameters** (defaults in `params.py`, overridable per map):

| param | default | note |
|---|---|---|
| cell size | 0.25 yalm | 0.8 px at scale 4, 3.2 px at scale 1 |
| cell height | 0.1 yalm | |
| walkable slope | ~~50°~~ 44.9° | tried in the game, SPEC 55 |
| agent height | 2.0 yalm | |
| climb | ~~1.0~~ 0.5 yalm | tried in the game, SPEC 55. The ±`climb` of the main bake, the door portals and the water is 1 yalm still (`NEAR`) |
| agent radius | 0 | We want the true edge, not an eroded one. |
| ledge filter | off | With radius 0 it would eat one cell at every drop. |
| `wade` | per zone kind: on in fields, off in towns and dungeons | water spans passable. Field ponds and shallows (Bibiki) are wading surfaces; Lower Jeuno's plane and Bastok's river plane are not. |
| `max_drop` | 0 (off) | one-way drops up to this height |
| `min_piece` | 4 m.u.² | smallest level region kept as its own piece |

**Flood (`reach.py`)**, per bake:

1. **Seeds**, all 3D: every RID `_` door, `m` sub-area, `@` lift and `e` event box, live captures for this zone and map, and the extra seeds in `metadata/mapgen/<map>.json`. RID centres are client coordinates (height negative-up) and are converted to h. A box seeds every span inside it grown by 1 yalm horizontally (door boxes are 0.2 yalm deep, under one cell) and within the vertical window centre ± size/2 + 2 yalm (the POC's window). If several floors qualify, the one nearest the box centre's height wins. Hand-placed markers are 2D, so they are not seeds; the check uses them (G4).
2. **Zone-line boxes** (`z`): spans inside are reached but do not spread further. That keeps the exit itself and stops the fill running into terrain past the line.
3. **Edges**: the compact heightfield's neighbour links (they already respect climb and headroom), plus:
   - **door portals**: inside each `_` box grown by 1 yalm, all spans within `climb` of the box floor are joined, so gates whose collision is closed stay passable.
   - **one-way drops**, only where `max_drop` > 0 for this map: a directed edge from a reached span to a span in a neighbouring cell whose floor is between `climb` and `max_drop` lower. Off by default. Morimar needs it; 245 does not.
   - Water spans are passable only where `wade` is on (FFXI has no swimming; field shallows are waded).
4. **BFS** over that graph from all seeds (`scipy.sparse.csgraph.breadth_first_order`).
5. **Levels**: for each reached dry span, count the reached dry spans in the same column that lie below it with at least `agent height` of gap. That count is the span's level. A ramp or walkway that lies over nothing stays on level 0. Levels are only used for draw order and hidden edges, never to decide where a wall is.
6. **Level cleanup**: regions are defined over spans, one grid per level: the level-k grid holds, per cell, the level-k span of that column if there is one (at most one, since a column's level-k span is unique). A region is a 4-connected set of level-k spans that are also linked by the heightfield. Regions under `min_piece` take the level of the neighbour they share the longest border with. That removes the noise where an eave or a walkway overhangs by a cell or two. The count of relabelled cells is logged.
7. **Pieces**: connected components of reached spans of one level under the neighbour links. A piece is the unit the agent can class (a crossbar, the walkway, a sunken section).
8. **Unreached components**: connected components of unreached floor spans larger than `min_unreached` (default 25 m.u.²). They are not drawn as walkable. They become candidates (roofs as building footprints, crossbars if they are not walkable, Upper Jeuno's ring as context), and the report lists them with bbox and heights.

- **Out**: `nav/*.spans.npz`, `nav/reach.npz` (reached, level, piece, seed that reached it).
- **Hard cases**:
  - **Overlapping floors with no height gap** (245). Height bands cannot work (1.2). Column stacking only looks at what lies below in the same column.
  - **Side-by-side floors at different heights** (245's east walkway at +5 to +7 beside the street at 0; the sunken middle at −7). They can share a level and even a piece, if stairs join them. The wall between them is found by 6.4's inner edges, not by levels.
  - **The water plane** (8,000 yalm² at h −6, west of the street). Not passable by default, so it is never reached. It enters `walkable.geojson` only under the 3D touching rule in 6.4, and even then the agent decides whether it is drawn. Expected outcome for 245: not reached; either not touching (left out) or a `water` candidate the agent classes `drop`, since the art shows parchment.
  - **The west strip.** The survey's reached floor west of the art's west wall. The step-2 report lists it as its own piece or pieces with heights, and the R0 renders at levels 0 and 1 show it in 3D. If it is roofs within climb, the fix is a `block` box in `metadata/mapgen/245.json`. If it is real floor, it stays, and G1's expectation drops (1.3).
  - **Roofs reached by mistake.** The report lists every level-1+ piece with its area and height. The fix is a per-map `block` box, not a code change.
  - **Multi-floor dungeons.** For zones with three or more map records the default is `reach: off`, as in the survey, and the bake only computes levels, pieces and edges. Every floor span of the map's map_id then counts as reached. Revisit once Recast's climb rule has been checked there.
- **Tests** (synthetic soups, each a few dozen triangles): a bridge over a street (two levels, ramps stay level 0); a roof with no access (unreached); a door gap reached only through the door seed; a door box 0.2 deep seeds a span; a zone-line box (reached, not crossed); water beside a street (not reached, not crossed); a 2-yalm drop reached only when `max_drop` is set; an overhang of one cell (relabelled, no sliver). On 245: all 19 doors seed a span on the right floor (the three at +7.7 seed the upper floor), every `z` box is reached, each of the 13 sub-area bakes reaches floor, and in front of each `_` door the street side (1 yalm out, at the door's floor height) lies inside the walkable area. Synthetic: a shop shell with a floor, an interior on the same footprint and a street in front; the shell floor goes and the street stays whole.

### 6.4 `walkable` and edges

- **In**: `collision.npz`, `nav/*`, `frame.json`.
- **Out**: `geometry/walkable.geojson`, `geometry/edges.geojson`, `levels` in `frame.json`.
- **How**:
  1. Each floor triangle samples a few points (POC `_samples`) and looks up the span under each sample at the triangle's height, within ±`climb`. The triangle is kept if at least half its samples hit reached spans, and takes their majority piece. Cells relabelled by the cleanup carry their new piece. Triangles with no reached sample are dropped and counted.
  2. Per piece: POC union, weld, closing (`CLOSE_PX`), simplify (`SIMPLIFY_PX`), drop islands and holes under `MIN_AREA`. Then intersect with the piece's own cells grown by one cell, so a large triangle cannot carry floor past where Recast stopped. Each sub-area bake gives `interior` pieces the same way.
  3. **Water**: water triangles are kept if reached (`wade` maps), or if they **touch in 3D**: the water surface lies within `climb` of the floor of a reached span in a neighbouring cell. They are unioned the same way into `water` features. Every water feature is also a candidate the agent may class `drop` or `context` (8).
  4. **Hidden edges**: parts of a level-0 piece's outline that lie under a level-1+ piece. `assemble` adds hidden edges under unreached candidates the agent classes `bridge` (9.2).
  5. **Edges** (`edges.geojson`), every unwalkable border as segments:
     - the outer outline of every piece;
     - **inner edges**, two kinds of cell border at a reached span:
       - the neighbouring column holds a reached span that is *not* linked to it and whose floor differs by more than `climb` (the wall between the east walkway and the street, and around the sunken middle);
       - **a wall between floors**: the neighbouring column holds an obstacle span (6.3 output) whose top rises more than `climb` above the reached span's floor, **and** within 2 cells beyond the wall column there is a reached span whose floor lies within `climb` of this span's floor. This catches fences, railings and façade walls between two floors at the same height, which the closing step and the one-cell growth would otherwise bridge in the fill. Only these wall cells are subtracted from the fill, and both floors keep their own fill. A wall with no reached floor close beyond it is not an inner edge: it stays the piece's outer outline, taken from the triangle union with its closing step as before, so outer walls keep their POC shape.

       The borders are chained from the span grid into lines, then `linemerge` and `simplify(SIMPLIFY_PX)`, so their accuracy is one cell (0.8 px at scale 4).
     - **Coinciding lines**: along an inner edge, piece outlines are dropped. Wherever an outline segment runs within one cell plus `CLOSE_PX` of an inner edge, the inner edge is drawn and that stretch of outline is removed. The ends of inner edges snap to the remaining outline within one cell, so lines meet without gaps or overshoots.

     Each segment gets a `side` from what lies beyond it: `rise` (floor or wall more than `climb` above), `drop` (floor more than `climb` below), `water` or `void`. An inner edge between two floors takes the lower floor's view, `rise`. The default line class follows the style sheet: in towns every side except `water` is `wall_built` (straight, no wobble). Elsewhere `rise` and `void` are `wall`, `drop` is `wall` (`cliff` in fields). `water` is `water_edge` everywhere. The zone kind (town, field, dungeon) comes from `params.theme_kind`, with defaults per zone in `params.py`.
  6. Doors and zone lines cut edges, inner edges included: a segment that crosses a `_` box becomes `door`, and one that crosses a `z` box becomes `exit` (drawn open, with a passage stub).
- **Feature kinds** in `walkable.geojson`: `walkable` (with `level`, `piece`, height range), `interior` (with `sub_area`), `water`, `hidden_edge`, `unreached` (with height range, area).
- **Tuning**: `CLOSE_PX` and `SIMPLIFY_PX` stay in map units as in the POC for attempt 1 (Q9).
- **Tests**: two floors 6 yalm apart with no 2D overlap give an inner edge between them; the same with a stair between them gives an inner edge along the wall and none across the stair; two separate pieces side by side give exactly one line between them; a 0.3-yalm fence 1.5 yalm tall between two floors at the same height gives one line and two fills; a corridor bounded by walls on both sides keeps its outer outline from the union and gets no inner edges; a walkway overhanging a street by 1 yalm gives no sliver piece; water 2 yalm below a street is left out, water at street level is kept. 151_1 with `reach: off` reproduces the POC polygon (area within 0.1%, Hausdorff under 0.2 units). A 245 smoke test: pieces per level and 13 interiors.

### 6.5 `heights` and hillshade

- **In**: kept floor triangles per level, `frame.json`.
- **Out**: `heights/L<k>.npy` (float32 yalms, NaN off the floor), preview PNGs, `heights/hillshade.png`.
- **How**: z-buffer rasterization of the kept triangles into the grid, highest surface per pixel within the level. Hillshade from level 0 per the style sheet (azimuth 315°, altitude 45°, slope in yalms). Outside the walkable area the height is filled from the nearest floor, for the render's cut surface only.
- **Lower Jeuno**: a town, so the style sheet gives it no hillshade. The file is still written, and the token opacity decides.
- **Tests**: a tilted plane gives the expected gradient. A two-level soup gives two rasters that differ where they overlap.

### 6.6 `features`

- **In**: RID boxes, `metadata/generated/markers/<zone>.json`, `metadata/zones/<zone>.json`, live captures.
- **Out**: `geometry/features.geojson`. Ornament entries (exits, door labels) are produced in `assemble` from these features.
- **How**: each RID box becomes a feature with its projected oriented rectangle, world centre and kind: `door` (`_`), `zone_line` (`z`, with its destination from the gatherers' pairing), `sub_area` (`m`, with `param`), `lift` (`@`), `event` (`e`). Hand-placed and generated markers become point features of kind `marker` for the check. **Hand-placed positions win** (owner's rule): where both exist only the hand-placed one is kept, with the generated one's id noted.
- **Ladders**: no known client record, so no generated source. Lower Jeuno has none.
- **Unexplained records** go into the brief and the report. For 245: `zmru`/`zmrr`.
- **Tests**: projection of a rotated box; the hand-placed-wins merge.

### 6.7 `steps`

Steps are the thin lines: height changes inside the walkable area that a player walks over.

- **In**: `collision.npz`, `heights/L*.npy`, `walkable.geojson`.
- **Out**: `geometry/steps.geojson` with kinds `step` and `flight`.
- **How**: a **riser** is an area-0 triangle (wall bit or steep) whose vertical extent is between 0.1 yalm and `climb`, with walkable floor of the same piece within 0.5 yalm of both its top and its bottom (checked in the height raster on either side). Its projected top edge is a step line. Anything taller than `climb` is not a step: a player cannot walk up it, so it is an inner edge (6.4), drawn thick. Segments are merged with `shapely.ops.linemerge` and clipped to the walkable area minus 1 px from every edge, so they never double a thick line. Three or more parallel step lines (angle within 10°) spaced under 1.5 yalm form a `flight` with its rectangle and climbing direction, which the agent may draw as the `stairs` stencil.
- **Hard cases**: short wall-flagged decoration (kerbs, planters). Lines shorter than `min_step_len` (default 1 yalm) are dropped. Ramps make no risers and so no lines, which is what the art does.
- **Tests**: a synthetic staircase gives one flight with the right count and direction. A ramp gives nothing. A 1.5-yalm wall gives no step line (it is an inner edge).

### 6.8 `refs`

- **In**: the client map image DAT (from the record), `img/maps/<map>.png`.
- **Out**: `ref/game.png` (decoded, rows flipped, upscaled to 2048 with nearest neighbour) and `ref/art.png`.
- **Decoding**: PAL8 images (flag 0xB1) have a u32 at 0x69, the BGRA palette at 0x6D and the indices at 0x46D, stored bottom-up; alpha is doubled and capped at 255. DXT3 images (0xA1) have their blocks at 0x75. remy's `ffxi_maps.py` reads the PAL8 palette and indices 4 bytes early, which shifts the image 16 px at 2048; build step 1 found and fixed this.
- **Tests**: decode 245's map (file 5494), check 512×512 and not blank.

### 6.9 `render`: top-down render

The render serves the agent (what is a building, a roof, a crossbar), Spalose (a hidden tracing layer) and the reviewer. It never feeds geometry. No game client and no GordianXI at run time.

**Tiers.** R0 is the floor for attempt 1 (G8). R1 and R2 are stretch goals that slot in later without changing anything else.

| tier | source | what it shows |
|---|---|---|
| R0 | collision only (`collision.npz`) | triangles shaded by height, normal and terrain code (water tinted), cut per level. A cleaned-up POC `heights.py`. |
| R1 | MMB meshes, vertex colours | the zone's look with its baked lighting, no textures (stretch) |
| R2 | MMB meshes, vertex colours × textures, alpha test | close to what a player sees from above (stretch) |

**Projection.** Orthographic, looking straight down. Screen position is the frame transform at grid size. Depth is world height, higher wins. Face culling off.

**Cut surface per level.** A flat cut plane cannot work for 245 (1.2). Each level gets a cut *surface*: the level's height raster (6.5), filled outside the floor from the nearest floor, smoothed with a 2-yalm box filter, plus `cut_above` (default 3.0 yalm). Everything above the cut surface at its pixel is dropped. For level 0 that removes roofs, ceilings and the crossbars, and keeps the street walls. `R0_full.png` has no cut: the zone from above with its roofs, which shows building footprints.

**R0 implementation.** A numpy z-buffer rasterizer over the collision triangles (about 120k for 245), vectorized over each triangle's pixel box. No GPU dependency. Expected well under a minute for 245.

**Resolution.** The 2048 grid by default. `--grid 4096` for zones at scale 1.

#### R1 and R2 (stretch): what the MMB decoder really is

`mmb.py` would be a port of GordianXI's `ZoneMeshDecoder.cs` (MIT, build-time only), **heuristics included**. The DAT's mesh layout is not fully documented, and the C# finds its data partly by guesswork:

- **Decryption**: two passes with the two 256-byte key tables. Pass 1 is a keyed XOR when the header mode is ≥ 5, with 64-bit counters (a 32-bit counter corrupts every byte after 32 KB). Pass 2 swaps 8-byte blocks between the two halves of the body under a condition. A mesh count of 0 means a collision-only model, which is skipped.
- **Finding the submesh**: first from an offset at `0x20 + 0x1C`. Failing that, from alternate offsets at `0x4C`, `0x5C`, `0x50` and `0x58`. Failing that, by scanning for a header that looks plausible: a printable 16-byte texture name, at most 20,000 vertices, at most 60,000 indices.
- **Layout choice**: bits of a config word at offset 4 choose the vertex stride (`0x2`: 48 bytes with a wind delta, else 36) and strips versus lists (`0x1`), with a `count % 3` fallback. A 36-byte vertex is position 12, normal 12, BGRA colour 4, UV 8. The 48-byte one adds a 12-byte wind delta after the position, which we ignore.
- **Repair**: single corrupt vertices are clamped to the submesh's median position.
- **Placement**: the `0x1C` ZoneDef's object list (mesh name, translation, rotation, scale, flags), decrypted by the same XOR pass `collision.py` runs. Negative scale mirrors.
- **Textures** (`0x20`): a flag byte, a 16-byte name, a BITMAPINFOHEADER. Flag `0xA1` is DXT1/DXT3, which Pillow's `bcn` decoder reads. `0x91`/`0xB1` are palette or plain bitmaps. A missing texture falls back to vertex colours and is logged.

The first R1 step is a **probe**: report how many of 245's 226 meshes decode by each path (direct, alternate offset, scan, failed), and how many of its 98 textures decode. R1 goes ahead only if nearly all meshes decode by the direct or alternate path. R1/R2 rendering would use moderngl on a headless EGL context, with alpha under 0.5 discarded.

**Tests** (R0): a synthetic roof over a floor is dropped by the level-0 cut and kept in `full`. 245's R0 level-0 render covers the walkable area.

### 6.10 `candidates`

- **In**: all geometry, renders, refs.
- **Out**: `agent/candidates.geojson`, `agent/candidates.png`, `agent/brief.md`.
- **How**: a candidate is a shape the agent can give a class. Each has its stable id (9.3). The image shows a short label per candidate, and the brief has the label → id table. Sources:
  - holes in a piece: pillars, planters, fountains, buildings standing in a square
  - unreached components: roofs, crossbars if not walkable, out-of-reach platforms, neighbouring districts
  - level-1+ pieces: walkways and walkable crossbars
  - interiors, one per sub-area
  - water features
  - stair flights
  - edge segments (their ids and default classes only; not drawn as labelled shapes)
- The image is the best render at level 0 with candidates outlined and labelled. A second panel shows the art with the same outlines. The brief lists counts, levels, pieces, unexplained RID records and what the check found on the bare geometry.

## 7. The geometry the scripts own

The agent cannot change any of these. `assemble` takes them from the bundle, never from the style file:

- walkable pieces, interiors and water from the collision
- edge segments' geometry (the agent may change a segment's class, not its shape)
- steps and flights' geometry
- door, zone-line and lift positions
- the frame

Hidden edges are computed by the scripts, from level-1 pieces and from candidates the agent classes `bridge`.

## 8. The agent styling step

### 8.1 What the agent receives

The bundle `build/mapgen/<map>/`, read-only, plus:

| file | why |
|---|---|
| `tools/mapgen/agent/PROMPT.md` | the instructions and the contract below, the same for every map |
| `agent/brief.md`, `agent/candidates.geojson`, `agent/candidates.png` | what to decide |
| `render/*.png`, `ref/art.png`, `ref/game.png` | what to look at |
| `geometry/*.geojson` | exact shapes, for placing stencils and labels relative to them |
| `docs/style/style-sheet.md`, `docs/style/tokens.json`, `assets/stencils/` | the vocabulary |
| `docs/ornaments/format.md`, `metadata/ornaments/<map>.json` | labels: what exists and how to write them |
| `metadata/mapgen/<map>.style.json` | the previous decisions, if any, with orphans marked |

### 8.2 What the agent writes

Exactly one file: `metadata/mapgen/<map>.style.json`. It never writes SVG and never draws shapes.

```jsonc
{
  "format": "remapster-mapstyle/1",
  "map": "245",
  "classes": {                                   // stable candidate id → class
    "unreached.0.3fa91c2e": { "class": "bridge", "note": "crossbar over the street, not reached" },
    "unreached.0.77d0be14": { "class": "building" },
    "unreached.0.0c4e58aa": { "class": "context", "note": "Upper Jeuno ring road, faint like the art" },
    "water.0.91b2d7f0":     { "class": "drop", "note": "the art shows parchment here" }
  },
  "segments": {                                  // edge segment id → line class, only where the default is wrong
    "edge.0.5d1e0a77": "cliff"
  },
  "stencils": [
    { "id": "t001", "stencil": "stairs", "at": [270.4, 300.1], "rotate": 35, "scale": 1.0, "for": "flight.0.a0c3e911" }
  ],
  "labels": [                                    // ornament entries in the ornaments format, without `source`
    { "id": "place:market-bridge", "type": "place",
      "anchor": { "world": { "x": -20.0, "y": -40.0 } },
      "label": { "text": "Market Bridge", "rotate": -55 } }
  ],
  "orphans": [],                                 // filled by stylecheck: decisions whose id no longer exists
  "notes": "free text for the reviewer"
}
```

**Classes** (fixed list in `tools/mapgen/agent/classes.json`): `building`, `bridge`, `walkway`, `interior`, `cliff`, `mountain`, `rock`, `water`, `vegetation`, `context` (drawn faint, not walkable), `drop` (not drawn), `unknown` (drawn as a plain hole, flagged in the report).

**Labels**: anchors follow the ornaments format: game positions in world coordinates (Windower axes), and `map` anchors only for furniture. `assemble` writes them into the `generated` section of `metadata/ornaments/<map>.json`, with `source: {kind: "generated", rule: "mapgen.agent", key: <label id>, confidence: "medium"}` (the ornament schema has no `agent` confidence; the rule `mapgen.agent` marks them). `generated` is rewritten on every run, so agent labels live in the style file. People change them through `overrides`, as for any generated ornament.

### 8.3 Allowed and not allowed

The agent **may**:

- set the class of any candidate, including `drop` or `context` on a water feature (a drawing choice; the water geometry stays in the bundle and in the check)
- class an unreached candidate that crosses the walkable area as `bridge`; the street edge under it then becomes a hidden edge
- change an edge segment's line class to `wall`, `wall_built`, `water_edge`, `cliff` (the `wall` line plus `cliff-edge` ticks on the downhill side, per the style sheet), `door` or `exit`
- place stencils from `tokens.json`, rotated and scaled 0.8-1.25×
- write labels in the ornaments format

The agent **may not**:

- move, add or remove walkable, interior, water, step or edge geometry
- draw free shapes (cut for attempt 1; unreached components already give footprints and context)
- place a stencil whose footprint covers more than 10% walkable, except floor-safe stencils (`stairs`, `door`, `bridge`, `tuft`, `ladder`)
- invent colours, line widths or stencils (those belong in `tokens.json` and `assets/stencils/`, edited by people)
- write any file other than the style file

**Smoothing and wobble are not agent decisions.** The brief gave line smoothing to the agent; this spec moves it into `assemble` on purpose. Deterministic smoothing from the tokens (town and dungeon lines straight, natural edges wobbled, seeded from zone and map) gives the same map on every run and cannot drift off the geometry. The agent controls it only through the line class.

### 8.4 How its output is checked

`python3 -m tools.mapgen stylecheck <map>` runs, in order:

1. JSON Schema (`tools/mapgen/agent/style.schema.json`).
2. **Orphans**: every id the file refers to (classes, segments, stencil `for`) is looked up in the current bundle. Ids that no longer exist move to `orphans` with their old decision, as `generator.orphans` does in the ornament format. Everything else is kept. There is no whole-file staleness gate: one moved vertex only orphans the decisions about that shape.
3. Every stencil name is in the tokens. `bridge` is only on candidates that cross walkable area.
4. Stencil footprints follow the floor-safe rule.
5. Labels pass `docs/ornaments/validate.py`. No label box crosses a thick line, measured with the label font size from the tokens and an average glyph width.
6. Candidates with no class are warnings, not errors.

Errors stop `assemble`. Warnings and orphans go in the report.

The agent's loop, written into PROMPT.md: write the style file, run `stylecheck`, run `assemble`, look at `out/<map>.png` next to `ref/art.png`, revise. It stops after 3 rounds or when nothing changes, and re-places or drops any orphans. Then a human reviews (10).

## 9. SVG layer contract

### 9.1 Document

- `viewBox="0 0 512 512"`, `width="2048" height="2048"`.
- `<metadata>` holds a `rm:mapgen` element with the frame (map, zone, map_id, record), the tool version, the input hashes (geometry, style file, ornaments, tokens) and the tiers.
- `<defs>`: the `rm-` classes, patterns, filters and symbols, generated from the tokens and stencils on every run. Defs whose ids do not start with `rm-` are Spalose's and are copied through.
- Inkscape's `sodipodi:namedview` is copied through.

### 9.2 Layers

The style sheet's eleven layers, bottom to top, each `<g id="<layer>" inkscape:groupmode="layer" inkscape:label="<layer>">`, with `<layer>.gen` and `<layer>.art` sublayers as the style sheet defines. Generated-only layers have no `.art`; `walls` has one (Q12). Inside `.gen` the groups are fixed:

| layer | `.gen` groups (ids) | from |
|---|---|---|
| `paper` | `paper.gen.fill`, `paper.gen.edge` | theme |
| `shading` | `shading.gen.hillshade` (fields only), `shading.gen.render` (hidden; a **linked** `<image>` pointing at the bundle's best level-0 render, not embedded; Q6) | heights, render |
| `terrain` | `terrain.gen.walkable-L0`, `terrain.gen.walkable-L1`..., `terrain.gen.context` | walkable, style |
| `water` | `water.gen.fill`, `water.gen.edge` | walkable, style (features classed `drop` are left out) |
| `walls` | `walls.gen.L0`, `walls.gen.L1`..., `walls.gen.hidden` (dashed), `walls.gen.interiors` (faint room outlines, Q5) | edge segments with their classes |
| `steps` | `steps.gen.steps`, `steps.gen.stairs` | steps, style |
| `buildings` | `buildings.gen.blocks`, `buildings.gen.bridges`, `buildings.gen.doors` | candidates classed `building`/`bridge`, features |
| `decorations` | `decorations.gen.stencils` | style |
| `grid` | `grid.gen` | theme |
| `labels` | `labels.gen` | ornament file (`generated` + `overrides` + `manual`) |
| `ornaments` | `ornaments.gen` | ornament file furniture |

Level-1 walkable fills sit above level 0 in the same layer, outlined with the `bridge` look, so a crossing reads as lying on top of the street. Unreached candidates classed `bridge` are drawn in `buildings.gen.bridges`. Under both, the level-0 edge is in `walls.gen.hidden`, dashed.

Geometry uses the `rm-m-*` classes, so a token change restyles every map on the next run.

### 9.3 Stable ids

Every candidate, edge segment, flight and `.gen` element has an id that stays the same across runs while its source does not change:

- from a source record: `door._6tb`, `exit.z6t0`, `stencil.t001`
- from geometry: `<kind>.<level>.<hash8>`, where `hash8` is the first 8 hex digits of a sha256 over the feature's vertices rounded to 0.25 map units, in a canonical start and direction. Small regenerations that do not move a shape keep its id. Real changes give a new id, and `stylecheck` reports the old one as an orphan.

The style file, the hide hook and the ornament overrides all refer to these ids.

### 9.4 Keeping hand work: `.art` and the hide hook

`assemble` reads the existing `img/svg/<map>.svg`, if there is one, with lxml, and:

1. copies every `<layer>.art` element (deep copy) into the new tree,
2. copies any top-level layer it does not know, at its original position among the known layers,
3. rewrites every `.gen` element from scratch.

Hand work survives by content, not by bytes: serialization can change quoting or namespace prefixes. The test compares the C14N form of each copied subtree before and after.

**Hiding a generated element that Spalose redrew** is still undecided (style README, question 11). The hook is one function, `hidden_ids(map) -> set[str]`, that `assemble` calls before writing `.gen` groups. Every element whose id is in the set is written with `display="none"` and `rm:hidden="1"`, so Inkscape still lists it and it can be shown again. Today the function reads `hidden: []` from `metadata/mapgen/<map>.json`. If the owner and Spalose choose "the generator notices a deleted `.gen` element", only that function changes. The report lists hidden ids that point at nothing.

**Test (G10)**: put a path in `buildings.art` and a custom top-level layer into a 245 SVG, rerun `assemble`, and compare both subtrees in C14N.

## 10. The check step

`python3 -m tools.mapgen check <map>` reads the bundle and the assembled SVG and writes `check/check.json`, `check/report.md`, `check/overlay.png` and `check/diff.png`.

**Metrics**:

1. **Edge distance to the art's walls** (POC `compare.py`, `line` style for 245): median, mean, p90, share within 4 px, share beyond 24 px, at zero shift and at the best shift. Over the outline and inner edges of the pieces, interiors left out. Also per edge `side` (`rise`, `drop`...), so we see which kind of edge fits.
2. **Client map**: the same edge metric and the shift search against `ref/game.png` with the `dark` or `field` mask. This is meant to be the transform gate (G2), but the POC never measured edges against the client map. Build step 1 measures the shift on 151_1, 230 and 235. If all three land within ±2 px of the art's shift (allowing for the art's 1-2 px shadow) and the edge share is usable, the gate is on. If the result is noisy, the shift is reported only, and G4's marker containment remains the guard against a wrong transform.

   **Step 1 result: the gate stays off.** Client maps have no dark strokes, so `check` uses a `client` mask (the cream fill, blue above the local parchment median). Best client-map shift at 2048: 151_1 (-3, 0), 230 (-16, -2), 235 (9, 5), 245 (16, -16), where ±16 is the search bound. 151_1 is stable; on the cities the mask also picks up icons, labels and parchment patches, and the streets are not drawn as a lighter fill. The shift is reported only. (Superseded 2026-12-17: the maps do have dark lines, fainter than the art's, and the shift is now measured from them. See `refs` in SPEC.md.)
3. **IoU** against the art's floor mask, and geometry-only and art-only areas, interiors left out. Reported, never gated: the mask counts parchment specks as floor on 245.
4. **G5 number**: walkable area outside the region enclosed by the art's wall lines (wall mask closed by 8 px, holes filled), interiors left out. A pointer for the reviewer, not a gate.
5. **Containment**: each seed, each RID `z` box (G3), each hand-placed home point, waypoint or survival guide marker (G4), as distance to walkable ∪ interiors.
6. **Structure**: levels and pieces with areas and height ranges; interiors per sub-area bake (G6); overlap regions over level 0, each marked crossing or overhang, and what covers each (G7); unreached components over the threshold; water features with area and whether they touch in 3D; edge length per class.
7. **Water guard**: any drawn water feature (not classed `drop`) over 500 m.u.² is a warning unless `metadata/mapgen/<map>.json` allows it.
8. **SVG self-check**: the SVG parses, every layer and `.gen` group in 9.2 exists, the `terrain.gen.walkable-L*` paths match the bundle's pieces (area within 0.1%), and `.art` subtrees are C14N-equal to the previous SVG's.
9. **Style**: the `stylecheck` result and its orphans.

**Gate.** `check` exits non-zero if containment fails, if the SVG self-check fails or if stylecheck has errors. G1, G5 and the art shift are reported as pass or miss and do not fail the run: a miss there is a finding to review.

**Report** (`report.md`, about one page):

```
# 245 Lower Jeuno, attempt N, <date>
Result table: G1-G12, value, target, pass/miss.
Baseline comparison: survey 245_0 vs now, same metrics.
Images: overlay.png, diff.png, out/245.png beside ref/art.png, render tier used.
Levels, pieces, interiors: table.
Overlaps over the street and what covers them.
Unreached components and water features over the threshold.
Findings: the G11 items, each answered or with where to look.
Warnings: stylecheck warnings and orphans, hidden ids that point at nothing, water guard.
Review checklist (human): walkable looks right [ ], no roofs [ ], crossings read as crossings [ ],
  interiors placed like the art [ ], styling fits the parchment maps [ ], labels readable [ ],
  reviewer, date, verdict.
```

The owner reads the report and `out/<map>.png`, ticks the checklist and commits the SVG, or files what is wrong. Spalose reviews the look when available.

## 11. Testing and regression set

- Unit tests next to the code, `python3 -m unittest discover -s tools/mapgen/tests -t .`, many small tests on synthetic data. Tests that need the client install skip when it is not there.
- **Regression set**, `python3 -m tools.mapgen regress`: 151_1 (dungeon, must stay at the POC's 0.94 within 4 px), 230 Southern San d'Oria (walled city, survey 0.84), 235 Bastok Markets (terraces and a river plane, survey 0.81), 100 West Ronfaure (field with ponds, survey 0.55; shows whether `wade` in fields behaves) and 245. One table of the key metrics against the survey numbers, so a change that helps 245 and hurts the others shows. The agent is skipped; only geometry metrics count.
- Visual check after each build step: look at `check/overlay.png` and `out/<map>.png` for 245 and 151_1.

## 12. Build order for the tooling phase

Each step ends with something that runs and is checked. Smallest useful slice first.

1. **Skeleton and the POC behind the new formats.** `tools/mapgen` package with `THIRD_PARTY.md`, `frame`, `collision` (ported, with origin header and MIT notice), `walkable` with the POC method and `reach: off`, `refs`, a minimal `assemble` that writes the full layer contract, and `check` (ported compare plus containment and report). Measure the client-map shift on 151_1, 230 and 235 and decide whether G2 gates on it (10.2). Result: 151_1 reproduces the POC numbers and 245 reproduces the survey's unfiltered run (0.32 within 4 px). Usable on its own as a dungeon map generator.
2. **Recast bakes, levels, pieces and edges.** `build-recast`, `bake.cpp`, the main and sub-area bakes, `reach.py`, inner edges, synthetic tests, plus `heights` (the cut surfaces need it) and the R0 render (needed to look at the west strip in 3D). Result: 245's report lists levels, pieces, overlaps, unreached components and water, which answers most of G3-G7 and G11 before any styling. Regress run against 151_1, 230, 235 and 100. **Look at the west strip, the crossbars and the water plane here**, and set `block` boxes or settings in `metadata/mapgen/245.json` if needed.
3. **Steps and features.** Thin lines, door and exit cuts in the edges, exit ornaments into the `generated` section of `metadata/ornaments/245.json`.
4. **Candidates, agent contract, stylecheck, full assemble.** PROMPT.md, schema, classes, stable ids and orphans, the `.art` copy-through and hide hook with the G10 test, line classes and wobble from the tokens. If Q12's default holds, add `walls.art` to the style sheet and tokens, and flag that change to Spalose, since the style sheet is Spalose's.
5. **Lower Jeuno attempt 1.** Run `all`, run the agent, `check`, write the report with findings, and hand it to the owner. Commit the SVG only after review.
6. **Stretch: R1/R2.** The MMB decode probe (6.9), then R1 if the probe is clean, then R2. Not needed for attempt 1.

### 12.1 Step 2 results and changes to sections 6.3 and 6.4

Built as specified, with these changes. Where they differ from 6.3 or 6.4, this list wins.

- **RID box rotation.** The client turns boxes about its down axis, so in our axes (x, n, h up) the angle is `-rot_y`. With the old sign, 245's west arc leaked past z6t2 into Upper Jeuno's ring. `check` uses the same sign.
- **Floor height** is the middle of a span's top cell, `bmin + (y - 0.5) * ch`. Recast rounds tops up, so floors read about 0.05 high.
- **Zone-line boxes** stop the flood at their border: links inside the box are allowed, links leaving it are not. When a map has no seed boxes at all (fields such as 100), the zone-line boxes seed the flood instead.
- **Boxes with no name** seed nothing. The client has two: one each in 105 and 116, 1 x 1 x 1 yalm at height 0, in the chunk `fs_1` with the zone's `f` boxes. Until 2026-12-23 they counted as seeds. 105's touches no floor; 116's kept the flood in a closed corner (1.8% of the floor spans, 88.5% from the zone lines).
- **Levels** count reached dry spans below in the same column with a gap of at least the agent height. Level regions under `min_piece`, and slivers (regions with no interior span, such as one-cell overhang strips), take the level of the neighbour they share most links with.
- **Triangles to pieces.** A triangle goes to every piece that holds at least 10% of its samples, and is kept when at least half its samples hit reached floor, so a large triangle spanning a stair joins both pieces.
- **Reach off** (three or more records, 151_1). Every floor triangle is kept, a triangle with no span joins the nearest piece, and all floor is drawn as one union, as the POC does, then split into pieces by majority. 151_1 matches the POC polygon: area within 0.001%, Hausdorff 0.001.
- **Wall-facing inner edges** also count a low flat-topped span (a fence top between `climb` and agent height) as the wall. They are drawn on the west or south face only, so a two-sided wall gives one line.
- **Outline sides** probe at -0.5, 0.5 and 1.5 cells, because walls rasterize into the boundary cell. `rise` wins over `water` and `drop`.
- **G6** compares interior floor at the street's height (same column, within `climb`) with reached street floor, not plain 2D overlap: shops under the walkway overlap the street in 2D but are a different floor.
- **G7** classes a level-1 piece or unreached cover as a crossing when edges lie under both ends of its minimum rotated rectangle (end thirds); covers under 4 m.u.² count as overhang.
- **G1** is also reported at the art's best shift. On 245 the art sits about (12, 2) px off the game transform over the whole map.

**245 (2026-12-14).** Levels: L0 4972.7 m.u.² in 48 pieces, L1 126.4 m.u.² in 18 pieces; P0, the street, is 4557.1 m.u.² from -6 to +6.2. Eight crossings (P5, P9, P10, P11, P12, P13, P17 and U7). Nine unreached components over 25 m.u.², the largest beyond the exits. Water W1 (3058 m.u.², h -6) and W0 (2046 m.u.², h -4) touch no reached floor and are not drawn. G3 and G4 pass at distance 0, G6 13/13, G5 2213.6 m.u.² for review. G1 misses: 0.25 within 4 px, 0.55 at the art's shift. Doors `_6td` and `_6te` have no main-bake floor near them and seed nothing. The findings for the west strip, the crossbars, the east walkway, the water plane and zmru/zmrr are in `metadata/mapgen/245.json`; no block box was needed.

**Regress (walkable fill edge vs art, within 4 px).** 151_1 0.9387 (POC 0.9388), 230 0.8145 (survey 0.7646), 235 0.8003 (survey 0.3259), 100 0.3362 (survey unfiltered 0.1223), 245 0.2644 (survey 0.3192). 100 takes 159 s, most of it in `walkable` over 13.8M spans.

### 12.2 Step 3 results and changes to sections 6.4, 6.6 and 6.7

Built as specified, with these changes. Where they differ from 6.4, 6.6 or 6.7, this list wins.

- **Stage order.** `features` runs after `reach` and before `walkable`, because the cuts need the boxes; `steps` runs after `heights`. The order is frame, collision, bake, reach, features, walkable, heights, steps, render, refs, assemble, check.
- **Zone-line roles.** A `z` box with a link into another zone is a `departure`; its destination is the zone that holds the linked box (the gatherers' `RidLinks`). A box with no link is an `arrival`. `zmr*` and `zms*` boxes link inside the zone and are Mog House entrances (`residential`). The exit direction is the box's thin axis, pointing away from the arrival box beside it, or from the reached floor near it when there is none.
- **Door seeds.** A door also seeds every sub-area bake whose floor lies in its box, not only the bakes whose `m` boxes it touches. 245's `_6td` and `_6te` are doors between the two rooms of shop 455 and now seed it; no door of 245 seeds nothing. The report lists doors that seed no bake at all.
- **Cuts** (6.4 step 6). A door cut is the door box grown 1 yalm each side of its plane; an exit cut is the departure box grown 1.5 yalm along its thin axis and 0.5 along its width. Only segments within 45° of the opening's width are cut (so an exit takes a corridor's end and not its side walls), only where reached floor lies at the box's floor height (a walkway door does not cut the street under it), and only parts of at least 0.25 map units. A cut keeps its `kind` (outline or inner), takes `line_class` `door` or `exit` and the id `door.<rid>` or `exit.<rid>`, and records the class it replaced. `assemble` draws doors as thin lines in `buildings.gen.doors` and leaves exits open. G1's edge rows leave the cuts out and measure them on their own.
- **Exits that are not cut.** With `reach: off` (151_1) and on fields seeded from their zone lines (100), the floor runs on through the zone line, so there is no end to cut: 151_1 cuts 0 of 1 exits and 100 cuts 3 of 8. The exit ornaments are written either way.
- **Steps.** The climbing side of a riser is the one whose treads fit with the smaller height error; a riser under twice the tread tolerance fits both ways round. Fields keep only step lines that belong to a flight (`loose_steps`, off in fields), because rocks and tree bases make short risers: on 100 that drops 701 of 734 lines. FFXI stairs have treads about 0.3 yalm apart, which a 0.5-unit stroke fills solid, so `assemble` draws a flight's treads at least 1 map unit apart and keeps the rest in the SVG, hidden.
- **Ornaments.** `features` writes the `generated` section of `metadata/ornaments/<map>.json` only for maps with a settings file or an existing ornament file (245); every map gets the bundle copy `ornaments.json`, so `regress` writes nothing into the repo for the other maps. The arrival map number of a multi-map destination (`sub`) is not resolved yet and is marked in a comment.

**245 (2026-12-14).** Exits: z6t0 to 110 (Rolanberry Fields, `label.exit.field`), z6t2 to 244 and z6t4 to 246 (`label.exit.city`), zmru the Residential Area; four passage stubs. The ornament file validates. All four exits are cut at the corridor end, and 17 of 19 doors are cut (the two inner doors of shop 455 face no street edge). 222 step lines, 14 flights: six of 22-24 treads (down to the sunken middle at -6 and up to the walkway and bridges at +6), one of 16 down to the shops at -4, two at the Upper Jeuno stairwell (16 and 12), and five short flights of 4 at shop entrances. The flights match the treads in R0. Levels, pieces, overlaps, unreached and water are as in step 2.

**Regress (walkable fill edge vs art, within 4 px; edge lines in brackets).** 151_1 0.9387 (0.8916), 230 0.8145 (0.8374), 235 0.8003 (0.7774), 100 0.3362 (0.3479), 245 0.2644 (0.2438). The fill numbers are step 2's; edge lines move by under 0.01 because the cuts leave the wall rows. Steps and flights: 151_1 61 and 1, 230 650 and 72, 235 472 and 29, 100 33 and 5, 245 222 and 14.

### 12.3 Step 4 results and changes to sections 6.10, 8 and 9

Built as specified, with these changes. Where they differ from 6.10, 8 or 9, this list wins.

- **Candidate ids.** Holes are `hole.<level>.<hash8>` over the hole ring (holes under 1 m.u.² are specks and left out). Interiors are one candidate per sub-area, `interior.<sub_area>`, over the union of its parts, so the id holds while the sub-area exists. Unreached components, level-1+ pieces, water features and flights keep their geometry ids. Short labels are `H`, `U`, `P`, `I`, `W`, `F` plus a number, in the order kind, area (largest first), id. Each candidate carries `area_u2`, `bbox`, `default_class` (piece `walkway`, interior `interior`, water `water`), `allowed` and, for pieces and unreached, `over_street` from the G7 overlap list. Edge segments follow with kind `edge` and their line class as `default_class`.
- **Style file.** `tools/mapgen/agent/style.schema.json` (JSON Schema 2020-12) and `classes.json` hold the contract; `PROMPT.md` is the agent's instructions. `stylecheck` also rejects a class on an edge id, a line class on a non-edge id and duplicate stencil ids, and it writes the moved orphans back into the style file. Labels go through `docs/ornaments/validate.py`; the label box uses an average glyph width of 0.5 em. Unclassed holes and unreached components are warnings and are not drawn.
- **Agent labels** are written with `confidence: medium` (8.2).
- **Hidden edges.** `assemble` cuts every level-0 edge where it runs under a drawn level-1+ piece or a candidate classed `bridge` (grown 0.05 units). The part under it goes to `walls.gen.hidden`, dashed, as `<edge id>.hidden`; the rest stays in `walls.gen.L0` as `<edge id>`, `<edge id>.1`... Pieces classed `drop`, `unknown` or `context` lose their outline and do not hide anything. The `hidden_edge` features of `walkable` remain for the structure image only.
- **Lines.** `wall_built`, `building`, steps, the grid and leaders are straight strokes. `wall` in fields, `cliff` and `water_edge` everywhere are wobbled: resampled every half unit and drawn as a filled outline (`rm-f-ink`) whose offset and width follow seeded noise from the tokens, seeded by `zone * 100 + map number` and the element id. `cliff` adds `cliff-edge` stencils every `hatching.cliff.repeat_px`, turned to the side away from the walkable area. Fields get the `edge_glow` inside the walkable outline.
- **Labels** are drawn from the ornament file, `generated` with `overrides` merged (RFC 7386), then `manual`. Text keys resolve to zone names from `metadata/zones` and the strings of the ornament format; arrows are a leader and a head. `docs/style/build.py` now writes `rm-mt-<label>` classes with the font sizes in map units, for text in the 512 viewBox. The grid uses the ornament format's defaults (cell 32, origin 16, 15 × 15).
- **Images.** The R0 level-0 render is linked into `shading.gen.render` (hidden) as `../render/R0_L0.png`, and in fields the hillshade is copied to `out/hillshade.png` and linked. Nothing is embedded (Q6).
- **Hand work.** Besides `.art` subtrees and unknown top-level layers, `assemble` copies `<defs>` children whose id does not start with `rm-` and the `sodipodi:namedview`. The hide hook only touches elements inside a `.gen` group. `out/assemble.json` records what was copied and the hidden ids that point at nothing; `check` lists them.
- **Check.** The gate adds `style` (G9: no stylecheck errors), enforced. G7 is computed per crossing against the style file. G10 is the unit test; the report lists what was carried over.
- **Q12.** `walls.art` is in `docs/style/tokens.json` and the style sheet, flagged for Spalose in `docs/style/README.md` with the new label classes.
- **Dependencies.** `stylecheck` needs jsonschema and `assemble` needs lxml; both go in `uv run --with`.

**245 (2026-12-14).** 72 candidates: 18 holes, 9 unreached, 18 level-1 pieces, 13 interiors, no water (the two water components touch no reached floor and are not in the geometry; the brief lists them) and 14 flights, plus 481 edge segments. Of the eight crossings, the seven level-1 pieces pass G7 and U7 (`unreached.0.995795fd`) waits for the agent's `bridge`. The unstyled SVG is 330 KB with the eight exit ornaments as labels; 186 level-0 edge parts are hidden under level-1 pieces. `check` passes.

**Regress.** All five pass, with the step 3 numbers unchanged (fill 151_1 0.9387, 230 0.8145, 235 0.8003, 100 0.3362, 245 0.2644). Candidates: 151_1 6, 230 224, 235 114, 100 242 (206 of them holes, rocks and trees in the field), 245 72. The wobbled field walls make 100's SVG 8.9 MB, against 0.06-0.9 MB for the others. In fields the hillshade is clipped to the walkable area, because outside the floor it is fill and shows streaks. On 100 the exit labels of the zone lines inside the map (to the San d'Oria gates) overlap; their placement is a rule of 6.6 and waits for the agent or an override.

### 12.4 Step 5: Lower Jeuno attempt 1

Run on 2026-12-14; the report with every G criterion, the agent's decisions and the ranked problems was `docs/mapgen/reports/245-attempt-1.md` (out of git since SPEC.md section 24; it is in the history). `check` passes; G1 misses (0.24 within 4 px, 0.55 at the art's shift), G7 is open on U8 (a closed box the agent rightly did not call a bridge), and G12 waits for the owner. The agent's style file is `metadata/mapgen/245.style.json`. `img/svg/245.svg` is not committed until the owner has reviewed.

## 13. Questions for the owner (decided)

All decided. Q3 and Q4 by the owner's ruling; the owner accepted every other default as written (2026-12-14).

| # | Question | Decision |
|---|---|---|
| Q1 | Where do committed SVGs live? | `img/svg/<map>.svg`, next to `img/maps/`. The bundle stays in `build/`. |
| Q2 | How is a generated element that Spalose redrew hidden? (style README question 11) | Not decided here. The hook in 9.4 supports both options. Until then: a `hidden` id list in `metadata/mapgen/<map>.json`. |
| Q3 | May GordianXI-ported decoders be used? | **Resolved** (owner, 2026-12-14): yes, at build time only, in `tools/`, with origin header and MIT notice, never in the addon. Writing our own decoders is not required for attempt 1. |
| Q4 | Recast: fetch or vendor? | **Resolved** (owner, 2026-12-14): fetched at build time into `build/third_party/`, never vendored or shipped. |
| Q5 | How are shop interiors drawn on a city map? | As the art does: faint room outlines in `walls.gen.interiors`, no floor fill. Interiors stay in the geometry for checks and a later per-interior map. |
| Q6 | The top-down render is Square Enix art. May it be committed or embedded? | No. It stays in `build/`. The SVG's hidden reference layer links to it by relative path. |
| Q7 | How is the agent run? | By hand for attempt 1: a Claude Code session given `PROMPT.md` and the map key. Automate with `claude -p` later if the contract holds. |
| Q8 | May the agent draw context outside the zone (Upper Jeuno's rings) faintly, as the art does? | Yes, by classing unreached candidates `context`. No free shapes. |
| Q9 | Should `CLOSE_PX` and `SIMPLIFY_PX` follow yalms instead of map units? | Keep map units for attempt 1. Decide after the regression set has been looked at (step 2). |
| Q10 | Zones with three or more maps: flood fill off by default, as the survey found? | Yes, `reach: off` for those; levels, pieces and edges still computed. Recheck once Recast is in. |
| Q11 | Is city water beside the street drawn? Lower Jeuno's 8,000 yalm² plane west of the street is not in the art. | Follow the art per map: the agent classes it `drop` where the art shows parchment. Water inside the walkable area (fountains, the Bastok river) is drawn. |
| Q12 | Does `walls` get an `.art` sublayer? The style sheet makes it generated-only, but Spalose may want to redraw walls. | Yes: add `walls.art` (the style sheet and tokens change in build step 4). Redrawn walls then use the hide hook for the generated original. |
| Q13 | How are build-time GordianXI-derived decoders recorded in `tiers`? | A tool tag `tool:gordianxi-mit` next to `own` (section 3, Provenance), since the data still comes from our own DATs. The same for `tool:recast`. |

## Review responses

Round 1. Every finding was applied. Where the spec differs from the suggested fix:

- **B1, pieces.** Pieces alone do not fix the case that matters most. The east walkway and the street are probably joined by stairs, so they would be one piece, and a per-piece union would still lose the wall between them. The spec keeps pieces (for cleanup, and as units the agent classes) and adds **inner edges**: borders between reached neighbouring columns that are not linked and differ by more than `climb`. That draws the wall wherever it is, inside a piece or between pieces.
- **B1, ledges.** The review suggests a thin ledge line for risers between `climb` and agent height. The spec draws every edge taller than `climb` thick, because the owner's rule is thick lines for unwalkable edges, and a player cannot walk up a 1.5-yalm ledge. If the art draws low ledges thin, the agent can change those segments' class.
- **M4.** Applied, plus one thing the review did not cover: the main bake must also leave out the zone DAT's own floor where a sub-area replaces it, or the shop shells reappear in the street. The spec gives the rule and a fallback if the `m` boxes only cover entrances.
- **Minor 6.** Applied by changing the claim from byte-equal to C14N-equal. Splicing source text would keep the bytes, but it needs a hand-written XML splicer, which is not worth it.

Round 2. Every finding was applied as suggested:

- **M1.** The `m`-box rule is gone. The footprint-within-`climb` rule is the only rule, it applies to floor only, and walls are always kept. The door-front test on 245 and the shell-and-street synthetic test are added.
- **Minors 1-8.** `heights` and `refs` move earlier in the build order. Coinciding lines keep the inner edge and drop the outline, with snapping. Inner edges take the lower floor's view, and town lines are all `wall_built` except water. Borders facing a wall higher than `climb` count as inner edges, with a fence test. G7 counts only crossings. The client-map gate waits on a measurement in step 1. `wade` is on in fields, and West Ronfaure joins the regression set. Level regions are defined over spans.
- **Q12.** The style sheet change is flagged to Spalose in build step 4.

Round 3. Applied as suggested:

- **M1.** The wall-facing inner edge now needs reached floor within `climb` on the far side of the wall, within 2 cells. Only those wall cells leave the fill. Outer walls stay on the triangle union, so the 151_1 promise holds. `bake.cpp` now also writes the obstacle spans from before compaction. The corridor test is added. The test list in 6.4 is also reordered so that "the same with a stair" follows the case it refers to again; round 2's insertion had separated them.

Round 4 (approved) minors, applied: the obstacle spans are written unclipped; with `reach: off` every floor span of the map_id counts as reached; door and exit cuts apply to inner edges too, so a closed gate that the wall-between-floors rule turns into an inner edge is drawn as a door.
