# Map generation pipeline: spec v2

Status: draft v2, 2026-12-14, for review. Nothing in this version is built yet. It replaces [SPEC-v1.md](SPEC-v1.md), which was built as steps 1-5 and produced [Lower Jeuno attempt 1](reports/245-attempt-1.md).

## 0. Why v2

Attempt 1 traced the walkable area and drew that trace as the map. The result was what the owner feared: every nook and cranny of the collision mesh became a wall, and the map did not read like Spalose's ruled lines. v2 changes who draws:

- **Scripts measure.** They produce data: the walkable area, heights, levels, doors, exits, stairs, a high-resolution texture map, and the game's own map. They also check the drawing against that data.
- **An agent draws.** It starts from an empty SVG and draws the map freehand, using that data. It simplifies edges and chooses how to render each part, within the style sheet.
- **The checker keeps it honest.** It compares the drawing with the data under fixed tolerances, so the drawing cannot drift away from where players can walk.
- **Spalose's map is the target, never an input.** The agent never sees it. It is used only afterwards, in `check` and in review.

Height becomes part of the look. Higher floors are lighter, lower floors darker, and drops get a shadow that fades away from the edge.

## 1. Goals and non-goals

### Goals

1. One SVG per map that shows where a player can walk, at the game's own map transform, so the runtime's markers and position dot land on it with no calibration (unchanged from v1).
2. A drawing a reader would take for one of Spalose's maps: simplified ruled walls, clear crossings, stairs where there are stairs, and height read from light and dark.
3. Every drawing is checked against measured data, so it stays true to the game.
4. The build-time rules of v1 hold:
   - What ships is the SVG.
   - Recast is fetched at build time, never vendored.
   - GordianXI-derived decoders (MIT) run only at build time inside `tools/`, marked with their origin.
   - Nothing from LandSandBoat is used.
   - Nothing is written under the game install (`/path/to`), which is read-only.
5. Per-zone data lives in one directory per zone with known file names (section 4).

### Non-goals

- Rasters for DAT mods, ships, runtime changes to the addon, route finding: as in v1.
- Doing every zone. Only 245 and the regression set must work in this phase.
- Automating the agent. It is run by hand until the contract holds (Q7 of v1 stands).
- Moving existing metadata (`metadata/zones`, `metadata/ornaments`, `img/maps`) into `zones/`. Files are added to `zones/` as stages are built.

### 1.1 Lower Jeuno facts

