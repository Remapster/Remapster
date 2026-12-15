# Map generation pipeline: spec

Status: draft for review, 2026-12-14. Nothing here is built yet.

This spec covers the tooling that turns one Remapster map (a zone and one of its floors) into a layered SVG. The SVG shows the true walkable area and is inked to look like Spalose's parchment maps. Scripts make the exact geometry. An agent does the styling inside fixed limits. An automatic check and a human review decide whether the result is good.

The first target is **Lower Jeuno (zone 245, map_id 0)**. It was picked because it is the hardest case we know. Its street, bridges, roofs and shop interiors all share map_id 0 and overlap in 2D. In the POC survey it scored "poor": 34% of the outline within 4 px of the art's walls. This spec takes those problems on in attempt 1 and does not defer them.

Related documents:

- POC and survey (read-only, sibling workspace): `remapster-svg-poc/poc/svg/151_1/REPORT.md` and `poc/svg/survey/SUMMARY.md`.
- Style: [`../style/style-sheet.md`](../style/style-sheet.md), [`../style/tokens.json`](../style/tokens.json), [`../../assets/stencils/`](../../assets/stencils/).
- Labels and ornaments: [`../ornaments/format.md`](../ornaments/format.md), [`../ornaments/ornament-rules.yaml`](../ornaments/ornament-rules.yaml).
- Markers: [`../../tools/gatherers/README.md`](../../tools/gatherers/README.md), `metadata/generated/markers/`.

## 1. Goals and non-goals

### Goals

1. One SVG per map that shows where a player can walk, at the game's own map transform, so the runtime's markers and position dot land on it with no calibration.
2. The SVG follows the style sheet's look and layer contract, and regenerating it never touches what Spalose drew by hand.
3. Every input comes from the owner's client install and our own code. Live captures are allowed. LandSandBoat, xiNavmeshes and xi-tinkerer code or data never reach shipped output.
4. An automatic check that fails loudly, plus a short report a human can review in a few minutes.
5. Lower Jeuno attempt 1 meets the bar in section 1.3, or its report says exactly which criteria it misses and why.

### Non-goals

- Rasterizing for DAT mods (512 px DXT3). That comes later. The SVG keeps 512 map units as its viewBox so a later rasterizer needs no transform.
- Ships and other maps without a usable map record. The survey showed ships need a fitted transform. Ships are out of scope here.
- Runtime changes to the addon. Remapster does not read these SVGs yet.
- Route finding or a runtime navmesh. We only use Recast to decide what is reachable.
- Doing every zone. The tools must not be Lower Jeuno specific, but only 245 and the regression set (section 11) must work in this phase.

### What counts as good enough for Lower Jeuno attempt 1

The baseline is the survey's filtered run of 245_0: 33.5% of the outline within 4 px of the art's walls, p90 13.0 px, 11.9% beyond 24 px, IoU 0.37, best shift (10, 3) px. All px values are at 2048.

| # | Criterion | Pass | How it is measured |
|---|---|---|---|
| G1 | Street outline on the art's walls | within 4 px ≥ 0.60, p90 ≤ 8 px, beyond 24 px ≤ 0.05 | `check` edge metric over the outline of the walkable levels. Interiors are left out because the art draws them faintly. |
| G2 | Alignment | best edge shift within ±4 px on both axes | `check` shift search |
| G3 | Exits reached | each RID zone-line box toward 110, 244 and 246 touches the walkable area | `check` containment |
| G4 | Known walkable points inside | hand-placed `homepoint_1`, `homepoint_2` and `protowaypoint` from `metadata/zones/245.json` lie inside walkable or interiors, with 2 map units (8 px) of slack | `check` containment |
| G5 | No roofs in the walkable fill | walkable area outside the art's floor, minus interiors, ≤ 15% of the walkable area (the survey's run had 46%, interiors included) | `check` diff, then confirmed by eye in review |
| G6 | Interiors separate | all 13 sub-areas (454-466) appear in the interiors group and none in the street fill | `check` counts |
| G7 | Bridges as an upper level | Market Bridge and any other walkable surface over the street are on level 1. The street edge under them is in the hidden-edge group. | `check` lists levels with their areas. The reviewer confirms. |
| G8 | Top-down render usable | render tier R1 or better for level 0, with the street visible under Market Bridge | reviewer looks at `render/R*_L0.png` |
| G9 | Styling stays inside its limits | `stylecheck` passes with zero errors, and the walkable hash in the style file matches the geometry | `stylecheck` |
| G10 | Hand work survives | a test `.art` element survives regeneration byte for byte | unit test plus a run on 245 |
| G11 | Open findings explained | the report says what the art's long double-line band east of the street is (unreached floor, a walkway the flood dropped, or art context) and what the RID box `zmru`/`zmrr` (param 215) is | report section "Findings" |
| G12 | Human review | owner (and Spalose if available) fills the review checklist in the report | report |

Runtime target: everything except the agent step runs in under 5 minutes on one core for 245.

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
   frame ─► collision ─► bake (Recast) ─► walkable ─┬─► heights ─► steps
                                                    ├─► features (doors, exits, lifts)
                                                    ├─► render (MMB, cut per level)
                                                    └─► refs (game map, art)
                                                              │
                                                              ▼
                                                         candidates ─► AGENT ─► stylecheck
                                                                                     │
                                         assemble (SVG, keeps .art layers) ◄─────────┘
                                                    │
                                                    ▼
                                         check ─► report.md ─► human review
