# Map generation pipeline: spec v2

Status: draft v2, revised after review round 1, 2026-12-14. Nothing in this version is built yet. It replaces [SPEC-v1.md](SPEC-v1.md), which was built as steps 1-5 and produced [Lower Jeuno attempt 1](reports/245-attempt-1.md).

## 0. Why v2

Attempt 1 traced the walkable area and drew that trace as the map. The result was what the owner feared: every nook and cranny of the collision mesh became a wall, and the map did not read like Spalose's ruled lines. v2 changes who draws:

- **Scripts measure.** They produce data: the walkable area, heights, levels, doors, exits, stairs, a high-resolution texture map, and the game's own map. They also check the drawing against that data.
- **An agent draws.** It starts from an empty SVG and draws the map freehand, using that data. It simplifies edges and chooses how to render each part, within the style sheet.
- **The checker keeps it honest.** It compares the drawing with the data under fixed tolerances, so the drawing cannot drift away from where players can walk.
- **Spalose's map is the target, never an input.** The agent never sees it. It is used only afterwards, in `check` and in review.

Height becomes part of the look. Higher floors are lighter, lower floors darker, and drops get a shadow that fades away from the edge.

**Amended for attempt 3 (2026-12-15, owner direction after attempt 2).** Attempt 2's agent simplified `walkable.geojson` by script, so its walls still followed the mesh. Three changes:
- **The agent draws from pictures.** It gets the texture map, the height map and the game's own map, not the walkable area as vectors. The walkable area is `drawcheck`'s reference only (9.1).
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

- **Height grid** `G_d`. The height map uses it. It is the smallest power of two from 2048 up with a pixel of at most 0.45 yalm:

  | scale | records | `G_d` | `G_t` |
  |---|---|---|---|
  | 4 | 170 (245) | 2048 | 8192 |
  | 3 | 1 | 2048 | 16384, tiled |
  | 2 | 421 | 4096 | 16384, tiled |
  | 1 | 89 | 8192 | 32768, tiled |
- **Texture grid** `G_t = G_d · m`. The texture map uses it. The factor `m` is the smallest power of two with at least 12 px per yalm. For 245 that is m = 4: 8192 px, at 12.8 px per yalm, so a 0.3-yalm tread is about 4 px wide. The largest allowed `G_t` is 32768; anything over 16383 px is tiled (section 5). Stages that read a tiled image (`stairs`, `drawcheck`, the viewer) read only the tiles they need, never the whole image: at 32768 that would be 3.2 GB of RGB.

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
      stairs.geojson               stair regions found in the texture map (section 8)
      brief.md                     generated facts for the agent
      texturemap.L0.webp  .json    textured top-down render per level (texture grid), tiled as texturemap.L0.<row>_<col>.webp above 16383 px   [not in git]
      texturemap.full.webp .json   the same with no cut (roofs)                         [not in git]
      gamemap.webp      .json      the client's own map, decoded                       [not in git]
      drawing.svg                  the agent's drawing
      labels.json                  the agent's labels (ornament entries)
      map.svg                      the composed map, committed after review