The facts in [v1 section 1.2](SPEC-v1.md#12-lower-jeuno-facts-that-shape-the-design) stand. Attempt 1 settled these points (see its findings):

- **The west strip** is the art's offset of about (12, 2) px, not floor.
- **The crossbars** are level-1 bridges at +6.
- **The east band** is a walkway at +6.1, joined to the street by stairs.
- **The water plane** touches no reached floor.
- **`zmru`/`zmrr`** is the Mog House entrance.

## 2. Pipeline at a glance

```
 client install (read-only)                         zones/<zone>/map<N>/  (section 4)
 ─────────────────────────                          ─────────────────────
 map records, zone DAT collision, sub-area DATs ─►  frame ─► collision ─► bake ─► reach ─► walkable ─► features
 zone DAT meshes and textures (MMB, 0x20)       ─►  heights ─► texture ─► stairs ─► refs
                                                                            │
                                     data: frame.json, heightmap, walkable, │ stairs, features,
                                     texturemap, gamemap, brief.md          ▼
                                                                         AGENT (blank SVG, freehand)
                                                                            │  drawing.svg, labels.json
                                                                            ▼
                                                     drawcheck (against the data) ─► compose (shading, labels,
                                                                                      grid, hand work) ─► map.svg
                                                                                                │
                                                     check (data, drawing, Spalose's art) ◄─────┘ ─► report ─► review
```

Everything left of the agent is deterministic. The agent's output is two committed files, `drawing.svg` and `labels.json`. `compose` turns them into `map.svg`, adding height shading, labels, the grid and any hand work carried over.

## 3. Conventions

Unchanged from [v1 section 3](SPEC-v1.md#3-conventions): map keys (`245`, `151_1`), map units (512 viewBox, x east, y south), px at 2048, world axes `x`, `n`, `h` (up positive), the transform `u = s·x − off_x`, `v = −s·n − off_y` with `s = scale / 5`, and the `tiers` provenance tags.

**Floor index.** `N` in `map<N>` is Remapster's 1-based map number for the zone, as in the image name (`151_1` is zone 151, map 1). A zone with one map uses `map1`. The frame records the client `map_id` that `N` maps to.

**Grids.** A grid of size G covers the whole 512 frame, and pixel (i, j) is centred at map units ((i + 0.5)·512/G, (j + 0.5)·512/G). Two sizes are used:

- **Height grid** `G_d`. The height map uses it. It is 2048, or 4096 when the record's scale is 2 or less, so that a pixel is at most 0.5 yalm. For 245 (scale 4) that is 2048, at 3.2 px per yalm.
- **Texture grid** `G_t = G_d · m`. The texture map uses it. The factor `m` is the smallest power of two with at least 12 px per yalm. For 245 that is m = 4: 8192 px, at 12.8 px per yalm, so a 0.3-yalm tread is about 4 px wide. The largest allowed `G_t` is 32768; anything over 16383 px is tiled (section 5).

## 4. Zone directory layout

A new root directory `zones/` holds one directory per zone. File names are fixed, so tools and people find things without a lookup. `zones/README.md` lists the names below and is the place to add new ones.

```
zones/
  README.md
  245/
    npcs.json, icons.json, ...     zone-wide files (none are written by mapgen yet; names reserved)
    map1/
      frame.json                   the map's frame: record, transform, bounds, grids, levels, tiers
      heightmap.L0.webp .json      8-bit height per level (height grid), min and max in the sidecar
      heightmap.L1.webp .json
      walkable.geojson             pieces, interiors, water and unreached components per level, in map units
      edges.geojson                outline and inner edges with their side (rise, drop, water, void)
      features.geojson             doors, zone lines (exits), lifts, sub-area boxes, markers
      stairs.geojson               stair regions found in the texture map (section 8)
      brief.md                     generated facts for the agent
      texturemap.L0.webp  .json    textured top-down render per level (texture grid)   [not in git]
      texturemap.full.webp .json   the same with no cut (roofs)                         [not in git]
      gamemap.webp      .json      the client's own map, decoded                       [not in git]
      drawing.svg                  the agent's drawing
      labels.json                  the agent's labels (ornament entries)
      map.svg                      the composed map, committed after review
```

**Rules:**

- **Per-map files** go in `map<N>/`, always, even for a one-map zone, so no tool needs a special case. **Zone-wide files** go in the zone root.
- **Caches stay in `build/mapgen/<map>/`**: collision triangles, Recast spans, reach, R0 renders, check outputs. They are not part of `zones/`. A stage reads its inputs from `zones/` or `build/`, and writes named outputs to `zones/` and caches to `build/`.
- **No manifest.** The fixed names and the sidecars carry everything. A manifest is added only if a zone ever needs files outside the list.
- **What stays outside `zones/` for now**:
  - `metadata/zones/<zone>.json` (map numbers, hand-placed markers);
  - `metadata/ornaments/<map>.json` (labels, the existing format);
  - `metadata/mapgen/<map>.json` (settings and findings);
  - `img/maps/<map>.png` (Spalose's art).

  Moving them is a later, separate change.
- **Ignored by git:** `zones/*/map*/texturemap*` and `zones/*/map*/gamemap*` (Q1). Both are renders of Square Enix data, and both can be rebuilt from the DATs.
- **The shipped SVG** is `zones/<zone>/map<N>/map.svg` (Q3). `img/svg/` is not used; it holds nothing yet.

## 5. Image formats

**Every stored image is lossless WebP**, 8 bits per channel, with a sidecar JSON. Nothing is stored lossy, and no other image format is stored. Walkability and climb checks do not use a stored image: they read the bake data (`walkable.geojson`, the Recast spans and reach in `build/`) directly.

- **Pictures** (texture map, game map, previews): RGB or RGBA.
- **Height map**: grayscale with alpha, one file per level.
  - The value is `h = min + v / 255 · (max − min)`, where `min` and `max` are the map's lowest and highest floor in yalm, both recorded in the sidecar.
  - Alpha 0 is nodata (no floor of that level).
  - For 245 (−10.8 to +15.0 yalm) one step is 0.1 yalm. That is enough for shading and for the agent to read heights; nothing else uses the height map.
- **Size.** A WebP side is at most 16383 px. Above that, the image is split into tiles named `<name>.<row>_<col>.webp`, each at most 8192 px on a side. The sidecar lists the tiles. Tiles that hold no content are not written.

**Sidecar.** Every image has `<name>.json` next to it:

```jsonc
{
  "format": "remapster-raster/1",
  "frame": "frame.json",                // the map frame it is placed in
  "grid": 2048,                         // pixels across the 512 frame (its resolution)
  "px_per_yalm": 3.2,
  "level": 0, "cut": "surface +3.0",    // where it applies
  "height": { "min": -10.8, "max": 15.0, "units": "yalm" },   // height map only
  "tiles": null,                        // over 16383 px: [{"file": "texturemap.L0.0_1.webp", "x": 8192, "y": 0, "w": 8192, "h": 8192}]
  "source": { "tiers": ["own", "tool:gordianxi-mit"], "tool": "tools/mapgen texture", "date": "2026-12-14" }
}
```

The sidecar alone is enough to re-project the image into world or map units later.

`tools/mapgen/imgio.py` is the only code that reads and writes these files. It holds `write_image`, `read_image` and `read_height`, with tiling, and it round-trips exactly.

## 6. Data stages

The data stages make the files the agent reads and the checks use. Most are v1's stages with new output files.

| stage | v2 | outputs in `map<N>/` |
|---|---|---|
| `frame` | as v1 6.1, plus `grids` (`G_d`, `G_t`) | `frame.json` |
| `collision` | as v1 6.2 | (cache) |
| `bake`, `reach` | as v1 6.3 | (cache) |
| `walkable` | as v1 6.4, without line classes (the agent picks them) | `walkable.geojson`, `edges.geojson` |
| `features` | as v1 6.6, including the exit ornaments in `metadata/ornaments/<map>.json` | `features.geojson` |
| `heights` | v1 6.5, written as 8-bit WebP per level with min and max in the sidecar. The hillshade is computed in `compose`, not stored. | `heightmap.L<k>.webp` |
| `texture` | **new**, section 7 | `texturemap.L<k>.webp`, `texturemap.full.webp` |
| `stairs` | **new**, section 8, from the texture map only; replaces v1 6.7 `steps` | `stairs.geojson` |
| `refs` | game map as WebP. Spalose's art goes to `build/` only, for `check`. | `gamemap.webp` |
| `brief` | generated facts for the agent (section 9.1) | `brief.md` |
| `render` (R0) | as v1 6.9 R0, a debug view in `build/` only | (cache) |

`all` runs these stages in this order: frame, collision, bake, reach, features, walkable, heights, texture, stairs, refs, brief. The agent comes next, then `drawcheck`, `compose` and `check`.

## 7. The texture map

The texture map is a top-down render of the zone's own meshes and textures. It shows what the collision cannot: stair treads, railings, paving edges, roofs, planters. It is the agent's main picture of the place, so v1's stretch tiers R1 and R2 become required.

**Source.**
- `mmb.py` is a GordianXI-derived port of the zone mesh decoder, build-time only, with an origin header and the MIT notice. It includes the heuristics that [v1 6.9](SPEC-v1.md#r1-and-r2-stretch-what-the-mmb-decoder-really-is) describes.
- Mesh placement comes from the `0x1C` ZoneDef object list.
- Textures come from `0x20`: DXT1/DXT3 through Pillow's `bcn` decoder, plus palette bitmaps.
- Lighting is vertex colour × texture, with alpha below 0.5 discarded. No extra light is added: height shading is ours, and comes later in `compose`.

**Projection.**
- Orthographic, looking straight down, on the texture grid `G_t` (section 3).
- Depth is world height; the higher surface wins. Face culling is off.

**Cut per level.**
- v1's cut surface: the level's height raster, filled outside the floor from the nearest floor, smoothed over 2 yalm, plus `cut_above` (3.0 yalm). Everything above it is dropped.
- `texturemap.L0` shows the street under the crossbars. `texturemap.L1` shows the crossbars and walkways.
- `texturemap.full` has no cut, so it shows roofs.
- One file per level; levels with no floor get no file.

**Rendering.**
- moderngl on a headless EGL context, drawn in tiles of 8192 px, each written straight to WebP.
- If EGL is missing, the stage fails with a clear message (Q8).
- Runtime target: under 3 minutes for 245 at 8192 px.

**Probe first.** The first build step reports how many of 245's 226 meshes decode by each path (direct, alternate offset, scan, failed), and how many of its 98 textures decode. Rendering goes ahead if at least 95% of meshes decode by the direct or alternate path. Below that, the probe's numbers go to the owner before any more work.

**Tests.**
- A synthetic textured quad renders at the right place and size.
- The level-0 cut drops a synthetic roof.
- On 245, the render covers the walkable area, and the treads of the stairwell at the Upper Jeuno exit show as periodic stripes (section 8).

## 8. Stairs

**Stairs are found in the texture map only.** FFXI collision often makes visible stairs a plain slope, so neither the collision nor the height map can tell stairs from a ramp. The texture map shows the treads. Anything that is not found as stairs is drawn as plain floor: a ramp gets no treads.

**Detection.** Run per level on `texturemap.L<k>`, inside that level's walkable area from `walkable.geojson`:

1. Compute the local stripe strength and direction on the luminance, in windows of 2 × 2 yalm stepped by 0.5 yalm. Use a structure tensor for the direction and a 1D autocorrelation across the stripes for the period. A window is a **stripe window** when:
   - its autocorrelation peaks at a lag between 0.25 and 1.2 yalm, with a value of at least 0.35;
   - its stripes run in one direction: coherence at least 0.6, so a square paving grid does not count.
2. Group neighbouring stripe windows with the same direction (within 15°) and period (within 25%) into regions of at least 2 yalm² holding at least 3 periods along the stripes' normal.
3. For each region, record:
   - its polygon, the minimum rotated rectangle of the windows;
   - the tread direction;
   - the period `tread_yalm`;
   - `treads`, the region's length across the stripes divided by the period;
   - the score.

**Climb direction.** This is not part of detection. Once a region is found, `up` is read from the height map at its two ends, as the direction towards the higher end. It is left empty when the ends differ by less than 0.2 yalm.

**False positives.** Striped paving, railings seen from above and roof tiles can look like treads.
- Detection runs only inside walkable floor, which keeps roofs out.
- The coherence rule drops grids.
- Regions are listed in the brief with their scores, and the agent confirms each one against the texture map before drawing treads. It may skip one with a note.

**Output.** `stairs.geojson` holds features of kind `stairs`: the polygon, `treads`, `tread_yalm`, `direction` (map degrees across the treads), `up`, `level` and `score`.

v1's riser-triangle `steps` stage is removed. Any rise taller than `climb` is still an edge in `edges.geojson`, not a step.

**Tests.**
- Synthetic textures on a flat floor: stripes give one region with the right period, direction and count. A square tile grid gives nothing. Plain texture gives nothing. Stripes outside the walkable area give nothing.
- On 245, the stairwell at the Upper Jeuno exit and the flights down to the sunken middle are found, with tread counts within ±2 of attempt 1's flights.

## 9. The agent's drawing contract

### 9.1 Inputs

The agent works in a sandbox folder, `build/mapgen/<map>/agent-in/`. The `agent-in` stage fills it with copies of exactly these files, so what the agent can see is defined by the folder, not by trust:

| file | why |
|---|---|
| `PROMPT.md` (from `tools/mapgen/agent/`) | the contract below, the same for every map |
| `frame.json`, `brief.md` | the map, its levels and height ranges, doors, exits, stair regions with scores, warnings |
| `texturemap.*`, `gamemap.webp` | what the place looks like, and the game's own map |
| `heightmap.*`, `walkable.geojson`, `edges.geojson`, `features.geojson`, `stairs.geojson` | the measured data to draw from |
| `style/` (copy of `docs/style/style-sheet.md`, `tokens.json`, `tokens.css`, `assets/stencils/`) | the drawing vocabulary |
| `ornaments.json` (copy of `metadata/ornaments/<map>.json`), `docs/ornaments/format.md` | existing labels (the generated exits) and the label format |
| `drawing.svg`, `labels.json` | its previous work, if any |

**The agent never gets Spalose's map.**
- No file from `img/maps/`, no `art.png`, and no `check` output that shows the art (overlay, diff) goes into `agent-in`.
- `drawcheck` output never mentions the art.
- `agent-in/MANIFEST.txt` lists every file with its hash. The run's report records that no art was present (criterion L11).

**Helper scripts.** The agent may write and run its own throwaway scripts inside `agent-in/scratch/`, for example to simplify a polygon from `walkable.geojson` with shapely. It writes nothing anywhere else except its two outputs.

### 9.2 What it draws

The agent writes `drawing.svg` and `labels.json` (into `agent-in/out/`; `agent-out` copies them to `zones/<zone>/map<N>/` once `drawcheck` passes).

`drawing.svg` uses `viewBox="0 0 512 512"` in map units. It holds these top-level groups, in this order, each with a fixed id:

| group | contents |
|---|---|
| `floor-L0`, `floor-L1`, ... | the walkable floor per level, simplified: filled paths with `rm-f-floor_built` or `rm-f-floor_field` |
| `water` | water the map shows (`rm-f-water`, `rm-f-water_city`) |
| `context` | faint context outside the walkable area: neighbouring roads, the gate houses (`rm-f-*` at the opacities the style sheet gives) |
| `interiors` | shop interiors as faint outlines (v1 Q5 stands) |
| `buildings` | building blocks and outlined blocks (`rm-m-building`, with or without `rm-f-building`) |
| `walls` | the edges of the floor: `rm-m-wall_built` in towns and dungeons; `rm-m-wall` (natural edges, wobbled later by `compose`) and `rm-m-water_edge` in fields |
| `walls-hidden` | level-0 edges under upper floors, dashed |
| `doors` | doors as thin lines across a gap in the wall (`rm-m-step`); exits are left open |
| `stairs` | treads (`rm-m-step`), or the `stairs` stencil, on each `stairs` region it confirms in the texture map; nothing elsewhere |
| `decorations` | stencils from `tokens.json` only (`<use href="#rm-<name>">`) |

**Order of work.** This is the order PROMPT.md asks for, and the order `drawcheck` reports in:

1. Level-0 floor.
2. Upper floors.
3. Walls, with the hidden walls under upper floors.
4. Doors and exits.
5. Stairs.
6. Interiors, buildings and context.
7. Water.
8. Decorations.
9. Labels.

**Simplification.** This is the point of v2.
- Walls are drawn as the art would rule them: straight runs, clean corners, one line where the data has a ragged band.
- In towns and dungeons, runs within 10° of the street's main axes are drawn on those axes.
- A nook or bump may be left out when it is under 1.5 yalm deep or under 2 yalm wide.
- Railings, posts, planters and kerbs are not walls.
- Fields keep the natural shape, with nooks under 1.5 yalm smoothed.

**Labels.** `labels.json` holds ornament entries in the existing format, without `source`, as in v1 8.2. `compose` writes them into the `generated` section of `metadata/ornaments/<map>.json` with the rule `mapgen.agent`. The agent does not repeat the generated exit labels. It may set `leader`, and `compose` draws leaders.

**What it must not do:**
- read any file outside `agent-in/`;
- embed raster images or fonts;
- use colours, widths or filters outside `tokens.css`;
- invent stencils;
- draw shading, the grid or labels into the SVG (`compose` does those);
- draw a floor where the data has none, except as `context`;
- draw treads where the texture map shows none;
- write anything other than its two outputs and its scratch files.

### 9.3 `drawcheck`: how freehand is kept on the data

`python -m tools.mapgen drawcheck <map>` checks `agent-in/out/drawing.svg` and `labels.json` against the data. It writes `agent-in/drawcheck.json` and a short `drawcheck.md` the agent reads.

The output has no picture of the art and no art-based number. **Errors** stop `agent-out` and `compose`. **Warnings** go to the report.

**Structure (errors):**
- The SVG parses, and has only the groups of 9.2, in that order.
- Ids are unique.
- No `<image>`, `<foreignObject>`, script or external reference.
- Every class is in `tokens.css`; every `<use>` names a token stencil.
- The labels pass `docs/ornaments/validate.py`.

**Geometry.** The drawing is rasterised per level on the height grid and compared with the walkable area from `walkable.geojson`, which comes from the bake. Its walls are sampled every 0.5 map units. Tolerances are in yalm, converted with the frame's `s`.

| check | measure | error when |
|---|---|---|
| coverage | share of walkable area (per level) inside the drawn floor of that level | under 0.97 |
| spill | drawn floor outside walkable grown by 0.75 yalm, as a share of drawn floor | over 0.02 |
| no roofs | largest connected piece of that spill | over 4 yalm² |
| walls on the edge | distance from sampled wall points to the walkable boundary | p95 over 1.0 yalm or max over 2.5 yalm |
| edge covered | distance from the walkable boundary to the nearest drawn wall or exit gap | p95 over 2.0 yalm |
| exits | every zone-line box touches drawn floor, with no wall across it | any fails |
| doors | every door box lies within 1 yalm of a door line or a wall gap | any fails |
| markers | hand-placed home points, waypoints and survival guides inside drawn floor (0.5 yalm slack) | any fails |
| levels | level-0 walls under a drawn upper floor are in `walls-hidden`, not `walls` | any over 2 yalm long |
| stairs | drawn treads lie inside a `stairs` region (1 yalm slack) with direction within 15°; a region left without treads needs a `<desc>` note in the `stairs` group saying why | any fails |
| tread count | drawn treads per region against `treads`; regions left undrawn | warning when off by more than 25%, or undrawn |
| labels | no label box crosses a `walls` line (v1's rule) | any fails |

**The thresholds are a first guess.** Build step 5 checks them on 245 before they are final (Q6).

**The agent's loop** is the same as v1's, without the art:
1. Draw.
2. Run `drawcheck` and fix every error.
3. Run `compose` and look at `map.png` next to `texturemap.L0` and `gamemap`.
4. Revise.

It stops after 3 rounds or when a round changes nothing.

## 10. Height shading

`compose` draws the shading from the height maps. The agent does not draw it, and cannot override it (Q4). Three parts, in the `shading` layer, all clipped to the agent's drawn floor of the matching level:

1. **Tone by height.**
   - Each level's floor is tinted from dark to light as height rises, over the map's walkable height range (5th to 95th percentile, both levels together).
   - Towns and dungeons use 5 flat bands. These are isobands of the height map, simplified to 0.5 yalm, so terraces read as flat steps.
   - Fields use 12 bands, which read as a smooth gradient.
   - Colours: `shading.height.low` (darker, near the ink shadow) to `shading.height.high` (lighter, near the paper's light). Both are blended with multiply.
   - The strength comes from `shading.height.opacity`.
2. **Drop shadow from the edge.** The case where paths are not clear-cut.
   - It applies along every drawn wall with lower floor or ground on one side: `edges.geojson` side `drop`, or `rise` seen from the lower floor. It also applies where the floor itself falls away steeply with no wall: more than 0.5 yalm per yalm over 2 yalm in the height map, starting from the top of the fall.
   - The lower side gets a shadow at full strength on the edge, fading to transparent over `w = clamp(1.5 · Δh, 1, 8)` yalm.
   - Its opacity is `shading.drop.opacity · min(1, Δh / 6)`, where Δh is the height difference across the edge.
   - Drawn as a blurred stroke clipped to the lower side, the way v1 drew `edge_glow`. This is what Spalose's later outdoor maps do on cliff faces.
3. **Hillshade**, fields only, as the style sheet has it now.

**New tokens** in `docs/style/tokens.json`. Their values are first guesses, to tune on 245, and Spalose is asked about them:
- `shading.height` {`low`, `high`, `bands_town` 5, `bands_field` 12, `opacity` 0.35};
- `shading.drop` {`colour`, `opacity` 0.45, `width_per_yalm` 1.5, `min_yalm` 1, `max_yalm` 8}.

This changes the style sheet's rule that towns are flat. Spalose's Lower Jeuno predates his height details, so it looks flat, while his later maps do not. The change is flagged to Spalose in `docs/style/README.md`, as Q12 was in v1.

**Tests.**
- Two terraces: the higher one renders lighter, sampled in `map.png`.
- A 6-yalm drop: the shadow is at full strength on the edge and zero at 9 yalm.
- A flat map gets one band and no shadow.

## 11. `compose`

`python -m tools.mapgen compose <map>` builds `map.svg` and `map.png` from:
- `drawing.svg`;
- the height maps;
- `labels.json` and `metadata/ornaments/<map>.json`;
- the previous `map.svg`.

It writes the v1 layer contract (style sheet layers, each with `.gen` and, for owner `both`, `.art`). The agent's groups map onto it:

| drawing group | map.svg |
|---|---|
| `floor-L<k>` | `terrain.gen.walkable-L<k>` |
| `context` | `terrain.gen.context` |
| `water` | `water.gen.fill` (with its edge in `water.gen.edge`) |
| `walls`, `walls-hidden`, `interiors` | `walls.gen.L<k>` (by level, from the floor each wall bounds), `walls.gen.hidden`, `walls.gen.interiors` |
| `stairs` | `steps.gen.stairs` |
| `buildings`, `doors` | `buildings.gen.blocks`, `buildings.gen.doors` |
| `decorations` | `decorations.gen.stencils` |

Then:
- the shading of section 10 goes into `shading.gen`;
- natural `rm-m-wall` lines get the token wobble in fields (v1's deterministic wobble, seeded by zone, map and element id);
- labels are drawn with leaders and `\n` line breaks (attempt-1 problems 5 and 11 fixed);
- the grid uses the ornament defaults.

The `.art` copy-through and the hide hook are kept from v1 9.4, unchanged, and so is the G10 test. They now read the previous `zones/<zone>/map<N>/map.svg`.

## 12. What happens to the attempt-1 tooling

**Kept.** These stay as they are or nearly:
- `frame`, `collision`, `bake` and `recast/`, `reach`, `features`, `refs`, `render` (R0 as a debug view);
- `params`, `bundle`, `structure`, `regress`, `THIRD_PARTY.md`;
- the exit ornaments and the ornament file mechanics;
- from `draw.py`: the wobble, label and stencil helpers, now used by `compose`;
- from `assemble.py`: `carry_over`, `apply_hidden`, `merge_patch`, now in `compose`.

**Changed:**
- `walkable`: no default line classes; it writes the mask and the geojson to `zones/`.
- `heights`: 8-bit WebP per level through `imgio`.
- `check`: section 13.
- `PROMPT.md`: rewritten for 9.
- The bundle: caches only.

**Added:** `imgio`, `texture` (with `mmb.py`), `stairs`, `brief`, `agent-in` and `agent-out`, `drawcheck`, `compose`, `zones/README.md`.

**Removed:**
- `candidates.py` and the classes and candidate brief;
- `stylecheck.py`, `agent/style.schema.json`, `agent/classes.json`;
- `metadata/mapgen/245.style.json`;
- the drawing half of `assemble.py` (fills, edges, candidates, steps, stencils from a style file);
- `steps.py` (replaced by `stairs`).

Their tests go with them; the tests of kept code stay. The agent's labels in `metadata/ornaments/245.json` stay as data until `compose` rewrites them.

## 13. Check and success criteria for Lower Jeuno attempt 2

`check` reads the data, `map.svg` and Spalose's art. Spalose's art is used only here and in review. It reports:

- **The drawing against the data**: the `drawcheck` numbers.
- **The drawing against the art**: the edge metric of v1 10.1 over the agent's `walls`, and the IoU of the floor.
  - The art's offset is measured once, as the best shift of the drawn walls against the art's wall mask. It counts as **consistent** when the best shifts of the four quadrants of the map agree within ±3 px.
  - When it is consistent, the metric is judged at that offset, and the zero-shift numbers are reported beside it.
- **The drawing against the game map**: the shift, reported only (v1 step 1).
- **Containment, structure, interiors**: as v1.
- **Height order**: for every pair of drawn floors that touch across a wall with Δh over `climb`, whether the higher one is lighter in `map.png`.

| # | criterion | pass |
|---|---|---|
| L1 | walls on the art's walls, at the art's offset when consistent | within 4 px ≥ 0.60, p90 ≤ 8 px, beyond 24 px ≤ 0.05 |
| L2 | drawing true to the data | every `drawcheck` geometry check passes (9.3) |
| L3 | exits reached | the zone lines toward 110, 244 and 246 touch drawn floor (data and drawing) |
| L4 | known points inside | `homepoint_1`, `homepoint_2`, `protowaypoint` in drawn floor |
| L5 | no roofs | no spill piece over 4 yalm²; the reviewer finds no roof |
| L6 | interiors | 13 sub-area bakes reach floor; interiors drawn faint, not as street |
| L7 | crossings read as crossings | each level-1 crossbar drawn in `floor-L1` with the street edge under it in `walls-hidden`; the reviewer agrees they read as bands across the street |
| L8 | stairs | treads only on stair regions (drawcheck); the stairwells and flights of attempt 1 are drawn as stairs; the reviewer finds no stairs missed or invented on the texture map |
| L9 | height reads | the height-order check passes for every pair; the reviewer sees the walkway and crossbars lighter than the sunken middle |
| L10 | hand work survives | the G10 unit test, and a run on 245 with a test path in `buildings.art` |
| L11 | the agent never saw the art | `agent-in/MANIFEST.txt` has no art file |
| L12 | simpler than attempt 1 | drawn wall length ≤ 60% of attempt 1's edge length (7,372 px), with L1 and L2 holding |
| L13 | human review | the owner (and Spalose if available) fills the checklist |

The runtime target is under 10 minutes on one machine for the data stages of 245, the texture render included.

L1 may miss and the run still be useful. The report must then name the regions that cause the miss. A miss on L2 is never acceptable: the drawing must stay on the data.

## 14. Build order

Each step ends with something that runs, is tested and is looked at.

1. **Zones layout and image formats.** `zones/README.md`, the `.gitignore` rules, `imgio.py` with round-trip tests (lossless WebP, the height map's min and max, tiling at 16384+). `frame`, `walkable`, `features` and `heights` write to `zones/245/map1/`. Regress still passes, since the geometry is unchanged.
2. **Texture map.** The MMB probe on 245 and its numbers. If they pass, `texture` renders per level at `G_t`. Look at the stairwells, crossbars and railings.
3. **Stairs.** `stairs` on the texture map with its synthetic tests, and the 245 comparison with attempt 1's flights. `steps.py` goes.
4. **Compose and shading.** `compose`, with the v1 hand-work code moved into it, height tone and drop shadow, the new tokens flagged to Spalose, leaders and `\n` in labels. Tested on a hand-made `drawing.svg` for a synthetic map. `assemble`'s drawing half, `candidates` and `stylecheck` go.
5. **Agent contract.** `PROMPT.md` v2, `agent-in` and `agent-out`, `brief`, `drawcheck` with its tests. Check the tolerances on 245 against a quick hand-made drawing before the agent runs.
6. **Lower Jeuno attempt 2.** A fresh agent given only `agent-in`, then `drawcheck`, `compose`, `check`, and the report against 13. `map.svg` is not committed until the owner has reviewed it.

## 15. Open questions (with defaults)

| # | question | default |
|---|---|---|
| Q1 | Is the texture map (and the decoded game map) committed? | No. Both are renders of Square Enix data: generated into `zones/`, ignored by git, rebuilt from the DATs. |
| Q2 | Should large binaries in `zones/` use Git LFS? The repo is already 4.1 GB without it. | No LFS for now. The only committed images are the height maps: 2048² 8-bit WebP, mostly nodata in towns. Measure on 245 in step 1. Revisit if `zones/` passes 50 MB, or any one file passes 5 MB. |
| Q3 | Where does the shipped SVG live? | `zones/<zone>/map<N>/map.svg`. `img/svg/` is dropped before anything is committed there. |
| Q4 | Who draws the shading: the agent or `compose`? | `compose`, from the height maps by fixed rules. It is the same on every run, and it cannot drift. |
| Q5 | Are the height maps committed? They are measured from Square Enix collision, but they are our measurements, not their art. | Yes, as data, like the walkable shapes the SVG already ships. |
| Q6 | Are the `drawcheck` tolerances (9.3) right? | First guesses. Step 5 tests them on 245 with a hand-made drawing, and the review of attempt 2 settles them. |
| Q7 | One-map zones: `map1/` or the zone root? The owner's example put `map.svg` at the zone root. | `map1/` always, so no tool branches. |
| Q8 | No GPU or EGL on the build machine? | `texture` fails with a clear message. A software fallback (OSMesa) is added only if needed. |
| Q9 | Stair false positives: striped paving or railings inside walkable floor. Is the agent's confirmation enough, or should the brief drop low-score regions? | The agent confirms each region; the brief lists all of them with scores. Revisit after attempt 2's stair review. |
| Q10 | Height tone across the zone or per map? | Per map, over its own walkable range, so each map uses the full scale. |
| Q11 | May the agent run its own helper scripts? | Yes, inside `agent-in/scratch/` only, and it names them in its notes. |
| Q12 | Does furniture (the title banner, the compass) come from the agent? | No. It comes from the ornament defaults or from people. PROMPT.md says so. |

These v1 decisions stand:
- Q3, Q4 and Q13 (build-time decoders and Recast);
- Q5 (interiors as faint outlines);
- Q6 (Square Enix renders never committed or embedded);
- Q7 (agent by hand);
- Q8 (context outside the zone is allowed, now drawn freehand in `context`);
- Q10 (`reach: off` for zones with three or more maps);
- Q11 (water follows the map, drawn where it belongs);
- Q12 (`walls.art`).

Q1 changes (Q3 above). Q2 and Q9 fall away with the drawing path.

## Review responses

None yet.
