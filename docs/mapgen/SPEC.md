# Map generation pipeline: spec v2

Status: draft v2, revised after review round 1, 2026-12-14. Nothing in this version is built yet. It replaces [SPEC-v1.md](SPEC-v1.md), which was built as steps 1-5 and produced Lower Jeuno attempt 1 (its report, `245-attempt-1.md`, left git with the other run reports in section 24; it is in the history).

**Removed 2026-12-19** (tooling plan, P2): `drawcheck` and `decorcheck` with their rounds, previews and calibration (`tests/calibrate.py`, `tests/scripted.py`); `check` as a step of the review loop (it is a report now, and `all` ends at `brief`); the decorator's stairs and door symbols (compose skips a `stairs` or `doors` group and names it in `compose.json` `decor_skipped`; `steps.gen.stairs` and `buildings.gen.doors` stay in the layer contract, empty); compose's stair ramps; `measure treads`; and criteria L2, L3, L4, L6, L8 and `decor` (L5 and L12 are recomputed from `svgread.py`). The only role check left is the surveyor's `extract cover`; a failed `compose` still waits for the coordinator. A review loop has up to 8 reviews. Rooms are separate outlines, open at their doors, even where stacked rooms cross. Text that describes what was removed is struck through (~~like this~~) and kept for the record; sections 27 to 29 are rewritten with the loop and session work.

## 0. Why v2

Attempt 1 traced the walkable area and drew that trace as the map. The result was what the owner feared: every nook and cranny of the collision mesh became a wall, and the map did not read like Spalose's ruled lines. v2 changes who draws:

- **Scripts measure.** They produce data: the walkable area, heights, levels, doors, exits, a high-resolution texture map, and the game's own map. They also check the drawing against that data.
- **An agent draws.** It starts from an empty SVG and draws the map freehand, using that data. It simplifies edges and chooses how to render each part, within the style sheet.
- **The checker keeps it honest.** It compares the drawing with the data under fixed tolerances, so the drawing cannot drift away from where players can walk.
- **Spalose's map is the target, never an input.** The agent never sees it. It is used only afterwards, in `check` and in review.

Height becomes part of the look. Higher floors are lighter and lower floors darker.

**Amended for attempt 3 (2026-12-15, owner direction after attempt 2).** Attempt 2's agent simplified `walkable.geojson` by script, so its walls still followed the mesh. Three changes:
- **The agent draws from pictures.** It gets the texture map, the height map and the game's own map, not the walkable area as vectors. ~~The walkable area is `drawcheck`'s reference only (9.1).~~
- **The game map is the composition.** The agent follows what the game map shows, stresses and leaves out, keeps its hand-drawn look, and adds information on top: walls in their true place, levels, stairs, hidden walls under bridges (9.2).
- **A gallery teaches the style.** The agent sees curated pairs of the height map and Spalose's art at the same spot, from other zones, never the zone it draws (9.5). This replaces "never an input" above for those examples only: Spalose's map of the target zone is still never an input.

## 1. Goals and non-goals

### Goals