```

**Rules:**

- **Indexes.** `map<N>` is 1-based (Remapster's map number). `L<k>` is 0-based (level 0 is the lowest floor). A level with no floor gets no file of any kind.
- **Committed**: `frame.json`, the four geojsons, `brief.md`, the height maps, `drawing.svg`, `labels.json` and, after review, `map.svg`. Stages write them deterministically (sorted keys, fixed float rounding, the same WebP settings), so a rerun on unchanged input leaves no diff.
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
- **Not in `zones/`**: anything that shows Spalose's art. `check` writes its comparisons to `build/` only.

## 5. Image formats

**Every image in `zones/` is lossless WebP**, 8 bits per channel, with a sidecar JSON. Nothing is stored lossy. Caches and previews in `build/` (R0, `check` images, previews) may be PNG or NumPy files; they are not stored data. Walkability and climb checks do not use a stored image: they read the bake data (`walkable.geojson`, the Recast spans and reach in `build/`) directly.

- **Pictures** (texture map, game map, previews): RGB or RGBA.
- **Height map**: one file per level, stored as RGBA with R = G = B (WebP has no grayscale) and converted back on read.
  - The value is `h = min + v / 255 · (max − min)`, where `min` and `max` are **that level's** lowest and highest floor in yalm, both recorded in the sidecar.
  - Alpha 0 is nodata (no floor of that level).
  - For 245 one step is about 0.1 yalm; a field level spanning 150 yalm gets 0.6-yalm steps.
  - The 8-bit file is the data of record, and the agent reads it. `stairs` (for `up`) and `compose` (for shading) read the float rasters in `build/` when they exist, and the 8-bit file otherwise.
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
| `heights` | v1 6.5, written as 8-bit WebP per level with min and max in the sidecar, only for levels that have floor in `walkable.geojson`. The float rasters stay in `build/`. The hillshade is computed in `compose`, not stored. | `heightmap.L<k>.webp` |
| `texture` | **new**, section 7 | `texturemap.L<k>.webp`, `texturemap.full.webp` |
| `stairs` | **new**, section 8, from the texture map only. It replaced v1 6.7 `steps`, removed in build step 4. | `stairs.geojson` |
| `refs` | game map as WebP. Spalose's art goes to `build/` only, for `check`. | `gamemap.webp` |
| `brief` | generated facts for the agent (section 9.1), from the data stages only | `brief.md` |
| `render` (R0) | as v1 6.9 R0, a debug view in `build/` only | (cache) |

`all` runs these stages in this order: frame, collision, bake, reach, features, walkable, heights, texture, stairs, refs, brief. The agent comes next, then `drawcheck`, `compose` and `check`.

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
- Besides the colour, `texture` writes the render's own depth, the **visual mesh's height**, to `build/mapgen/<map>/texture/L<k>.depth.npy`. The visual mesh has real steps where the collision is a ramp, so `stairs` can use it (section 8).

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

**Probe result (build step 2): go.** On 245 all 758 drawable meshes (219 of the zone's 226, the rest collision-only, plus 539 in the 13 sub-areas) decode by the direct path, all 98 zone texture sections and 177 sub-area textures decode, and 99.72% of level-0 walkable pixels are textured at 2048 px (0.5 s on the GPU). The report is `docs/mapgen/reports/245-step2.md`.

**Fallback.** When the gate is missed:
- `texture` renders what decodes and writes the footprints of failed meshes to the brief.
- `agent-in` gets R0 (`build/`, as WebP) as the picture where the texture map has holes.
- Stairs come from what does render. `steps.py`, the collision stair source this fallback first kept, was removed in build step 4 after 245 passed the gate and the `stairs` tests; a map that misses the gate goes to the owner before its stairs are trusted.
- The probe's numbers go to the owner with the fallback in place, so work does not stop.

**Tests.**
- A synthetic textured quad renders at the right place and size.
- The level-0 cut drops a synthetic roof.
- On 245, the render covers the walkable area, and the treads of the stairwell at the Upper Jeuno exit show as periodic stripes in colour or depth (section 8).

## 8. Stairs

**Stairs are found in the texture render only**, not in the collision or the collision height map. FFXI collision often makes visible stairs a plain slope. The texture render shows the treads in two ways: the colour, and the visual mesh's own depth. Anything that is not found as stairs is drawn as plain floor: a ramp gets no treads.

**Detection.** Run per level, inside that level's walkable area from `walkable.geojson`, on two signals:
- the luminance of `texturemap.L<k>`;
- the visual depth `L<k>.depth.npy` (section 7).

Risers are vertical, so they are invisible from straight above. Many treads share one texture and one vertex colour, so the colour may show nothing where the depth still steps.

1. **Stripe windows.** In windows of 4 × 4 yalm, stepped by 1 yalm, compute the stripe direction with a structure tensor and the period with a 1D autocorrelation across the stripes, on each signal. A window is a stripe window when, on either signal:
   - its autocorrelation peaks at a lag between 0.25 and 1.2 yalm, with a value of at least 0.35;
   - its stripes run in one direction: coherence at least 0.6, so a square paving grid does not count.

   The 4-yalm window holds at least 3.3 periods at the longest lag.
2. **Regions.** Group neighbouring stripe windows with the same direction (within 15°) and period (within 25%) into regions of at least 2 yalm². A region must hold at least 3 periods along the stripes' normal.
3. **Record.** For each region:
   - its polygon, the minimum rotated rectangle of the windows;
   - the tread direction;
   - the period `tread_yalm`;
   - `treads`, the region's length across the stripes divided by the period;
   - which signal found it (`colour`, `depth` or both);
   - the score.

**Climb direction.** This is not part of detection. Once a region is found, `up` is read from the height raster at its two ends, as the direction towards the higher end. It is left empty when the ends differ by less than 0.2 yalm.

**False positives.** Striped paving, railings seen from above and roof tiles can look like treads.
- Detection runs only inside walkable floor, which keeps roofs out.
- The coherence rule drops grids.
- Depth stripes are much harder to fake than colour ones.
- Regions are listed in the brief with their scores, and the agent confirms each one before drawing treads.

**Output.** `stairs.geojson` holds features of kind `stairs`: the polygon, `treads`, `tread_yalm`, `direction` (map degrees across the treads), `up`, `level`, `signal` and `score`.

**Steps.** v1's riser-triangle `steps` stage was removed in build step 4, once `stairs` passed its tests. Any rise taller than `climb` is still an edge in `edges.geojson`, not a step.

**Tests.**
- Synthetic, on a flat floor:
  - colour stripes give one region with the right period, direction and count;
  - a stepped depth with plain colour gives the same region;
  - a square tile grid gives nothing;
  - plain texture with flat depth gives nothing;
  - stripes outside the walkable area give nothing.
- On 245:
  - the stairwell at the Upper Jeuno exit and the flights down to the sunken middle are found, with tread counts within ±2 of attempt 1's flights;
  - at least one flight whose collision is a smooth slope is found. Step 4 picks it by comparing the visual depth with the collision height, and names it in the test.

**As built (build step 4).** `stairs.py` follows the steps above, with these details the first 245 runs called for:
- A window's pixels are its walkable floor where the visual depth is within 0.5 yalm of the collision height (`NEAR_FLOOR`; railings, lamps and café tables drop out, treads over a smooth slope stay), joined to the window's centre through neighbours less than 0.6 yalm apart (`MAX_STEP`; a flight without the street above its side wall or the pit below it). At least 40% of the window must be left.
- The autocorrelation is taken on the first difference of the profile: risers become a spike train and stripes stay stripes, while a ramp, a lighting gradient and the bend where a flight meets flat floor drop out. The peak must also stand 0.2 above the lowest value before it.
- A depth window must climb at least 0.1 yalm per period (v1's `MIN_RISE`), so relief on flat paving is not a flight.
- Window directions lean towards a flight's sides, up to 10°. Each region searches 10° either side for the direction whose mean profile across it is sharpest.
- The tread count is the number of rises in the region's median depth profile, one per tread as v1 counted step lines, and the rectangle runs from half a period before the first rise to half a period after the last. A colour-only region keeps the span of its stripes and counts length over period.
- A depth region's rises must be one height: their spread (std over mean) at most 0.2 (`EVEN_RISE`). Rock ledges on West Ronfaure's cliffs step irregularly and are dropped (90 of 97 regions there); every flight on 245 and 230 has rises within 0.2, most within 0.05. Even spacing is not required: flights with a mid landing have one long gap.
- A window stops at the spread and coherence tests before its profile is built, and the autocorrelation is computed for all lags at once. 245 takes 5 s; a scale-1 field (West Ronfaure, 32768 px, a few hundred thousand windows) takes minutes.
- Regions with the same direction and period within 2 yalm of each other are joined (`MERGE_GAP`): a wide flight around a plinth, the pieces of the curved west bridge.
- The polygon is the rectangle along the stripes, not a minimum rotated rectangle, so its length across is the flight's.

**Result on 245.** 12 regions in 5 s, no false positives. Each is one of attempt 1's 14 flights, with the same climbing direction and a tread count within 2: the Upper Jeuno stairwell 16 (attempt 1: 16), the six flights down to the sunken middle 24, 24, 24, 24, 24 and 21 (24, 24, 24, 23, 24 and 22), the flight at (319, 231) 16 (16), the curved west bridge 14 (12) and three 4-tread flights. The planked bridges and the paving give no region. Missed: two 4-tread flights, one among café tables at (263, 226) where the window coherence stays under 0.6, and one with 0.11-yalm rises at (274, 203). **245 has no flight whose collision is a smooth slope inside its walkable area**: along every region, the collision and the visual depth both put all of the rise in steps. The bridges whose planks might hide a ramp are not walkable on level 0. The smooth-slope flight the test names is on Southern San d'Oria (230) instead: the wide flight west of the central plaza at map (214, 262), whose collision is one even 4-yalm ramp and whose visual mesh is nearly one too, found with 16 treads. A synthetic flight tests the case as well.

## 9. The agent's drawing contract

### 9.1 Inputs

The agent works in a sandbox folder, `build/mapgen/<map>/agent-in/`. The `agent-in` stage fills it with exactly these files, so what the agent can see is defined by the folder, not by trust. Large files are hardlinked, not copied: there are up to about 400 MB of texture maps per map. Symlinks are not used, since they would point outside the sandbox. Every file `agent-in` places is made read-only, so a scratch script cannot change an original in `zones/` through a hardlink. A hardlink shares the inode, so the original becomes read-only too. Every writer (`imgio` and the geojson and JSON writers) therefore writes a temporary file and renames it over the target, which works on a read-only file in a writable folder. Only `out/`, `scratch/`, `views/` and `preview/` are writable.

| file | why |
|---|---|
| `PROMPT.md` (from `tools/mapgen/agent/`) | the contract below, the same for every map |
| `view.py` (from `tools/mapgen/agent/`) | the viewer: crops of the texture map, game map and height map (9.3) |
| `frame.json`, `brief.md` | the map, its levels and height ranges, doors, exits, stair regions with scores, warnings, and the game map's measured shift against the game transform (for 245 about (1, 16) px at 2048) |
| `texturemap.*`, `gamemap.webp` | what the place looks like, and the game's own map (which also names places and shops) |
| `heightmap.*` | the floor height per level; where it has no value there is no floor on that level |
| `features.geojson`, `stairs.geojson` | boxes and points: doors, exits, sub-areas, markers, stair regions (found in the texture map) |
| `gallery/` | the style examples of 9.5, from other zones |
| `style/` (copies of `docs/style/style-sheet.md`, `docs/style/tokens.json` and `docs/style/tokens.css`, and of `assets/stencils/` from the repository root) | the drawing vocabulary |
| `exits.json` | the generated exit and passage-stub ornaments only, taken from `metadata/ornaments/<map>.json`, plus `docs/ornaments/format.md` |
| `drawing.svg`, `labels.json` | its previous work, if any |

**Amended for attempt 3: no walkable vectors.** `walkable.geojson` and `edges.geojson` stay out of `agent-in`, and so does any line or polygon made from them. What stays, file by file:
- `features.geojson` stays: its doors, zone lines, sub-areas and events are the client's RID boxes and its markers are points. None comes from the walkable area.
- `stairs.geojson` stays: each region is a box found in the texture map's colour and depth, with its direction and tread count.
- `brief.md` stays, with numbers only: floor area per level, the box of each upper piece and unreached patch, positions of exits, doors and markers. Its interiors note points at the `sub_area` boxes, and it lists water only where floor touches it.
- `view.py` loses its walkable overlay. `--over steps` draws instead where the height map ends or steps by more than 1 yalm, read from the height map image.

The height map still shows where floor is, as an image: no value means no floor. That is fine. It is a picture to draw from, like the texture map, not an outline to copy. `drawcheck` is unchanged and still measures the drawing against the walkable area; its error crops show the reference near each error.

**The agent never gets Spalose's art of the map it draws, or anything derived from it.**
- No file from `img/maps/`, no `art.png`, and no `check` output (overlay, diff, report) goes into `agent-in`.
- The one exception is the gallery (9.5): pinned crops of Spalose's art of other zones. `agent-in` leaves out every gallery spot from the target zone, and `verify` fails if one is there.
- From the ornament file, `exits.json` takes only entries whose rule starts with `exit.`. It takes no `manual` entries, no `overrides` and no `mapgen.agent` labels.
  - The attempt-1 agent placed its 10 `mapgen.agent` labels in `metadata/ornaments/245.json` by looking at the art, so build step 1 removes them. Git history keeps them.
- `brief.md` is written from the data stages only. It never includes the findings in `metadata/mapgen/<map>.json`, the Lower Jeuno facts of this spec or v1, or anything from attempt 1's report.
- `drawcheck` output never mentions the art.
- `agent-in/MANIFEST.txt` lists every file with its hash. Criterion L11 checks two things:
  - **Copied documents** (`PROMPT.md`, `view.py`, `style/`, `format.md`, and the gallery's `gallery.json` and pairs) are pinned by their git blob hash, and must match the committed versions. These sanctioned inputs talk about the art by design, so they are not grepped, but nothing map-specific can slip into them.
  - **Files generated for the map** (`brief.md`, `exits.json`, `frame.json` without its check settings, the geojsons, the sidecars, and `drawcheck.*` when present) are grepped for `mapgen.agent`, `img/maps`, `art.png`, `Spalose` and the word "art" (whole word, any case). Any hit fails. "Whole word" counts `_` as part of a word, so a key like `art_style` would not match; that is why `agent-in` drops `params.art_style` and the other check settings from its copy of `frame.json`.

**Helper scripts.** The agent may write and run its own throwaway scripts inside `agent-in/scratch/`, for example to measure where a step in the height map runs, or to write the SVG from coordinates it chose. It must not turn the height map into outlines wholesale (amended for attempt 3). It writes nothing anywhere else except its outputs in `agent-in/out/`.

### 9.2 What it draws

The agent writes `drawing.svg` and `labels.json` into `agent-in/out/`. `agent-out` copies them to `zones/<zone>/map<N>/` once `drawcheck` passes.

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
| `doors` | the `door` stencil on a gap in the wall; exits are left open |
| `stairs` | stylised treads (`rm-m-step`) or the `stairs` stencil, on stair regions it confirms; nothing elsewhere |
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

**Simplification.** This is the point of v2. It is also the reference `drawcheck` measures against (9.3).
- Walls are drawn as a cartographer would rule them: straight runs, clean corners, one line where the data has a ragged band.
- In towns and dungeons, runs within 10° of the street's main axes are drawn on those axes.
- A nook or bump may be left out when it is under 1.5 yalm deep or under 2 yalm wide.
- Holes in the floor under 9 yalm² (posts, planters, kerbs, railing bases) are not walls and are left out.
- Fields keep the natural shape, with nooks under 1.5 yalm smoothed.

**Stairs are stylised.**
- Drawn treads are at least 2 map units apart. A flight of 20 treads 0.3 yalm apart is drawn with as many treads as fit at that spacing, since every tread at a 2-px stroke would be a solid block.
- In towns the agent may skip a flight of 4 or fewer treads, with a `<desc>` note in the `stairs` group.

**Labels.**
- `labels.json` holds ornament entries in the existing format, without `source`, as in v1 8.2. `compose` writes them into the `generated` section of `metadata/ornaments/<map>.json` with the rule `mapgen.agent`.
- A label's text must come from a file in `agent-in`: a name printed on `gamemap.webp` (the client map names 245's shops, squares and bridges), a zone name, or a name in the brief. Each entry says where in a `note`: for example `"note": "gamemap: printed at (248, 330)"`.
- The agent does not repeat the exit labels in `exits.json`. It may set `leader`, and `compose` draws leaders.

**What it must not do:**
- read any file outside `agent-in/`;
- embed raster images or fonts;
- use colours, widths or filters outside `tokens.css`;
- invent stencils;
- draw shading, the grid or labels into the SVG (`compose` does those);
- draw a floor where the data has none, except as `context`;
- draw treads outside a stair region without a `<desc>` note saying what in the texture map shows them;
- write a label whose name it cannot point to in `agent-in`;
- write anything other than its outputs and its scratch files.

**Amended for attempt 3.**
- **The game map is the composition to follow.** What it shows, stresses and leaves out, the agent follows. The result keeps its hand-drawn look. Height shading (by `compose`) and extra lines go on top where they make the place clearer: stairs, levels, hidden walls under bridges. It is not a technical drawing.
- **Town walls are fitted straight lines.** A street wall is one long line fitted to its edge, not a simplified trace. At least half of the wall length should be in straight runs of 8 yalm or more (`drawcheck` warning `long walls`).
- **Sunken channels have walls.** Where the floor drops into a channel or court, its walls are drawn as their own long lines.
- **Hidden walls under bridges.** The street edge under every upper floor is drawn all the way across in `walls-hidden` (`drawcheck` warning `crossings`, from the L7 measure).
- **Thin buildings are blocks.** A building with less than 2 yalm of floor round it is one block in `buildings`, not two walls with floor between.

**Amended for attempt 4** (the attempt-3 report's ranked fixes; the rules of attempt 3 stand).
- **Crossbars and channels.** The brief marks each upper piece that crosses the street (`structure.overlaps`, kind `crossing`). The agent draws such a piece as a plain bar in `floor-L1`, square to the street. Each of a sunken channel's two long walls is one line end to end; under a bar it goes on in `walls-hidden` instead of breaking.
- **Bridges and approaches in `context`.** What the game map draws outside the walkable floor (a bridge, an approach beyond an exit) goes faintly in `context`, in the game map's shape. The brief's unreached-floor warnings say so.
- **Floor behind doors.** The brief lists level-0 pieces other than the largest, of at least 20 map units², that a door box touches (within 1 yalm): back passages and yards. They go faintly in `interiors`, not in `floor-L0`, unless the game map draws them as street. `drawcheck` counts closed shapes in `interiors` as covering level 0.
- **Labels on what they name.** Shop markers stand where the shopkeeper is. A shop's label is anchored on the shop as drawn. `drawcheck` warns (`label anchor`) when an anchor is more than 2 yalm from drawn floor, `interiors` or `buildings`.

### 9.3 Seeing the map, and `drawcheck`

**The viewer.** A model's image input shrinks an 8192-px texture map to about 1.5k px, which throws away the detail the render pays for. So the agent works region by region:

- `python agent-in/view.py <source> <u0> <v0> <size> [--level k] [--over steps,drawing]` writes a crop of at most 1024 px to `agent-in/views/`.
  - `<source>` is `texture`, `gamemap`, `height` or `preview`.
  - The crop has map-unit ticks on its border, and can overlay the height steps (attempt 3: the walkable outline is gone) and the agent's current drawing.
  - For `gamemap`, `--shifted` applies the measured shift from the brief, so the game map lines up with the data. Walls and label anchors are taken from the shifted view, never from the raw one.
- PROMPT.md asks for a pass over the map in tiles of 64 map units, then closer views where needed.

**`drawcheck`.** `python -m tools.mapgen drawcheck <map>` checks `agent-in/out/drawing.svg` and `labels.json` against the data. It writes `agent-in/drawcheck.json` and a short `drawcheck.md`, with a viewer crop for every error location.

There are no pictures of the art and no art-based numbers. **Errors** stop `agent-out` and `compose`. **Warnings** go to the report.

**Structure (errors):**
- The SVG parses, and has only the groups of 9.2, in that order.
- Ids are unique.
- No `<image>`, `<foreignObject>`, script or external reference.
- Every class is in `tokens.css`; every `<use>` names a token stencil.
- The labels pass `docs/ornaments/validate.py` (checked without their `note`, which the ornament schema does not have; `compose` keeps it out of the ornament file), and each has its source `note`.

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
| edge covered | distance from the reference outline to the nearest drawn wall or exit gap | p95 over 1.5 yalm |
| exits | every zone-line box touches drawn floor, with no wall across it: no wall run over 1 yalm inside the box within 45° of square to the exit's direction | any fails |
| doors | every door box lies within 1 yalm of a `door` stencil or a wall gap | any fails |
| markers | hand-placed home points, waypoints and survival guides inside drawn floor (0.5 yalm slack) | any fails |
| levels | level-0 walls inside a drawn upper floor (inset 0.1 yalm, so the upper floor's own edges do not count) are in `walls-hidden`, not `walls` | any over 1 yalm long |
| stairs | drawn treads inside a stair region (1 yalm slack) have their direction within 15°; treads outside every region | error for a wrong direction; a warning for treads outside a region, which need a `<desc>` note and go on the reviewer's list for L8 |
| tread count | drawn treads per region against `min(treads, length across the treads / 2 map units)`; regions left undrawn without a `<desc>` note | warning when off by more than 25%, or undrawn |
| over-detail | wall vertices per 100 yalm of wall, and the share of wall segments shorter than 1 yalm | warning over 40 per 100 yalm, or over 10% |
| labels | no label box crosses a `walls` line (v1's rule) | any fails |
| label anchor | a label's anchor lies within 2 yalm of drawn floor, `interiors` or `buildings` (attempt 4) | warning |
| rooms | each sub-area's reached floor (eroded by 0.5 yalm) at least 85% inside closed `interiors` shapes; at most 10% of the `interiors` area off every room and level-0 floor grown by 1 yalm (section 17) | any fails |

**Calibration (build step 2, 245).** `python -m tools.mapgen.tests.calibrate 245` runs drawcheck on a scripted simplified drawing (`tools/mapgen/tests/scripted.py`: reference outline, Douglas-Peucker, runs within 10° of the main axis snapped onto it, walls less the exit and door gaps) and on broken variants. Its report is `build/mapgen/245/calib/report.md`. The table above holds the calibrated values; two changed from the first guesses:
- **spill grow 0.75 → 1.0 yalm.** A drawing simplified at 1.0 yalm left a 5.0 yalm² spill piece on a narrow level-1 crossbar at 0.75, failing "no roofs". At 1.0 the piece is 1.35 yalm².
- **levels: inset 0.5 → 0.1 yalm, limit 2 → 1 yalm.** 245's crossbars are about 2.3 yalm across, so a 0.5-yalm inset left no room for a wall under them to show. The case is tested on a synthetic map; 245's data has only 1.1 yalm of level-0 edge under level 1.

The scripted drawings pass from Douglas-Peucker 0.25 to 1.5 yalm (walls on the edge p95 0.15 to 0.82, edge covered p95 0.15 to 0.95, core coverage at least 0.974). They fail at 2.0 yalm (walls p95 1.006) and at a uniform shift of 1 yalm (walls p95 1.03, level-1 coverage 0.89). Dropping level 1, a 4×4-yalm roof and a wall across an exit each fail their check. The raw trace passes the geometry and warns as over-detail (239 vertices per 100 yalm, 93% short segments). Attempt 1's edges measure 265 and 93% with the same code, as section 13 says.

The over-detail limits (40 vertices per 100 yalm, 10% of segments under 1 yalm) are L12's targets and stay warnings. Douglas-Peucker alone reaches 16 to 18 vertices per 100 yalm but keeps 11% to 16% short segments, so meeting L12 takes ruling beyond it: dropping the short jogs the nook rule (9.2) allows.

**The agent's loop**, without the art:
1. Draw, region by region, from viewer crops.
2. Run `drawcheck` and fix every error.
3. Run `compose --preview` (section 11). Look at the preview crops beside the texture map and game map crops of the same region.
4. Revise.

It stops after 3 rounds or when a round changes nothing.

Amended for attempt 4: `drawcheck` writes a crop for every finding with a place, warnings included (`views/drawcheck/e00-*.png` for errors, `w00-*.png` for warnings), so a `crossings` or `label anchor` warning comes with a picture.

**As built (build step 6).**
- **`refs`** also writes `gamemap.webp` at the client map's own size (512 px for 245) with a sidecar whose `shift` is the measured offset: (1, 16) px at 2048 for 245, (0.25, 4.0) map units. It is measured against the client map only (`check.compare` of the walkable edge against its walls), never the art. A viewer lines the game map up with the data by sampling it at (u + dx, v + dy).
- **`brief`** is a stage after `refs`. It writes `brief.md` from `frame.json`, the geojsons, the height map and game map sidecars and the geometry summary: the map's kind and scale, levels with heights, upper-level pieces over 2 map units², exits with their destinations, doors, markers, stair regions with scores, warnings (unreached floor over 20 map units², water, interiors) and the game map's shift. It reads no findings, no art and no check output.
- **`agent-in`** (`sandbox.py`) places the files of the table above. The copied documents and `style/stencils/` are pinned: `MANIFEST.txt` gives each one's git blob, and `agent-in` stops if a blob is not the committed version (commit first). The previous `drawing.svg` and `labels.json` are copied read-only into the folder's root; the agent copies them into `out/` to revise them.
  - Files are read-only and `style/` is not writable. The root itself stays writable, because `drawcheck` writes `drawcheck.json` and `drawcheck.md` there; `verify` flags any other file the agent leaves outside its four folders.
  - `agent-in` refuses to replace a sandbox whose `out/` holds work, unless `--force`.
  - `verify` (criterion L11) rechecks every manifest hash and pin, looks for art files anywhere in the sandbox (`art.*`, anything under `img/maps`), and greps the generated text files and `drawcheck.*`. On 245 it finds nothing.
- **`agent-out`** runs `drawcheck` and `verify`; with no errors it copies `out/drawing.svg` and `out/labels.json` to `zones/` by rename.
- **`view.py`** needs numpy and Pillow, and `rsvg-convert` for `--over drawing`. `--level full` shows `texturemap.full`. A crop is shown at its source resolution up to 1024 px, and enlarged to at least 512 px; the texture map of 245 (16 px per map unit) gives 1024 px for a 64-unit tile.
- **PROMPT.md** asks the agent for `out/notes.md`: what it was unsure of, stair regions it left out, and the scripts it wrote in `scratch/`.
- **Not built:** the R0 fallback picture of section 7 (`agent-in` gets R0 where the texture map has holes). 245's texture map has none, so nothing calls for it yet.

### 9.5 The gallery (attempt 3)

`docs/mapgen/gallery/` holds 8 to 12 curated pairs. Each is a height map crop (lighter is higher, dark lines where the floor ends or steps by more than 1 yalm) beside Spalose's art at the same spot, with a one-line caption saying what the simplification is: straight street walls, a plaza, a stairwell, a bridge, a raised walkway, a building block, a natural edge, a water edge. `gallery.json` lists the spots (map key, centre and size in map units, caption). `python -m tools.mapgen gallery` builds them from the zones that have both data and art. The art crop is taken at the art's measured offset, or at a spot's own `art_shift` where a map's art is drawn off the data.

- Committed: `gallery.json`, each pair as `<map>-<id>.webp`, and `contact.webp` with every pair and caption. The height map is our measurement (Q5), and the art is the project's.
- Not committed: `<map>-<id>.texture.png`, the same pair with the texture map crop in front. It is a Square Enix render, so it stays in `build/mapgen/gallery/`. `agent-in` copies it when it exists.
- **Never from the target zone.** `agent-in` copies `gallery.json` and the pairs and triples of every spot whose zone is not the one being drawn. `verify` fails on a gallery file whose name starts with the target zone. For 245 there are no 245 spots at all: the first gallery uses 230, 235 and 100.

Amended for attempt 4: the gallery grows to 11 spots, adding a terrace with fanned steps and a row of market stalls from 235. Zones 236, 244 and 246 were built for it, but Spalose's art for them is drawn at another scale and place than the data (its Port Jeuno docks are much narrower than the data's and sit further east), so a crop at the same spot does not show the same place. They give no spots. A crossbar over a sunken channel has no aligned example in the zones built so far.

## 10. Height shading

`compose` draws the shading from the height rasters (section 5). The agent does not draw it, and cannot override it (Q4). There are three parts, in the `shading` layer, all clipped to the agent's drawn floor of the matching level.

### 1. Tone by height

Each floor is tinted from dark to light as height rises, over the map's walkable height range: the 5th to 95th percentile, all levels together.

- **Towns and dungeons.** Tone regions are built from the drawn floor, so levels joined by stairs do not merge into one region:
  1. Close gaps narrower than 2 yalm between the agent's walls. This may also close a door or exit gap, which only affects tone. The closing works on a copy: it never writes back into the walls or doors.
  2. Subtract the walls, buffered by 0.25 yalm, and the stair polygons, each clipped to the drawn floor first.
  3. The connected parts that are left are the regions.

  Each region gets one flat tone, from its median height, quantised to 5 bands. The tone edges are then the agent's ruled walls, not the raw collision. Each stair polygon gets a linear tone ramp along `up`, between the tones of the regions on either side. When a stair touches one region or more than two, or has an empty `up`, the ramp's end tones come from the height raster at the stair's two ends instead. A region whose height spread still covers more than one band (a long ramp, a sloping square) uses isobands inside it.
- **Fields.** Isobands with 12 bands, simplified to 0.5 yalm, read as a smooth gradient.
- **Colours.**
  - `shading.height.high` is about white, so under multiply the highest floor is left untinted.
  - `shading.height.low` is a dark warm brown near the ink shadow.
  - The strength comes from `shading.height.opacity`.

### 2. Drop shadow, for edges that are not clear-cut

As Spalose's later outdoor maps do on cliff faces, the lower side gets a shadow at full strength on the edge, fading to transparent over `w = clamp(1.5 · Δh, 1, 8)` yalm. Its opacity is `shading.drop.opacity · min(1, Δh / 6)`, where Δh is the height difference across the edge. It is drawn as a blurred stroke clipped to the lower side, the way v1 drew `edge_glow`.

It applies to:
- **steep falls with no drawn wall**: more than 0.5 yalm per yalm over 2 yalm in the height raster, starting from the top of the fall, outside stair regions;
- **natural edges** (`rm-m-wall`) with lower ground beside them, in fields.

Built walls (`rm-m-wall_built`) in towns and dungeons get the tone step only, no shadow. A token switch, `shading.drop.built`, turns shadows on for them if Spalose wants it (Q13).

**Amended for attempt 3.** Attempt 2's shadow painted the street dark brown. `shading.drop.opacity` drops from 0.45 to 0.2, and in towns and dungeons the width is capped at `shading.drop.max_yalm_town`, 3 yalm. A level's shadow already stops under any higher drawn floor, so level 1 always sits on top of the street's shadow.

### 3. Hillshade

Fields only, as the style sheet has it now.

### New tokens

These go in `docs/style/tokens.json`. Their values are first guesses, to tune on 245, and Spalose is asked about them:
- `shading.height` {`low`, `high` (about `#ffffff`), `bands_town` 5, `bands_field` 12, `opacity` 0.35};
- `shading.drop` {`colour`, `opacity` 0.45, `width_per_yalm` 1.5, `min_yalm` 1, `max_yalm` 8, `built` false}.