```

Everything left of the agent is deterministic and reruns in minutes. The agent's output is a small JSON file that is committed, so a rerun of the scripts does not rerun the agent. Section 8 covers this.

## 3. Conventions

### Map key

A map is named by the stem of its Remapster image: `245` for Lower Jeuno, `151_1` for Castle Oztroja map 1. This matches the ornament files ([format.md](../ornaments/format.md#where-the-files-live)). The frame file records the client `map_id` and the Remapster map number. The POC's `245_0` (zone and map_id) is not used as a key.

### Units and axes

- **Map units**: the 512 space of the client map records and of the SVG `viewBox="0 0 512 512"`. x grows east, y grows south.
- **px**: pixels at 2048, as in the style sheet. 1 map unit = 4 px.
- **World**: yalms, with named fields `x` (east), `n` (north) and `h` (height, **up is positive**). The client stores height negative-up and calls north `z`. The decoder converts once, at the boundary. Files that follow another convention convert at their own boundary: ornament anchors use Windower axes (`z` is the raw negative-up height), and the POC uses raw client axes.
- **Transform** (from the client map record, `s = scale / 5`):

  ```
  u = s·x − off_x        v = −s·n − off_y        (map units)
  ```

  For 245: scale 4, off_x −288, off_y −208, so `u = 0.8·x + 288`, `v = −0.8·n + 208`. At 2048, 1 yalm is 3.2 px.
- **Raster grids** cover the full 512 frame. A grid of size N has pixel (i, j) centred at map units ((i + 0.5)·512/N, (j + 0.5)·512/N). The default N is 2048, so one pixel is one px.

### Tiers and provenance

Every output file records where its data came from, following the owner's tiers (gatherers README): `own` (our code on client data, live captures), `fallback_1` (running or porting LSB/GordianXI tools) and `fallback_2` (their data at build time, never published). This pipeline is designed to need only `own`. The question of how ported GordianXI decoders count is open question Q3.

## 4. On-disk layout

### Committed

| Path | Written by | What |
|---|---|---|
| `metadata/mapgen/<map>.json` | people | Per-map settings: parameter overrides, extra seeds, cut-plane offsets, the hide hook (section 9.4) and notes. Optional. A map with no file uses the defaults. |
| `metadata/mapgen/<map>.style.json` | agent, then people | The styling decisions (section 8). |
| `metadata/ornaments/<map>.json` | `assemble` (`generated`), people (`manual`, `overrides`) | Labels and ornaments, in the existing format |
| `img/svg/<map>.svg` | `assemble` (`.gen`), Spalose (`.art`) | The map (Q1) |
| `tools/mapgen/` | | The code and its tests |

### Bundle (not committed, under the gitignored `build/`)

One folder per map, `build/mapgen/<map>/`. Every stage reads and writes only here, plus the committed files above.

```
build/mapgen/245/
  frame.json                 section 5
  collision.npz              decoded triangles (cache)
  nav/spans.npz              Recast compact heightfield, flattened
  nav/reach.npz              per-span reached flag, level, source
  geometry/walkable.geojson  levels, interiors, water, hidden edges, unreached components
  geometry/outline.geojson   outline segments with default line classes
  geometry/steps.geojson     steps, ledges, stair flights
  geometry/features.geojson  doors, zone lines, lifts, sub-area boxes
  heights/L0.npy, L1.npy     float32 height in yalms, NaN where no floor, grid 2048
  heights/L0.png             preview, coloured by height
  heights/hillshade.png      8-bit, grid 2048
  render/cut_L0.npy          cut surface used for the level-0 render
  render/R0_L0.png           collision render (always made)
  render/R1_L0.png, R2_L0.png, R2_full.png   MMB renders, when available
  ref/game.png               the client's 512 map, decoded and upscaled to 2048
  ref/art.png                copy of img/maps/<map>.png (2048)
  agent/candidates.geojson   shapes the agent classifies
  agent/candidates.png       candidates outlined and numbered over render and art
  agent/brief.md             generated facts for this map (counts, levels, warnings)
  out/<map>.svg              assembled SVG before it is copied to img/svg
  out/<map>.png              rsvg-convert render at 2048
  check/check.json, check/report.md, check/overlay.png, check/diff.png
  log.txt                    one line per stage: counts, timings, warnings