1. One SVG per map that shows where a player can walk, at the game's own map transform, so the runtime's markers and position dot land on it with no calibration (unchanged from v1).
2. A drawing a reader would take for one of Spalose's maps: simplified ruled walls, clear crossings, stairs where there are stairs, and height read from light and dark.
3. Every drawing is checked against measured data, so it stays true to the game.
4. The build-time rules of v1 hold:
   - What ships is the SVG. Today the addon loads PNGs from `img/maps`. Rasterising `map.svg` into those PNGs is a later, separate step, and so is any runtime change.
   - Recast is fetched at build time, never vendored.
   - GordianXI-derived decoders (MIT) run only at build time inside `tools/`, marked with their origin.
   - Nothing from LandSandBoat is used.
   - Nothing is written under the game install, which is read-only. Its path is a machine setting, never committed (section 21).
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
 zone DAT meshes and textures (MMB, 0x20)       ─►  heights ─► texture ─► refs
                                                                            │
                                     data: frame.json, heightmap, walkable, │ features,
                                     texturemap, gamemap, brief.md          ▼
                                                                         AGENT (blank SVG, freehand)
                                                                            │  drawing.svg, labels.json
                                                                            ▼
                                                     drawcheck (against the data) ─► compose (shading, labels,
                                                                                      grid, hand work) ─► map.svg
                                                                                                │
                                                     check (data, drawing, Spalose's art) ◄─────┘ ─► report ─► review
```


**Removed 2026-12-19** (tooling plan, P2): the drawing goes to `compose` with no `drawcheck`; `check` is a report the reviewer does not wait for.
Everything left of the agent is deterministic. The agent's output is two committed files, `drawing.svg` and `labels.json`. `compose` turns them into `map.svg`, adding height shading, labels, the grid and any hand work carried over.

## 3. Conventions

Unchanged from [v1 section 3](SPEC-v1.md#3-conventions): map keys (`245`, `151_1`), map units (512 viewBox, x east, y south), px at 2048, world axes `x`, `n`, `h` (up positive), the transform `u = s·x − off_x`, `v = −s·n − off_y` with `s = scale / 5`, and the `tiers` provenance tags.

**Floor index.** `N` in `map<N>` is Remapster's 1-based map number for the zone, as in the image name (`151_1` is zone 151, map 1). A zone with one map uses `map1`. The frame records the client `map_id` that `N` maps to.

**Grids.** A grid of size G covers the whole 512 frame, and pixel (i, j) is centred at map units ((i + 0.5)·512/G, (j + 0.5)·512/G). Two sizes are used:

- **Height grid** `G_d`. The height map uses it. It is the smallest power of two from 2048 up with a pixel of at most 0.45 yalm:

  | scale | records | `G_d` | `G_t` |
  |---|---|---|---|
  | 4 | 170 (245) | 2048 | 8192 |
  | 3 | 1 | 2048 | 16384, tiled |
  | 2 | 421 | 4096 | 16384, tiled |
  | 1 | 89 | 8192 | 32768, tiled |
- **Texture grid** `G_t = G_d · m`. The texture map uses it. The factor `m` is the smallest power of two with at least 12 px per yalm. For 245 that is m = 4: 8192 px, at 12.8 px per yalm, so a 0.3-yalm tread is about 4 px wide. The largest allowed `G_t` is 32768; anything over 16383 px is tiled (section 5). ~~Stages that read a tiled image (`drawcheck`, the viewer) read only the tiles they need, never the whole image: at 32768 that would be 3.2 GB of RGB.~~

## 4. Zone directory layout

A new root directory `zones/` holds one directory per zone. File names are fixed, so tools and people find things without a lookup. `zones/README.md` lists the names below and is the place to add new ones.

```
zones/
  README.md
  245/
    npcs.json, icons.json, ...     zone-wide files (none are written by mapgen yet; names reserved)
    map1/
      frame.json                   the map's frame: record, transform, bounds, grids, levels, tiers
      heightmap.L0.webp .json      8-bit height per level (height grid), that level's min and max in the sidecar
      heightmap.L1.webp .json
      walkable.geojson             pieces, interiors, water and unreached components per level, in map units
      edges.geojson                outline and inner edges with their side (rise, drop, water, void)
      features.geojson             doors, zone lines (exits), lifts, sub-area boxes, markers
      drawing.svg                  the agent's drawing
      labels.json                  the agent's labels (ornament entries)
      map.svg                      the composed map, committed after review

<work root>/cache/245/map1/        (section 24; not in git)
      texturemap.L0.webp  .json    textured top-down render per level (texture grid), tiled as texturemap.L0.<row>_<col>.webp above 16383 px
      texturemap.full.webp .json   the same with no cut (roofs)
      gamemap.webp      .json      the client's own map, decoded
<work root>/runs/245/map1/
      brief.md                     generated facts for the agent
```

**Rules:**

- **Indexes.** `map<N>` is 1-based (Remapster's map number). `L<k>` is 0-based (level 0 is the lowest floor). A level with no floor gets no file of any kind.
- **Committed**: `frame.json`, the three geojsons, the height maps, `drawing.svg`, `labels.json` and, after review, `map.svg`. Stages write them deterministically (sorted keys, fixed float rounding, the same WebP settings), so a rerun on unchanged input leaves no diff.
- **Per-map files** go in `map<N>/`, always, even for a one-map zone, so no tool needs a special case. **Zone-wide files** go in the zone root.
- **Everything else goes to the work root** (section 24): caches rebuilt from the DATs (collision triangles, Recast spans, reach, R0 renders, the texture and game maps, the extraction) to `cache/<zone>/map<N>/`, and a run's files (sandboxes, check outputs, brief, reports, review images) to `runs/<zone>/map<N>/`. They are not part of `zones/`. A stage reads its inputs from `zones/` or the work root, and writes named outputs to `zones/` and the rest to the work root.
- **No manifest.** The fixed names and the sidecars carry everything. A manifest is added only if a zone ever needs files outside the list.
- **What stays outside `zones/` for now**:
  - `metadata/zones/<zone>.json` (map numbers, hand-placed markers);
  - `metadata/ornaments/<map>.json` (labels, the existing format);
  - `metadata/mapgen/<map>.json` (settings and findings);
  - `img/maps/<map>.png` (Spalose's art).

  Moving them is a later, separate change.
- **Not in `zones/`:** the texture and game maps (Q1). Both are renders of Square Enix data, both can be rebuilt from the DATs, and both live in the work root's `cache/` (section 24).
- **The shipped SVG** is `zones/<zone>/map<N>/map.svg` (Q3). `img/svg/` is not used; it holds nothing yet.
- **Not in `zones/`**: anything that shows Spalose's art. `check` writes its comparisons to the work root only.

## 5. Image formats

**Every image in `zones/` is lossless WebP**, 8 bits per channel, with a sidecar JSON. Nothing is stored lossy. Caches and previews in the work root (R0, `check` images, previews) may be PNG or NumPy files; they are not stored data. Walkability and climb checks do not use a stored image: they read the bake data (`walkable.geojson`, the Recast spans and reach in the cache) directly.

- **Pictures** (texture map, game map, previews): RGB or RGBA.
- **Height map**: one file per level, stored as RGBA with R = G = B (WebP has no grayscale) and converted back on read.
  - The value is `h = min + v / 255 · (max − min)`, where `min` and `max` are **that level's** lowest and highest floor in yalm, both recorded in the sidecar.
  - Alpha 0 is nodata (no floor of that level).
  - For 245 one step is about 0.1 yalm; a field level spanning 150 yalm gets 0.6-yalm steps.
  - The 8-bit file is the data of record, and the agent reads it. `compose` (for shading) ~~and `decorcheck` (for stairs, section 20)~~ read the float rasters in the work root's cache when they exist, and the 8-bit file otherwise.
- **Size.** A WebP side is at most 16383 px. Above that, the image is split into tiles named `<name>.<row>_<col>.webp`, each at most 8192 px on a side. The sidecar lists the tiles. Tiles that hold no content are not written.

**Sidecar.** Every image has `<name>.json` next to it:

```jsonc
{
  "format": "remapster-raster/1",
  "frame": "frame.json",                // the map frame it is placed in
  "grid": 2048,                         // pixels across the 512 frame (its resolution)
  "size": [2048, 2048], "channels": 4,  // width and height in pixels; 3 or 4 (libwebp may store opaque RGBA as RGB)
  "px_per_yalm": 3.2,
  "level": 0, "cut": "surface +3.0",    // where it applies
  "height": { "min": -10.8, "max": 15.0, "units": "yalm" },   // height map only
  "tiles": null,                        // over 16383 px: [{"file": "texturemap.L0.0_1.webp", "x": 8192, "y": 0, "w": 8192, "h": 8192}]
  "source": { "tiers": ["own", "tool:gordianxi-mit"], "tool": "tools/mapgen texture", "date": "2026-12-14" }
}
```

The sidecar alone is enough to re-project the image into world or map units later.

`tools/mapgen/imgio.py` is the only code that reads and writes these files. It holds `write_image`, `read_image` (whole or a window, from tiles) and `read_height`, and it round-trips exactly. It saves with Pillow's `lossless=True` and `exact=True`, since pixels under alpha 0 are otherwise not kept, and with `method=1`. At 8192² method 0 took 1.7 s against 7.6 s for method 4, for a file about a quarter bigger.

## 6. Data stages

The data stages make the files the agent reads and the checks use. Most are v1's stages with new output files.

| stage | v2 | outputs in `map<N>/` |
|---|---|---|
| `frame` | as v1 6.1, plus `grids` (`G_d`, `G_t`) | `frame.json` |
| `collision` | as v1 6.2 | (cache) |
| `bake`, `reach` | as v1 6.3 | (cache) |
| `walkable` | as v1 6.4, without line classes (the agent picks them) | `walkable.geojson`, `edges.geojson` |
| `features` | as v1 6.6, including the exit ornaments in `metadata/ornaments/<map>.json` | `features.geojson` |
| `heights` | v1 6.5, written as 8-bit WebP per level with min and max in the sidecar, only for levels that have floor in `walkable.geojson`. The float rasters stay in the cache. The hillshade is computed in `compose`, not stored. | `heightmap.L<k>.webp` |
| `texture` | **new**, section 7 | `texturemap.L<k>.webp`, `texturemap.full.webp` |
| `refs` | game map as WebP. Spalose's art goes to the cache only, for `check`. | `gamemap.webp` |
| `brief` | generated facts for the agent (section 9.1), from the data stages only | `brief.md` |
| `render` (R0) | as v1 6.9 R0, a debug view in the cache only | (cache) |

`all` runs these stages in this order: frame, collision, bake, reach, features, walkable, heights, texture, refs, brief. The agent comes next, then ~~`drawcheck`,~~ `compose` and `check`.

## 7. The texture map

The texture map is a top-down render of the zone's own meshes and textures. It shows what the collision cannot: stair treads, railings, paving edges, roofs, planters. It is the agent's main picture of the place, so v1's stretch tiers R1 and R2 become required.

**Source.**
- `mmb.py` is a GordianXI-derived port of the zone mesh decoder, build-time only, with an origin header and the MIT notice. It includes the heuristics that [v1 6.9](SPEC-v1.md#r1-and-r2-stretch-what-the-mmb-decoder-really-is) describes.
- Mesh placement comes from the `0x1C` ZoneDef object list.
- Textures come from `0x20`: DXT1/DXT3 through Pillow's `bcn` decoder, plus palette bitmaps.
- **Sub-area DATs are rendered too**, so shops have a picture. Their meshes are already in zone space, as `collision.load_zone` finds for their collision. 245's sub-area 86 alone has 45 meshes and 14 textures.
- Lighting is vertex colour × 2 × texture: the probe found 245's vertex colours centred on 0x80, which means 1.0. No extra light is added: height shading is ours, and comes later in `compose`.
- Render state follows the client, which picks it from the submesh's flag word and the mesh name only, never from the texture's alpha:
  - opaque by default, alpha ignored (245's street paving `ground_1` has a graded DXT3 alpha and vanished under an alpha test);
  - alpha-tested when the mesh or placement name starts with `_` (foliage): dropped where 4 × vertex alpha × texture alpha is under 0.375, GordianXI's terrain-shader test (both alphas are half-scale as authored);
  - blended for flag 0x8000 (decals, water): drawn last, over the colour only, so the height and the textured mask stay the opaque surface's.

**Projection.**
- Orthographic, looking straight down, on the texture grid `G_t` (section 3).
- Depth is world height; the higher surface wins. Face culling is off.
- The render's own depth, the **visual mesh's height**, is not kept: no stage has read it since the stair finder went (section 20), and it cost 256 MB a level on 245. The stage logs the share of each level's walkable floor it draws, and the texture tests render the heights they check.

**Cut per level.**
- v1's cut surface: the level's height raster, filled outside the floor from the nearest floor, smoothed over 2 yalm, plus `cut_above` (3.0 yalm). Everything above it is dropped.
- `texturemap.L0` shows the street under the crossbars. `texturemap.L1` shows the crossbars and walkways.
- `texturemap.full` has no cut, so it shows roofs.
- One file per level; levels with no floor get no file.

**Rendering.**
- moderngl on a headless EGL context, drawn in tiles of 8192 px, each written straight to WebP. EGL works on the build machine, with a maximum texture size of 32768.
- If EGL is missing, the stage fails with a clear message (Q8).
- Runtime target: under 3 minutes for 245 at 8192 px.
- `imgio.write_parts` takes the image one window at a time (the windows of `imgio.windows`, at most 8192 px a side), so a 32768-px map never sits in memory whole; the depth goes to a memory-mapped `.npy`. The cut is the `render` stage's `cut_L<k>.npy` on the frame grid, sampled bilinearly.

**Result (build step 3).** On 245 the stage takes 22 s (5 s of it on the GPU, the rest decoding the DATs and encoding WebP). The maps are 8192 px at 12.8 px per yalm: `texturemap.L0` 4.6 MB, `texturemap.L1` 4.4 MB, `texturemap.full` 7.0 MB, and each depth raster 256 MB in `build/`. The level maps draw 99.4% of L0 and 100% of L1 walkable pixels. The depth shows the 16 treads (0.25 yalm rise each) of the stairwell to Upper Jeuno and the two flights down to the sunken middle; the planked bridges at the crossroads show plank stripes in colour and a fine ripple in depth. Since the cut is filled from the nearest floor of the level, `texturemap.L1` also shows the street far from the crossbars; only near them does it differ from L0.

**Probe first.** The first texture step reports:
- how many of 245's 226 zone meshes and 13 sub-areas' meshes decode by each path (direct, alternate offset, scan, failed);
- how many of the 98 zone textures and the sub-area textures decode;
- **the share of level-0 walkable pixels covered by textured fragments.**

Rendering is accepted when at least 95% of meshes decode by the direct or alternate path **and** at least 98% of level-0 walkable pixels are textured. Counting meshes alone is not enough, since 5% of failures could be the street's ground.

**Probe result (build step 2): go.** On 245 all 758 drawable meshes (219 of the zone's 226, the rest collision-only, plus 539 in the 13 sub-areas) decode by the direct path, all 98 zone texture sections and 177 sub-area textures decode, and 99.72% of level-0 walkable pixels are textured at 2048 px (0.5 s on the GPU). The report was `docs/mapgen/reports/245-step2.md` (in the history since section 24).

**Fallback.** When the gate is missed:
- `texture` renders what decodes and writes the footprints of failed meshes to the brief.
- `agent-in` gets R0 (the cache, as WebP) as the picture where the texture map has holes.
- Stairs come from what does render: the decorator reads them in the texture map (section 20). A map that misses the gate goes to the owner before its stairs are trusted.
- The probe's numbers go to the owner with the fallback in place, so work does not stop.

**Tests.**
- A synthetic textured quad renders at the right place and size.
- The level-0 cut drops a synthetic roof.
- On 245, the render covers the walkable area, and the treads of the stairwell at the Upper Jeuno exit show as periodic stripes in colour or depth (section 8).

## 8. Stairs

**Removed 2026-12-19** (tooling plan, P2): the map draws no stairs (the owner, 2026-12-19). This section is kept for the record.

Amended 2026-12-15 (section 20): **the decorator finds and draws the stairs**, after the cartographer. No stage finds them. The cartographer draws a rise with no wall as plain floor, and a rise at a wall as a wall (a ledge).

**Finding.** The decorator looks in its sandbox's height maps for floor that changes height across drawn floor with no wall in between. Its scripts may measure the height maps, never trace them (9.1). Then the texture map decides what each candidate is:
- lines across the rise, straight, crooked or wavy: treads, so a flight;
- dotted or broken lines across it: treads too, so a flight;
- nothing across it: a ramp. It gets no drawing, since the style sheet has no ramp style, and `compose` shades it as a slope from the height map like any other floor.

FFXI collision often makes visible stairs a plain slope, so the height map alone cannot tell a flight from a ramp. The texture map can.

**Styling.** The decorator styles each flight: treads at least 2 map units apart, square to the climb, as many as fit (a flight of 20 treads 0.3 yalm apart would be a solid block at a 2-px stroke); short close treads for a narrow steep flight, long spaced ones for a broad shallow one; treads that fan round a flight that curves with the floor. In towns it may leave out a flight of 4 treads or fewer.

**Record.** Each flight is a `<g id="flight.<name>">` of `rm-m-step` treads in `decor.svg`'s `stairs` group (section 19). Each candidate, flight or ramp, is a finding in `decorator.status.json` with what the decorator saw there: the rise, the texture, the decision and the styling.

~~**Checks** (`decorcheck`, section 19): every tread lies on drawn floor (90% of its length within half a yalm); the height rises under each tread, with the tread's normal within 15° of the gradient; and no flight has most of its treads on floor flatter than 0.1 yalm per yalm. The gradient is a plane fitted to the strip round the tread's middle 60%, out to the next tread on either side (at most 1.5 yalm), with flat ends, refitted once without the points more than 0.2 yalm (or 2.5 median residuals) off it. The heights are the flight's level height map, or where it has none (a stairway past an exit, in `context`) the extracted layer height map that covers most of the strip.~~

Calibrated on the 53 treads of 245's cartographer pass 2, grouped into its 12 flights. A round 1-yalm window took in the street beside narrow flights onto the walkway, and a one-tread strip saw a single step edge on the stairways past the exits, which are crowned (their edges about 0.3 yalm below their middle). With the strip above, 10 flights pass (worst tread 0.3° to 7.3° off). The two that fail are the treads past the Port Jeuno exit (24° and 31° off): the texture map shows no tread lines there, and the treads are not square to the curving path.

**Steps.** v1's riser-triangle `steps` stage was removed in build step 4. Any rise taller than `climb` is still an edge in `edges.geojson`, not a step.

## 9. The agent's drawing contract

The canvas, the units and the groups of 9.1 to 9.3 and of sections 19 to 23 are those of the maps finished before section 25, which changes them for every new drawing: px instead of map units, area groups instead of layer groups.

### 9.1 Inputs

The agent works in a sandbox folder, `agent-in/` in the map's run folder (`<work root>/runs/<zone>/map<N>/`, section 24). The `agent-in` stage fills it with exactly these files, so what the agent can see is defined by the folder, not by trust. Large files are hardlinked, not copied: there are up to about 400 MB of texture maps per map. Symlinks are not used, since they would point outside the sandbox. Every file `agent-in` places is made read-only, so a scratch script cannot change an original in `zones/` through a hardlink. A hardlink shares the inode, so the original becomes read-only too. Every writer (`imgio` and the geojson and JSON writers) therefore writes a temporary file and renames it over the target, which works on a read-only file in a writable folder. Only `out/`, `scratch/`, `views/` and `preview/` are writable.

| file | why |
|---|---|
| `PROMPT.md` (from `tools/mapgen/agent/`) | the contract below, the same for every map |
| `view.py` (from `tools/mapgen/agent/`) | the viewer: crops of the texture map, game map and height map (9.3); replaced by `ximap.py` in section 26 |
| `frame.json`, `brief.md` | the map, its levels and height ranges, doors, exits, warnings, and the game map's measured shift against the game transform (for 245 (11, 2) px at 2048) |
| `texturemap.*`, `gamemap.webp` | what the place looks like, and the game's own map (which also names places and shops) |
| `heightmap.*` | the floor height per level; where it has no value there is no floor on that level |
| `features.geojson` | boxes and points: doors, exits, sub-areas, markers |
| `gallery/` | the style examples of 9.5, from other zones |
| `style/` (copies of `docs/style/style-sheet.md`, `docs/style/tokens.json` and `docs/style/tokens.css`, and of `assets/stencils/` from the repository root) | the drawing vocabulary |
| `exits.json` | the generated exit and passage-stub ornaments only, taken from `metadata/ornaments/<map>.json`, plus `docs/ornaments/format.md` |
| `drawing.svg`, `labels.json` | its previous work, if any |

**Amended for attempt 3: no walkable vectors.** `walkable.geojson` and `edges.geojson` stay out of `agent-in`, and so does any line or polygon made from them (except the rooms' floors, `rooms.geojson`: 22.8). What stays, file by file:
- `features.geojson` stays: its doors, zone lines, sub-areas and events are the client's RID boxes and its markers are points. None comes from the walkable area.
- `brief.md` stays, with numbers only: floor area per level, the box of each upper piece and unreached patch, positions of exits, doors and markers. Its interiors note points at the `sub_area` boxes, and it lists water only where floor touches it.
- `view.py` loses its walkable overlay. `--over steps` draws instead where the height map ends or steps by more than 1 yalm, read from the height map image.

The height map still shows where floor is, as an image: no value means no floor. That is fine. It is a picture to draw from, like the texture map, not an outline to copy. ~~`drawcheck` is unchanged and still measures the drawing against the walkable area; its error crops show the reference near each error.~~

**The agent never gets Spalose's art of the map it draws, or anything derived from it.**
- No file from `img/maps/`, no `art.png`, and no `check` output (overlay, diff, report) goes into `agent-in`.
- The one exception is the gallery (9.5): pinned crops of Spalose's art of other zones. `agent-in` leaves out every gallery spot from the target zone, and `verify` fails if one is there.
- From the ornament file, `exits.json` takes only entries whose rule starts with `exit.`. It takes no `manual` entries, no `overrides` and no `mapgen.agent` labels.
  - The attempt-1 agent placed its 10 `mapgen.agent` labels in `metadata/ornaments/245.json` by looking at the art, so build step 1 removes them. Git history keeps them.
- `brief.md` is written from the data stages only. It never includes the findings in `metadata/mapgen/<map>.json`, the Lower Jeuno facts of this spec or v1, or anything from attempt 1's report.
- ~~`drawcheck` output never mentions the art.~~
- `agent-in/MANIFEST.txt` lists every file with its hash. Criterion L11 checks two things:
  - **Copied documents** (`PROMPT.md`, `view.py`, `style/`, `format.md`, and the gallery's `gallery.json` and pairs) are pinned by their git blob hash, and must match the committed versions. These sanctioned inputs talk about the art by design, so they are not grepped, but nothing map-specific can slip into them.
  - **Files generated for the map** (`brief.md`, `exits.json`, `frame.json` without its check settings, the geojsons, the sidecars~~, and `drawcheck.*` when present~~) are grepped for `mapgen.agent`, `img/maps`, `art.png`, `Spalose` and the word "art" (whole word, any case). Any hit fails. "Whole word" counts `_` as part of a word, so a key like `art_style` would not match; that is why `agent-in` drops `params.art_style` and the other check settings from its copy of `frame.json`.

**Helper scripts.** The agent may write and run its own throwaway scripts inside `agent-in/scratch/`, for example to measure where a step in the height map runs, or to write the SVG from coordinates it chose. It must not turn the height map into outlines wholesale (amended for attempt 3). It writes nothing anywhere else except its outputs in `agent-in/out/`.

### 9.2 What it draws

The agent writes `drawing.svg` and `labels.json` into `agent-in/out/`. `agent-out` copies them to `zones/<zone>/map<N>/` ~~once `drawcheck` passes~~.

`drawing.svg` uses `viewBox="0 0 512 512"` in map units. It holds these top-level groups, in this order, each with a fixed id:

| group | contents |
|---|---|
| `floor-L0`, `floor-L1`, ... | the walkable floor per level, simplified: filled paths with `rm-f-floor_built` or `rm-f-floor_field` |
| `water` | water the map shows (`rm-f-water`, `rm-f-water_city`) |
| `context` | faint context outside the walkable area: neighbouring roads, the gate houses (`rm-f-*` at the opacities the style sheet gives) |
| `interiors` | shop interiors as faint outlines (v1 Q5 stands) |
| `buildings` | empty since 2026-12-17 (section 18) |
| `walls` | the edges of the floor: `rm-m-wall_built` in towns and dungeons; `rm-m-wall` (natural edges, wobbled later by `compose`) and `rm-m-water_edge` in fields |
| `walls-hidden` | level-0 edges under upper floors, dashed |
| `doors` | empty since 2026-12-17 (section 18): an opening in `walls` or in the room's outline stands for the door, and the decorator puts a symbol in it (section 29); exits are left open |
| `decorations` | empty (section 18) |

Amended 2026-12-15 (section 20): there is no `stairs` group. Stairs are the decorator's; a `stairs` group, an `rm-m-step` line or the `stairs` stencil in `drawing.svg` is a structure error.

**Order of work.** This is the order PROMPT.md asks for~~, and the order `drawcheck` reports in~~:

1. Level-0 floor.
2. Upper floors.
3. Walls, with the hidden walls under upper floors.
4. Doors and exits.
5. Interiors, buildings and context.
6. Water.
7. Decorations.
8. Labels.

Stairs left this list on 2026-12-15: the decorator draws them (section 20).

**Simplification.** This is the point of v2. ~~It is also the reference `drawcheck` measures against (9.3).~~
- Walls are drawn as a cartographer would rule them: straight runs, clean corners, one line where the data has a ragged band.
- In towns and dungeons, runs within 10° of the street's main axes are drawn on those axes.
- A nook or bump may be left out when it is under 1.5 yalm deep or under 2 yalm wide.
- Holes in the floor under 9 yalm² (posts, planters, kerbs, railing bases) are not walls and are left out.
- Fields keep the natural shape, with nooks under 1.5 yalm smoothed.

**Labels.**
- `labels.json` holds ornament entries in the existing format, without `source`, as in v1 8.2. `compose` writes them into the `generated` section of `metadata/ornaments/<map>.json` with the rule `mapgen.agent`.
- A label's text must come from a file in `agent-in`: a name printed on `gamemap.webp` (the client map names 245's shops, squares and bridges), a zone name, or a name in the brief. Each entry says where in a `note`: for example `"note": "gamemap: printed at (248, 330)"`.
- The agent does not repeat the exit labels in `exits.json`. It may set `leader`, and `compose` draws leaders. A leader is optional (2026-12-17); one that is drawn ends on floor (section 19).

**What it must not do:**
- read any file outside `agent-in/`;
- embed raster images or fonts;
- use colours, widths or filters outside `tokens.css`;
- invent stencils;
- draw shading, the grid or labels into the SVG (`compose` does those);
- draw a floor where the data has none, except as `context`;
- draw stairs (section 20);
- write a label whose name it cannot point to in `agent-in`;
- write anything other than its outputs and its scratch files.

**Amended for attempt 3.**
- **The game map is the composition to follow.** What it shows, stresses and leaves out, the agent follows. The result keeps its hand-drawn look. Height shading (by `compose`) and extra lines go on top where they make the place clearer: levels, hidden walls under bridges (and the decorator's stairs). It is not a technical drawing.
- **Town walls are fitted straight lines.** A street wall is one long line fitted to its edge, not a simplified trace. At least half of the wall length should be in straight runs of 8 yalm or more ~~(`drawcheck` warning `long walls`)~~.
- **Sunken channels have walls.** Where the floor drops into a channel or court, its walls are drawn as their own long lines.
- **Hidden walls under bridges.** The street edge under every upper floor is drawn all the way across in `walls-hidden` ~~(`drawcheck` warning `crossings`, from the L7 measure)~~.
- **Thin buildings are walls** (blocks in `buildings` until 2026-12-17). A building with less than 2 yalm of floor round it is one line in `walls`, not two walls with floor between.

**Amended for attempt 4** (the attempt-3 report's ranked fixes; the rules of attempt 3 stand).
- **Crossbars and channels.** The brief marks each upper piece that crosses the street (`structure.overlaps`, kind `crossing`). The agent draws such a piece as a plain bar in `floor-L1`, square to the street. Each of a sunken channel's two long walls is one line end to end; under a bar it goes on in `walls-hidden` instead of breaking.
- **Bridges and approaches in `context`.** What the game map draws outside the walkable floor (a bridge, an approach beyond an exit) goes faintly in `context`, in the game map's shape. The brief's unreached-floor warnings say so.
- **Floor behind doors.** The brief lists level-0 pieces other than the largest, of at least 20 map units², that a door box touches (within 1 yalm): back passages and yards. They go faintly in `interiors`, not in `floor-L0`, unless the game map draws them as street. ~~`drawcheck` counts closed shapes in `interiors` as covering level 0.~~
- **Labels on what they name.** Shop markers stand where the shopkeeper is. A shop's label is anchored on the shop as drawn. `drawcheck` warned (`label anchor`) when an anchor was more than 2 yalm from drawn floor, `interiors` or `buildings`, until labels became the decorator's alone (2026-12-17, 9.3).

### 9.3 Seeing the map, and `drawcheck`

**Removed 2026-12-19** (tooling plan, P2): `drawcheck` is gone. The viewer part stays; the rest of this section is kept for the record.

**The viewer** (replaced by `ximap`, section 26). A model's image input shrinks an 8192-px texture map to about 1.5k px, which throws away the detail the render pays for. So the agent works region by region:

- `python agent-in/view.py <source> <u0> <v0> <size> [--level k] [--over steps,drawing]` writes a crop of at most 1024 px to `agent-in/views/`.
  - `<source>` is `texture`, `gamemap`, `height` or `preview`.
  - The crop has map-unit ticks on its border, and can overlay the height steps (attempt 3: the walkable outline is gone) and the agent's current drawing.
  - For `gamemap`, `--shifted` applies the measured shift from the brief, to a quarter of a map unit, so the game map lines up with the data. It refuses when no shift stands out. Walls and label anchors are taken from the shifted view, never from the raw one.
- PROMPT.md asks for a pass over the map in tiles of 64 map units, then closer views where needed.

~~**`drawcheck`.** `python -m tools.mapgen drawcheck <map>` checks `agent-in/out/drawing.svg` against the data. It writes `agent-in/drawcheck.json` and a short `drawcheck.md`, with a viewer crop for every error location.~~

There are no pictures of the art and no art-based numbers. **Errors** stop `agent-out` and `compose`; amended 2026-12-17, the coordinator then reruns the cartographer or accepts the attempt (22.7). **Warnings** go to the report.

~~Amended 2026-12-17: labels are the decorator's alone. `drawcheck` reads no `labels.json` and has no `labels` or `label anchor` row; the label rules are `decorcheck`'s (section 19).~~

**Structure (errors):**
- The SVG parses, and has only the groups of 9.2, in that order.
- Ids are unique.
- No `<image>`, `<foreignObject>`, script or external reference.
- Every class is in `tokens.css`; every `<use>` names a token stencil.
- No stairs: no `stairs` group, no `rm-m-step` line, no `stairs` stencil (section 20).

**Geometry.** The drawing is compared per level with the walkable area of kind `walkable` in `walkable.geojson`. That area comes from the bake; `interior` and `unreached` features are not counted. Walls (`walls` and `walls-hidden`) are sampled every 0.5 map units. Tolerances are in yalm, converted with the frame's `s`.

Two shapes are derived from the walkable area, so a simplified drawing passes and a trace is not required:
- the **core**: the walkable area eroded by 0.5 yalm;
- the **reference outline**: the walkable area closed at 1.5 yalm, with holes under 9 yalm² filled. These are the same nook and post rules the agent is given in 9.2.

| check | measure | error when |
|---|---|---|
| coverage | share of the core (per level) inside the drawn floor of that level | under 0.97 |
| spill | drawn floor outside the reference outline and walkable area grown by 1.0 yalm, as a share of drawn floor | over 0.02 |
| no roofs | largest connected piece of that spill | over 4 yalm² |
| walls on the edge | distance from sampled wall points (`walls` and `walls-hidden`) to the walkable boundary | p95 over 1.0 yalm or max over 2.5 yalm |
| edge covered | distance from the reference outline to the nearest drawn wall or exit gap | p95 over 2.0 yalm (1.5 until section 22) |
| exits | every zone-line box touches drawn floor, with no wall across it: no wall run over 1 yalm inside the box within 45° of square to the exit's direction | any fails |
| doors | no wall runs through a door's box for more than 0.5 yalm (section 18); a room outline in `interiors` across a door is a warning, and one open only at doors counts as closed (section 29) | any fails |
| markers | hand-placed home points, waypoints and survival guides inside drawn floor (0.5 yalm slack) | any fails |
| levels | level-0 walls inside a drawn upper floor (inset 0.1 yalm, so the upper floor's own edges do not count) are in `walls-hidden`, not `walls` | any over 1 yalm long |
| over-detail | wall vertices per 100 yalm of wall, and the share of wall segments shorter than 1 yalm | warning over 40 per 100 yalm, or over 10% |
| rooms | each sub-area's reached floor (eroded by 0.5 yalm) at least 85% inside closed `interiors` shapes; at most 10% of the `interiors` area off every room and level-0 floor grown by 1 yalm (section 17) | any fails |

~~**Calibration (build step 2, 245).** `python -m tools.mapgen.tests.calibrate 245` runs drawcheck on a scripted simplified drawing (`tools/mapgen/tests/scripted.py`: reference outline, Douglas-Peucker, runs within 10° of the main axis snapped onto it, walls less the exit and door gaps) and on broken variants. Its report is `calib/report.md` in 245's run folder. The table above holds the calibrated values; two changed from the first guesses:~~
- **spill grow 0.75 → 1.0 yalm.** A drawing simplified at 1.0 yalm left a 5.0 yalm² spill piece on a narrow level-1 crossbar at 0.75, failing "no roofs". At 1.0 the piece is 1.35 yalm².
- **levels: inset 0.5 → 0.1 yalm, limit 2 → 1 yalm.** 245's crossbars are about 2.3 yalm across, so a 0.5-yalm inset left no room for a wall under them to show. The case is tested on a synthetic map; 245's data has only 1.1 yalm of level-0 edge under level 1.

The scripted drawings pass from Douglas-Peucker 0.25 to 1.5 yalm (walls on the edge p95 0.15 to 0.82, edge covered p95 0.15 to 0.95, core coverage at least 0.974). They fail at 2.0 yalm (walls p95 1.006) and at a uniform shift of 1 yalm (walls p95 1.03, level-1 coverage 0.89). Dropping level 1, a 4×4-yalm roof and a wall across an exit each fail their check. The raw trace passes the geometry and warns as over-detail (239 vertices per 100 yalm, 93% short segments). Attempt 1's edges measure 265 and 93% with the same code, as section 13 says.

The over-detail limits (40 vertices per 100 yalm, 10% of segments under 1 yalm) are L12's targets and stay warnings. Douglas-Peucker alone reaches 16 to 18 vertices per 100 yalm but keeps 11% to 16% short segments, so meeting L12 takes ruling beyond it: dropping the short jogs the nook rule (9.2) allows.

**The agent's loop**, without the art:
1. Draw, region by region, from viewer crops.
2. ~~Run `drawcheck` and fix every error.~~
3. Run `compose --preview` (section 11). Look at the preview crops beside the texture map and game map crops of the same region.
4. Revise.

It stops after 3 rounds or when a round changes nothing.

~~Amended for attempt 4: `drawcheck` writes a crop for every finding with a place, warnings included (`views/drawcheck/e00-*.png` for errors, `w00-*.png` for warnings), so a `crossings` warning comes with a picture.~~

**As built (build step 6).**
- **`refs`** also writes `gamemap.webp` at the client map's own size (512 px for 245) with a sidecar whose `shift` is the measured offset: (11, 2) px at 2048 for 245, (2.75, 0.5) map units. It is measured against the client map only, never the art. A viewer lines the game map up with the data by sampling it at (u + dx, v + dy): a feature at (u, v) in the data shows there on the game map.
  - Amended 2026-12-17: `refs.game_map_shift` is the one place that measures it. It tries every offset within 4 map units in steps of 0.25 and takes the one at which the game map is darkest along the walkable edge, against its surroundings. Before, it fitted the edge of the floor's colour fill, which also takes in labels, icons and parchment: 1.5 map units off both ways on 230, and at the search limit on 245.
  - The shift is null when none stands out: the lines along the edge are less than 7 of 255 grey levels darker than their surroundings, the best offset is at the search limit, or a half of the map (west, east, north, south) finds one more than 1 map unit away. The brief then says so and sends the agent to the texture and height maps for positions, `view.py --shifted` refuses, and `zoom` and `drawsheet` caption the unshifted map. Measured on six maps, the floor's own map fits at 8.8 to 24.7, and another or a moved map's floor at 5.4 at most.
  - `check` measures it with the same function for its client map row (G2, reported, not gated), and says when `gamemap.json` holds another value: then run `refs` and `brief` again.
- **`brief`** is a stage after `refs`. It writes `brief.md` from `frame.json`, the geojsons, the height map and game map sidecars and the geometry summary: the map's kind and scale, levels with heights, upper-level pieces over 2 map units², exits with their destinations, doors, markers, warnings (unreached floor over 20 map units², water, interiors) and the game map's shift. It reads no findings, no art and no check output.
- **`agent-in`** (`sandbox.py`) places the files of the table above. The copied documents and `style/stencils/` are pinned: `MANIFEST.txt` gives each one's git blob, and `agent-in` stops if a blob is not the committed version (commit first). The previous `drawing.svg` is copied read-only into the folder's root; the agent copies them into `out/` to revise them.
  - Files are read-only and `style/` is not writable. The root itself stays writable, ~~because `drawcheck` writes `drawcheck.json` and `drawcheck.md` there~~; `verify` flags any other file the agent leaves outside its four folders.
  - `agent-in` refuses to replace a sandbox whose `out/` holds work, unless `--force`.
  - `verify` (criterion L11) rechecks every manifest hash and pin, looks for art files anywhere in the sandbox (`art.*`, anything under `img/maps`), and greps the generated text files ~~and `drawcheck.*`~~. On 245 it finds nothing.
- ~~**`agent-out`** runs `drawcheck` and `verify`; with no errors it copies `out/drawing.svg` to `zones/` by rename. With errors it copies nothing and records the failure for the coordinator (22.7).~~
- **`view.py`** needs numpy and Pillow, and `rsvg-convert` for `--over drawing`. `--level full` shows `texturemap.full`. A crop is shown at its source resolution up to 1024 px, and enlarged to at least 512 px; the texture map of 245 (16 px per map unit) gives 1024 px for a 64-unit tile. `view.py zoom <u0> <v0> <size>` (or `<u0> <v0> <u1> <v1>`) puts every image of the sandbox for one box in one picture: the texture map of each layer, the drawing (and decor) over one of them, the height map of each layer and the shifted game map, each a panel in the same frame with its own ruler, at most 1024 px.
- **PROMPT.md** asks the agent for `out/notes.md`: what it was unsure of and the scripts it wrote in `scratch/`.
- **Not built:** the R0 fallback picture of section 7 (`agent-in` gets R0 where the texture map has holes). 245's texture map has none, so nothing calls for it yet.

### 9.5 The gallery (attempt 3)

`docs/mapgen/gallery/` holds 8 to 12 curated pairs. Each is a height map crop (lighter is higher, dark lines where the floor ends or steps by more than 1 yalm) beside Spalose's art at the same spot, with a one-line caption saying what the simplification is: straight street walls, a plaza, a stairwell, a bridge, a raised walkway, a building block, a natural edge, a water edge. `gallery.json` lists the spots (map key, centre and size in map units, caption). `python -m tools.mapgen gallery` builds them from the zones that have both data and art. The art crop is taken at the art's measured offset, or at a spot's own `art_shift` where a map's art is drawn off the data.

- Committed: `gallery.json`, each pair as `<map>-<id>.webp`, and `contact.webp` with every pair and caption. The height map is our measurement (Q5), and the art is the project's.
- Not committed: `<map>-<id>.texture.png`, the same pair with the texture map crop in front. It is a Square Enix render, so it stays in the work root's `cache/gallery/`. `agent-in` copies it when it exists.
- **Never from the target zone.** `agent-in` copies `gallery.json` and the pairs and triples of every spot whose zone is not the one being drawn. `verify` fails on a gallery file whose name starts with the target zone. For 245 there are no 245 spots at all: the first gallery uses 230, 235 and 100.

Amended for attempt 4: the gallery grows to 11 spots, adding a terrace with fanned steps and a row of market stalls from 235. Zones 236, 244 and 246 were built for it, but Spalose's art for them is drawn at another scale and place than the data (its Port Jeuno docks are much narrower than the data's and sit further east), so a crop at the same spot does not show the same place. They give no spots. A crossbar over a sunken channel has no aligned example in the zones built so far.

## 10. Height shading

`compose` draws the shading from the height rasters (section 5). The agent does not draw it, and cannot override it (Q4). There are two parts, tone and hillshade, in the `shading` layer, both clipped to the agent's drawn floor of the matching level.

### 1. Tone by height

Each floor is tinted from dark to light as height rises, over the map's walkable height range: the 5th to 95th percentile, all levels together.

- **Towns and dungeons.** Tone regions are built from the drawn floor, so levels joined by stairs do not merge into one region:
  1. Close gaps narrower than 2 yalm between the agent's walls. This may also close a door or exit gap, which only affects tone. The closing works on a copy: it never writes back into the walls or doors.
  2. Subtract the walls, buffered by 0.25 yalm, and the flights of `decor.svg` (section 20), each clipped to the drawn floor first. A flight's shape is its treads widened to meet.
  3. The connected parts that are left are the regions.

  Each region gets one flat tone, from its median height, quantised to 5 bands. The tone edges are then the agent's ruled walls, not the raw collision. Each flight gets a linear tone ramp along its climb (square to its treads), between the tones of the regions on either side. When a flight touches one region or more than two, the ramp's end tones come from the height raster at the stair's two ends instead. A region whose height spread still covers more than one band (a long ramp, a sloping square) uses isobands inside it.
- **Fields.** Isobands with 12 bands, simplified to 0.5 yalm, read as a smooth gradient.
- **Colours.**
  - `shading.height.high` is about white, so under multiply the highest floor is left untinted.
  - `shading.height.low` is a dark warm brown near the ink shadow.
  - The strength comes from `shading.height.opacity`.
  - Section 23 ties the plain colour to the main floor instead of the highest.

### 2. No drop shadow

Removed on 2026-12-17, the owner's decision: the tone alone tells levels apart. It had been drawn under steep falls with no wall and natural edges in fields. A map composed with it loses it when it is composed again.

### 3. Hillshade

Fields only, as the style sheet has it now.

### New tokens

These go in `docs/style/tokens.json`. Their values are first guesses, to tune on 245, and Spalose is asked about them:
- `shading.height` {`low`, `high` (about `#ffffff`), `bands_town` 5, `bands_field` 12, `opacity` 0.35}.

This changes the style sheet's rule that towns are flat. Spalose's Lower Jeuno predates his height details, so it looks flat, while his later maps do not. The change is flagged to Spalose in `docs/style/README.md`, as Q12 was in v1.

### Tests

- Two terraces split by a drawn wall: the higher one renders lighter, and the tone edge lies on the drawn wall.
- Two terraces joined only by a flight: two flat tones and a ramp on the flight, with no isoband edge.
- A flat map gets one band.
- A steep fall gets no drop shadow.

**As built (build step 5).** `compose.py` follows the rules above, with these details:
- **Layer order.** The floor fill is opaque, so a multiplied layer under `terrain` would never show. `shading` moved to just above `terrain` in `tokens.json`; the change is flagged to Spalose with the new tokens.
- **Closing gaps** joins each wall end to the nearest other wall, or to the drawn floor's edge, when it is under 2 yalm away. A morphological closing does not bridge two walls that end in line, which is the usual door gap.
- **Regions** are grown back by the 0.25-yalm wall strip, clipped to the floor, and painted lightest first, so the tone edge falls on the wall's centre line under the stroke. Upper levels are painted after lower ones and cover them.
- **A flat map** (5th and 95th percentile under 0.001 yalm apart) is all in the top band, so it is untinted.
- **Clean shapes.** One path per level and tone step; a region's lighter isobands, which its flat tone covers, are left out, and a flight whose two ends have one tone joins that shape.
  - Heights within 0.75 yalm of a drawn wall are left out. They and the holes in the height map take the nearest height left in the region, so a tone edge beside a wall falls on its line.
  - Inside a region a patch under 40 yalm² takes the tone beside it (on 230 and 245 the scraps reach 31, the one real patch 1,095). Edges that follow no wall are simplified to 0.5 yalm.
- **Low raises are never shaded** (the owner's rule: kerbs, counters, benches, crates). A patch of one band takes the band of a larger patch it touches when their median heights differ by under 1 yalm. A patch with such neighbours both above and below is part of a climb and keeps its band.
- **Rooms** (`interiors`) get no tone from the lowest level; an upper floor over a room keeps its own.
- **Tests** (`tests/test_compose.py`) run the cases above on hand-made `drawing.svg` files for a synthetic map, plus the layer contract, the hide hook, G10, the labels and the preview.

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
| `buildings`, `doors` | `buildings.gen.blocks`, `buildings.gen.doors` |
| `decorations` | `decorations.gen.stencils` |

`decor.svg`'s groups (sections 19, 20) go above them: `landmarks` to `buildings.gen.landmarks`, `decorations` to `decorations.gen.decor`, `stairs` to `steps.gen.stairs`, `doors` to `buildings.gen.doors`. Each flight is also shaded as a slope (10.1).

Then:
- the shading of section 10 goes into `shading.gen`;
- natural `rm-m-wall` lines get the token wobble in fields (v1's deterministic wobble, seeded by zone, map and element id);
- labels are drawn with leaders and `\n` line breaks (attempt-1 problem 5);
- the grid uses the ornament defaults.

The `.art` copy-through and the hide hook are kept from v1 9.4, unchanged, and so is the G10 test. They now read the previous `zones/<zone>/map<N>/map.svg`.

**Preview.** `compose --preview <map>` is what the agent runs.
- It reads `agent-in/out/` and the files in `agent-in`.
- It writes only `agent-in/preview/map.png`, and the viewer's `preview` source reads it.
- It skips the `.art` copy-through and the hide hook, since those are people's hand work.
- It never writes to `zones/` or `metadata/`.

**As built (build step 5).**
- The `.gen` groups are those of the table: `paper.gen.fill`; `terrain.gen.walkable-L<k>`, `.context`; `shading.gen.tone`, `.hillshade`; `water.gen.fill`, `.edge`; `walls.gen.L<k>`, `.hidden`, `.interiors`; `steps.gen.stairs`; `buildings.gen.blocks`, `.doors`; `decorations.gen.stencils`. v1's `paper.gen.edge`, `shading.gen.render`, `steps.gen.steps` and `buildings.gen.bridges` are gone; `check` reads the contract from `compose.GEN_GROUPS`.
- A wall goes to the level whose drawn floor (grown by 0.5 yalm) holds most of it and whose edge is nearest. Stroke-only water shapes go to `water.gen.edge`. Hidden walls are dashed by their group. Shapes the agent left without an id get `<group>.<n>`, so the hide hook can name them.
- ~~`compose` refuses a drawing with `drawcheck` structure errors. Geometry errors are `agent-out`'s gate.~~
- A map with no `drawing.svg` is skipped, so `all` and `regress` still run on every map; `check` then reports no `map.svg` and passes its SVG gate.
- `map.png` is rendered at the frame's grid beside `map.svg` and ignored by git. The preview is rendered at 4096 px, or the height grid if larger.
- Labels: `\n` always breaks a line, then each line wraps at `wrap`. A leader runs from the anchor through its `points` to the side of the text block (`attach`, or the nearest side), straight, as an elbow (level into the text) or as a curve, with the `start` mark. The agent's labels go into the ornament file's `generated` section without their `note`; with no ornament file they are drawn only.
- The run's facts (what was carried over, dangling hidden ids, tone regions, ramps, shapes) go to `compose/compose.json` in the map's run folder (`preview.json` for a preview).

## 12. What happens to the attempt-1 tooling

**Kept.** These stay as they are or nearly:
- `frame`, `collision`, `bake` and `recast/`, `reach`, `features`, `refs`, `render` (R0 as a debug view, and the texture fallback);
- `params`, `bundle`, `structure`, `regress`, `THIRD_PARTY.md`;
- the exit ornaments and the ornament file mechanics;
- from `draw.py`: the wobble, label and stencil helpers, now used by `compose`;
- from `assemble.py`: `carry_over`, `apply_hidden`, `merge_patch`, `layer_ids` and `GEN_GROUPS`, now in `compose`.

**Changed:**
- `walkable`: no default line classes; it writes the geojson to `zones/`.
- `heights`: 8-bit WebP per level through `imgio`, only for levels with floor.
- `check`: section 13. It imports the layer contract from `compose` and drops its `stylecheck` path.
- `PROMPT.md`: rewritten for 9.
- The bundle: caches only.

**Added:** `imgio`, `texture` (with `mmb.py`), a stair finder (removed again in section 20), `brief`, `agent-in` and `agent-out`, `agent/view.py`, `drawcheck`, `compose` (with `--preview`), `zones/README.md`.

**Removed**, in this order, so nothing breaks in between:
1. `check.py`'s imports of `assemble.GEN_GROUPS` and `layer_ids`, and its G10 and `stylecheck` paths, move to `compose` first (build step 5).
2. Then go:
   - the drawing half of `assemble.py` (fills, edges, candidates, steps, stencils from a style file);
   - `candidates.py` and the classes and candidate brief;
   - `stylecheck.py`, `agent/style.schema.json`, `agent/classes.json`;
   - `metadata/mapgen/245.style.json`.
3. `steps.py` goes only after the stair finder passes its 245 test. Done in build step 4.

Their tests go with them; the tests of kept code stay.

The attempt-1 agent's 10 `mapgen.agent` labels are removed from `metadata/ornaments/245.json` in build step 1 (9.1). The findings in `metadata/mapgen/245.json` stay where they are, for people and for `check`, and never go into `agent-in`.

## 13. Check and success criteria for Lower Jeuno attempt 2

`check` reads the data, `map.svg` and Spalose's art. Spalose's art is used only here and in review. It writes to the work root only. It reports:

- ~~**The drawing against the data**: the `drawcheck` numbers.~~
- **The drawing against the art**: the edge metric of v1 10.1 over the agent's `walls`, and the IoU of the floor.
  - The art's offset is measured once, as the best shift of the drawn walls against the art's wall mask. It counts as **consistent** when the best shifts of the four quadrants of the map agree within ±3 px.
  - Amended for attempt 3: a quadrant counts only if it holds at least 10% of the drawn wall pixels and its best shift is inside the search range. A shift at the limit (±16 px) means no fit was found, only the edge of the search. At least two quadrants must count.
  - When it is consistent, the metric is judged at that offset, and the zero-shift numbers are reported beside it.
- **The game map against the data**: the shift `refs` measures from its lines, reported only (v1 step 1).
- **Containment, structure, interiors**: as v1.
- **Height order**: for every pair of drawn floor regions that touch across a wall with Δh over `climb`, the luminance of each in `map.png`. It is sampled 2 yalm from the shared edge.
- **Simplicity**: wall vertices per 100 yalm, the share of wall segments shorter than 1 yalm, and in towns the share of wall length within 2° of the two main axes. It is computed by the same code on the drawing and on attempt 1's `edges.geojson`. Attempt 1 had 265 vertices per 100 yalm, and 93% of its segments were shorter than 1 yalm.

| # | criterion | pass |
|---|---|---|
| L1 | walls on the art's walls, at the art's offset when consistent | within 4 px ≥ 0.60, p90 ≤ 8 px, beyond 24 px ≤ 0.05 |
| L2 | ~~drawing true to the data~~ | ~~every `drawcheck` geometry check passes (9.3)~~ |
| L3 | exits reached | the zone lines toward 110, 244 and 246 touch drawn floor (data and drawing) |
| L4 | known points inside | `homepoint_1`, `homepoint_2`, `protowaypoint` in drawn floor |
| L5 | no roofs | no spill piece over 4 yalm²; the reviewer finds no roof |
| L6 | interiors | 13 sub-area bakes reach floor; interiors drawn faint, not as street |
| L7 | crossings read as crossings | each level-1 crossbar drawn in `floor-L1` with the street edge under it in `walls-hidden`; the reviewer agrees they read as bands across the street |
| L8 | ~~stairs~~ | ~~the decorator's flights pass `decorcheck`'s stairs check (section 20); the stairwells (the Upper Jeuno exit and the flights down to the sunken middle) are drawn as stairs; the reviewer finds no stairwell missed or invented~~ |
| L9 | height reads | for each pair: lighter when the two are in different bands, otherwise not darker; the reviewer sees the walkway and crossbars lighter than the sunken middle |
| L10 | hand work survives | the G10 unit test, and a run on 245 with a test path in `buildings.art` |
| L11 | the agent never saw the art of its own map | `agent-in/MANIFEST.txt` has no art file outside the pinned gallery, no gallery file from the target zone, no `walkable.geojson` or `edges.geojson`, the copied documents match their pinned hashes, and the grep of the generated files (9.1) finds nothing |
| L12 | simpler than attempt 1 | at most 40 wall vertices per 100 yalm and at most 10% of segments under 1 yalm; in towns at least 60% of wall length within 2° of the main axes; L1 and L2 holding |
| L13 | human review | the owner (and Spalose if available) fills the checklist |

The runtime target is under 10 minutes on one machine for the data stages of 245, the texture render included.

L1 may miss and the run still be useful. The report must then name the regions that cause the miss. A miss on L2 is never acceptable: the drawing must stay on the data.

**As built (build step 7).** `tools/mapgen/criteria.py` measures L1 to L9, L11 and L12 for any `drawing.svg` in `zones/`, and `check` adds them to its report. The rules that needed a choice:

- **L1.** The quadrants split the drawn wall pixels at their median x and y. The check names the grid squares whose walls carry the most length beyond 4 px.
- **L7.** The crossing piece is shrunk by 0.25 yalm before the street edge under it is taken, because the bar's own sides run along street edges. That edge counts as hidden within 1 yalm of `walls-hidden`.
- **L9.** Tone regions turned out to be the wrong unit. On 245 the street is one region whose median height hides the sunken middle, and the level-1 pieces are too small to sample. So L9 samples along each drawn wall every yalm instead, 1 yalm to each side, on the level `map.png` shows there. Where the rise is over `climb`, each side's luminance is read 2 yalm out on the same terrace (w + 1 yalm while there was a drop shadow of width w). Points on terraces narrower than that are read at the terrace's far side and counted apart. A wall passes when 80% of its points are in order.
  - Amended for attempt 4: a narrow terrace is read at its centre, half way to its far side, because its far side is often the next wall's ink. Pixels within 1 yalm of any drawn line (walls, hidden walls, treads) are left out of every reading; a point with nothing left is skipped.
- **L10.** This is a scripted run, recorded in the attempt-2 report.

`drawcheck` now places a `<use>` at x, y plus the stencil's anchor, then applies its rotate and translate. Before, it read x, y alone, and the agent's correct door stencils went uncounted. The result was in `docs/mapgen/reports/245-attempt-2.md` (in the history since section 24).

## 14. Build order

Each step ends with something that runs, is tested and is looked at. The riskiest question comes first: can a freehand drawing stay on the data without being a trace?

1. **Zones layout and image formats.**
   - `zones/README.md`, the `.gitignore` rules, and `imgio.py` with round-trip tests: lossless WebP with `exact`, gray as RGBA, height min and max per level, tiling at 16384 and above, windowed reads.
   - `frame`, `walkable`, `features` and `heights` write to `zones/245/map1/`.
   - The attempt-1 `mapgen.agent` labels leave `metadata/ornaments/245.json`.
   - Regress still passes, since the geometry is unchanged.
2. **`drawcheck` calibration, and the MMB probe.**
   - `drawcheck` with its tests, run on 245 against a scripted simplified drawing (closing, Douglas-Peucker, axis snap). The scripted drawing is a test fixture for calibrating the tolerances, never the agent's drawing.
   - The simplicity measures of section 13.
   - The MMB probe of section 7 runs in the same step, since it is the other gate.
3. **Texture map.** `texture` renders per level at `G_t`, with sub-areas and the depth raster, or the fallback of section 7. Look at the stairwells, crossbars and railings.
4. **Stairs.** A stair finder on colour and depth, with its synthetic tests and the 245 tests. `steps.py` goes once they pass. (The finder went again in step 12, section 20.)
5. **Compose and shading.**
   - `compose` and `compose --preview`, with the v1 hand-work code and the layer contract moved in.
   - Height tone, with the new tokens flagged to Spalose.
   - Leaders and `\n` in labels.
   - Tested on a hand-made `drawing.svg` for a synthetic map.
   - `assemble`'s drawing half, `candidates` and `stylecheck` go, in the order of section 12.
6. **Agent contract.** `PROMPT.md` v2, `view.py`, `agent-in` and `agent-out` with the manifest and the grep, and `brief`.
7. **Lower Jeuno attempt 2.** A fresh agent given only `agent-in`, then `drawcheck`, `compose`, `check`, and the report against section 13. `map.svg` is not committed until the owner has reviewed it.
8. **Lower Jeuno attempt 3.** The amendments of sections 0, 9.1, 9.2, 9.5, 10.2 and 13, then a fresh agent as in step 7, with the report against section 13 beside attempt 2.
9. **Lower Jeuno attempt 4.** The attempt-4 amendments of sections 9.2, 9.3, 9.5 and 13, then a fresh agent as in step 7, with the report against section 13 beside attempt 3.
10. **Extraction (section 16).** The `extract` tools and `trim.json` replay, then a fresh agent trims 245 from the tools and `agent/EXTRACT.md` only. Report: `docs/mapgen/reports/245-extract-1.md` (now outside git, section 24). The owner reviews before the drawing step changes.
11. **Walkable drawing (section 17).** The changes of section 17, then a fresh agent draws the walkable areas of 245 from the extracted layers. Report: `docs/mapgen/reports/245-draw-1.md`, with a review sheet in `build/mapgen/245/draw1/` (both now outside git, section 24). The owner reviews before step 5 (landmarks, labels).
12. **Stairs to the decorator (section 20).** The stair finder and its outputs go; drawcheck refuses stairs; decorcheck checks the decorator's flights; then 245's drawing loses its stairs group and a fresh decorator pass draws them. Report: `docs/mapgen/reports/245-decor-3.md`, with a review sheet in `build/mapgen/245/decor3/` (both now outside git, section 24).

## 15. Open questions (decided)

The owner accepted every default below on 2026-12-14, including `map1/` for one-map zones (Q7). They are decisions now.

| # | question | decision |
|---|---|---|
| Q1 | Is the texture map (and the decoded game map) committed? | No. Both are renders of Square Enix data: generated into `zones/`, ignored by git, rebuilt from the DATs. |
| Q2 | Should large binaries in `zones/` use Git LFS? The repo is already 4.1 GB without it. | No LFS for now. The only committed images are the height maps: 8-bit WebP at the height grid, 2048² at scale 3-4, 4096² at scale 2 and 8192² at scale 1, mostly nodata in towns. Measure on 245 in step 1. Revisit if `zones/` passes 50 MB, or any one file passes 5 MB. |
| Q3 | Where does the shipped SVG live? | `zones/<zone>/map<N>/map.svg`. `img/svg/` is dropped before anything is committed there. |
| Q4 | Who draws the shading: the agent or `compose`? | `compose`, from the height maps by fixed rules. It is the same on every run, and it cannot drift. |
| Q5 | Are the height maps committed? They are measured from Square Enix collision, but they are our measurements, not their art. | Yes, as data, like the walkable shapes the SVG already ships. |
| Q6 | Are the `drawcheck` tolerances (9.3) right? | Calibrated in build step 2 on 245 with a scripted simplified drawing (9.3); the review of attempt 2 settles them. |
| Q7 | One-map zones: `map1/` or the zone root? The owner's example put `map.svg` at the zone root. | `map1/` always, so no tool branches. |
| Q8 | No GPU or EGL on the build machine? | `texture` fails with a clear message. EGL works on the current build machine; OSMesa is not installed, and is added only if needed. |
| Q9 | Stair false positives: striped paving or railings inside walkable floor. Is the agent's confirmation enough, or should the brief drop low-score regions? | The agent confirms each region, and the brief lists all of them with scores and signal. Revisit after attempt 2's stair review. Superseded by section 20: the decorator finds the stairs. |
| Q10 | Height tone across the zone or per map? | Per map, over its own walkable range, so each map uses the full scale. |
| Q11 | May the agent run its own helper scripts? | Yes, inside `agent-in/scratch/` only, and it names them in its notes. |
| Q12 | Does furniture (the title banner, the compass) come from the agent? | No. It comes from the ornament defaults or from people. PROMPT.md says so. |
| Q13 | Where does the drop shadow apply? | Nowhere: the owner removed it on 2026-12-17 (section 10.2). |
| Q14 | Where do label names come from? | Text printed on the game map (the client map of 245 names its shops, squares and bridges), zone names, and names in the brief. The agent notes the source of each. A data source for names, such as NPC and shop names from the client's own files, is a later addition. Until then, people add what the game map does not name. |
| Q15 | What happens to attempt 1's art-derived labels and findings? | The 10 `mapgen.agent` labels leave `metadata/ornaments/245.json` in build step 1; git history keeps them. The findings stay in `metadata/mapgen/245.json` for people and `check`, and never go into `agent-in`. |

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

## 16. Agentic extraction of the texture and height maps

Added 2026-12-15 after the owner's review of attempt 4. Missing shops, the broken Tenshodo chain, the missing fountain, the missing tower and residential arcs and the cut-short stairs come from the pictures, not the drawing agent. Part of the walkable floor is hidden from above (roofs, ceilings, box rooms, upper shops over lower shops, bridges), or cut away by the fixed cut of section 7. The pipeline becomes, in the owner's order: (1) an agent extracts the texture and height maps, (2) human review, (3) an agent draws the walkable areas, (4) review, (5) an agent adds landmarks, labels and lines, (6) review. This section is step 1 only. The drawing step is unchanged for now.

**The agent trims; tools measure.** An agent starts from a top-down view of all the visual geometry (zone and sub-area meshes, as section 7 renders them) and removes geometry until every walkable floor is visible from above. It gets tools, not an algorithm:
- `extract view <map> --layer L --kind tex|depth|cover [--box u0 v0 u1 v1]`: a render of the whole map or a crop with the current trim, with a map-unit ruler. `cover` marks the layer's target floor visible (green), hidden (red, with the hiding mesh's id) or empty (orange), bare (grey: nothing drawn over it even untrimmed, left out of every share and reported as `bare_u2`), other reached floor blue, unreached floor left visible cyan.
- `extract meshes <map> [--layer L] (--box ... | --at u v)`: the meshes over a spot, highest first, with ids, names, heights, and what the trim does to them.
- `extract cover <map>`: coverage per layer and overall, and the largest hiders.

**Visibility target.** Our own Recast bake (section 6), used here only as the target: every reached floor span of the main bake and of each sub-area bake. A span is visible in a layer when the top surface over it, or within one span of its centre, is at most 1.5 yalm above its floor (below the agent height of 2). Unreached floor is context: reported, not required.

**Layers and the trim file.** The agent decides the layers. Each layer in `zones/<zone>/map<N>/trim.json` names its target floor (selectors by bake, bake level, box and height) and its operations, each with a reason:
- `cut`: drop what is above the layer's floor surface + `above` yalm (the section 7 cut), or above a fixed height `h`, everywhere or in a box;
- `drop`: remove meshes by id, or triangles by box and height;
- `keep`: spare meshes or triangles from every drop and cut, for context the game map shows (the fountain, the tower's arcs, the full stairways).
- `scenery`: tag meshes as scenery, context that is not part of the place (245's Upper Jeuno rampart band at +122). Scenery renders like anything else, and the tag is kept for the drawing and ornament steps.
- `notfloor` (added 2026-12-20, tooling plan T8): floor the bake walked onto that is not floor: a cart, a crate, a roof ornament, a canopy top. It takes a `box`, a `source`, `ids` or `names` (the floor lying on those meshes; all given keys must hold), with `h` and `why`, and holds for the whole map, whichever layer it is in. See "Not floor" below.

**Not floor (added 2026-12-20, tooling plan T8, `tools/mapgen/notfloor.py`).** on 235 the bake reached two market-stall canopies (the reviews called them carts) and three roof diamonds (P21 to P25). They stood in the data as level 1, and no role could take them out. A `notfloor` op does:
- its spans leave `reached`, as a vehicle's do, so cover, the targets, the height ranges, the cuts' floor surface and the floor nobody walks all leave them out. `extract cover` lists each op with the floor it took out, and says when an op marks none;
- the `walkable` stage leaves them out of its pieces and rooms, and `geometry/summary.json` lists them under `notfloor`. The level height maps, compose's tone and the brief follow from that. `extract build` (so the surveyor's agent-out) reruns `walkable` and `heights` first when the ops changed (`frame.json` keeps a digest of the ops the committed files were made with); taking an op out brings the floor back;
- it changes no pixel of the layer maps (a `drop` takes the object out of the picture). Each layer height map's sidecar lists the outlines in px (`notfloor`), and `measure outline`, `room` and `drops` leave them out;
- an owner's `exclude` note on a `sub_area` or a `box`, in the surveyor's or the cartographer's notes, counts as such an op. On a `sub_area` it takes the whole room, as the brief and the criteria do, and a `box` beside it only says where the room is. An `h` on a `sub_area` is ignored, and `mapgen notes` reports it: use a `box`, or a `notfloor` op with `source` and `h`. A `box` alone takes the floor inside it, at the heights `h` when given. The brief and the criteria read the same notes of both roles, but leave a `box` with an `h` to this op, as they cut at every height. A note on a `feature` (a door) does not count. A new or changed exclude note makes the replay out of date (section 24); other notes do not;
- agent-out's line for the surveyor (printed, and in its status file's history; also in a refusal) gives the reached floor the ops and notes took out, in all and each, after the cover shares;
- `extract rooms --small` lists candidates: the walkable pieces above level 0 under 20 yalm², the mesh under each, whether an op covers it already, and an op to paste. Landings and balconies are on the list too, so each needs a look.
It takes floor away; it does not move floor to another level.

Stacked spaces (a shop under a shop, a secret room under a back room) get their own layer, or a box cut, as the agent judges. The format is in `tools/mapgen/extract.py`.

**Replay.** `extract build <map>` replays `trim.json` without the agent. It writes, per layer, `texturemap.<layer>.webp` (texture grid, not committed) and `heightmap.<layer>.webp` (height grid, the trimmed visual mesh's height; committed) in `zones/<zone>/map<N>/extract/`, with the layer's coverage in each sidecar. The `extract/` folder keeps them apart from the level maps the drawing step still reads. Coverage overlays and `cover.json` go to `build/mapgen/<map>/extract/`. (Section 24 moved the replay to the work root's `cache/<zone>/map<N>/extract/`, out of git, and the overlays to the run folder.) `extract sheet <map>` writes the review sheet: per layer the texture map, height map and coverage, and before (the section 7 cut) and after crops of the review spots listed in `metadata/mapgen/<map>.json`.

**Height range (amended 2026-12-15, owner).** A layer's height map spans its walkable floor (the target spans), from 8 yalm below its lowest floor to 16 yalm above its highest, for every zone. 8 yalm below reaches a pit or channel bed a storey under the floor; 16 yalm above holds a two-storey building with its roof at the map's normal zoom. Heights outside the range take its end values. The sidecar's `range` records the floor range, the two paddings, yalm per step and the share of pixels clamped at each end. The range comes from floor, never from geometry, so scenery cannot stretch it. On 245 this goes from 0.67 to 0.14 yalm per step in `ground`.

**Done** when every layer shows at least 98% of its target floor visible, at least 98% of all reached floor is visible in some layer, and the owner's five problems are fixed or explained. Then the owner reviews (step 2).

## 17. Walkable drawing (pipeline step 3)

Added 2026-12-15 after the owner accepted the extraction (section 16). Step 3 of the owner's pipeline: an agent draws the walkable areas only. Landmarks (fountains, buildings, towers, arcs), labels and leader lines are step 5. Everything in section 9 holds, except:

- **Inputs.** `agent-in` places the extracted layer maps (`texturemap.<layer>`, `heightmap.<layer>` from `zones/<zone>/map<N>/extract/`) instead of the level maps and `texturemap.full` (from the work root's cache since section 24). A map with no extraction keeps the level maps. `view.py` takes `--layer`; its height colours span the layer's walkable floor (`range.floor`), with anything higher in white.
- **Brief.** It gains "The pictures" (each layer's reason, floor range and coverage, and the trim's `keep` and `scenery` notes, from `trim.json`), and a Rooms table: each sub-area's reached floor, height, box, the layer that shows it and the doors within 1 yalm. Floor behind a door lists its doors. Unreached floor touching an exit's box (within 3 yalm) is named as the way on past that exit, to be drawn in `context` for its whole length. Amended 2026-12-18 (the owner's review of 230): not past a `residential` exit. It leads to the Mog House, not a road; the brief's Exits table names it "the Mog House" and asks for nothing past it, and `floor.geojson` gives the floor there the reason "past a residential exit". Like all floor past an exit it stays allowed in `context`, never required.
- **Rooms.** Each room is one ~~closed~~ outline of its real floor in `interiors`, not its trigger box. ~~`drawcheck` checks it (the `rooms` row of 9.3), and L6 now needs every room to pass.~~
  - ~~Amended 2026-12-18 (the owner's review of 230, whose Tanners' Guild, sub-areas 326 and 327, got two crossing outlines): rooms stacked one above the other get ONE outline, the union of their floors, unless their shapes differ a lot. The brief and the cartographer's skill say so. The `rooms` row already takes it, since it wants 85% of each sub-area's floor inside some closed `interiors` shape, and `empty rooms` finds nothing inside it.~~
  - Amended 2026-12-19 (the owner's decision G1, G2 of the tooling plan): each room is its own outline, open at its doors and nowhere else, also when stacked rooms cross. The brief says so.
- **Edge covered.** The outline of a closed `interiors` shape counts as covering the reference outline, as coverage already counted its area. Back yards need no `walls`.
- **No labels.** The agent writes no `labels.json`. `compose --no-labels` draws no label, exits included, and leaves `metadata/ornaments/` alone. `buildings` and `decorations` stay empty.
- ~~**Process, enforced.** `drawcheck` logs each run to `agent-in/drawcheck.log` and refuses a run past 3 (`sandbox.ROUNDS`). agent-out and `check` run it without counting. `verify` (L11, and so `agent-out`) fails on more than 3 logged runs, on a `drawcheck.json` with no log, and, until section 22 lifted it, on any scratch file that called a contouring, tracing or vectorising routine (`sandbox.TRACING`).~~

## 18. Surveyor, cartographer, decorator; notes and status files

Added 2026-12-15 after the owner's review of walkable drawing 1. The pipeline's agents get names: the **surveyor** gathers the floor data (texture maps, height maps, the walkable mesh, the trims: section 16), the **cartographer** designs the floorplan (floors, walls, ledges, edges, rooms in the walls: sections 9 and 17), and the **decorator** adds the flourish of the original map and the notes from people (step 5, section 19). `agent/EXTRACT.md` becomes `agent/SURVEYOR.md` and `agent/PROMPT.md` becomes `agent/CARTOGRAPHER.md` (both skills since section 21).

**The cartographer draws floor, not just walkable floor.** A fountain's basin is floor, with no hole under it. Floor nobody walks stays in the drawing, and outside rooms the decorator later says why where the game map or the place shows it (a hill curve, trees, a river; not checked since 2026-12-17, section 19). ~~`drawcheck`'s target is the surveyor's floor: the walkable area plus `extract/floor.geojson`, which `extract build` (or `extract floor`) writes from the bake: unreached floor and water spans that a layer shows, within the agent height of that layer's floor surface, in pieces of 9 yalm² or more.~~ Each piece has a level, the room that holds it and a reason (water; in a room, behind a counter or on furniture; raised, blocked or closed off; past an exit). Coverage, spill, the edge and rooms are measured on that floor; the walkable area stays for levels, exits and doors. A piece past an exit and water are allowed but not required (past a residential exit nothing is drawn: section 17). ~~`drawcheck.md` lists each piece for the decorator with its reason and how much of it is drawn.~~

**Notes and status files**, in the map's folder, one pair per role (`tools/mapgen/notes.py`):
- `<role>.notes.json`: instructions and things to look at for that role on this map. Each note says who wrote it, when, why, its `kind` and, when it helps, what it `applies_to` (a sub-area id, a box, a feature id). Amended 2026-12-17 (the owner): notes are instructions the role follows with judgement, not a rigid system. A note may give exact px ranges, none, or a direction in words; `applies_to` is required only for the kinds the tools act on, and nothing checks that an element of the output is tagged with a note's id. Amended 2026-12-18 (the owner): a note's words are never converted, so a place a person gives in px is never multiplied again (on 230 the decorator's copy of "the bend at about (912,1668) px" read (3648,6672)). Only a place marked as map units (`map units`, `m.u.`, `u`, `v`) gets its px added beside it, in the drawing roles' sandboxes and the brief (`layout.px_gloss`); `applies_to.box` stays in map units in the file and is converted. Since section 21 only people write notes; a role hands facts forward as findings in its status file. Kinds the tools act on: `exclude` (~~drawcheck and ~~the brief expect nothing there; drawing it is not an error), `floor` (the reason a piece of floor is not walkable) and `review` (a spot the review sheets crop). The brief prints the cartographer's notes and `agent-in` places `cartographer.notes.json`.
- `<role>.status.json`: the role's state, decisions, findings and history, and the owner's approvals: who, when, the commit, and the git blobs of the approved inputs, so a rerun can tell whether they changed (`notes.stale`). `check` reads the findings from here.
- Notes are agent inputs, so the sandbox's leak check (`sandbox.TRACES`) covers them: no Spalose art and no description of his map of the zone. `python -m tools.mapgen notes <map>` checks the format, the leak and the approvals.

`metadata/mapgen/<map>.json` keeps only `params` (and the hide hook's `hidden`); its findings and review spots move to these files. `brief.md` is generated and moves to `build/mapgen/<map>/` (the run folder since section 24). A map with an extraction keeps its level height maps (compose's tone source) in `build/mapgen/<map>/heights/`: only the layer maps are in `zones/`.

**Two changes from drawing 1.** A wall on a ledge counts as on the edge: `walls on the edge` takes the smaller of the distance to the floor's edge and the distance to a height step over 0.5 yalm, outside rooms, in any extracted layer height map (over `climb`, rooms included, until 2026-12-17). ~~And `compose --preview` prints `drawcheck`'s geometry errors without counting a round.~~

**Walls and floors only** (2026-12-17, the owner's rule). The cartographer draws walls and floors: the floor, its walls (hidden ones too), room outlines, approaches past exits, and a plain opening at each door, in the wall or the room's outline (a room outline is open at its doors and nowhere else, section 29). A room is empty: its walls and floor. Everything else is the decorator's, in plain lines and shapes with the style guide's line styles, never shading: landmarks, stairs, doors, one-way lines, labels, and decor in rooms, which is never required. An edge line is for cliff edges and pathways that drop suddenly, not for posts, signs, porches, kerbs or counters. A low terrace under about 1 yalm may have a line, never shading. ~~`drawcheck` checks it, each error naming its place:~~
- *walls and floors*: anything in `doors`, `buildings` or `decorations`, and any stencil. On a finished map (the `check` stage) this is a warning, and an old door symbol counts as the door's opening; `compose` still places these groups, so finished maps build as before until they are drawn again. ~~The decorator's door symbols go in `decor.svg`'s `doors` group (`door` stencils only, each within 1 yalm of a door, and since section 29 one in every door's opening); `decorcheck` checks that, and refuses hand-written dashes and opacity, shading washes and pattern fills (*plain lines*).~~ A dashed line is fine when it comes from the style guide's classes (`docs/style`; today `rm-m-trail`).
- *empty rooms*: an open line in `interiors`; a shape inside another there that is no room, passage or block of its own; a line or piece of floor over a room's floor, unless it is the edge of a street or walkway above or below the room.
- *ledges*: a stretch of 2 yalm or more where a level's floor drops by more than `climb` to another level within 1 yalm, with no line in `walls` or `walls-hidden` within 2 yalm: a dashed line counts as drawn. Needing none: an edge where floor of another level or a room joins at the same height (a stair, a ramp, a walkway), an exit or door, a place where the layer that shows the floor has a wall and not the drop, floor no layer shows, a strip under 1.8 yalm wide (the rim of a roof), and a small object: a piece of floor under 9 yalm² (a post, a sign), or under 60 yalm² that stands over a door (a porch roof) or joins no other floor at its height. The heights are the level height maps. Drops inside one level are not checked.

## 19. The decorator (pipeline step 5)

**Removed 2026-12-19** (tooling plan, P2): `decorcheck` and the decorator's `stairs` and `doors` groups are gone; `agent-out --role decorator` copies after `verify`.

Added 2026-12-15 after the owner approved cartographer pass 2 of 245 ("looks right"). The decorator adds the flourish of the game's own map on top of the approved floorplan: landmarks first, then the decorations that say why floor outside rooms is not walked, then labels and leader lines. Its instructions are the skill `remapster-decorator` (section 21; `agent/DECORATOR.md` before).

**Its own layers.** The decorator never edits `drawing.svg`. It writes `decor.svg` (groups `landmarks`, `decorations`, `stairs` (section 20) and optionally `doors` (section 18); the element rules of 9.2, no floor or wall class, steps only in `stairs`, and no id of the drawing's) and `labels.json` (9.2's labels, plus `room`, the sub-area a label names). `compose` places `landmarks` in `buildings.gen.landmarks`, `decorations` in `decorations.gen.decor` and `stairs` in `steps.gen.stairs`, above the cartographer's groups, and drops `note` and `room` from the ornaments it writes.

**Its sandbox**, `decor-in/` in the map's run folder (`agent-in --role decorator`), holds what the cartographer's holds, with its own skill and `decorator.notes.json` in place of the cartographer's, and the approved `drawing.svg` (read-only; `agent-in` refuses to build without it). The surveyor's scenery notes reach it through the brief, which lists the floor nobody walks. Until 2026-12-17 it also held `unwalked.json`, the floor nobody walks for the *explained* check; both are gone.

~~**`decorcheck`** (`python -m tools.mapgen decorcheck <map>`), each run a round. Errors:~~
- ~~*structure*: as above;~~
- ~~*floorplan*: the sandbox's `drawing.svg` is the blob the owner approved in `cartographer.status.json`;~~
- ~~*labels*: the labels pass `docs/ornaments/validate.py` (checked without their `note` and `room`, which `compose` keeps out of the ornament file), ids are unique, each has a source `note` starting with its source (`gamemap:`, `brief:`, `notes:`, `zone:`, `exits:`), and no label box crosses a `walls` line (until 2026-12-17 these were drawcheck's); a leader is optional, and one that is drawn ends on a floor region (drawn floor or a closed `interiors` shape, within 0.25 yalm); a label anchored in a room names it in `room`, and a label with `room` is anchored in that room as drawn; **grid lines** (2026-12-17): a label's text box sits between two horizontal lines of the map grid, so no grid line runs through the text. The grid is the one `compose` draws (`draw.grid_lines`) and `ximap --gridlines` shows: a line every 32 map units from 16 (128 px from 64 on the 2048 px map), the squares of `criteria.grid_ref`. A box that only touches a line, or lies beside the grid, passes. The rule is an error wherever decorcheck runs, the final check of a finished map included: every existing map is redrawn under it;~~
- ~~*stairs* (section 20): each flight is a `<g id>` of `rm-m-step` treads; every tread lies on drawn floor; the level height map rises under it, square to the tread within 15°; no flight stands on flat floor;~~
- ~~*leak*: no trace of the art in `decor.svg`, `labels.json` or the notes, and the sandbox's `verify` (its inputs, its process) is clean.~~
~~Overlapping label boxes are a warning. `agent-out --role decorator` runs it uncounted and copies `decor.svg` and `labels.json` to `zones/`; with errors it records the failure for the coordinator (22.7). `check` runs it on `zones/` as the row "decorator" of the criteria table.~~

Dropped 2026-12-17 (the owner: superfluous): the *explained* check, that every piece of floor nobody walks outside rooms is named in the `data-explains` of a decor element within 2 yalm of it, and the check that every `draw` note is named by an element within its box. `data-explains` has no meaning any more; old decor that carries it still passes. Notes reach the decorator as instructions (section 18).

~~**Process, both roles.** Each role has 3 rounds of its check (`drawcheck.log`, `decorcheck.log`). `compose --preview` (`--role decorator` for the decorator, which prints decorcheck's errors instead of drawcheck's geometry) runs at most 3 times per round: it logs each run to `preview.log` with the round it leads up to and refuses a fourth. `verify` fails on more than 3 previews before any round, on a `preview/map.png` with no `preview.log`, and on a scratch file that imports the pipeline's code (`tools.mapgen`, `preview_check`), which would run a check without its log. This is remy's default after cartographer pass 2 used the free check as a search (`probe_edges.py`); the owner may change `sandbox.PREVIEWS`.~~

**Status.** `decorator.status.json` records the decorator's runs and the owner's approval, as for the other roles. The owner's approval of the cartographer's drawing records its blob, so `notes` reports it as stale if the drawing changes.

## 20. Stairs move to the decorator

**Removed 2026-12-19** (tooling plan, P2): the decorator draws no stairs either. This section is kept for the record.

Added 2026-12-15, the owner's decision after decorator pass 2 of 245: "shift one responsibility from the cartographer to the decorator: The stair markings. The cartographer can simply look for walls/edges and floors. The decorator can continue looking for details but include stairs in the search by looking at the heightmap for changes in elevation and then at the texturemap for clues about stairs (lines crooked or wavy or straight, dots failing lines, and fall back to ramp)." And: "The stair finder goes. The decorator decides the stair styling (narrow/deep stairs, curves, etc)."

**What goes.** The `stairs` stage (`tools/mapgen/stairs.py`), its tests, its output in `zones/` and `build/`, and every reader of it: the brief's stair regions, drawcheck's `stairs` and `tread count` rows, compose's stair list, and the sandbox's link to it. `texture` still writes the visual depth (section 7), which nothing in the pipeline reads now.

**The cartographer** draws floors, walls and edges, rooms and context (doors and thin blocks until section 18's rule of 2026-12-17, water until section 23). A height change with no wall is plain floor. A `stairs` group, an `rm-m-step` line or the `stairs` stencil in `drawing.svg` is a structure error.

~~**The decorator** finds, decides and styles the stairs as section 8 says, in a third group of `decor.svg`, `stairs`, and records each candidate (flight or ramp) as a finding in `decorator.status.json`. `decorcheck` checks the flights (section 19), `check` reports them as L8, and `compose` maps them onto `steps.gen.stairs` and shades each as a slope (10.1, 10.2).~~

**An approved drawing that had stairs** loses its `stairs` group mechanically, with nothing else changed. The cartographer's approval is then stale: its status file records the change under `pending` (who, when, why, the new blob), ~~so `notes` does not flag it and `decorcheck` accepts the drawing until the owner re-checks it~~ (with a warning until 2026-12-18; since section 29 `next` and `stale` show it, not the agent). `notes <map>` prints each pending change.

## 21. Phase 1 of the pipeline: role skills, real inputs, approvals by PR

Added 2026-12-15. The owner (Akaden): "start implementing phase 1 only. Prepare for stress testing against other cities + exploring single-map outdoor maps and rules for those + exploring single-map dungeon maps and rules for those + exploring multi-map areas and rules for those. To prepare, build the pipeline for what currently works (Lower Jeuno, and potentially other city maps). We'll iterate afterward." Phase 2, the queue that runs the roles on many maps (the orchestrator skill `remapster-pipeline`, the issues, the Action), is specified in `SPEC-queue.md`, in phase 2's own pull request; this section is what it builds on.

**The interface with phase 2.**
- The pipeline's agents are an orchestrator (the phase 2 skill `remapster-pipeline`) and three role agents. Each role agent is a fresh subagent, loaded with its role skill and started in its sandbox. `agent-in` builds the sandbox; `agent-out` checks the outputs and copies them to `zones/`. These two are the only way to run a role.
- The skills live in `.claude/skills/`. Codex users link `.agents/skills` to it themselves; the repository has no link.
- Before any role, on each machine and checkout, the data stages run (`all <map>`): they fill the map's folders in the work root (section 24), which `agent-in` and the checks read. `agent-in` regenerates the brief itself.

| command | what it does |
|---|---|
| `agent-in <map> --role surveyor\|cartographer\|decorator [--force]` | build the role's sandbox: `survey-in/`, `agent-in/` or `decor-in/` in the map's run folder |
| `agent-out <map> --role R` | check the sandbox; for the cartographer and decorator, refuse unless the last counted round of the role's check passed on `out/` as it is now (each counted round writes its error count and a hash of the outputs on its round-log line); run the role's check uncounted; on success copy the outputs to `zones/`, merge `out/findings.json` into the role's status file and record the run (state `review`). Amended 2026-12-17: a failed check copies nothing and records the failure; the coordinator reruns or accepts it (22.7) |
| `accept <map> <stage> --by WHO --why '...'` | the coordinator lets a failed stage through: a role's failed attempt goes to `zones/`, a failed check goes on to the reviewer; recorded for the report and the PR (22.7) |
| `reruns <map> --cap N --by OWNER` | the owner raises the extra runs per failed stage per review loop (default 3, 22.7) |
| `stale <map>` | each role, stale or not, and why |
| `notes <map>` | check the notes and status files: format, leaks, approved outputs changed since |
| `notes pending <map> --role R --by WHO --what WHY` | record the role's current outputs as pending, so a later role may build on them |
| `notes approve <map> --role R --by WHO (--what ANSWER \| --pr URL)` | record an approval |
| `sheets <map>` | write the review sheets for the map's PR to `docs/mapgen/sheets/<zone>/map<N>/` |

**Skills.** Each role is a folder `.claude/skills/remapster-<role>/`: `SKILL.md` (frontmatter `name` and `description`) opens with an overview an orchestrator can plan from (what the role reads and writes, when it reruns, its commands, what done means), and a detail file holds the role's instructions (`trimming.md`, `drawing.md`, `decorating.md`, the former `tools/mapgen/agent/*.md`, made map-independent). The scripts stay in `tools/mapgen/`; the skills call the CLI. `agent-in` copies the skill folder into the sandbox's `skill/`, pinned by its committed git blob like the style files, so `verify` (L11) still checks the agent's instructions and leaves them out of the leak grep. `view.py` stays in `tools/mapgen/agent/`. Commands in the skills are written as `mapgen <args>`, one alias for the full `uv run ... python -m tools.mapgen`, so they read the same in every shell. What was particular to 245 in the surveyor's instructions (the five problems, what to keep) moved to 245's `surveyor.notes.json`.

**The surveyor's sandbox.** `survey-in/` holds the skill, `surveyor.notes.json`, `frame.json` without the check settings, the game map and the previous `trim.json`. The surveyor writes `out/trim.json`; `extract view`, `meshes` and `cover` read it once it exists (they print which trim they read), and `view` writes into the sandbox's `views/`. Its scratch scripts are free: the process rules are for the roles that draw. In every sandbox the notes (and the decorator's `drawing.svg`) are copies, not hardlinks, so a person can edit a notes file while a sandbox stands; only the images stay hardlinked. `agent-out --role surveyor` runs `extract cover` on `out/trim.json`, refuses unless it passes (since 2026-12-17 the coordinator may accept a failed cover, 22.7), copies it and replays it (`extract build`). A rerun that keeps the approved trim copies `trim.json` to `out/` and runs `agent-out`.

**Changed 2026-12-19** (tooling plan, P5): what a role hands on is `out/handoff.json`, `[{id, for, text, applies_to}]`, kept as `handoff` in its status file, where each run's replaces the last (`for`: roles, `reviewer` or `owner`; without it, everyone later). The brief prints those for later roles under "Handed on by the earlier roles", and one line per finding that was answered or settled. `out/notes.md` is checked in as `notes/<role>.md`. A new run's sandbox starts with both, and with the role's scratch files from the map's last archive. `out/findings.json` is still read until the skills are rewritten: an entry with a finding's id answers it, the others are the handoff.

**Findings, not notes.** Notes are for people: only people write them. A role writes `out/notes.md` (its report) and, optionally, `out/findings.json` (a list of `{id, text, applies_to}`), which `agent-out` merges into its status file, replacing the role's earlier findings (a renamed or dropped one does not linger), stamped with the role and the date. This narrows section 18's "any role may write notes for a later one". The brief prints the surveyor's and the cartographer's findings under "Findings of the earlier roles", leaving out any that fail the leak check.

**Real inputs and `stale`.** An approval records the git blobs of the role's inputs and of what it made:

| role | `inputs` (files in `zones/<zone>/map<N>/`) | `outputs` |
|---|---|---|
| surveyor | `surveyor.notes.json`, `frame.json`, `walkable.geojson`, `features.geojson` | `trim.json` (its replay, `extract/`, is no longer committed: section 24) |
| cartographer | `cartographer.notes.json`, the data stages' outputs (`frame.json`, `walkable.geojson`, `edges.geojson`, `features.geojson`) and the surveyor's outputs | `drawing.svg` |
| decorator | `decorator.notes.json`, `drawing.svg`, the data stages' and the surveyor's outputs | `decor.svg`, `labels.json` |

The lists are `sandbox.Role.reads` and `made`. A role is stale when it has no approval (no status file counts), or one of its recorded inputs differs from the file as checked out (HEAD in a clean checkout; an uncommitted edit counts too, so `stale` shows the effect of a notes edit before it is committed), or a new file matches (a new layer); every later role is stale after it. Skill and tool edits never make a role stale. The game map and texture maps are not in git and are not recorded.

**Approvals.** An approval holds `by`, `at`, `commit`, `inputs`, `outputs`, and either `what` (the owner's answer, approved by hand) or `pr` (the pull request whose merge is the approval). `notes approve` writes one from the files as committed, refuses while any of them has uncommitted changes, sets the state to `approved` and clears `pending`. `notes pending` records the role's outputs and inputs under `pending`: `notes` does not flag them~~, and `decorcheck` accepts a pending drawing, also when the cartographer was never approved~~; `next`, `stale` and the PR show what is pending (section 29). `outputs` holds what the approvals of sections 18 to 20 called `inputs`; 245's status files are migrated, with the inputs recorded from the files the owner approved at 4abd7db.

**The leak check skips `by`.** In notes and status files, and in the findings a role leaves, the leak check (`sandbox.TRACES`) reads every key and value except the `by` fields, so a runner named Spalose can sign them. The brief prints no `by`.

**Review sheets.** `sheets <map>` writes `docs/mapgen/sheets/<zone>/map<N>/`, committed in the map's PR, and rewrites the folder whole: `full.webp` (the composed map, 1024 px), `street.webp` (the floor and every label, at the map's own 4 px per map unit) and `spot-<name>.webp` (a close-up of each `review` note and of each finding with a box no review spot already shows: the composed map beside each layer's height map, 640 px each). Lossless WebP, about half the bytes of an optimised PNG: 245's 24 sheets take 2.9 MB (PNG: 9 MB). Only our own work goes in, the composed map and the height maps; texture and game maps (Square Enix renders) and the art stay in `build/`, where `drawsheet` still sets them side by side for a local eye check.

**Settings.** The FFXI install folder comes from `--client`, else `$FFXI_DIR`, else `"ffxi_dir"` in `local.settings.json` at the repository root (git ignores it). The same file sets the work root (`workDir`) and its size budget (`workDirCapacity`), section 24. No machine path is committed. `build-recast` fetches the pinned Recast release (checksum checked) into `build/third_party/` and compiles `bake.cpp` with `$CXX`, else `g++` or `clang++`.

**Windows, Linux and macOS.** Supported until the owner says otherwise. Text files are read and written as UTF-8 and written with LF line ends; a git blob counts CRLF as LF (a Windows checkout with `core.autocrlf`), so pins and approvals hold; sandbox paths are compared with `/`; Windows gets copies instead of hardlinks (a read-only flag on a hardlink would reach the file in `zones/`), and a sandbox is made writable before it is removed; the texture render asks for EGL on Linux only and the platform's own OpenGL context elsewhere; the tests fall back to copies where symlinks are refused. Tested on Linux only.

**What the rerun of 245 showed** (the proof of this section). With the data stages run first, the surveyor's replay through `agent-in` and `agent-out` left `trim.json` and every extracted map byte-identical. A fresh cartographer subagent, given only the map key, its sandbox and the skill, passed `drawcheck` in 2 of its 3 rounds and added 4 dashed hidden lines under the two decks over the sunken court, which fixes two L7 crossing rows. A fresh decorator built on that drawing marked pending and passed `decorcheck` in 1 round with `decor.svg` and `labels.json` unchanged. The composed map differed from the approved one in a 142 by 193 px patch, the deck edges. The approved files stay in `zones/`; the rerun's are in `build/mapgen/245/rerun-phase1/` for the owner to take or leave. A dry run on Port Jeuno (246) built the surveyor's sandbox and ran its tools; the fixed cut of section 7 as a first trim shows 91.9% of the ground floor, 98.9% of the upper, 92.4% overall and almost none of the shops (roofs), so `agent-out` refuses it: that map needs a surveyor run.

## 22. Process changes after the first city runs

Added 2026-12-16, approved by the owner (Akaden). The three city runs of 2026-12-15 (Port Jeuno 246 passed; Southern San d'Oria 230 and Bastok Markets 235 failed the cartographer three times each; reports on the branches `pipeline-246`, `-230`, `-235`) and the audit of their transcripts found four things. Model output is 88 to 94% of a subagent's wall time, most of it the cartographer working out polygons vertex by vertex in its thinking. A send-back after a failed attempt starts from nothing. Check feedback named one point, so rounds converged slowly. The context grew to 367k tokens and compacted in every failing attempt. This section changes the process for each. The rest of phase 1 stands: 3 rounds, 3 previews per round, the leak rules, and no role ever sees Spalose's art of the zone it draws.

The owner's aim, in his words: "The ideal is an svg version of the in-game map + some enhancements (eg: mapping unmapped areas, shading for height, additional/enhanced decorations, more/less labels depending on the map)." The skills now open with it.

### 22.1 Calibration of edge covered and no roofs

The owner chose to calibrate before changing the checks. `python -m tools.mapgen.tests.calibrate <map> [drawing.svg ...]` now measures real drawings beside the scripted ones: their errors, the share of the reference outline within 1.5, 2, 2.5 and 3 yalm of a wall, and every spill piece over 2 yalm². It ran on the approved drawings of 245 and 246, the failed ones of 230 and 235, and two failed 245 drawings kept in the owner's build (walkable drawing 1, attempt 4):

| drawing | result | edge p95 (yalm) | edge within 1.5 | within 2.0 | within 2.5 | largest spill pieces (yalm²) |
|---|---|---|---|---|---|---|
| 245 approved | passed | 1.47 | 0.951 | 0.985 | 0.991 | 3.3, 3.1, 2.9 |
| 246 approved | passed | 0.84 | 0.975 | 0.984 | 0.988 | 3.2, 3.2, 3.2 |
| 230 attempt 3 | failed | 1.77 | 0.929 | 0.969 | 0.986 | 5.0, 4.7, 4.7, four more over 4 |
| 235 attempt 2 | failed | 2.31 | 0.883 | 0.932 | 0.960 | 21.4, 20.7, 17.8 |
| 235 attempt 3 | failed | 2.22 | 0.877 | 0.932 | 0.969 | 16.5, 14.4, 13.7 |
| 245 walkable drawing 1 | failed | 2.33 | 0.877 | 0.939 | 0.953 | 5.3, 3.6, 3.2 |
| 245 attempt 4 | failed | 2.41 | 0.898 | 0.926 | 0.960 | 1.9 |

235's attempt 1 as kept (1.45, passing) is the drawing it reworked through 17 to 20 uncounted `agent-out` runs, so it is not a clean failure. The 245 and 246 transcripts add the errors those runs fixed on the way to passing: edge covered p95 6.7 to 8.2 (246, the missing airship decks), 1.84 and 2.29 (245 walkable drawing 1), 1.51 to 1.76 (245 drawing 2 before its last round, approved at 1.47); roof pieces 21.0 to 29.9 (246) and 4.9, 5.2, 5.3, 6.4, 12.1, 33.1 and 77.1 (245).

**Edge covered: p95 1.5 → 2.0 yalm.** The passing drawings hold 98.4% or more of the edge within 2 yalm; every failed drawing with a missing piece holds 94% or less (p95 2.22 to 2.41), and so do 246's round-1 misses. 230's attempt 3 sits between: 96.9% within 2 yalm, in 71 short stretches of 2 to 4 yalm, a close drawing with diffuse misses. 2.0 also gives the skill's nook rule room: a nook under 1.5 yalm deep left out puts its back exactly at the old limit. What 2.0 lets through that 1.5 caught: 245 drawing 2's 1.51 to 1.76 before its last round. The agent tightened those to 1.47 and the owner approved that drawing; nothing says the looser one would have been rejected.

**No roofs: stays 4 yalm².** Approved drawings stay under 3.3. The pieces between 4 and 6.4 on 245 were real: the 5.3 piece at (293, 215) lies where 9 yalm of edge is 4 yalm from any wall, a misplaced wall, and the agent fixed each before the drawing passed. Raising the limit would have let them through, so the value is not changed. The scripted 4×4-yalm roof measures 13.9 to 16 yalm² on all four maps and still fails.

**Closing and hole fill: unchanged.** Closing at 2 or 2.5 yalm and filling holes up to 16 or 25 yalm² moved no drawing's p95 by more than 0.2 yalm and changed no result.

None of the failed city attempts passes with the new values: 230's attempt 3 still fails L1 coverage (0.951), spill (0.032) and roofs (5.0), and 235's attempts 2 and 3 fail both rows on real misses (the 16.5 yalm² strip by room 283, the stair-head notch at (227, 141)). The calibration's gain is margin, not a pass. What should move those maps is the feedback and the resume below.

The scripted cases built for 245 do not all hold on the other maps (`tests/scripted.py` hides only level-0 walls under upper floors, and a Douglas-Peucker drawing bridges 235's narrow stalls into roof pieces). That is the fixture, not the check; `calibrate` reports it as **NO** rows on 230, 235 and 246.

### 22.2 Every problem listed, short reports

**Removed 2026-12-19** (tooling plan, P2): `drawcheck` and its reports are gone.

- `edge covered` lists every stretch of uncovered edge: the reference outline's points over the limit, chained where two lie within 2 yalm, each with its box, length and largest distance, longest first, in `measures.edge_covered.stretches`. Its message says how many points are over the limit and how many may be.
- `no roofs` lists every spill piece over the limit, in `measures.L<k>.roofs`.
- ~~`drawcheck` writes a crop for each stretch and piece (`views/drawcheck/edge-NN.png`, `roof-L<k>-NN.png`) beside the crops of the findings, and clears last round's crops first.~~
- ~~`drawcheck.md` is a summary and one line per problem with its place and crop: each error, each stretch and piece under its error, each warning. The measures and the floor nobody walks move to `drawcheck-details.md`, which the agent reads only when a line is not enough. On 235's attempt 3 the report is 9 kB instead of 15 to 27 kB, with 57 stretches and 9 pieces listed. `decorcheck.md` is cut the same way; its tables move to `decorcheck-details.md`. Both details files are in `Role.check_out`, so `verify` greps them.~~
- ~~The free check of `compose --preview` prints the errors without the stretches, so it stays no search tool.~~

### 22.3 Resume from the failed attempt

**Changed 2026-12-19** (tooling plan, P3): sandboxes persist for the whole run. `agent-in` makes a role's sandbox on its first run and refreshes it after: only changed inputs are rewritten, old copies go to `previous/r<k>/` and `previous/<name>`, and out/, scratch/, views/ and notes stay (an output a person changed in zones/ since the role's last refresh or `agent-out` replaces out/'s copy, once; one changed while the agent works stops `agent-out`, which then copies nothing and names both files). What would be placed is checked first: a refused `agent-in` changes nothing. A sandbox with work in it but no MANIFEST.txt is refused, not started over. Placed files are copies, not hardlinks. `--from-failed` is the same as a plain `agent-in`; `--force` starts over. START.md and the round message come from one generator (`session.py`), run.json records the run, and `mapgen advance` waits for the done signal (`--done <role>` or `<run>/sessions/<role>.done`).

`agent-in <map> --role R --from-failed` builds a fresh sandbox from the old one's work, for a send-back after `agent-out` refused the attempt (since 2026-12-17 the coordinator's rerun, 22.7). The old sandbox's outputs (`drawing.svg`; `decor.svg` and `labels.json`; `trim.json`) take the place of the previous outputs from `zones/`, and `previous/` holds its `out/notes.md`, `out/findings.json` and last check report (`<check>.md` and the details). All are read-only, listed in the manifest and grepped by `verify`. The logs start empty, so the attempt gets fresh rounds and previews. It refuses when `out/` has no main output. The skills say what `previous/` means: copy the drawing to `out/`, fix what the report and the feedback name, carry over the notes and findings that hold, and do not redraw from nothing.

### 22.4 Tracing is allowed

The owner: "Tracing is fine actually. ... So if tracing helps speed it up, we should." The tracing ban goes: `sandbox.TRACING` and its `verify` check are removed, and the skills no longer forbid contouring or vectorising. `BYPASS` stays: a scratch script may still not import the pipeline's code, because that would run a check without its log.

A sanctioned tool, `measure.py`, sits beside `view.py` in the cartographer's and decorator's sandboxes, pinned like it:
- `measure outline <u0> <v0> <u1> <v1> [--layer L] [--tol 0.5] [--at u v]` splits the box's height map into floors (4-connected pixels within the climb), and prints each floor's heights, area and box, then its outline and holes over `--min-area` (4 yalm²) as straight runs: Douglas-Peucker at `--tol` yalm, each run with its ends in map units, length, bearing and residual (the farthest the data strays from it). Runs on the box's border are marked. Then an SVG path of the outline.
- `measure line <u0> <v0> <u1> <v1>` lists the stretches of floor along a line with their heights, and the steps between them.

They replace the height tables, scanlines and ASCII dumps the agents wrote for themselves (20 to 46 per attempt in the audit). The skill tells the cartographer to start from `measure outline` and choose which runs to keep, join and straighten, the way the game map draws the place, rather than work outlines out in its head. The decorator gets `measure line` for the rise under a stair.

### 22.5 Role agents with a small context

Each role has a Claude Code agent definition, `.claude/agents/remapster-<role>.md`: tools `Bash, Read, Write, Edit`, `model: opus`, `effort: medium` (the owner: stay on Opus at medium effort until results are consistent), and five lines that point at `skill/<detail>.md` in the sandbox, ask for the brief once, explain `previous/`, and forbid `agent-out`. The orchestrator starts a role with the Agent tool's `subagent_type: remapster-<role>`, giving the map key, the sandbox and any feedback.

What such a subagent loads, measured with Claude Code 2.1.346 (a diagnostic subagent that called no tool):
- Tools: Bash, Read, Write and Edit only. No MCP tools and no Agent tool, so it cannot start helpers.
- No skill listing. The skill text comes from the sandbox's pinned copy, which it reads itself.
- It still loads the user's global CLAUDE.md files and auto-memory index, whatever they hold. Agent frontmatter cannot turn them off; an orchestrator that wants none can run where the user has none.
- `effort` is honoured: `medium` gave `reasoning_effort` 10 and `low` gave 5.
- The diagnostic used 7.3k tokens in all, against about 28k of system prompt and tools for the general subagents of the city runs.

**Codex.** Codex 0.177.4 has no per-agent tool list. Its `spawn_agent` takes a task name, a message and optional `model` and `reasoning_effort`, and the child gets the parent's tools. The binary knows `.codex/agents/<name>.toml` roles (`name`, `description`, `developer_instructions`, `model`, `model_reasoning_effort`, `sandbox_mode`), but in this build no tool parameter selects one. The equivalent of a role subagent is a separate `codex exec` per role attempt, run from the repository root:

```
codex exec --cd <repo> -s workspace-write -c model_reasoning_effort="medium" \
  -c developer_instructions="<the body of .claude/agents/remapster-<role>.md>" \
  -o <file for its last message> "<map key, sandbox, feedback>"
```

`workspace-write` lets it write only inside the checkout, with no network. `codex debug prompt-input` with the same flags shows the instructions in place and the tools that remain: the shell (`exec`), the clock, and the agent tools; there were no MCP servers to drop on this machine, and `--disable apps|browser_use|computer_use` changed nothing here. The orchestrator reads the role's last message from the `-o` file. Codex reads skills from `.agents/skills` (section 21), but the role reads its pinned copy in the sandbox either way.

### 22.6 Reading less

Both drawing skills and the role agents say to read `brief.md` once, with the Read tool, and to keep what is needed in `out/notes.md`. In the runs the agents read the 25k-character brief twice, once through the persisted-output file of a `cat`. The short check reports (22.2) and `measure` (22.4) replace the other large tool outputs the audit found.

### 22.7 The coordinator decides on any failure

**Changed 2026-12-19** (tooling plan, P4): a failure no longer waits for a decision, and `decide`, `--rerun` and `advance`'s stop on a failure are gone. A trim that fails its cover goes back to the surveyor's session with cover's output verbatim. A failed `compose` goes to the role whose file it could not read, with the error verbatim, then through every later role, then compose. What `agent-out` refuses (a missing or broken output) goes back the same way. After 3 extra runs the run stops for the owner, who raises the cap (`mapgen reruns`) or, for the surveyor, lets the trim through (`mapgen accept`, also possible earlier). The text below is kept for the record.

**Removed 2026-12-19** (tooling plan, P2): the stages that can fail are the surveyor (`extract cover`) and `compose`; the cartographer and decorator are copied after `verify`, and `check` no longer fails.

Added 2026-12-17, the owner's decision (Akaden). The coordinator, the agent running the pipeline, has the final say whenever a stage fails: the surveyor (`extract cover`), ~~the cartographer (`drawcheck`), the decorator (`decorcheck`),~~ `compose`~~, or the final `check`~~. It sends the stage back for another run, or takes the result as it is. Nothing refuses for good, and nothing goes on silently.

- **A failure is recorded.** `agent-out` with errors copies nothing, as before, but records the failure in the role's status file: a history entry with `failed` (its id, such as `cartographer-failure-2`, the stage, the review loop, the errors and the hash of the outputs in the sandbox). A failed `compose` (it refuses an invalid drawing) ~~and a failed final `check` are recorded~~ the same way in `reviewer.status.json`, the pipeline's own record. ~~The final check fails when an enforced gate fails or when drawcheck or decorcheck finds errors on `zones/` (`review.check_errors`; the rows compared with the art stay out of it, since they would reach the roles' feedback).~~ A sandbox that fails L11 is still refused outright: a leak is never accepted.
- **`mapgen next` offers both choices** while a failure is open, with the errors and the exact commands: step `decide`. For a role: rerun it from the failed attempt (`agent-in <map> --role R --from-failed`, the agent with feedback naming its check report in `previous/`, `agent-out`, `notes pending`), or `mapgen accept <map> <stage> --by WHO --why '...'`. ~~For a failed final check: rerun the role its errors point at (drawcheck and the gates the cartographer, decorcheck the decorator; any other role the same way), after which compose and check follow; or accept the check and go on to the reviewer.~~ A failed compose has no map to accept: rerun a role. A role's later run, an accept or an approval closes its failure; ~~a later pass or accept closes a check's;~~ a change to what compose reads closes a compose failure.
- **An accept is recorded** in that role's status file (for check, `reviewer.status.json`): `accepted` holds the stage, the failure's id, the loop, who, when, why and the errors let through, and the history entry says the same. For a role, `accept` takes the failed attempt from the sandbox exactly as `agent-out` saw it (it refuses if `out/` changed since), copies it to `zones/` and records the run, so the next stage can start. `check` lists every accept in its report ("Failures the coordinator accepted"), `mapgen stale <map>` prints them, and the run's PR lists them (SPEC-queue 6.2), so the owner sees what was let through.
- **A safety cap.** A stage has at most 3 extra runs after failures per review loop (`review.RERUNS`): its first run, then up to 3 reruns. When the 4th run of a stage fails in the same loop, `next` offers only the accept, and `agent-in` refuses to rerun the role (also a rerun after a failed final check that has used its 3). The owner may raise it for a map with `mapgen reruns <map> --cap N --by OWNER`, recorded in `reviewer.status.json`. The failures before the first review count towards loop 1; each new loop counts afresh.

### 22.8 The rooms' floors are given

Added 2026-12-19, approved by the owner (Akaden). It amends 9.1 ("no walkable vectors"), 26 and 27. The cartographer's, the decorator's and the reviewer's sandboxes hold `rooms.geojson`: the features of `walkable.geojson` whose kind is `interior`, each room's floor as baked with its `sub_area`, `level` and height range `h`, in px. `agent-in` makes it (`sandbox.rooms_doc`); it is listed in the manifest like the other data.

Why: the only other trace of a room in a sandbox is its `sub_area` box in `features.geojson`, and that box is the trigger at the door, covering 0 to 9% of the room on 245 and 230. `svgq room`, `svgq leaders` and `svgq labels --full` need the floor to tell whether a leader ends in its room, which outline is which room's, which rooms are stacked, and where a label may be anchored. Without the file they report the floor as unknown.

What stays out, as before: every other feature of `walkable.geojson` (the street floor, `walkable`; `unreached`; `hidden_edge`; water), all of `edges.geojson` and `floor.geojson`, and `walkable.geojson` itself. The surveyor's sandbox does not get `rooms.geojson`.

## 23. Water, shading from the main floor, vehicles

Added 2026-12-16, the owner's decisions after the city runs of 230, 235 and 246.

**Water moves to the decorator**, as the stairs did (section 20).
- `extract build` (and `extract water <map>`) writes `extract/water.webp` with its sidecar, lossless 8-bit like a height map: the water seen from above, with the floor and walkways laid over it. The source is the collision mesh's water (terrain `water_terrain`, 9): its triangles, rasterised at their height, show where no layer draws anything higher than the water plus 1 yalm. Pixels where no layer draws anything at all (the open view past the town) join the water they touch, so a harbour's sea runs on to the map's edge. The file is removed when no water shows; the sidecar lists the layers. It is one of the surveyor's outputs and one of the decorator's inputs.
- Checked on 235, whose own visual water mesh (`water2`) covers 97% of the collision water that shows (726,239 of 751,000 pixels), and on 246, which has no water mesh: the collision water at -17 lies under the four docks, and the open view joins it. Replaying 235 and 246 left their height maps and `floor.geojson` byte-identical.
- The cartographer draws no water. Water in `drawing.svg` is a structure error (an empty `water` group, which older drawings have, is dropped), and the brief says the decorator draws it. 245's approved drawing lost its two gutters mechanically and is recorded as pending; its decorator is stale (its new input).
- The decorator draws `water` first in `decor.svg`: where the game map shows water, inside `water.webp`, never over the drawn floor, and not out to the map's edge where it is only endless water. ~~`decorcheck` errors on more than 1 yalm² of a water shape outside `water.webp` grown by 1 yalm, or over the drawn floor (floors and rooms) shrunk by 1 yalm, and on water drawn where no `water.webp` exists.~~ The `water` group may be left out.
- `compose` puts the `water` layer under `terrain` (the floor), and fades it out along every edge that does not touch the floor, over `fills.water.fade_px` (64 px at 2048).

**Shading from the main floor.** Section 10.1's tone ran from dark at the lowest floor to white at the highest, so 230's street, near the bottom of its range, came out dark. Now the main floor keeps the plain floor colour, higher floors get lighter and lower floors darker:
- The main floor is the area-weighted median height of the drawn lowest-level floor: the street a reader stands on. 230: -0.83 yalm (range -2.17 to 8.82); 245: -0.02 (range -6 to 6.03).
- A height is a signed step from the main floor, `trunc((h - main) / span * (bands - 1))`, where `span` is the larger of the two sides, so a step means the same height above and below.
- Steps below are multiplied toward `shading.height.low` as before. Steps above get `shading.height.light` (white) at up to `light_opacity` in a normal-blend group in `terrain`, because the multiplied `shading` layer can only darken.
- The level height maps `heightmap.L<k>` are committed in `zones/` for every map again (section 18 had moved them to `build/` for extracted maps). `compose` reads them only, so a clean checkout and one with `build/` give byte-identical maps (checked on 245).

**Vehicles are not floor.** The walkable deck of an airship or a boat is reached in the bake, but the map does not draw it. The surveyor marks each deck with a `scenery` op that has a `box` (and `h`) instead of `ids`. Floor there leaves the coverage target and the floor nobody walks ~~and `drawcheck`'s floor (it counts as excluded)~~. On 246, four boxes over the airship decks (-10 to -7.6) take 378 reached spans out of the target; `extract cover` still passes.

## 24. The work root

Added 2026-12-16, the owner's decisions. The pipeline writes nothing short or mid-term inside the repository any more: it all goes to one folder per machine, the work root.

**Where.** `workDir` in `local.settings.json` at the repository root (git ignores the file) names it; `~` is expanded and a relative path is taken from the repository. Without the key it is `build/` in the repository, so a machine with no setting keeps working as before. `python -m tools.mapgen workdir` prints it, and every `mapgen` command writes its `README.md` when missing. No machine path is committed.

```
<work root>/
  README.md                what this is (written by mapgen)
  runs/<zone>/map<N>/      one pipeline run per map: survey-in/, agent-in/, decor-in/ (the sandboxes and their out/, scratch/, views/,
                           preview/), brief.md, check/, compose/, extract/ (the surveyor's views, coverage overlays, cover.json), calib/,
                           log.txt, the orchestrator's notes and reports, and review/ (drawsheet's sheets, the extraction sheet and the
                           run's reports before the map's PR picks them)
  runs/regress.md          `regress`'s table
  cache/<zone>/map<N>/     rebuilt from the DATs, shared by runs and worktrees: texturemap.*, gamemap.*, extract/ (the trim.json replay:
                           heightmap.<layer>, texturemap.<layer>, floor.geojson, water.webp), collision.npz, geometry/, nav/, heights/,
                           render/, texture/, ref/, ornaments.json, scene.pkl
  cache/gallery/           the gallery's texture triples (section 9.5)
  archive/                 archived runs, <date>-<zone>-map<N>.tar.xz, and archive.log
```

Recast (`build/third_party/`) is a build tool, not pipeline output, and stays in the repository's `build/`. A cache is shared by every worktree on the machine, so a branch with a different `trim.json` must rerun `extract build <map>` before its checks.

**Out of git.** The run reports (`docs/mapgen/reports/`) and the replay of `trim.json` (`zones/<zone>/map<N>/extract/`) leave git. The review sheets (`docs/mapgen/sheets/`, written by `sheets <map>` for the map's PR) stay. ~~`drawcheck`, `decorcheck`,~~ the brief, `agent-in`, the sheets and `extract sheet` read the replay from the cache. Approvals (section 21) recorded the replay's blobs as the surveyor's outputs and the later roles' inputs. They record `trim.json` alone now, which stands for its replay since tool edits never make a role stale; `stale` and `notes` ignore the extract entries older approvals hold, so 245's approvals stand.

**Archive.** When a map's PR has merged, its run is archived: one `tar.xz` (Python's `tarfile`, on every platform) in `archive/`, read back whole before `runs/<zone>/map<N>/` is deleted. `archive <map>` does one by hand, `archive --sweep` every run that has ended and whose map PR has merged; no other command archives. A run at work is never archived, nor one whose agent got its sandbox and has not finished, unless `--force` says that agent is dead (`fresh` too). Only one archiving runs at a time (`archive/.lock`). The folder is set aside as `.map<N>.archiving` meanwhile; after a stop the next archiving, or the next command on the map, puts it back or ends its deletion. A run is merged when the decorator's outputs in its `decor-in/out/` are the files on `origin/master` in the map's `zones/` folder (git blobs, no network; a stale `origin/master` only delays it). A run that never reached the decorator, or whose outputs were edited by hand after `agent-out`, waits for `archive <map>`.

**Prune.** After the sweep, when the work root is at or above 90% full, the oldest archives are deleted until it is at or below 50%: every `.tar.xz` in `archive/`, whatever follows its date, ordered by its leading date and then its name, with undated ones first. Full means the work root's own size against `workDirCapacity` (GB) in `local.settings.json` when that is set, else the disk that holds it. `runs/` and `cache/` are never pruned; if no archive is left and it is still above 90%, `mapgen` warns. Each archive and deletion is logged and appended to `archive/archive.log`.

## 25. One canvas of 2048 px, pieces grouped by area

Added 2026-12-17, the owner's request: "name the walls and floors and try to keep them organized in groups like their logical areas", "set up the svg file for us with a regular scale set to 2048x2048 so that the agents can build it in pixel-space", "try to keep points on whole numbers where it makes sense", "use simple shapes", and lines that follow the floor's texture.

**The boundary.** The agents work in px of the 2048 px map and see no other unit for a position. The Python code and the data stay in map units (512, 4 px each), and `layout.py` is the one place that converts: every reader (~~`drawcheck`, `decorcheck`,~~ `compose`, `check`, `sheets`) gets a drawing, decor or labels file through it, in map units. `map.svg` keeps its 512 viewBox, so the runtime, the ornaments and the hand work in old maps are not touched.

**The area layout** of `drawing.svg` and `decor.svg`:
- `<svg width="2048" height="2048" viewBox="0 0 2048 2048">`, the styles in `<defs><style id="rm-tokens">` (written by `agent-in`, ignored by the readers), then one `<g id="victory-square" data-name="Victory Square">` per area.
- `drawing.svg`: an area holds its pieces themselves, `floor-<n>`, `wall-<n>` and `ledge-<n>`, each number once, with an optional `data-name`. `data-layer` gives the layer (`floor-L<k>`, `context`, `interiors`, `walls`, `walls-hidden`); without it a floor is on `floor-L0`, a wall or ledge on `walls`. The reader sorts the pieces into 9.2's layers, so a floor of one area never covers a wall of another.
- `decor.svg`: the same areas, plus any for what lies outside them. Each element directly in an area names its layer (`water`, `landmarks`, `decorations`, `stairs`, `doors`).
- Strokes use the px classes `rm-s-*`; the reader swaps them for `rm-m-*`, so a line has the same width on the finished map as in the drawing. Widths and dashes as attributes are errors.
- `labels.json` says `"units": "px"`.
- A file with the 512 viewBox is read as 9.2 describes it. Nothing converts a finished map in `zones/`.
- `map.svg` keeps each piece's id and `data-name`, and adds its area as `data-area`.

**The prepared files.** `agent-in` writes the file an agent starts from: the canvas, the styles and empty area groups (a group `room-<sub-area>` per room for the cartographer, the drawing's areas for the decorator). It draws nothing: the owner decided against a scripted pre-fill. A map drawn before starts from its own drawing. One in the 512 layout is converted in the sandbox's copy, every shape the same, its pieces numbered, with their old ids as `data-name`, in one group `unsorted` ~~(`drawcheck` warns until it is sorted out)~~. ~~The decorator's converted copy counts as the approved drawing (`decorcheck.original_blob`).~~

**The sandbox in px.** `frame.json` gives `px_per_yalm`. `features.geojson`, `exits.json`, the game map's shift, the role's notes, the brief, `view.py`, `measure.py` and the check reports are in px, areas in yalm². `layout.px_text` converts the coordinates that the roles' findings and `trim.json` give in their words, which are in map units, and leaves a place marked px as it is. People's notes keep their words (section 18, amended 2026-12-18): `layout.px_gloss` only adds the px of a place they mark as map units. `style/tokens.css` holds the px classes only, `style/stencils.json` replaces `tokens.json`, and the decorator's `skill/labels.md` replaces `format.md`. A drawing role's findings are stored with `"units": "px"`, and the brief and the sheets read both. `notes add --box` and the surveyor, who draws no SVG, stay in map units.

**Shapes.** Every reader takes `rect` (with `rx`, `ry`), `polygon`, `polyline`, `line`, `circle`, `ellipse` and `path`, arcs included, filled or stroked. In the area layout a shape that returns to its start is closed, and the over-detail and long-wall measures count a curve by the points it is drawn with. ~~`drawcheck` reports the share of coordinates on whole px; it is never an error.~~

**Lines follow the floor.** On brick, tile or planks a wall is probably straight or a regular shape (`wall_built`); on rock, sand, grass or snow it probably is not (`wall`). This is the cartographer's judgement, not a check. So that `compose` does not fight it, the class alone decides the wobble in the area layout, whatever the kind of map, and a closed line wobbles with no seam. In the 512 layout only fields wobble, as before.

## 26. One viewer for every role: `ximap`

Added 2026-12-17. `tools/mapgen/agent/ximap.py` replaces the agents' `view.py`, and is what people and the reviewer use outside a sandbox too. The owner's words: one command, `ximap crop {zone-id} {map-id} {top-left} {bottom-right} --zoom {1|2|4|8|16} [--gridlines] --maps {types}`.

**Where it runs.** `agent-in` places `ximap.py` in the cartographer's and the decorator's sandboxes, pinned like `view.py` was, and `measure.py` reads the height maps through it. There it reads only its own folder: `ximap` means `uv run -q --with numpy,pillow python <sandbox>/ximap.py`, and `crop` refuses a zone and map that are not the sandbox's, a file whose real path leads out of the folder, and `--out` outside `views/` and `scratch/`. From the repository (`uv run -q --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml,moderngl python tools/mapgen/agent/ximap.py`) it reads `zones/` and the work root, and refuses an `--out` that git does not ignore. The default output is the sandbox's `views/`, or `views/` in the map's run folder.

**The box.** A corner is px of the 2048 px map (`1200,640`), a cell (`H-8`) or a sub-cell (`H-8/b3`, columns a-d, rows 1-4, as the reviewer's grid names them). A cell as the first corner is its top-left corner, as the second its bottom-right one. The box may run past the map (dark grey there) but must touch it. `--zoom N` gives N image pixels per px; a picture over 4096 px a side is refused with the largest zoom for that box and the largest box for that zoom. Vector maps are drawn by `rsvg-convert` at the zoomed size. Pictures are read from their own file, tile by tile, and resampled once: whole blocks are averaged, and enlarging keeps pixels square, except the 512 px game map, which is blurred (bicubic) as the reviewer's images were.

**Types.** One registry in `ximap.py`, `TYPES`: a key, what it shows, the data it needs, and a renderer. A type with layers takes `:<layer>`, `:all`, or outside a sandbox `:merged` (each place from the layer whose own target floor is highest there, the reviewer's rule; it reads the floor spans, which a sandbox must not). The bare key is the layer that shows the most floor (`coverage.target_u2`).

| key | shows |
|---|---|
| `map` | the composed map; in a sandbox the last `compose --preview`, which now also leaves `preview/map.svg`, or in the reviewer's the `map.svg` agent-in places |
| `floorplan`, `decor` | the drawing in its own style; the decor over the faded floorplan |
| `texture`, `height`, `steps` | the place from above; the height on one Turbo scale for all layers (blue low, red high, white above the highest floor, grey nothing) with its key; the texture with the height steps over 1 yalm in blue |
| `water` | the water seen from above, with the floorplan's lines |
| `original` | the game's own map, moved by its measured shift (512 to 2048 px at zoom 1) |
| `original-overlay`, `texture-overlay`, `height-overlay` | the floorplan's walls, hidden walls (dashed), rooms and ledges as red lines over each |
| `original-decor`, `texture-decor` | the same, with the decor's outlines in blue |
| `roles` | the composed map tinted by each shape's maker: outside a sandbox, and in the reviewer's from the `roles.svg` agent-in places (section 27) |

No type reads the old hand-drawn maps (`img/maps/`, `ref/art.png`), and none reads `walkable.geojson`, `edges.geojson` or `floor.geojson` in a sandbox (the rooms' floors are there as `rooms.geojson`, 22.8).

**Which file.** In a sandbox the agent's `out/` file comes first, then the file `agent-in` placed. Outside, `--from run` (the default) takes the run's newest work: the roles' `out/` files, then the files `agent-in` placed, the previews' `map.svg`, then `zones/`; `--from zones` takes only the committed files. A prepared file with nothing drawn in it is passed over. Every picture says where it came from: a line in its bottom-left corner and on stderr, with the file and its commit, or its time in the run or the cache, or in a sandbox "placed by agent-in" or "the agent's own".

**Out of date.** Outside a sandbox `ximap` warns, and marks the picture's source line OUT OF DATE, without rebuilding anything: a role that `stale` reports (for files in `zones/` and the replay), a `map.svg` composed from another drawing or older than its decor, labels or height maps, or older than the compose code (`run mapgen compose`), a game map whose shift an older `refs` measured or that is older than `frame.json` (`run mapgen refs and brief`), and a replay older than `trim.json` (`run mapgen extract build`). A cached file's time is the later of its mtime and its stage's last line in the run's `log.txt`, since a rebuild that changes nothing leaves the file alone.

Amended 2026-12-18: **content, not times.** Committing a file changed its time, so committing `map.svg` after `check`, or `trim.json` after its replay, read as out of date. Now `compose` (of `zones/`), `check`, `refs` and `extract build` record, when they run, the git blobs of their inputs in the map's `zones/` folder and of what they made, in `made/<stage>.json` in the map's cache folder (`tools/mapgen/made.py`): compose the drawing, decor, labels and level height maps, and `map.svg`; check `map.svg`, and its report; refs `frame.json`, and `gamemap.json`; extract build `trim.json` (and, since 2026-12-20, what the owner's `exclude` notes mark, section 16). A stage drops its record when it starts, so one that fails leaves none. `ximap`, `review.composed` and `review.checked` (so `mapgen next`) compare those blobs with the files as they are: a commit changes no blob, so a commit alone never makes anything out of date; a changed input does. Only with no record (a stage run before records were kept, or another checkout), or a record of other files than those there now, do they fall back to the times above. The compose code's commit time still counts: new code is a real change.

**Output.** One PNG per type, all of one box and size, so a pixel is the same place in each; `--gridlines` draws the cells (heavy) and the 4 x 4 sub-cells (thin) with their names, `--ruler` a ruler in px round each picture. With several types a sheet sets them side by side, each panel ruled and titled with what its colours mean, a hatched NOT AVAILABLE panel for a missing one, at most 4096 px a side. stdout has one line per picture, its path, size and type.

**Missing data and exit codes.** A type whose data is not there is left out, with one line naming the type, the missing file and the step that makes it. 0: every type drawn. 2: wrong arguments, nothing drawn. 3: some types not available, the others drawn. 4: none available. A crash (1, with its traceback) is a bug.

**Not moved onto it.** The surveyor's `extract view` renders the 3D scene with a candidate trim, not files, so it stays. ~~`drawcheck`'s crops show the reference floor, which no `ximap` type may show in a sandbox, so they stay.~~ `sheets` makes the committed review sheets, which must stay byte-identical.

## 27. The reviewer and the review loop

**Changed 2026-12-19** (tooling plan, P5): notes files hold people's notes only, which may cite findings (`notes add --finding F012`, kept as `refs`). Besides its outputs each role leaves `out/replies.json`, `[{id, reply, text, changed}]` with `reply` one of `fixed`, `partly`, `refused`, `question`: its answers to the findings open for it, which agent-out adds to their history in `findings.json` (they close nothing; only the reviewer or a person does), and which the reviewer's next message names. A person speaks on a finding with `mapgen findings reply <map> F012 --by WHO --text T [--status S] [--severity V]`, which settles it; `findings list` and `findings render` read the file. `round.json` has `handoffs`: what the roles hand the reviewer, a word on an earlier role's work included (`for: ["cartographer"]` from the decorator), which only the reviewer makes a finding. The reviews of before were moved by `mapgen findings migrate <map>`: `migrated` in findings.json maps each `review-<loop>-<review>-<n>` to its new id.

**Changed 2026-12-19** (tooling plan, P4): the map's findings live in `findings.json` in its folder (`findings.py`), each with one id and its history. The reviewer gets that file and writes `out/review-delta.json`, its round: `new` findings, `changes` to known ones (by id, with a `why`), `notes`, `coverage`, `summary`; agent-out merges it. The older form, the whole list in `out/findings.json` with `review.md`, is still taken: a repeat keeps its id, what the list no longer holds is fixed. The loop ends when no critical, high or med finding is open for a role; otherwise every open finding goes out verbatim in the round messages, from the earliest role with one through the decorator, and no `fix` notes are written any more. Findings for `data` and `compose` are the owner's. A round that may have lost such a finding on the way in (a missing `new`, an entry that could not be read) is sent again as the same review, and uses up none of the 8. After the fixes for review 8 the loop ends, with those fixes unreviewed.

**Removed 2026-12-19** (tooling plan, P2): a loop has up to 8 reviews, and `check` is no step in it.

Added 2026-12-17, the owner's words: "Let's add the reviewer to the pipeline first. The reviewer can activate 3 times. After the decorator, the reviewer runs and the notes are passed to the earliest stage. Every stage runs after, including the Reviewer again until the reviewer finds no problems. After completing the fixes for the 3rd review, the reviewer is skipped and the loop ends (not rejected, but completed)." And: a map that finished can be reviewed again when Akaden or Spalose add notes before its PR is published. The owner's rule for problems: a review with any finding of medium severity or worse sends all its findings back, low ones included; a review with only low findings ends the loop, and they stay in the report.

**The role.** The reviewer is a fourth role, after the decorator, with the skill `remapster-reviewer` and the agent `.claude/agents/remapster-reviewer.md` (Opus, medium effort, like the others). It changes no map file; its findings become notes.

**Its sandbox**, `review-in/` in the run folder (`agent-in --role reviewer`), in px of the 2048 px map: the composed `map.svg` with every `.art` group taken out (no hand work), `roles.svg` (the same tinted by maker, `ximap_repo.role_svg`), `drawing.svg`, `decor.svg`, `labels.json`, the four notes files (the roles' and `reviewer.notes.json`), the brief, each layer's texture and height map, the water, the game map with the shift `refs` measured, `features.geojson`, `rooms.geojson` (22.8), `exits.json`, `frame.json`, the style and `ximap.py`, the skill, the three roles' instructions in `rules/` (all pinned), and `round.json`: the loop and review number, the notes to check first, this loop's earlier reviews and their findings, and the git blobs of the files reviewed. Never the old hand-drawn maps, `walkable.geojson`, `edges.geojson`, `floor.geojson` or `trim.json`. `verify` (L11) checks it like the others. In the sandbox `ximap` draws `map` from `map.svg` and `roles` from `roles.svg`; `skill/cells.py` is a thin loop that cuts one folder per drawn cell (the cell and its 8 neighbours at zoom 4: `map`, `roles`, `height` and `texture` of every layer, `original`, and the sheet), as WebP in `views/cells/`. Cells and sub-cells are named as `ximap` names them (`H-9/b3`).

**Its output**, in `out/`: `findings.json`, a list of `{agent, cell, severity, category, description}` (`agent` the surveyor, cartographer or decorator; severities `critical`, `high`, `med`, `low`; categories `missing`, `wrong`, `correctness`, `readability`, `design`, defined in the skill), and `review.md`, its report, which names every note `round.json` asks about.

**`agent-out --role reviewer`** checks the sandbox and each finding (its cell, agent, severity, category, and the leak rule), refuses when `review.md` leaves out a note it was asked about or when a reviewed file in `zones/` changed since `agent-in`, and records the review in `reviewer.status.json`. When the review sends its findings back, each becomes a note in the named role's notes file, through `notes.add_note`:

```json
{"id": "review-1-2-03", "by": "reviewer", "at": "2026-12-17", "kind": "fix", "units": "px",
 "severity": "med", "category": "readability", "text": "I-7/a1: The Westgate label crosses the terrace line ...",
 "why": "review loop 1, round 2: med readability", "applies_to": {"cell": "I-7/a1", "box": [1088, 832, 1120, 864]}}
```

The id is `review-<loop>-<review>-<n>`. A role reads its `fix` notes in its sandbox like any note (the surveyor's in px, marked so), fixes them, and names each id in a finding. The reviewer is the one role that writes notes, and only through `agent-out`. The report and the findings are kept in the run's `review/loop-<k>-review-<n>.md` and `.json`.

**The loop.**
1. After the decorator: `compose`, ~~`check`,~~ then the reviewer. On a map never reviewed, `agent-in --role reviewer` opens loop 1.
2. A review with a `med`, `high` or `critical` finding sends every finding back. The earliest role named reruns, then every later role, `compose`~~, `check`~~ and the reviewer again. A step undoes the ones after it (a decorator rerun after `compose` means `compose` again).
3. A review with only `low` findings, or none, ends the loop as completed at once. Low findings stay in the report for the owner.
4. ~~A loop has at most 3 reviews. After the fixes for the 3rd (the roles, `compose` and `check`), the loop ends as completed without a 4th review: not rejected. The run is then ready for the owner.~~

A failed stage within a step waits for the coordinator, who reruns it or accepts it (22.7): at most 3 extra runs per stage per review loop, after which only an accept goes on. The loop's own reruns after a review are new steps, not failures, and use none of them. ~~A failing final `check` is a failure too: the coordinator reruns a role or accepts the check, and only then does the review come.~~

**`reviewer.status.json`**, in the map's folder, written only by `review.py`: per loop who opened it and why, the notes it checks first (`new_notes`: every note not seen when the last loop ended; all of them in loop 1), and per review its findings, whether it sent them back, the steps to redo and those done; and how the loop ended. Earlier loops stay on record; each loop has its own count. `stale` and `notes` print a line on it; `notes` checks its format, its count and the leak rule. It is not an approval and makes no role stale; the `fix` notes do, through the role's notes blob.

**What comes next: `mapgen next <map>`.** One command gives the runner the next step, why, and its commands, so the order is not left to memory. Before any loop: the first role whose last run, pending entry or approval does not hold its inputs as they are now (`agent-out` now records the input blobs of each run), then `compose` (map.svg missing, or older than the drawing, decor or labels), ~~then `check` (no report newer than map.svg),~~ then the reviewer. Amended 2026-12-18: "older" and "newer" are by content, the blobs `compose` and `check` recorded (section 26), so committing `map.svg` after the check leaves `next` where it was. During a loop: the steps left of the last review, then the next review. After it: `done`, ready for the owner, until inputs change. Whenever a stage has an open failure, the next step is `decide` on that stage, with its errors and both choices (22.7). If only notes changed since the last loop ended, the next step is a new review loop, not the roles; a loop's end records each role's inputs, so a note the review found the map already follows sends no role back. `agent-out`, `compose` and `check` record their step in the open loop.

**Starting again at review.** On a finished map, people add notes with `mapgen notes add <map> --role R ...` (`--role reviewer` for something only to look at, `reviewer.notes.json`), then `mapgen review <map> --by WHO [--why ...]` opens a new loop of ~~up to 3 reviews~~. The reviewer checks the existing map against each new note first and sends back what it finds the same way.

| command | what it does |
|---|---|
| `next <map>` | the next step on the map, why, and its commands; on a failed stage, the errors and both choices |
| `accept <map> <stage> --by WHO --why '...'` | the coordinator lets a failed stage through (22.7) |
| `agent-in <map> --role reviewer` | build or refresh `review-in/`; refused unless a review is next; opens loop 1 on a map never reviewed |
| `agent-out <map> --role reviewer` | check and record the review, write the `fix` notes, print what is next |
| `review <map> --by WHO [--why W]` | open a new review loop on a finished map |
| `notes add <map> --role reviewer ...` | a person's note for the reviewer to check |

## 28. Agent tools: `svgq`, `measure profile` and `measure treads`

Added 2026-12-18, approved by the owner from an audit of the Southern San d'Oria (230) run. In that run every role wrote its own throwaway scripts for the same jobs: the reviewers listed drawing.svg's elements by box or id with regular expressions (one missed every element whose lines crossed the box without a point in it, another took the `d="` at the end of `id="` for path data until it was fixed), the decorator wrote a floor reader, a height sampler, a label-box search and contour treads, and the fix runs edited the SVG by string replacement (`scratch/edit*.py`, `fix_r3.py`), one of them after `chmod u+w` on a placed file. These tools replace them.

**`svgq.py`** (`tools/mapgen/agent/`) is placed in every role's sandbox, pinned like `ximap.py`, and runs in the repository on any SVG given with `-f`. It reads a file by element in px of the 2048 px map, whatever its viewBox (curves, arcs and transforms included), and prints text or `--json`:
- `list [--box X0 Y0 X1 Y1] [--layer L] [--area A] [--points]`: id, element, layer, area group, bounds and point count of each element whose geometry meets the box; `show ID...`; `at X Y [--r R]`, nearest first, with whether the point is inside; `floor LAYER`: the union of a layer's floors (`L1`, `rooms`, `context`, or `all`~~, what decorcheck counts as drawn floor~~), as WKT or GeoJSON.
- `rm ID...`, `set ID KEY=VALUE...`, `add AREA XML [--after ID]`: edits to a file in an `out/` folder only, never a placed input; an id that is wrong writes nothing; the file is written beside itself and renamed over, so a hardlinked original is untouched.
- `lint`: wall ends with no other wall within 3 px are free; a free end within 2 yalm of another wall is a gap (they nearly meet), one facing another free end within 8 yalm is an opening, one near an exit (`exits.json`), a zone line or door (`features.geojson`), ~~a stair flight (decor.svg) or~~ a seam between two floor pieces is fine, and the rest are loose ends; walls under 2 yalm are stubs; floor pieces under 4 yalm² and parts narrower than 1 yalm are slivers. ~~Advice only: drawcheck decides.~~
- `diff [OLD NEW]`: added, removed and changed elements by id (bounds before and after, how far it moved, class, layer and area changes), and labels by id. Without files, each placed file against its copy in `out/`, else the copy in `previous/` against the placed file: the reviewer's sandbox keeps the `drawing.svg`, `decor.svg` and `labels.json` the last review saw in `previous/` when `agent-in` refills it.
- `labels`: each label's text box as compose lays it out (the label classes' sizes in `docs/style/tokens.json` and `draw.label_layout`, which a test compares with svgq's copy), the horizontal grid lines through it, the walls it crosses, and the other lines, labels and leaders it touches. `labelspot`: boxes for a label (by id, by text and type, or by size) near a point or in an area or element, between two grid lines and clear of every line of the drawing and decor, every building and every other label and leader, nearest first, with the `offset` to write.

**`measure.py profile`** samples each layer's height at N + 1 points along a line. ~~**`measure.py treads`** draws a flight in a box: a plane fitted to the layer's heights gives the climb (snapped to the map's sides or diagonals within 5°), treads run square to it every `--every` px (at least 8) across the stretch that climbs, cut to the drawn floor and the box; `--curved` takes straight pieces of the height contours instead, for a flight that turns. Each tread is checked as decorcheck checks it (TREAD_ANGLE, FLAT_SLOPE, ON_FLOOR, TREAD_NEAR) and dropped with its reason when it fails; the flight is printed as SVG or written into an area group of `out/decor.svg` (`--into`, `--area`), replacing a flight of the same id.~~

The cartographer's, decorator's and reviewer's skills name these tools where the agents wrote scripts before.

## 29. Fixes after the Southern San d'Oria run

**Changed 2026-12-19** (tooling plan, P4): `mapgen run <map>` takes a run one step on and launches the role sessions itself (`claude -p`, one session per role for the whole run, resumed each round; `run.py`); `mapgen wait <map>`, in the background, goes on until the run ends or stops for the owner. `mapgen advance <map> [--done ROLE]` is the same step for agents started by hand. It keeps no standing process: everything is in the run folder (`run.json`, `sessions/<role>-r<k>.msg`, `.json` and `.err`) and the status files, so both can be stopped and started again. A session that fails stops the run, and `mapgen run` resumes it with the same message. On a new run folder it runs the data stages first; at the end it runs `check` and `sheets`, commits the sheets and writes `pr/body.md`, `pr/timings.md` and `timings.tsv` (`mapgen timings`). `mapgen decide <map> --what W --why Y --by WHO` logs a decision for the owner; it reaches no role. What loads a zone's geometry runs under the machine's lock, `heavyLock` in `local.settings.json` (default `/tmp/remapster-heavy.lock`), so `run` and `wait` must not be wrapped in it.

**Changed 2026-12-19** (tooling plan, P3): sandboxes persist for the whole run. `agent-in` makes a role's sandbox on its first run and refreshes it after: only changed inputs are rewritten, old copies go to `previous/r<k>/` and `previous/<name>`, and out/, scratch/, views/ and notes stay (an output a person changed in zones/ since the role's last refresh or `agent-out` replaces out/'s copy, once; one changed while the agent works stops `agent-out`, which then copies nothing and names both files). What would be placed is checked first: a refused `agent-in` changes nothing. A sandbox with work in it but no MANIFEST.txt is refused, not started over. Placed files are copies, not hardlinks. `--from-failed` is the same as a plain `agent-in`; `--force` starts over. START.md and the round message come from one generator (`session.py`), run.json records the run, and `mapgen advance` waits for the done signal (`--done <role>` or `<run>/sessions/<role>.done`).

Added 2026-12-18, from the audit of the first full run with the reviewer (230, map 1). Each point is one change.

**Doors: a room outline is open at its doors.** The cartographer leaves an opening at each door, in the wall or in the room's outline; ~~the decorator puts a door symbol in each opening.~~ A room is one outline in `interiors`, open at each door and nowhere else: an open polyline or path that follows the room with a gap across each door's box. ~~`drawcheck` treats such a line as closed across those gaps (it bridges the ends that lie in door boxes, each grown by `door_near`, and takes the room's floor from the face they close), so the rooms check counts it as one closed room; a gap anywhere else is still an open line and an error. The door check stays: a wall through a door's box for more than 0.5 yalm is an error, and a room outline drawn shut across a door's box is a warning. `decorcheck` requires a door symbol (a `door` stencil, or on an old drawing its own symbol) within `door_near` of every door.~~ The reviewer gives a room outline with no opening at a door to the cartographer, ~~and a missing door symbol to the decorator~~.

**Fix runs start from a writable copy.** `agent-in` copies the role's previous outputs (those it places in the sandbox) into `out/`, writable, and records them in `MANIFEST.txt` as `# seeded:`. A fix run edits them in place. A sandbox whose `out/` holds only the seed holds no work, so `agent-in` rebuilds it without `--force`. The reviewer gets no seed.

~~**agent-out's own check decides.** `agent-out` runs the role's check (`drawcheck`, `decorcheck`) uncounted on `out/` as it is; that run decides, whatever the last counted round saw. The cap of 3 counted rounds stays. The skills say not to spend a round only to confirm that nothing changed.~~

~~**A pending floorplan is not the agent's business.** `decorcheck` no longer warns that the floorplan waits for the owner's check. `mapgen next`, `mapgen stale` and the PR summary show each pending role.~~

**The reviewer's pictures are cut by agent-in, in parallel, with a cache.** `agent-in --role reviewer` runs `skill/cells.py`, which cuts the cells in up to 6 processes and keeps the height, texture and original pictures in the run's `cells-cache/`, keyed by the sha of their input files (and of `ximap.py` and `cells.py`); a later review reuses those whose inputs did not change and recuts the map pictures. On 230 (60 cells) cutting took 284 s before, 68 s with an empty cache and 27 s with a full one.

**`mapgen advance <map>` drives a run.** It is the normal way to run the pipeline. In one command it: ends the agent in flight (the role whose last `agent-in` in the run's `log.txt` has no `agent-out`), records the agent's wall time from `agent-in` to now in `log.txt` (the reviewer's starts after its pictures are cut), runs `agent-out`, records the outputs as pending (`notes pending`), and commits the stage's files as the owner; then it runs the data steps that come next (`compose`, `check`), runs `agent-in` for the next agent and prints the exact prompt to give it. The owner is `ownerName` and `ownerEmail` in `local.settings.json`, else git's `user.name` and `user.email`; nothing is written in the code. `commitTrailer` in `local.settings.json`, if set, ends each commit message. It refuses to end an agent whose `out/` holds only the seed. It stops and prints `mapgen next`'s choices when a stage fails (22.7; `advance --rerun` reruns the role from its failed work, `mapgen accept` lets it through and a later `advance` goes on), and when a review loop ends.

**Wrappers.** The repository root has `mg` (mapgen), `mgpy` (Python with every package the tools need: numpy, shapely, scipy, pillow, pyyaml, jsonschema, lxml, moderngl) and `xi` (ximap on the repository's maps), with `.cmd` twins for Windows; each runs `uv run` from any folder. `agent-in` writes the same three into each sandbox (`xi` only for the roles that see pictures), bound to that sandbox and the repository, so an agent never changes folder or types the `uv run` line. The skills and the agents use them. Python's own name `py` is taken by the Windows launcher, hence `mgpy`.

**ximap.** A map is `1` or `map1`. `--zoom` takes any whole number from 1 to 16. When a cartographer or decorator asks for `map` and its sandbox has no preview, `ximap` runs `mg compose <map> --preview` first.

**The brief folds what is done.** Notes that are done, and earlier rounds' findings with the role's answer, go in a short `## Done` list, one line each with the note's id; open notes stay in full. On 230 the brief went from 40.4 KB to 30.6 KB.

**The reviewer's notes files.** The reviewer skill says the notes files are in the sandbox only when `round.json` lists notes.

## 30. Wall lines from the textured geometry

Added 2026-12-19. The owner compared, on all eight cities (230, 231, 234, 235, 239, 244, 245, 246), wall lines traced from the navmesh, from the height maps and from the textured geometry, and chose the textured geometry: "way better than the others and a great starting point for the cartographer". The tracer becomes part of the surveyor's replay, and the cartographer starts from its lines.

**Where.** `extract build` traces each layer of `trim.json` after its texture and height maps and writes `<work root>/cache/<zone>/map<N>/extract/walls.svg` (not committed: it is derived from the DATs). `extract walls <map>` traces them again alone. The file is on the 2048 px frame: one group `walls-<layer>` per layer, each line a `<path id="wall-t<h>" class="rm-s-wall_built" data-layer="walls" data-trace="<layer>" data-h="...">` with its median height in yalm. The id is made from the line's content (plan D.1, 2026-12-19): `<h>` is 5 hex digits of a hash of the layer, the line's two ends (a closed line: its bounds) and its length to the pixel, with `x2`, `x3` after it when hashes collide (ordered by the lines' points). The same trim traces to the same ids, and a retrace keeps the ids of the lines it does not change. The root carries `data-trace-sha` (the first 12 hex of the sha256 of the file after its first line), and `agent-in` records it in MANIFEST.txt (`# walls:`). The drawing keeps a traced line's id when it copies, moves, straightens or cuts it (`.1`, `.2`) or makes it a ledge (`ledge-t<h>`): `layout.PIECE`; `svgq traced list` and `svgq traced copy` work from them. The layers are traced in parallel, one forked process each; the file is byte for byte the serial trace's (245: 87 s to 52 s; 246: 77 s to 45 s). `cover.json` in the run's `extract/` records each layer's counts per step, time and hard checks under `walls`. `agent-in` gives `walls.svg` to the cartographer and the reviewer. `ximap`'s type `walls` draws a layer's lines in magenta over its texture map, in the repository and in the cartographer's sandbox: the surveyor's review looks at it.

**How** (`tools/mapgen/geolines/`). The source is the visual meshes of the scene, trimmed per layer exactly as the texture map is (drops, keeps, the cut rebuilt from the trim; the bake's spans are read only to rebuild that cut). Alpha-tested and blended submeshes and the trim's scenery are left out. A line is where a floor-ish triangle (slope up to 35°) meets a wall-ish one (60° or more), plus open floor edges with nothing beyond them. Each piece must stand 1.5 yalm over the floor it meets or drop 1.5 yalm off it, have floor 1.5 yalm in on one side, lie under the layer's cut and no more than 8 yalm under the top surface, and fall inside the frame. The pieces are chained into lines, columns along walls are flattened and those in corners cornered, and lines too small for walls are dropped. Then, in rounds (at most 4) until the hard checks pass: of two lines side by side (closer than 5 px, within 30° of parallel) the piece of the one that does not face floor goes; of two lines that cross on one level (heights within 2 yalm) the smaller piece goes; ends closer than 2 px on one level become one shared point; a corner within 10° of a right angle is squared by moving its point alone, at most 1 px; and last, the lines are tidied (Akaden, 2026-12-19): end hooks and clipped corners under 1.5 px go (a clipped corner becomes the corner its two sides meet at), jogs, nicks and near-straight runs within 0.75 px of straight become straight (Douglas-Peucker), tiny jogs go (Akaden, 2026-12-19: a staircase of two or more segments under 2.5 px becomes the segment between its ends when it stays within 1.5 px of it, and a step under 2.5 px between two runs parallel within 15° goes by putting the shorter run on the longer one's line, when no point moves more than 2.5 px; on 246 this took the 1 to 2 px steps from 127 to 8 and the stepped corners from 68 to 6), a free end within 1 px of another line on its level is put on it, and every point is rounded to a whole pixel, shared points staying shared and segments within 1 px and 5° of upright or level staying upright or level; repeated points and lines that collapse go. Nothing else moves a line. The tidy moves a line at most 3.6 px by construction (2.6 px before the tiny jogs), and on 245 and 246 every drawn point is within 1.6 px of the lines the rounds start from. The cutoffs and their reasons are the constants at the top of `detect.py`, `clean.py` and `walls.py`.

**Hard checks**, per layer: no crossings on one level, nothing side by side, no two ends of different lines within 2 px on one level, and every point a whole pixel. Squared corners are exactly 90° before rounding; rounding keeps those of upright and level walls exact, and others within a few degrees. On the eight cities every layer passed after 2 or 3 rounds, in 6 to 70 s a layer, before the tidy step; with it, 245 and 246 pass (the other six are not yet rerun).

**Decided by the owner (2026-12-19).** No filter by the bake's reachability. Lines round geometry nobody walks stay (the ground planes under 235's river and 231's moat, 239's outer terrain tiles, 244's ring scenery when its trim does not tag it), and missing bridge edges stay missing: the cartographer cuts and adds.

**The cartographer** (its skill) keeps, cuts or adds lines, and never moves one it keeps: a line is where the geometry puts it. Its aims, in the owner's words: "making sure everything is readable, that walkable areas are well-represented, and the artistic choices of the original map (related to walkable area) is maintained". The straight-run and whole-px rules of 9.2 apply to the lines it adds.

## 31. A perspective view from a place on a map: `view`

Added 2026-12-19, asked by the owner: a picture of the textured geometry from a place on a map, at a horizontal and a vertical angle. `view <zone> <map> --at X,Y --yaw DEG [--pitch DEG] [--fov DEG] [--size WxH] [--level Ln | --height YALMS] [--out PATH]` (`tools/mapgen/view.py`; usage, conventions and limits in `tools/mapgen/README.md`).

**What it draws.** The full scene: every placed zone and sub-area mesh, roofs and overhangs included, never a trim (the untrimmed scene of section 16, `<cache>/scene.pkl`). Render state as the texture map (section 7) with a perspective camera, the depth test and no cut.

**Conventions.** X, Y are drawing pixels (2048 a side, y down). Yaw is clockwise from the map's top (north); pitch 0 is level and negative looks down; the field of view is horizontal. The camera stands 1.5 yalms over the lowest walkable floor at the pixel (the level rasters and the bake's reached floor spans), over level n's floor with `--level Ln`, or at `--height` yalms.

**Where.** `<work root>/runs/<zone>/map<N>/views/`, with a JSON sidecar; never the repository (Q1).

## Review responses

Round 1 (`v2-round-1.md`, verdict revise). Every finding was applied, except where noted below.

- **B1.** Applied. Coverage is measured on the core, and edge covered against the reference outline, which uses the same nook and post rules the agent is given. Edge covered is tightened to p95 ≤ 1.5 yalm. An over-detail warning is added, with its numbers taken from attempt 1 (265 vertices per 100 yalm).
- **B2.** Applied. `agent-in` gets `exits.json` (exit rules only) instead of the ornament file. Attempt 1's agent labels are removed in build step 1. The brief never carries the findings. L11 adds the grep.
- **M1.** Applied as `compose --preview`.
- **M2.** Applied: `view.py` ships in `agent-in`, `drawcheck` writes crops at its error locations, and PROMPT.md works in 64-unit tiles.
- **M3.** Applied: treads are stylised at 2 map units or more, the tread count compares against that, short town flights may be skipped, and L8 covers the stairwells.
- **M4.** Applied: `texture` writes the visual mesh's depth and detection runs on colour or depth. The window is 4 yalm, and a 245 test covers a flight whose collision is smooth. This keeps the owner's rule: the depth comes from the texture render's own meshes, not from the collision or its height map.
- **M5.** Applied: an area gate (98% of level-0 walkable pixels textured), a written fallback (render what decodes, R0 as the picture, `steps.py` kept), and sub-area meshes rendered.
- **M6.** Applied, and listed as Q13.
- **M7.** Applied: flat tone per region split by the agent's walls in towns, isobands only inside regions whose spread covers more than one band, and in fields.
- **M8.** Applied. L9 is "lighter across bands, otherwise not darker", sampled clear of the shadow. L12 is now vertex density, short-segment share and axis share, computed by one piece of code for both attempts.
- **M9.** Applied: `drawcheck` calibration and the MMB probe are build step 2.
- **M10.** **Partly disagreed.** The review says the game map has no shop names. It has them: the client map of 245 (`ref/game.png`, the third panel of the attempt-1 side-by-side) prints Holy Owen's Square, the Chamber of Commerce and Industry, the Lower Auction House, Neptune's Spire Inn, Market Bridge and the shops. The owner lists the game map as an agent input, so its printed names are a legitimate source. The agent must cite the source of every label (9.2), and a data source for names is listed as Q14.
- **Minors 1-15.** Applied:
  1. The shadow test expects zero at 8 yalm.
  2. The grid table covers scales 1-4, with 0.45 yalm per pixel at most.
  3. Height min and max are per level, and the float rasters are used when present.
  4. `imgio` writes RGBA gray, `exact`, `method=1`.
  5. The format rule is scoped to `zones/`.
  6. Tiles are read by window.
  7. `agent-in` uses hardlinks.
  8. The probe checks the vertex-colour scale.
  9. Walls-on-the-edge covers `walls-hidden`, only kind `walkable` counts, and doors use the `door` stencil.
  10. The committed files are listed, with deterministic writes.
  11. Removals are ordered.
  12. No files for levels without floor.
  13. `shading.height.high` is about white.
  14. `zones/README.md` is updated.
  15. Rasterising for the addon is named as a later step.

Round 2 (`v2-round-2.md`, verdict revise). Every finding was applied as suggested, and nothing else changed:
- **N1.** The L11 grep runs only on files generated for the map. Copied documents are pinned by their git blob hash instead.
- **N2.** Tone regions exclude stair polygons, and wall gaps under 2 yalm are closed first. Stairs get a tone ramp, and a test is added.
- **N3.** The stencil path is fixed.
- **N4.** A tread outside a region is a warning with a note, not an error.
- **N5.** In the fallback, the stair regions come from the `steps` flights. (Both are gone since section 20.)
- **N6.** The brief gives the game map's shift, and `view.py --shifted` applies it.
- **N7.** Files placed in `agent-in` are read-only.
- **N8.** Q2's sizes are corrected.
- **N9.** The Q table is joined.

Round 3 (`v2-round-3.md`, verdict approve). The five minors were folded in during build step 1:
- **m1.** L8 allows treads outside a stair region with a note the reviewer accepts.
- **m2.** All writers write a temporary file and rename it, so a read-only hardlinked original can still be replaced. `imgio` does this from step 1.
- **m3.** Stair polygons are clipped to the drawn floor. A stair that does not sit between exactly two regions, or has no `up`, takes its end tones from the height raster.
- **m4.** `agent-in` copies `frame.json` without its check settings, and the grep's whole-word rule is written down.
- **m5.** Wall-gap closing works on a copy and never changes the walls or doors.