This changes the style sheet's rule that towns are flat. Spalose's Lower Jeuno predates his height details, so it looks flat, while his later maps do not. The change is flagged to Spalose in `docs/style/README.md`, as Q12 was in v1.

### Tests

- Two terraces split by a drawn wall: the higher one renders lighter, and the tone edge lies on the drawn wall.
- Two terraces joined only by a stair region: two flat tones and a ramp on the stairs, with no isoband edge.
- A 6-yalm natural drop in a field: the shadow is at full strength on the edge and zero at 8 yalm.
- The same drop as a built wall in a town: no shadow, a tone step only.
- A stair region is not shadowed.
- A flat map gets one band and no shadow.

**As built (build step 5).** `compose.py` follows the rules above, with these details:
- **Layer order.** The floor fill is opaque, so a multiplied layer under `terrain` would never show. `shading` moved to just above `terrain` in `tokens.json`; the change is flagged to Spalose with the new tokens.
- **Closing gaps** joins each wall end to the nearest other wall, or to the drawn floor's edge, when it is under 2 yalm away. A morphological closing does not bridge two walls that end in line, which is the usual door gap.
- **Regions** are grown back by the 0.25-yalm wall strip, clipped to the floor, and painted lightest first, so the tone edge falls on the wall's centre line under the stroke. Upper levels are painted after lower ones and cover them.
- **A flat map** (5th and 95th percentile under 0.001 yalm apart) is all in the top band, so it is untinted.
- **The drop shadow is a raster** at the height grid, one image per level in `shading.gen.drop`, not a blurred stroke. The falls are found in the raster, so they have no line to stroke. The profile is the one above: `opacity · min(1, Δh/6)` on the edge, falling linearly to zero at `w`. A pixel takes the shadow of its nearest seed, only if it lies at least Δh/2 below that seed's top, inside the drawn floor of its level and not under a higher drawn floor.
  - A steep-fall seed is the first pixel, going down, whose ground 2 yalm on is more than 1 yalm lower and whose next pixel is already lower at that slope. Its Δh is the lowest ground within 8 yalm down the fall. Seeds within 1 yalm of a drawn wall or a stair region are dropped.
  - On a natural edge the heights are read 1.5 yalm either side, every pixel along the line; a difference of 0.5 yalm or more makes a seed.