```

Geometry files are GeoJSON FeatureCollections in map units (a plain container; no geographic CRS). Coordinates have 3 decimals. Every feature has a stable `id` (section 9.3) and a `kind`. Shapely reads them with `shape()`, and QGIS opens them for debugging.

Renders and decoded textures are Square Enix data. They stay in `build/` and are never committed or embedded in a committed SVG (Q6).

## 5. The frame file

`frame.json` holds everything needed to place data on the map. Every stage reads it. Only the `frame` stage writes it, except `levels`, which `walkable` fills in.

```jsonc
{
  "format": "remapster-mapframe/1",
  "map": "245",
  "zone": 245, "map_id": 0, "remapster_map": 1,
  "record": { "scale": 4, "off_x": -288, "off_y": -208, "file_id": 5494, "texture": "m_245_00" },
  "s": 0.8,                                   // map units per yalm
  "grid": 2048,                               // raster size of heights, renders, masks
  "bounds": {                                 // world box that is baked and rendered: the 512 frame plus a margin
    "x": [-376.0, 296.0], "n": [-396.0, 276.0], "margin_yalm": 16   // frame alone: x -360..280, n -380..260
  },
  "client": { "tables_date": "2026-11-27", "zone_dat": "<path of file 345>", "sub_area_dats": ["<paths of the 13 interior DATs>"] },
  "params": { /* the effective parameters: defaults from tools/mapgen/params.py with metadata/mapgen/<map>.json merged in */ },
  "levels": [                                 // filled by walkable
    { "level": 0, "h": [-6.1, 2.4], "area_u2": 0.0 },
    { "level": 1, "h": [3.9, 8.2], "area_u2": 0.0 }
  ],
  "tiers": ["own"]
}
```

The bounds are the 512 frame converted back to world, plus `margin_yalm`. Triangles and models outside them are dropped before baking and rendering. That is how distant scenery outside the zone goes away: Lower Jeuno's DAT holds scenery of the neighbouring districts.

## 6. Scripts

All code lives in `tools/mapgen/`. It runs as `python3 -m tools.mapgen <stage> <map>`, and `all` runs every stage except the agent. Python 3 with numpy, shapely 2, scipy, Pillow and jsonschema, run through `uv run --with ...` as the POC was. The render needs moderngl. The Recast bake is a small C++ program built with g++.

DAT access reuses `tools/gatherers/dat.py` (`Client`: VTABLE/FTABLE, RID boxes, map records). `RidBox` gains the `param` field (the sub-area id of `m` records). Nothing else in the gatherers changes.

Each stage logs its counts and timings to `log.txt` and to stderr with `-v`.

### What is ported from the POC and what is rewritten

| POC file | Fate |
|---|---|
| `mzb.py` | **Ported** to `collision.py`: `key_table1`, `zonedef_payload`, `decrypt`, `decode_triangles`, `map_floor_of`, `interior_file_id`, the sub-area loading. Its `file_path`, `sections` and `interactions` are dropped in favour of `tools/gatherers/dat.py`. Output axes change to x, n, h. |
| `gen_svg.py` | **Partly ported** to `walkable.py`: `floor_mask`, `project`, `_samples`, `in_frame`, the union, closing, simplify and island filter of `walkable_polygon`. **Rewritten**: `reachable()` is replaced by the Recast bake and flood (6.3). `write_svg` is replaced by `assemble` (section 9). |
| `compare.py` | **Ported** to `check.py` almost unchanged: art masks (`line`, `field`, `dark`), IoU, both shift searches, edge distance, overlay and diff. **Added**: containment checks, interiors left out of the edge metric, the client map as a second reference, the report. |
| `heights.py` | **Rewritten** as `heights.py`. The POC's file is a debug view. The new one writes a height raster per level. |
| `survey.py`, `assemble.py`, `ship_fit.py` | Not ported. The regression set (section 11) replaces the survey driver. |
| remy's `ffxi_maps.py png` | **Ported** to `refs.py` (PAL8 and DXT3 map decode, bottom-up rows). |

### 6.1 `frame`

- **In**: client map records, `metadata/zones/<zone>.json` (to map the Remapster map number to a map_id), `metadata/mapgen/<map>.json`.
- **Out**: `frame.json`.
- **How**: look up the record by (zone, map_id) and take the file id and texture from the record, never from the zone id (some zones borrow maps). Compute the bounds. Merge the parameters.
- **Hard cases**: a zone file whose map order differs from map_id order (Oztroja map_id 15 is Remapster map 7), and zones with no record (ships). Those fail with a clear message.
- **Tests**: 245 and 151_1 records match `map-records.tsv`. A map key with no record fails.

### 6.2 `collision`

- **In**: zone model DAT (`100 + zone`), the sub-area DATs named by RID `m` records, `FFXiMain.dll` key table.
- **Out**: `collision.npz` with per-triangle arrays: `a`, `b`, `c` (world, x/n/h), `normal`, `wall` (bit), `terrain` (4 bits), `map_id`, `roofed`, `source` (0 for the zone DAT, else the sub-area id). The RID boxes are written to `features` later, not here.
- **How**: the POC decoder, unchanged in logic.
- **Lower Jeuno facts**, from a probe with the POC decoder on 2026-12-14: 119,963 triangles from 7,193 placements. All have map_id 0. 83,181 are flagged `roofed`. Terrain codes are 0, 5, 7, 9 (1,280 water triangles), 1, 6 and 8. Sub-areas 454-466 load (13). RID: 19 `_` doors, 17 `m`, 8 `z`, 2 `e`. Upward non-wall triangles: 11,050 in the zone DAT and 12,443 in the interiors.
- **Tests**: 151_1 triangle count and map_id histogram match the POC (504,257 triangles, mapIds 0-6 and 15). The 245 numbers above match. A synthetic payload round-trips through `decode_triangles`.

### 6.3 `bake`: Recast reachability and levels

This replaces the POC flood fill, which is where Lower Jeuno failed: it kept some bridge and roof pieces and dropped parts of the street.

**Why Recast, and which part.** Recast (Zlib licence) voxelizes a triangle soup into a heightfield with proper walkable-height and climb rules. We use it up to the compact heightfield: rasterize the triangles with an area id each, filter low-hanging obstacles, filter spans with too little headroom, then build the compact heightfield with its neighbour links. We do not build regions, contours or a polymesh. The flood and level logic runs in Python over the spans. That is simpler to test and debug than a polymesh graph, and it keeps the exact collision edges for the outline (6.4).

**`tools/mapgen/recast/bake.cpp`** (about 150 lines):

- **In**: a binary file from Python: header (magic `RMTS`, version, counts, bounds, parameters), `float32` vertices (x, h, n, so +y is up as Recast expects), `int32` triangle indices, `uint8` area ids.
- **Out**: a binary file of compact spans. For each span: cell i, cell j, floor height `y`, headroom `h`, area id, and the indices of its 4 neighbours (−1 for none).
- **Build**: compiled by `python3 -m tools.mapgen build-recast` with g++ against a pinned Recast release, which it fetches into `build/third_party/recastnavigation/` (Q4). No cmake.

**Area ids** (Python assigns them per triangle before the bake):

| id | meaning |
|---|---|
| 0 | not walkable: wall bit set, or steeper than 50° (POC rule), or facing down. These still block as obstacles. |
| 1 | floor, zone DAT |
| 2 | floor, sub-area (interior) |
| 3 | water (terrain 9) |

Only triangles inside the frame bounds and of this map's map_id go in. Ceilings and walls of other map_ids go in as area 0, because they still block headroom.

**Parameters** (defaults, all in `params.py`, overridable per map):

| param | default | note |
|---|---|---|
| cell size | 0.25 yalm | 0.8 px at scale 4, 3.2 px at scale 1 |
| cell height | 0.1 yalm | |
| walkable slope | 50° | same as the POC floor rule |
| agent height | 2.0 yalm | LSB's current builds use the same |
| climb | 1.0 yalm | |
| agent radius | 0 | We want the true edge, not an eroded one. |
| ledge filter | off | With radius 0 it would eat one cell at every drop. |

**Flood (`reach.py`)**:

1. **Seeds**, all 3D, from section 6.6's features: every RID `_` door, `m` sub-area, `@` lift and `e` event box. Also live captures for this zone and map (home points, survival guides) and the extra seeds in `metadata/mapgen/<map>.json`. A seed takes the span inside its box (or within 1 yalm of a point) whose floor is nearest the box's height. Hand-placed markers are 2D, so they are not seeds. They are used in the check (G4).
2. **Zone-line boxes** (`z`): spans inside are reached but do not spread further. That keeps the exit itself and stops the fill running into terrain past the line. The POC treated these boxes as walls, which cut exit corridors short.
3. **Edges**: the compact heightfield's neighbour links (they already respect climb and headroom). Plus:
   - **one-way drops**: a directed edge from a reached span to a span in a neighbouring cell whose floor is between `climb` and `max_drop` (default 4 yalm) lower and that has headroom. Morimar's channels needed this.
   - **door portals**: inside each `_` box grown by 1 yalm, all spans within `climb` of the box floor are joined. Gates whose collision is closed stay passable this way.
   - Water spans (area 3) are passable.
4. **BFS** over that directed graph (`scipy.sparse.csgraph.breadth_first_order` from each seed).
5. **Levels**: for each reached span, count the reached non-water spans in the same column that lie below it with at least `agent height` of gap. That count is the span's level. Level 0 is the street, level 1 is a bridge over the street, and so on. A bridge's ramps that lie over nothing stay on level 0, so the drawn bridge is exactly the part that crosses over something. That is what the art draws.
6. **Unreached components**: connected components of unreached floor spans (area 1 or 2) larger than `min_unreached` (default 25 m.u.²). They are recorded, not drawn. The agent sees them as candidates (roofs as building footprints, Upper Jeuno's ring as context), and the report lists them so a missing street shows up.

- **Out**: `nav/spans.npz`, `nav/reach.npz` (reached, level, seed id that reached it, drop count on the path).
- **Hard cases**:
  - **Lower Jeuno overlap.** Height bands cannot separate the levels here. In the probe, the zone DAT's floor triangles inside the frame spread from −12 to +16 yalm with no empty 2-yalm bin in between, because the street slopes along its length through the heights the bridges use elsewhere. Column stacking (step 5) does not depend on absolute height, only on what lies below in the same column.
  - **Stacked interiors.** Some shops sit on top of each other: `m6t5` at height +8.4 and `m6t8` at −3.6 overlap in 2D near (−40, −80). Interior spans get levels in their own stack, separately from the street.
  - **Roofs reached by mistake.** If a roof touches a reachable walkway within climb, it floods. The report lists each level-1+ component with its area and height so this is visible. The fix is a per-map `block` box in `metadata/mapgen/<map>.json`, not a code change.
  - **Multi-floor dungeons.** The map_id filter happens before the bake, so dungeon floors keep the POC's clean separation. The survey found the flood fill cut real tunnels in Crawlers' Nest. For zones with three or more map records the default is `reach: off`, as in the survey, and the bake then only computes levels. Revisit once Recast's climb rule is checked there.
- **Tests**: synthetic soups, each a few dozen triangles: a bridge over a street (two levels, ramp stays level 0), a roof with no access (unreached), a door gap (reached only via the door seed), a 2-yalm drop (reached one way only), a zone-line box (reached, not crossed), a stacked pair of interiors. Plus 245: every `m` box is reached, and every `z` box is reached.

### 6.4 `walkable`

- **In**: `collision.npz`, `nav/*`, `frame.json`.
- **Out**: `geometry/walkable.geojson`, `geometry/outline.geojson`, `levels` in `frame.json`.
- **How**:
  1. Each floor triangle (area 1 or 2) samples a few points (POC `_samples`) and looks up the span under each sample at the triangle's height, within ±`climb`. The triangle is kept if at least half its samples hit reached spans. It takes the majority level of those spans.
  2. Per level and per source (street vs interiors): POC union, weld, closing (`CLOSE_PX`), simplify (`SIMPLIFY_PX`), drop islands and holes under `MIN_AREA`. Then intersect with the reached spans' own footprint grown by one cell, so a large triangle cannot carry floor past where Recast stopped.
  3. Water: reached water spans' triangles, unioned the same way, become `water` features. Water touching the walkable area within 1 yalm is kept even if not reached (ponds beside a path). Other water is an unreached component.
  4. **Hidden edges**: the parts of the level-0 outline that lie under a level-1+ polygon. They are drawn dashed (old-map convention for things passing under a bridge).
  5. **Outline segments**: every ring of every level is cut into segments wherever what lies beyond it changes. For each vertex, look 1 yalm outward across the edge in the collision. If wall triangles rise above the floor there, it is `rise`. If a reached or unreached floor lies more than `climb` below, it is `drop`. Water is `water`, and nothing at all is `void`. The default line class follows the style sheet: `rise` → `wall_built` in towns or `wall` elsewhere, `drop` → `wall` (cliff ticks optional), `water` → `water_edge`, `void` → `wall`. The zone type (town, field, dungeon) comes from `params.theme_kind`. The default is set per zone in `params.py` from a short table and can be overridden.
  6. Doors and zone lines cut the outline: a segment that crosses a `_` box becomes `door`, and one that crosses a `z` box becomes `exit` (drawn open, with a passage stub).
- **Feature kinds** in `walkable.geojson`: `walkable` (with `level`), `interior` (with `sub_area`, `level`), `water`, `hidden_edge`, `unreached` (with height range, area, `source`).
- **Tuning**: `CLOSE_PX` and `SIMPLIFY_PX` are in map units, as in the POC. The survey showed they mean different things at different scales. Attempt 1 uses the POC values for 245 and logs them. Making them follow yalms is a later decision, made after the regression set has been looked at.
- **Tests**: on the synthetic soups, polygon areas and level counts. 151_1 with `reach: off` reproduces the POC polygon (same area within 0.1%, Hausdorff under 0.2 units). A 245 smoke test: level-0 area and the interior count of 13.

### 6.5 `heights` and hillshade

- **In**: kept floor triangles per level, `frame.json`.
- **Out**: `heights/L<k>.npy` (float32 yalms, NaN off the floor), preview PNGs, `heights/hillshade.png`.
- **How**: z-buffer rasterization of the kept triangles into the 2048 grid, highest surface per pixel within the level. Hillshade from level 0 per the style sheet: azimuth 315°, altitude 45°, at grid resolution, the slope taken in yalms. Outside the walkable area the height is filled from the nearest floor (for the render's cut surface, not for display).
- **Lower Jeuno**: a town, so the style sheet gives it no hillshade. The file is still written, and the token opacity decides.
- **Tests**: a tilted plane gives the expected gradient. A two-level soup gives two rasters that differ where they overlap.

### 6.6 `features`

- **In**: RID boxes, `metadata/generated/markers/<zone>.json`, `metadata/zones/<zone>.json`, live captures.
- **Out**: `geometry/features.geojson`. Ornament entries (exits, door labels) are produced in `assemble` from these features, not here.
- **How**: each RID box becomes a feature with its projected oriented rectangle, world centre and kind: `door` (`_`), `zone_line` (`z`, with its destination from the gatherers' pairing), `sub_area` (`m`, with `param`), `lift` (`@`), `event` (`e`). Hand-placed and generated markers are copied as point features of kind `marker` for the check. **Hand-placed positions win over generated ones** (owner's rule), so where both exist only the hand-placed one is kept, with the generated one's id noted.
- **Ladders**: the client data has no ladder record we know of. There is no generated source. The agent may place a ladder stencil from the render. Lower Jeuno has none.
- **Unexplained records**: anything that does not fit a known pattern goes into the brief and the report. For 245 that is `zmru`/`zmrr`, a `z`-style pair with param 215 at (43.9, 88.6), inside the frame at about (323, 137) map units.
- **Tests**: RID parsing is already tested in the gatherers. Here: projection of a rotated box, and the hand-placed-wins merge.

### 6.7 `steps`

Steps and ledges inside the walkable area are the thin lines.

- **In**: `collision.npz`, `heights/L*.npy`, `walkable.geojson`.
- **Out**: `geometry/steps.geojson` with kinds `step`, `ledge`, `flight`.
- **How**: a **riser** is an area-0 triangle (wall bit or steep) whose vertical extent is between 0.1 yalm and `max_drop`, with walkable floor of the same level within 0.5 yalm of both its top and its bottom (checked in the height raster on either side). Its projected top edge is a step line if the height difference is up to `climb`, else a ledge line. Segments are merged with `shapely.ops.linemerge` and clipped to the walkable area, minus 1 px from the outline so they never double the thick wall. Three or more parallel step lines (angle within 10°) spaced under 1.5 yalm form a `flight` with its bounding rectangle and climbing direction, which the agent may draw as the `stairs` stencil.
- **Hard cases**: decoration that is wall-flagged and short (kerbs, planters) gives short ledge lines. Lines shorter than `min_step_len` (default 1 yalm) are dropped. Ramps make no risers and so no lines, which is what the art does.
- **Tests**: a synthetic staircase gives one flight with the right count and direction. A ramp gives nothing. A kerb shorter than the minimum gives nothing.

### 6.8 `refs`

- **In**: the client map image DAT (from the record), `img/maps/<map>.png`.
- **Out**: `ref/game.png` (decoded, rows flipped, upscaled to 2048 with nearest neighbour) and `ref/art.png`.
- **How**: port of `ffxi_maps.py png` (PAL8 and DXT3).
- **Tests**: decode 245's map (file 5494), check 512×512 and that it is not blank.

### 6.9 `render`: top-down render of the zone models

The render serves three readers: the agent (what is a building, a roof, a bridge, a fountain), Spalose (a hidden tracing layer), and the reviewer. It never feeds geometry. No game client and no GordianXI at run time.

**Tiers.** Attempt 1 needs R0 and aims for R2. If R2 is too much work, R1 is the floor for G8.

| tier | source | what it shows |
|---|---|---|
| R0 | collision only (`collision.npz`) | triangles shaded by height, normal and terrain code, cut per level. Always made. This is a cleaned-up POC `heights.py`. |
| R1 | MMB meshes, vertex colours | the zone's look with its baked lighting, no textures |
| R2 | MMB meshes, vertex colours × textures, alpha test | close to what a player sees from above |

**Format facts we need.** These come from GordianXI's `ZoneMeshDecoder.cs` and `ZoneDefDecoder` (owner's code, MIT, itself written clean-room from community notes). The field offsets are confirmed while writing `mmb.py` and recorded in `docs/mapgen/formats.md`, so that file, not GordianXI, becomes our reference (Q3).

- The zone DAT for 245 has 226 sections `0x2E` (meshes) and 98 sections `0x20` (textures), next to its one `0x1C`.
- **0x2E mesh**: encrypted in two passes with the two 256-byte key tables. Pass 1 is a keyed XOR for header mode ≥ 5, with 64-bit counters (a 32-bit counter corrupts every byte after 32 KB). Pass 2 swaps 8-byte blocks between the two halves of the body under a condition. A mesh has a 16-byte name and a submesh count. A count of 0 means a collision-only model, which is skipped.
- **Submesh**: a 16-byte texture name (ASCII or blank), vertex data and triangle strips. Vertex stride is 36 bytes (position 12, normal 12, BGRA colour 4, UV 8) or 48 bytes when a wind offset is blended in (position, wind delta 12, normal, colour, UV). The wind delta is ignored. Strips are converted to triangle lists, and the index data is 4-byte aligned. GordianXI clamps single corrupt vertices to the submesh median, and we do the same.
- **Placement**: the `0x1C` ZoneDef holds an object list: mesh name, translation, rotation, scale and flags. It is decrypted by the same XOR pass `collision.py` already runs (the POC skips the names). Negative scale mirrors, so face culling stays off.
- **0x20 texture**: a flag byte, a 16-byte name and a BITMAPINFOHEADER. Flag `0xA1` is DXT (DXT1 or DXT3), and `0x91`/`0xB1` are palette or plain bitmaps. Pillow decodes DXT1 and DXT3 with its `bcn` decoder, so we write no DXT code. A texture not found in the zone DAT is logged and the submesh falls back to its vertex colours.
- Not needed: environment (`0x2F`), effects, lights, animation.

**Projection.** Orthographic, looking straight down. Screen position = the frame transform at grid size (2048). Depth = world height, higher wins. Face culling off.

**Cut surface per level.** A flat cut plane cannot work for 245, because the street slopes through the heights the bridges use (6.3). Instead, each level gets a cut *surface*: the level's height raster (6.5), filled outside the floor from the nearest floor, smoothed with a 2 yalm box filter, plus `cut_above` (default 3.0 yalm, above head height). The fragment shader discards every fragment whose height is above the cut surface at its pixel. That removes roofs, ceilings and the bridges over the street for level 0, and keeps the street walls. The level-1 render uses level 1's surface. `R2_full.png` has no cut: it is the town from above with its roofs, which shows building footprints.

**Resolution.** The 2048 grid by default. `--grid 4096` for zones at scale 1, where one yalm is 0.8 px.

**Skipped models.** Models whose placed bounding box lies outside the frame bounds, and models larger than the bounds (sky domes).

**Implementation.** `render.py` with moderngl and a standalone EGL context (headless). One vertex buffer per texture and a 30-line shader pair. R0 uses the same renderer with collision triangles and a height palette.

**Fallback plan.** If moderngl on EGL is not available, R0 and R1 fall back to a numpy z-buffer rasterizer (per triangle, vectorized over pixels). It is slow, roughly minutes for 245, but has no GPU dependency. R2 needs the GPU path.

**Hard cases.** Alpha-tested foliage, fences and banners. Alpha under 0.5 is discarded, and there is no blending. Water planes are drawn as they are. Large terrain meshes that reach beyond the frame are clipped by the viewport.

**Tests**: a synthetic textured quad renders at the expected pixels and colour. The cut surface drops a synthetic roof and keeps the floor under it. 245 R0 runs and its non-empty pixels cover the walkable area.

### 6.10 `candidates`

- **In**: all geometry, renders, refs.
- **Out**: `agent/candidates.geojson`, `agent/candidates.png`, `agent/brief.md`.
- **How**: a candidate is a shape the agent can give a class. Each gets a short id (`c001`...) printed on the image. The sources:
  - holes in a walkable level: pillars, planters, fountains, buildings standing in a square
  - unreached components: roofs (likely buildings), out-of-reach platforms, neighbouring districts
  - level-1+ polygons: bridges, walkways
  - interiors, one per sub-area
  - water features
  - stair flights
  - outline segments (only their ids and default classes; they are not drawn as numbered shapes)
- The image is the level-0 render (best tier available) at 2048 with candidates outlined and numbered. A second panel shows the art with the same outlines. The brief lists counts, levels, unexplained RID records, and what the check found on the bare geometry.

## 7. The geometry the scripts own

The agent cannot change any of these. `assemble` takes them from the bundle, never from the style file.

- walkable polygons per level, interiors, water from the collision
- hidden edges
- outline segments' geometry (the agent may change their class, not their shape)
- steps, ledges and flights' geometry
- door, zone-line and lift positions
- the frame

## 8. The agent styling step

### 8.1 What the agent receives

The input bundle is `build/mapgen/<map>/` read-only, plus:

| file | why |
|---|---|
| `tools/mapgen/agent/PROMPT.md` | the instructions and the contract below, the same for every map |
| `agent/brief.md`, `agent/candidates.geojson`, `agent/candidates.png` | what to decide |
| `render/*.png`, `ref/art.png`, `ref/game.png` | what to look at |
| `geometry/*.geojson` | exact shapes, for placing things relative to them |
| `docs/style/style-sheet.md`, `docs/style/tokens.json`, `assets/stencils/` | the vocabulary |
| `docs/ornaments/format.md`, `metadata/ornaments/<map>.json` | labels: what exists and how to write them |
| `metadata/mapgen/<map>.style.json` | the previous decisions, if any |

### 8.2 What the agent writes

Exactly one file: `metadata/mapgen/<map>.style.json`. It never writes SVG.

```jsonc
{
  "format": "remapster-mapstyle/1",
  "map": "245",
  "geometry_hash": "sha256 of walkable.geojson + outline.geojson + steps.geojson",
  "classes": {                         // candidate id → class
    "c004": { "class": "bridge", "note": "Market Bridge, level 1" },
    "c017": { "class": "building" },
    "c031": { "class": "context", "note": "Upper Jeuno ring road, drawn faint like the art" },
    "c040": { "class": "drop" }        // do not draw
  },
  "segments": {                        // outline segment id → line class, only where the default is wrong
    "o.L0.r0.s12": "cliff"
  },
  "shapes": [                          // new shapes, outside the walkable area only
    { "id": "s001", "class": "building", "layer": "buildings",
      "points": [[301.2, 180.5], [305.0, 180.5], [305.0, 186.1]], "from": "R2_full roof outline" }
  ],
  "stencils": [
    { "id": "t001", "stencil": "stairs", "at": [270.4, 300.1], "rotate": 35, "scale": 1.0, "for": "f003" }
  ],
  "labels": [                          // ornament entries in the ornaments format, without `source`
    { "id": "place:market-bridge", "type": "place", "anchor": { "map": [280, 280] },
      "label": { "text": "Market Bridge", "rotate": -55 } }
  ],
  "notes": "free text for the reviewer"
}
```

**Classes** (fixed list, in `tools/mapgen/agent/classes.json`): `building`, `bridge`, `walkway`, `interior`, `cliff`, `mountain`, `rock`, `water`, `vegetation`, `context` (drawn faint, not walkable), `drop` (not drawn), `unknown` (drawn as a plain hole, flagged in the report).

### 8.3 Allowed and not allowed

The agent **may**:

- set the class of any candidate
- change the line class of an outline segment to one of `wall`, `wall_built`, `water_edge`, `cliff` (the `wall` line plus `cliff-edge` ticks on the downhill side, per the style sheet), `door` or `exit`
- add shapes that lie outside every walkable polygon, for example building blocks traced from the render, the art's context such as Upper Jeuno's rings, or sea
- place stencils from `tokens.json`, rotated and scaled 0.8-1.25×
- write labels in the ornaments format

The agent **may not**:

- move, add or remove walkable, interior, water, step or outline geometry
- put a shape over the walkable area. The exceptions are classes `bridge` and `walkway` on level-1+ candidates, which are already geometry.
- place a stencil whose footprint covers more than 10% walkable, except stencils marked floor-safe (`stairs`, `door`, `bridge`, `tuft`, `ladder`)
- invent colours, line widths or stencils. Those belong in `tokens.json` and `assets/stencils/`, edited by people.
- write any file other than the style file

Smoothing and wobble are not agent decisions. `assemble` applies them from the tokens: town and dungeon lines stay straight, natural edges wobble, seeded from the zone and map. The agent controls them only through the line class.

### 8.4 How its output is checked

`python3 -m tools.mapgen stylecheck <map>` runs, in order:

1. JSON Schema (`tools/mapgen/agent/style.schema.json`).
2. `geometry_hash` equals the current geometry. If not, the style file is stale: candidate ids may point at other shapes. The stage fails and asks for a rerun of the agent (or a human fix).
3. Every candidate, segment and flight id exists, and every stencil name is in the tokens.
4. Shape rules: no `shapes[]` polygon overlaps a walkable polygon shrunk by 0.5 units, apart from the bridge and walkway exception. Stencil footprints follow the floor-safe rule.
5. Labels pass `docs/ornaments/validate.py`. No label box crosses a wall line (style sheet rule), measured with the label font size from the tokens and an average glyph width.
6. Every candidate has a class or appears in `notes` as left open on purpose. An unclassified candidate is a warning, not an error.

Errors stop `assemble`. Warnings go in the report.

The agent's own loop, written into PROMPT.md: write the style file, run `stylecheck`, run `assemble` and look at `out/<map>.png` next to `ref/art.png`, then revise. Stop after 3 rounds or when nothing changes. Then a human reviews (section 10).

A rerun of the scripts with unchanged geometry reuses the style file as it is. Changed geometry makes the hash stale, and `stylecheck` says which ids disappeared.

## 9. SVG layer contract

### 9.1 Document

- `viewBox="0 0 512 512"`, `width="2048" height="2048"`.
- `<metadata>` holds a `rm:mapgen` element with the frame (map, zone, map_id, record), the tool version, the input hashes (geometry, style file, ornaments, tokens) and the tiers.
- `<defs>`: the `rm-` classes, patterns, filters and symbols, generated from the tokens and stencils on every run. Defs with ids that do not start with `rm-` belong to Spalose and are copied through.
- Inkscape's `sodipodi:namedview` is copied through.

### 9.2 Layers

The style sheet's eleven layers, bottom to top, each `<g id="<layer>" inkscape:groupmode="layer" inkscape:label="<layer>">`, with `<layer>.gen` and `<layer>.art` sublayers as the style sheet defines. Inside `.gen` the groups are fixed:

| layer | `.gen` groups (ids) | from |
|---|---|---|
| `paper` | `paper.gen.fill`, `paper.gen.edge` | theme |
| `shading` | `shading.gen.hillshade` (fields only), `shading.gen.render` (hidden, `display:none`; a **linked** `<image>` pointing at the bundle's best level-0 render, not embedded; Q6) | heights, render |
| `terrain` | `terrain.gen.walkable-L0`, `terrain.gen.walkable-L1`..., `terrain.gen.interiors`, `terrain.gen.context`, `terrain.gen.vegetation` | walkable, style |
| `water` | `water.gen.fill`, `water.gen.edge` | walkable, style |
| `walls` | `walls.gen.L0`, `walls.gen.L1`..., `walls.gen.hidden` (dashed), `walls.gen.interiors` (faint) | outline segments with their classes |
| `steps` | `steps.gen.steps`, `steps.gen.ledges`, `steps.gen.stairs` | steps, style |
| `buildings` | `buildings.gen.blocks`, `buildings.gen.bridges`, `buildings.gen.doors` | candidates, style, features |
| `decorations` | `decorations.gen.stencils` | style |
| `grid` | `grid.gen` | theme |
| `labels` | `labels.gen` | ornament file (`generated` + `overrides` + `manual`) |
| `ornaments` | `ornaments.gen` | ornament file furniture |

Level 1+ walkable fills sit above level 0 in the same layer. Their outlines are drawn with the `bridge` look (outline plus the ink shadow), so a bridge reads as lying on top of the street. The level-0 edge under a bridge is `walls.gen.hidden`, dashed.

Geometry uses the `rm-m-*` classes, so a token change restyles every map on the next run.

### 9.3 Stable element ids

Every element in a `.gen` group has an id that stays the same across runs when its source does not change:

- from a source record: `door._6tb`, `exit.z6t0`, `stencil.t001`, `shape.s001`
- from geometry: `<kind>.<level>.<hash8>`, where `hash8` is the first 8 hex digits of a sha256 over the feature's vertices rounded to 0.25 units. Small regenerations that do not move a shape keep its id. Real changes give a new id, which is the honest result.

These ids are what any hiding mechanism (9.4) and the style file refer to.

### 9.4 Keeping hand work: `.art` and the hide hook

`assemble` reads the existing `img/svg/<map>.svg` if there is one, and:

1. copies every `<layer>.art` subtree verbatim, as raw XML, into the new document,
2. copies any top-level layer it does not know, at its original position among the known layers,
3. rewrites every `.gen` subtree from scratch.

**Hiding a generated element that Spalose redrew** is still undecided (style README, open question 11). The hook is one function, `hidden_ids(map) -> set[str]`, that `assemble` calls before writing `.gen` groups. Every element whose id is in the set is written with `display="none"` and `rm:hidden="1"`, not left out, so Inkscape still shows it in the Objects panel and it can be shown again. Today the function reads `hidden: []` from `metadata/mapgen/<map>.json`. If the owner and Spalose choose "the generator notices a deleted `.gen` element", only that function changes: it would diff the previous SVG's `.gen` ids against the new ones. The report lists every hidden id whose element no longer exists, so stale entries show.

**Test (G10)**: put a path in `walls.art` and a custom layer in a 245 SVG, rerun `assemble`, and compare those subtrees byte for byte.

## 10. The check step

`python3 -m tools.mapgen check <map>` reads the bundle and the assembled SVG and writes `check/check.json`, `check/report.md`, `check/overlay.png` and `check/diff.png`.

**Metrics**:

1. **Edge distance to the art's walls** (POC `compare.py`, `line` style for 245): median, mean, p90, share within 4 px, share beyond 24 px, at zero shift and at the best shift. Over the walkable levels' outline, interiors left out. Also reported per outline segment class, so we can see that `rise` segments fit and `drop` segments do not, for example.
2. **IoU** of walkable against the art's floor mask, and geometry-only and art-only areas. Interiors are left out. The POC's art mask is weak on 245 (parchment specks count as floor), so IoU is reported and does not gate.
3. **Client map as a second reference**: the same edge metric against `ref/game.png` with the `dark` or `field` mask, whichever fits the client map's palette. It catches a wrong transform where the art is unusual.
4. **Containment**: each seed, each RID `z` box (G3), each hand-placed marker of kind home point, waypoint or survival guide (G4), measured as distance to walkable ∪ interiors.
5. **Structure**: levels with their areas and height ranges, interior count (G6), unreached components larger than the threshold with bbox and height, outline length per class.
6. **SVG self-check**: the SVG parses, every layer and `.gen` group in 9.2 exists, the `terrain.gen.walkable-L*` paths equal the bundle's polygons (area within 0.1%), and `.art` subtrees are unchanged from the previous SVG.
7. **Style**: the `stylecheck` result.

**Gate.** `check` exits non-zero if the transform is off (best shift beyond ±4 px), if containment fails, if the SVG self-check fails or if stylecheck has errors. The G1/G5 quality thresholds are reported as pass or miss but do not fail the run, because a miss there is a finding to review, not a broken build.

**Report** (`report.md`, about one page):

```
# 245 Lower Jeuno, attempt N, <date>
Result table: G1-G12, value, target, pass/miss.
Baseline comparison: survey 245_0 vs now, same metrics.
Images: overlay.png, diff.png, out/245.png beside ref/art.png, render tier used.
Levels and interiors: table.
Unreached components over the threshold: table with bbox, height, likely reason.
Findings: things nobody has explained yet (G11), each with where to look.
Warnings: stylecheck warnings, hidden ids that point at nothing, missing textures.
Review checklist (human): walkable looks right [ ], no roofs [ ], bridges read as bridges [ ],
  interiors placed like the art [ ], styling fits the parchment maps [ ], labels readable [ ],
  reviewer, date, verdict.
```

The human review is the last step: the owner reads the report and `out/<map>.png`, ticks the checklist in the report and commits the SVG, or files what is wrong. Spalose reviews the look when available.

## 11. Testing and regression set

- Unit tests next to the code, `python3 -m unittest discover -s tools/mapgen/tests -t .`, many small tests on synthetic data (owner's preference). Tests that need the client install skip when it is not there.
- **Regression set** run by `python3 -m tools.mapgen regress`: 151_1 (dungeon, must stay at the POC's 0.94 within 4 px), 230 Southern San d'Oria (walled city, survey 0.84), 235 Bastok Markets (terraces, river plane, survey 0.81) and 245. It writes one table of the key metrics against the survey numbers, so a change that helps 245 and hurts the others shows up. The agent step is skipped in regress runs. Only geometry metrics count.
- Visual check after each build step: look at `check/overlay.png` and `out/<map>.png` for 245 and 151_1 (owner's preference to validate visual output).

## 12. Build order for the tooling phase

Each step ends with something that runs and is checked. Smallest useful slice first.

1. **Skeleton and the POC behind the new formats.** `tools/mapgen` package, `frame`, `collision` (ported), `walkable` with the POC method and `reach: off`, a minimal `assemble` that writes the full layer contract (empty groups allowed), and `check` (ported compare plus containment and report). Result: 151_1 reproduces the POC numbers, 245 reproduces the survey's unfiltered run (0.32 within 4 px). This slice is usable on its own as a dungeon map generator.
2. **Recast bake and levels.** `build-recast`, `bake.cpp`, `reach.py`, levels, interiors, hidden edges, unreached components, synthetic tests. Result: 245 numbers move. Its report lists levels and unreached parts, which answers most of G3-G7 and G11. Regress run against 151_1, 230 and 235.
3. **Heights, steps, water, features.** Thin lines, door and exit cuts in the outline, outline segment classes, exit ornaments into `metadata/ornaments/245.json` `generated`.
4. **Refs and R0 render.** Client map decode, collision render with cut surfaces. The agent bundle is complete at R0 from here.
5. **MMB decode, R1 then R2.** `mmb.py` and `docs/mapgen/formats.md`, moderngl renderer, textures. Stop at R1 if R2 takes more than a day, and note it.
6. **Candidates, agent contract, stylecheck, full assemble.** PROMPT.md, schema, classes, the `.art` copy-through and hide hook with the G10 test, wobble and line classes from the tokens.
7. **Lower Jeuno attempt 1.** Run `all`, run the agent (section 8), `check`, write the report with findings, and hand it to the owner for review. Commit the SVG only after review.

## 13. Open questions for the owner

Each has a recommended default. The tooling phase goes ahead with the default unless the owner says otherwise.

| # | Question | Recommended default |
|---|---|---|
| Q1 | Where do committed SVGs live? | `img/svg/<map>.svg`, next to `img/maps/`. The bundle stays in `build/`. |
| Q2 | How is a generated element that Spalose redrew hidden? (style README Q11) | Not decided here. The hook in 9.4 supports both options. Until the owner and Spalose decide: a `hidden` id list in `metadata/mapgen/<map>.json`. |
| Q3 | The MZB decoder (already in the POC) and the new MMB decoder are ported from GordianXI, which is the owner's MIT code. Do they count as `own` or `fallback_1`? | Count them as `own` once `docs/mapgen/formats.md` documents every field we read, so the decoders can be checked against the DAT without GordianXI. Each file header names the GordianXI source it was checked against. |
| Q4 | Recast source: fetch at build time or vendor into the repo? | Fetch a pinned release into `build/third_party/` on first build (Zlib licence, about 10 files). Nothing to keep updated in the repo. |
| Q5 | How are shop interiors drawn on a city map? | As the art does: faint room outlines in `walls.gen.interiors`, no floor fill, on the city map. Interiors stay in the geometry for checks and for a later per-interior map. |
| Q6 | The top-down render is Square Enix art. May it be committed or embedded? | No. It stays in `build/`. The SVG's hidden reference layer links to it by relative path, so it shows on the owner's machine and is absent elsewhere. |
| Q7 | How is the agent run? | By hand for attempt 1: a Claude Code session (an Orca worker) given `PROMPT.md` and the map key. Automate with `claude -p` later if the contract holds. |
| Q8 | May the agent draw context outside the zone (Upper Jeuno's rings, neighbouring districts) as faint shapes, as the art does? | Yes, class `context`, faint, outside the walkable area only. |
| Q9 | Should `CLOSE_PX` and `SIMPLIFY_PX` follow yalms instead of map units? | Keep map units for attempt 1. Decide after the regression set has been looked at (step 2). |
| Q10 | Zones with three or more maps: flood fill off by default, as the survey found? | Yes, `reach: off` for those, levels still computed. Recheck once Recast is in. |