- **Tests** (`tests/test_compose.py`) run all six cases above on hand-made `drawing.svg` files for a synthetic map, plus a steep fall with no wall, the layer contract, the hide hook, G10, the labels and the preview.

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
- labels are drawn with leaders and `\n` line breaks (attempt-1 problem 5);
- the grid uses the ornament defaults.

The `.art` copy-through and the hide hook are kept from v1 9.4, unchanged, and so is the G10 test. They now read the previous `zones/<zone>/map<N>/map.svg`.

**Preview.** `compose --preview <map>` is what the agent runs.
- It reads `agent-in/out/` and the files in `agent-in`.
- It writes only `agent-in/preview/map.png`, and the viewer's `preview` source reads it.
- It skips the `.art` copy-through and the hide hook, since those are people's hand work.
- It never writes to `zones/` or `metadata/`.

**As built (build step 5).**
- The `.gen` groups are those of the table: `paper.gen.fill`; `terrain.gen.walkable-L<k>`, `.context`; `shading.gen.tone`, `.drop`, `.hillshade`; `water.gen.fill`, `.edge`; `walls.gen.L<k>`, `.hidden`, `.interiors`; `steps.gen.stairs`; `buildings.gen.blocks`, `.doors`; `decorations.gen.stencils`. v1's `paper.gen.edge`, `shading.gen.render`, `steps.gen.steps` and `buildings.gen.bridges` are gone; `check` reads the contract from `compose.GEN_GROUPS`.
- A wall goes to the level whose drawn floor (grown by 0.5 yalm) holds most of it and whose edge is nearest. Stroke-only water shapes go to `water.gen.edge`. Hidden walls are dashed by their group. Shapes the agent left without an id get `<group>.<n>`, so the hide hook can name them.
- `compose` refuses a drawing with `drawcheck` structure errors. Geometry errors are `agent-out`'s gate.
- A map with no `drawing.svg` is skipped, so `all` and `regress` still run on every map; `check` then reports no `map.svg` and passes its SVG gate.
- `map.png` is rendered at the frame's grid beside `map.svg` and ignored by git. The preview is rendered at 4096 px, or the height grid if larger.
- Labels: `\n` always breaks a line, then each line wraps at `wrap`. A leader runs from the anchor through its `points` to the side of the text block (`attach`, or the nearest side), straight, as an elbow (level into the text) or as a curve, with the `start` mark. The agent's labels go into the ornament file's `generated` section without their `note`; with no ornament file they are drawn only.
- The run's facts (what was carried over, dangling hidden ids, tone regions, ramps, shadow seeds) go to `build/mapgen/<map>/compose/compose.json` (`preview.json` for a preview).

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

**Added:** `imgio`, `texture` (with `mmb.py`), `stairs`, `brief`, `agent-in` and `agent-out`, `agent/view.py`, `drawcheck`, `compose` (with `--preview`), `zones/README.md`.

**Removed**, in this order, so nothing breaks in between:
1. `check.py`'s imports of `assemble.GEN_GROUPS` and `layer_ids`, and its G10 and `stylecheck` paths, move to `compose` first (build step 5).
2. Then go:
   - the drawing half of `assemble.py` (fills, edges, candidates, steps, stencils from a style file);
   - `candidates.py` and the classes and candidate brief;
   - `stylecheck.py`, `agent/style.schema.json`, `agent/classes.json`;
   - `metadata/mapgen/245.style.json`.
3. `steps.py` goes only after `stairs` passes its 245 test (section 8). Done in build step 4.

Their tests go with them; the tests of kept code stay.

The attempt-1 agent's 10 `mapgen.agent` labels are removed from `metadata/ornaments/245.json` in build step 1 (9.1). The findings in `metadata/mapgen/245.json` stay where they are, for people and for `check`, and never go into `agent-in`.

## 13. Check and success criteria for Lower Jeuno attempt 2

`check` reads the data, `map.svg` and Spalose's art. Spalose's art is used only here and in review. It writes to `build/` only. It reports:

- **The drawing against the data**: the `drawcheck` numbers.
- **The drawing against the art**: the edge metric of v1 10.1 over the agent's `walls`, and the IoU of the floor.
  - The art's offset is measured once, as the best shift of the drawn walls against the art's wall mask. It counts as **consistent** when the best shifts of the four quadrants of the map agree within ±3 px.
  - Amended for attempt 3: a quadrant counts only if it holds at least 10% of the drawn wall pixels and its best shift is inside the search range. A shift at the limit (±16 px) means no fit was found, only the edge of the search. At least two quadrants must count.
  - When it is consistent, the metric is judged at that offset, and the zero-shift numbers are reported beside it.
- **The drawing against the game map**: the shift, reported only (v1 step 1).
- **Containment, structure, interiors**: as v1.
- **Height order**: for every pair of drawn floor regions that touch across a wall with Δh over `climb`, the luminance of each in `map.png`. It is sampled at least `w` + 1 yalm from the shared edge, so the drop shadow is not measured.
- **Simplicity**: wall vertices per 100 yalm, the share of wall segments shorter than 1 yalm, and in towns the share of wall length within 2° of the two main axes. It is computed by the same code on the drawing and on attempt 1's `edges.geojson`. Attempt 1 had 265 vertices per 100 yalm, and 93% of its segments were shorter than 1 yalm.

| # | criterion | pass |
|---|---|---|
| L1 | walls on the art's walls, at the art's offset when consistent | within 4 px ≥ 0.60, p90 ≤ 8 px, beyond 24 px ≤ 0.05 |
| L2 | drawing true to the data | every `drawcheck` geometry check passes (9.3) |
| L3 | exits reached | the zone lines toward 110, 244 and 246 touch drawn floor (data and drawing) |
| L4 | known points inside | `homepoint_1`, `homepoint_2`, `protowaypoint` in drawn floor |
| L5 | no roofs | no spill piece over 4 yalm²; the reviewer finds no roof |
| L6 | interiors | 13 sub-area bakes reach floor; interiors drawn faint, not as street |
| L7 | crossings read as crossings | each level-1 crossbar drawn in `floor-L1` with the street edge under it in `walls-hidden`; the reviewer agrees they read as bands across the street |
| L8 | stairs | treads inside stair regions, or outside with a note that the reviewer accepts (drawcheck); the stairwells (the Upper Jeuno exit and the flights down to the sunken middle) are drawn as stairs; the reviewer finds no stairwell missed or invented |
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
- **L9.** Tone regions turned out to be the wrong unit. On 245 the street is one region whose median height hides the sunken middle, and the level-1 pieces are too small to sample. So L9 samples along each drawn wall every yalm instead, 1 yalm to each side, on the level `map.png` shows there. Where the rise is over `climb`, each side's luminance is read at w + 1 yalm out on the same terrace. Points on terraces narrower than that are read at the terrace's far side and counted apart. A wall passes when 80% of its points are in order.
  - Amended for attempt 4: a narrow terrace is read at its centre, half way to its far side, because its far side is often the next wall's ink. Pixels within 1 yalm of any drawn line (walls, hidden walls, treads) are left out of every reading; a point with nothing left is skipped.
- **L10.** This is a scripted run, recorded in the attempt-2 report.

`drawcheck` now places a `<use>` at x, y plus the stencil's anchor, then applies its rotate and translate. Before, it read x, y alone, and the agent's correct door stencils went uncounted. The result is in [reports/245-attempt-2.md](reports/245-attempt-2.md).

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
4. **Stairs.** `stairs` on colour and depth, with its synthetic tests and the 245 tests. `steps.py` goes once they pass.
5. **Compose and shading.**
   - `compose` and `compose --preview`, with the v1 hand-work code and the layer contract moved in.
   - Height tone and drop shadow, with the new tokens flagged to Spalose.
   - Leaders and `\n` in labels.
   - Tested on a hand-made `drawing.svg` for a synthetic map.
   - `assemble`'s drawing half, `candidates` and `stylecheck` go, in the order of section 12.
6. **Agent contract.** `PROMPT.md` v2, `view.py`, `agent-in` and `agent-out` with the manifest and the grep, and `brief`.
7. **Lower Jeuno attempt 2.** A fresh agent given only `agent-in`, then `drawcheck`, `compose`, `check`, and the report against section 13. `map.svg` is not committed until the owner has reviewed it.
8. **Lower Jeuno attempt 3.** The amendments of sections 0, 9.1, 9.2, 9.5, 10.2 and 13, then a fresh agent as in step 7, with the report against section 13 beside attempt 2.
9. **Lower Jeuno attempt 4.** The attempt-4 amendments of sections 9.2, 9.3, 9.5 and 13, then a fresh agent as in step 7, with the report against section 13 beside attempt 3.
10. **Extraction (section 16).** The `extract` tools and `trim.json` replay, then a fresh agent trims 245 from the tools and `agent/EXTRACT.md` only. Report: `docs/mapgen/reports/245-extract-1.md`. The owner reviews before the drawing step changes.
11. **Walkable drawing (section 17).** The changes of section 17, then a fresh agent draws the walkable areas of 245 from the extracted layers. Report: `docs/mapgen/reports/245-draw-1.md`, with a review sheet in `build/mapgen/245/draw1/`. The owner reviews before step 5 (landmarks, labels).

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
| Q9 | Stair false positives: striped paving or railings inside walkable floor. Is the agent's confirmation enough, or should the brief drop low-score regions? | The agent confirms each region, and the brief lists all of them with scores and signal. Revisit after attempt 2's stair review. |
| Q10 | Height tone across the zone or per map? | Per map, over its own walkable range, so each map uses the full scale. |
| Q11 | May the agent run its own helper scripts? | Yes, inside `agent-in/scratch/` only, and it names them in its notes. |
| Q12 | Does furniture (the title banner, the compass) come from the agent? | No. It comes from the ornament defaults or from people. PROMPT.md says so. |
| Q13 | Where does the drop shadow apply? The owner asked for it on edges that are not clear-cut. | Steep falls with no drawn wall, and natural edges in fields. Built walls in towns get the tone step only; the token `shading.drop.built` turns shadows on for them. |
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
- `extract view <map> --layer L --kind tex|depth|cover [--box u0 v0 u1 v1]`: a render of the whole map or a crop with the current trim, with a map-unit ruler. `cover` marks the layer's target floor visible (green), hidden (red, with the hiding mesh's id) or empty (orange), other reached floor blue, unreached floor left visible cyan.
- `extract meshes <map> [--layer L] (--box ... | --at u v)`: the meshes over a spot, highest first, with ids, names, heights, and what the trim does to them.
- `extract cover <map>`: coverage per layer and overall, and the largest hiders.

**Visibility target.** Our own Recast bake (section 6), used here only as the target: every reached floor span of the main bake and of each sub-area bake. A span is visible in a layer when the top surface over it, or within one span of its centre, is at most 1.5 yalm above its floor (below the agent height of 2). Unreached floor is context: reported, not required.

**Layers and the trim file.** The agent decides the layers. Each layer in `zones/<zone>/map<N>/trim.json` names its target floor (selectors by bake, bake level, box and height) and its operations, each with a reason:
- `cut`: drop what is above the layer's floor surface + `above` yalm (the section 7 cut), or above a fixed height `h`, everywhere or in a box;
- `drop`: remove meshes by id, or triangles by box and height;
- `keep`: spare meshes or triangles from every drop and cut, for context the game map shows (the fountain, the tower's arcs, the full stairways).
- `scenery`: tag meshes as scenery, context that is not part of the place (245's Upper Jeuno rampart band at +122). Scenery renders like anything else, and the tag is kept for the drawing and ornament steps.

Stacked spaces (a shop under a shop, a secret room under a back room) get their own layer, or a box cut, as the agent judges. The format is in `tools/mapgen/extract.py`.

**Replay.** `extract build <map>` replays `trim.json` without the agent. It writes, per layer, `texturemap.<layer>.webp` (texture grid, not committed) and `heightmap.<layer>.webp` (height grid, the trimmed visual mesh's height; committed) in `zones/<zone>/map<N>/extract/`, with the layer's coverage in each sidecar. The `extract/` folder keeps them apart from the level maps the drawing step still reads. Coverage overlays and `cover.json` go to `build/mapgen/<map>/extract/`. `extract sheet <map>` writes the review sheet: per layer the texture map, height map and coverage, and before (the section 7 cut) and after crops of the review spots listed in `metadata/mapgen/<map>.json`.

**Height range (amended 2026-12-15, owner).** A layer's height map spans its walkable floor (the target spans), from 8 yalm below its lowest floor to 16 yalm above its highest, for every zone. 8 yalm below reaches a pit or channel bed a storey under the floor; 16 yalm above holds a two-storey building with its roof at the map's normal zoom. Heights outside the range take its end values. The sidecar's `range` records the floor range, the two paddings, yalm per step and the share of pixels clamped at each end. The range comes from floor, never from geometry, so scenery cannot stretch it. On 245 this goes from 0.67 to 0.14 yalm per step in `ground`.

**Done** when every layer shows at least 98% of its target floor visible, at least 98% of all reached floor is visible in some layer, and the owner's five problems are fixed or explained. Then the owner reviews (step 2).

## 17. Walkable drawing (pipeline step 3)

Added 2026-12-15 after the owner accepted the extraction (section 16). Step 3 of the owner's pipeline: an agent draws the walkable areas only. Landmarks (fountains, buildings, towers, arcs), labels and leader lines are step 5. Everything in section 9 holds, except:

- **Inputs.** `agent-in` places the extracted layer maps (`texturemap.<layer>`, `heightmap.<layer>` from `zones/<zone>/map<N>/extract/`) instead of the level maps and `texturemap.full`. A map with no extraction keeps the level maps. `view.py` takes `--layer`; its height colours span the layer's walkable floor (`range.floor`), with anything higher in white.
- **Brief.** It gains "The pictures" (each layer's reason, floor range and coverage, and the trim's `keep` and `scenery` notes, from `trim.json`), and a Rooms table: each sub-area's reached floor, height, box, the layer that shows it and the doors within 1 yalm. Floor behind a door lists its doors. Unreached floor touching an exit's box (within 3 yalm) is named as the way on past that exit, to be drawn in `context` for its whole length.
- **Rooms.** Each room is one closed outline of its real floor in `interiors`, not its trigger box. `drawcheck` checks it (the `rooms` row of 9.3), and L6 now needs every room to pass.
- **Edge covered.** The outline of a closed `interiors` shape counts as covering the reference outline, as coverage already counted its area. Back yards need no `walls`.
- **No labels.** The agent writes no `labels.json`. `compose --no-labels` draws no label, exits included, and leaves `metadata/ornaments/` alone. `buildings` holds only thin blocks inside the floor, and `decorations` stays empty.
- **Process, enforced.** `drawcheck` logs each run to `agent-in/drawcheck.log` and refuses a run past 3 (`sandbox.ROUNDS`). agent-out and `check` run it without counting. `verify` (L11, and so `agent-out`) fails on more than 3 logged runs, on a `drawcheck.json` with no log, and on any scratch file that calls a contouring, tracing or vectorising routine (`sandbox.TRACING`: `find_contours`, `contour(`, `cv2`, `approxPolyDP`, `approximate_polygon`, `rasterio.features`, `polygonize`, `vectorize`, Douglas-Peucker and similar).

## 18. Surveyor, cartographer, decorator; notes and status files

Added 2026-12-15 after the owner's review of walkable drawing 1. The pipeline's agents get names: the **surveyor** gathers the floor data (texture maps, height maps, the walkable mesh, the trims: section 16), the **cartographer** designs the floorplan (floors, walls, ledges, edges, rooms in the walls: sections 9 and 17), and the **decorator** adds the flourish of the original map and the notes from people (step 5, section 19). `agent/EXTRACT.md` becomes `agent/SURVEYOR.md` and `agent/PROMPT.md` becomes `agent/CARTOGRAPHER.md`.

**The cartographer draws floor, not just walkable floor.** A fountain's basin is floor, with no hole under it. Floor nobody walks stays in the drawing, and the decorator later says why (a hill curve, trees, a river, a counter). `drawcheck`'s target is the surveyor's floor: the walkable area plus `extract/floor.geojson`, which `extract build` (or `extract floor`) writes from the bake: unreached floor and water spans that a layer shows, within the agent height of that layer's floor surface, in pieces of 9 yalm² or more. Each piece has a level, the room that holds it and a reason (water; in a room, behind a counter or on furniture; raised, blocked or closed off; past an exit). Coverage, spill, the edge and rooms are measured on that floor; the walkable area stays for levels, exits and doors. A piece past an exit and water are allowed but not required. `drawcheck.md` lists each piece for the decorator with its reason and how much of it is drawn.

**Notes and status files**, in the map's folder, one pair per role (`tools/mapgen/notes.py`):
- `<role>.notes.json`: instructions and things to look at for that role on this map. Each note says who wrote it (the owner or an agent), when, why, its `kind` and what it `applies_to` (a sub-area id, a box, a feature id). Any role may write notes for a later one. Kinds the tools act on: `exclude` (drawcheck and the brief expect nothing there; drawing it is not an error), `floor` (the reason a piece of floor is not walkable) and `review` (a spot the review sheets crop). The brief prints the cartographer's notes and `agent-in` places `cartographer.notes.json`.
- `<role>.status.json`: the role's state, decisions, findings and history, and the owner's approvals: who, when, the commit, and the git blobs of the approved inputs, so a rerun can tell whether they changed (`notes.stale`). `check` reads the findings from here.
- Notes are agent inputs, so the sandbox's leak check (`sandbox.TRACES`) covers them: no Spalose art and no description of his map of the zone. `python -m tools.mapgen notes <map>` checks the format, the leak and the approvals.

`metadata/mapgen/<map>.json` keeps only `params` (and the hide hook's `hidden`); its findings and review spots move to these files. `brief.md` is generated and moves to `build/mapgen/<map>/`. A map with an extraction keeps its level height maps (compose's tone source) in `build/mapgen/<map>/heights/`: only the layer maps are in `zones/`.

**Two changes from drawing 1.** A wall on a ledge counts as on the edge: `walls on the edge` takes the smaller of the distance to the floor's edge and the distance to a height step over `climb` in any extracted layer height map. And `compose --preview` prints `drawcheck`'s geometry errors without counting a round.

## 19. The decorator (pipeline step 5)

Added 2026-12-15 after the owner approved cartographer pass 2 of 245 ("looks right"). The decorator adds the flourish of the game's own map on top of the approved floorplan: landmarks first, then the decorations that say why floor is not walked, then labels and leader lines. Its instructions are `agent/DECORATOR.md`.

**Its own layers.** The decorator never edits `drawing.svg`. It writes `decor.svg` (groups `landmarks` and `decorations`, the element rules of 9.2, no floor, wall or step class and no id of the drawing's) and `labels.json` (9.2's labels, plus `room`, the sub-area a label names). `compose` places `landmarks` in `buildings.gen.landmarks` and `decorations` in `decorations.gen.decor`, above the cartographer's groups, and drops `note` and `room` from the ornaments it writes.

**Its sandbox**, `build/mapgen/<map>/decor-in/` (`agent-in --role decorator`), holds what the cartographer's holds, with `DECORATOR.md` and `decorator.notes.json` in place of the cartographer's, and: the approved `drawing.svg` (read-only; `agent-in` refuses to build without it), and `unwalked.json`, the floor nobody walks: each piece's id, reason, box, room and drawn share, but no outline. A piece past an exit within 3 yalm of the exit's box is explained by the exit's label (`explained_by`). The surveyor's scenery notes reach it through the brief.

**`decorcheck`** (`python -m tools.mapgen decorcheck <map>`), each run a round. Errors:
- *structure*: as above;
- *floorplan*: the sandbox's `drawing.svg` is the blob the owner approved in `cartographer.status.json`;
- *explained*: every piece of floor nobody walks is named in the `data-explains` of a decor element within 2 yalm of it, or explained by an exit label; every `draw` note in `decorator.notes.json` is named by an element within its box;
- *labels*: drawcheck's label errors; the `note` starts with its source (`gamemap:`, `brief:`, `notes:`, `zone:`, `exits:`); a leader ends on a floor region (drawn floor or a closed `interiors` shape, within 0.25 yalm); a label anchored in a room names it in `room`, and a label with `room` is anchored in that room as drawn;
- *leak*: no trace of the art in `decor.svg`, `labels.json` or the notes, and the sandbox's `verify` (its inputs, its process) is clean.
Overlapping label boxes are a warning. `agent-out --role decorator` runs it uncounted and copies `decor.svg` and `labels.json` to `zones/`. `check` runs it on `zones/` as the row "decorator" of the criteria table.

**Process, both roles.** Each role has 3 rounds of its check (`drawcheck.log`, `decorcheck.log`). `compose --preview` (`--role decorator` for the decorator, which prints decorcheck's errors instead of drawcheck's geometry) runs at most 3 times per round: it logs each run to `preview.log` with the round it leads up to and refuses a fourth. `verify` fails on more than 3 previews before any round, on a `preview/map.png` with no `preview.log`, and on a scratch file that imports the pipeline's code (`tools.mapgen`, `preview_check`), which would run a check without its log. This is remy's default after cartographer pass 2 used the free check as a search (`probe_edges.py`); the owner may change `sandbox.PREVIEWS`.

**Status.** `decorator.status.json` records the decorator's runs and the owner's approval, as for the other roles. The owner's approval of the cartographer's drawing records its blob, so `notes` reports it as stale if the drawing changes.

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
- **N5.** In the fallback, `stairs.geojson` is written from the `steps` flights.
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
