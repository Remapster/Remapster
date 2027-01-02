# mapgen: spec v2

**How a map looks is in the style guide**, `.claude/skills/remapster-style-guide/`. This file is how mapgen works; where a sentence here says how something looks and the guide says otherwise, the guide counts (section 37).

Status (2027-01-01): v2 is built, and 791 maps are drawn with it: `mg run` takes a map from its data to its pull request (section 29). The file grew with mapgen. Sections 0 to 20 are the plan for the first map, of 2026-12-14 to 12-16, and keep its words: "today", "this phase" and "the owner", who is Akaden. Later sections, nearly all with the day on which they were added, change earlier ones and say so. Where two differ, the later one counts. What was removed is struck through. The commands of today are in the [README of mapgen](../../tools/mapgen/README.md). First drafted 2026-12-14, revised after review round 1. It replaces [SPEC-v1.md](SPEC-v1.md), which was built as steps 1-5 and produced Lower Jeuno attempt 1 (its report, `245-attempt-1.md`, left git with the other run reports in section 24; it is in the history).

**Removed 2026-12-19** (tooling plan, P2): `drawcheck` and `decorcheck` with their rounds, previews and calibration (`tests/calibrate.py`, `tests/scripted.py`); `check` as a step of the review loop (it is a report now, and `all` ends at `brief`); the decorator's stairs and door symbols (compose skips a `stairs` or `doors` group and names it in `compose.json` `decor_skipped`; `steps.gen.stairs` and `buildings.gen.doors` stay in the layer contract, empty); compose's stair ramps; `measure treads`; and criteria L2, L3, L4, L6, L8 and `decor` (L5 and L12 are recomputed from `svgread.py`). The only role check left is the surveyor's `extract cover`. Rooms are separate outlines, open at their doors, even where stacked rooms cross. Text that describes what was removed is struck through (~~like this~~) and kept for the record.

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
- ~~**A gallery teaches the style.** The agent sees curated pairs of the height map and Spalose's art at the same spot, from other zones.~~ Removed 2026-12-31 (9.5): Spalose's maps are never an input, whatever the zone.

## 1. Goals and non-goals

### Goals

1. One SVG per map that shows where a player can walk, at the game's own map transform, so the runtime's markers and position dot land on it with no calibration (unchanged from v1).
2. A drawing a reader would take for one of Spalose's maps: simplified ruled walls, clear crossings, stairs where there are stairs, and height read from light and dark.
3. Every drawing is checked against measured data, so it stays true to the game.
4. The build-time rules of v1 hold:
   - What ships is the SVG. Today the addon loads PNGs from `addons/remapster/img/maps`. Rasterising `map.svg` into those PNGs is a later, separate step, and so is any runtime change. (That was the first addon. The new one draws the maps from `map.svg` on the player's computer: section 41.)
   - Recast is fetched at build time, never vendored.
   - GordianXI-derived decoders (MIT) run only at build time inside `tools/`, marked with their origin.
   - Nothing from LandSandBoat is used.
   - Nothing is written under the game install, which is read-only. Its path is a machine setting, never committed (section 21).
5. Per-zone data lives in one directory per zone with known file names (section 4).

### Non-goals

- Rasters for DAT mods, ships, runtime changes to the addon, route finding: as in v1.
- Doing every zone. Only 245 and the regression set must work in this phase.
- Automating the agent. It is run by hand until the contract holds (Q7 of v1 stands).
- Moving existing metadata (`metadata/zones`, `metadata/ornaments`, `img/maps`) into `zones/`. Files are added to `zones/` as stages are built. (The ornaments moved on 2026-12-22, section 35; the markers and exits were copied on 2026-12-24, [zone-data.md](../zone-data.md).)

### 1.1 Lower Jeuno facts

The facts in [v1 section 1.2](SPEC-v1.md#12-lower-jeuno-facts-that-shape-the-design) stand. Attempt 1 settled these points (see its findings):

- **The west strip** is the art's offset of about (12, 2) px, not floor.
- **The crossbars** are level-1 bridges at +6.
- **The east band** is a walkway at +6.1, joined to the street by stairs.
- **The water plane** touches no reached floor.
- **`zmru`/`zmrr`** is the Mog House entrance.

## 2. Pipeline at a glance

```
 client install (read-only)                         zones/<zone>/<id>/  (section 4)
 ─────────────────────────                          ─────────────────────
 map records, zone DAT collision, sub-area DATs ─►  frame ─► collision ─► bake ─► reach ─► walkable ─► features
 zone DAT meshes and textures (MMB, 0x20)       ─►  heights ─► texture ─► refs
                                                                            │
                                     data: frame.json, heightmap, walkable, │ features,
                                     texturemap, gamemap, brief.md          ▼
                                                                         AGENT (blank SVG, freehand)
                                                                            │  drawing.svg, labels.json
                                                                            ▼
                                                     compose (shading, labels, grid, hand work) ─► map.svg ─► review
                                                                                                      │
                                                     check (data, drawing, Spalose's art) ◄───────────┘ ─► report
```

Everything left of the agent is deterministic. The agent's output is two committed files, `drawing.svg` and `labels.json`. `compose` turns them into `map.svg`, adding height shading, labels, the grid and any hand work carried over.

## 3. Conventions

Unchanged from [v1 section 3](SPEC-v1.md#3-conventions): map keys (since 2026-12-22 `245/0`, `9/3`: section 32), map units (512 viewBox, x east, y south), px at 2048, world axes `x`, `n`, `h` (up positive), the transform `u = s·x − off_x`, `v = −s·n − off_y` with `s = scale / 5`, and the `tiers` provenance tags.

**Map number.** `<id>` in `zones/<zone>/<id>` is the game's own number of the map in the zone, the client's `map_id`; most zones with one map have 0. ~~`map<N>`, with Remapster's 1-based map number.~~ Remapster's number is in `zone.json` and in the frame's `remapster_map` (section 32).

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
    zone.json                      the zone's maps (section 32)
    0/
      frame.json                   the map's frame: record, `s` (map units in a yalm), bounds, grids, levels, tiers
      heightmap.L0.webp .json      8-bit height per level (height grid), that level's min and max in the sidecar
      heightmap.L1.webp .json
      walkable.geojson             pieces, interiors, water, water beds (section 52) and unreached components per level, in map units
      edges.geojson                outline and inner edges with their side (rise, drop, water, void)
      features.geojson             doors, zone lines (exits), lifts, sub-area boxes, markers
      stops.geojson                unseen walls and drops (section 53)
      drawing.svg                  the agent's drawing
      labels.json                  the agent's labels (ornament entries)
      ornaments.json               the map's ornament file (docs/ornaments/format.md), for the maps that have one
      settings.json                people's settings for this map (parameters, the hide hook), for the maps that have one
      map.svg                      the composed map, committed after review; with hidden shapes for the addon (section 41)
      mapgen-artifacts/            the roles' own scripts and data files, and the record of the last run (section 34)

<work root>/cache/245/0/           (section 24; not in git)
      texturemap.L0.webp  .json    textured top-down render per level (texture grid), tiled as texturemap.L0.<row>_<col>.webp above 16383 px
      texturemap.full.webp .json   the same with no cut (roofs)
      gamemap.webp      .json      the game map, decoded
<work root>/runs/245/0/
      brief.md                     generated facts for the agent
```

**Rules:**

- **Indexes.** `<id>` is the game's number of the map (section 32). `L<k>` is 0-based (level 0 is the lowest floor). A level with no floor gets no file of any kind.
- **Committed**: `frame.json`, the three geojsons, the height maps, `drawing.svg`, `labels.json` and, after review, `map.svg`. Stages write them deterministically (sorted keys, fixed float rounding, the same WebP settings), so a rerun on unchanged input leaves no diff.
- **Per-map files** go in `<id>/`, always, even for a one-map zone, so no tool needs a special case. **Zone-wide files** go in the zone root.
- **Everything else goes to the work root** (section 24): caches rebuilt from the DATs (collision triangles, Recast spans, reach, R0 renders, the texture and game maps, the extraction) to `cache/<zone>/<id>/`, and a run's files (sandboxes, check outputs, brief, reports, review images) to `runs/<zone>/<id>/`. They are not part of `zones/`. A stage reads its inputs from `zones/` or the work root, and writes named outputs to `zones/` and the rest to the work root.
- **No manifest.** The fixed names and the sidecars carry everything. A manifest is added only if a zone ever needs files outside the list.
- **What the first addon had of a zone** is `zones/<zone>/first-addon.json` (map numbers, and the old copy of the hand-placed markers, which nobody edits any more, [zone-data.md](../zone-data.md)), until 2027-01-01 `addons/remapster/metadata/zones/<zone>.json`. Its pictures, `addons/remapster/img/maps/<map>.png` (Spalose's art), are not in this repository. What only mapgen reads and writes is here since 2026-12-22 (section 35): `ornaments.json` (labels) and `settings.json` (settings and findings) in the map's folder.
- **Not in `zones/`:** the texture and game maps (Q1). Both are renders of Square Enix data, both can be rebuilt from the DATs, and both live in the work root's `cache/` (section 24).
- **The shipped SVG** is `zones/<zone>/<id>/map.svg` (Q3). `img/svg/` is not used; it holds nothing yet.
- **Not in `zones/`**: anything that shows Spalose's art. `check` writes its comparisons to the work root only.

## 5. Image formats

**Every image in `zones/` is lossless WebP**, 8 bits per channel, with a sidecar JSON. Nothing is stored lossy but the picture of the finished map (section 47). Caches and previews in the work root (R0, `check` images, previews) may be PNG or NumPy files; they are not stored data. Walkability and climb checks do not use a stored image: they read the bake data (`walkable.geojson`, the Recast spans and reach in the cache) directly.

- **Pictures** (texture map, game map, previews): RGB or RGBA.
- **Height map**: one file per level, stored as RGBA with R = G = B (WebP has no grayscale) and converted back on read.
  - The value is `h = min + v / 255 · (max − min)`, where `min` and `max` are **that level's** lowest and highest floor in yalm, both recorded in the sidecar.
  - Alpha 0 is nodata (no floor of that level).
  - For 245 one step is about 0.1 yalm; a field level spanning 150 yalm gets 0.6-yalm steps.
  - The 8-bit file is the data of record, and the agent reads it. `compose` (for shading) ~~and `decorcheck` (for stairs, section 20)~~ read the float rasters in the work root's cache when they exist, and the 8-bit file otherwise.
- **Size.** A WebP side is at most 16383 px. Above that, the image is split into tiles named `<name>.<row>_<col>.webp`, each at most 8192 px on a side. The sidecar lists the tiles. Tiles that hold no content are not written: alpha 0 all over, or, since 2026-12-21, the background of a texture map. The sidecar's `empty` lists the latter with their colour, so they read as they did when they were written. A picture in tiles has no `<name>.webp`: whatever names one picture's file names its sidecar instead (`Place.file_of` in `ximap.py`). Until then `ximap` looked for the date of `texturemap.<trim>.webp`, and on 111 and 112, the first maps in tiles that it saw, every texture crop crashed. `drawsheet`, `extract sheet` and the `ui` page read tiles too (`imgio.crop`, `imgio.reduced`).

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

## 6. Setup: the data stages

People see them as setup, `mapgen setup <map>` (Akaden, 2026-12-22; `all` and "the data steps" until then).

The data stages make the files the agent reads and the checks use. Most are v1's stages with new output files.

| stage | v2 | outputs in `<id>/` |
|---|---|---|
| `frame` | as v1 6.1, plus `grids` (`G_d`, `G_t`) | `frame.json` |
| `collision` | as v1 6.2 | (cache) |
| `bake`, `reach` | as v1 6.3 | (cache) |
| `walkable` | as v1 6.4, without line classes (the agent picks them). With `reach: off`, floors over each other keep their levels (below) | `walkable.geojson`, `edges.geojson` |
| `features` | as v1 6.6, including the exit ornaments in `zones/<zone>/<id>/ornaments.json` | `features.geojson` |
| `heights` | v1 6.5, written as 8-bit WebP per level with min and max in the sidecar, only for levels that have floor in `walkable.geojson`. The float rasters stay in the cache. The hillshade is computed in `compose`, not stored. Since 2026-12-30 also `heightmap.unreached.webp` where a map has large floors that nobody reaches from the exits (`unreached` in `walkable.geojson`), but no walkable floor and no room over them. compose takes the height of drawn floor from it where the level has none, in places more than 6 yalm wide that the file covers for more than two thirds (`Heights.beyond`). A smaller part would end in an edge across the floor, as on 257/0. Before, such floor had the height of the nearest other floor: wedges of tone on 266/0, and no shadow at the foot of the drops on 265/0. A map set up before then has no such file and comes out as it did. | `heightmap.L<k>.webp`, `heightmap.unreached.webp` |
| `barriers`, `drops` | section 52 | (cache) |
| `stops` | the unseen walls and the drops people cannot get back up, section 53 | `stops.geojson` |
| `texture` | **new**, section 7 | ~~`texturemap.L<k>.webp`, `texturemap.full.webp`~~ (cache, section 24) |
| `refs` | game map as WebP. Spalose's art goes to the cache only, for `check`. | ~~`gamemap.webp`~~ (cache, section 24) |
| `brief` | generated facts for the agent (section 9.1), from the data steps only | ~~`brief.md`~~ (`brief.md` in the run folder, section 24) |
| `render` (R0) | as v1 6.9 R0, a debug view in the cache only | (cache) |

**Levels with `reach: off`** (added 2026-12-22, after the run of zone 173). Zones with three or more maps count every floor of the bake, reached or not, because floors behind drops, lifts and doors are not reached from an entry (v1 Q10), and a cut map may hold no entry at all. v1 made one outline of all of it, on one level, so a bridge over a hall was in no level of its own: 173/2's was missed by the surveyor and the brief. The outline stays as it was, so no floor is lost, and each part of it has the lowest level that lies in it. The floors above that come on top of it, one outline per level, by the levels `reach` gives every span (the floors under it in its column). So a level-1 piece lies over level-0 floor, as with `reach: on`, and `heights`, `texture`, the brief and the surveyor's cover get every level there is. With `reach: on` nothing changed.

~~`all`~~ `setup` runs these stages in this order (`cli.SETUP_PARTS`): frame, collision, bake, reach, features, walkable, heights, barriers, drops, stops, render, texture, refs, brief. The agent comes next, then ~~`drawcheck`,~~ `compose` and `check`.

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
- Changed 2026-12-20: when nothing the maps are made from changed (the DATs, the cuts, `walkable.geojson`, the frame's numbers, the code; `made/texture.json` in the map's cache) and they are all there as the stage left them, it draws nothing. A run's data stages saved about 37 s with this.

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
- **Large maps** (2026-12-21, 111 and 112: 32768 px, 16 tiles a map, 10 of them empty). A `Drawing` puts the meshes and textures on the GPU once for all the windows it draws, and in this stage for all the levels, since only the cut differs. A window no triangle reaches is not drawn, and a tile that comes out empty is not written. The colour's alpha says where something was drawn, so the heights are not fetched for a texture map. Up to 2 tiles are encoded while the next is drawn: on 111 the replay peaks at 7.8 GB so (6.7 before), and at 8.9 with 3, for 25 s less. The pixels are the same as before.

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

**Drawn again since 2026-12-23** (Spalose), as section 39 says. This section is kept for the record of how it was until 2026-12-19, when they were removed (tooling plan, P2); its checks are gone.

Amended 2026-12-15 (section 20): **the decorator finds and draws the stairs**, after the cartographer. No stage finds them. The cartographer draws a rise with no wall as plain floor, and a rise at a wall as a wall (a ledge).

**Finding.** The decorator looks in its sandbox's height maps for floor that changes height across drawn floor with no wall in between. Its scripts may measure the height maps, never trace them (9.1). Then the texture map decides what each candidate is:
- lines across the rise, straight, crooked or wavy: treads, so a flight;
- dotted or broken lines across it: treads too, so a flight;
- nothing across it: a ramp. It gets no drawing, since the style sheet has no ramp style, and `compose` shades it as a slope from the height map like any other floor.

FFXI collision often makes visible stairs a plain slope, so the height map alone cannot tell a flight from a ramp. The texture map can.

**Styling.** The decorator styles each flight: treads ~~at least 2 map units~~ 1 to 1.5 map units apart (Spalose, 2026-12-23, section 39), square to the climb, as many as fit (a flight of 20 treads 0.3 yalm apart would be a solid block at a 2-px stroke); short close treads for a narrow steep flight, long spaced ones for a broad shallow one; treads that fan round a flight that curves with the floor. In towns it may leave out a flight of 4 treads or fewer.

**Record.** Each flight is a `<g id="flight.<name>">` of `rm-m-step` treads in `decor.svg`'s `stairs` group (section 19). Each candidate, flight or ramp, is a finding in `decorator.status.json` with what the decorator saw there: the rise, the texture, the decision and the styling.

~~**Checks** (`decorcheck`, section 19): every tread lies on drawn floor (90% of its length within half a yalm); the height rises under each tread, with the tread's normal within 15° of the gradient; and no flight has most of its treads on floor flatter than 0.1 yalm per yalm. The gradient is a plane fitted to the strip round the tread's middle 60%, out to the next tread on either side (at most 1.5 yalm), with flat ends, refitted once without the points more than 0.2 yalm (or 2.5 median residuals) off it. The heights are the flight's level height map, or where it has none (a stairway past an exit, in `context`) the extracted layer height map that covers most of the strip.~~

Calibrated on the 53 treads of 245's cartographer pass 2, grouped into its 12 flights. A round 1-yalm window took in the street beside narrow flights onto the walkway, and a one-tread strip saw a single step edge on the stairways past the exits, which are crowned (their edges about 0.3 yalm below their middle). With the strip above, 10 flights pass (worst tread 0.3° to 7.3° off). The two that fail are the treads past the Port Jeuno exit (24° and 31° off): the texture map shows no tread lines there, and the treads are not square to the curving path.

**Steps.** v1's riser-triangle `steps` stage was removed in build step 4. Any rise taller than `climb` is still an edge in `edges.geojson`, not a step.

## 9. The agent's drawing contract

The canvas, the units and the groups of 9.1 to 9.3 and of sections 19 to 23 are those of the maps finished before section 25, which changes them for every new drawing: px instead of map units, area groups instead of layer groups.

### 9.1 Inputs

The agent works in a sandbox folder, `agent-in/` in the map's run folder (`<work root>/runs/<zone>/<id>/`, section 24). The `agent-in` stage fills it with exactly these files, so what the agent can see is defined by the folder, not by trust. Large files are hardlinked, not copied: there are up to about 400 MB of texture maps per map. Symlinks are not used, since they would point outside the sandbox. Every file `agent-in` places is made read-only, so a scratch script cannot change an original in `zones/` through a hardlink. A hardlink shares the inode, so the original becomes read-only too. Every writer (`imgio` and the geojson and JSON writers) therefore writes a temporary file and renames it over the target, which works on a read-only file in a writable folder. Only `out/`, `scratch/`, `views/` and `preview/` are writable. *Since 2026-12-19 every placed file is a copy. Since 2026-12-30 the texture pictures (`texturemap.*`) are one file for all roles of a run again: the first sandbox gets a copy, and a later one a hardlink to it when the bytes are the same (`sandbox._share`), never to the cache's own. Where the disk does not link, it is a copy. A sandbox that stands is not changed.*

| file | why |
|---|---|
| ~~`PROMPT.md` (from `tools/mapgen/agent/`)~~ | ~~the contract below, the same for every map~~; the role skills since section 21 |
| ~~`view.py` (from `tools/mapgen/agent/`)~~ | the viewer: crops of the texture map, game map and height map (9.3); replaced by `ximap.py` in section 26 |
| `frame.json`, `brief.md` | the map, its levels and height ranges, doors, exits, warnings, and the game map's measured shift against the game transform (for 245 (11, 2) px at 2048) |
| `texturemap.*`, `gamemap.webp` | what the place looks like, and the game's own map (which also names places and shops) |
| `heightmap.*` | the floor height per level; where it has no value there is no floor on that level |
| `features.geojson` | boxes and points: doors, exits, sub-areas, markers |
| `style/` (copies of ~~`docs/style/style-sheet.md`,~~ `assets/style/tokens.json` and `assets/style/tokens.css`, and of `assets/stencils/` from the repository root, but for the door, stairs and ladder stencils, which the map does not draw, here and in `stencils.svg`: 2026-12-20; since 2026-12-29 the decorator and the reviewer get `stencil-gallery-*.png`, the common stencils with id and use, made by `build.py` from the tokens; the specialized ones are in the folder only, each with its use in its first lines) | the drawing vocabulary |
| `exits.json` | the generated exit and passage-stub ornaments only, taken from `zones/<zone>/<id>/ornaments.json`, plus `docs/ornaments/format.md` |
| `drawing.svg`, `labels.json` | its previous work, if any |

**Amended for attempt 3: no walkable vectors.** `walkable.geojson` and `edges.geojson` stay out of `agent-in`, and so does any line or polygon made from them (except the rooms' floors, `rooms.geojson`: 22.8, and since 2026-12-21 the walkable floor itself: 22.9). What stays, file by file:
- `features.geojson` stays: its doors, zone lines, sub-areas and events are the client's RID boxes and its markers are points, each put into the map's own frame from its place in the world in `zones/<zone>/` ([zone-data.md](../zone-data.md)). Until 2026-12-31 they were the pixels of the old addon's picture, which were wrong on a map with a frame of our own (202/0). None comes from the walkable area.
- `brief.md` stays, with numbers only: floor area per level, the box of each upper piece and unreached patch, positions of exits, doors and markers. Its interiors note points at the `sub_area` boxes. Its water table (2026-12-21) lists the data's water where floor touches it and the water pieces of `floor.geojson`, says that water is cut out of the floor, and gives for each what the game map shows there (its median colour: water, a filled shape or plain ground; under 12 px too small to tell), since the data's flag can be wrong. Water is no longer listed as floor nobody walks. Every role gets the brief, the surveyor too (its positions are px).
- `view.py` loses its walkable overlay. `--over steps` draws instead where the height map ends or steps by more than 1 yalm, read from the height map image.

The height map still shows where floor is, as an image: no value means no floor. That is fine. It is a picture to draw from, like the texture map, not an outline to copy. ~~`drawcheck` is unchanged and still measures the drawing against the walkable area; its error crops show the reference near each error.~~

**The agent never gets Spalose's art of the map it draws, or anything derived from it.**
- No file from `addons/remapster/img/maps/`, no `art.png`, and no `check` output (overlay, diff, report) goes into `agent-in`.
- There is no exception: the gallery (9.5), crops of Spalose's art of other zones, went on 2026-12-31.
- From the ornament file, `exits.json` takes only entries whose rule starts with `exit.`. It takes no `manual` entries, no `overrides` and no `mapgen.agent` labels.
  - The attempt-1 agent placed its 10 `mapgen.agent` labels in `metadata/ornaments/245.json` by looking at the art, so build step 1 removes them. Git history keeps them.
- `brief.md` is written from the data stages only. It never includes the findings in `zones/<zone>/<id>/settings.json`, the Lower Jeuno facts of this spec or v1, or anything from attempt 1's report.
- ~~`drawcheck` output never mentions the art.~~
- `agent-in/MANIFEST.txt` lists every file with its hash. Criterion L11 checks two things:
  - **Copied documents** (~~`PROMPT.md`, `view.py`,~~ `style/`, `format.md`) are pinned by their git blob hash, and must match the committed versions. These sanctioned inputs talk about the art by design, so they are not grepped, but nothing map-specific can slip into them.
  - **Files generated for the map** (`brief.md`, `exits.json`, `frame.json` without its check settings, the geojsons, the sidecars~~, and `drawcheck.*` when present~~) are grepped for `mapgen.agent`, `addons/remapster/img/maps`, `art.png`, `Spalose` and the word "art" (whole word, any case). Any hit fails. "Whole word" counts `_` as part of a word, so a key like `art_style` would not match; that is why `agent-in` drops `params.art_style` and the other check settings from its copy of `frame.json`. The contents of a `data:` URI are left out (`sandbox.EMBEDDED`, 2026-12-30): the code of a mask on 15/0 spelt "aRT" by chance and stopped its review. What stands beside it in the line still counts.

**Helper scripts.** The agent may write and run its own throwaway scripts inside `agent-in/scratch/`, for example to measure where a step in the height map runs, or to write the SVG from coordinates it chose. It must not turn the height map into outlines wholesale (amended for attempt 3). It writes nothing anywhere else except its outputs in `agent-in/out/`.

### 9.2 What it draws

The agent writes `drawing.svg` and `labels.json` into `agent-in/out/`. `agent-out` copies them to `zones/<zone>/<id>/` ~~once `drawcheck` passes~~.

`drawing.svg` uses `viewBox="0 0 512 512"` in map units. It holds these top-level groups, in this order, each with a fixed id:

| group | contents |
|---|---|
| `floor-L0`, `floor-L1`, ... | the walkable floor per level, simplified: filled paths with `rm-f-floor_built` or `rm-f-floor_field`, by the ground, or `rm-f-paper` for a covered way (section 37) |
| `water` | water the map shows (`rm-f-water`) |
| `context` | faint context outside the walkable area: neighbouring roads, the gate houses (`rm-f-*`; `compose` draws the group at `fills.context.opacity`, 0.45, 2026-12-20, and gives the ways past the exits their sides and an end that fades, section 11) |
| `interiors` | shop interiors as faint outlines (v1 Q5 stands) |
| `buildings` | empty since 2026-12-17 (section 18) |
| `walls` | the edges of the floor: `rm-m-wall_built`; `rm-m-wall` (natural edges, wobbled later by `compose`); `rm-m-water_edge` |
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
The rules are in the style guide (`walls.html`; `city.html` for the long straight walls of a street).

**Labels.**
- `labels.json` holds ornament entries in the existing format, without `source`, as in v1 8.2. `compose` writes them into the `generated` section of `zones/<zone>/<id>/ornaments.json` with the rule `mapgen.agent`.
- A label's text must come from a file in `agent-in`: a name printed on `gamemap.webp` (the client map names 245's shops, squares and bridges), a zone name, or a name in the brief. Each entry says where in a `note`: for example `"note": "gamemap: printed at (248, 330)"`.
- `exits.json` has the generated exit labels. The decorator's `labels.json` starts with all of them, so it places one by moving it: the entry with the same id in `labels.json` is the one `compose` draws, and the generated one is left out. A placed exit label is therefore in `labels.json` and `map.svg` only. The `generated` section of `zones/<zone>/<id>/ornaments.json` keeps the generator's entry, so whoever reads that file replaces its entries with those of `labels.json` that have the same id. An entry may set a `leader`; one that is drawn ends on floor (section 19).
- What an editor changed or removed in `labels.json` has marks of its own, and stays (section 50).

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
- The game map as the composition, the fitted walls of a street, sunken channels and thin things such as fences are in the style guide.
- **Hidden walls under bridges** go in `walls-hidden`, drawn all the way across.

**Amended for attempt 4** (the attempt-3 report's ranked fixes; the rules of attempt 3 stand).
- **Crossbars and channels.** The brief marks each upper piece that crosses the street (`structure.overlaps`, kind `crossing`; since 2026-12-21 only where it spans at most 3 yalm of height, at least half the level-0 floor under it lies an agent height or more below it, and at least a fifth of the ground round it is lower too, so a ramp or a deck beside the street is not marked). Its rooms table says which room holds two storeys of its own (a room of one sub-area where at least 50 yalm² and a quarter of its reached floor have floor an agent height above other floor). The agent draws such a piece as a plain bar in `floor-L1`, square to the street. Each of a sunken channel's two long walls is one line end to end; under a bar it goes on in `walls-hidden` instead of breaking.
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
- **`brief`** is a stage after `refs`. It writes `brief.md` from `frame.json`, the geojsons, the height map and game map sidecars and the geometry summary: the map's kind and scale, levels with heights, upper-level pieces over 2 map units², exits with their destinations, doors with their size and height (those that lie in the floor, by the game's box, in a table of their own; they open no wall, so Rooms and "Floor behind a door" leave them out), markers, warnings (unreached floor over 20 map units², water, interiors) and the game map's shift. It reads no findings, no art and no check output.
- **`agent-in`** (`sandbox.py`) places the files of the table above. The copied documents and `style/stencils/` are pinned: `MANIFEST.txt` gives each one's git blob, and `agent-in` stops if a blob is not the committed version (commit first). The previous `drawing.svg` is copied read-only into the folder's root; the agent copies them into `out/` to revise them.
  - Files are read-only and `style/` is not writable. The root itself stays writable, ~~because `drawcheck` writes `drawcheck.json` and `drawcheck.md` there~~; `verify` flags any other file the agent leaves outside its four folders.
  - `agent-in` refuses to replace a sandbox whose `out/` holds work, unless `--force`.
  - `verify` (criterion L11) rechecks every manifest hash and pin, looks for art files anywhere in the sandbox (`art.*`, anything under `addons/remapster/img/maps`), and greps the generated text files ~~and `drawcheck.*`~~. On 245 it finds nothing.
- ~~**`agent-out`** runs `drawcheck` and `verify`; with no errors it copies `out/drawing.svg` to `zones/` by rename. With errors it copies nothing and records the failure for the coordinator (22.7).~~
- **`view.py`** needs numpy and Pillow, and `rsvg-convert` for `--over drawing`. `--level full` shows `texturemap.full`. A crop is shown at its source resolution up to 1024 px, and enlarged to at least 512 px; the texture map of 245 (16 px per map unit) gives 1024 px for a 64-unit tile. `view.py zoom <u0> <v0> <size>` (or `<u0> <v0> <u1> <v1>`) puts every image of the sandbox for one box in one picture: the texture map of each layer, the drawing (and decor) over one of them, the height map of each layer and the shifted game map, each a panel in the same frame with its own ruler, at most 1024 px.
- **PROMPT.md** asks the agent for `out/notes.md`: what it was unsure of and the scripts it wrote in `scratch/`.
- **Not built:** the R0 fallback picture of section 7 (`agent-in` gets R0 where the texture map has holes). 245's texture map has none, so nothing calls for it yet.

### 9.5 The gallery (attempt 3)

**Removed 2026-12-31** (Akaden): the gallery, 11 pairs of a height map crop and Spalose's art at the same spot, which the cartographer and the decorator got from zones other than their own, with `mapgen gallery`, which built it. It went because its pictures and captions contradicted the style guide, which is newer (strokes on rocks, dark stairs, rooms without a door), and because few sessions still opened one: 52 of 337 looked at between 2026-12-26 and 2026-12-31, with no sign that it helped. The style guide and its sheets show the style now, and nothing took the gallery's place. The guards that keep the hand-drawn maps and their crops from the roles stay.

## 10. Height shading

`compose` draws the shading from the height rasters (section 5). The agent does not draw it, and cannot override it (Q4), but for the three points its scale runs between (section 23). There are two parts, the tone and the shadow at drops, in the `shading` layer, both clipped to the agent's drawn floor.

### 1. Tone by height

Each floor is tinted from dark to light as height rises, over the map's walkable height range: the 5th to 95th percentile, all levels together, widened to a minimum scale on a map with less (section 23).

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
- **Under stacked rooms** (2026-12-21, after 243's plaza). A level's height map holds the highest floor at each place, so where a drawn floor runs under an upper floor that is not drawn on that level (a room or deck over a street, a sunk passage), its heights are the upper floor's and the tone shows a light patch. `compose` (`Heights.under_upper`) takes each such patch inside its tone region, reads the floor of the region within 4 yalm round it, and, when the patch's own heights are more than 2 yalm from that floor and another level's height map is within 2 yalm of it there, takes that level's heights for the patch. A drawn upper floor keeps its own heights, and a patch whose upper level is far from the floor round it (a street under a walkway) keeps its own. The pixels changed are in compose's log as `tone_from_upper_px`. On 243 it took away the plaza patches; on 231, 234 and 244 it changed a few hundred pixels and on 230, 235, 236, 245 and 246 none. Since 2026-12-30 two more cases: where the chosen level has no height in such a patch, or one far from the floor round it, another level's near it stands in (the ridge of 253/0 lies on levels 1 and 2); and a patch with no height of its own and no floor round it to go by takes those of the lowest level over it (two of the four outer islands of 130/0, which the data has a storey up). Since 2026-12-31 the floor round a patch is judged by its large pieces that no upper floor hides (62/1, where scraps of a pit's bottom stood for the hall), and drawn floor with no height in its own level takes those of a lower one, as far as they lie within 2 yalm of the floor round it and their middle within 1 (`Heights.from_lower`; 178/15, 190/1; not the way down beside an arch, 143/2). A patch that no single height round it fits, a long strip down a slope, goes by the floor beside each part of it (5/0). The same day: a drawn level without any height map takes the heights of `heightmap.unreached` too (the stands of 206/101, which nobody gets up to: they had neither tone nor shadow), and a piece of drawn floor that has heights for less than a tenth of it, on a map where no other level has them for half of it, goes on at the height of the floor it joins with no drawn wall between, where more than half of that has heights and they lie within 2 yalm of their middle (`Heights.joined`). Those are the falls of 5/0 and 253/0, too steep to walk on: the data has no height there, and those of the ridge above and the snow below met halfway down in a hard edge.

- **What stands on the floor and is none** (2026-12-21; `Heights.bare`). Before the shading, two things leave the heights, and their pixels take the height of the floor beside them:
  - a roof that reaches past its room's outline: within 3 yalm of an outline in `interiors`, more than the climb over the ground beside it on the same side of the drawn walls (239's manors had a pale halo; on the scale of section 23 it no longer shows, but a tall map would bring it back);
  - loose things: narrower than 5 yalm, up to 80 yalm², more than the climb over the floor round them, and with no drawn line within 1.5 yalm. A line says that the height is meant. On 112 four beams lay as streaks in the hillshade.
  `heights_taken_out_px` in `compose.json` counts both.

### 2. The shadow at drops

Along the foot of every drop with a line, on the lower ground (H-06, Spalose, 2026-12-23): section 39. An earlier drop shadow, under steep falls with no wall, was removed on 2026-12-17; a map composed with it loses it when it is composed again.

### 3. No hillshade

Taken out on 2026-12-23 (H-03, Spalose): no light on slopes, on any map. It had been drawn in fields only.

### New tokens

These go in `assets/style/tokens.json`. Their values are first guesses, to tune on 245, and Spalose is asked about them:
- `shading.height` {`low`, `high` (about `#ffffff`), `bands_town` 5, `bands_field` 12, `opacity` 0.35}.

This changes the style sheet's rule that towns are flat. Spalose's Lower Jeuno predates his height details, so it looks flat, while his later maps do not. The change is flagged to Spalose in `docs/style/README.md`, as Q12 was in v1.

### Tests

- Two terraces split by a drawn wall: the higher one renders lighter, and the tone edge lies on the drawn wall.
- Two terraces joined only by a flight: two flat tones and a ramp on the flight, with no isoband edge.
- A flat map gets one band.
- A steep fall with no line along it gets no shadow.

**As built (build step 5).** `compose.py` follows the rules above, with these details:
- **Layer order.** The floor fill is opaque, so a multiplied layer under `terrain` would never show. `shading` moved to just above `terrain` in `tokens.json`; the change is flagged to Spalose with the new tokens.
- **Closing gaps** joins each wall end to the nearest other wall, or to the drawn floor's edge, when it is under 2 yalm away. A morphological closing does not bridge two walls that end in line, which is the usual door gap.
- **Regions** are grown back by the 0.25-yalm wall strip, clipped to the floor, and painted lightest first, so the tone edge falls on the wall's centre line under the stroke. Upper levels are painted after lower ones and cover them.
- **A flat map** is all on the main floor's step, so it is untinted.
- **Clean shapes.** One path per level and tone step; a region that climbs far goes from step to step along its length, up as well as down (H-02; until 2026-12-28 its flat tone covered the lighter steps, and a climb over less than a tenth of its floor had none), and a flight whose two ends have one tone joins that shape.
  - Heights within 0.75 yalm of a drawn wall are left out. They and the holes in the height map take the nearest height left in the region, so a tone edge beside a wall falls on its line. They never take it, nor a tone, from across a drawn wall of any level, also where the region goes on round the wall's open end (2026-12-20). Where heights are missing, more than 3 yalm from a wall, the nearest ones meet in jumps. Such a jump is a cliff only from a third of a step on, else the edge of a tone is ragged on a slope with gaps (205/16, 205/17, 2026-12-28). Such a jump, or a drop with no line that is lower than a step, is an edge only where it is at least 12 yalm long (`CLIFF_LONG`, 2026-12-31).
  - **Strays** (`strays`, 2026-12-31): a small or thin piece of the height map that is not the floor's lends its height to nothing round it: a storey below seen through a shaft (158/1), a root or a rock where the floor has no height (68/3, 99/5), the foot of a rock or a trim along a wall (140/1, 275/2), the floor of the other side of a wall. Pieces end at gaps and where it is steeper than people walk. A piece is a stray under 40 yalm², or thinner than 5 yalm with no drawn line towards the floor, when it lies more than 1 yalm, and more than half a yalm for each yalm of the way there, over or under the nearest larger piece.
  - **Straight edges** (`straightened`, 2026-12-31): where a tone ends on a slope, each pixel takes the step that has the most of the floor within about 5 yalm, on its own side of walls and cliffs, so the edge runs across a way from wall to wall, whatever rises along its sides (62/1, 205/16, 205/17).
  - **A level just at an edge** between two steps (`whole_levels`, 2026-12-31), within half a yalm, has one of the two, as most of it and of the floor it goes on as has (274/1). The foot of a way that climbs from the level is none of it (231/0); a smaller piece beside it that lies a little over or under the edge and leads nowhere goes with it (274/2).
  - **Floor under a drawn upper floor** lends its height to nothing that shows (9/2), and a climb counts from 40 yalm² on, not from a hundredth of all the floor that hangs together.
  - Inside a region a patch under 40 yalm² takes the tone beside it (on 230 and 245 the scraps reach 31, the one real patch 1,095). Edges that follow no wall are simplified to 0.5 yalm, and before the steps are parted the heights are evened out over 2 yalm (`TONE_EVEN`), not across a wall or a cliff, so an edge runs straight across a way (160/4, 2026-12-28).
- **Low raises are never shaded** (the owner's rule: kerbs, counters, benches, crates). A patch of one band takes the band of a larger patch it touches when their median heights differ by under 1 yalm. A patch with such neighbours both above and below is part of a climb and keeps its band. Inside a region of a town or dungeon it is a third of a step instead of 1 yalm: floor just under the edge of a step had pale patches wherever it rose a little (63/7, 143/2; 2026-12-28).
- **Rooms** (`interiors`) get no tone from the lowest level; an upper floor over a room keeps its own.
- **Tests** (`tests/test_compose.py`) run the cases above on hand-made `drawing.svg` files for a synthetic map, plus the layer contract, the hide hook, G10, the labels and the preview.

## 11. `compose`

`python -m tools.mapgen compose <map>` builds `map.svg` and `map.png` from:
- `drawing.svg`;
- the height maps;
- `labels.json` and `zones/<zone>/<id>/ornaments.json`;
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
- a way past an exit (a `context` shape that goes on from the floor) gets a thin line (`detail`) along each side where no wall is drawn, and its fill, its sides and the walls beside it fade out over its last `fills.context.fade_px` (64 px, or half of a shorter way), as on the game's own maps (2026-12-21). The far end is the farthest from the floor along the way, so nobody marks it; a way under 24 px is left as it is; Water that the decorator laid on it as a tint, among the decorations, fades out with it (33/0, 2026-12-30).
- labels are drawn with leaders and `\n` line breaks (attempt-1 problem 5);
- the grid uses the ornament defaults.

The `.art` copy-through and the hide hook are kept from v1 9.4, unchanged, and so is the G10 test. They now read the previous `zones/<zone>/<id>/map.svg`.

**Preview.** `compose --preview <map>` is what the agent runs.
- It reads `agent-in/out/` and the files in `agent-in`.
- It writes only `agent-in/preview/map.png`, and the viewer's `preview` source reads it.
- It skips the `.art` copy-through and the hide hook, since those are people's hand work.
- It never writes to `zones/` or the addon's `metadata/`.

**As built (build step 5).**
- The `.gen` groups are those of the table: `paper.gen.fill`; `terrain.gen.walkable-L<k>`, `.edge`, `.tone`, `.context`; `shading.gen.tone`, `.drops`; `water.gen.fill`, `.edge`; `walls.gen.L<k>`, `.hidden`, `.interiors`; `steps.gen.stairs`; `buildings.gen.blocks`, `.doors`; `decorations.gen.stencils`, `.stencils.standing` (all standing symbols, section 39). v1's `paper.gen.edge`, `shading.gen.render`, `steps.gen.steps` and `buildings.gen.bridges` are gone; `check` reads the contract from `compose.GEN_GROUPS`.
- A wall goes to the level whose drawn floor (grown by 0.5 yalm) holds most of it and whose edge is nearest. Stroke-only water shapes go to `water.gen.edge`. Hidden walls are dashed line by line (section 39). Shapes the agent left without an id get `<group>.<n>`, so the hide hook can name them.
- ~~`compose` refuses a drawing with `drawcheck` structure errors. Geometry errors are `agent-out`'s gate.~~
- A map with no `drawing.svg` is skipped, so ~~`all`~~ `setup` and `regress` still run on every map; `check` then reports no `map.svg` and passes its SVG gate.
- `map.png` is rendered at the frame's grid beside `map.svg` and ignored by git. The preview is rendered at 4096 px, and its shading is worked out on at most 4096 px too (2026-12-21); the final map uses the whole height grid, 8192 px on large fields.
- **Speed** (2026-12-21). `compose` works inside the floor's window and in parts of 512 px side by side, and keeps grey images as grey PNGs of just that window. The picture is the same to the pixel on all 18 finished maps.
- **A covered passage** (walkable, under rock, as 240's two): a floor piece on `floor-L<k>` with the class `rm-f-paper`, the land's colour, and its sides on `walls` as ~~`rm-s-detail`~~ `rm-s-trail`, two dashed lines (2026-12-23, section 37), brown, 60 %, 2 px, dashes 5 and gaps 3 (Spalose, 2026-12-23). It is still floor to `reach`.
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
| L11 | the agent never saw the art of its own map | `agent-in/MANIFEST.txt` has no art file, no `edges.geojson` or `floor.geojson` (`walkable.geojson`'s walkways and rooms are given since 2026-12-21: 22.9), the copied documents match their pinned hashes, and the grep of the generated files (9.1) finds nothing |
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
   - `frame`, `walkable`, `features` and `heights` write to `zones/245/0/`.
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

The owner accepted every default below on 2026-12-14, including `map1/` for one-map zones (Q7; since 2026-12-22 `<id>/`, section 32). They are decisions now.

| # | question | decision |
|---|---|---|
| Q1 | Is the texture map (and the decoded game map) committed? | No. Both are renders of Square Enix data: generated into `zones/`, ignored by git, rebuilt from the DATs. |
| Q2 | Should large binaries in `zones/` use Git LFS? The repo is already 4.1 GB without it. | No LFS for now. The only committed images are the height maps: 8-bit WebP at the height grid, 2048² at scale 3-4, 4096² at scale 2 and 8192² at scale 1, mostly nodata in towns. Measure on 245 in step 1. Revisit if `zones/` passes 50 MB, or any one file passes 5 MB. |
| Q3 | Where does the shipped SVG live? | `zones/<zone>/<id>/map.svg`. `img/svg/` is dropped before anything is committed there. |
| Q4 | Who draws the shading: the agent or `compose`? | `compose`, from the height maps by fixed rules. It is the same on every run, and it cannot drift. |
| Q5 | Are the height maps committed? They are measured from Square Enix collision, but they are our measurements, not their art. | Yes, as data, like the walkable shapes the SVG already ships. |
| Q6 | Are the `drawcheck` tolerances (9.3) right? | Calibrated in build step 2 on 245 with a scripted simplified drawing (9.3); the review of attempt 2 settles them. |
| Q7 | One-map zones: `map1/` or the zone root? The owner's example put `map.svg` at the zone root. | ~~`map1/`~~ `<id>/` always (section 32), so no tool branches. |
| Q8 | No GPU or EGL on the build machine? | `texture` fails with a clear message. EGL works on the current build machine; OSMesa is not installed, and is added only if needed. |
| Q9 | Stair false positives: striped paving or railings inside walkable floor. Is the agent's confirmation enough, or should the brief drop low-score regions? | The agent confirms each region, and the brief lists all of them with scores and signal. Revisit after attempt 2's stair review. Superseded by section 20: the decorator finds the stairs. |
| Q10 | Height tone across the zone or per map? | Per map, over its own walkable range, so each map uses the full scale. Since 2026-12-21 a map with little height does not: section 23's minimum scale. |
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

Added 2026-12-15 after the owner's review of attempt 4. Missing shops, the broken Tenshodo chain, the missing fountain, the missing tower and residential arcs and the cut-short stairs come from the pictures, not the drawing agent. Part of the walkable floor is hidden from above (roofs, ceilings, box rooms, upper shops over lower shops, bridges), or cut away by the fixed cut of section 7. mapgen becomes, in the owner's order: (1) an agent extracts the texture and height maps, (2) human review, (3) an agent draws the walkable areas, (4) review, (5) an agent adds landmarks, labels and lines, (6) review. This section is step 1 only. The drawing step is unchanged for now.

**The agent trims; tools measure.** An agent starts from a top-down view of all the visual geometry (zone and sub-area meshes, as section 7 renders them) and removes geometry until every walkable floor is visible from above. It gets tools, not an algorithm:
- `extract view <map> --trim L --kind tex|depth|cover [--box u0 v0 u1 v1]`: a render of the whole map or a crop with the current trim, with a map-unit ruler. `cover` marks the trim's target floor visible (green), hidden (red, with the hiding mesh's id) or empty (orange), bare (grey: nothing drawn over it even untrimmed, left out of every share and reported as `bare_u2`), other reached floor blue, unreached floor left visible cyan. The filters of section 26 work on the texture (`tex`, under the marks of `cover`, both halves of `compare`) and, as in `xi crop`, on the game map (`compare`, `gamemap`), never on `depth`; the name and a line at the bottom say so, and each use is logged with its box in px.
- `extract meshes <map> [--trim L] (--box ... | --at u v)`: the meshes over a spot, highest first, with ids, names, heights, and what the trim does to them.
- `extract cover <map>`: coverage per trim and overall, and the largest hiders.

**Visibility target.** Our own Recast bake (section 6), used here only as the target: every reached floor span of the main bake and of each sub-area bake. A span is visible in a trim when the top surface over it, or within one span of its centre, is at most 1.5 yalm above its floor (below the agent height of 2). Unreached floor is context: reported, not required.

**Trims and the trim file.** The agent decides the trims. Each trim in `zones/<zone>/<id>/trim.json` names its target floor (selectors by bake, bake level, box and height) and its operations, each with a reason:
- `cut`: drop what is above the trim's floor surface + `above` yalm (the section 7 cut), or above a fixed height `h`, everywhere or in a box;
- `drop`: remove meshes by id, or triangles by box and height;
- `keep`: spare meshes or triangles from every drop and cut, for context the game map shows (the fountain, the tower's arcs, the full stairways).
- `scenery`: tag meshes as scenery, context that is not part of the place (245's Upper Jeuno rampart band at +122). Scenery renders like anything else, and the tag is kept for the drawing and ornament steps.
- `notfloor` (added 2026-12-20, tooling plan T8): floor the bake walked onto that is not floor: a cart, a crate, a roof ornament, a canopy top. It takes a `box`, a `source`, `ids` or `names` (the floor lying on those meshes; all given keys must hold), with `h` and `why`, and holds for the whole map, whichever trim it is in. See "Not floor" below.

**Not floor (added 2026-12-20, tooling plan T8, `tools/mapgen/notfloor.py`).** on 235 the bake reached two market-stall canopies (the reviews called them carts) and three roof diamonds (P21 to P25). They stood in the data as level 1, and no role could take them out. A `notfloor` op does:
- by `ids` or `names` it takes the floor on the mesh's faces that slope 60° or less (`MESH_SLOPE`), not on its steeper ones, whose sides reach down to the street beside them (2026-12-20);
- a trim height map's sidecar lists each piece in height slices 2 yalm high (`SIDECAR_BAND`), each with its own outline and heights. 235's roof shells run from the street to their tops, and one outline with one band from 6.05 to 12.55 yalm made `measure.py` mask the whole shop floor under them (2026-12-20);
- its spans leave `reached`, as a vehicle's do, so cover, the targets, the height ranges, the cuts' floor surface and the floor nobody walks all leave them out. `extract cover` lists each op with the floor it took out, and says when an op marks none;
- the `walkable` stage leaves them out of its pieces and rooms, and `geometry/summary.json` lists them under `notfloor`. The level height maps, compose's tone and the brief follow from that. `extract build` (so the surveyor's agent-out) reruns `walkable` and `heights` first when the ops changed (`frame.json` keeps a digest of the ops the committed files were made with); taking an op out brings the floor back;
- it changes no pixel of the trim maps (a `drop` takes the object out of the picture). Each trim height map's sidecar lists the outlines in px (`notfloor`), and `measure outline`, `room` and `drops` leave them out;
- an editor's `exclude` remark on a `sub_area` or a `box`, in the surveyor's or the cartographer's feedback, counts as such an op. On a `sub_area` it takes the whole room, as the brief and the criteria do, and a `box` beside it only says where the room is. An `h` on a `sub_area` is ignored, and `mapgen feedback` reports it: use a `box`, or a `notfloor` op with `source` and `h`. A `box` alone takes the floor inside it, at the heights `h` when given. The brief and the criteria read the same feedback of both roles, but leave a `box` with an `h` to this op, as they cut at every height. A remark on a `feature` (a door) does not count. A new or changed `exclude` remark makes the replay out of date (section 24); other remarks do not;
- agent-out's line for the surveyor (printed, and in its status file's history; also in a refusal) gives the reached floor the ops and remarks took out, in all and each, after the cover shares;
- `extract rooms --small` lists candidates: the walkable pieces above level 0 under 20 yalm², the mesh under each, whether an op covers it already, and an op to paste. Landings and balconies are on the list too, so each needs a look.
It takes floor away; it does not move floor to another level.

Stacked spaces (a shop under a shop, a secret room under a back room) get their own trim, or a box cut, as the agent judges. The format is in `tools/mapgen/extract.py`.

**Floor no picture shows (added 2026-12-22, `tools/mapgen/leftout.py`).** The cover passed twice while a bridge was missing. Nobody reaches 240's upper river bridge, so no share counted it; 173/2's rock bridge was in no trim's target, 0.6% of the floor. And floor that was cut away counts as visible, since the test is only that nothing lies above it. So `extract cover` also lists, passed or not, the patches of 20 map units² or more that no trim shows (no top surface within 1.5 yalm of them) or that the trim marks as not floor: place and box in px, size, height, and what lies under them (water, other floor, nothing). Largest first, those the trim marks after the others (it gives a reason for each), at most ten, then a count. A patch is listed when somebody reaches it (before any mark), or when it lies over water or other floor and meets solid ground at two ends or more, as a bridge does. The other patches nobody reaches (roofs, hilltops, ledges) are one count. `cover.json` has the list as `left_out`, and the brief as "Floor no picture shows". It is a report: `passed` does not read it. Whole objects the trim takes away are not listed: on 240 that is 349 objects over 20 map units², mostly roofs and trees, with the bridge at place 284.

**Floor nobody reaches is named too (added 2026-12-23).** 123's cover passed while no trim showed a cave (34 map units²) and a terrace (131, in two halves). Nobody reaches either, so no share counts them, and since they cross nothing the list only counted them: "4 patches (205.8 m.u.²) ... roofs, hilltops, ledges". The others nobody reaches now have a list of their own, `left_out.unreached` in `cover.json`: all that a trim can show and does not mark, largest first, with place, box, size, height, what lies under them, and whether something is drawn over them (`roofed`: a cave or a room, seldom a roof; a hill under trees too). `extract cover` gives the ten largest a line each and the next forty by place and size, and prints both lists first, before the shares, with the number of places and their area in the first line. The brief keeps the first list only; its warnings have the floor no path reaches. It stays a report: `passed` and its limit are as before.

**Replay.** `extract build <map>` replays `trim.json` without the agent. It writes, per trim, `texturemap.<trim>.webp` (texture grid, not committed) and `heightmap.<trim>.webp` (height grid, the trimmed visual mesh's height; committed) in `zones/<zone>/<id>/extract/`, with the trim's coverage in each sidecar. The `extract/` folder keeps them apart from the level maps the drawing step still reads. Coverage overlays and `cover.json` go to `build/mapgen/<map>/extract/`. (Section 24 moved the replay to the work root's `cache/<zone>/<id>/extract/`, out of git, and the overlays to the run folder.) `extract sheet <map>` writes the review sheet: per trim the texture map, height map and coverage, and before (the section 7 cut) and after crops of the review spots listed in `zones/<zone>/<id>/settings.json`.

**Height range (amended 2026-12-15, owner).** A trim's height map spans its walkable floor (the target spans), from 8 yalm below its lowest floor to 16 yalm above its highest, for every zone. 8 yalm below reaches a pit or channel bed a storey under the floor; 16 yalm above holds a two-storey building with its roof at the map's normal zoom. Heights outside the range take its end values. The sidecar's `range` records the floor range, the two paddings, yalm per step and the share of pixels clamped at each end. The range comes from floor, never from geometry, so scenery cannot stretch it. On 245 this goes from 0.67 to 0.14 yalm per step in `ground`.

**Done** when every trim shows at least 98% of its target floor visible, at least 98% of all reached floor is visible in some trim, and the owner's five problems are fixed or explained. Then an editor reviews (step 2).

## 17. Walkable drawing (pipeline step 3)

Added 2026-12-15 after the owner accepted the extraction (section 16). Step 3 of the owner's pipeline: an agent draws the walkable areas only. Landmarks (fountains, buildings, towers, arcs), labels and leader lines are step 5. Everything in section 9 holds, except:

- **Inputs.** `agent-in` places the trims' maps (`texturemap.<trim>`, `heightmap.<trim>` from `zones/<zone>/<id>/extract/`) instead of the level maps and `texturemap.full` (from the work root's cache since section 24). A map with no extraction keeps the level maps. `view.py` takes `--layer`; its height colours span the layer's walkable floor (`range.floor`), with anything higher in white.
- **Brief.** It gains "The pictures" (each trim's reason, floor range and coverage, and the trim's `keep` and `scenery` reasons, from `trim.json`), and a Rooms table: each room's reached floor, height, box, the layer that shows it and the doors within 1 yalm. Floor behind a door lists its doors. Unreached floor touching an exit's box (within 3 yalm) is named as the way on past that exit, to be drawn in `context` as far as the game map draws it (since section 37), when it lies at the height of the exit's floor and is no hillside (`brief.ways_on`; 111 and 112 had plateaus of up to 66,750 yalm² called roads, 2026-12-21). Water lists all water surface of the data that shows from above (`water.webp`), also where no floor touches it, names the empty space that picture opens beside it in one line (111: 4.9 million yalm² at made-up heights), and says `unsure` where the game map shows water on a part only. A map without doors and rooms gets no word of them. Amended 2026-12-18 (the owner's review of 230): not past a `residential` exit. It leads to the Mog House, not a road; the brief's Exits table names it "the Mog House" and asks for nothing past it, and `floor.geojson` gives the floor there the reason "past a residential exit". Like all floor past an exit it stays allowed in `context`, never required.
- **Rooms.** Each room is one ~~closed~~ outline of its real floor in `interiors`, not its trigger box. ~~`drawcheck` checks it (the `rooms` row of 9.3), and L6 now needs every room to pass.~~
  - ~~Amended 2026-12-18 (the owner's review of 230, whose Tanners' Guild, sub-areas 326 and 327, got two crossing outlines): rooms stacked one above the other get ONE outline, the union of their floors, unless their shapes differ a lot. The brief and the cartographer's skill say so. The `rooms` row already takes it, since it wants 85% of each sub-area's floor inside some closed `interiors` shape, and `empty rooms` finds nothing inside it.~~
  - Amended 2026-12-19 (the owner's decision G1, G2 of the tooling plan): each room is its own outline, open at its doors and nowhere else, also when stacked rooms cross. The brief says so.
- **Edge covered.** The outline of a closed `interiors` shape counts as covering the reference outline, as coverage already counted its area. Back yards need no `walls`.
- **No labels.** The agent writes no `labels.json`. `compose --no-labels` draws no label, exits included, and leaves `ornaments.json` alone. `buildings` and `decorations` stay empty.
- ~~**Process, enforced.** `drawcheck` logs each run to `agent-in/drawcheck.log` and refuses a run past 3 (`sandbox.ROUNDS`). agent-out and `check` run it without counting. `verify` (L11, and so `agent-out`) fails on more than 3 logged runs, on a `drawcheck.json` with no log, and, until section 22 lifted it, on any scratch file that called a contouring, tracing or vectorising routine (`sandbox.TRACING`).~~

## 18. Surveyor, cartographer, decorator; notes and status files

Added 2026-12-15 after the owner's review of walkable drawing 1. mapgen's agents get names: the **surveyor** gathers the floor data (texture maps, height maps, the walkable mesh, the trims: section 16), the **cartographer** designs the floorplan (floors, walls, ledges, edges, rooms in the walls: sections 9 and 17), and the **decorator** adds the flourish of the original map and the notes from people (step 5, section 19). `agent/EXTRACT.md` becomes `agent/SURVEYOR.md` and `agent/PROMPT.md` becomes `agent/CARTOGRAPHER.md` (both skills since section 21).

**The cartographer draws floor, not just walkable floor.** A fountain's basin is floor, with no hole under it. Floor nobody walks stays in the drawing, and outside rooms the decorator later says why where the game map or the place shows it (a hill curve, trees, a river; not checked since 2026-12-17, section 19). ~~`drawcheck`'s target is the surveyor's floor: the walkable area plus `extract/floor.geojson`, which `extract build` (or `extract floor`) writes from the bake: unreached floor and water spans that a layer shows, within the agent height of that layer's floor surface, in pieces of 9 yalm² or more.~~ Each piece has a level, the room that holds it and a reason (water; in a room, behind a counter or on furniture; raised, blocked or closed off; past an exit). Coverage, spill, the edge and rooms are measured on that floor; the walkable area stays for levels, exits and doors. A piece past an exit and water are allowed but not required (past a residential exit nothing is drawn: section 17). ~~`drawcheck.md` lists each piece for the decorator with its reason and how much of it is drawn.~~

**Notes and status files**, in the map's folder, one pair per role (`tools/mapgen/notes.py`):
- `<role>.feedback.json`: instructions and things to look at for that role on this map. Each remark says who wrote it, when, why, its `kind` and, when it helps, what it `applies_to` (a sub-area id, a box, a feature id). Amended 2026-12-17 (the owner): remarks are instructions the role follows with judgement, not a rigid system. A note may give exact px ranges, none, or a direction in words; `applies_to` is required only for the kinds the tools act on, and nothing checks that an element of the output is tagged with a remark's id. Amended 2026-12-18 (the owner): a note's words are never converted, so a place an editor gives in px is never multiplied again (on 230 the decorator's copy of "the bend at about (912,1668) px" read (3648,6672)). Only a place marked as map units (`map units`, `m.u.`, `u`, `v`) gets its px added beside it, in the drawing roles' sandboxes and the brief (`layout.px_gloss`); `applies_to.box` stays in map units in the file and is converted. Since section 21 only the editors write feedback; a role hands facts forward as findings in its status file. Kinds the tools act on: `exclude` (~~drawcheck and ~~the brief expect nothing there; drawing it is not an error), `floor` (the reason a piece of floor is not walkable) and `review` (a spot `drawsheet` and `extract sheet` show close up). The brief prints the cartographer's feedback and `agent-in` places `cartographer.feedback.json`.
- `<role>.status.json`: the role's state, decisions, handoff and history, and the git blobs of its runs' inputs, so a rerun can tell whether they changed (`notes.stale`).
- Notes are agent inputs, so the sandbox's leak check (`sandbox.TRACES`) covers them: none of the hand-drawn maps and no description of the one of this zone. An editor's name is no leak (2026-12-22): Spalose gives remarks and runs mapgen from a folder of that name. ~~`python -m tools.mapgen notes <map>`~~ `mg feedback <map>` checks the format and the leak.

`zones/<zone>/<id>/settings.json` keeps only `params` (and the hide hook's `hidden`); its findings and review spots move to these files. `brief.md` is generated and moves to `build/mapgen/<map>/` (the run folder since section 24). A map with an extraction keeps its level height maps (compose's tone source) in `build/mapgen/<map>/heights/`: only the layer maps are in `zones/`.

**Two changes from drawing 1.** A wall on a ledge counts as on the edge: `walls on the edge` takes the smaller of the distance to the floor's edge and the distance to a height step over 0.5 yalm, outside rooms, in any extracted layer height map (over `climb`, rooms included, until 2026-12-17). ~~And `compose --preview` prints `drawcheck`'s geometry errors without counting a round.~~

**Walls and floors only** (2026-12-17, the owner's rule). The cartographer draws walls and floors: the floor, its walls (hidden ones too), room outlines, approaches past exits, and a plain opening at each door, in the wall or the room's outline (a room outline is open at its doors and nowhere else, section 29). A room is empty: its walls and floor. Everything else is the decorator's, in plain lines and shapes with the style guide's line styles, never shading: landmarks, stairs, doors, one-way lines, labels, and decor in rooms, which is never required. An edge line is for cliff edges and pathways that drop suddenly, not for posts, signs, porches, kerbs or counters. A low terrace under about 1 yalm may have a line, never shading. ~~`drawcheck` checks it, each error naming its place:~~
- *walls and floors*: anything in `doors`, `buildings` or `decorations`, and any stencil. On a finished map (the `check` stage) this is a warning, and an old door symbol counts as the door's opening; `compose` still places these groups, so finished maps build as before until they are drawn again. ~~The decorator's door symbols go in `decor.svg`'s `doors` group (`door` stencils only, each within 1 yalm of a door, and since section 29 one in every door's opening); `decorcheck` checks that, and refuses hand-written dashes and opacity, shading washes and pattern fills (*plain lines*).~~ A dashed line is fine when it comes from the style guide's classes (`docs/style`; today `rm-m-trail`).
- *empty rooms*: an open line in `interiors`; a shape inside another there that is no room, passage or block of its own; a line or piece of floor over a room's floor, unless it is the edge of a street or walkway above or below the room.
- *ledges*: a stretch of 2 yalm or more where a level's floor drops by more than `climb` to another level within 1 yalm, with no line in `walls` or `walls-hidden` within 2 yalm: a dashed line counts as drawn. Needing none: an edge where floor of another level or a room joins at the same height (a stair, a ramp, a walkway), an exit or door, a place where the layer that shows the floor has a wall and not the drop, floor no layer shows, a strip under 1.8 yalm wide (the rim of a roof), and a small object: a piece of floor under 9 yalm² (a post, a sign), or under 60 yalm² that stands over a door (a porch roof) or joins no other floor at its height. The heights are the level height maps. Drops inside one level are not checked.

## 19. The decorator (pipeline step 5)

**Removed 2026-12-19** (tooling plan, P2): `decorcheck` and the decorator's `stairs` and `doors` groups are gone; `agent-out --role decorator` copies after `verify`. Amended 2026-12-20: `agent-out` finds the shapes of a `decor.svg` or `drawing.svg` on a `stairs` or `doors` layer (data-layer or group), a stair tread, a door symbol or the stairs stencil, and names each in the run (`not_drawn`). A report, not a refusal (the owner, 2026-12-20, "freedom for the roles, not guards"): it takes the files, `compose` leaves the shapes out (`decor_skipped`), the role's next round message lists them, and so does the reviewer's. Nothing is sent back for them.

Added 2026-12-15 after the owner approved cartographer pass 2 of 245 ("looks right"). The decorator adds the flourish of the game map on top of the approved floorplan: landmarks first, then the decorations that say why floor outside rooms is not walked, then labels and leader lines. Its instructions are the skill `remapster-decorator` (section 21; `agent/DECORATOR.md` before).

**Its own layers.** The decorator never edits `drawing.svg`. It writes `decor.svg` (groups `landmarks`, `decorations`, `stairs` (section 20) and optionally `doors` (section 18); the element rules of 9.2, no floor or wall class, steps only in `stairs`, and no id of the drawing's) and `labels.json` (9.2's labels, plus `room`, the sub-area a label names). `compose` places `landmarks` in `buildings.gen.landmarks`, `decorations` in `decorations.gen.decor` and `stairs` in `steps.gen.stairs`, above the cartographer's groups, and drops `note`, `room` and `by_hand` (section 50) from the ornaments it writes.

**Its sandbox**, `decor-in/` in the map's run folder (`agent-in --role decorator`), holds what the cartographer's holds, with its own skill and `decorator.feedback.json` in place of the cartographer's, and the approved `drawing.svg` (read-only; `agent-in` refuses to build without it). The surveyor's scenery notes reach it through the brief, which lists the floor nobody walks. Until 2026-12-17 it also held `unwalked.json`, the floor nobody walks for the *explained* check; both are gone.

~~**`decorcheck`** (`python -m tools.mapgen decorcheck <map>`), each run a round. Errors:~~
- ~~*structure*: as above;~~
- ~~*floorplan*: the sandbox's `drawing.svg` is the blob the owner approved in `cartographer.status.json`;~~
- ~~*labels*: the labels pass `tools/ornaments/validate.py` (checked without their `note` and `room`, which `compose` keeps out of the ornament file), ids are unique, each has a source `note` starting with its source (`gamemap:`, `brief:`, `notes:`, `zone:`, `exits:`), and no label box crosses a `walls` line (until 2026-12-17 these were drawcheck's); a leader is optional, and one that is drawn ends on a floor region (drawn floor or a closed `interiors` shape, within 0.25 yalm); a label anchored in a room names it in `room`, and a label with `room` is anchored in that room as drawn; **grid lines** (2026-12-17): a label's text box sits between two horizontal lines of the map grid, so no grid line runs through the text. The grid is the one `compose` draws (`draw.grid_lines`) and `ximap --gridlines` shows: a line every 32 map units from 16 (128 px from 64 on the 2048 px map), the squares of `criteria.grid_ref`. A box that only touches a line, or lies beside the grid, passes. The rule is an error wherever decorcheck runs, the final check of a finished map included: every existing map is redrawn under it;~~
- ~~*stairs* (section 20): each flight is a `<g id>` of `rm-m-step` treads; every tread lies on drawn floor; the level height map rises under it, square to the tread within 15°; no flight stands on flat floor;~~
- ~~*leak*: no trace of the art in `decor.svg`, `labels.json` or the notes, and the sandbox's `verify` (its inputs, its process) is clean.~~
~~Overlapping label boxes are a warning. `agent-out --role decorator` runs it uncounted and copies `decor.svg` and `labels.json` to `zones/`; with errors it records the failure for the coordinator (22.7). `check` runs it on `zones/` as the row "decorator" of the criteria table.~~

Dropped 2026-12-17 (the owner: superfluous): the *explained* check, that every piece of floor nobody walks outside rooms is named in the `data-explains` of a decor element within 2 yalm of it, and the check that every `draw` remark is named by an element within its box. `data-explains` has no meaning any more; old decor that carries it still passes. Remarks reach the decorator as instructions (section 18).

~~**Process, both roles.** Each role has 3 rounds of its check (`drawcheck.log`, `decorcheck.log`). `compose --preview` (`--role decorator` for the decorator, which prints decorcheck's errors instead of drawcheck's geometry) runs at most 3 times per round: it logs each run to `preview.log` with the round it leads up to and refuses a fourth. `verify` fails on more than 3 previews before any round, on a `preview/map.png` with no `preview.log`, and on a scratch file that imports the pipeline's code (`tools.mapgen`, `preview_check`), which would run a check without its log. This is remy's default after cartographer pass 2 used the free check as a search (`probe_edges.py`); the owner may change `sandbox.PREVIEWS`.~~

**Status.** `decorator.status.json` records the decorator's runs, as for the other roles.

## 20. Stairs move to the decorator

**Removed 2026-12-19** (tooling plan, P2), and back since 2026-12-23 without the checks: section 39.

Added 2026-12-15, the owner's decision after decorator pass 2 of 245: "shift one responsibility from the cartographer to the decorator: The stair markings. The cartographer can simply look for walls/edges and floors. The decorator can continue looking for details but include stairs in the search by looking at the heightmap for changes in elevation and then at the texturemap for clues about stairs (lines crooked or wavy or straight, dots failing lines, and fall back to ramp)." And: "The stair finder goes. The decorator decides the stair styling (narrow/deep stairs, curves, etc)."

**What goes.** The `stairs` stage (`tools/mapgen/stairs.py`), its tests, its output in `zones/` and `build/`, and every reader of it: the brief's stair regions, drawcheck's `stairs` and `tread count` rows, compose's stair list, and the sandbox's link to it. `texture` still writes the visual depth (section 7), which nothing in mapgen reads now.

**The cartographer** draws floors, walls and edges, rooms and context (doors and thin blocks until section 18's rule of 2026-12-17, water until section 23). A height change with no wall is plain floor. A `stairs` group, an `rm-m-step` line or the `stairs` stencil in `drawing.svg` is a structure error.

~~**The decorator** finds, decides and styles the stairs as section 8 says, in a third group of `decor.svg`, `stairs`, and records each candidate (flight or ramp) as a finding in `decorator.status.json`. `decorcheck` checks the flights (section 19), `check` reports them as L8, and `compose` maps them onto `steps.gen.stairs` and shades each as a slope (10.1, 10.2).~~

**An approved drawing that had stairs** loses its `stairs` group mechanically, with nothing else changed. The cartographer's approval is then stale: its status file records the change under `pending` (who, when, why, the new blob), ~~so `notes` does not flag it and `decorcheck` accepts the drawing until the owner re-checks it~~ (with a warning until 2026-12-18; since section 29 `next` and `stale` show it, not the agent). `feedback <map>` prints each pending change.

## 21. Phase 1 of the pipeline: role skills, real inputs, approvals by PR

Added 2026-12-15. The owner (Akaden): "start implementing phase 1 only. Prepare for stress testing against other cities + exploring single-map outdoor maps and rules for those + exploring single-map dungeon maps and rules for those + exploring multi-map areas and rules for those. To prepare, build mapgen for what currently works (Lower Jeuno, and potentially other city maps). We'll iterate afterward." Phase 2, a queue that runs the roles on many maps, was planned but never built; Akaden dropped the plan on 2026-12-22 (HISTORY.md).

**The agents, the skills and the commands.**
- mapgen's agents are a coordinator (the skill `remapster-coordinator`) and four roles' sessions. Each role is one session for the whole run, started by mg in its sandbox and resumed each round with mg's own message (section 29). `agent-in` builds the sandbox; `agent-out` checks the outputs and copies them to `zones/`. `run` calls both.
- The skills live in `.claude/skills/`. Codex users link `.agents/skills` to it themselves; the repository has no link.
- Before any role, on each machine and checkout, the data steps run (`all <map>`): they fill the map's folders in the work root (section 24), which `agent-in` and the checks read. `agent-in` regenerates the brief itself.

| command | what it does |
|---|---|
| `agent-in <map> --role R [--force]` | make or refresh a role's sandbox in the map's run folder (section 29) |
| `agent-out <map> --role R` | check the sandbox and the outputs (the surveyor's trim by `extract cover`; stairs and door symbols in a drawing or decor are named in the run, a report, section 19), copy them to `zones/`, take the role's answers and handoff, and record the run; a failure copies nothing (22.7) |
| `stale <map>` | each role, stale or not, and why; the outputs that wait for the editor's merge |
| `feedback <map>` | check the feedback and status files: format, leaks; the outputs that wait for the editor's merge |
| `feedback pending <map> --role R --by WHO --what WHY` | record the role's current inputs and outputs by hand (`run` does it) |
| `feedback approve <map> --role R --by WHO (--what ANSWER \| --pr URL)` | the editor's approval by hand, before a merge |
| `picture <map>` | write the picture for the map's PR, `zones/<zone>/<id>/renders/map.webp` |

**Skills.** Each role is a folder `.claude/skills/remapster-<role>/`: `SKILL.md` (frontmatter `name` and `description`) holds the role's whole instructions: what it makes, what it gets, how it works, its rules, what it leaves for the next role and what done means. The decorator has the label format beside it (`labels.md`), the reviewer its viewer (`cells.py`). How to run a map is the `remapster-coordinator` skill. The scripts stay in `tools/mapgen/`; the skills call the CLI. `agent-in` copies the skill folder into the sandbox's `skill/`, pinned by its committed git blob like the style files, so `verify` (L11) still checks the agent's instructions and leaves them out of the leak grep. ~~`view.py` stays in `tools/mapgen/agent/`.~~ Commands in the role skills are written as they are run from the sandbox folder: `./mg`, `./xi`, `./mgpy`. What was particular to 245 in the surveyor's instructions (the five problems, what to keep) moved to 245's `surveyor.feedback.json`.

**The surveyor's sandbox.** `survey-in/` holds the skill, `surveyor.feedback.json`, `frame.json` without the check settings, the game map and the previous `trim.json`. The surveyor writes `out/trim.json`; `extract view`, `meshes` and `cover` read it once it exists (they print which trim they read), and `view` writes into the sandbox's `views/`. Its scratch scripts are free: the process rules are for the roles that draw. In every sandbox the feedback (and the decorator's `drawing.svg`) are copies, not hardlinks, so an editor can edit a feedback file while a sandbox stands; only the images stay hardlinked. `agent-out --role surveyor` runs `extract cover` on `out/trim.json`, refuses unless it passes (since 2026-12-17 the coordinator may accept a failed cover, 22.7), copies it and replays it (`extract build`). A rerun that keeps the approved trim copies `trim.json` to `out/` and runs `agent-out`.

**Changed 2026-12-19** (tooling plan, P5): what a role hands on is `out/handoff.json`, `[{id, for, text, applies_to}]`, kept as `handoff` in its status file, where a new one replaces the last (`for`: roles, `reviewer` or `owner`; without it, everyone later). The brief prints those for later roles under "Handed on by the earlier roles", and one line per finding that was answered or settled. `out/report.md` is checked in as `reports/<role>.md`. A new run's sandbox starts with both, and with the role's scratch files from the map's last archive.

**Handoffs and replies, not notes.** Feedback is the editors': only they write it. A role writes `out/report.md` (its report), `out/handoff.json` (what later roles, the reviewer or the editors must know) and `out/replies.json` (its answer to each open finding: `[{id, reply, text, changed}]`, `reply` one of `fixed`, `partly`, `refused`, `question`). `agent-out` keeps the handoff in the role's status file, stamped with the role and the date, and adds the replies to the history in `findings.json`. Only the reviewer raises findings (section 27). This narrows section 18's "any role may write notes for a later one".

**Real inputs and `stale`.** A run records the git blobs of the role's inputs and of what it made:

| role | `inputs` (files in `zones/<zone>/<id>/`) | `outputs` |
|---|---|---|
| surveyor | `surveyor.feedback.json`, `frame.json`, `walkable.geojson`, `features.geojson` | `trim.json` (its replay, `extract/`, is no longer committed: section 24) |
| cartographer | `cartographer.feedback.json`, the data steps' outputs (`frame.json`, `walkable.geojson`, `edges.geojson`, `features.geojson`) and the surveyor's outputs | `drawing.svg` |
| decorator | `decorator.feedback.json`, `drawing.svg`, the data steps' and the surveyor's outputs | `decor.svg`, `labels.json` |

The lists are `sandbox.Role.reads` and `made`. A role is stale when it has no run on record (a new map), or one of the inputs its last run recorded (or the end of the last review loop, which checked the feedback added since) differs from the file as checked out (HEAD in a clean checkout; an uncommitted edit counts too, so `stale` shows the effect of an edit of the feedback before it is committed), or a new file matches (a new layer); every later role is stale after it. Skill and tool edits never make a role stale. The game map and texture maps are not in git and are not recorded.

**Approval.** Only an editor approves, and approving is merging the map's pull request. Nothing records it: outputs that are the files on `origin/master` are approved, outputs that differ or were deleted are pending, and so is `map.svg` (git blobs, no network: a stale `origin/master` only delays it). `stale` and `feedback` list the pending ones. `feedback approve` is for the editors, to approve outputs no merge has brought there yet: it writes `by`, `at`, `commit`, `inputs`, `outputs` and `what` or `pr` from the files as committed. Older status files hold such approvals; their `inputs` still count for `stale`.

**The leak check skips `by`.** In notes and status files, and in the findings a role leaves, the leak check (`sandbox.TRACES`) reads every key and value except the `by` fields, so whoever wrote an entry can sign it. The brief prints no `by`.

**The picture** (2026-12-22, `picture.py`; the review sheets in `docs/mapgen/sheets/` before). `picture <map>` writes `zones/<zone>/<id>/renders/map.webp`, the only file of that folder: `map.svg` cropped to what is drawn and written on it (all but the paper and the grid) with 8 map units around, the longer side 2048 px, WebP (lossless until 2026-12-24, since then of quality 80, with the paper sheet: section 47). mg makes and commits it at the end of a run, and the map's pull request shows it (section 29). Only our own composed map goes in; texture and game maps (Square Enix renders) and the art stay in the work root, where `drawsheet` still sets them side by side for a local eye check, with a close-up of each `review` note. Since 2026-12-24 a map with the letters of the grid is not cropped (section 44).

**Settings.** The FFXI install folder comes from `--client`, else `$FFXI_DIR`, else `"ffxi_dir"` in `local.settings.json` at the repository root (git ignores it). The same file sets the work root (`workDir`) and its size budget (`workDirCapacity`), section 24. No machine path is committed. `build-recast` fetches the pinned Recast release (checksum checked) into `build/third_party/` and compiles `bake.cpp` with `$CXX`, else with `zig c++` from the pinned PyPI package `ziglang`, through uv. `mg install` also downloads a pinned librsvg and the fonts (docs/mapgen/INSTALL.md).

**Windows, Linux and macOS.** Supported until the owner says otherwise. Text files are read and written as UTF-8 and written with LF line ends; a git blob counts CRLF as LF (a Windows checkout with `core.autocrlf`), so pins and approvals hold; sandbox paths are compared with `/`; Windows gets copies instead of hardlinks (a read-only flag on a hardlink would reach the file in `zones/`), and a sandbox is made writable before it is removed; the texture render asks for EGL on Linux only and the platform's own OpenGL context elsewhere; the tests fall back to copies where symlinks are refused. Tested on Linux only.

**What the rerun of 245 showed** (the proof of this section). With the data steps run first, the surveyor's replay through `agent-in` and `agent-out` left `trim.json` and every extracted map byte-identical. A fresh cartographer subagent, given only the map key, its sandbox and the skill, passed `drawcheck` in 2 of its 3 rounds and added 4 dashed hidden lines under the two decks over the sunken court, which fixes two L7 crossing rows. A fresh decorator built on that drawing marked pending and passed `decorcheck` in 1 round with `decor.svg` and `labels.json` unchanged. The composed map differed from the approved one in a 142 by 193 px patch, the deck edges. The approved files stay in `zones/`; the rerun's are in `build/mapgen/245/rerun-phase1/` for the editors to take or leave. A dry run on Port Jeuno (246) built the surveyor's sandbox and ran its tools; the fixed cut of section 7 as a first trim shows 91.9% of the ground floor, 98.9% of the upper, 92.4% overall and almost none of the shops (roofs), so `agent-out` refuses it: that map needs a surveyor run.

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

A role goes on in the same session and sandbox (section 29).

### 22.4 Tracing is allowed

The owner: "Tracing is fine actually. ... So if tracing helps speed it up, we should." The tracing ban goes: `sandbox.TRACING` and its `verify` check are removed, and the skills no longer forbid contouring or vectorising. `BYPASS` stays: a scratch script may still not import mapgen's code, because that would run a check without its log.

A sanctioned tool, `measure.py`, sits beside ~~`view.py`~~ `ximap.py` in the cartographer's and decorator's sandboxes, pinned like it:
- `measure outline <u0> <v0> <u1> <v1> [--trim T] [--tol 0.5] [--at u v]` splits the box's height map into floors (4-connected pixels within the climb), and prints each floor's heights, area and box, then its outline and holes over `--min-area` (4 yalm²) as straight runs: Douglas-Peucker at `--tol` yalm, each run with its ends in map units, length, bearing and residual (the farthest the data strays from it). Runs on the box's border are marked. Then an SVG path of the outline.
- `measure line <u0> <v0> <u1> <v1>` lists the stretches of floor along a line with their heights, and the steps between them.

They replace the height tables, scanlines and ASCII dumps the agents wrote for themselves (20 to 46 per attempt in the audit). The skill tells the cartographer to start from `measure outline` and choose which runs to keep, join and straighten, the way the game map draws the place, rather than work outlines out in its head. The decorator gets `measure line` for the rise under a stair.

### 22.5 Role agents with a small context

Each role has a Claude Code agent definition, `.claude/agents/remapster-<role>.md`: tools `Bash, Read, Write, Edit`, `model: opus`, `effort: medium` (the owner: stay on Opus at medium effort until results are consistent), and a few lines that point at `skill/SKILL.md` and `START.md` in the sandbox and forbid `agent-out`. mg starts the role's session with it and resumes that session each round, with a message mg writes itself (section 29): nobody adds feedback. Where the coordinator starts the agents, it uses the type `remapster-<role>` and mg's printed message, word for word.

What such an agent loads, measured with Claude Code 2.1.346 (a diagnostic subagent that called no tool):
- Tools: Bash, Read, Write and Edit only. No MCP tools and no Agent tool, so it cannot start helpers.
- No skill listing. The skill text comes from the sandbox's pinned copy, which it reads itself.
- It still loads the user's global CLAUDE.md files and auto-memory index, whatever they hold. Agent frontmatter cannot turn them off; a coordinator that wants none can run where the user has none.
- `effort` is honoured: `medium` gave `reasoning_effort` 10 and `low` gave 5.
- The diagnostic used 7.3k tokens in all, against about 28k of system prompt and tools for the general subagents of the city runs.

**Codex.** Codex 0.177.4 has no per-agent tool list. Its `spawn_agent` takes a task name, a message and optional `model` and `reasoning_effort`, and the child gets the parent's tools. The binary knows `.codex/agents/<name>.toml` roles (`name`, `description`, `developer_instructions`, `model`, `model_reasoning_effort`, `sandbox_mode`), but in this build no tool parameter selects one. The equivalent of a role's session is one `codex exec` session per role for the whole run, started by hand from the repository root with the message mg prints, and resumed with `codex exec resume <session id> "<message>"` each later round:

```
codex exec --cd <repo> -s workspace-write -c model_reasoning_effort="medium" \
  -c developer_instructions="<the body of .claude/agents/remapster-<role>.md>" \
  -o <file for its last message> "<the message `mg run --launcher agent-tool` printed>"
```

`workspace-write` lets it write only inside the checkout, with no network. `codex debug prompt-input` with the same flags shows the instructions in place and the tools that remain: the shell (`exec`), the clock, and the agent tools; there were no MCP servers to drop on this machine, and `--disable apps|browser_use|computer_use` changed nothing here. The coordinator reads the role's last message from the `-o` file, then runs `advance <map> --done ROLE`. Codex reads skills from `.agents/skills` (section 21), but the role reads its pinned copy in the sandbox either way.

### 22.6 Reading less

Both drawing skills and the roles' sessions say to read `brief.md` once, with the Read tool, and to keep what is needed in `out/report.md`. In the runs the agents read the 25k-character brief twice, once through the persisted-output file of a `cat`. The short check reports (22.2) and `measure` (22.4) replace the other large tool outputs the audit found.

### 22.7 Failures

Two stages can fail: the surveyor (its trim fails `extract cover` at `agent-out`) and `compose` (a file it cannot read). An output `agent-out` cannot take, from any role, is handled the same way. A sandbox that fails L11 is always refused: a leak is never accepted.

- The failure is recorded in the role's status file, `compose`'s in `reviewer.status.json`. Nothing is copied to `zones/`.
- `run` sends it back by itself (section 29). A stage has at most 3 extra rounds per review loop (`review.RERUNS`), then the run stops for the coordinator, who has the final say (the owner, 2026-12-17). `--by` names the coordinator, and the PR says what they did.
- `reruns <map> --cap N --by WHO` sends the role back for more runs. N is the new total, not an addition.
- `accept <map> surveyor --by WHO --why W` accepts the failed trim as it is, with a written reason, before the cap is reached too. It is recorded with the errors and listed by `check`, `stale` and the PR. A failed `compose` made no map, so there is nothing to accept.

### 22.8 The rooms' floors are given

Added 2026-12-19, approved by the owner (Akaden). It amends 9.1 ("no walkable vectors"), 26 and 27. The cartographer's, the decorator's and the reviewer's sandboxes hold `rooms.geojson`: the features of `walkable.geojson` whose kind is `interior`, each room's floor as baked with its `sub_area`, `level` and height range `h`, in px. `agent-in` makes it (`sandbox.rooms_doc`); it is listed in the manifest like the other data.

Why: the only other trace of a room in a sandbox is its `sub_area` box in `features.geojson`, and that box is the trigger at the door, covering 0 to 9% of the room on 245 and 230. `svgq room`, `svgq leaders` and `svgq labels --full` need the floor to tell whether a leader ends in its room, which outline is which room's, which rooms are stacked, and where a label may be anchored. Without the file they report the floor as unknown.

What stays out, as before: every other feature of `walkable.geojson` (the street floor, `walkable`; `unreached`; `hidden_edge`; water), all of `edges.geojson` and `floor.geojson`, and `walkable.geojson` itself. The surveyor's sandbox does not get `rooms.geojson`. (The street floor came in on 2026-12-21: 22.9.)

### 22.9 The walkable floor is given

Added 2026-12-21, asked for by the owner (Akaden) after the runs of 231, 234, 236, 243 and 244. It amends 9.1, 22.8, 26, 27 and L11. Every sandbox, the surveyor's too, holds `walkable.geojson`: the features of the map's `walkable.geojson` whose kind is `walkable` or `interior` (each level's walkable floor and the rooms' floors), in px for the roles in px and in map units for the surveyor, and `walkable.floor-L<k>.png`, a 2048 px picture of each level: its floor in its colour, its rooms blue, the other levels grey, with the cell grid (`sandbox.walkable_doc`, `walkable_pictures`), and since 2026-12-29 the rock faces and walls it runs across in red (52). `ximap --maps walkable` lays it over the texture map. They are inputs, to tell walkways from decoration and scenery: no check reads the sandbox's copy, and `svgq reach` still reads `rooms.geojson` first in a sandbox. Both come from the bake alone, never from the old maps or the art. What stays out: `unreached`, `hidden_edge` and water features, `edges.geojson` and `floor.geojson`.

## 23. Water, shading from the main floor, vehicles

Added 2026-12-16, the owner's decisions after the city runs of 230, 235 and 246.

**Water moves to the decorator**, as the stairs did (section 20).
- `extract build` (and `extract water <map>`) writes `extract/water.webp` with its sidecar, lossless 8-bit like a height map: the water seen from above, with the floor and walkways laid over it. The source is the collision mesh's water (terrain `water_terrain`, 9): its triangles, rasterised at their height, show where no layer draws anything higher than the water plus 1 yalm. Pixels where no layer draws anything at all (the open view past the town) join the water they touch, so a harbour's sea runs on to the map's edge. The file is removed when no water shows; the sidecar lists the layers. It is one of the surveyor's outputs and one of the decorator's inputs.
- Checked on 235, whose own visual water mesh (`water2`) covers 97% of the collision water that shows (726,239 of 751,000 pixels), and on 246, which has no water mesh: the collision water at -17 lies under the four docks, and the open view joins it. Replaying 235 and 246 left their height maps and `floor.geojson` byte-identical.
- The cartographer draws no water. Water in `drawing.svg` is a structure error (an empty `water` group, which older drawings have, is dropped), and the brief says the decorator draws it. 245's approved drawing lost its two gutters mechanically and is recorded as pending; its decorator is stale (its new input).
- The decorator draws `water` first in `decor.svg`: where the game map shows water, inside `water.webp`, never over the drawn floor, and not out to the map's edge where it is only endless water. ~~`decorcheck` errors on more than 1 yalm² of a water shape outside `water.webp` grown by 1 yalm, or over the drawn floor (floors and rooms) shrunk by 1 yalm, and on water drawn where no `water.webp` exists.~~ The `water` group may be left out.
- `compose` puts the `water` layer under `terrain` (the floor), and fades it out along every open edge, over `fills.water.fade_px` (64 px at 2048). An edge is closed when it touches the floor or, since 2026-12-21, ends within 8 px (or a yalm) of a drawn line: a wall, a room, a building, or a line of the decorator's such as a shore or an islet (239, 111). Ripples and trails are no shore. The end of a narrow river is open too (`river_ends`, 2026-12-31): where both banks have run along the water for 20 px and stop with it, at most 32 px apart, and nothing is drawn past that. All of such an end lay within 8 px of its banks, so the water stopped in a straight cut (43/1, 140/1, 291/1). It fades out over 2.5 times its width there, 24 px at least and `fade_px` at most (`RIVER_FADE`): over all 64 px the banks of a stream 13 px wide went on for 25 px with nothing between them (143/2). A river or pool shorter than twice the fade keeps half of its length (93/11).

**Shading from the main floor.** Section 10.1's tone ran from dark at the lowest floor to white at the highest, so 230's street, near the bottom of its range, came out dark. Now the main floor keeps the plain floor colour, higher floors get lighter and lower floors darker:
- The main floor is the area-weighted median height of the drawn lowest-level floor: the street a reader stands on. 230: -0.83 yalm (range -2.17 to 8.82); 245: -0.02 (range -6 to 6.03).
- A height is a signed step from the main floor, `trunc((h - main) / side * (bands - 1))`, where `side` is the distance from the main floor to the scale's end on that side. Heights past an end take the end's step.
- **Three points and a minimum scale** (`tone.py`; the owner, 2026-12-21: low maps ran through the whole range of tones over 8 yalm). The scale runs from a lowest point over the main floor to a highest.
  - From the map's heights, both ends lie as far from the main floor as the farther of the 5th and 95th percentile, so a step means the same height above and below, and at least half the minimum scale.
  - The minimum, lowest to highest, is `shading.height.min_range`, 120 yalm: the 5th to 95th percentile of Beaucedine Glacier's height maps (-20.3 to 99.7; all of it -21.3 to 104.7). A map with less changes colour less: a city comes out in one or two tones, Xarcabard (37 yalm) in 10 instead of 22, and Beaucedine as before.
  - An agent may set any of the points, in yalms: `./mg tone 246 --main -8 --highest 22`; without a value it shows the map's heights, the points in use and the minimum; `--clear` takes them out. The cartographer does, as it draws the floors and sees the preview. They are `data-tone-lowest`, `data-tone-main` and `data-tone-highest` on the root of `drawing.svg`, so agent-out, later rounds, compose and `mg fresh` treat them as the rest of the drawing.
  - The sides may differ, but each is at least `min_side` (a quarter) of the minimum, 30 yalm. Ends set too close are pushed apart: an end nobody set gives way first, else both, in the proportion asked for. `mg tone` and `mg compose` say what was used instead (`tone_points`, `tone_set` and `tone_notes` in `compose.json`). Nothing is refused, and no check asks for the points.
- Steps below are multiplied toward `shading.height.low` as before, but no further than keeps the floor fill `shading.height.over_water` (8) luminance levels lighter than the lightest water wash over the paper (2026-12-20: Bastok Markets' road below the main floor came out darker than its river). In a town that stops the tone at 46% of the way to `low`, in a field at 37%. Steps up to half that are unchanged; the deeper ones are spread evenly from there to it, so each stays darker than the one above.
- Steps above get `shading.height.light` (white) at up to `light_opacity` in a normal-blend group in `terrain`, because the multiplied `shading` layer can only darken. In towns and dungeons the first step has half of it (`light_first`) and the others lie evenly between that and all of it: natural floor one step up had the paper's colour (#edd095 against #edd08e), and a high cave looked like an empty shape (Spalose, 2026-12-28). Where a way climbs past the main floor with neither a drawn wall nor a cliff, that first light comes up over `first_soft_px` (32) in ten shapes (`compose.soft_edge`), as the larger step had a hard edge across the way (205/17, 208/6; 2026-12-29). At walls and cliffs, and between all other steps, edges stay clear. In the open the light rises evenly from nothing, as it has no steps.
- The level height maps `heightmap.L<k>` are committed in `zones/` for every map again (section 18 had moved them to `build/` for extracted maps). `compose` reads them only, so a clean checkout and one with `build/` give byte-identical maps (checked on 245).

**Vehicles are not floor.** The walkable deck of an airship or a boat is reached in the bake, but the map does not draw it. The surveyor marks each deck with a `scenery` op that has a `box` (and `h`) instead of `ids`. Floor there leaves the coverage target and the floor nobody walks ~~and `drawcheck`'s floor (it counts as excluded)~~. On 246, four boxes over the airship decks (-10 to -7.6) take 378 reached spans out of the target; `extract cover` still passes.

## 24. The work root

Added 2026-12-16, the owner's decisions. mapgen writes nothing short or mid-term inside the repository any more: it all goes to one folder per machine, the work root.

**Where.** `workDir` in `local.settings.json` at the repository root (git ignores the file) names it; `~` is expanded and a relative path is taken from the repository. Without the key it is `build/` in the repository, so a machine with no setting keeps working as before. `python -m tools.mapgen workdir` prints it, and every `mapgen` command writes its `README.md` when missing. No machine path is committed.

```
<work root>/
  README.md                what this is (written by mapgen)
  runs/<zone>/<id>/        one run per map: survey-in/, agent-in/, decor-in/ (the sandboxes and their out/, scratch/, views/,
                           preview/), brief.md, check/, compose/, extract/ (the surveyor's views, coverage overlays, cover.json), calib/,
                           log.txt, the roles' reports, and review/ (drawsheet's sheets, the extraction sheet and the
                           run's reports before the map's PR picks them)
  runs/regress.md          `regress`'s table
  cache/<zone>/<id>/       rebuilt from the DATs, shared by runs and worktrees: texturemap.*, gamemap.*, extract/ (the trim.json replay:
                           heightmap.<trim>, texturemap.<trim>, floor.geojson, water.webp), collision.npz, geometry/, nav/, heights/,
                           render/, texture/, ref/, ornaments.json, scene.pkl
  archive/                 archived runs, <date>-<zone>-<id>.tar.xz, and archive.log
```

Recast (`build/third_party/`) is a build tool, not pipeline output, and stays in the repository's `build/`. A cache is shared by every worktree on the machine, so a branch with a different `trim.json` must rerun `extract build <map>` before its checks.

**Out of git.** The run reports (`docs/mapgen/reports/`) and the replay of `trim.json` (`zones/<zone>/<id>/extract/`) leave git. ~~The review sheets (`docs/mapgen/sheets/`, written by `sheets <map>` for the map's PR) stay.~~ Since 2026-12-22 each map has one picture instead (section 21). ~~`drawcheck`, `decorcheck`,~~ the brief, `agent-in` and `extract sheet` read the replay from the cache. Approvals (section 21) recorded the replay's blobs as the surveyor's outputs and the later roles' inputs. The records have `trim.json` alone now, which stands for its replay since tool edits never make a role stale; `stale` and `notes` ignore the extract entries of older ones.

**Kept cuts.** `extract view`, `compare` and `meshes` keep a layer's cut raster in `cache/<zone>/<id>/geometry/cuts/` (the newest 4), named by all it is made from: the layer's target, exclude and cut ops, the floor marked as none (scenery boxes, `notfloor` ops, `exclude` remarks), the frame, the bakes, `scene.pkl` and mapgen's modules (the files by size and date). A damaged file is made again; deleting the folder only costs time.

**Archive.** When a map's PR has merged, its run is archived: one `tar.xz` (Python's `tarfile`, on every platform) in `archive/`, read back whole before `runs/<zone>/<id>/` is deleted. `archive <map>` does one by hand, `archive --sweep` every run that has ended and whose map PR has merged; no other command archives. A run at work is never archived, nor one whose agent got its sandbox and has not finished (an attempt `agent-out` refused has finished), unless `--force` says that agent is dead (`fresh` too). Only one archiving runs at a time (`archive/.lock`). The folder is set aside as `.<id>.archiving` meanwhile; after a stop the next archiving, or the next command on the map, puts it back or ends its deletion. A run is merged when every role's outputs in its sandboxes (`out/`) are the files on `origin/master` in the map's `zones/` folder (git blobs, no network; a stale `origin/master` only delays it). A run that never reached the decorator, or whose outputs were edited by hand after `agent-out`, waits for `archive <map>`.

**Prune.** After the sweep, when the work root is at or above 90% full, the oldest archives are deleted until it is at or below 50%: every `.tar.xz` in `archive/`, whatever follows its date, ordered by its leading date and then its name, with undated ones first. Full means the work root's own size against `workDirCapacity` (GB) in `local.settings.json` when that is set, else the disk that holds it. `runs/` and `cache/` are never pruned; if no archive is left and it is still above 90%, `mapgen` warns. Each archive and deletion is logged and appended to `archive/archive.log`.

## 25. One canvas of 2048 px, pieces grouped by area

Added 2026-12-17, the owner's request: "name the walls and floors and try to keep them organized in groups like their logical areas", "set up the svg file for us with a regular scale set to 2048x2048 so that the agents can build it in pixel-space", "try to keep points on whole numbers where it makes sense", "use simple shapes", and lines that follow the floor's texture.

**The boundary.** The agents work in px of the 2048 px map and see no other unit for a position. The Python code and the data stay in map units (512, 4 px each), and `layout.py` is the one place that converts: every reader (~~`drawcheck`, `decorcheck`,~~ `compose`, `check`) gets a drawing, decor or labels file through it, in map units. `map.svg` keeps its 512 viewBox, so the runtime, the ornaments and the hand work in old maps are not touched.

**The area layout** of `drawing.svg` and `decor.svg`:
- `<svg width="2048" height="2048" viewBox="0 0 2048 2048">`, the styles in `<defs><style id="rm-tokens">` (written by `agent-in`, ignored by the readers), then one `<g id="victory-square" data-name="Victory Square">` per area.
- `drawing.svg`: an area holds its pieces themselves, `floor-<n>`, `wall-<n>` and `ledge-<n>`, each number once, with an optional `data-name`. `data-layer` gives the layer (`floor-L<k>`, `context`, `interiors`, `walls`, `walls-hidden`); without it a floor is on `floor-L0`, a wall or ledge on `walls`. The reader sorts the pieces into 9.2's layers, so a floor of one area never covers a wall of another.
- `decor.svg`: the same areas, plus any for what lies outside them. Each element directly in an area names its layer (`water`, `landmarks`, `decorations`, `stairs`, `doors`).
- Strokes use the px classes `rm-s-*`; the reader swaps them for `rm-m-*`, so a line has the same width on the finished map as in the drawing. Widths and dashes as attributes are errors.
- `labels.json` says `"units": "px"`.
- A file with the 512 viewBox is read as 9.2 describes it. Nothing converts a finished map in `zones/`.
- `map.svg` keeps each piece's id and `data-name`, and adds its area as `data-area`.

**The prepared files.** `agent-in` writes the file an agent starts from: the canvas, the styles and empty area groups (a group `room-<sub-area>` per room for the cartographer, the drawing's areas for the decorator). It draws nothing: the owner decided against a scripted pre-fill. A map drawn before starts from its own drawing. One in the 512 layout is converted in the sandbox's copy, every shape the same, its pieces numbered, with their old ids as `data-name`, in one group `unsorted` ~~(`drawcheck` warns until it is sorted out)~~. ~~The decorator's converted copy counts as the approved drawing (`decorcheck.original_blob`).~~

**The sandbox in px.** `frame.json` gives `px_per_yalm`. `features.geojson`, `exits.json`, the game map's shift, the role's feedback, the brief, `view.py`, `measure.py` and the check reports are in px, areas in yalm². `layout.px_text` converts the coordinates that the roles' findings and `trim.json` give in their words, which are in map units, and leaves a place marked px as it is. The editors' feedback keep their words (section 18, amended 2026-12-18): `layout.px_gloss` only adds the px of a place they mark as map units. `style/tokens.css` holds the px classes only, `style/stencils.json` replaces `tokens.json`, and the decorator's `skill/labels.md` replaces `format.md`. A drawing role's findings are stored with `"units": "px"`, and the brief reads both. `feedback add --box` and the surveyor, who draws no SVG, stay in map units.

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
| `walls` | the texture map with the traced wall lines (section 30) |
| `original` | the finished map of the original, for the reviewer of an alternate (section 46) |
| `water` | the water seen from above, with the floorplan's lines |
| `gamemap` | the game map, moved by its measured shift (512 to 2048 px at zoom 1) |
| `gamemap-overlay`, `texture-overlay`, `height-overlay` | the floorplan's walls, hidden walls (dashed), rooms and ledges as red lines over each |
| `gamemap-decor`, `texture-decor` | the same, with the decor's outlines in blue |
| `roles` | the composed map tinted by each shape's maker: outside a sandbox, and in the reviewer's from the `roles.svg` agent-in places (section 27) |

No type reads the old hand-drawn maps (`addons/remapster/img/maps/`, `ref/art.png`), and none reads `edges.geojson` or `floor.geojson` in a sandbox. The type `walkable` (2026-12-21) draws the sandbox's `walkable.geojson` (22.9) over the texture map: green level 0, orange level 1, purple level 2, the rooms blue.

**Which file.** In a sandbox the agent's `out/` file comes first, then the file `agent-in` placed. Outside, `--from run` (the default) takes the run's newest work: the roles' `out/` files, then the files `agent-in` placed, the previews' `map.svg`, then `zones/`; `--from zones` takes only the committed files. A prepared file with nothing drawn in it is passed over. Every picture says where it came from: a line in its bottom-left corner and on stderr, with the file and its commit, or its time in the run or the cache, or in a sandbox "placed by agent-in" or "the agent's own".

**Out of date.** Outside a sandbox `ximap` warns, and marks the picture's source line OUT OF DATE, without rebuilding anything: a role that `stale` reports (for files in `zones/` and the replay), a `map.svg` composed from another drawing or older than its decor, labels or height maps, or older than the compose code (`run mapgen compose`), a game map whose shift an older `refs` measured or that is older than `frame.json` (`run mapgen refs and brief`), and a replay older than `trim.json` (`run mapgen extract build`). A cached file's time is the later of its mtime and its stage's last line in the run's `log.txt`, since a rebuild that changes nothing leaves the file alone.

Amended 2026-12-18: **content, not times.** Committing a file changed its time, so committing `map.svg` after `check`, or `trim.json` after its replay, read as out of date. Now `compose` (of `zones/`), `check`, `refs` and `extract build` record, when they run, the git blobs of their inputs in the map's `zones/` folder and of what they made, in `made/<stage>.json` in the map's cache folder (`tools/mapgen/made.py`): compose the drawing, decor, labels and level height maps, and `map.svg`; check `map.svg`, and its report; refs `frame.json`, and `gamemap.json`; extract build `trim.json` (and, since 2026-12-20, what the owner's `exclude` remarks mark, section 16). A stage drops its record when it starts, so one that fails leaves none. `ximap`, `review.composed` and `review.checked` (so `mapgen next`) compare those blobs with the files as they are: a commit changes no blob, so a commit alone never makes anything out of date; a changed input does. Only with no record (a stage run before records were kept, or another checkout), or a record of other files than those there now, do they fall back to the times above. The compose code's commit time still counts: new code is a real change.

**Output.** One PNG per type, all of one box and size, so a pixel is the same place in each; `--gridlines` draws the cells (heavy) and the 4 x 4 sub-cells (thin) with their names, `--ruler` a ruler in px round each picture. With several types a sheet sets them side by side, each panel ruled and titled with what its colours mean, a hatched NOT AVAILABLE panel for a missing one, at most 4096 px a side. stdout has one line per picture, its path, size and type.

**Filters** (Akaden, 2026-12-21: agents should be able to look at things with a different filter, and we watch how they use it and build presets from that). `xi crop`, `mg view` (section 31) and the surveyor's `mg extract view` (section 16) take optional values, applied in this order:

| option | from, to | neutral | does |
|---|---|---|---|
| `--local-contrast` | 0, 4 | 0 | evens out the tones of each map cell on its own (a histogram whose steps are at most 1 + N times as steep), blended between cells |
| `--gamma` | 0.25, 4 | 1 | over 1 lifts the dark parts, as in picture editors |
| `--brightness`, `--contrast` | 0.25, 4 | 1 | times the light; away from middle grey |
| `--saturation` | 0, 4 | 1 | the strength of the colours |

`--filter` names a preset, and single values given with it win. `dark`: local contrast 1, gamma 2, brightness 0.9, saturation 1.3; the first and third keep snow (112) apart from the paper, which gamma alone washed out. `detail`: local contrast 1.5. Presets are `PRESETS` in `ximap.py`, one entry each. A value outside its limits is refused (exit 2). Values that change nothing are no filter: same picture, name and sidecar as without.

A filter works on the texture map and the game map as they are read, before lines, ids, gridlines and rulers, which keep their colours; the empty paper of a texture map stays as it is. It leaves the height map alone (its colours are yalms, read off the key), the blue of `steps`, the flat `water`, and the vector maps with the composed map and `roles` (their colours are the drawing's own, to be judged as they are); a note says which types took none. Local contrast reads whole cells of the map, so a place looks the same in any box; in a 3D view it goes by 128 px parts of the picture. A filtered picture says so in its name (`-filter-dark-gamma1.5`), its bottom line ("not the real colours"), its sidecar (`filter`: preset and values) and its sheet panel's title.

**The use log.** Each command that drew a filtered picture adds a line to `<run>/filters.jsonl`: time, map, role and round (none for an editor), tool, types, box and zoom (or the camera), preset and values. That line is the one thing `ximap` writes outside its sandbox, and `run.json` beside it, for the round, the one thing it reads there. It lies beside the sandboxes, so no refresh or `--force` touches it; archiving a run also adds its lines to `<work root>/archive/filters.jsonl`, which outlives pruned archives. `mg filters [<map> ...] [--json]` lists the uses over all runs, archived ones too, with a count per role and preset. The skills offer the filters; nothing requires, checks or blocks them.

**Missing data and exit codes.** A type whose data is not there is left out, with one line naming the type, the missing file and the step that makes it. 0: every type drawn. 2: wrong arguments, nothing drawn. 3: some types not available, the others drawn. 4: none available. A crash (1, with its traceback) is a bug.

**Not moved onto it.** The surveyor's `extract view` renders the 3D scene with a candidate trim, not files, so it stays. ~~`drawcheck`'s crops show the reference floor, which no `ximap` type may show in a sandbox, so they stay.~~

## 27. The reviewer, the findings and the review loop

After the decorator the map is composed and the reviewer looks at it, cell by cell. Its findings go back to the roles until none of medium severity or worse is open (`review.py`, `findings.py`).

**The reviewer** is the fourth role: skill `remapster-reviewer`, agent `.claude/agents/remapster-reviewer.md`. It changes no map file. Its sandbox, `review-in/`, is in px of the 2048 px map and holds `map.svg` without hand work, `roles.svg` (the same, tinted by maker), `drawing.svg`, `decor.svg`, `labels.json`, `walls.svg`, the four feedback files, `findings.json`, the brief, each layer's texture and height map, the water, the game map, `features.geojson`, `rooms.geojson`, `exits.json`, `frame.json`, the style, the tools, its skill, the three roles' skills in `guides/`, and `round.json`: the loop and review number, the remarks to check first, what the roles hand it (`handoffs`), the loop's earlier reviews and the blobs of the files reviewed. Never the old hand-drawn maps, `edges.geojson`, `floor.geojson` or `trim.json` (its `walkable.geojson` holds the walkways and rooms only: 22.9). `agent-in` lists the drawn cells (`skill/cells.py --index`, `views/cells/index.json`) and the cells changed since the last review. Until 2026-12-21 it also cut one folder of pictures per drawn cell, which no reviewer opened (243: 38 s and 13 s on the critical path, at the run's lowest free memory); now the reviewer cuts a cell's folder when it wants one (`cells.py --cells H-8`), and a folder cut from an earlier map goes at the next refresh, a file of the reviewer's own there to `previous/` (~~`sandbox.EACH_CELL` brings mg's cut back~~; that switch and mg's cut per cell were removed 2026-12-22). Pictures are kept in the map's cache, `<cache>/cells/`, by the hash of their inputs, so a fresh start keeps them (2026-12-20; they were in the run folder, and 230's first cut after `fresh` took 117 s and the 11.2 GB memory peak). A cached picture's key holds its own layer's files only, so a change to one layer redraws no other; every layer's height sidecar counts for each height picture, since they share one colour scale. The map the last review saw is drawn only when the reviewer asks (`cells.py before CELL`; changed 2026-12-20). Then it cuts larger pictures, 2 by 2 cells each at zoom 5, few enough to show every cell this review needs. The reviewer reads each block's map; its sheet (heights, texture, the game's map) is there for a question the map raises, and mg counts only the map (2026-12-21: 243's reviewer read both every time, as the skill asked). One picture that fails leaves the others (2026-12-21: on 112 one texture took all 11 along): `cells.py blocks` puts each new picture in place of the old one once it is made, names what failed on its last line and in `views/blocks/index.json`, and `cells.py pictures` says so beside the cell. Run by hand for a cell, it cuts only what shows that cell and leaves the rest of this review's pictures; those of an earlier map go.

**What is gone since the last map** (Akaden, 2026-12-22; `gone.py`). When `origin/master` has a generated map of this map, `zones/<zone>/<id>/map.svg` and `labels.json` as git has them there (`git show`, the map's hand work taken out; never the hand-drawn maps), each refresh of the reviewer's sandbox compares it with the new composed map and places `gone.md` and two pictures: the places where the old map had lines, shapes, fills or names and the new one has nothing near, with their px and cell, the largest first (20 at most; `gone.webp` is the old map with each place numbered, `gone-close.webp` the first 12 close up, the old map with what is gone in red beside the new one). It is information only: it blocks nothing, asks no answer per place, and the old map may be wrong. With no map on `origin/master` there is none; after `mg fresh` there is, as that is when things get lost.
- Only what is gone: nothing that was added, and no line that moved 10 px or less (`NEAR`); a piece shorter than 24 px (`LONG`) is left out.
- Lines (strokes, and compose's ink walls) go against every new line, but a line in the lighter ink of details and decorations against a wall only within 3 px (`SAME`): a bridge's outer line 8 px beside its wall is gone when only the wall is left, and one redrawn as a wall in its place is not.
- Fills go against the new fills, water against water and the rest against the rest, each as much of it as no later fill of the other family hides. The paper counts as land, so a pier drawn as a hole in the water is still land, but it is never listed. A stencil goes against the same stencil. A name is gone when its words are nowhere in the new `labels.json`.
- Where both maps can be drawn (`rsvg-convert`), a piece is kept only where the pictures differ there (`SEEN`): water under compose's fade looks the same on both.
- Pieces within 16 px of each other are one place; its size is the sum of theirs.
- Tuned on the redraws of 2026-12-22, each against the map before it: Port Windurst's upper bridge (#150 at 975da3ca) is place 1 of 1; Port Jeuno's outer line of Harbor Bridge (#158) places 4 to 7 of 12, behind rings of the tower that moved by more than 10 px; the end of Lower Jeuno's wall at Market Bridge (#160) does not show: its lost end is about 6 px long and nowhere more than 8 px from a line of the new map, under both `NEAR` and `LONG`. Five other redraws list 1 to 14 places (Bastok Mines 6, Southern San d'Oria 1, Bastok Markets 14, Upper Jeuno 9, Ru'Lude Gardens 10).

**Its output** is one round, `out/review-delta.json`:

```json
{"format": "remapster-review-delta/1", "summary": "1 medium", "remarks": {"cartographer:westgate": "followed"},
 "new": [{"role": "decorator", "cell": "G-5/d3", "box": [1100, 610, 1180, 650], "severity": "medium",
          "category": "readability", "title": "East Gate label crosses the gangway", "text": "..."}],
 "changes": [{"id": "F003", "status": "fixed", "why": "the gap is closed"}]}
```

`role` is `surveyor`, `cartographer`, `decorator`, `data` or `compose`; `severity` `critical`, `high`, `medium` or `low`; `category` `missing`, `wrong`, `correctness`, `readability` or `design`. `remarks` answers every remark `round.json` asks about. An entry that cannot be taken is skipped and named in the reviewer's next message. A round that may have lost a medium or worse finding that way is sent again as the same review.

**The cells it looks at** (2026-12-20, `looked.py`). The first review of a run needs every drawn cell, but on an alternate the spots of section 46. Every later one needs the cells where the composed map changed since the last review (its drawing, decoration, labels and height shading, compared as pictures: `sandbox.changed_cells`), their neighbours, and the places of the open findings and of the editors' new remarks. Its message says which cells are there for which reason, and that it may open any other. An open finding's place is its own cell and the drawn cells in its box, not the empty paper under a large box (2026-12-21: 244's F003 made 81 needed cells of 34). When the session ends, mg reads its transcript and counts the cells whose pictures of the map were opened with Read. Listing a cell does not count. A picture counts at zoom 4 or closer, for every cell it shows whole when those are 6 at most, a wider one for its middle cell only.
- A picture read before the session's last compaction does not count, unless in one of the last few messages the compaction keeps as they were (`preservedMessages` in its line): the compaction took it out of the reviewer's context (2026-12-20: in review 2 of 230 and 235 twelve blocks dropped out of context and were still counted). The transcript of one session is read from the review's first part on, so a compaction in a later part takes out the cells of the earlier ones too; cells counted in another session's transcript stay counted. The reviewer reads one picture per turn and writes its cells' words at once.
- The reviewer's auto-compact window is 800K tokens (`claude --autocompact 800000`, `run.AUTOCOMPACT`), and since 2026-12-21 the cartographer's too (231's compacted at 367K in round 2 and slipped after it). claude's default on a model with a 1M context is 400K, where it compacts near 367K tokens (https://code.claude.com/docs/en/model-config#set-the-auto-compact-window); the surveyor and the decorator keep it. The cost: each turn past 367K reads the whole context from cache ($0.20 a million tokens on Opus 5.5), about $0.07 a turn more than after a compaction; a round of 30 such turns costs about $2 more, less what the summary itself costs. An agent started by hand keeps the default of whoever starts it.
- Changed 2026-12-23 (Akaden). The places of new handoffs no longer count: the message names them, to look at if the reviewer wants to (one handoff's box had added 27 cells of 46 on 121). The 8th review of a loop and the first of a second loop in the same run no longer need every cell.
- Every drawn cell counts again, and the message says why (`sandbox.why_all`), when the map of the last review is missing, the frame changed, or the trim changed (new height or texture maps: floor may show that the drawing lacks, so the composed map alone does not tell). The last map is not missing when the new one is the same file: then nothing changed.
- Where every drawn cell counts, the needed cells also take in each cell within 2 of a drawn one where the game's map draws shapes (strokes of its ink 64 px across both ways, off its grid lines, so not its text) and our finished map has no ink (`game_only` in `views/cells/index.json`; 235's trusses, removed by the trim and looked at by nobody). The reviewer's message names them.
- A needed cell missing: mg sends the same session back once, with the missing cells named.
- After that, 90% of the needed cells is enough. Below it, or without a transcript, the run stops for the coordinator: `review --again` or `accept <map> reviewer`. The transcript of an agent started by hand is found by the id given with `run note <map> --role reviewer --agent-id ID`.
- A review that is sent back is still the same review: one number, one of the 8, one entry in the findings' history. Its cells add up over its parts, its findings are merged once, after the count, and its time and cost are the sum, shown per part.
- The reviewer writes a few words on each cell (`coverage` in its delta, kept in `findings.json`, not sent to the roles).

**The walk** (Akaden, 2026-12-29). Going cell by cell finds bad lines, but not a picture that misleads: a cliff that looks like an opening, a tunnel drawn as an open way, a way that ends in nothing. So after the cells the reviewer goes over the finished picture once more, as somebody who knows only the map: from exit or passage to the others and to every named place, until each was a start or an end (on a map with neither, from its largest floor). It looks at the heights and the walkable floor only where the picture leaves a doubt. What it finds are findings like all others. It notes one line per route in its report, and a later review walks only the routes near what changed. mg does not count or ask for the walk, and nothing is sent back for want of it.

Its wording was tried on copies of finished maps whose faults an earlier check had listed, each walked by a fresh session that did the walk alone (2026-12-29). The first wording found 10 of the 20 listed faults of 106, 118, 51 and 123: all five broken cliffs of 118, both shut tunnel mouths of 123, no fault of 106. The second found 13 of 27 on 106, 51, 123 and two maps that had no part in the rewording, 104 (5 of 8) and 126 (2 of 4). It does not find what the picture gives no hint of, such as a step with no line at all (106, J-7): that is for `measure.py drops`. One finding in each round was wrong; a good city, 239, had one with the first wording and none with the second. A walk opened 11 to 25 pictures and cost $0.70 to $1.00 a map, reading the skill and the style guide included. After the second round the wording was mended in places (passages, trims, the rules it names) and not tried again.

**`findings.json`**, in the map's folder, holds every finding ever raised on the map with its history. The module's docstring has the format.
- Ids are `F001`, `F002`, ... per map, never reused. A problem that comes back reopens its id.
- `status` is `open`, `fixed`, `withdrawn` or `accepted`. Only the reviewer or an editor sets it, and what an editor settled stays.
- A role answers the findings open for it in `out/replies.json`, `[{id, reply, text, changed}]`, with `reply` one of `fixed`, `partly`, `refused`, `question`. `agent-out` adds the answers to the history; they close nothing.
- In what the agents get, a finding of before the last `mg fresh` that nobody has spoken on since, and no editor ruled on, is marked `earlier_run`: history, no order for the new drawing. Those of a role that were fixed come in its round message as one short "keep" line each, a lesson to keep (2026-12-20: 230's F004 and 235's F007 came back).
- An open finding in a role's round message that was opened again carries the reviewer's words that reopened it as `reopened`: they are newer than its text.
- Findings for `data` and `compose` are the owner's. They start no rerun and hold no loop open.
- A new finding on the place of one fixed or accepted in this run is reported to the reviewer as a likely duplicate: if it is the same point, it reopens that one with every point of the new one, and withdraws the new one with why "duplicate of F0xx" (2026-12-20; it said "withdraw", and 235's F038 was withdrawn with a point of its own). A finding of an earlier run is no twin: the drawing is new (230's review 2 was asked to withdraw F028 for F006).
- Each round message names the remarks an editor removed since the role's last run (or the last review): they no longer hold. The reviewer's message says whether `compose` ran since its last review (235's review 2 claimed it had not).
- The brief's "Done" lists the findings settled as fixed or accepted, not the withdrawn ones, which ask nothing to keep (230's had 9 of 12). Its "Floor no path reaches" warnings are one line, and its "Not floor" table one row per text with every piece's box (235: 56 rows of one roof).

**The loop.**
1. A map never reviewed starts loop 1 with its first review.
2. With a `critical`, `high` or `medium` finding open for a role, every open finding goes out, low ones too, word for word in the round messages. The earliest role with one runs, then every later role, `compose`, and the reviewer again.
3. With only low findings open, or none, the loop ends. The low ones go in the PR for the editors. A remark written while the reviewer worked gets another review first.
4. A loop has at most 8 reviews. After the fixes for the 8th it ends, those fixes unreviewed.

**Reviewing again.** On a finished map an editor adds feedback (`feedback add`) or speaks on a finding (`findings reply`). A run that is going is not changed: feedback goes in before it, or wait for the next one, unless the owner says otherwise. When notes changed, the next `run` opens a new loop by itself; `review <map> --by WHO` opens one in any case. The reviewer checks the new remarks first. Changed 2026-12-20: when the new remarks name a role, the loop starts with the earliest role named, every later role reruns and compose, then the first review; feedback for the reviewer alone starts with the review.

**The loop's record** is `reviewer.status.json` in the map's folder, written only by `review.py`: per loop who opened it and why, the reviews with what was open after each and the steps redone, and how it ended.

| command | what it does |
|---|---|
| `next <map>` | the next step, why, and its command; on a finished map also the open findings of medium severity and worse |
| `review <map> --by WHO [--why W]` | open a new loop on a finished map |
| `review <map> --again --by WHO` | send a reviewer that looked at too little back once more, in the same review |
| `findings list <map> [--role R] [--open] [--status S] [--cell C]` | the findings |
| `findings reply <map> F012 --by WHO --text T [--status S] [--severity V]` | an editor's word on one, which settles it; to have a low one fixed, `--severity medium` |
| `findings render <map>` | `review.md` and the PR's section, in the run's `review/`; both count this run's findings apart from those of the runs before the last `mg fresh` |
| `feedback add <map> --role R --by WHO --id ID --kind K --text T --why W [--box ...] [--finding F012]` | an editor's remark for a role (`--role reviewer`: only to check) |

## 28. Agent tools

Every sandbox has the tools its role needs, pinned. They also run in the repository (`./mgpy tools/mapgen/agent/<tool>.py`, with `-f FILE`). All places are in px of the 2048 px map. `-h` has the full syntax.

**`svgq`** reads the SVGs by element and edits files in an `out/` folder only.
- Look: `list`, `show`, `at`, `floor`, `path`, `diff` (by id; `--cells` by grid cell; `--traced` against the traced walls: first by place, how much of the drawing lies on a traced line whatever its id and which traced lines nothing is drawn along, then by id).
- Check: `lint` (loose ends, stubs, slivers), `reach` (floor cut off from the exits, and exits whose zone line a wall runs along, leaving under half of it free; in a sandbox walls that cut a floor are looked for in `rooms.geojson`, the rooms' floors only, though it holds `walkable.geojson` too, 22.9), `doors` (also those open in the drawing the round started from and shut now), `inside`, `decor-vs-drawing`, `decor-check` (fills on a drawn wall, lines that stick out of their room), `finish` (lint, reach, doors and one `measure drops` over the whole map and every layer, side by side, their verdicts first; offered in the skills, never required).
- Verdict first (2026-12-21: a role read `tail -3` of doors and missed a shut door; 234, 231): `reach`, `doors`, `labels`, `leaders` and `decor-check` print `<command>: OK: ...` or `<command>: NOT OK, N ...: ` with every problem named on their first line, and `rm`'s warning comes first. They only report.
- `reach` lists its islands by area, each with its cell, and flags one that lies on the brief's "floor behind a door" or that lines changed since the round started bound (only when most of the drawing's lines were there when it started, so not on the first round's start). It is level-aware: a line set aside does not split the floor. A line counts as an upper floor's edge, set aside, when 70% of it lies within the gap of an upper (floor-L1 and up) piece's outline and floor-L0 or context lies on both sides of it (2 gaps out) along half of it: a bar over the street, not a ledge between the street and a terrace beside it. A room's outline is set aside when floor drawn outside rooms covers half of its hull and the room's top is 2 yalm or more under the median top height there: a room under the street, drawn over (243's sunken rooms 431 to 436 split the main street into a 9926 yalm² island). It prints each with its reason, `not a split: LINE, WHY`.
- Labels: `labels` (walls, room outlines and the grid lines that run along the text fail a label; kinked leaders), `labelspot`, `leaders`, `room`, `label set|add|rm`. Since 2026-12-21 `labels` measures the text letter by letter, with the widths of the two fonts, plus 2 px each side, and a label fails also under 3 px from a wall, outline or decoration line or on one (a building by its edge: a label inside one stays clear), within 4 px of the frame (64 to 1984 px; `features.label_in_frame` keeps a 1 map unit margin too), or with over 5% of it on water (a water name or the sea excepted, and a label that stands where its `note` says the game map prints it). It also names what is worth a look and fails nothing: a label with no leader far from what it names (40 px for a building or door, 80 for an exit, 100 for a place or area) and an exit arrow that starts beside its road or well past its end. `leaders` counts neither the lines of the leader's own building nor the edges of water. `labelspot` starts from the place the game map prints the label when its `note` says `gamemap: printed at (X, Y)`, and ranks that spot as it is first when nothing there is worse than a leader (244 F003: the spot's pull moved a label the game map prints in place). `labelspot` sizes the box and keeps clear as `labels` does (3 px), so a spot it offers passes `labels`. Since 2026-12-29 `leaders` also names a dot within 7 px of a line where the same open ground has at least 3.5 px more room within 28 px, with that place; one within 4 px of a wall; one up to 12 px outside the drawn building its label names; one at a door beside its room; and a leader that touches or hooks into its own label. The dots of exits and lifts are left out: they sit where that is. Of 317 leaders on 82 finished maps 21 have such a warning, and by eye all but two or three are right.
- Edit: `add` (it refuses in a drawing what compose would refuse in a piece: an id that is not `floor-`, `wall-` or `ledge-` with a number or a traced id, a `data-layer` that is no floor or drawing layer, a group in an area, a `data-layer` below the piece; 244, 236, 234 lost a compose each), `set`, `rm` (it warns when it removes more than 5 ids no open finding names), `nextid`, and for lines `cut`, `move`, `straighten`, `join`, `snap`, `split-hidden` (`svgedit.py`; not for the surveyor); `traced` copies lines from `walls.svg`. `traced list` and `traced copy` give each line's height against the floor round it (the lower of the median heights 3 px to each side, read from the layer's height map) and name, on their first line, those more than 1.5 yalm under it: a room or passage below, a wall under a deck (2026-12-21).

**`measure`** reads the height maps: `outline` and `room` trace floors, `line`, `profile`, `at` and `grid` give heights, `contour` traces where the ground passes a height (a shore, a terrace), `drops` finds ledges, those beside walked floor first and the tallest first, each with the unused traced line on it (the whole map in a few seconds), `water` traces the water, `fit` fits an arc or circle. Where it makes a shape, `--into out/FILE --area A` writes it.

**`ximap`** shows any part of the map (section 26).

The surveyor has `extract` and `trim` (section 16): `extract rooms` and `cover` say what its trim shows (`cover` keeps each run's text in its history folder, `<n>/cover.txt`, and says where, so the surveyor reads that rather than run cover again to filter it; 2026-12-20), `trim` edits `trim.json` and checks it.

## 29. A run: sessions, sandboxes, commits

`mapgen run <map>` takes a map from its data to a pull request's text. Each role is one session for the whole run, started by mg and resumed each round. How to drive it: the skill [`remapster-coordinator`](../../.claude/skills/remapster-coordinator/SKILL.md).

**One step** (`run`, `run.py` and `advance.py`): `agent-out` for the session that has finished, a commit, what comes next that needs no agent (setup on a new run, `compose`), then `agent-in` and the launch of the next role, detached. It returns then; when all slots are taken it waits for one first (below). `wait` repeats it until the run ends or stops. Both can be stopped and started at any time; everything they know is in the run folder and the map's files. One map has one `run` at a time.

| launcher | how |
|---|---|
| `claude-p` (default where `claude` is) | `claude -p`, in the role's sandbox, with the role's agent definition, model and effort; the reviewer, the zone reviewer and the cartographer with an 800K auto-compact window (section 27) |
| `agent-tool` | the coordinator starts the agent itself with the message printed, then `advance <map> --done ROLE` (Codex) |
| `fake` | canned outputs, for tests (`--fake DIR`) |

**The round message** says only what changed and what is open: inputs, findings word for word, feedback, what `agent-out` refused. START.md in the sandbox says the same. Standing instructions are in the skill and the agent definition. Where the style guide or the role's own guide changed since its last round, a line names the files and the rules in them (2026-12-23): a resumed session still has the old text in mind.

**Sandboxes last the whole run.** `agent-in` makes a role's on its first run and refreshes it after: changed inputs are replaced, the old copies go to `previous/`, and `out/`, `scratch/`, `views/` and the role's report stay. A refused `agent-in` changes nothing. `--force` starts over. A new run's sandbox starts with the role's `reports/<role>.md` and handoff and its history (section 34), and with an empty `scratch/`: until 2026-12-22 it got the files of the map's last archive there, old mistakes with them. Now they are in `mapgen-artifacts/`, to read or not (section 34).

**Each sandbox is a git repository** (the owner, 2026-12-20: the agents can make mistakes and go back; `sandgit.py`). `agent-in` makes it on a role's first run and commits everything it placed ("agent-in: round 1 of the cartographer, as mg placed it"). A refresh commits the new inputs ("inputs for round N"). `--force` first commits what the sandbox held, sets `.git` aside beside the sandbox (`.<folder>.git`, put back by the next agent-in if it was stopped there) and commits the fresh start. When that first commit fails (a git that was killed leaves an `index.lock`), nothing is deleted: the old sandbox is set aside whole beside the new one, as `<folder>.not-committed-<n>`, mg says so in the log and in run.json's `warnings`, and the new sandbox gets a new repository. Just before mg starts the role, after its last writes (START.md, MANIFEST.txt, the reviewer's cell index), it commits the sandbox as the role gets it, so an undo of the whole folder brings back files L11 accepts. `agent-out` first commits what the role left ("agent-out: what the cartographer left after round N"), whether it then takes the outputs or refuses them. The agent may commit, and use git to look back or to undo its own work in `out/` and `scratch/`. The repository's identity is mg's (`mg <mg@remapster.invalid>`, in its own config, with `core.autocrlf` off, so an agent's commit never carries an editor's name and a checkout leaves placed files as they were). mg's own git calls read no person's config and override hooks and the file monitor, whatever the repository's config says. It has no remote, and nothing pushes it. L11 checks the names under `.git/` and every path its history ever held (`rev-list --objects --all --reflog`) for art and the checks' floor, since a deleted file stays in the history. A `.git` that is a link or a file fails L11 and gets no commit from mg. agent-out copies only the named outputs, and `archive` packs the repository with the run. Placed files are locked again at each refresh. The pictures a command makes and can make again stay out of git (the owner, 2026-12-20 and 2026-12-21), through the repository's own exclude file, which agent-in writes again at each refresh: the pictures mg places (height, texture, game-map and walkable-floor images), their old copies in `previous/`, the cell pictures it cuts (`views/cells/`, `views/blocks/`), everything in `preview/`, the pictures and their sidecars in `views/` (crops from `xi crop`, `mg view` and the wall previews, sheets: `.webp`, `.png`, `.jpg`, `.npy`, `.svg`, `.json`), the pictures in `scratch/` (`.webp`, `.png`, `.jpg`, `.npy`) and Python's bytecode. A file that is left out stays in the folder, and a `git reset` leaves it alone. Everything the role writes by hand is committed: its outputs, handoff, report, replies, scripts and its own SVG and JSON files in `scratch/`. Git is a help, not a gate: when git is missing or fails, mg logs it and goes on.

**Progress notes** (Akaden, 2026-12-21; `progress.py`). An agent seldom commits mid-run, so a timer does. `launch` starts one process per session that mg started itself (not `agent-tool`); it ends with the session. Every 60 s it looks at the role's sandbox and, when files changed since its last look, commits them all with a note. The role never sees it, and its undo keeps working: the timer fills an index file of its own outside the sandbox and moves only its own ref, `refs/mapgen/progress/<role>-r<k>`, so the role's HEAD, branch, index and files stay as they are, and `git checkout -- out/drawing.svg` gives the role its own last commit. The exclude file holds for it too, and L11's history check leaves these refs out (a file the role made and removed between two of its own commits never failed it). One call of a small model on a digest of the diff, the totals first, and on the role's own newest sentence writes two notes: the commit's message in the past tense ("Drew the west pier walls"), and the ui's as if it were happening now ("Drawing the west pier walls"). The call has no tools, no settings, hooks or skills, an empty working folder, 30 s and at most 12,000 characters of diff, which it is told to treat as data. When it fails, the notes are counted from the diff ("Changed 12 walls and 3 floors in drawing.svg"). `scratch/` is committed and never described. When only side files changed, or nothing did, the role's own newest sentence is the status, with no call. The last picture is taken when the session ends. A tick that cannot be done (the repository locked, an output half written) is left out. Nothing in the run waits for the timer or reads what it writes. `<run>/progress.jsonl` has a line per note and per model call with its cost and time, which `timings` gives apart from the roles'; `sessions/progress.log` says what was left out. In the sandbox, `git log -p refs/mapgen/progress/cartographer-r1` shows the commits. Settings: `progressEvery`, `progressModel` (`mg config`).

**An editor's edit wins.** A map file an editor changed replaces the role's copy at the next refresh. One changed while the role works stops `agent-out`, which copies nothing and names both files; the role then runs again on the person's version.

**What a role leaves** in `out/`: its outputs (`trim.json`; `drawing.svg`; `decor.svg` and `labels.json`), `replies.json` (section 27), `handoff.json`, `[{id, for, text, applies_to}]` for later roles, `reviewer` or `editor` (the whole list; unchanged, the last one stands, and `[]` clears it), and `report.md`, kept as `reports/<role>.md`. Roles never write feedback files.

**When something fails**, the same session gets the error word for word: a trim that fails its cover, an output that is missing or cannot be read. A failed `compose` goes to the role whose file it could not read, then through every later role. After 3 extra rounds of a role or step in a loop the run stops and the coordinator decides (22.7).

**Commits.** One after each `agent-out`, each `compose` and each review, with the map's folder in `zones/` and its ornament file, by `editorName` and `editorEmail` of `local.settings.json` (else git's user), ending with `commitTrailer` if set. Merging the PR approves the roles' outputs (section 21).

**The end.** `picture` runs, the picture is committed, the debrief is held (section 34), and `<run>/pr/body.md` has the PR's text (`prtext.py`, 2026-12-22): how the run ended, the map's picture when `map.svg` changed against the base (where the branch left `origin/master`), the open findings, what the coordinator let through or decided, the roles' remarks for the editors, the issues, the role history, the time per phase, the total from start to end, the waiting in it, and the cost. The findings are counted for this run only, those raised since the last `mg fresh` and older ones the reviewer or an editor ruled on again since. The figures of single steps are in `mapgen timings`.

**Who else draws it** (Bev, for Akaden and Spalose at once, 2026-12-22; `others.py`). The coordinator opens a draft pull request when a run starts and marks it ready at the end (the skill says how); `run`, before it starts a map or a zone, prints the open pull requests of other branches with the same map or zone, by the key in their title or their branch name. A line each, and the run goes on: it stops nothing and asks nothing. Pull requests from forks are left out (2027-01-01): a stranger's title goes to no agent. Without gh, a sign-in or the network it prints one line. Not for `wait`, its steps, or the fake launcher.

**Failures and history** are this run's entries in the files of the debrief (section 34), found by the run's start. Failures: the issues, the worst first, a line each, at most 8 for a map and 15 for a zone, where one list has all maps; a critical one always has its line, and the text counts the others by severity. History: the sentence of each role's session, at its map, the zone reviewer's at the zone review. An entry made from a role's report, not from its session, says so and why, and has the notes' first line; under Failures the text says how many sessions could not be asked. A debrief that failed has its line, and `mapgen debrief` writes the text again. With nothing in them they leave no heading, and a file that cannot be read is a line, no stop.

**The debrief in the table** has the copies it asked, their time and their cost. For a zone it is one step for all maps: its time counts once, and a map's own line has its cost but not its time, as it comes when the zone is done.

**Waiting and standing still.** Of the time from the first start to the last end, two parts are named apart. Waiting: nothing worked, and something was waited for, a lock, a slot or a usage limit (the steps `lock wait`, `agent wait` and `limit wait` of `run.json`). Standing still: nothing worked and nothing was waited for, for a minute or more; the run had ended or stopped until somebody went on with it.

**The picture's link** is `../blob/<commit>/<path>?raw=true`, the form GitHub documents for a picture of the repository in issues and pull requests, at the commit that made the picture. The branch has to be pushed first; a commit of a pull request stays when its branch is deleted, so the text holds after the merge.

**Length.** GitHub takes 65,536 characters; a text has at most 60,000. What is too much goes in this order, from the last map on, and the text says how many: times of single maps, history, the roles' remarks, low findings, failures, decisions, open findings. The pictures always stay.

**Files of a run** (`<run>/`): `run.json` (mg's record), `run.lock`, `progress.jsonl`, `filters.jsonl` (section 26), `sessions/<role>-r<k>.msg`, `.json` and `.err`, `agents.json` and `role-settings.json`, the sandboxes, `timings.tsv`, `pr/`.

**Small records** (2026-12-21). `mg wait` looks at a working session every second (`run.POLL`; it was 5 s, and 243 and 245 lost 22 to 24 s a run noticing a finished one late). A review's line in `run.json`'s `rounds` holds the time of the compose it reviewed (`compose_s`; it went to the review before, 234). A compose that fails, a role's preview too, has its line in the map's `log.txt` (`compose ... failed="..."`; 236's left none).

**The heavy lock.** What loads a zone's geometry (a zone's cut, setup, the surveyor's agent-out with its cover and replay) runs under one lock per machine, `heavyLock` in `local.settings.json` (default `/tmp/remapster-heavy.lock`, on Windows in `%LOCALAPPDATA%\Remapster\`). Do not wrap `run` or `wait` in it. A wait for it of a second or more is in the run log (`lock-wait`) and in `run.json`'s steps (`lock wait`, with the role it was for and who held the lock). While mg holds it, the lock file names the holder: pid, map, role and since when. The light steps (compose, the reviewer's cells, the pictures of a zone's maps) do not wait for it ("Light steps" below). A role's time in the timings starts at its launch, not at its `agent-in`: the reviewer's cells come between.

**Settings of a PC** (Akaden, 2026-12-21; `config.py`). `mapgen.settings.json` at the repository root has the defaults. The same key in `local.settings.json` changes one for the PC: this checkout's file, else the main checkout's when this one is a git worktree. A value that is none stops `run`, `wait` and `advance` before they do anything, naming the file, the key and what it must be; `doctor` says so too. `mg config` shows the values, their files and the slots. A benchmark can later write its limits as those keys in the main checkout's `local.settings.json`.

**Places for agents** (Akaden, 2026-12-21; `places.py`). At most `maxAgents` role sessions work at once on the machine, over every `mg run` of every workspace. Just before it starts a session, `run` takes a slot; with none free it waits its turn, first come first served, and nothing fails or is sent back. The place belongs to the session's process, not to mg, as a file lock: it is free again as soon as the session ends, or the session or the waiting `run` crashes or is killed. A run gives its place back between two roles, so `compose` and the reviewer's cells need none.

- What counts: each role session that mg started with `claude -p`, one place each, new or resumed; a resumed one takes a new place. A subagent would work inside its role's session and share its place (the roles have no tool to start one). Not counted: an agent started by hand (`agent-tool`), since mg cannot see it end, the progress notes' model calls, and the coordinator.
- A waiting run prints it, has `agent-queue` in the run log, a progress note, and its wait on the watch page. The wait is `agent-wait` in the log and `agent wait` in `run.json`'s steps; the role's time does not hold it.
- A place whose session crashed is kept for that run's retry for 30 s, longer than `wait` takes to start it, then it is free for all.
- A new `maxAgents` holds from the next look, a second later. When workspaces have different limits, each counts all sessions and keeps to its own.

**A crashed agent is retried** (Akaden, 2026-12-21; `run.Session._failed`). A crash is a session whose process died or was killed (out of memory, a reboot), or that ended with an error. The step that finds it starts the session again, up to `agentRetries` times (3), ahead of every run that waits; crashed ones keep the order they crashed in. It is the same session and sandbox, or a new session on the same sandbox when the transcript is gone, and its message says that it was cut off and to look at what is already there. The count is in `run.json` (`retry`), so it holds when `mg` is started again, and is cleared when the session completes. After the last retry the run stops, names the role and the last error, and leaves its place; `mg run` goes on and counts from the start.

- Not retried: a run stopped with `mg stop <map>` (a kill by hand counts as a crash), an attempt `agent-out` or the cell count sends back, and what only an editor can put right: a login, a model's name, an empty credit balance, no `claude` command. Those stop the run at once. A session `mg stop` ended does not keep `mg fresh` or `mg archive` from the run; one still alive, or an agent started by hand, does.
- An agent goes on when `mg run` or `mg wait` dies. The next `run` or `wait` takes it up, and counts a crash that happened in between. Nothing starts `mg` itself again: after a reboot, or when `wait` was killed, an editor or the coordinator has to.
- Shown in the run log (`agent-crash`, `agent-retry`), the progress notes, the watch page and `mg config` ("retry 2 of 3"). Each failed try has its time in `failed_launches` and its own row in the timings (`cartographer (cut off)`), with its cost. A killed session gets no figure from claude: `cost.py` counts the tokens in its transcript at list prices, marked `cost_estimated`, and the pull request says so; a model it has no price for has its tokens only (`usage`). Its time ends when `wait` saw it gone, or at its last line in the transcript when nothing watched it. What it printed and its message stay beside those of the retry, as `sessions/<role>-r<k>.try<n>.json`, `.err` and `.msg`.

**A usage limit is waited for** (Akaden, 2026-12-21; `limits.py`). A session that ends on a usage limit of the claude account goes on by itself after the reset, in the same session and sandbox, and uses up no retry. While it waits it holds no place, and the wait is not the role's time.

- The time comes from claude: the session's transcript has it to the second, its message to the minute. `mg` starts 1 minute after it, and never sooner than 3 minutes after a session met a limit. When claude gives no time, it tries again after 5, 10, 20, 40 and then every 60 minutes, with one agent; the others go once that one has worked for 2 minutes.
- The limit holds for every run on the PC that uses the same account, and is kept beside the slots (`<agentPlaces>/limits`). After the reset they start in their normal order and up to `maxAgents`, those that were cut off first. The limit of one model holds only for agents on that model. Several limits (5-hour, weekly, one model) are kept apart; the latest reset counts. A session that completes ends the limits known before it.
- Accounts are told apart by a hash of claude's account id. After a login with another account a waiting run goes on by itself.
- `mg run <map>` on a run that waits tries at once; `mg wait` started again goes on waiting. `mg stop` ends the wait.
- Shown as "usage limit (weekly), goes on Thu 24 Dec at 06:56, in 2 d 7 h" in what `run` and `wait` print, the progress notes, the watch page and `mg config`; the run log has `agent-limit`, `agent-queue` and `agent-wait`, `run.json`'s steps `limit wait`. The progress notes' own model calls pause too, and their notes are counted from the diff.
- A refusal that is not the account's limit ("not your usage limit") is a crash, and is retried as one.

**Light steps** (2026-12-22). `compose`, the reviewer's cells and the pictures of a zone with several maps take a lock of their own, `<heavyLock>.light`, with `maxLightJobs` holders (2; the second is `<heavyLock>.light.2`). They waited for the heavy lock before: Port San d'Oria's (232) cells waited 294 s for 3.6 s of work. A wait for it is logged as one for the heavy lock is. The most they take, on the largest maps: `compose` 1.9 GB and 15 s (111, no kept shading), the review sheets of that time 0.5 GB and 15 s (50; the picture that came after them needs less), the cells 4.9 GB and 26 s on 111 and 1.7 GB and 30 s on 231 (`CELL_WORKERS` 2; 9.9 GB and 22 s, 5.0 GB and 21 s with 6). So only one of the light steps at work may be the cells (`<heavyLock>.cells`), and both together stay under 7 GB beside one heavy step. The benchmark of 2026-12-23 measured less: 2.8 GB at the most for a light step (`compose` on 104), 1.9 to 2.3 GB for the cells on 111, and 7.0 GB for a heavy step (the trim's extract on 125, with #204).

**Heavy jobs.** `maxHeavyJobs` is how many holders the heavy lock has: 1, or more with `<heavyLock>.2` and so on beside it. A job that waits reads the number again at each look, five times a second, so a change holds at once for all that start or wait; each reads the settings of its own checkout. It covers mg's own steps. What agents run in their sandboxes (`extract build`, previews) takes no lock, so only `maxAgents` limits it. There is no setting for the memory of a heavy job: `compose` and the trim's cover and replay run inside mg's own process, so a cap would stop mg itself.

Added 2026-12-20: `check` no longer runs at the end of a run: no role read its report, and it cannot see a role's drawing mistakes. `mg check <map>` makes it when someone asks.

| command | what it does |
|---|---|
| `run <map>` | one step; on a stopped run, go on |
| `wait <map>` | steps until the run ends or stops; run it in the background |
| `advance <map> --done ROLE` | the step for agents started by hand |
| `accept <map> surveyor --by WHO --why W` | let a trim through that fails its cover |
| `accept <map> reviewer --by WHO --why W` | take a review that looked at too few cells, or left no transcript |
| `reruns <map> --cap N --by WHO` | more extra rounds: N in all per role or step and loop |
| `decide <map> --what W --why Y --by WHO` | log a decision for the editors; it goes in the PR and reaches no role |
| `timings <map>` | the run's times and costs |
| `stop <map>` | stop the run on purpose; its agent is not retried. `next` says so until `run` goes on |
| `config` | the settings in use, the file each comes from, and who has the places now |
| `doctor [--smoke]` | what this machine lacks for a run |
| `fresh <map> --by WHO` | start the map over: archive the run, remove what its runs made and commit that. The editors' feedback, hand work in `map.svg` and `findings.json` stay, its open findings withdrawn. The history stays too, but roles get only what comes after. The places of the labels stay as `labels.before.json` (section 34). `--force`: its agent is dead |
| `debrief <map>` or `<zone>` | debrief a run that stopped and will not go on, and close it (section 34) |
| `archive <map>`, `archive --sweep` | section 24 |

**Wrappers.** `mg` (mapgen), `mgpy` (Python with the packages the tools need) and `xi` (ximap), at the repository root and in each sandbox, with `.cmd` twins for Windows. They run from any folder. On Windows the agents call the same three as elsewhere, through Git Bash; the `.cmd` files are for PowerShell and cmd, which break an argument with `<`, `>`, `"`, `&` or `|`. `tools/mapgen/gitbash.sh` hands each argument on as it was typed: only a path of Git Bash (`/c/work`, `/tmp/x`, also behind `--into=`) becomes the Windows path.

**Doors.** A room outline is open at each of its doors and nowhere else. The cartographer draws the openings; there are no door symbols. One exception (R-03; Akaden, 2026-12-31): a gate that stands shut across an open way is two thin `rm-f-ink` bars in the decor, on `decorations`, where a remark asks for it, with `rm-f-gate_locked` between them when it needs a key, a lockpick, an item or several players on a switch. It is a drawing instruction: no tool looks for such gates.

## 30. Wall lines from the textured geometry

Added 2026-12-19. The owner compared wall lines traced from the navmesh and from the textured geometry on all eight cities (230, 231, 234, 235, 239, 244, 245, 246), and those traced from the height maps on the four that had them (230, 235, 245, 246), and chose the textured geometry: "way better than the others and a great starting point for the cartographer". The tracer becomes part of the surveyor's replay, and the cartographer starts from its lines.

**Where.** `extract build` traces each trim of `trim.json` after its texture and height maps and writes `<work root>/cache/<zone>/<id>/extract/walls.svg` (not committed: it is derived from the DATs). `extract walls <map>` traces them again alone. The file is on the 2048 px frame: one group `walls-<trim>` per trim, each line a `<path id="wall-t<h>" class="rm-s-wall_built" data-layer="walls" data-trace="<trim>" data-h="...">` with its median height in yalm (and `data-kind="cliff"` on a cliff, `"shore"` where the ground meets water). A wall that several trims show is there once, and `data-also="<trim> ..."` names the other trims that have it (below). The id is made from the line's content (plan D.1, 2026-12-19): `<h>` is 5 hex digits of a hash of the trim, the line's two ends (a closed line: its bounds) and its length to the pixel, with `x2`, `x3` after it when hashes collide (ordered by the lines' points). The same trim traces to the same ids, and a retrace keeps the ids of the lines it does not change. The root carries `data-trace-sha` (the first 12 hex of the sha256 of the file after its first line), and `agent-in` records it in MANIFEST.txt (`# walls:`). The drawing keeps a traced line's id when it copies, moves, straightens or cuts it (`.1`, `.2`) or makes it a ledge (`ledge-t<h>`): `layout.PIECE`; `svgq traced list` and `svgq traced copy` work from them. The trims are traced in parallel, one forked process each; the file is byte for byte the serial trace's (245: 87 s to 52 s; 246: 77 s to 45 s). Added 2026-12-20: a trim traced from the very same triangles, cut, walkable floor, settings, frame and code comes from `cache/<zone>/<id>/geometry/traces/` (the newest 12), so the surveyor's last full preview and agent-out's replay trace it once. The city-wall-tracer's part, the slow one, is kept there on its own too (`.city`: it does not depend on the ray-tracer's settings or the walkable floor), and previews near a box in `traces/box/`. What that part finds from the triangles alone, before the trim's cut (`city_wall_tracer.Built`, 10 to 40 MB), is made once for all trims with the same triangles and kept too (`.built`, the newest 3), so a trace after only a cut moved is shorter. All of these may be deleted: that costs time only. So `--try` repeats neither the defaults' trace nor that part; the replay also takes the cover that agent-out's check measured on the same trim. `cover.json` in the run's `extract/` records each trim's counts per step, time and hard checks under `walls`. `agent-in` gives `walls.svg` to the cartographer and the reviewer. `ximap`'s type `walls` draws a trim's lines in magenta over its texture map, in the repository and in the cartographer's sandbox: the surveyor's review looks at it.

**How** (`tools/mapgen/geolines/`). The source is the visual meshes of the scene, trimmed per trim exactly as the texture map is (drops, keeps, the cut rebuilt from the trim and raised over a mesh a `keep` spares, where 10% or more of the mesh lies under the cut: a kept roof that floats over it raises nothing). Alpha-tested and blended submeshes and the trim's scenery are left out. For a built wall, a line is where a floor-ish triangle (slope up to 35°) meets a wall-ish one (60° or more), plus open floor edges with nothing beyond them (but not where a 40 yalm terrain block just stops: on a block line, nothing past it at any height, no face down from it). Each piece must stand 1.5 yalm over the floor it meets or drop 1.5 yalm off it, have floor 1.5 yalm in on one side, lie under the trim's cut and no more than 8 yalm (`city_deepest_line_yalm`) under the top surface (or bound floor that does: a cliff that leans over its foot), not at the foot of a leaning bank on the bed of a lake or the sea (an upright quay wall stays), and fall inside the frame. The pieces are chained into lines, columns along walls are flattened and those in corners cornered, and lines too small for walls are dropped. Then, in rounds (at most 6) until the hard checks pass: of two lines side by side (closer than 5 px, within 30° of parallel) the piece of the one that does not face floor goes (but one of them always stays); of two lines that cross on one level (heights within 2 yalm) the smaller piece goes; ends closer than 2 px on one level become one shared point; a corner within 10° of a right angle is squared by moving its point alone, at most 1 px; and last, the lines are tidied (Akaden, 2026-12-19): end hooks and clipped corners under 1.5 px go (a clipped corner becomes the corner its two sides meet at), jogs, nicks and near-straight runs within 0.75 px of straight become straight (Douglas-Peucker), tiny jogs go (Akaden, 2026-12-19: a staircase of two or more segments under 2.5 px becomes the segment between its ends when it stays within 1.5 px of it, and a step under 2.5 px between two runs parallel within 15° goes by putting the shorter run on the longer one's line, when no point moves more than 2.5 px; on 246 this took the 1 to 2 px steps from 127 to 8 and the stepped corners from 68 to 6), a free end within 1 px of another line on its level is put on it, and every point is rounded to a whole pixel, shared points staying shared and segments within 1 px and 5° of upright or level staying upright or level; repeated points and lines that collapse go. Nothing else moves a line. The tidy moves a line at most 3.6 px by construction (2.6 px before the tiny jogs), and on 245 and 246 every drawn point is within 1.6 px of the lines the rounds start from. The cutoffs and their reasons are the constants at the top of `detect.py`, `clean.py`, `combine.py`, `smooth.py`, the two tracers and `walls.py`.

**Two tracers** (2026-12-21, asked and named by the owner, who saw on 239 that "the natural-ish wall-ish lines aren't being generated by the tracer ... or it's a bunch of disconnected lines"). Every trim is traced by both, and `combine.py` puts their lines together before the clean-up:

- **city-wall-tracer** (`city_wall_tracer.py`), for built walls: the one described above. Its lines are exact: each is where a floor triangle and a wall triangle of the game's geometry meet.
- **ray-tracer** (`ray_tracer.py`), for natural walls and cliffs (rock, banks, shores), where those meetings come and go along one bank and leave short pieces. Its lines are ray hits: every 0.25 yalm along the edge of the walkable floor (the bake's floor that the trim targets), a level ray at waist height (1 yalm) looks up to 2 yalm outward, and the triangle it meets is a point of a wall; probes going down find where the ground falls 1 yalm or more within 1 yalm, a point of a cliff's top edge. The walkable floor only says where to look from; a line is always on the geometry, never on the walkable outline. Where floor over a bank and floor under it touch in the raster (a bank narrower than a px, on the maps of more than a yalm a px), the step between them is an edge too. Hits along one edge make one line, smoothed along its curve with its corners kept. A stretch whose faces are upright, or lean at one slope all along, is a built wall and left to the city-wall-tracer.

Putting them together: a ray line that a city line already traces goes; elsewhere it stays and the short city pieces beside it go; beside a long built city line the ray line gives way (all of it when 30% of it runs there, but for stretches of 10 yalm or more that no city line has), and in a town (a trim with 5 times as much built as natural line) every long city line counts as built. On a natural trim, small groups of city strokes that bound no floor (a rock, a crate: no floor near, or floor on both sides) go, but never the walls of a house. Free ends within 12 yalm that lead into each other join when one of them is natural, never across the walkable floor. A line the ray-tracer found as a cliff has `data-kind="cliff"` in `walls.svg` (the ground falls away past it; every other line is a wall). `extract walls --diff OLD NEW` prints each file's line quality as well (`geolines/measure.py`: strokes, short lines, free ends, specks, crossings, duplicate strokes).

**Shores** (2026-12-21, `shore.py`, `watersurface.py`). A map's shore is where bank and water meet, not the bank's top and not its foot on the bed. The height comes from the zone's own water surfaces: a zone draws its sea, lakes and canals as effects in its DAT (a generator, section 0x05, that places a mesh, 0x2E), and those that are level sheets of 150 square yalm or more over wet collision are its water, kept in `geometry/water.npz`. So 239, 240 and 238 have water at 0 yalm, 232 at -1.5, 236 at -9.84, 246 at -15, 241 a river from -0.5 to -4. The ground is cut at that height; cuts seen from above, under the trim's cut, become lines, but for plants, props and rocks under `ignore_objects_sq_yalm`, and the ray-tracer's line of the same bank within 2.5 yalm of one goes. Nothing guesses a height: a map with no such surface (48, 50, 111, 112, 230, 243, 244, 245) has no shore lines and is traced as before.

**One copy** (2026-12-21, `combine.once`). A line that runs along other trims' lines (within 1.5 px and 2 yalm of height) for 90% of its length is left out, and the lines it copies name its trim in `data-also`. The copy that stays is the one on the trim whose walkable floor it bounds, else the longer, else the first trim's. So every trim still has all its walls: its group's and those that name it. `svgq traced ... --trim` and `ximap`'s `walls` read both. Only whole lines go, and only by where they are, never by the trim's target.

**Settings, per trim** (2026-12-21, asked by the owner). A trim of `trim.json` may have a `tracing` object: `tracers` (`both`, or `city-wall-tracer` alone) and the ray-tracer's `waist_yalm`, `cliff_drop_yalm`, `cliff_run_yalm`, `reach_yalm`, `gap_yalm`, `jump_yalm`, `shortest_line_yalm`, `ignore_objects_sq_yalm`, `smoothing_px` and `ray_spacing_yalm`. The city-wall-tracer has two, approved by the owner the same day: `city_shortest_line_yalm` (4; 2 to 8) scales its four length limits together (a line alone 4 yalm, touching another at one end 3, at both 2, a closed line 8 round) and leaves the ray-tracer's lines alone; `city_deepest_line_yalm` (8; 5 to 20) is how far under the top surface its lines are kept. Defaults, limits and what each does: `geolines/settings.py`, printed by `mg trim -h`. They are a tool on offer: no step asks for them and nothing checks that they were used. `extract walls <map> --preview --trim L0 --try waist_yalm=0.6` traces with a value without saving it and prints what it changed against the defaults (lines, length, loose ends, short pieces); `mg trim <map> set L0.tracing.waist_yalm 0.6` saves it, and every later trace of the map uses it. Settings that are not the defaults are in the `extract` line of `log.txt` and in the map's pull request.

**Hard checks**, per trim: no crossings on one level, nothing side by side, no two ends of different lines within 2 px on one level, and every point a whole pixel. Squared corners are exactly 90° before rounding; rounding keeps those of upright and level walls exact, and others within a few degrees. On the eight cities every trim passed after 2 or 3 rounds, in 6 to 70 s a trim, before the tidy step; with it, 245 and 246 pass (the other six are not yet rerun).

**Decided by the owner (2026-12-19).** No filter by the bake's reachability. Lines round geometry nobody walks stay (the ground planes under 235's river and 231's moat, 244's ring scenery when its trim does not tag it), and missing bridge edges stay missing: the cartographer cuts and adds. Since 2026-12-21, with the ray-tracer, small groups of strokes that bound no floor on a natural trim do go (above), as the editor approved with it, and so do the straight ends of terrain blocks (239's outer tiles).

**The cartographer** (its skill) keeps, moves, cuts or adds lines, traced ones too. Only the script that traces them must leave them where the geometry puts them. Its aims, in the owner's words: "making sure everything is readable, that walkable areas are well-represented, and the artistic choices of the original map (related to walkable area) is maintained". The straight-run and whole-px rules of 9.2 apply to the lines it adds.

## 31. A perspective view from a place on a map: `view`

Added 2026-12-19, asked by the owner: a picture of the textured geometry from a place on a map, at a horizontal and a vertical angle. `view <zone> <map> --at X,Y --yaw DEG [--pitch DEG] [--fov DEG] [--size WxH] [--level Ln | --height YALMS] [--out PATH]` (`tools/mapgen/view.py`; usage, conventions and limits in `tools/mapgen/README.md`).

**What it draws.** The full scene: every placed zone and sub-area mesh, roofs and overhangs included, never a trim (the untrimmed scene of section 16, `<cache>/scene.pkl`). Render state as the texture map (section 7) with a perspective camera, the depth test and no cut.

**Conventions.** X, Y are drawing pixels (2048 a side, y down). Yaw is clockwise from the map's top (north); pitch 0 is level and negative looks down; the field of view is horizontal. The camera stands 1.5 yalms over the lowest walkable floor at the pixel (the level rasters and the bake's reached floor spans), over level n's floor with `--level Ln` (in a room, which the level rasters leave out, the bake's floor of a room of that level), or at `--height` yalms. In a sandbox a relative `--out` is the sandbox's.

**Filters.** The options of section 26, on the whole picture, sky included.

**Where.** `<work root>/runs/<zone>/<id>/views/`, with a JSON sidecar; never the repository (Q1).

## 32. Map names and `zone.json`

Added 2026-12-22, the first part of the plan for zones with several maps. It changes the names in sections 3, 4 and 24.

**A map is `<zone>/<id>`**, `<id>` the number the game gives the map. It is on every collision piece of the zone (0 to 31) and in the client's map records. A map we make ourselves, such as a lift's, gets a number from 101 up. The same name is used everywhere: `9/3` in commands, `zones/9/3/`, `runs/9/3/`, `cache/9/3/`, and `9-3` in branch and file names (`mapgen/9-3-1`, `2026-12-22-9-3.tar.xz`).

- `239` still works where a zone has one map to draw. Where it has more, the command lists them.
- `151_1` still means Remapster's map 1, the way `addons/remapster/img/maps` names its pictures. The command says which map of the game that is. Where Remapster has one picture for two of the game's maps, or a map the game does not have, it says that instead.
- The first addon's `metadata/` and `img/`, which are not in this repository, have Remapster's numbers.

**`zones/<zone>/zone.json`** lists the zone's maps. `mg zones [<zone> ...]` writes it from the client and the zone's `first-addon.json`, and keeps what the editors wrote.

| field | what | from |
|---|---|---|
| `name` (zone) | the zone's name | `zones/world.json` |
| `type`, `look`, `wade`, of the zone or of one map in `maps` | city, world, dungeon or battlefield; for a battlefield the type whose look it takes; whether its water can be walked through (section 37) | an editor: `mg zones 85 --type dungeon`. `wade` is written once for a new zone |
| `maps[].id` | the game's number | the client's map records |
| `maps[].name` | the map's name, or null | the zone's when it has one map, else people |
| `maps[].remapster`, `image` | its place, from 1, in `maps` of `zones/<zone>/first-addon.json`, and the name of its hand-drawn picture; null without one | `first-addon.json` |
| `maps[].visual_id`, `visual_id_uncertain` | the number players see (section 51); `true` where nobody has made sure of it | people |
| `maps[].linked_by` | what ties the two: the `id` there, its picture's DAT, or both having one map | computed |
| `maps[].level` | the storey of the zone the map lies on, 0 the lowest (section 43) | computed from the height maps by `mg levels` and a title's step; an editor's where `"level_by_hand": true` stands beside it |
| `maps[].same_as`, `part_of`, `empty` | drawn once, as that map; drawn as part of that map; no geometry of its own | people |
| `maps[].frame` | where the map lies and how large it is, in place of the game's record: `{"scale": 32, "off_x": -254, "off_y": -291}` (below). Beside `same_as`: where a copy of that map lies (below) | people |
| `maps[].alternate_of` | nearly that map, and stored as its differences from it (section 46) | people |
| `decks` | for the addon: which map the player is on, on floors where the game's number is not right, such as the decks of a ship (below) | people |
| `remapster_only` | Remapster's maps the game has no map for | computed |

A tool that needs Remapster's number as a place in a list takes it from here (`zonefile.py`). A mark stops nothing: `mg run 50/1` works, `50` only means the other one.

**A frame of our own** (`maps[].frame`, added 2026-12-27). On the ships and airships the game map is a chart of the route, so the frame of its record shows the ship as a speck in the corner. `frame` replaces the three numbers of that record, with the same meaning: `scale` / 5 is the map units per yalm, `u = scale / 5 * x - off_x`, `v = -scale / 5 * n - off_y`. Give whole numbers, as the game does; the addon's files take no others.

- Such a map has no game map: `record.file_id` is null in `frame.json`, setup makes no `gamemap.webp` and drops one that is there, the brief says so to every role, and `mg check` has nothing to compare.
- The ship lies in coordinates of its own round (0, 0), and the game file has the sea and the coast in another section, which mapgen does not read (`collision.zonedef_payload`). So nothing has to be cut away but the flat water. Set `wade` to false: the flood else goes out over the sea.
- For a middle at world (x, n): `off_x = scale / 5 * x - 256`, `off_y = -scale / 5 * n - 256`. Scale 32 makes a cell of the grid 5 yalms, and all the ships fit at it.
- The cells are those of our frame. They are not what the game's `<pos>` is worked out from.
- Setup reads it. A map that is drawn already lies in its old frame: change it with `mg fresh`. An alternate needs the same scale as its original, and the place on the same px (section 46).
- **A lower deck of its own.** The ferries (220, 46, 58) and the airship (223) have a map 101, "Lower Deck", in `geometry_patch.json`, in the frame of map 0. That is enough because the game keeps each room below as an object of its own; only the hull spans the decks, and it stays with map 0. On the ferries the box ends just under the middle of the upper stairs, so the stairs change maps at their landing. On the airship they belong to the lower deck up to the main deck's floor. The game says map 0 on every deck, so `decks` (below) tells them apart.
- **Which deck the player is on**, or which other floor where the game's number is not right. `decks` of the zone is a list of boxes, `{"map": 101, "x": [-10, 10], "n": [-24, 21], "h": [0, 6.9]}`: x east, n north, h up, in yalms in the zone's coordinates, which on a ship are counted from the ship, at the character's feet. An end that is `null` is open. The first box that holds the place gives the map, whatever the game says (Akaden, 2026-12-30). So a box belongs only where the game's number is wrong or missing, or where it cuts a piece out of another box, as the stairs of the ferries are cut out of their lower deck, and it must not reach into a floor whose number is right. In no box the number counts when the zone has a map with it. Else it is map 0, as at one step of the ferries' bow, where the game says 6. In a zone without a map 0 it is then what the game says, and its 0 keeps the map that is shown. A zone without the key goes by the game's number. A map with `same_as` is in a zone without a list: that of the original holds there. The boxes follow the seam of the cut, so a change of the patch may need a change here. Mapgen does not read them.
- **A room that a zone has several times** (added 2026-12-31). The arena of most battlefields is there three times or more, the same room at other places of the zone, and a fight can be in any of them. It is drawn once. Each other copy is an entry in `maps` with a number of its own from 101 up, `same_as` and a `frame`: `{"id": 102, "name": null, "remapster": null, "same_as": "201/101", "frame": {"scale": 5, "off_x": 400, "off_y": -120}}`.
  - `scale` is that of the drawn map. A copy that lies `dx` yalms east and `dn` north of the drawn one has `off_x` + scale / 5 * dx and `off_y` - scale / 5 * dn. Here the numbers need not be whole.
  - `decks` has a box round each copy, on the sheet with its margin. The pack stops for a copy without one, for one that is off the sheet and for another scale.
  - The addon shows the drawing with the player at the right place of it, and lists the copies as one map, with the name of the drawn one. For everything else each is a map of its own: nobody in another copy shows, and a pin stays in the copy where it was set.
  - The drawn map can be one of another zone, such as an arena that six Cloisters share. The addon then shows the exits and markers of the player's zone on it, if that has any, and those of a copy are those of the zone's first map with that drawing.
  - Mapgen draws none of them and opens no ticket for one, as for any `same_as`. Only a room that is the same in every wall can be a copy, and not one that is turned.
- A zone with no door and no exit (1, 3, 223) needs a start point for the flood: `seeds` in the map's `settings.json`.
- The zone's name is a route ("Ship bound for Selbina"). The neutral title, "Ferry", is `by_hand` in `title.json`, with an empty line on map 0: its name "Main Deck" is for the addon's list of maps.

**A zone the game has no map of** (added 2026-12-31). Its maps are the ones with a `frame` in `zone.json`, which is written by hand, and those of `geometry_patch.json`.

- One map: it is map 0, with a `frame`, and has the whole zone. Several: one of them is map 0, which has what no other map gets. The others are from 101 up, with boxes in the patch, or have the number that the game gives their collision, with a `frame`.
- A number on the collision that none of the maps has counts as 0. In a zone with map records it is floor of no map.
- A map from 101 up that has no boxes in the patch is none for the cut, also with a `frame` in `zone.json`.
- **A copy** of a room that is drawn once has an entry with `same_as` and a `frame` of its own in `zone.json`, and is a map in the patch too, with the same scale and origin and a box round it. The cut then gives it its geometry, so that it lies on no drawn sheet, and nobody draws it.
- `decks` says which map the player is on, for all but map 0.
- The number of maps, which decides whether setup floods the floor from the exits, is that of our own to draw, without the copies.

**What a drawing keeps.** The wobble of a line is seeded with Remapster's number as before (`draw.wobble_seed`), so the finished maps compose to the same lines.

**The move.** `zones/<zone>/map1/` of the 18 finished maps became `zones/<zone>/0/`, Windurst Waters' `zones/238/1/`; their review sheets too. `mg move-names` does the same in a computer's work root (`tools/mapgen/README.md`). Archives open with the old name or the new one; what is inside an old archive stays as it was.

**The cut: which object belongs to which map** (`zonecut.py`, added 2026-12-22). The unit is an object as the game places it: one transform record of the collision, or one placement of the textured geometry. In this order:

0. **Strays.** Take the collision objects numbered 0, or with a number the zone has no map record for. Those whose boxes lie within 8 yalms of each other, one after another, form a group. A group of at most 4 objects is stray. A larger group is floor of no map; it counts as one of the maps in every step below.
1. **Number.** A collision object belongs to the map whose number it carries. A stray in a room where everything else belongs to one map goes to that map.
   - **What stands on a map's floor** (cut version 2). Each collision object that still has no map, stray or not, is looked at twice. The floor round its foot: the walkable floor from 3 yalms round its box, from 1 yalm below to 2 above its lowest point, its own top and other floor of no map included. If one map has more than half of it, the second look is along its whole height, from 1 below to 2 above its highest point: there that map must have more floor than no map has. The floor on the objects that passed the first look does not count in the second. Then the object is that map's, and its visible twin comes along by step 2.
   - Its collision keeps its number: it blocks the way, but its top is no floor of the map, as in the game, and counts for nothing below. Its own floor is what lies within half a yalm of its surface, not all in its box. It is not in the map's collision in `cut.json`, nor in the hash of the map's input. If one can walk on it, `mg cut <zone> move` makes it floor of the map.
   - The other strays belong to no map, and they and their floor count for nothing below.
2. **Same place.** A visible object with the same position, turn and size as a collision object goes to the map of that object.
3. **Same room.** Any other visible object goes to the map of the collision objects in its room, if they all belong to one map.
4. **Nearest floor.** For the rest, first list the maps that can have it: if its room names several maps, those and no others; if it has no room, or its room names none, every map with walkable floor within 8 yalms of any part of the object, seen from above. Of these it goes to the one whose walkable floor is nearest, with height, averaged over points all over the object. If more than 70% of its surface faces down, it is a ceiling: count only floor below it, if one of these maps has any there.
   - **Far scenery** (cut version 2). What is still left goes to the map with the nearest walkable floor, seen from above and measured from its surface, if the next floor is at least twice as far. Floor of no map counts as one: what is nearest to it stays. In a zone too high for the bake (`cut` warns of its height; 276 is the only one known) this is left out, because part of its floor is unknown.
5. **For an editor.** What no step placed belongs to no map. It is listed, with objects of a map more than 40 yalms from the rest of it (groups under 5% of its triangles), and objects that stand on another map's floor and touch none of their own.

6. **The patch** (`zones/<zone>/geometry_patch.json`, below) comes last and wins.

What belongs to no map is `0`, unless the zone has a map 0; then it is `null` in `geometry.json`, and only `--of zone` shows it. If all the collision of a zone is one map's, so is everything else, and no step is needed. In a zone with one map (or one, and parts of it), what step 4 cannot place (far scenery) is that map's, and a stray's top is no floor, as before the cut (one object in Northern San d'Oria, 231).

`mg cut <zone>` decodes the zone once and writes into the work root's `cache/<zone>/`:

| file | what |
|---|---|
| `geometry.json` | every object: hash, map, the step that placed it and why; the list for an editor |
| `passages.json` | where maps meet: the maps, the place (world, and px on each map), the width, and `floor`, `stairs`, `door` or `lift` |
| `collision.npz`, `scene.pkl` | the zone's collision with the cut's map numbers, and its textured geometry |
| `<id>/cut.json` | a map's own objects, 0 included |

A map's steps make it themselves when it is missing or the game's files, the map records or the rules (`VERSION`) changed. Two maps that start at once make it once. Losing it only costs time.

**In the roles' briefs.** `brief.md` of a map that meets others has "Passages to the other maps": from `passages.json`, each place in the map's own px, its width, height and kind, and the map beyond. `svgq reach` counts these as ways in: floor that joins one is no island, an exit on it is not cut off, and a way with no drawn floor at it is named. It is information, not a rule. A map that meets no other has no such section, so the brief of a zone with one map is what it was.

**The patch** (`geopatch.py`) is what the editors change. `mg cut <zone> move|unmove|map|unmap` writes it, sorted, with one map and one move per line, so that two editors' changes merge.

- A **move** gives the object with a hash to a map, with who and why. A move whose hash is no longer in the game is reported by `mg cut` and in `geometry.json` (`moves_left`); the rest applies.
- A **map of our own** has a number from 101 to 127 (the game cannot go above 31, and the collision keeps the number in a byte), a name, a scale and origin as in the client's map records, and boxes in world yalms. Every object whose middle lies in a box goes to it. Moves come after the boxes and win.

- The object indexes are those of the game file, because `trim.json` names them.
- `collision.npz` of a map holds the whole zone's collision: the other maps' pieces are no floor, but they block the way.
- `scene.pkl` of a map holds its own objects, and those of a map marked `part_of` it in `zone.json` (50/1 in 50/0). Such a map's floor keeps its own number, so it is not walkable floor of the other, as before the cut. `mg view --of zone|<id>` and `mg extract view|meshes --of zone|<id>` show the whole zone's or another map's in the map's frame.
- An object's hash covers its position, turn and size and every point and triangle, from the bytes in the game file.
- `frame.json` has the date of the game's tables (`client.tables_date`) and `cut`: the version of the rules, a hash of what the patch does, a hash of the map's input (its own objects and all the zone's collision) and whether the map is the whole zone. `mg stale` compares it with the game on this computer, with or without a cache, and says too when the code of the data steps changed since (`made/data.json` in the map's cache; without it, the commit that last changed `walkable.geojson`). `cut` does not count as a change of `frame.json` for the roles. A map from before the cut has none and keeps the whole zone's geometry until its data stages run again.

Section 33 has the zone run.

## 33. A zone run and the zone review

Added 2026-12-22, for zones with several maps to draw (Akaden's plan of 2026-12-21; `zonerun.py`, `zonereview.py`). A zone with one map runs as in section 29.

**`mapgen run <zone>`** runs the whole zone and returns when it has ended or was stopped; `wait <zone>` is the same. Run it in the background. One computer runs a zone, in one worktree and one branch.

1. `mapgen cut <zone>` runs once, before any map, under the heavy lock.
2. Every map that needs drawing runs as `wait <map>` would run it, all at the same time. `maxAgents` and the tickets decide who works. A map is left out when it is finished (its last review loop ended and nothing it was made from has changed, here or on another computer) or `zone.json` marks it (section 32).
3. A map that fails or is stopped holds up no other, and this run leaves it alone. `mapgen run 9/3` while the zone runs takes it up again at once; `mapgen run 9` later goes on with every map that is not finished.
4. When no map runs any more, the zone review looks at the finished ones (below), and maps it sends back run again.
5. `runs/<zone>/zone/pr/body.md` has the text of the zone's one pull request: the maps that did not finish, what the zone review left open, a section for each map that changed (its picture, open findings, decisions, times) or has something to say, the names of the others, and the time and cost of all. It is written also when a map or the zone review failed.

`stop <zone>` stops the zone and all its maps, `stop <zone>/<id>` one map (only the start of a `run` or `wait` undoes a stop, never a step of one), `next <zone>` says how each map stands, `findings list <zone>` and `findings reply <zone> F003 ...` are for the zone review's findings.

**The queue.** First come, first served over all maps: a role's ticket is made when it is ready to start, so a map's next role goes to the back. All maps are in line from the start of the zone run (`queued` in their `run.json`), so a first role goes before any second one that waits, even when its setup took longer. Only a session that was cut off, by a crash or a usage limit, goes to the front (section 29).

**Memory.** The heavy steps of all maps share the heavy lock, and setup of no more than `maxHeavyJobs` maps is started at once. A step of a zone's map ends after its heavy work (`run --step --lean`, exit code 75), and a new process waits for a slot: it holds about 90 MB, where the end of a `compose` holds 400 MB (Southern San d'Oria, 2026-12-22). The reviewer's cells, `compose` and the pictures take the light steps' lock, two at once over all maps, one of them the cells (section 29).

**Commits.** Each commit takes the paths of one map only (its folder and its ornament file), or of the zone's own files, one commit at a time per checkout. What another map has half written, or staged, stays out. The message names the map.

**The zone review.** The role `zone-reviewer` (skill and agent `remapster-zone-reviewer`) gets the finished maps, the game's maps, the editors' feedback, `passages.json` from the cache, where each map lies in the game (`world_to_px`) and `zone.webp`, the walkable floor of all maps in one picture, and for each map `doors.md`, the Doors of its brief. It looks for what one map alone does not show: stairs and exits that do not line up, names and label styles that differ, floor missing from every map or drawn on two.

- Its findings are in `zones/<zone>/review.json`, a findings file (section 27) with a `map` on each finding. It writes the same `review-delta.json` as a map's reviewer.
- A finding of medium severity or worse for a role starts a round of fixes. Every map with a finding open for a role then goes back, with all of them. They are copied into the map's `findings.json` (`zone_finding` has the id in `review.json`), and the map gets a loop of one round of fixes, from the earliest role named, and one review of the changed cells. What that review leaves open sends nobody back.
- A low finding of the zone review goes back once, when such a round runs anyway, also to a map that has nothing worse (Akaden, 2026-12-22). Low ones alone start no round. One still open afterwards stays open for the pull request and goes to no role again, in no later loop of the map either; `findings reply <map> F012 --severity medium` sends it once more. The `zone` entries in the history of the map's copy say when it was sent.
- Then the zone reviewer looks again, at most 8 times in a loop. The 8th review sends nothing back: what it leaves open is in the pull request. With only low findings, or none, the loop ends sooner.
- It never holds up the pull request. When its session fails, the text says so, and `run <zone>` tries again.
- A map that changed after the last loop, or finished later, starts a new loop at the next `run <zone>`. With fewer than two finished maps there is no zone review.
- What an editor settled on the map's copy, its status or its severity, holds for the zone's finding too, also when they do it after the zone run (the next `run <zone>` puts it in the text).
- A map that is drawn again while an unfinished zone review stands still (a stop in between) makes that review start again, on the maps as they are now.

**Where the state is**, for the watch page:

| what | where |
|---|---|
| the zone run and its maps | `runs/<zone>/zone/zone-run.json`: `state` (`cut`, `maps`, `review`, `debrief`, `ended`, `stopped`, `failed`), `pid` while it runs, and `maps`: per map `state` (`waiting`: its setup comes later, `running`, `finished`, `failed`, `stopped`, `no run`), `since`, `why` |
| what a running map does now | its own `run.json` and `log.txt`, as for every map (section 29) |
| who works, who waits for a slot, for which role, in what order | the tickets, `places.look()`: `working` and `waiting`, the next first; each has `map`, `role`, `round`, `root`, `since` |
| maps not in line yet | `queued` (ns) in the map's `run.json` until its first agent starts: its place in the line. Their next role is the surveyor |
| a crashed agent's retry | `retry` of the ticket ("retry 1 of 3"), and `retry` (`n`, `of`) of the role's last run in `run.json` |
| a usage limit | `usage` of the ticket in words, `limit.until` of the role's last run in `run.json`, `<agentPlaces>/limits` for the machine |
| the zone review | `review` in `zone-run.json` (`loop`, `round`, `of`, and `end` once it is over). Its session is in `runs/<zone>/zone/run.json`, its ticket has the zone as `map` and `zone-reviewer` as `role` |
| which maps it sent back, and what is open | `rounds[].sent` and `findings` in `zones/<zone>/review.json` |

## 34. The history and the debrief

Added 2026-12-22 (Akaden's plan; `history.py`, `debrief.py`). A role's session used to live as long as its map, and its scratch files went on into the next run. Now a session lasts one run, and what is worth knowing of it is in git.

**The debrief** is the last phase of a run: after the last review of a map run alone, after the zone review for a zone with several maps. mg asks a copy of every role's session for one JSON answer (`debrief.PROMPT`): what it did, its choices and why, what worked, and what got in its way. The copy is `claude -p --resume <id> --fork-session --no-session-persistence` from the role's sandbox, with the agents, settings and effort of its session, so that it reads the session's cache. A hook refuses it every tool, so the map and the sandbox cannot change. Measured on 240 (four sessions, 2026-12-22): 8 to 10 s each, side by side, $0.03 to $0.06.

- **Into the map's history**: `zones/<zone>/<id>/<role>.history.json`, for a zone reviewer `zones/<zone>/zone-reviewer.history.json`. One entry per session and run.
- **Into the zone's issues**: `zones/<zone>/debrief.json`, one entry per run (one for all maps of a zone run). The roles' issues, and what only mg knows: crashes, retries, waits for locks, slots and usage limits, refused outputs, reviews sent back, failed composes, why a run stopped. Problems only, no proposals, and nothing is refused for having one.
- mg only appends to both and commits them. `history.py` has the fields. What mg does not know is null, never a guess. `editor` and `bot` in `local.settings.json` name who ran it; `doctor` says when `editor` is missing or empty. Email addresses, access keys, session ids and paths of the computer are taken out; the question asks the roles not to quote the game's text. The words that may not enter a sandbox (`sandbox.TRACES`) stay in git and are cut from the copy a role gets.
- **A critical issue** is printed at the end, with a ready text for a GitHub issue in `<run>/pr/issue-<n>.md`. mg opens none.
- Its time and cost are the step `debrief` in `run.json`, a line of the timings and of the pull request's table, never a role's. While it runs, `debrief` in `run.json`, for a zone also in `zone-run.json`, counts the sessions `asked` and `answered`.
- An ordinary decision for the coordinator (a review that did not open enough cells, one sent too often) is a medium issue. A role or step that is out of extra rounds, or a session out of retries, is critical.
- The pull request's text quotes both files, for this run (section 29).

**When two branches both added an entry**, git reports a conflict in the file. Every entry is one line, and its comma stands at the line's start. Keep both lines and delete only the three marker lines (`<<<<<<<`, `=======`, `>>>>>>>`); never drop or edit an entry. If the file was new on both branches, neither line has a comma: put one before the second (mg reads the file without it too, and writes it right with its next entry). A `fresh` line goes after the entries it is to hide: `mapgen fresh` hides what stands before it, so an entry of an older run that a merge brings in later belongs above that line.

**It holds nothing up.** A copy has 120 s. One that fails is asked once more, or not at all when that cannot help: the transcript is gone, the session was another account's, a usage limit, an agent started by hand. mg then writes the entry from the role's report and handoff (`"from": "notes"`, with `why`). An error in the debrief itself is a line of output, and the run ends as it would have; `mapgen debrief <map>` (or the zone) tries again with the answers that are there. A new run on the map or zone does so too before the old one is archived, once and waiting a minute for slots at most; if it breaks again, mg says so and the new run begins. When the commit fails, the next `mapgen run` or `mapgen debrief` commits the histories and `debrief.json`. Answers, and before the first write all entries, are kept in `<run>/debrief/`, so a run stopped in its debrief asks and writes nothing twice and loses nothing. What a run does while its debrief is under way is the next debrief's.

Each copy takes one of the `maxAgents` slots (section 29), in line with the roles' sessions: first come, first served, only the retries of crashed sessions go first. mg prints a line when a copy has waited for a minute. After 30 minutes with no slot free, mg writes the entries from the reports. `mapgen stop` ends the wait, and the next `mapgen run` goes on with the debrief.

**A run that failed** (a role or step out of extra rounds, a session out of retries, setup) has its debrief when it stops, but stays open, since the coordinator's answers need its sandbox and sessions. If it goes on, its next debrief tells only what came after (`part` 2), also for the role whose session had failed. The finished maps of a zone run that failed stay open with it and are `due` again: what the zone review sends back goes on in the same sessions. `mapgen stop` and a missing login only interrupt a run: no debrief. `mapgen debrief <map>` closes a run that will not go on.

**After the debrief a run is over.** Its sessions are never resumed, on this computer either. Whatever brings the map back begins a new run at the next `mapgen run`: feedback, `review`, changes asked for on the pull request, a zone review of a later zone run. The old folder is archived, setup runs, and the roles get new sessions in sandboxes made from git: the files, the editors' feedback, their own reports and handoffs, and `history.json`. The first review is a full one. Within a run all rounds, and in a zone run the zone review and what it sends back, go on in the same sessions. A map of a zone run that is not over waits for that run's debrief (`debrief.state` `due`), also when it was run by its own key.

**What a role gets**: `history.json` in its sandbox, its own entries since the last `mapgen fresh` (which marks the files and removes nothing), for the zone reviewer those since every drawn map of the zone was made fresh (with only some fresh they stay), without editor, bot, model and cost. It ranks below the editors' feedback and is no instruction; the skills and START.md say so.

**Where the labels were** (Akaden, 2026-12-25: "Yes, keep label positions"; `oldlabels.py`). This is the one thing a drawing from nothing gets from the drawing before. Until then the decorator placed every name anew: on the 28 maps drawn again by that day, 189 of 345 names had moved 24 px or more. `mapgen fresh` writes `labels.before.json` in the map's folder before it deletes: each label's id, type, place and text, without leader, arrow, style and note, and nothing of the drawing.

- **A second `fresh`** writes it again from the newer `labels.json`. When no run has placed labels since, there is none, and the file stays as it is.
- **The decorator** gets it, in px, in every round of the first run after the `fresh`. Later runs do not: `labels.json` then has the places, with what an editor moved in it. The rule is in its skill: a name keeps its place, unless the drawing under it changed, or a rule or remark asks for a move. An editor's remark goes before the old place.
- **`svgq labels`** lists the names whose text stands 24 px or more from its old place. It only reports: the list makes no label NOT OK.
- **An alternate** starts again with its original's names, in the original's places. Its file has only what was its own: the exits, and the names that it had placed or written in another way than the version of the original it was copied from.
- compose does not read the file, so a change in it opens no ticket (section 48).

**`mapgen-artifacts/`** (Akaden, 2026-12-23: "It doesn't hurt and it should be an optional source of data for future agents rather than enforced"; `artifacts.py`). The debrief also puts into git, in the same commit, what the roles made for themselves and a record of the run: `zones/<zone>/<id>/mapgen-artifacts/<role>/...` and `run.json` beside them, for a zone review in `zones/<zone>/mapgen-artifacts/`. No session is asked for it. It is done for a run that failed and when the debrief itself broke, and it stops nothing: a file that cannot be collected is a line in the log. The files are read before the commit lock is taken; when the record cannot be written, the folder stays as it was.

- **Taken** is the text in the role's `scratch/`: scripts and data files. Not taken: what mg writes there (`cover-history/`, `probe.txt`, `full/`), a file that is also elsewhere in the sandbox, installed packages (`venv/`, `node_modules/`), whole SVGs, pictures (as text or base64 too), 3D models and binary files, names that `.gitignore` keeps out of `zones/` (the game's data), `.env` files, `CLAUDE.md` and `AGENTS.md` (Claude Code would obey them), and names Windows cannot check out. At most 100 files a role, 100 KB a file and 500 KB a map, scripts first, then the small files. The output, the log and the record name ten of those left out and count the rest. Session transcripts are not collected.
- **Nothing personal.** Paths into the sandbox become relative, others begin with `[repo]`, `[work]` or `~`; email addresses, access keys, session and account ids, and the names of the editor, the account and the computer are taken out. The patterns are those of the history (`history.py`). A script may need a path put back before it runs.
- **`run.json`** (`remapster-run-record/1`) is for studies of tokens and time over many maps: per session role, round, why, model, turns, tokens by kind, cost, seconds and crashed tries; per step its seconds; the reviews and what they sent back. A field is only ever added, else the format's number goes up; what is not known is null. `files` says which run each role's files are from.
- **The next run.** A role that ran again replaces its files, the others keep theirs, and git has the older ones. A new sandbox gets the role's own files in `mapgen-artifacts/` (without the words of `sandbox.TRACES`, so a script with a variable `art` breaks there), and the first message has one line on them. They are not in MANIFEST.txt, so they are no input: they make nothing stale, are no change, and no check reads them. `mapgen fresh` removes the folder; the zone review's goes once its history says that every drawn map was made fresh.
- **By hand**: `mapgen artifacts <map or zone>` does it for a run that was over before, from its run folder or the one `--from` names, such as an unpacked archive. It commits nothing (`mapgen fresh` refuses until you do), and files of a later run stay.

**Within the hour.** claude keeps a session's cache for an hour. While a zone runs, the sessions of its ended maps are asked once they have been idle for 50 minutes (`debrief.Early`). The answer holds unless the zone review sends the map back. For a zone like Castle Oztroja, 29 sessions, that is an estimated $1.50 against $27 for reading them all again without the cache.

## 35. The repository's folders

Added 2026-12-22 (Akaden). The repository was the addon's folder with everything else in it. Now each thing has its place: `addons/` (addons for Windower 4, the old one in `addons/remapster/` with its metadata and images), `assets/` (stencils, style data, examples), `docs/` (texts, rules and schemas, no map images), `tools/` (scripts), `zones/` (zone data) and `.claude/` (skills and agents). `mg`, `mgpy`, `xi` and `mapgen.settings.json` stay at the root.

| until 2026-12-22 | now |
|---|---|
| `Remapster.lua`, `libs/`, `mapping/`, `img/`, `metadata/` | the same under `addons/remapster/` |
| `metadata/ornaments/<map>.json` | `zones/<zone>/<id>/ornaments.json` |
| `metadata/mapgen/<map>.json` | `zones/<zone>/<id>/settings.json` |
| `docs/mapgen/gallery/` | `assets/examples/gallery/`, removed 2026-12-31 (9.5) |
| `docs/style/ref/` | `assets/examples/style/` |
| the crops (`.jpg`) in `docs/ornaments/examples/` | `assets/examples/ornaments/` |
| `docs/style/tokens.json`, `tokens.css`, `preview.svg`, `preview.png`, `measured.json` | `assets/style/` |
| `docs/style/build.py`, `measure.py` | `tools/style/` |
| `docs/icons/inventory.py` | `tools/icons/` |
| `docs/ornaments/validate.py`, `make_examples.py`, `scan_art.py` | `tools/ornaments/` |
| `pipeline.settings.json` | `mapgen.settings.json` |

Since 2027-01-01 nothing of the first addon is under `addons/` any more: `addons/remapster/metadata/zones/<zone>.json` is `zones/<zone>/first-addon.json`. The new addon, until then `addons/remapster2/`, has the folder `addons/remapster/`. The guards know both names of its `routes/`. The old file's contents are its own, with comments, and `frame.zone_doc` reads it. `zones/first-addon.no_map.json` is what it showed where it had no map; no tool reads that one.

- Sections 12 to 15 and the review responses keep the old names: they say what was done then.
- **The hand-drawn maps stay hidden.** The guards (`sandbox.TRACES`, `sandbox.DRAWN`, `ui.NEVER`) match `img/maps` under any folder, and `assets/examples`, where the crops are. The tests take the folder from `refs.ART_DIR`, so another move that a guard does not follow fails them. The gallery was the one exception until 2026-12-31 (section 9.5).
- **Nothing is out of date for the move.** A commit whose message has the line `Mapgen-Output: unchanged` (`made.SAME`) changed no output of the code it touches: `mapgen stale` and `ximap`'s OUT OF DATE leave it out. Write it only when the output was compared with the one before. The pull request must be merged with its commits, not squashed.
- **Out of date in some zones only.** `Mapgen-Output: changed 105 116` (`made.ONLY`, the zones' numbers with spaces between) in a commit says that it changes the output of those zones and of no other. In the data stages' code that is their data, and `mapgen stale` calls only that out of date. In compose's code it is their finished maps, and `ximap` calls only those out of date (since 2026-12-24). The same two rules hold: only when it was compared, and no squash.
- **A merge that only joins is no change** (2026-12-23). Where both sides of a merge changed a file, git lists the merge as a change of its own. It counts only when it is not what git makes of its two parents: when somebody solved a conflict by hand, or changed more. The commits it brings count by their own lines. A merge solved by hand takes a line like any other commit. A merge of parents with more than one common ancestor counts too, for git's own result cannot be told from one file.
- `mapgen stale` needs a map. For a map made under older rules of the cut it cuts the zone again, so it does not go through all of them by itself.
- A composed map names the tokens' file in a comment of its style and has the tokens' hash in its `<metadata>`. Both change when a map is composed again; its drawing does not.

## 36. The terms

Added 2026-12-22 (Akaden). Every thing in Remapster and mapgen has one official word. The skill `remapster-terminology` lists them with their meaning and the words they replace; use it for texts, output and new names. The words in commands, committed files and settings changed with it:

| until 2026-12-22 | now |
|---|---|
| `mapgen notes [add\|approve\|pending]`, `--sub-area N` | `mapgen feedback [add\|approve\|pending]`, `--room N` |
| `mapgen all`, `findings migrate` | `mapgen setup`; gone |
| `extract --layer NAME`, `extract --trim FILE` | `extract --trim NAME`, `extract --trim-file FILE` |
| `mapgen trim <map> layer add\|rm`; `--layer` of `measure.py` and `svgq traced` | `mapgen trim <map> add\|rm`; `--trim` |
| `findings list --agent` | `findings list --role` |
| `ximap`'s `original`, `original-overlay`, `original-decor` | `gamemap`, `gamemap-overlay`, `gamemap-decor` |
| `<role>.notes.json` (`notes`), `notes/<role>.md`, `out/notes.md` | `<role>.feedback.json` (`remarks`), `reports/<role>.md`, `out/report.md` |
| `trim.json`: `layers` | `trims` |
| findings: `agent`, severity `med`, rounds from 1 | `role`, `medium`, rounds from 0 (r0) |
| the cut's `connections.json`; a reviewer's `rules/` | `passages.json`; `guides/` |
| settings `owner`, `ownerName`, `ownerEmail` | `editor`, `editorName`, `editorEmail` |

- The old commands are gone, with no second name. `mapgen new-terms [--go]` (`newterms.py`) converts a branch's `zones/` files and a computer's caches; it changes no word of a remark, a finding or a report. Runs and archives of before stay as they are, and `mg` reads both.
- Sections 0, 1, 9 to 15 and the review responses, and what is told with a date or struck through, keep the words of their time: there "the owner" is Akaden, "notes" are feedback or a role's report, and a surveyor's "layer" is a trim.
- Names nobody but the code sees keep theirs, as do the game's own words in data (`sub_area`).
- No output changed (`Mapgen-Output: unchanged`, section 35).

## 37. The style guide and the type of a map

Added 2026-12-22 (Akaden). The skill `remapster-style-guide` holds every rule on how a map looks: `index.html`, `walls.html`, `floor.html`, `exits.html`, `water.html` and `labels.html` for all maps, `city.html`, `world.html`, `dungeon.html` and `battlefield.html` for what a type adds or does otherwise. The role guides say how a role works, `docs/style/style-sheet.md` how the tokens came to be. A rule stands in one place.

**Every zone has a `type` in zone.json**, and a map may have its own (section 32). A `battlefield` also has a `look`: city, world or dungeon. `zonefile.py` reads them:
- Where a type is missing or unknown, the map is a dungeon, and mg says so in a line. Nothing stops.
- In `frame.json` the look is `params.theme_kind` as before: city is `town`, world is `field`, dungeon is `dungeon`. The number of the zone's maps no longer decides it, and `settings.json` no longer overrides it. `reach` still goes by that number.
- `wade`, whether water can be walked through, is a field of its own. Each zone got the value it had; `params.wade` in a map's `settings.json` still goes first. Where it is missing, it is on in a zone with one or two maps that is no city.

**A map takes its type when it is drawn from the start.** Setup writes type, look and wading into `frame.json`, and everything else reads them there. A map that has a `drawing.svg` keeps what its `frame.json` says, also when setup runs again; `mg fresh` drops the drawing, so the next run takes what zone.json says. Where the two differ, `mg stale` and setup say so in a line. It makes nothing stale.

**The sandboxes.** Each role gets only the pages it works by (`zonefile.ROLE_PAGES`; the reviewers get all) and the page of the map's type, for a battlefield also that of its look, each with its picture sheet in `style-guide/sheets/`. The zone reviewer gets the page of each type among its maps. They are pinned like the role guide, and run.json notes when the guide changed during a run. `style/style-sheet.md` is no longer placed. The reviewers judge by the guide, and raise nothing it leaves open or lists as not built.

**What else follows from the guide:**
- ~~An exit's label has no second line.~~ It has one where exits lead to several maps of a zone (section 51). The text `map.link.sub` stays known to `draw.py` and `svgq.py`, for the maps drawn before.
- A covered way (`rm-f-paper` on a floor layer) is floor to every tool, but compose puts no height tone, edge or shadow on it.
- Its sides are dashed, `rm-s-trail` on `walls` (Akaden, 2026-12-23; thin solid lines before). They bound water there like any wall. In the decor `rm-s-trail` bounds nothing, as before.
- What compose draws of it by itself, the ground's darker edge, the shadow at drops and the tapered line ends: section 39.
- Water in a city has the colour of the sea (S-03, Spalose, 2026-12-23), and `measure.py water` writes `rm-f-water` on every map. The class `rm-f-water_city` stays for older decor, in that same colour, and no role is offered it.
- A road in the open is a filled band of ~~`rm-f-floor_built`~~ `rm-f-road` (section 39) in the decor (Spalose, 2026-12-23), no longer two dashed lines. It is a decoration: no tool takes it for floor.
- A barrier that always closes a way (E-15; Akaden, 2026-12-31) is a bar in the decor, `rm-f-barrier rm-s-barrier` on `decorations`, where a remark asks for it. It is a drawing instruction: no tool looks for such barriers, and none takes the bar for a wall.
- The brief says city, world, dungeon or battlefield, and what most walls there are. Only a city has "streets".
- The share of walls along the main directions (L12) is asked of a city only.
- The decorator's classes leave out `floor_edge` and `pit` (compose's), `mountain_wash` (the stencils'), `edge_glow` and `water_city` (older maps'), unless the map's decor has them from before.

**The guide is HTML pages** (2026-12-23), in the skill's folder: one page per subject, one per type, `index.html` and `classes.html`, with one SVG per drawing in `pics/`. People edit them by hand and open them in a browser; agents read the same files. Every criterion has an id (W-05), and the guide repeats the values of the classes it names. An agent cannot look at an SVG, so `tools/style/guide.py` puts the drawings of each page on a picture sheet of the same name (`sheets/*.png`, at most 1,500 px). It also gives each SVG its styles from `tokens.css`, checks links, ids and values, and with `--one` makes one file of everything. `tests/test_guide.py` fails while a value is not that of the tokens, a link is dead or a sheet is out of date. A sheet carries a hash of what it is made of, so the test draws nothing.

## 38. What differs between systems: `osys.py`

Added 2026-12-22. mapgen is to run on Windows itself. What Linux and Windows do in different ways is in one place, and everything else calls it. `osys.py` has the functions and what Linux and macOS do; where Windows does it otherwise, the function of the same name in `oswin.py` runs. Nothing else imports `oswin.py`.

| function | what it does |
|---|---|
| `lock`, `grab`, `let_go` | the exclusive lock on a file, by path or on an open file |
| `holder`, `command_line` | who has a lock, without taking it, and that process's command line |
| `run_lock`, `drop_run_lock` | the lock file of a run folder; its end when the folder is archived |
| `started`, `alive` | when a process started, and whether it is still that one |
| `launch_session`, `kill_tree` | a role's session, which goes on when mg ends; the end of it and all it started |
| `settle` | after an mg that was killed in the middle of a launch: the session is there, or never comes |
| `spawn` | a Python of ours that goes on when mg ends: the watch page, the progress notes |
| `spawn_group`, `kill_group` | a child mg waits for, and the end of it and all it started: a debrief's copy, a progress note |
| `replace`, `remove`, `rename`, `rmtree`, `reading`, `updating`, `creating` | files that others may have open, or that are read-only |
| `lower_priority`, `machine_dir`, `free_gb`, `MAX_ARG` | what their names say |

`agent/svgq.py` and `agent/svglabels.py` run alone in a sandbox and keep their own `os.replace`.

**On Linux nothing changed**, and these must stay, because checkouts of other versions on the same computer rely on them: the flock on the file itself, so that `flock /tmp/remapster-heavy.lock` by hand is the same lock; the paths in /tmp; the names and the text of the tickets; the session's `sh -c` line, word for word (`test_osys.py`); `.pid`, `.done` and run.json; `run.lock` in the run folder.

**Windows.** Tried on Windows 11 (2026-12-22):

- **Locks.** One byte at 2^30, far past the end of the file, so that others can still read what the file says. Whether somebody has the lock shows when that byte is read. Who it is Windows does not say; `holder` gives the number at the head of the file, or 0.
- **`run.lock` is beside the run folder**, `runs/<zone>/.<id>.run.lock`: a folder with an open file in it cannot be renamed, and archiving renames it.
- **What goes on when mg ends.** A middleman on the base Python starts it outside of our job and ends at once. Where our job lets none go and ends its processes, or may be in another job that does (Windows does not say), Windows' own service (WMI) starts the middleman; that takes 3 to 17 s. When WMI cannot and our job itself ends nothing, it starts in our job. Signing out and a restart end every session. The next `mg run` or `mg wait` then goes on as after a crash.
- **A role's session** is watched over by a runner, `oswin.py` itself on the base Python: uv throws mg's own environment away when mg ends. The runner takes the ticket, writes `.pid`, starts the command in a job, and writes `.done` last. When it is killed, Windows ends the session and all it started, and there is no `.done`. A session that ends well leaves nothing running either.
- **A launch in the middle of which mg is killed.** `<base>.start` has the launch's own word. The runner begins only while that word stands there; the next mg takes it away (`settle`). So there are never two sessions of one role.
- **What needs our packages** (`spawn`) gets its own environment through `uv run`. The first one on a computer takes a while to make, so the watch page has 90 s to come up there.
- **Files.** One that somebody has open cannot be replaced, removed or renamed. The functions try for up to 5 s. `reading` opens a file so that it is in nobody's way; use it for what others replace while a run is at work (run.json, zone-run.json, the usage limits). A read-only file is replaced and removed as on Linux, and its other hardlinks stay as they are.

**A session's ticket.** On Linux the session's shell inherits the lock on it. A Windows process cannot: mg lets go and the runner takes it, while the runner holds the lock file of the tickets' folder (`guard`). So nobody finds the ticket free in between, and when mg dies there, the runner still gets it. A runner that finds its ticket gone does not begin. At the end the runner takes the ticket away although mg may still have it open: both open it so that it can be deleted (`creating`, `updating`). When something else keeps it from going, the runner empties it and writes `.done` all the same.

## 39. What compose draws by itself, and stairs

Added 2026-12-23, after Spalose's rules of that day (F-01, H-03, H-06, W-10, L-05, S-03 in the style guide). `relief.py` works it out from the drawing and the height maps, at 2048 px; no role draws any of it. Every value is in `tokens.json`.

- **The edge of natural ground** (F-01; `ground_edge`). `rm-f-floor_field` is `#eac883`, and toward a natural wall (`rm-s-wall`) on the rim of the floor it turns to `floor_edge`, `#e3bd73`, over 90 px. Only the rim of all floor together counts, so there is none at a ledge inside the floor, at a joint between floor pieces or levels, or where the rim has no natural wall: mouths, exits, laid floor. In the open the light of high ground is held back there, so that at the wall it stays 5 levels of luminance darker than the paper outside (`ground_edge.under_paper`, `relief.held_light`; 108, 2026-12-29). It lies in `terrain.gen.edge`, clipped to the natural ground that shows.
- **The shadow at drops** (H-06; `shading.drops`). Every 1.5 px along each wall line, the height is read on both sides, on the floor that shows, so a walkway over a street counts. Where they differ by more than about 1 yalm there is a drop. Its shadow lies on the low side, 50 % at 2 yalm, 70 % at 5, 100 % at 20, straight in between, and is gone after about 32 px (`reach_px`; twice that until Spalose saw it on 111). Full strength is 15 % darker, three quarters of what was measured. It stops at the next drawn line, does not go round a line's end, and fades toward an open end. None in rooms, on covered ways, beside raised floor under 120 square yalm that lines close in (stalls, counters, planters; in a dungeon only if it is lower than 2.5 yalm too, as small floor is mostly a balcony, a platform or a stair head there: 161/15, 164/3, 2026-12-28; the shadow of those that have one reaches no further than a quarter of the way to the next line or the floor's edge, `room_share`, so that several do not fill a small room), or where the data has no height on either side. It multiplies, in `shading.gen.drops`. A drop without a line has none: the line is the cartographer's (W-05). Since 2026-12-31 a strip of height narrower than 1.5 yalm, the top of a wall or of a door's frame, is no floor and has no drop (`wall_tops`; 9/1, 9/3); where the data has no height on one side, a drop counts from 1.5 yalm on (157/5, 184/3); and the shadow fades out where the ground rises to the height of the drop's top, up a stair beside it (169/1).
- **Tapered ends** (W-10; `taper`). An end of a wall line of either class narrows over its last 28 px, at most a third of the line. A built wall under 112 px narrows over a quarter of its length, and only to half its width (`taper.short`; Spalose, 2026-12-28): pointed at both ends, short ruins looked like spindles (18/0, 101/0). Natural lines and longer walls keep their point. It keeps its width within 6 px of any other drawn line, and a built wall also at the rim of the floor (an exit) and where another line lies ahead of it within 8 yalm (the other side of a door, which measures 4 to 7.5; on laid floor 20, for gates, the sides of stairs and the walls of a maze). At 20 everywhere, walls that end in the open country were cut square (61/0, 100/0; 2026-12-28). The ends of two built walls that face each other both keep their width, even if only one looks at the other, and so do two within 13 yalm of each other in any direction (`door_yalm`; a door in a corner). A wall under 40 yalm that stands free on natural ground is a ruin's (18/0): only what is within 8 yalm keeps its ends wide. The end of a ledge (an id that begins with `ledge`) is no building's: on laid floor too it looks only 8 yalm ahead, and a line that merely runs along its side, such as a stair or another wall, does not keep it wide (`alongside`; 230 F037, 102 F001, 2026-12-29). Nor does the bank of a canal that runs back beside its wall (172). A short last piece of a ledge that goes on as another line has the taper of both together. A stroked line among the decorator's `decorations`, such as a kerb or garden edge, is one a wall can meet, but not the other side of an opening. A tapered built wall is a group with the wall's id: the stroke and its tips. The stroke is cut flat where a tip begins: with its square cap it stood out over the tip on both sides, and the line looked thicker there (18/0, 101/0, 2026-12-28).
- **Roads** (L-05; `road`). A `rm-f-road` shape on the decorator's `decorations` gets a soft edge of 5 px and keeps its real width; 14 px until Spalose chose this from six ways to draw roads (2026-12-23). In the open a `rm-f-floor_built` shape there is taken for one too: that was their class before. It lies in `terrain.gen.roads`, under the height tone, so it gets lighter with the ground. Where the tone would leave less than 26 levels of luminance between the two (`road.apart`), the natural ground beside the road gets less of its light, softly over 44 px (`road.ground_px`, `relief.held_light`; 102 and 108, 2026-12-29), and the road keeps all of its own. On the highest ground about 20 levels are left beside the soft edge, where there were 9. The shadow at drops leaves it out, and comes back over the road's soft edge (`relief.off_roads`, 2026-12-24): 117's road runs in a channel between two ledges, whose shadows made it darker than the ground beside it.
- **The height tone in the open has no steps** (H-03; 106's F006, 103's F002). The ground's light follows its height evenly from the main floor up, as a grey picture in the mask `rm-tone-light` (1024 px, `TONE_GRID`; `compose.lighten`). It is evened out over 8 px (`shading.height.soft_px`), but never across a drawn wall (`compose.evened`), so a cliff keeps its two tones and the shadow at its foot. The steps (`bands_field`) are still worked out: a low raise or dip that lost its own step keeps to the step round it. Towns and dungeons keep flat tones.
- **No light on slopes** (H-03). The hillshade is gone from compose, `heights.py` and the tokens.

**From Spalose's remarks of 2026-12-23:**

- **Stairs** (F-08; class `stair`). The decorator draws them again, on the `stairs` layer of `decor.svg`, one line per tread, as until 2026-12-19. They have what it takes: the height map and the texture. The cartographer leaves plain floor, and a tread anywhere else is left out and named. No tool finds or checks them. compose puts them in `steps.gen.stairs`; the tone runs on under them, with no ramp of their own. A `rm-s-step` tread in an older decor is drawn as `rm-s-stair`. The lines lie 4 to 6 px apart, twice as close as in the first maps with the new look (Spalose, fifth round). For decor from before, `compose` puts a line halfway between two neighbours of a flight that are 6.5 to 16 px apart, turned to each other by 25 degrees at most, with no third one between (`close_treads`). Only in a flight that is drawn that wide all along, of 4 treads or more: a wide gap beside a narrow one is a landing, one alone a step of the rock (193/2, 176/4; 2026-12-28). It adds them to the map only, `decor.svg` stays as it is, and what already has the new distance gets none, so composing again never doubles twice. `compose.json` says how many (`treads_added`).
- **What nobody can reach** (F-03; `unreached`). `data-unreached` on a piece, or on a shape inside one, puts its lines at half their opacity. Its fill stays. On a closed way past an exit it reaches the dashed sides compose draws there (`way_walls`): a side has it from the way's floor or from the wall it goes on from. In `walls.gen.thin` these lines are one group at that opacity (`passage.one_tone`): where two met, their ends added up to a dark knot (257, 30/2). The role that draws it sets it: the walkable data does not say it for sure, and has nothing on islets only the game map shows.
- **The lower of two rooms** (R-04; class `room_below`). The cartographer gives its whole outline this class. compose takes what the outlines of the other rooms go round, doors shut, and dashes only the parts inside or under the floor of a level above its own, the lowest that covers most of it, such as a street (246, 2026-12-29; `place_rooms_below`); the rest is `room`, like any room. So the role says only which room is lower, and no cut can be wrong. A drawing's own preview shows the whole outline dashed.
- **Dashes** (`dashes`; `fitted_dash`, `fit_dashes`; Spalose, sixth round). One pattern for every dashed line: walls under a bridge, the lower of two rooms, covered ways past an exit, the sides of covered ways. 5 px and gaps of 3; until then 7 and 5. compose fits it to each line, so that it begins and ends on a dash and shows two whole ones at least: a line a little too long gets longer dashes, never wider gaps, and in one too short both are smaller. Under a bridge, a wall with less than 13 px to show has no dashes since 2026-12-25 (`dashes.short`; Spalose): it is one solid line, 2 px at half its opacity, and the bank of a river or canal is left out: a `water_edge` line, or one with water within 8 px at both ends. The sides of covered ways keep their dashes. A role's own preview has the plain pattern of the class. A wall that stops under a bridge, though it goes on beyond, is first drawn through to the end of the wall ahead, of its class and within 24 px (`join_hidden`; not where two covered ends face each other, a doorway, as on 9/2), and its dashes are fitted to what shows between the bridge's own lines (`between`). 248's walkway showed one dash and a gap.
- **The way past an exit** (E-02; `ways`, `way_walls`; Spalose, sixth round). Its sides are no longer thin `detail` lines but the walls going on. A side starts at the end of the wall beside it, within 10 px, and becomes one line with it, so it has its class, and a natural wall its sway, and there is no step. Where no wall ends there, it is a line of its own, of the class of the nearest wall. A bridge in the open, a way of `rm-f-floor_built` there, has built sides. The far edge is not drawn. An end that a drawn wall closes is a dead end and does not fade (`dead_ends`, 2026-12-31; 193/14, 223/0): where a wall runs across the middle half of the end, that arm keeps its floor and its walls at full strength from the fork on, and its sides go on to that wall. The other arms fade as before, by the farthest end that leads on. Walls up to the corners of an end leave it open, and a closed line, such as the edge of a pit (26/2), closes none. Everything fades out at the open end as before (`rm-way-fade`). Since 2026-12-24 the fade begins past the last place where a drawn wall turns away from the way (`turns_away`), if at least 24 px of way are left there: 235's bridge head and its bank stay whole. A wall that meets the way nearer to its end than that still fades beside it. How long a way is, is measured from where the floor opens on it, not from a ledge that runs along it behind a wall (112's way to the Uleguerand Range counted as 13 px instead of 25 and got no sides and no fade). Water that runs in under a way has no open edge there and does not fade. Floor beside a way behind a wall of its own is not where the way begins, not even for a part of it (`WAY_BEHIND`): on 220/101 a strip of floor 2 px wide behind the wall left half of the fade out.
- **No seam at an exit** (E-02; `passage.carry_on`; Spalose, eighth round). The tones, the shadows and the roads end with the floor, so the way past an exit began with a straight edge. compose now lays the floor's colours at the seam over the way, each at the same share of its width, so they follow its bends, and fades them out with it (`context.shade.<n>` in `steps.gen.ways`, pictures at 2048 px; until 2026-12-28 in `terrain.gen.context`, under the shades, which darkened the 1.6 px they overlap the floor a second time: a band across the way, 208/4). The darker edge of natural ground is worked out for the floor and the ways together, so it runs on by itself and does not bend round the corners of the seam. The way takes no colour from floor past a drawn wall, and its far edge counts as neither of its sides (2026-12-31): the stairs of 242/0, 242/102 and 242/103 had the tone of the hall behind their wall at the cut, and shade that slanted away from it. The fade leaves out only the wall and what lies behind it, no strip of the way along it. Covered ways on `rm-f-paper` keep the land's colour.
- **Lighter lines under the walls** (W-04; `passage.thin_under`; Spalose, eighth round). `detail`, `decoration`, `trail`, `water_edge`, `room_below` and all faded lines go into `walls.gen.thin`, the first group of the walls, from the walls, the buildings and the decorations; the dashed walls of `walls.gen.hidden` come next, and the layer `steps` lies under `walls`. Where such a line lies on a fill drawn before it, a building's gold say, it stays there and is cut where it meets a dark line that shows. The solid edge of a fill goes on over a wall that runs in under the fill. Lines with a colour class (`rm-c-`), leaders and arrows stay where they are. compose makes the group when it is needed; it is not in `GEN_GROUPS`. `compose.json` says how many lines it moved or cut (`thin_under`).
- **Covered ways past an exit** (E-02; `overhead.py`, `covered_exits`). Where something lies over the way, its sides and the walls the cartographer drew along it are dashed, at 75 %, in `walls.gen.hidden`. compose takes the models of the map as the game shows them, nothing trimmed (`extract.scene`). From the floor at the exit it follows the way's own floor outward at about 80 points; a point is covered when a surface lies 2 yalms or more over it, and the way when more than 60 % of the points with any surface are. So a gate at its start alone does not count. **In a cave the sides stay solid** (E-02; 2026-12-30): on a map with the look of a dungeon compose looks at the map's own floor up to 10 map units before the exit too (`before`), and where more than 60 % of that is covered as well, the way is open, since the same rock lies over both and nothing begins at the exit. A door of the data within 5 map units of the way is a gate, and its sides are dashed as before. A building or an upper floor inside a cave needs `data-covered="yes"`. A cave with another look (Norg, Tavnazian Safehold) needs `"no"`. Leaves and branches, the alpha-tested meshes, are no roof: a road under trees is open (241, 104; 2026-12-29). A tunnel may begin after an open stretch (249): its sides are walls up to there and dashed from there on (`begins`; `data-covered-from` on the floor in map.svg, in map units from the exit; a stretch under 4 map units does not count). A side goes on from the walls of the exit, never from the other side of the way across its mouth (104). The treads of a stair on a way fade out with it (245). `fade_treads` puts the mask on those treads alone. The stairs down in a stairwell, a way with the floor along all of its outline, stay whole (223/0; 2026-12-30): there the mask took the middle out of each tread. A way on `rm-f-paper` is a covered way anyway and keeps its `rm-s-trail` sides; one that lies mostly on drawn water is a bridge and open. `data-covered="yes"` or `"no"` on the way's floor goes before all this. The answer is kept in `<cache>/overhead.json`, and on the floor in map.svg, where a computer without the models takes it from.
- **Stairs, sixth round** (F-08). The line compose puts between two treads that lie too far apart bends where they bend, halfway between the two (`halfway`). A flight that lies wholly inside one room or building is left out (`indoor_stairs`); one that leads in or out stays. Since 2026-12-27 (Akaden) one that leads to another map of the zone stays too: compose knows it by a `context` floor without a zone line that begins within 16 px of the flight. Since 2026-12-31 one that joins the floors of two drawn levels stays as well (the way up into the chamber of 242/104).
- **Arrows drawn by hand** (E-05; `hand_arrows`). A label has one arrow. For a second exit to the same zone the decorator draws a `rm-s-leader` with a small filled triangle; compose gives it the head of all arrows.
- **Woods** (L-07; `woods.py`, `woods` in the tokens; Spalose, seventh round). The decorator draws the outline of a wood, a closed `rm-s-wood` on `decorations` with `data-tree` (`canopy`, `tree`, `conifer`, `palm`; since 2026-12-29 also `tree-jungle`, `tree-adoulin`, `tree-bare`, `bush`, `bamboo`, and since 2026-12-30 `pine`); compose takes it out and fills it (`fill`). It tries every place inside in a random order, the same each time for one map, and puts a tree where none stands nearer than half a crown across and a third down, and where the whole tree lies clear, by 4 px, of all that is drawn: floor, ways, water, lines, stairs, buildings, labels, leaders, arrows. That is read from a picture of the map, so nothing is forgotten. The middle of the crown lies in the outline. Over the last 40 px before open paper, half the depth of a small wood at most, trees stand up to a third looser and their colours are mixed with the paper; a wall, water or another wood beside it is no edge. The trees are `<use>` of eight symbols, 0.56 of the stencil's size on 123: 750 trees, and `map.svg` is no larger than with 147 single ones. For the label tools the outline is no line, as the trees make way. A kind with `variants` in the tokens is filled with each of them, the largest first, and `spacing_of` gives a kind a spacing of its own (2026-12-29).
- **Crystal chains** (L-06; `chains.py`; Akaden, 2026-12-29). The long white wavy ridges of crystal, such as those of Qufim Island, look like a chain of links that melt together. The decorator draws the middle of the ridge as an open line on `decorations` with `data-chain="crystal-chain"`; compose lays the stencils `crystal-chain-1` (large) and `-2` (small) on it in turn, each turned along its piece of the line, with a large one at both ends. All links of a chain are stretched or shortened alike so that they fit its length; their height changes less (`STOUT`). A line of up to about 50 px gets one link. They are filled and lie over the walls. The wide bands of 105, 84 and 127 are shapes, not chains. `compose.json` says how many (`chains`).
- **What stands lower lies in front** (L-07; `woods.stand`). compose puts all trees, palms, tufts, rocks, hills, mountains, towers, huts and crystals, the woods' trees among them, into `decorations.gen.stencils.standing`, in the order of their feet, whatever the order in `decor.svg`.
- **Tiny holes** (W-01; `joints.thinner`). A closed natural line of up to 16 px, the outline of a tree trunk say, is about 1.75 px wide (`wobble.tiny_px`, `tiny_width_px`). On 123 such holes were 5 px across and nearly all ink. On the maps drawn so far the next larger ones are 20 px.
- **The floor of a room** (R-01, F-02; `room_floors`; 2026-12-24). The cartographer draws a room's outline only, open at its doors, so nothing gave it a floor, and rooms with no street floor under them were bare paper. compose lays `rm-f-floor_built` inside the outline, doors shut (`room_shut`), and 4 px on through each door to the floor outside. It is `<id>.floor`, first in the lowest `terrain.gen.walkable-L<k>`, so all drawn floor lies over it. A room of which the drawn floor leaves no more than 5 % bare gets none. It has no height tone, like every room. `compose.json` says how many (`room_floors`).
- **Gold buildings** (R-06; `rooms_under_gold`; Spalose, 2026-12-23, for now). A building the game map fills with gold is one shape of the decorator on `landmarks`, with `rm-f-building` and `rm-s-building`, also where people go in. It lies over floor, walls, rooms and stairs. compose leaves out a room more than half under such a shape, and names it in `compose.json`, so a map drawn before needs a decorator round only. Gold with no outline of its own is the fill of a room, as in older decor, and leaves it. `svgq decor-check` does not name such a shape where it lies on a wall.
- **The open sea** (S-05; `fills.water.sea`). Water that comes within 4 px of the square edge of the map is sea. compose fades it over 160 px at that edge, and away from the coast: full up to 40 px from it, gone at about ~~300~~ 380 px (`near_px`, `far_px`; Spalose, 2026-12-25, wider and uneven 2026-12-26). Until then it went by the distance from the floor, from 150 px to 1,100 px and down to 35 %. The coast is the floor and every drawn line inside the grid that the sea touches, islets too; a line on the outer line of the grid only ends the picture and counts for nothing. The distance is evened out over 16 px, so that no crease shows halfway between two coasts. A sea that stops at the outer line of the grid, as in older decor, has this fade as well. Both fades multiply. Rivers have neither (`sea_share`): open sea is only water in which a circle of `open_px` (300 px) in radius fits with no land in it, and which goes on over the outer line of the grid with that width. So the Dalha River (236, up to 216 px from its banks) and the Blackash River (235, 240 px) keep their colour out to the edge, and so does a lake that a river joins to the edge; the narrowest sea of the finished maps has 437 px (116). Up a river that flows into the sea, and in a narrow bay, both fades fall to nothing over `open_px` of water. A small piece at the edge that is wider than deep is the end of a sea (103). Where its shore stops short of that edge, sea and coast run out together over about 160 px (`end_px`): the blurred share of the open side decides, not the distance, so the end of a coast has no pale bow round it (248). An open edge up to 320 px long is a gap in a shore and fades over 64 px, unless it runs off the grid (103's small sea). The coast's end has the same mask and tapers. The masks carry a fine even grain (`dithered`), without which so long a fade shows rings. Other water fades at its open ends as before (section 23), and so does a sea that stops short of the edge, as in older decor.
- **The sea's outer edge, its names and its bays** (S-05; `sea_fade`; Spalose, 2026-12-26: the fade must not look like an outer glow).
  - **Uneven**: the distance counts up to 40 % more or less (`uneven`) from place to place, in patches some 420 px wide (`wave_px`), the same for a map each time. The farther out, the more the distance is evened out, over up to 70 px (`round_px`), so that the edge does not repeat each corner of the coast.
  - **Names**: a label that stands on open sea for more than half has water of its own, whatever its type. It is full 30 px round the letters (`name_px`) and gone at about 260 px (`name_far_px`), and the shape runs on to the nearest point of the coast. With the coast's wash it is one shape: the paper that both leave is multiplied. So the fade is made after the labels are drawn.
  - **Bays**: a bay with coast nearly all round keeps its full colour, but for the fade at the square edge (`enclosed`). From up to 600 places on its water compose looks out in 72 directions as far as the grid's outer line, and takes the widest run without land. In a bay it is at most 120 degrees (`bay_gap_deg`) for half of the places. On the finished maps the middle value is 112 for Port Windurst (240), 132 and 140 for the two harbours of Whitegate (50), 164 for Valkurm Dunes (103) and 170 or more for the rest, so only 240 is one.
- **Where the names of water stand** (N-06, N-14; `waternames.py`; Spalose, 2026-12-26). `zones/water-names.json` has the middle, the line breaks and the type of 95 names on 57 maps, measured by hand on the older maps of Remapster to about 6 px. Those maps themselves stay unseen by every role. The decorator, and no other role, gets those of its map as `water-names.json`, as a suggestion: nothing checks them and nothing stops without them. An alternate stored as a patch gets none, as its names are its original's. Dungeons and ships were not measured.
- **Holes** (W-11; `place_holes`; Spalose, 2026-12-25). A closed wall line with `data-hole="1"` in the cartographer's drawing is the outline of a hole people can drop through. compose fills it: the plain colour of the floor round it in `terrain.gen.holes`, over it ~~the ledge's shadow at full strength (`shading.drops.colour`)~~ a darker shade of its own (`shading.hole.colour`; Spalose, 2026-12-26) in `shading.gen.holes`. The fill ends in the middle of the line as it is drawn, sway and rounded corners included, so no gap shows, and it lies over tones, edges and shadows. `compose.json` counts them (`holes`). `hole_problems` there, and a warning under compose's line, name each mark that does not work: an outline that is not closed, with its two ends (it is filled up to a straight line between them, which leaves a gap), and a mark on a group, on a line that is no wall such as `water_edge`, or outside `walls` (nothing is filled). It stops nothing. Nothing else marks a hole: a closed line round rock looks the same in the data. A finished map gets the fill once its cartographer has set the mark.
- **Pits** (W-12; `place_holes`; Spalose, 2026-12-26). `data-pit="1"` in place of `data-hole` marks an open shaft or pit nobody can walk on. compose lays `rm-f-pit` over the plain floor colour in `terrain.gen.holes`, and white in `shading.gen.holes`, which is multiplied, so no shading darkens it. All that is said of holes holds for it, `hole_problems` too; `compose.json` counts them as `pits`. A line with both marks is a pit. A closed part inside another of the same path, a hole's too, is an island and stays free, such as a platform. No role is offered the class (`layout.SHADES`), and `rm-f-edge_glow`, which 173/1 and 173/2 fill their pits with, stays for those. **A way that ends at a pit** (`ways_into_pits`, 2026-12-31): where a way past an exit or passage has faded out and at least half of its end lies at a pit, `rm-f-pit` lies under it, so that it fades out into the shaft and not into the paper's colour (26/2). It is one shape with the pit's fill, which then stands in `terrain.gen.tone`, below the way's floor: two shapes left a line where they met. The way's floor has a fade of its own there (`rm-way-fade.floor`), which goes on to under the walls and the pit's edge; that of the walls (`rm-way-fade`) is full under a wall that stays, and with one for both a pale line was left along it. `compose.json` counts them as `ways_into_pits`.
- **Names of seas** (N-14; `labels.sea`; `line_wide`; Spalose, 2026-12-25). Labels of the type `sea` are set in Uncial Antiqua capitals of 36 px, drawn 1.7 times as wide, with 0.4 em between the letters and 64 px from line to line. The sizes were measured on the hand-drawn maps, where letters are 25 to 28 px high, about 1.65 times as wide as the font's, 15 to 34 px apart, in lines of 50 to 72 px. The colour is that of the other waters. Each letter stands in a `tspan` of its own with `dx`, not `letter-spacing`: a browser counts that after the last letter too and rsvg-convert half of it on both sides, so a centred name stood 12 px apart in the two. `svgq labels` measures each line with its real width and says when a grid line runs through one.
- **`two-way` and `geyser`** (Spalose and Akaden, 2026-12-25). `two-way`, the one-way arrow with a head at both ends, stands at climbs (E-09; Spalose, 2026-12-28). A map gets `geyser` only by a remark in its feedback, which gives place and size. Both are walked over, so `svgq reach` looks through them.
- **The coast** (S-04). Every line between land and sea, also where nobody can walk, looks like a natural wall (Spalose, fourth round, 2026-12-23). Beside the floor the cartographer draws it as `wall`; the outline of the land away from it is the decorator's, a `decoration` line, as on 111. compose takes the water that comes within 16 px of the outer line of the grid as sea: a `water_edge` wall, or a `water_edge` or `decoration` line of the decorator's groups `water` and `decorations`, that runs along it for more than half its length is drawn as a natural wall, with open ends tapered (`draw_coast`). An islet with a fill gets a line of its own over it, and `data-unreached` still halves it. No coast: where the sea is cut off or fades, ponds, rivers that end inside the map, landmarks and ships. A river that reaches the outer line of the grid is sea here, with every large part of it that only a bridge cuts off (236). **Man-made banks** in such a line stay straight, at a built wall's width, with their corners (`banks`): a side of 64 px or more that meets another at a right angle, also over a cut corner of up to 24 px, the shorter sides that go on from it at right angles, and any side of 200 px or more. The rest of the line is natural. A coast of the decorator's gets no shadow and no dark edge. **Where the land ends without water**, at a cliff say (236, north of the town), its outline is a natural wall too (fifth round; `land_edges`). A `decoration` line is one when it is no closed shape, the open outside lies along more than 60 % of it on one side, and land that the lines, the floor and the water shut in lies along more than 60 % on the other. So a line between two pieces of land, one inside the floor or one that stands alone stays a thin line.
- **Arrowheads** (E-05; `draw.arrow_head`). A chevron, 28 px long, 20 wide, with a notch of 8, at exits and on leaders that start with an arrow. The tip lies where it did; the head reaches back over the shaft. Up to 52 px, tail to tip, the head has 75 % of that size, 21 by 15 px, and grows evenly to the whole one at 80 px (`HEAD_LEAST`, `HEAD_LENGTHS`, `head_scale`; Spalose, eighth round). The six maps of that round have arrows of 36 to 134 px; the two to Yhoator Jungle are 46 and 50. One shorter than 32 px gets a still smaller head. The same goes for second arrows (`hand_arrows`). `svgq labels` names an arrowhead on a line or a text, as something to look at.
- **The red arrows' tail** is a value for each, `red_arrow.tail` (one-way) and `red_arrow.tail_two_way` in the tokens, a share of the first arrow's (Spalose, 2026-12-28 and 2026-12-29). `./mgpy tools/style/build.py --tail 0.33 --tail-two-way 0.5` sets them and draws both stencils again (`tools/style/arrows.py`). The anchors stay, so no `decor.svg` changes: a map has the new tail once it is composed again. `tools/style/fit_arrows.py` makes the arrows of a map small enough for their ways.
- **A shore where players cross** (S-04; Spalose, 2026-12-28): `data-landing` on a line of the walls. compose gives it `landing.opacity` of the wall's ink (`fade_landings`).
- **A natural wall line with a width of its own** (Akaden, 2026-12-31, for Revelation Rock on 125/0 and 218/0 alone): `data-width="2"` on a `rm-s-wall` line of the walls, in px of the 2048 px map. Its mean width is that, uneven as ever (`joints.thinner`). `data-opacity="0.75"` beside it makes the line paler. No rule of the style guide: only where a remark asks for it.
- **The one-way arrow** (E-09; stencil `one-way`). The decorator places it, anchor on the edge, and may turn it. Its light border is in the stencil, soft strokes that lighten what is under them, in a group of the class `rm-glow`. Both red arrows have it from `red_arrow.glow` in the tokens: `colour` (of the palette), `width_px`, `softness` (the share of the width that fades) and `strength` (`--glow-strength` sets it; Spalose, 2026-12-29: narrower and brighter). It grows and shrinks with the arrow. compose takes the strokes out of the arrow and lays them under every line, in `steps.gen.light` (`light_under`): they lighten the ground and take nothing from a wall or ledge beside the arrow (L-06; 68, 195/16).
- **The line an arrow crosses** fades a little within the glow, so that the arrow stands free of it (E-09; `arrowfade.py`; Spalose, 2026-12-29). `red_arrow.glow.line_fade` in the tokens says how much of the line is gone at the arrow, 0 for none; it falls off as the glow does and ends with it. Each shape of `walls.gen` that the middle of the red crosses, dashed ones and ledges too, gets a group with a mask `rm-line-fade.<n>` round it: white, with the arrow's glow in black (the symbol `rm-one-way.fade`). A wall that only passes by stays whole, also where a wing of the head lies on it, and a clip in the mask keeps a second stretch of the same line whole. A glow of its own (50) takes the line with it by its width and softness. Its strength does not count, but for 0: without strength or without width an arrow has no glow, and the line stays whole. The glow painted over the lines was tried too: it takes from the walls beside the arrow as well, and by no other share than it lightens the ground. The masks are plain shapes, so the addon's version keeps them (`vectors.py` cuts a line that also fades at an exit within its group).
- **Labels** (N-09; `labels`, `shading.label_glow`). Place, building, region, water and door have Spalose's sizes and opacities; an exit is as before. All of them are `label`, the dark brown: a proposal, as region, water and door in `label_light` are hard to read at 50 to 60 %. compose looks at what lies under each text (`tinted_labels`: the picture without lines, symbols and labels; a pixel more than 3 levels of luminance below the paper is darker, gold never). Mostly paper, something lighter (laid floor, a road, high ground) or gold: the text goes to `labels.text`, over the leaders, and under it a copy, spread by 1.95 px and blurred over 3.9 (3 and 6 until Spalose's eighth round: now 35 % narrower and as strong beside the letters), in the paper's colour, at 52 %, that lightens what it lies on (`mix-blend-mode: screen`). Mostly something darker, that is natural ground, water, low floor or a shadow: it goes to `labels.on-tint` and into the mask of `halo`, with no glow.
- **Lines.** Natural walls (`wall`) and coasts are 2.25 to 3 px wide at every point but tapered ends, measured square to the line; the noise is clamped (`wobble.width_min_px`, `width_max_px`). Their corners are rounded: the drawn line is evened out over 2 px (`wobble.corner_px`), then shifted sideways by 0.6 px over about 48 px, half as far and half as often as until the fifth round. The middle of the line stays within about 1.5 px of the drawn one, and the line covers the drawn one, and so the edge of the floor and the sea, but for hairs of a quarter px at jogs smaller than 2 px (under 1 of 11,365 px on 111). Built walls keep their corners. Outlines of rooms (`room`) and buildings are ink like the walls, 2.5 px. `detail`, brown and 2 px, stays for fine lines; an older drawing's `rm-s-detail` among the interiors is drawn as `room`.
- **The grid** (fifth round). The layer `grid` is the last one, over labels and symbols, and multiplies (`layers`, `mix-blend-mode`). `grid_shade` is chosen so that a line on the paper is as light as before; on water, ground and gold it is a darker shade of them. rsvg-convert and browsers draw it the same.
- **Slopes** (H-03; class `slope`, layer `slopes`). The cartographer draws the line: an arch north of a round hillock, where its shading ends. Long slopes have none, whichever way they fall (Spalose, third round, 2026-12-23). It is no wall: no shadow, it splits no tone and blocks no way. compose puts it in `steps.gen.slopes` as one filled brush stroke, narrowing over a third of its length at each end (`taper_share`). agent-out refuses the class on another layer, and another class on this one.
- **Paper round symbols** (L-06; `halo`). One mask, the silhouettes of the symbols in `halo.stencils` and of the labels on darker ground, spread by 5 px and blurred, takes at most half away (`strength`). It lies on the floor of every level, the water, the tones and shadows on them, and the decorator's fills in `halo.fills`; a filled shape with a line is split for it, so that the line stays whole. Landmarks keep their gold.
- **The exit to the Residential Area** (E-07). Its arrow is in the label's blue, with a head at most 0.8 times as large, and at most 48 px long. compose shortens it (`draw.HOME_ARROW`); the setup writes the usual length, so finished maps' setups stay up to date.
- **Brush strokes** (L-08). `mountain` and `hill` are filled strokes that run out to points, and end at different heights.

**Still proposals.** The dark brown of region, water and door labels (N-09, `labels`). And H-01: in the open, lower floor is no darker than the main floor, `shading.height.darker.field` 0 (1 is as in cities). Spalose's word is that it never gets as dark as water, which the limit of section 23 ensures at any value.

**Numbers chosen by eye.** Spalose confirmed the other rules on 2026-12-23. These values are ours, each one place in `tokens.json`:

| what | value |
|---|---|
| in a narrow way the ground's edge takes at most a quarter of the width | `ground_edge.way_share` |
| how long the taper is | `taper` |
| the colour of roads | `palette.road` |
| how round the corners of natural walls are | `wobble.corner_px` |
| how strong the glow of labels is | `shading.label_glow` |
| how wide the paper round symbols is | `halo` |
| how far and how much the sea fades | `fills.water.sea` |

Water in a city now has the sea's stronger colour, so H-05's limit (section 23) lets the tone go further on laid floor than before. On natural ground it is reckoned with the ground's darkest colour, `floor_edge`, so there it goes less far. The limit does not count the shadow at drops, which comes on top.

**Finished maps stay as they are** (Akaden, 2026-12-23): no recolouring, a map changes when it is drawn again.

- Nothing composes a finished map by itself, and `mg stale` and the review loop look only at the map's own files. So no `map.svg` in `zones/` changes for this.
- Only `ximap` marks a map as made by older compose code. The commits of this change have the line `Mapgen-Output: new look, for maps drawn from now on` (`made.NEW_LOOK`), and `ximap` leaves such commits out for `map.svg`. Unlike `Mapgen-Output: unchanged` (section 35) it does not say that the output is the same, and it says nothing for the data stages. Write it only when the editors want finished maps left alone. The pull request must be merged with its commits, not squashed.
- Whoever composes a finished map again, for a corrected label for instance, gets the whole new look. A map has one look, never a mix. A later commit to compose without the line marks all maps again, as before.

## 40. Where lines meet: `joints.py`

Added 2026-12-23, after Spalose's fifth round: a line that meets another ends inside it. Nothing pokes out on the far side at any angle, and no notch or gap stays. That holds for built, natural and room lines, ledges, coasts, buildings and every mix of them, whatever their widths. No role draws it: `compose.drawn_lines` hands every line in ink to `joints.plan`, after natural ones are rounded and shifted, and draws what comes back.

1. **What is a little short or long.** An end that points at the side of another line from up to 6.4 px (`REACH`) goes on to it; one that comes out up to 4 px beyond it (`PAST`) is cut. Any end within 2.4 px (`CLOSE`) of a line, or with less than 1 px of paper before it (`SLIT`), is brought to it.
2. **Openings stay open.** Two ends are joined only within 2.4 px, and not when they look at each other. An end that points at another line near that line's own end (`MOUTH`, 4.8 px) stays: that is the mouth of a tunnel. A short piece beside a door is not cut (`DOOR`). Lines that cross at less than 15 degrees run along one another and do not meet.
3. **How an end is drawn.** On another line's middle, or as far before that as it is wider, with a round end no wider than that line. Ends that meet at one point get one round joint and the same width there; two straight lines of one class get a corner like the bend of one line. A straight line is made longer or shorter, never turned. Ends beside a door stay square, open ends taper as before (section 39).

`joints.faults` checks a finished `map.svg` on its own, from the ink of its lines alone: `./mgpy -m tools.mapgen.joints zones/236/0/map.svg` names each end that pokes out (`poke`), stops short (`gap`) or leaves a corner without ink (`notch`). Where a room's line lies on a wall at a door it can name a jamb that is right.

## 41. The vector versions and the addon's files: `vectors.py`, `addon.py`

Added 2026-12-24. Akaden wants the addon to draw the maps from their SVG on the player's computer, sharp at every zoom. What makes that slow is not the lines but what compose puts in as a picture, a mask or a blur: the shades of the ground, the fades of water and of the ways past exits, the paper round symbols, the soft edges of roads. So compose writes each of those a second time, as plain shapes.

**In `map.svg`.** The shapes are a group `<id>.vec` with `data-for="addon"` and `display="none"`, right after what they stand for, which has `data-for="png"` and is otherwise untouched. No renderer draws a hidden group, so the picture of the map does not change. `<rm:mapgen vectors="1">` says that the map has them. Previews have none.

1. **From compose's own values.** `vectors.add` gets the shades before they are rounded to 8 bits and get their grain. Nothing is traced from a picture.
2. **Bands side by side.** A shade is cut into bands of one opacity, about 2 levels of 255 apart (`STEP`), and a pixel lies in one band only. Bands on top of each other were tried first: each rounds to 8 bits, and together they gave the map a tint. The edge between two bands is simplified as one (`coverage_simplify`, 1.6 px), so no gap opens there.
3. **Fades.** Water that fades out, and the paper round symbols on the ground, are bands of paper on top. Walls, coasts and fills that fade are cut into 16 steps (`FADE`) themselves, because something else may lie under them. These shapes go on past the grid, where the line in `map.svg` ends (section 44). What a shape covers goes by its own fill rule (`svgread.area_of`): a closed natural wall is two edges that run opposite ways round, and its inside stays free. Until 2026-12-31 it was full of ink where a fade cut the wall (26/2, 79/2).
4. **What an editor hid** gets no shapes, and what an editor drew in `.art` is never cut or marked.

`mg compose-addon <map or map.svg> [--out DIR]` makes the addon's two files, by default in `addon/` of the work root. It needs only `map.svg`: no game data, cache or run. Nothing of it is committed. What it leaves out because the addon draws it itself, such as the title and the paper, is in `assets/targets/addon.json` (section 56).

- **`<zone>-<id>.svg`**: the map with the shapes in place of the pictures, without its labels, leaders, metadata, and whatever nothing uses. The arrows of the exits stay, as they show a direction on the map, and so does all `.art`.
- **`<zone>-<id>.json`**: what the addon draws itself, upright however the map is turned.
  - `labels`: each with its lines and their places, `anchor`, `rotate`, `wide` (how much wider than its font it is drawn, for the names of seas), `opacity`, `style` (font, size, colour), `colour` (the name of that colour, as below) and `on_tint`: whether paper goes round it (N-09) or a glow. That paper is not in the SVG.
  - `leaders`: the label it belongs to, its points from the place to the label, colour, width, opacity, and the mark at its start. A line the decorator drew by hand as a leader is an ordinary line and stays in the SVG.
  - `scale`, `off_x`, `off_y`: a position in the game falls on `u = scale * x - off_x`, `v = -scale * n - off_y`, in map units, of which the map has 512 (`size`). They come from the map's own metadata. Which height belongs to which map of a zone is not in `map.svg` but in `frame.json`.
- **Names of colours** (2026-12-26). A theme of the addon can give the maps other colours. So each shape gets one more class for its fill and for its line, `fill-water` or `stroke-wall`, and one that is a mix gets all its parts: `fill-ground-ground_edge-40`. What a theme can leave out has `is-tree`, `is-rock` or `is-mountain`, also the paper round it. The look stays the same: these classes have no rules. The net of the `mesh-edge` stencils has colours that are mixes of a road, a rock and a mountain, so that no theme needs new names for them. `colour_names.py` has the names and how they come about, and the command says which colours have none.
- **`format`** in the JSON and `data-format` on the SVG are one number (`addon.FORMAT`). It goes up when the addon has to read the files another way, so an older addon can refuse them.

It stops with a message, and makes the other maps, when a map was composed before it had vector versions (compose it again), when a picture or a filter is left (one that somebody put into an `.art` layer, say), and when something points at an id that is not there.

**What the addon shows live** (2026-12-27, asked for by Akaden). A ship that comes and goes lies at its dock on the finished map, and the addon draws it where it is in the game. So it has a mark, `data-live="ship"`, on its `<use>` in `decor.svg`.
- The stencils `ship-airship`, `ship-ferry` and `ship-manaclipper` have `live` in `tokens.json`, and `yalms`, the side of their picture in the game. `size_px` is that size on the maps they are for: 3.2 px a yalm in the cities, 0.8 in Bibiki Bay. The middle of the picture is the point that the game gives for the ship, the bow is up.
- compose makes the map as if they were not there (`take_live`), and then lays them over all else that the decorator drew, in `decorations.gen.live`. So the fade of the sea, the paper round what stands in the water and the coast are the same with and without a ship, and the addon's map has no gap where one was.
- `compose-addon` leaves out whatever has the mark, in every theme (`ships` in section 56, `addon.without_live`). Its two files are the same as those of a map without the ship, to the byte (`test_live.py`). An addon that knows no ships shows none.
- The map editor lists the three as stencils, gives a new one its mark and refuses a ship without it. `svgq.py decor-check` names one without it to the decorator and the reviewer. `reach` does not take a ship for a wall.
- The addon's own pictures of them are made from the same stencils: `python -m tools.addon.ships` ([`tools/addon/README.md`](../../tools/addon/README.md)). So Spalose draws each ship once.

**The nation's banner** (2026-12-29, asked for by Akaden; style guide N-16). "The Kingdom of San d'Oria" with its crest, and the same for Bastok and Windurst, on the nine maps that have it in the hand-drawn set. Jeuno, Aht Urhgan, Adoulin and Tavnazia have theirs on the ten outdoor maps next to them (asked for by Spalose), which no hand-drawn map has.
- The stencils `banner-sandoria`, `banner-bastok` and `banner-windurst` hold the words too, in the classes `rm-t-nation_of` and `rm-t-nation`, so that Spalose draws each banner in one file. Their crests are redrawn as vectors after the hand-drawn ones. `banner-jeuno`, `banner-ahturhgan`, `banner-adoulin` and `banner-tavnazia` are our own drawings after what the flags in the game show.
- The decorator puts it in `decor.svg` as a `<use>`. `svgq.py banner` (`agent/svgbanner.py`) knows the maps and says where it fits, at 100, 80 or 70 % of its size, and whether one that is there covers something. Nothing asks for a banner: a map without one is complete. An alternate takes the banner over from its original; where the rule gives it none (84 and 98, for example), the command says to take it out. Only Jeuno's may stand on the open sea (`ON_SEA`): of a water that reaches the edge of the grid, only the shore is in its way.
- An editor places one in the map editor as any stencil: a `<use>` with `x`, `y`, `width` and `height` in px, no `transform`, and `data-by-hand="1"`. compose draws it where it is and `byhand.keep_decor` puts it back after a run. `svgq.py banner` calls it OK on any map, at any size and place.
- compose takes it out of the decor (`take_banner`), makes the map as if it were not there, and lays it on last, in `ornaments.gen.banner`. `compose.json` counts it as `banner`. The title and the compass look for their places round it (`title.obstacles`).
- **It glows as a label does** (Spalose, 2026-12-30), words and crest: on plain paper the light of `shading.label_glow` under it (`place_banner`, the filter of the labels), on darker ground such as the sea the paper through `rm-halo` (`halo`). A label has the one or the other; a banner is so large that the sea may end under it, so it has each where its ground is (`banner_ground`). Tavnazia's is worn: a mask in its stencil, a small picture of noise, takes from words and crest alike. Its glow is that of the whole shape, seen through the same mask, so it fades where the banner does.
- `compose-addon` leaves the banner out (`banner` in section 56), so its files are the same with and without the banner (`test_banner.py`). Its definitions go too, before `compose-addon` looks for pictures (`addon.without_idle`): the wear of Tavnazia's is one.

**compose checks it at once** (2026-12-24, asked for by Akaden). After each `map.svg` that is not a preview, `compose` runs the same code (`addon.build`) on it and saves none of what it makes. A problem is a warning: a line under compose's own in `mg compose` and `mg run`, and `addon_problem` in `compose.json` (null for a good map). `map.svg` is written and compose succeeds, as with `contract_missing`: a failed compose sends the roles round again (section 22.7), and none of them can take a picture out of an `.art` layer. `mg compose-addon` still checks for itself, because `map.svg` can be edited by hand after compose.

The tools that read `map.svg` skip the hidden groups: `svgq`, `joints.faults`, the `roles` picture, the watch page, and the reviewer's copy with everything made from it (`sandbox.without_hand_work`). A new tool that looks at the shapes calls `vectors.without` first.

**Finished maps** have no vector versions until they are composed again, and are not out of date for it (`made.NEW_LOOK`, section 39). `map.svg` grows by about 30%.

## 42. Fewer tokens for the roles' tools

Asked for by Akaden after the benchmark of 2026-12-23. Nothing is refused, and every full output stays in reach.

**Long outputs.** What svgq, measure and `mg extract meshes`, `probe`, `rooms`, `floors` and `hidden` print to a session is cut when it has over 8,000 characters: its first lines up to 5,000 characters, a line that says how many lines and characters are left out, and its last line, the totals. All of it is in the sandbox's `scratch/full/<command>-<hash>.txt`, under the command it is from; each text has its own file. Only what the session itself reads is cut: the file Claude Code keeps a command's output in, known by its path, or a console (`ximap.read_by_a_role`). An output that goes into a pipe or any other file is whole, also where the system does not tell the path, and so is `--json`, a table (`measure grid`, `profile`), `cover`, whose verdict comes last, what is asked for by id (`svgq show`, `path`) and everything outside a sandbox (`ximap.short_output`). `svgq finish` prints the details only of the checks that found something, the first 1,500 characters of each, with the command for the rest; of a clear `reach` it still names what is meant and what to look at. Reports begin with what is wrong: `doors` with the doors that are not open, `reach` with its problems, `traced list` with the lines nothing is drawn along, the longest first.

**Helps.** `svgq -h` and `measure -h` have a line a command. `svgq COMMAND -h` says how that one works, `svgq help` everything.

**The finished ink.** `svgq reach` also looks at the finished map for ways the ink closes, because a wall drawn as a thin line is inked 2 to 5 px wide: on 126, 121 and 248 it said OK where a way was shut on the map. Closed by walls or a building, a way is a problem, however wide it is; floor shut off in several places is one problem. A building that closes more than 20 px and shuts off less than 5,000 px² is not: on 241 and 235 that was the inside of a tower, a court, or the strip between a platform and the shore. It is named further down. Closed only by something drawn on the floor, and up to 20 px wide, it is named to look at. What people can walk round (a tree against a wall in a field, a fountain, a hut) closes nothing: the look for another way goes round the whole thing. The floor inside a building's outline is no floor of its own, unless the drawing has walls round it with an opening, as Delkfutt's Tower on 126; a hut open at both ends (249) is none. A gap of 4 px or less is never a problem, nor is floor under 400 px² that is cut off: both are named in a line of their own, or counted. Where such a gap is the only way to 400 px² or more, it is named to look at, and `svgq finish` shows it. It takes `preview/map.svg` when that is newer than the drawing, else the `map.svg` beside it, else the width each line gets.

**The flood** goes up, down and sideways from raster cell to raster cell, not from corner to corner: a thin slanted line has pinholes there. On 110 a ledge that met both walls shut a basin with an exit in it, and reach called the exit reachable. A ledge blocks both ways. Where one shuts off an exit's floor or an island, reach names it and says by the height maps which way people could drop there (`ledges_between`). It stays a problem even where one can drop towards the exit, or the fault of 110 would pass; a drop that is meant is marked.

**Time.** `svgq finish` waits for its slowest part, `measure drops`. That sorts no whole pictures any more and makes the walked floor beside the first layer.

**Meant.** An entry of `handoff.json` may have `"meant": true` beside an `applies_to` with a `box` or a `feature`. What reach finds there is then listed as meant, with the entry's id, and does not count in its verdict. Only `true` counts: agent-out says so of anything else, and takes the entry as not meant. The brief and `round.json` pass the mark on.

**A map that does not exist.** `mg run`, `wait`, `next`, `setup`, `fresh` and `review` say so at once, with the maps the zone has, before anything is made for it.

## 43. The title: `title.py`, `levels.py`

Added 2026-12-24. Akaden wants the title of the hand-drawn maps on the generated ones: a scroll with the zone's name, the map's number as plain lettering under it, and the levels of the zone as a column of diamonds to its right. The three are one group with one place.

**A step of its own.** `mg title <map or zone>` finds the place and writes the map's `title.json`; compose reads that file and draws, and looks for no place itself. A run takes the step each time just before it composes the finished map, so the place follows the drawing and the labels. When the step fails, the run says so in a line and composes with the `title.json` there is. A map without that file has no title, and its `map.svg` has the same bytes as before. `mg compose` alone runs no title step.

**The place.** `obstacles` collects everything drawn and written: floor, walls, ways past the exits, landmarks, symbols, labels with their leaders and arrows, and the shore of water. A title may lie on open water, not across a coast. It keeps 16 px from all of it (`MARGIN`), and as much from the edge of the grid (`FIELD`), because the strip outside the grid is for the letters of the columns and rows. The first free place counts, in this order:

1. top middle, top left, top right, bottom middle, bottom left, bottom right (`PLACES`);
2. anywhere along the top edge, else along the bottom edge, at most 128 px from the edge, first where no line of the grid runs through the name, then as near the middle as it can be (`along_edges`);
3. both again with the whole title at 80 percent, then at 70 (`SIZES`; decided by the coordinator, 2026-12-24).

Then there is no title, and `title.json` says why. Of the 80 maps finished on 2026-12-24, 66 have it at the top middle and 14 at another place. Five of the 14 are smaller: 91/0, 110/0, 235/0 and 239/0 at 80 percent, 116/0 at 70.

**`title.json`** has what the step found under `generated`, and nothing but what the title is drawn by: `title`, `line`, `place`, `at`, `align`, `size`. `by_hand` is the editors': any of these and `hidden`. It goes first in the step and in compose, and the step never changes it. A place by hand is taken also over something, and the step says so. When the file has a mistake in it, the step says what it is, and compose warns and draws no title. It sends no role round again, since none can mend that file. The names that differ on the hand-drawn maps, such as Delkfutt's Tower, are for `by_hand`. The file is not `ornaments.json`, because that one is the map's whole list of exits for compose, setup and the sandboxes.

**The scroll** is `assets/ornaments/title.svg`, in px of the 2048 px map, for Inkscape. Its ids are what compose goes by, and the file says what each is for. The left end is drawn as it is and mirrored for the right one. Only the middle is stretched, and it holds nothing but level lines, so every line keeps its width. The name is in Crimson Pro 400, thinner than the labels: of the weights 600, 500, 450 and 400 it comes nearest to the hand-drawn scrolls (Akaden, 2026-12-24). Its width is the sum of the font's own letter widths and the letter spacing. The middle is at least 180 px, so that "Norg" has a scroll too, and a name too long for the map gets none.

**The map line** is there in zones with several maps to draw: "Map #1", by the number players see (section 51; Remapster's until 2026-12-28), and "Map #1 - First Floor" where the map has a name of its own in `zone.json`. A map without a number has no line. compose takes the line from `zone.json` again, unless one is in `by_hand`, so a new number needs compose alone; where a map gets its first line, let the title's step look for a place too.

**The levels.** A level is a storey, not a map, and 0 is the lowest. Each map has its `level` on its line in `zones/<zone>/zone.json`, so a person sees all maps of a zone side by side. That is the only place: `title.json` has no copy, and the step and compose read `zone.json`.

To correct one: `mg levels 9/2 9/6 --set 2`, then `mg title` and `mg compose` for the maps it names. The command writes the number with `"level_by_hand": true`, which an editor can also type into the file. No tool changes a level with that mark. `mg levels 9/2 --auto` takes it off.

`mg levels [<zone> ...]` works all the others out from the median height of each map's floor and prints them with the heights, as a table. The title's step does the same for its zone, so nobody has to call it. It always gives its best guess (`levels.propose`):

- When no map lies over another, all are on level 0, whatever the heights. Maps that share less than 5% of their ground only meet at a stair.
- Else a map less than 6 yalm above the lowest one of a level (`NEAR`) is on that level too, and a higher one begins the next.
- Round the levels set by hand: a map within 4 yalm of such a one in height goes to its level with it, and the others are numbered to fit between them. So to part two maps of a close call, raise the higher one. To part maps of one height, set each of them.
- It prints the close calls, and holds nothing back for them: a height between 4 and 8 yalm, two maps over each other on one level, a map that is the higher one on the whole but lies under the other, an overlap near the 5%, a level with no map on it, and each number it changed.

**A partly finished zone.** A map without height maps has no level, unless an editor set one. The floor indicator is there once every map to draw has a level, and in a zone with more levels than one.

**When a level changes**, other maps of the zone may show an old column. compose writes what the title shows into `map.svg` (`<rm:mapgen level="1/5">`), and `levels.late` compares that with `zone.json`. `mg title`, `mg levels` and a run name the finished maps that need `mg title` and `mg compose`; `mg stale` and `ximap` say it of their map. A mistake in a level stops none of them: compose warns and leaves the indicator out. A new level is no reason for a new run or review. A run commits `zone.json` with the map when nothing but levels changed in it, and else says that it is left to commit.

**Finished maps** get a title with `mg title <map>` (or `--finished`) and `mg compose <map>`, then `mg picture <map>`; commit `title.json`, `map.svg` and the picture. The title alone does not make them out of date, the letters of section 44 do.

**The addon** shows the zone's name in its header, so `compose-addon` leaves the title out. `gone` does not compare that layer.

## 44. The letters of the grid: `draw.grid_letters`

Added 2026-12-24. Changed 2026-12-25: darker, as on the hand-drawn maps. Akaden wants the letters of the columns and the numbers of the rows on the generated maps, as on the game's own, and the ruler between them and the grid. compose draws them on every map, with or without a title, into the group `grid.letters` of the layer `grid`. No map has anything about them in its JSON.

- **Where.** A to O at the top and the bottom, 1 to 15 at the left and the right. Each is in the middle of its cell along the edge. Between the ruler and the edge of the map are 48 px. The numbers stand 4 px nearer to the ruler than the middle of them, and the letters 1.5 px (`labels.grid.in_px`): on the hand-drawn sheet they stand 5 px nearer, and so they keep off the torn edge (section 49). (H-8) is column H, row 8, as everywhere else in mapgen and in the addon.
- **How large.** Capitals of 24 px, as high as on the game's maps, in Crimson Pro 500 (`labels.grid` in the tokens). The letters are drawn 1.18 times as wide, as on the hand-drawn sheet. The numbers are not: there they are as wide as the font's, 18 px, and 31 px with two digits.
- **The ruler.** 16 px wide, right outside the grid on all four sides, with a line on its outer edge. The first half of each cell is dark, and the second half is left as it is. The corners are empty.
- **The lines.** The lines between the cells go on through the ruler and the margin to the edge of the map, so each letter stands in a box. They, the ruler's lines and the outer line of the grid have the same colour. The grid's lines on the map stay as pale as Spalose wants them (`grid_shade`).
- **Colours.** Measured on the hand-drawn sheet and chosen by Akaden (2026-12-24). On the finished paper the letters are #4e1904, the dark half cells #a4814c and the lines #a26d4a. The layer `grid` multiplies over what is there, so the tokens `margin`, `ruler` and `ruler_line` are lighter: #541f07, #b4a38f and #b0888a. The contrast of a letter with the paper is about 9.7, it was 3.4. A theme changes these colours as it does the grid's (section 47).
- **What keeps off.** The title stays inside the grid (section 43), and so does the text of labels (`labels`, section 28). The sea goes on into the strip and fades there.
- **Lines end at the grid** (`compose.end_at_grid`). A wall, a coast, a decoration or a leader that goes on past the outer line of the grid is clipped at that line's outer edge, so it does not run through the ruler and the letters. Only the lines that reach more than 2 px past it get the clip (`rm-clip-grid`), so nothing changes in `map.svg` for the other maps. A line that already has a clip gets this one through a group round it: librsvg 2.58.0, of Ubuntu 24.04, and 2.62.4, which `mg install` puts here, ignore a clip on a clip. `drawing.svg` and `decor.svg` stay as they are. Fills are not cut, and a shape with a fill keeps its outline all round. What an editor drew in `.art` stays too, and so does a line with a `transform`. The arrow of an exit, or one the decorator drew by hand, is not clipped, because half a head looks broken: its tip goes back to the line (`draw.past_grid`), and the arrow gets shorter for it.
- **The addon** draws letters of its own at the edges of its window, so `compose-addon` leaves `grid.letters` out. Its grid goes on past the 15 cells, with no ruler around them, so there a line goes on to the edge of the map with the sea it bounds: `compose-addon` takes the clip off again (`addon.whole_lines`), and the hidden shapes of section 41 are never cut. An arrow is shortened in both.

**The picture** of a map with letters (`picture`, section 21) shows the whole map. Cropped to the drawing as before, it would lose them.

A map composed before this has no letters until it is composed again. The commit has no `Mapgen-Output` line, so `ximap` calls those maps out of date.

## 45. The compass: `compass.py`

Added 2026-12-24. Akaden wants the compass rose of the hand-drawn maps on the generated ones. It works as the title does (section 43), with the same code for finding free room.

**A step of its own.** `mg compass <map or zone>` (or `--finished`) finds the place and writes the map's `compass.json`; compose reads that file and draws, and looks for no place itself. A run takes the step each time just before it composes the finished map, after the title's. The title never moves for the compass. `mg title` places the compass again on a map that has one. A map without the file has no compass, and its `map.svg` has the same bytes as before.

**The place.** The compass keeps off everything the title keeps off, and off the title with its floor indicator, by the same 16 px (`title.obstacles`, `title.free`). The room it needs is the page of its file, 384 x 436 px. The first free place counts:

1. bottom right, bottom left, top left, top right (`PLACES`). The middle of the circle is on a crossing of the grid, two cells from the outer line, so that the grid's lines run through its points. The hand-drawn maps have it so. 302 of 375 have it at the bottom right and 68 at the bottom left;
2. the same four, each as far into the corner as it may stand (`far bottom right`);
3. both again at 80, 70 and 60 percent (`SIZES`).

Then there is no compass, and `compass.json` says why.

**Zones without one.** The hand-drawn maps of Promyvion, Apollyon and Walk of Echoes have no compass, and mapgen follows them (Akaden, 2026-12-24). `WITHOUT` in `compass.py` is the list of these zones. The step gives their maps none, and `compass.json` says why. Something under `by_hand` brings it back for a map: a place, a size, or only `"hidden": false`. Run `mg compass` after writing it, since the step finds what is left open. The cloisters are not on the list, though their hand-drawn maps have none either: those are unfinished, and Akaden wants a compass there. After a change of the list, run `mg compass`, `mg compose` and `mg picture` for the maps of the zone.

**The finished maps.** Of the 80 maps finished on 2026-12-24, 66 have it at the usual place and 14 at another one. Five of the 14 are smaller: 91/0, 116/0 and 231/0 at 80 percent, 50/0 at 70, 240/0 at 60. None is without one.

**`compass.json`** has what the step found under `generated`: `place`, `at` (the middle of the circle, px of the 2048 px map) and `size`. `by_hand` is the editors': any of these and `hidden`. It goes first in the step and in compose, and the step never changes it. The step finds what an editor leaves open: a place by hand without a size gets the largest size that is free there, and the full size where none is. When the file has a mistake in it, the step says what it is and goes on with the next map, and compose warns and draws no compass.

**After a title was moved by hand,** run `mg title` (or `mg compass`) before `mg compose`: compose does not look for another place. When the title now stands on the compass, compose draws both and warns.

**North is up on every map.** A map's frame only scales and moves the game's positions (`frame.project`), so no map is turned, and the compass never is.

**The shape** is `assets/ornaments/compass.svg`, in px of the 2048 px map, for Inkscape. compose goes by the ids `compass` and `ring` and by the page, and the file says what each is for. It was drawn anew after the crop in `assets/examples/ornaments/`. The light halves have no fill, so the paper or the sea shows through them.

**Finished maps** get one with `mg compass <map>`, then `mg compose <map>` and `mg picture <map>`; commit `compass.json`, `map.svg` and the picture.

**The addon** has a north mark of its own and can turn the map, so `compose-addon` leaves the compass out.

## 46. Alternates: `alternate.py`, `svgpatch.py`, `differs.py`, `late.py`, `merge.py`

Added 2026-12-24. Jugner Forest [S] (82/0) is nearly Jugner Forest (104/0). Such a map is an alternate, and the other one its original. It is stored as its differences, as Akaden decided, so nobody draws the same walls twice.

**The mark.** An editor writes `"alternate_of": "104/0"` on the map's line in `zones/82/zone.json`, then `mg run 82` as for any map. The original must be finished on `origin/master`, have files of its own, and show the place on the same px at the same scale (`same_sheet`). A map with the mark that has a `drawing.svg` in git stays as it is.

**The files.** `alternate.patch` is a unified diff of `drawing.svg` and `decor.svg` against the original's. Its head names the git blobs of the version it was made from (`from`) and of the files it gives (`gives`). git keeps that version, so the patch always applies, also after the original changed. The two built files are not in git: the folder's `.gitignore` names them. `labels.json`, `trim.json`, `title.json`, `compass.json`, `map.svg` and the data are the alternate's own, whole.

**The fixed layout** (`svgpatch.layout`): one element to a line, attributes in one order, absolute coordinates with at most two decimals, and nothing of what Inkscape adds, nor comments. Ids and the drawing order stay. In the patch each point of a shape has its own line, so that a hunk shows the points that moved. A role's output gets this layout when mg takes it. No id may be used twice in an SVG, since Inkscape renames one of the two without a word: agent-out refuses that, for every map.

**mg never overwrites an edit without a word** (`alternate.ready`). Every command that takes a map key calls it first, and so do compose, the title's and the compass's step, taking a role's output, and each commit of a run. The folder has `.built.patch`, not in git: a copy of the patch that the files there were last built from. By it `ready` tells an edit from an older build:

| the built file | the patch | what happens |
|---|---|---|
| is missing, or as last built | changed or not | it is built |
| was edited | as last built | the edit goes into the patch |
| was edited | changed too, by a pull say | mg stops and changes nothing. `mg patch 82` keeps the edit, `mg build 82 --force` the patch; the edited file then goes to `edited-<time>/` in the run folder |
| as last built | gone, by a change of branch | the built files go too |

When `alternate.patch` is gone and git never had it, mg stops too. `mg stop` and `mg workdir` skip all this.

git itself does not know of an edit in these files until mg has run once. Three things then still delete it: removing the worktree, `git clean -x`, and a checkout of a commit that has these two files in git. After an edit in Inkscape, run `mg patch 82` and commit the patch. Hashes and layout count a CRLF as LF, so git's `autocrlf` changes nothing.

**The start** (`alternate.start`, in the first setup): an empty patch, the original's trim, and its names without its exits. A role with nothing to change is recorded as done:

- the surveyor, when the original's trim passes the check here;
- the cartographer too, when no ground and no exit differs, nor the zone's cut into maps;
- the decorator too, when no object differs either and the map has no exit.

A zone without zone lines, as the Dynamis ones, has nowhere for the flood of the walkable floor to start. An alternate then takes the original's, its doors and zone lines alike (`reach.build`). When the original has zone lines alone, the flood starts at the zone's own exits instead (`exits.json`), on the largest connected floor there: on 41/0 rocks shut off every zone line, and the flood reached the ends behind them and not the field. What lies behind such rocks then counts as reached by no path.

**The same place elsewhere in the world** (added 2026-12-31). Zone 44 has the isle of 4/2 twice. 44/2 lies as in zone 4, 44/1 lies 920 yalms east and 960 north of there, and all three maps show it on the same px. So the offsets of the two frames may differ, and `alternate.shift` gives the way from a place of the original to that of the alternate. `differs.compare` moves the original's points by it, `reach.lent_boxes` the boxes an alternate borrows. When less than half of the original's floor has ground there, it is another place, and mg refuses it as it refuses another scale.

compose varies the far edge of the open sea from map to map. `"sea_as": "4/2"` in the map's `settings.json` gives it the edge of that map's sea.

**What differs** (`differs.py`). Setup compares points of the two zones, 1 yalm apart, near the floor people walk on. A place is where one has ground, an object or an exit that the other has not within 2 yalms. Ground also differs where something solid closes it on one map alone, whatever it looks like: the rocks that shut a valley on 104/0 are drawn as plants, and the first run of 82/0 had to find that way itself. Object names would not do: the two zones build the same cliff from other meshes. The brief lists the places for every role, with the rule to change only those and the exits. Plants are only counted. What stands past an exit is not compared, as the walked floor ends there: on 82/0 the list lacked 12 posts on the way to La Vaule, and the decorator found them.

On a zone with several maps the counterpart may stand on another of them. Until 2026-12-25 the list took only the map's own cut, and called the floor of half of 99/4 gone, though the game still has it. Now it looks in the whole zone. Floor that only the cut gives one map and not the other is listed last, as ground the game has in both (`cut`). Of the original counts what its drawing shows as floor, its rooms and its shaded ways (`context`) too: the houses of 185/0 and the shops of 42/1 were listed only by their furniture before. Three squares of 4 px make a place, on a map of a small scale fewer, if they cover 45 square yalms: six rocks that close a way on 41/0 cover two at 0.8 px a yalm. Of the lists of 18 finished alternates, 6 places were false before and none after, measured against the two whole zones.

**The checks know the original** (`ofchecks.py`). `reach`, `finish`, `leaders`, `decor-check` and `measure.py drops` find on an alternate what they find on its original, which is approved. The sandbox of every role that works in px gets `original.json`: what the same checks say of the original's drawing, by the original's own data. They mark what stands in it as "the approved original has too" and count only the rest. It is made once and kept in the cache; when it cannot be made, the log says so (`original-checks-failed`), and the checks report as on any map. On every map `reach` starts at the largest floor when no exit leads in, so a map without exits is no island. The checks only report, as before.

**What an update leaves out** (`late.plan`, `dropped`). `mg patch <map> --update` lists everything of the original's change that is not in the alternate afterwards, each with its file, cell, px and why: a piece both changed, one the alternate took out, a label an editor removed here, an exit's name (each map has its own). Akaden, 2026-12-29: "We should warn for all drops so the agent can verify." The list is printed, stays in `update-<time>.md` in the run folder, and is in the brief of every role until the next update, as "Not carried over from the original"; when no brief was made between two updates, the second list has the first one's places too. Two new pieces with one id were such a case, since the alternate's own won without a word about the place: now, when they lie more than 16 px apart, the original's goes in under a free id (the next number of its kind, `wall-389`), and the list says so. When the original changes that piece later, the list names the copy. Close together they are likely one wall drawn twice, so somebody decides.

**The changes** (`differs.changes`) are the drawing, decor and names against the original's, piece by piece. A piece that the original has in the same place, to 0.75 px, and the same look is no change, whatever its id: a gate cuts a wall in two. Those more than 24 px from a listed place or an exit, and the places where nothing changed, go to the reviewer as `changes.md`. The pull request lists them too, and shows both maps.

What the list holds was tested on 14 pairs with finished originals, against signals of its own: walked floor and water that only one map has, and the highest visible thing over 3 yalms (2026-12-24). Every piece of such floor of 12 by 12 px or more touches a listed place. Where a barrier shuts off land, the list has the barrier, not the land behind it. Three things it cannot have: what lies flat in the ground, such as the iron track in the street of 87/0 that 235/0 lacks; plants; and heights that differ by less than 2 yalms.

**The first review looks at spots** (`differs.spots`; Akaden, 2026-12-24: only the changed places, and one look at the whole map). A spot is a box of at most 256 px with the listed places, the exits and the changes in it, and the open findings and new remarks. What lies close together shares one, and a long change gets several. `views/spots.json` has them, and `looked.py` counts them as it counts cells. The last one, `whole`, is the finished map beside its original, and it counts when the reviewer has read both. It is the only look at what the list may lack, so without it the run stops, however many spots were seen. Later reviews need the changed cells, as on any map.

Measured on the first reviews of the three trial maps, made again this way in a scratch folder. The costs are from the transcripts, all by one formula:

| map | spots | every cell | spots | what it found |
|---|---|---|---|---|
| 82/0 | 24 | $4.56, 39 turns | $3.85, 22 turns | 4 of the 5 findings, all of medium severity and worse; not the lines behind a palisade (low) |
| 88/0 | 27 | $4.25, 32 turns | $3.79, 20 turns | 1 of the 3, the missing watchtower; not a tower over a ramp (medium) and two that touch a rock (low), which a first try did find. New: the three open caves, and a palisade |
| 40/0 | 5 | $4.18, 34 turns | $2.83, 17 turns | not a rock line that stops short (low). New: the three ways whose exits are gone |

The rule on ways whose exits are gone was new to the second reviews. Nearly everything changed on 82 and 88, so they save little.

**When the original changes** (`late.py`, `merge.py`). Nothing breaks: the patch still builds from the version it names. `mg alternates --late` lists the alternates whose original has changed on `origin/master`. It needs git alone, so the queue can call it after a fetch. A file that was only saved in another layout is no change.

`mg patch 82 --update` brings the changes in, piece by piece: a piece that one side alone changed is as that side has it. What the original changed is then one of four things:

| `goes` | meaning |
|---|---|
| `in` | it goes in, and nobody has to look |
| `look` | it goes in, but lies within 16 px of a change of the alternate (`NEAR`), or has no place on the map, as a group or a gradient |
| `both` | both changed the piece. The alternate's own stays, and somebody decides |
| `held` | a new piece that stays out, and somebody decides: at least half of it lies where the alternate took something out (132/0 has no Crag of Holla, and the original drew its Crag anew under other ids), or it is a mark within 48 px of an exit that only the original has (the red arrows of 147/15 on 92/15). Where the alternate drew a piece of its own instead, nothing counts as taken out |

The order of the pieces, their groups, and `labels.json` without the exits are merged too. An edit that is not in the patch yet goes in first; when a pull changed the patch too, mg stops as ever. The command prints the list and keeps it in the run folder. If a file of the map is open in Inkscape, load it again after the update: saving the old one takes the changes out, and mg cannot tell that from an edit. When a version has an id twice or a piece without one, it changes nothing and says so. A `held` piece is in `decide` and in the list of what was not carried over, which the roles read in the brief. `mg q next` starts the run all the same; it waits only for what both changed. Then decide the listed pieces, and `mg run 82` goes on with the decorator, compose and a review.

`mg alternates --late --json` prints per alternate `map`, `original`, `from` and `to` (the blobs), `changed_by` (`commit`, `pr`, `title`; no `pr` when it was a pull request of another repository), `pieces` (`file`, `id`, `what`: new, gone, changed or moved, `kind`, `cell`, `box`, `goes`, `beside`), `decide` (`file`, `id`, `why`) and `pictures`: the original before and after, and the alternate before and after, with the numbers of the pieces. One that cannot be merged has `cannot` instead.

git's own three-way merge will not do: with a line for each point it was wrong without a word 16 times in 660 made-up cases. The merge by piece was never, nor in 64,000 random ones. The trim, the title and the feedback of an original are not brought over.

**The traced walls keep the ids of the alternate's own trace.** The drawing has the original's ids, and they do not all fit: 5 of 20 on 82/0, 56 of 90 on 40/0. Giving the trace the original's ids where a line lies on the same place helps little, 7 more on 82/0 and 17 on 40/0, because the drawn walls were straightened and moved. So `svgq diff --traced` compares by place, and a retrace never renames the walls of an alternate (`sandbox.remap_traced`).

## 47. The paper and the themes: `paper.py`

Added 2026-12-24. Akaden wants Spalose's old paper behind the generated maps, and the colours that the hand-drawn maps of [S], Dynamis, Abyssea, Escha and Walk of Echoes have.

**The paper sheet** is `assets/paper/sheet.webp`, Spalose's blank map without its grid, letters, ruler and outer line. It lies over everything at full strength, floors, water, title and compass too. A map times the sheet needs two pictures, since a multiplication only darkens and the sheet also has light spots: `<theme>-dark.jpg`, multiplied, and `<theme>-light.jpg`, a colour dodge. `./mgpy tools/style/paper.py` makes them from the sheet and the tokens; run it after a change of either. All maps share these files, 1.0 to 1.2 MB for each theme.

**In `map.svg`** they are two links in the layer `texture`, which is locked in Inkscape. Only the torn edge (section 49) lies over it. Inkscape and the browsers show the paper. Embedded, it would add 1.6 MB to each of 626 maps.

**Flat paper for everybody else.** librsvg does not follow a link out of the SVG's folder and says nothing of it. So `map.png`, the checks, the previews and the pictures of the roles show flat paper, which is what they need: a stain could be taken for ground. The reviewers' copy of `map.svg` has no links at all (`sandbox.without_hand_work`), and a preview never gets any. `test_paper.py` holds all this fixed, with the files in reach.

**The finished picture** (`mg picture`) has the paper: `paper.embed` puts the two files in place of the links. The grain makes a lossless picture 4.9 MB, so it is a WebP of quality 80 now, about 0.4 MB (Akaden).

**When a file is missing,** `mg compose` and `mg run` warn (`paper_problem` in `compose.json`), and `mg picture` stops and says which. It also stops at a map composed before this.

**The theme of a zone** is `"theme"` with the zone in `zones/world.json`. That file lists every zone, also those that have no `zone.json` yet. The zones are those of the old addon's `style`, and three more (Akaden): 156 is [S], 255 is Abyssea, 298 is Walk of Echoes as 279. [U] zones, Reisenjima, Legion, Provenance and Desuetia have none. An alternate (section 46) has the theme of its own zone, never the original's.

**What a theme does** (`themes` in the tokens). compose draws the map in the normal colours and changes them all at the end (`paper.recolour`), so nothing else has to know of themes, and `map.svg` needs no filter:

- `tint`: twelve numbers, a linear change of every colour. Measured on the margins of the old maps: [S] is 40% less colour and Escha 70% less, exactly, letters and lines included. Dynamis and Walk of Echoes are fitted to theirs. For Abyssea the paper is that of the inside of the old maps, which is less pink than the margins.
- `ground_step`: under the tint alone the floor of an [S] map stood out about 17% less from the paper than on a normal map (CIE Lab, mean over the floors of 82/0, 85/1, 88/0 and 91/0). So the colours of the ground go so many times farther from the paper, in the same direction (Akaden chose this). The number makes the four grounds stand as far off, on average, as on a normal map. It is large for Escha (1.47) and Abyssea (1.67), and none of their maps is finished, so look again at the first one (style guide F-09). Buildings get the tint alone, and their gold comes closer to the floor: 17.8 on a normal map, 11.9 on [S], 9.8 on Abyssea, 7.9 on Escha. Look at that too.
- What is multiplied over the map (the layers `shading` and `grid`) gets the colour that gives the same result on the changed paper.
- Masks stay, and so does what an editor drew (`.art`, layers of their own). Drawn in Inkscape, it already has the colours one saw there.
- `<rm:mapgen theme="...">` names the theme. A map without one has no such attribute.

A veil over the [U] maps, when it is built, should take the token `paper` like everything else. If compose draws it before the colours change, it gets the paper of its theme by itself.

**The addon** gets the changed colours with its files (section 41) and without the paper: `compose-addon` leaves the layer `texture` out. The paper is in the map pack once for each theme, and the addon lays it over the maps itself (`addons/remapster/README.md`, "Paper and colours of the zones").

**Finished maps** get both with `mg compose <map>` and `mg picture <map>`. `ximap` calls a map out of date when its zone has another theme now, or when `paper.py` or the tokens changed. It does not notice a new sheet: after `tools/style/paper.py`, run `mg picture` for every finished map.

## 48. Regeneration tickets: `rendered.py`, `mapqueue.py`, `regen.py`, `ticket.py`, `startnext.py`, `composenext.py`, `compare.py`

Added 2026-12-24. When something that a finished map is composed from changes on master, a GitHub issue says so: the map's **regeneration ticket** (Akaden's term). A coordinator takes some with `mg q next N`. Nothing starts a run by itself, and no ticket blocks a run or a merge.

**The kind of work** (Akaden, 2026-12-28). Each ticket says how much work its map needs:

| kind | what is done | label |
|---|---|---|
| `compose-only` | compose and the picture. No role works, and there is no run | `mapgen-queue`, `mapgen-compose-only` |
| `review-loop` | a run of compose and the review. A role works only when a new remark names it, a shape of `map.svg` is its to take over, or a finding sends the map back | `mapgen-queue`, `mapgen-review-loop` |
| `full-regeneration` | a run of all roles, from the surveyor on | `mapgen-queue`, `mapgen-full-regeneration` |

- The workflow gives it by what changed on master: an editor's remark (new, changed or gone) is `review-loop`; what compose reads (the files below, a zone's names and levels, a theme) is `compose-only`; several at once give the larger one. Two changes are `review-loop` although compose reads them. `map.svg`, since compose would draw over what was changed in it by hand. And a file of an alternate's original: the alternate's patch keeps the version of the original that it was made from, so composing alone brings nothing in, and the update (section 46) may need a decision or a look.
- By hand, `mg q regen --kind` names it. A member may also ask for one in the ticket's text or in a comment, with its name alone on a line: `compose-only`, `review-loop` or `full-regeneration`. A name inside a sentence, in a quoted line or written as code does not count.
- **It is worked out when it is asked for, from the ticket and all its comments that count** (members and the workflow, below): the larger one wins, in whatever order they came, and a smaller one never lowers it. It is read from the markers and those lines. The label and the line "Kind of work" of the text show it; they are brought up to date when mg next writes on the ticket or claims it.
- Every open ticket has the label `mapgen-queue`, a compose-only one too (Akaden, 2026-12-29). `mg q` also finds a ticket that has only `mapgen-compose-only`, as they were opened before. Below full-regeneration the marker carries the reason as `note`, since code from before the kinds reads a `why` as "all roles".

**Which files count** is in `rendered.py` and nowhere else; `test_rendered.py` compares the list with what compose opens. In a map's folder: `drawing.svg`, `decor.svg`, `labels.json`, `title.json`, `compass.json`, `signs.json`, `heightmap.L*`, `map.svg`, `alternate.patch`, `frame.json`, `ornaments.json`, `settings.json`. The editors' feedback, `<role>.feedback.json`, counts too, for a finished map: a remark that is new, gone or says something else. Who wrote it and when does not count, and what a run records about feedback is in other files. Pictures, findings, status files, histories, reports and `mapgen-artifacts/` do not count. Files that several maps share are looked into:

| file | who gets a ticket |
|---|---|
| `zones/<zone>/zone.json` | the finished maps of the zone whose title or floor indicator it changes: the zone's name, a map's name, its `visual_id` or level. Also the finished maps of other zones with an exit that shows a number it changes (section 51). A map whose `title.json` has a map line by hand does not count for a new number. Types, marks and pictures change no finished map |
| `zones/<zone>/exits.generated.json` | the finished maps of the zone with another number at an exit |
| `zones/<zone>/jumps.json` | the finished maps of the zone that show a jump which is new, gone or another (section 58) |
| `zones/world.json` | the finished maps of the zones whose `theme` changed |
| an original's `drawing.svg`, `decor.svg`, `labels.json`, feedback | also its finished alternates (section 46) |
| `assets/`, the code | nobody. Whoever changes them opens the tickets by hand (`mg q regen`, below) |

**The workflow** `.github/workflows/mapgen-queue.yml` runs `python3 -m tools.mapgen.mapqueue` on each push to master that touches `zones/`, one run at a time. It needs nothing but Python and `gh`. It goes over the merges and commits of the push one by one and opens a ticket for each map, or comments on the open one. A push that changes a file and changes it back opens nothing. With no usable `before` (a first push, a rewritten branch) it looks at the last commit alone. A map that is gone gets no ticket; an open one gets a comment. Running it again says nothing twice. `--before SHA --after SHA --dry-run` shows what it would do.

**What mapgen has just generated opens no ticket.** A map is left out when its change came in through a pull request with the label `mapgen-pr` that also changed its `renders/map.webp`. Both are needed: the label alone would hide a map that was forgotten, the picture alone a map somebody drew by hand. A new `map.svg` alone is no proof, since it may be a hand's work or a compose without its picture: it counts only in a pull request from a branch `mapgen/compose-<n>`, which `mg q compose` makes and where compose may change the addon's shapes alone, which no picture shows. A change by hand put on such a branch is hidden too. With the label, a run of the map counts as well when its picture came out as it was (92/15 in #636): the pull request brings a new `mapgen-artifacts/run.json` with the outcome `ended`, and nothing the map is made of changed after it. Two things still get a ticket, each for itself alone: a new or changed remark that no run has answered, and what touched the map on master while its run was at work, since the merge closes the ticket that said so. Each run of a map writes its `mapgen-artifacts/run.json` anew. So a remark is unanswered when it came after the last run in the pull request (one "for next time"), or when the pull request has no run of the map: names moved in the map editor and remarks written there may come in one commit. The label is read when the merge lands, so it has to be there before (`mg q tag <pull request>`). A pull request that composes many maps again needs it as much as a run's.

**The ticket** has the label `mapgen-queue`, that of its kind of work, and a hidden marker with the map, by which it is found, so its title is free. A second marker has the commits and files, for the run. The labels are made when they are missing. A ticket that somebody has claimed and that shows no kind keeps its labels.

**Alternates.** Which maps they are is in one place, the marks `alternate_of` in the zone.json files at the pushed commit; `mg alternates` reads the same list. The ticket of an alternate names the original's change and links the original's ticket. The original's is opened first, so it has the lower number, but the alternate does not wait for it (Akaden): its run takes what is on master when it starts. When the original's own run is merged later and changes its drawing again, the alternate is told again, in its open ticket or in a new one.

**By hand: `mg q regen`** (added 2026-12-25). For what no file of a map says: mapgen itself changed, a map is to be drawn from nothing, or for the first time.

- `--kind compose-only|review-loop|full-regeneration` names the kind of work. Without it the command means what it did before there were kinds: full-regeneration with `--why` or `--fresh` or for a map never drawn, else review-loop, whose run starts with a role whose inputs changed. So a ticket for a new rule needs `--kind review-loop` beside its `--why`. `--fresh` goes with full-regeneration alone, and a map never drawn takes no smaller kind. A map whose open ticket has a larger kind keeps it, and the comment says so.
- `mg q regen 9/3 76 --why '...'` opens a ticket for each map in the order typed, or comments on its open one. A zone number means all maps that its `zone.json` has to draw. The maps are looked up on `origin/master`, where runs start. All names are checked first, and one that is wrong stops everything, with the maps there are.
- `--all`, `--type T,T` and `--event E,E` choose finished maps, alternates too. Values of one flag are "or", type and event together "and". `--type` goes by the type in `zone.json`, `--event` by the `theme` in `zones/world.json`. They go together with named maps. `--except M,M` takes zones and maps out again and always wins.
- The finished alternates of a map are named in the output and taken with `--alternates`.
- `--dry-run` shows the maps and what each would get, and writes nothing.
- A zone without a `zone.json` is refused: the game has no map record of it, and a run takes a map's place and scale from that (`frame.py`). For a zone that the game has no map of, somebody writes it by hand first (section 32).
- A third marker, `mapgen-asked`, has the reason, `fresh` and the named kind. A ticket that has the same one already gets nothing more, so a command that broke off can be given again. Two writes are at least a second apart, and a "too much" of GitHub is waited out; GitHub takes about 500 new issues and comments an hour. In the visible text the reason cannot format, mention or link anything, and in the marker it cannot end it. A reason that names the hand-drawn maps is refused, as in feedback.
- A claimed ticket gets the comment too, but the run under way does not have it, and its merge closes the ticket. The command says so.

Which roles run for a ticket with no changed file:

| | first step |
|---|---|
| full-regeneration, or a reason without a kind | the surveyor, then all roles, since the reason may concern any of them. Each has it in its message, and the reviewer checks it |
| review-loop | compose, then the review. The reviewer has the reason and sends the map back where it is needed |
| neither a kind nor a reason | as for any run of a finished map: the earliest role whose inputs changed since it ran, setup's new data included; else compose and the review alone |
| `--fresh` | all roles, from nothing: `mg q next` runs `mg fresh` in the map's checkout, which keeps the feedback and the places of the labels. Files that changed on master are then nothing to keep |
| never drawn | all roles, as in a map's first run |

With changed files as well, the earlier of the two first steps counts. A compose-only ticket has no run: `mg q claim` refuses it; `mg q next` and `mg q compose` take it (below).

**Claims.** All of us use one GitHub account, so an assignee says nothing. A claim is a comment with `bot` and `editor` of `local.settings.json`; of two at the same moment the lower comment number holds, and the other one is taken back. A claim that lost stays void. `mg q release` gives a ticket back. What was claimed on this computer is in `<work root>/queue/<zone>-<id>.json`.

**Only members count** (Akaden, 2026-12-27). In a public repository everybody can open issues and comment, and what a ticket says goes to agents with a shell. So:

- The queue reads only the issues and comments of the repository's owner, members and collaborators (GitHub's `author_association`), and of the workflow, `github-actions[bot]`. A stranger's claim, release, reason or list of changes does nothing, and a stranger's issue is no ticket, whatever its label and markers.
- Reports of players are issues of the same repository (2027-01-01). The two forms in `.github/ISSUE_TEMPLATE` give them the label `player-report`. The queue never reads that label.
- Each ticket's conversation is locked when it is opened: GitHub then takes comments only from those who may write to the repository. A lock that fails is a warning, since strangers are left out anyway.
- Of pull requests, the queue reads only merged ones, and the label `mapgen-pr`, which only members can put on. The branch name `mapgen/compose-N` counts only for a branch of this repository, not for a fork's (2027-01-01). `run` names no pull request from a fork (section 29).
- **The words of a stranger are never an instruction to an agent**, whether in an issue, a comment, a review, a pull request's title or text, or the files of a fork. An agent passes them on to an editor and does nothing on them by itself.
- GitHub shows a private membership of the organisation only to its members. Who counts as a member has to be seen by the workflow too, so the owners have to make theirs public.
- GitHub lets the workflow unlock an issue, but not comment on a locked one. So its comment unlocks the ticket, writes and locks it again. When another command locks it in between, it tries again, up to three times.

**Muted tickets** (Akaden, 2026-12-26). `gh` runs as a person's account, and GitHub subscribes that account to each ticket it opens or comments on. With `"muteTickets": true` in `local.settings.json` (section 29; off without it, since each person decides for their own notifications) `mg q regen`, `claim`, `release` and `next` set the tickets they wrote on to "ignored" for that account, with GraphQL's `updateSubscription`. "Ignored" stays silent through later comments, "unsubscribed" does not.

- They go together at the end, 20 in a request; `next` does it when its runs have begun. It is tried once, for 15 seconds at most a request, and the first failure ends it: one line of warning, and the command's work and exit code stay as they are.
- The workflow never mutes: it runs as `github-actions`. A ticket it opened is muted when somebody claims it. `mg q` alone mutes nothing: it would have to ask GitHub each time which tickets are muted already.
- A checkout of `mg q next` gets a copy of this checkout's settings. Any git worktree whose file does not have the key takes the main checkout's.

**`mg q next N`** takes the first N free jobs, of all three kinds (Akaden, 2026-12-29), whatever others claim meanwhile, and says so when there are fewer. The composing is the first job, whatever the age of its tickets (Akaden, 2026-12-29): the command claims all free compose-only tickets at once and composes them beside the runs, as `mg q compose` does (below). Each other job is the run of a review-loop or full-regeneration ticket, the oldest first. So `mg q next 4` is the composing and three runs, `mg q next 1` the composing alone, and with no compose-only ticket free all N are runs. `mg q` lists the tickets in the same order. After the claims it says how many maps are composed and which runs start, and its last line says which jobs did not end well; then it returns 1.

- A side that fails does not stop the other. When the composing breaks off, its tickets are given back.
- The composing and the runs share the slots of the heavy lock. One map at a time waits for a slot, and a slot that a map has left goes to a run that waits for one.
- When another computer claims some of the compose-only tickets at the same moment, this one composes the rest. While another composing is at work on this computer, the compose-only tickets are left to it, and all N jobs are runs.

Each map of a run gets a checkout beside this one, `../mapgen-<zone>-<id>-<n>`, on the branch `mapgen/<zone>-<id>-<n>` from `origin/master`, with this checkout's settings and work root. There `mg wait` runs it, so `maxAgents` and the heavy lock hold as for any run. The command stays until the runs end. When a run cannot start, before any session, its ticket is given back, its checkout is removed, and the command says why. A run that stops later keeps its ticket.

**Changes by hand stay** (Akaden). A run starts from the files on master. A change in `map.svg` itself would be lost with the next compose, unless it is in a group `.art` or a layer of its own. In a ticket's run (`ticket.begin`):

- The run is compose and the review (since 2026-12-28; before, it began with the role whose file changed). A new remark brings in the role it is for first, with the roles after it, and so does a shape of `map.svg` that a role takes over.
- Each role's message, in every round, names the files and shapes that changed on master and says that they stay. The reviewer's says so too: a wanted change is no finding, a lost one is.
- A shape changed in `map.svg` alone counts when the commit altered it and compose, run on the files as they are, would not draw it so. What a new look changed is thereby left out. The sandbox gets these shapes as `changed.svg`, in px, and the role takes them over into its own file.
- The title and the compass in `map.svg` are the exception: compose places them by `title.json` and `compass.json`, where `by_hand` keeps a change. The run warns.
- An alternate whose original changed gets the change first, by `mg patch <map> --update` (section 46): `mg q next` runs it in the map's checkout, prints its list and commits. When both maps changed a piece, the run waits: the command names the pieces and the checkout, the ticket stays claimed, and `mg wait` there goes on after the decision. Changes that cannot be merged give the ticket back. For a ticket claimed with `mg q claim`, run the update yourself; the run warns when the change is not in.

The roles do this work, not a program: the message and the review are what holds it. The run has the changes that the ticket named when it was claimed. What lands on master later is a new comment on the ticket.

**`mg q compose [N]`** (Akaden, 2026-12-28) is the composing alone: it picks up the compose-only tickets, all free ones or the N oldest. It claims them, makes one checkout `../mapgen-compose-<n>` on the branch `mapgen/compose-<n>` from `origin/master`, and there composes each map and makes its picture, side by side in the slots of the heavy lock (below). No role works and no session starts. It commits, pushes, and opens one pull request with the label `mapgen-pr` whose text closes the tickets.

- As many maps are composed at once as the heavy lock has slots, `maxHeavyJobs` (Akaden, 2026-12-29). The number is read anew for each map, from `local.settings.json` of the checkout where the command was given, so it can be raised or lowered meanwhile; maps at work are finished. git works in the checkout for one map at a time.
- A map is changed when its picture is another, or its `map.svg` is, but for the line `<rm:mapgen` (the addon's hidden shapes are in no picture).
- A map that comes out the same is put back, and its ticket is closed at once with a comment, not through the pull request. A ticket with a comment newer than the claim is given back instead.
- A map that cannot be composed is put back and its ticket given back. A map with a run open on this computer is left alone.
- A ticket raised to a larger kind is not taken, also when that happens while its map is composed: the map is put back. The ticket's text and comments are read again for this.
- One composing runs at a time on a computer, `mg q next`'s included. Given again after it broke off, it takes up the tickets that this computer claimed for it and that have no pull request, and gives back those that ask for more by now.

**A pull request that composes maps again** by hand closes their compose-only tickets with a line `Closes #N` for each in its text, written by whoever makes it. `mg q tag` sets only the label: it cannot know whether the branch has the change that a ticket is for.

**The pull request** of a run has the usual text (section 21), then `Closes #N`, and the comparison picture: the map's picture on master above, "Before", the new one below, "After", at one scale. A map without an earlier picture shows the new one alone. The hand-drawn maps are never in it. The picture is not in master's files: one commit of the branch adds `renders/compare.webp` and the next one takes it out, and the text links to the first. Merge with a merge commit, as always here: a squash would drop that commit, and with the branch gone the link would break in time. `renders/map.webp` is made as before.

## 49. The torn edge: `edge.py`

Added 2026-12-25. Akaden wants the torn, burnt edge of the hand-drawn maps, as shapes.

**Which maps.** All but the towns, as on the hand-drawn maps (the survey, `docs/ornaments/survey.md`). `edge.torn` goes by the type in `zone.json`: a `city`, and a `battlefield` with the look `city`, stays straight. That covers the [S] towns and the Dynamis versions of towns. The exceptions are named in `edge.py`:

- straight all the same: Outer Ra'Kaznar [U1] (275);
- torn all the same: the ships, ferries and airships (1, 3, 46, 47, 58 to 60, 220, 221, 223 to 228) and Leafallia (281). They have the type `city`, and the survey does not count them among the clean maps. Mog Garden (280) and Celennia Memorial Library (284) are not in the survey either and are torn.

The cloisters were clean only because they were unfinished, so they are torn. An alternate (section 46) goes by its own zone.

**The outline** is `assets/edge/torn.svg`, one path, traced from the transparency of Spalose's torn margins. The four strips meet exactly at the corners. It has 1420 points, half a px apart from the painted edge at most, and 6.5 KB. It is the same on every map. Two things differ from the painted one. Beside sixteen letters and numbers it runs up to 9 px farther out, so that each keeps clear of it. And no notch goes into the grid. To change it, edit that file in Inkscape and keep one path with the id `torn`.

**In `map.svg`** the path is in the definitions once (`rm-torn`) and used from there, about 9 KB in all:

- Everything ends at it. The clip `rm-clip-torn` is on each layer. A clip on a group shuts it off from what lies under it, so where something in a layer blends with that (the paper sheet, the glow of the labels) the parts are clipped one by one. What compose clipped already ends inside the grid. A layer with a `transform` or with a clip an editor made gets a group round it that carries the clip, and its `mix-blend-mode`. One case is left: in a moved layer that does not blend itself, a shape that does is shut off from what lies under the layer in Inkscape and browsers.
- The layer `edge`, the last one and locked in Inkscape, has the burn: the path as fifteen strokes, from 59 px wide and faint to 5 px, clipped to the inside and multiplied over the map. Their widths and shares (`edge.burn` in the tokens) are fitted to how dark the painted margins are at each distance from their edge. Because it multiplies, a letter in the burn stays as much darker than its ground as elsewhere.
- Over that, the dark line on the rim (`edge.rim`), 3 px. It covers the half transparent px of the edge, so there is no pale fringe on a dark page and no dark one on a white page.

compose adds the edge last, in the colours of the map's theme. A straight map has nothing of it. `<rm:mapgen edge="torn">` says that a map has it, and `ximap` calls a map out of date whose edge is not the one its zone should have.

**Who does not see it.** `edge.off` takes all of it away again and gives the map as it was before, to the byte. In a map that somebody saved in Inkscape it also finds the copies of the clip that Inkscape makes, and the picture is the same to the px. compose does so with the previous `map.svg`, `compose-addon` with its map, `agent-in` with the reviewers' copy, `ximap` in the repository, and the run of a ticket (section 48) when it looks for changed shapes. `map.png`, which the checks look at, is drawn before the edge is added, and a preview never gets one.

**The finished picture** (`mg picture`) is transparent outside the edge. A straight map's has no transparency. The comparison picture of section 48 shows it on white.

**The renderer.** librsvg 2.58.0, 2.62.4 and 2.63.4 draw the same edge, to the px, and Chromium's looks the same.

## 50. Labels by hand: `byhand.py`

Added 2026-12-27, for the map editor (`mg edit`, `docs/mapgen/EDITOR.md`), in which the editors move, style, add and remove labels themselves. What they did stays, whatever a role writes afterwards.

**The marks.** An entry of `labels.json` that an editor made or changed has `"by_hand": true`. What an editor removed is in the list `removed`, beside `labels`, each entry whole, so that it can come back. compose draws no label and no generated exit label whose id is in `removed`; the exit stays in `exits.json` and in the ornament file, and so does its passage stub. In `decor.svg` a shape has `data-by-hand="1"`, and a removed one stays where it was, with `data-by-hand="removed"` and `display="none"`.

**A look of its own.** `look` of an entry has up to three keys, each absent when it is as the style has it: `size`, a share of the style's (0.3 to 4), which carries the smaller line, the distance of the lines, the box and the wrap along; `opacity` of the letters (0 to 1), in place of the style's; `glow`, below. Each other glow has a group and a filter of its own in `labels.gen`, every glow under every text. A label without `look` comes out as it did before, to the byte. Of a number out of range compose takes the nearest that is allowed, and `label_problems` names it. `look` goes into the ornament file, `by_hand` does not. The addon's files have size and opacity in each label's style; they have no glow.

**A glow of its own** (`glow.py`; asked for by Spalose, 2026-12-29). Labels, the symbols of `halo.stencils` and the red arrows can have another width, softness, strength and colour, for one alone (`look.glow`, `data-glow`) or for all of a kind on the map (`glow`, beside `labels`, one value and no copy on each). The usual values stay in the tokens, and a map without others comes out as before, to the byte. `map.svg` has in `data-glow` of each symbol what counts for it. Without a colour of its own a glow is what it always was, with other numbers: light over the lines for a label, paper instead of the ground for a symbol and a label on darker ground, light under the lines for an arrow. With one it covers what is under it, lines too, but for an arrow, whose light stays under them, while the line it crosses fades (`arrowfade.py`); no theme changes that colour (ids that end in `.own`). The addon's files have the glow of symbols and arrows, own colours as bands of plain fill, and none round labels.

**Who keeps them.** `byhand.keep(old, new)` gives the new `labels.json` with the editors' part of the old one: an entry by hand as it was, and nothing that was removed, neither by its id nor as a new label with the same words, unless a label with those words stands in the old file too. An exit is known by its id alone, since two may lead to the same place. `keep_decor` does the same for the shapes. A mark that only the new file has counts for nothing. `glow` is always the old file's.

- `agent-out` puts them back in `out/` before it checks the outputs, whichever run it is, a regeneration too. What it put back is in the run (`put_back`), in the line it prints and in the role's next round message.
- An exit whose label was removed is not seeded into the decorator's `labels.json`. `svgq label` changes no label by hand, and `gone.md` does not list a removed name as lost.
- `mg fresh` leaves `labels.json` with the entries by hand, `removed` and `glow`, and `decor.svg` with the marked shapes. The next decorator starts from them. `labels.before.json` has no removed name. An alternate's `decor.svg` goes, as it is built from the patch; `title.json` and `compass.json` stay as before.
- An alternate starts with its original's names. One that is by hand there is an ordinary one here, with its look but without the mark, and one that was removed there is not here, nor is the list: nobody has worked on this map yet. `mg patch --update` compares the original's names without their marks and keeps what is by hand or removed on the alternate itself. The shapes come with the original's file, so their marks hold on the alternate too. `glow` comes along as well; an update brings a kind's new value over unless the alternate has another one, and says so then.

## 51. The number of a map: `mapnumbers.py`

Added 2026-12-28. Akaden: players see bg-wiki's number of a map, or the number on our list where bg-wiki has none. The tools keep the game's number, `id`, for files, folders and commands. Remapster's number (`remapster`) only leads to the old addon's data and is shown nowhere on a map.

**`visual_id`** stands on each map's line in `zones/<zone>/zone.json`. An editor sets it, for each map by itself: no code works one out, and a map without it shows no number. The first numbers came from Akaden's list of 519 maps; 86 differ from the game's. They start at 1, and no map has 0: a map 0 of the game that bg-wiki does not have gets the next free number, as 2/0, Map #3 of Carpenters' Landing (Akaden, 2026-12-29). Basements count on: 2, 3. `"visual_id_uncertain": true` marks the 22 that could not be proved: `grep visual_id_uncertain zones/*/zone.json` lists them. Whoever proves one takes the mark away. `mg zones` keeps both fields. Not on the list were the ships and airships: their main deck keeps the 1 it had, their lower deck has none.

**At exits** (style guide E-04) a second line, "Map #2", stands under the name of an exit where exits of that map lead to different maps of the same zone, and nowhere else. The map behind an exit is `to.map` in `exits.generated.json`, which the gatherers take from the game's zone lines. An exit placed by hand alone, as the one-way ones in Adoulin, has no label and does not count.

- compose works the line out each time, from today's files. No `labels.json` keeps it, and `sub` on an exit there is not drawn. The sandboxes get it in `exits.json`, so `svgq.py` measures the label with it, and the map editor draws it.
- Exits close together share one name. It then has the numbers of all of them, "Map #1, #2" (`second_lines`). An exit without a label counts for the nearest label, and a label without a text, an arrow alone, for the nearest name.
- Its look is in one place, `labels.exit` and `labels.exit_city` of the tokens: `sub_size_px`, `sub_font`, `sub_opacity` (`draw.sub_style`). `text` in `mapnumbers.py` has the wording, for the title too.
- The name and the line grow away from what they name, where the arrow comes from: a name above its exit moves up by the height of the line, one below it stays, one beside it moves up half of it (`draw.sub_share`). This holds for a label with `valign` middle; `top` and `bottom` grow that way already.
- Passages between maps of one zone get no number.

**The wrong towers.** Until 2026-12-26 `tools/gatherers/bounds.json` had the maps of ten zones, Pso'Xja's among them, under each other's numbers, so the exits of Beaucedine Glacier led to the wrong ones. The boxes were set right by the map id in the game's collision; `test_mapnumbers.py` holds the six towers.

## 52. What the floor hides, exits and drops: `barriers.py`, `ways.py`

Added 2026-12-29. A check of 100 zones found 65 rock faces on 10 maps that read as floor people cross, walls drawn as open ground, and exits and drops without their sign. All of this only informs the roles: nothing here refuses a role's work, is asked for, or sends a map back (Akaden: "Warnings only, no enforcement").

**Barriers.** `walkable.geojson` closes gaps in the floor of up to twice `close`, and joins the floor triangles in plan, where an upright wall has no area. So it runs across a steep rock face a few px wide, and across a thin wall. Setup now lists these places in `geometry/barriers.geojson`, in the cache, after `walkable` and `heights`, and again, as the drops, whenever `notfloor` makes the floor anew. A `face` has floor on both sides, one side more than `climb` higher; a `wall` has floor about as high on both sides and something between that nobody steps over, visible or not.
- They come from the bake, inside the shape of `walkable.geojson`: cells without floor, or with a step over `climb` to the next cell, that have floor within twice `close` on two opposite sides. Floor too narrow to walk on (under 1 yalm from its middle to its edge) does not count, such as the shelves of a rock.
- Left out: what is shorter than 8 yalms (a post, a pillar), what is about as wide as long up to 20 yalms (a boulder, a hut), and a face under 20 yalms long and 2 high (a bump in a field).
- `walkable.geojson` itself stays as it was. A changed one would mark every finished map late, and it is right about most of its joins: a stair, a kerb, a gap between two floor triangles.
- The brief has "Barriers the floor hides", the 25 longest and highest with cell, px, kind, length and height. Every sandbox has `barriers.geojson`, and `walkable.floor-L<k>.png` and `ximap --maps walkable` show all of them in red.

Measured on 2026-12-29 against the faults known by eye. All 67 rock faces tried have barriers along them, on average along 96% of their length and never under 67%; so have the bamboo rows of 291/1, the palisades of 82/0 and the edge of the wood of 51/0. Of what the list has without a drawn line within 8 px: 0 to 5 on each of the cities and dungeons 230, 236, 245, 259/1, 75/1, 140/1, 5 and 197/15 to 17; more on fields (141 of 440 on 119/0), where the long ones we looked at are cliffs that the map lacks, and the short ones partly rough ground.

**Hollows with water** (2026-12-31, `walkable.water_beds`). The floor data tells water from ground by its terrain: 9 is deep water, 8 shallow. The 3D view does not have this water, so roles saw bare ground at the bottom of a hollow and called it a pit, and `walkable.geojson` left the water out, as it touches no floor people reach. Now it has it as features of a kind of their own, `water_bed`, with the height of the water (`water`; `h`: its lowest and highest), of the floor beside it (`rim`) and the `terrain`. The kinds `walkable`, `interior` and `water` stay as they were, and everything that reads the file asks for its kinds by name, so no cover, ledge or reach check counts a bed.
- A bed is deep water, or shallow water nobody reaches, more than a step under the floor beside it, which is at most 12 yalms away. People may wade into it: such water is there as `water` too. What lies under the ground round the hollow is cut off: the water of the data is often one flat sheet that runs on there. Of sheets over each other, which make a hole look deep, the uppermost counts, and patches up to 2 yalms apart are one.
- Sheets of water up to 6 yalms apart that have more than 3,000 yalm² together are a lake, a river or the sea, and no bed. Under 2 yalm² is none either.
- With `reach` off all dry floor counts as reached. There shallow water is a bed when it is most of its piece of floor; the piece stays in `walkable` too.
- The brief has "Hollows with water": cell, a point in px, size, depth and deep or shallow. Nothing refuses a role's work for it.

**Ground wrongly out of reach.** The flood of the walkable floor starts at doors, lifts, rooms and events. On 125/0 all of these are in the ruin in the middle, so 1.9 million yalm² of open desert counted as reached by no path. Now a zone line starts the flood too when there is floor within 4 yalms of its box and none of it is reached (`reach.shut_out`): on the largest piece of floor there, when that has 1,000 yalm² or more. The box still stops the flood, so what lies past an exit stays out.

Of the maps whose reach is `on`, this changes 10: 125/0, and by 0.3% to 36% of their floor 7/0, 52/2, 61/0, 83/0, 84/0, 96/1, 268/1, 270/1 and 273/1. All nine but 84/0, which has no drawing, were finished, and their drawings have the new ground as floor already (87 to 99%, 83/0 67%), so they need no new run.

**The table of exits** in the brief has every exit the data has on the map: the zone line boxes, then what only `exits.generated.json` or `exits.json` has. An entry of `exits.json` belongs to the nearest zone line to the same zone within 250 px. Each row has the zone it leads to, px, cell, and what the data marks of its direction (`zone_to`, `drop_a`, "Teleport to" and the like). An empty field says nothing.

**The drops** (`ways.drops`, `geometry/drops.json`) are where walked floor ends and other floor begins up to 8 yalms out and 25 lower, with nothing between, and where the data has no way on foot from the lower floor back to the upper one. A cliff that people walk round is none. A step over 0.5 yalm from one cell to the next, 0.25 yalm on, counts as no way here, though the bake climbs it: else every rough rock is a stair. On a map whose largest ground loses more than 40% to that, as 51/0 with its rough ramps, the bake's own steps count. Only ground people come to counts: 3,600 yalm² or more, or with an exit, door, lift or room of its own (Akaden: "only beside ground people walk on"). The ground past an exit counts too, since people come out of it: on 125/0 they drop out of covered ways into the ruin. There is one row for each two grounds, with up to four more places. The table says that each looks one-way and must be checked, since the data cannot say whether the game lets a player climb back. The places where players climb (`climbing` in `markers.json`) follow it.

`measure.py drops` stays as it is. It compares a drawing with the height maps, which know neither walls nor what is joined on foot, so it lists every cliff: right for finding a missing line, too much for finding a one-way.

Measured against drops known by eye: all five on 5/0, five of seven on 125/0, the one on 100/0, 91/0 and 110/0 each, all three broken bridges of 149/0, the river bank of 82/0 but not its palisades and stones, four or so of the eleven of 267/0, whose mouths are slopes with small faces. Most maps list 0 to 8; 79/1 with its terraces of ruins lists 28.

## 53. Unseen walls and drops: `walker.py`, `stops.py`

Added 2026-12-29, approved by Akaden after an investigation with tries in the game. Setup's stage `stops` writes `stops.geojson`: lines where something people cannot see stops them (`unseen`), and where they can drop but not get back up near there (`drop`). It is data for the drawing roles and the reviewer. No check, gate or finding of the software reads it.

**The walker** (`walker.py`) goes over the zone's collision as a player does. We chose its rules from walks of our own with a test character in the client; no other project's code or numbers are in it.
- The body is a ball of radius 0.70, its centre 0.75 yalms over the feet. A face whose normal has an up part of 0.72 or less is a wall. It pushes only from the side its normal looks to, so many walls let people through from behind.
- The feet stand on the highest surface at most 0.45 over them, and fall from any height where there is none.
- `Ground` has a standing place each half yalm on every floor, and where a step in 8 directions leads from it. Ground less than 2 yalms under a face that looks up is inside something and is left out.

**What people reach** starts at the zone lines, doors and lifts of the zone and the seeds of `settings.json`; off the fields also on each ground of 100 yalm² or more on the map's floor.

**Unseen**: a wall that the walker touches and that has nothing drawn within 0.4 yalms and 45 degrees along at least half of it, asked of each face of the collision (nearly all are under 5 yalms wide). It gets a line only where it is what closes the way: with all unseen walls taken away, the walker gets 2.5 yalms on. **Drop**: an edge where the walker comes down 1 yalm or more in one step and 1.5 or more at the middle one of its places, with no step back up. It is the height at the edge alone: with the slope over it, people may fall twice as far.

**What is left out**, so that the lists can be read:
- a drop from whose foot people walk back to its top within 100 yalms, all along it, and one under 2 yalms wide beside a longer one or with any way back;
- a drop from ground of less than 1,000 yalm² that nobody gets to by section 54, such as a roof or a wall top. One from larger ground, or from ground that is `doubtful` there, stays with `top`: `not reached`, since the walker may have missed the way up. A drop with 2 yalms or more of its top, or half of it, on ground people reach stays without the mark. So do all drops where nobody knows how people arrive on the map;
- a drop of which at least three of five points lie in the box of a door or a lift, or within a yalm of it, at the height of the door: the walker takes a door that lies flat for floor;
- an unseen wall under 6 yalms across, when something upright is drawn within 3 yalms behind all of it (people see what stops them), or when people walk round it within 100 yalms;
- a wall under 12 yalms across round less than 25 yalm² (a post, a tree), when nothing lies past it or the ground past it is not far on foot either.

We compared the lines with 1614 walks in the game, in 30 zones with 106 maps. Each drop the test character came down has its line, except where the walker gets back up within 100 yalms or cannot reach the top, such as a roof or a hilltop. Some walls that stopped somebody have none: they are short, with something drawn behind them.

Pieces of one wall up to 3 yalms apart, and of one drop up to 5, are one line, unless a walker gets through between them. A stretch under 3 yalms takes the properties of the stretch beside it.

| map | unseen walls without this | with it | drops without this | with it |
|---|---|---|---|---|
| 97/0 | 683 | 171 | 2735 | 119 |
| 119/0 | 854 | 185 | 2701 | 113 |
| 51/0 | 257 | 82 | 140 | 10 |
| 79/2 | 70 | 22 | 48 | 6 |
| 83/0 | 174 | 93 | 230 | 23 |
| 118/0 | 256 | 129 | 264 | 14 |

**The file.** GeoJSON lines in map units, in `zones/`. The points run so that people who come from the right are stopped, on the map as one looks at it; the right of a drop is its low side. Properties: `kind`; `stops`, `both ways` or `from the right`; `from` (a wall) or `down_to` (a drop), that side of the map, absent where the line bends too much; `beyond` (a wall), `ground` people reach or `unreached`; `fall` and `way_back` (a drop), whether the walker finds any way up again, however long; `top` (a drop), `not reached` or absent; `h`, the lowest and highest height, and `length`, in yalms.

**In the sandboxes** of the roles that work in px it is `stops.geojson`, with `stops.png`, all lines over the floor; the zone reviewer has the file for each map. A map set up before has none, and all works without it.

**What it cannot know**: doors and gates, which the server opens; things that move; cutscenes and warps. The rooms are left out too: the tries did not cover them. `beyond` looks only at the strip right behind a wall, so `unreached` lines count as well.

**Not `barriers.geojson`** (section 52), which lists where `walkable.geojson` runs across a rock face or a wall, seen or not. The brief's table of drops comes from the bake and has more; `stops.geojson` has the places the walker found.

**No finished map is out of date for it.** `stops.py` and `walker.py` are not in `made.CODE`, the file is not in `made.DATA`, and no role's `reads` name it. When the stage fails, the log says so and setup goes on without the file (`barriers.advice`). `notfloor` makes it anew with the floor.

## 54. The floor people get to: `reachable.py`

Added 2026-12-29, approved by Akaden ("Yes, for every map, as an extra file"). `walkable.geojson` holds all floor that could be walked on, also the land behind a row of bamboo that nobody gets through. Setup's stage `reachable` writes `reachable.geojson` beside it: the part of that floor people get to. `walkable.geojson` stays as it was. It is a hint for the roles: no check, gate or finding of the software reads it.

**How.** The walker of section 53 goes over the whole zone from where people arrive, through every door and down every drop.
- People arrive at the zone lines, at the lifts, at the seeds of `settings.json`, and at a teleporter, a home point or an exit set by hand that nothing else leads to within 16 px. A teleporter is a start also where people could only drop to it. Other icons are none. The marker of an exit that has a zone line is none either: it is where the name stands, in the closed wood past the exit. A marker's place can be some yalms off, so of the grounds within 16 px people arrive on the one that most of the map's markers and doors are on.
- A zone line that leads out stops them, so that nobody walks round the edge of the zone. The passage or hollow past it, up to 12,000 yalm², still counts as reached. An exit that nothing leads to counts as an entrance.
- A zone line to another place of the same zone, a door, a lift and the marker of a climb join what lies at their ends. A door's two sides are looked for within 6 yalms along the way through it, over the middle half of its width (a box about as deep as wide is no door: 262 has one that reaches into the closed wood), those of a climb within 12 yalms of its marker. Two doors with following ids and equal boxes, over 40 yalms apart, are one way: the Engraved Tablets of 51, 61 and 79, the gates to the caves of 25 and 216.
- **A wall stops people only from the side it looks to**, as in section 53; from behind they pass it, on level ground and down a drop. Tries in the game showed this at the hedges of 51, the palisades of 82 and the snow bank of 267. Many ledges have such a wall on their edge that only keeps people from getting up: the tester came down one on 51 (G-9) and three on 79/2. A wall stays shut from behind only where nobody can get behind it: where the walker is there by a guess alone (the inside of a thing near a door, with no other marker or door on that ground; ground past a block).
- **Nobody drops, or passes a wall from behind, over an edge of less than 2 yalms.** On 94/1 cracks under a yalm wide let the walker off the deck, down and also on the level through the back of a wall, and all through the land round the lake, where nobody gets in the game.
- A kerb of up to ~~.35~~ .5 yalm (section 55) stops the walker's ball, but no player, so people step up it. An upright one of more than .45 the walker still does not take: its own feet, measured in section 53, step up no more, and when this rule let it up a full half yalm it got out of 94/1 through the cracks.
- 261 and 267 have an object at the mouth of an arena (`kei_stop`, `col_la_en_re` in the zone's object list) that nobody walks past, though people get in: on 261 the server carries them. The ground behind is `doubtful`, `past a block`. On 263 and 265 the way to the arena is shut too, by two boxes without a name and by two rockfalls; these four places stand in a list in the code (`PLACES`). A marker alone puts nobody on ground of up to 12,000 yalm² beside a block: nearly all places of home points and the like are estimates, and the one of 263 lay in the arena. Objects with such names in other zones (`en_stop` in 262, `mo_stop` in 265) stand in open ways and stop nobody.
- What is reached is laid on the floor of each level. Floor within 1.5 yalms of a place where people stand belongs to it, since the body keeps off the walls. A strip out of reach under 4 yalms wide is the foot of a wall and a piece under 60 yalm² a rock or a crate: neither is told apart.

**The file.** Polygons in map units, in `zones/`. Kinds: `reachable`, with `by`, `foot` or `drop` (nobody gets there without a drop); and `doubtful`, with `why`: `past an exit` (a large ground there), `door` (behind one that nobody comes to), `past a block` or `no start known`. Floor of `walkable.geojson` that is in neither is out of reach. `start` in the head is `unknown` when nobody is known to arrive on the map; then all its floor is doubtful.

**Where it shows.** The brief has "Floor out of reach", with the place and size of each part of 150 yalm² or more. The sandboxes of the roles in px and the zone reviewer have the file, and `stops.png` has its floor in the colour of whether people get to it. There is no picture of its own.

**What it cannot know**: doors that never open count as open; warps and cutscenes the data does not mark; things that move. The rooms are as sure as the ground at their doors.

Measured on 2026-12-29 on 81 maps. On the 45 with a known start, 60 % of the floor is reached on foot, 0.3 % only by a drop, 0.2 % is doubtful and 39.5 % is out of reach. The most is out of reach on 51 (77 %), 261 (75 %), 291/1 (72 %), 241 (70 %), 2/2 and 125 (69 %), 216 (60 %), 2/1 (59 %), 25 (51 %), 90 and 109 (48 %) and 217 (47 %): closed wood, bamboo, rock or desert beside the paths on each. On 291/1 every place on land of a walk recorded in the game is inside, and its edge lies 1.7 yalms or less from the 57 places where that walk was stopped. What was tried in the game on 61, 82, 83, 94/1, 100, 261 and 267 agrees. The other 36 (zones 69, 259 and 264) have no known start.

The first version called 7 % of that floor reached by a drop, nearly all of it wrongly. The flood had started at the markers of exits and shops, which stand in closed wood or behind a counter (51, 109, 125, 241). The second version closed every wall from behind as well. That was wrong: it cut the two drops in the north-west of 79/2 and the drop into the hollow of 51, G-9, which the tester has come down since, and on level ground the ways from the river into two islands of 262. With the rule as it is now, 262 has 22,400 yalm² more in reach, 51 has 7,000, 79/2 has 5,500 and 241 has 390, a yard beside a house. The files of 94/1 and 109, where leaks were, are as before; the other maps lose or gain next to nothing.

Known faults: some raised plates of the teleporters on 73 and 75 are out of reach; the middle of the Tor on 215 is doubtful, since the floor data has no way up to it.

**No finished map is out of date for it.** As with `stops.geojson`, neither the file nor its code is in `made.DATA` or `made.CODE`. When the stage fails, for example without numba, the log says so, there is no file, and the brief says that it is not known. `notfloor` makes it anew with the floor. `stops` needs to know where people get to as well (section 53), so it makes the flood and this stage takes it over: `reachable.flooded`.

## 55. How steep and how high people climb: `params.LIMITS`, `loss.py`

Added 2026-12-29, decided by Akaden ("Yes, both limits: 44.9 degrees and half a yalm"). Until then the floor rule was 50 degrees and a step of 1 yalm.

**Tried in the game.** A character climbed eleven slopes of 42.2 to 44.79 degrees every time, and none of 44.96 to 46.85. Many ramps are modelled at just 45 degrees, and nobody gets up those. Steps of .25 to .5 yalm worked 12 of 12 times at six places, steps of .52 and more nearly never. So `floor_slope_deg` is 44.9 and `climb` .5. The bake has whole cells of .1 yalm, and a step of exactly .5 comes out a rounding error more, so what compares two of its floors allows half a cell (`params.over`). `measure` adds one step of the height map's gray.

**A second job of the old limit** has a name of its own now: `NEAR`, 1 yalm, is how far the floor of a door's box, a shop's shell, a shore or a cut may lie from the floor it belongs to. It says nothing about climbing and stays. The cut of a zone into maps (section 32) also keeps the old limits, `FORMER`: with others the maps of a zone would get other objects. compose shades and lines from a drop of 1 yalm on, as before (`MIN_DROP`).

**Which maps have them.** Setup runs at the start of every run, also of a review loop, in which nobody draws the floor again. New limits would then change the data under a drawing that is approved. So (`frame.limits`):
- A map without a drawing has today's limits, a `mapgen fresh` one too.
- A map with a drawing keeps the limits in its `frame.json`, in a review loop and a compose-only run as well.
- The first run for a ticket that asks for the work of all roles (`full-regeneration`, or a reason without a kind) gives it today's.
- An alternate has the limits of its original, since it is drawn as changes to the original's drawing. A ticket of its own does not change them. When the original has been drawn anew, the alternate keeps its own limits until `mg patch <map> --update` has brought the new drawing in (`late.is_late`), and takes the new ones at the next setup.

`params` in a map's `settings.json` go before all of these. No finished map is out of date for the change: at the limits it keeps, `frame.json`, `walkable.geojson`, `edges.geojson` and `features.geojson` come out byte for byte as before. The hints change a little: the lists of barriers and drops, since a step of exactly the limit no longer counts as more, and `reachable.geojson` by the kerbs of half a yalm.

**The warning** (`loss.py`). After the floor part, setup compares the walkable floor with the one on `origin/master`, and that of a map which has none there with a bake at the old limits. When more than a quarter is gone, it prints a `warning` line that `mg run` passes on to the coordinator: the share, the largest places, and how much of the lost ground the simulated walker (section 54) gets to or is in doubt about, with a start for `settings.json` for each. Most of what goes is rock that nobody gets on: 71 % of 241/0, where the walker loses nearly nothing. The other lines say when a map keeps the old limits, or has others than on `origin/master`. Nothing waits for any of them.

**Start points.** The new limits can cut off the place where the flood starts. On 40/0 the only exit's marker stands on a path behind a barricade, and 99 % of the ground went. Where the floor at the marker of such an exit is not a tenth of another one within 16 px, the error of a marker, the flood starts on both (`reach.entrances`).

**Ground that people get to and the data now leaves out.** The floor is joined by what the collision shows, so a closed gate or a stretch that people cross in another way cuts it. The map then needs a start in its `settings.json`. Known, for their next full run: the pier of 232/0 (1,127 yalm², too little for the warning), the fields in the north-east of 267/0 and its way to Outer Ra'Kaznar (47,300), places at the edge of 39/0 (13,400), the glade of 261/0 past its block and the ends of its ways north (8,100), and two yards on 241/0 (1,200). The walker does not put such ground back by itself: it needs the finished floor first, so setup would have to make the floor twice, and its own code would become one more reason for the data of a map to be out of date.

## 56. The targets: `targets.py`, `assets/targets/`

Added 2026-12-30, decided by Akaden. `mg compose` draws the whole map into `map.svg`. What is made from that for one use of it is a target, and `assets/targets/<name>.json` says what is different there. A target is made from `map.svg`, and from the zones' markers when it draws some. It never writes into `zones/`, so a change of one makes no finished map stale and opens no ticket.

- `mg compose --target addon <map>` is the same as `mg compose-addon` (section 41), which the map pack calls.
- `mg compose --target bg-wiki <map>` makes the picture for BG-Wiki, `targets/bg-wiki/<zone>-<id>.png` in the work root. It is not committed, and nobody is told when one on the wiki is old, after a change of the map or of its markers: whoever uploads makes it first.

| key | what it says |
|---|---|
| `format` | 1 |
| `about` | for people: who uses it, and why it leaves out what it does |
| `output` | `addon`: the two files of section 41. `png`: one picture of 2048 px with 256 colours, 0.7 to 1.4 MB, transparent outside the torn edge. `dat`: the same in all its colours, and the game's map file made from it (section 59). `png-full` and `svg` are for the packs (section 61). Another kind is one more function in `targets.OUTPUTS` |
| `leave_out` | what of the finished map it does without, by the names below |
| `markers` | the kinds of markers drawn on the map, by their names in `markers.json` and the exits' files. `layer:travel` and `layer:shops` are all that the addon shows on that layer, with its pictures. None for the addon, which draws them itself |
| `icon_size` | px of the 2048 px map for one of an icon, 2 without it. Or one size for each name in `markers`, and for single kinds of a layer by their names in `markers.toml`, which come first: `{"layer:travel": 1.5, "airship": 1}` |
| `box_end` | `[right, bottom]`: the px of the 2048 px map that the box of section 57 ends before when it stands past the right one, for a target whose window covers what is past them. Without it the box stays where `map.svg` has it |
| `icons` | pictures for kinds that the addon has none for, with the px that is on the place. The others come from the addon's own table, `addons/remapster/data/markers.toml` |

| name | in `map.svg` | section |
|---|---|---|
| `title` | `title` | 43 |
| `compass` | `compass` | 45 |
| `banner` | `ornaments.gen.banner` | 41 |
| `legend` | `ornaments.gen.legend`, with the clip that ends the grid at it | 57 |
| `grid-letters` | `grid.letters` | 44 |
| `paper` | `texture` | 47 |
| `torn-edge` | the clip and all else that `edge.off` takes away | 49 |
| `ships` | whatever has `data-live` | 41 |

These are all there are (`targets.PARTS`), and a name that nobody knows stops the command. When compose puts something new on the map that the addon should not get, it needs a name here and a place in `addon.json`.

**The markers** lie over the drawing and under the names, with the paper on top. Their places are those the addon has (`tools/addon/rules.py`). For BG-Wiki they have twice the px of their icons, since a page of the wiki shows the map at about 800 px. Nothing moves out of the way of a marker: of 469 chests and coffers 9 touch a name, its line or an arrow, on 4 maps, and the name stays readable.

**BG-Wiki** gets the vortices, the Cavernous Maws, and the chests and coffers, also those whose places come from the community mapping effort (Akaden, 2026-12-30). The icons of a chest and a coffer are the first addon's, in `assets/markers/`. It is a PNG because the wiki takes no SVG and makes no previews of WebP. Its admins are asked for SVG.

## 57. Signs at many ways into one zone, their box, and names at vortices and Maws: `signs.py`

Added 2026-12-30, decided by Akaden and Spalose. How it looks is in the style guide (E-12, N-02).

**A step of its own.** `mg signs <map or zone>` (or `--finished`, and `--dry` to write nothing) finds the places and writes the map's `signs.json`; compose reads that file and draws, and looks for no place itself. A run takes the step before it composes the finished map, in this order: signs, title, compass, box, so that title and compass keep off the signs and the box off all of them. A map without the file is composed as before. `map.svg` and the stencils say nothing of places, and no role gets the file.

**Which ways.** `signs.FROM`, four, is the one place with the threshold. The ways counted are the entries `zone`, `zone_1` ... of `exits.json`, those of one map into one zone. Ids and places come from the zone lines (`exits.generated.json`). Where only the zone lines reach the threshold, or an entry of `exits.json` has no place, the step says so and makes no sign: the editors' list decides.

**Where a sign stands.** At the end of the way past its exit, the point where the way has faded out, turned as people walk out, as wide as the way. compose then draws the way whole up to the sign and nothing behind it but a wall that runs on there. Where a wall or a shore runs at that point, the sign goes back along its way, by at most 24 px (`BACK`), until bracket and light are clear of it; the sides of a covered way are none (2026-12-31; 51/0, 61/0). A way that compose does not fade, since it is too short or floor of the map runs on under it, has its sign 9 px past the zone line (`PAST`), turned as the way starts there (`beyond`; 51/0, 79/2). A zone line without a way of its own has its sign where its label has the place and the arrow, and the step names it: somebody should look. No sign lies on a number that somebody put by hand. It also names a sign on a symbol or a name.

**The number** is the one of the exit label (section 51), under the same condition. It always stands behind the bar of the bracket, its broad flat side, which looks away from the way, and in the middle of the bar, never beside an arm (Spalose, 2026-12-31). Where a line, a symbol or a name is in the way, or another sign or number is too near, it goes farther out, by at most 12 px (`FARTHEST`), else along the bar to a free place, by at most 12 px (`ALONG`). Where nothing is free it stays in the middle, where it covers least, and the step names it (`number_place`, `numbers_on_something`). A sign moved by hand takes its number along; the step looks whether it covers something there. A number put by hand stays. ~~Behind the bracket or beside it, whichever was freer.~~ What it covers is measured px by px (`fine`). `compose.poly_part` fills the widest shapes first: before, the ground inside a closed line took away what stood in there. The outline of a wood is no line, since its trees keep clear of the signs (124/0). compose takes it as it is on that day, not from the file.

**The box** stands top right wherever there is room for it (Spalose, 2026-12-30): up to 256 px down the edge, so also below the title, and up to 64 px in from it (`signs.BELOW`, `signs.ASIDE`). Else it takes the corner with the most room round it, by the same limits, else the free place nearest to any corner. It keeps off the floor, the drawing, the names, the title and the compass. A name is on one line or on two, whichever brings the box nearer to its corner. Only if it fits nowhere does it get 85 %, then 70 %. A box moved by hand stays where it is. If none is free there is none, and the file says why. The lines of the grid end at it. In `map.svg` it is `ornaments.gen.legend`, a target's part `legend` (section 56).

**The names in place of which the signs stand** stay in `labels.json`. compose does not draw them, nor their arrows, nor leaders and arrows in the decor with the id `leader.<zone line>`, `arrow.<zone line>` or `exit-arrow.<zone line>`. `signs.replaced(bundle)` gives their ids. Taking the file away brings them back.

**Landmarks that are the signs** (`signs.DOORS`). On Batallia Downs (105, 84) these are the mounds with their `burrow-door` stencils; on Beaucedine Glacier (111) the towers, `tower-beaucedine`, since a sign never covers a landmark (Spalose, 2026-12-30: no brackets there, the towers themselves are fine). The step takes the one nearest to a zone line and puts only the number over it, a little higher or to a side where a line runs there (`number_over`), `"kind": "door"`. An exit with no door near, that on the island, keeps the arrow of its label, `"kind": "arrow"`, with the number beside it. The rule for brackets does not hold for either. Before these stencils are in `decor.svg` the step makes no signs there and says so.

**Names at vortices and Maws.** The step gives every marker of `signs.MARKS` in `exits.json` that leads to another zone a label of the type `door` beside it, `teleport.<marker>:<zone>`, `-2` for a second one. It also does so for the markers `teleporter` and `undulating_confluence`, in the same lettering. Teleports that `exits.json` does not have, and Elevators to another zone, are the decorator's, in the same type. `compose.exit_labels` seeds these names into `labels.json` like the exit labels: from then on that entry counts, or that an editor removed it. The map has only the name; the addon draws the marker, and the BG-Wiki target too.

**`signs.json`**, everything in px of the 2048 px map:

```json
{"format": "remapster-signs/1", "units": "px",
 "generated": {
  "signs": {"exit.zone_line:z1f8": {"zone": 68, "n": 2, "at": [1104, 806], "turn": 90, "width": 15, "number_at": [1104, 830]}},
  "zones": {"68": {"colour": "#78aae6"}},
  "box": {"at": [1700, 200], "size": 1, "lines": 1},
  "names": {"teleport.swirling_vortex:24": {"...": "an entry of labels.json"}}},
 "by_hand": {
  "signs": {"exit.zone_line:z1f8": {"at": [1110, 812], "turn": 80}},
  "box": {"at": [300, 1800]}}}
```

| key | of | what it says |
|---|---|---|
| `at` | sign, box | the middle of the end of the way; the middle of the box; the foot of a door |
| `turn` | sign | which way people walk out there, in degrees: 0 east, 90 south |
| `width` | sign | px between the arms of the bracket, 15 to 72 |
| `number_at` | sign | the middle of the number. A sign moved or turned by hand takes its number along, unless this is set by hand too |
| `size`, `lines` | box | a share of the full size, above 0 and up to 2; 1 or 2 lines for a name |
| `hidden` | sign, box | `true`: not drawn. The name of a hidden sign does not come back |
| `zone`, `n`, `kind` | sign, generated only | the zone it leads to, the number on the day of the step, and what it is when it is no bracket |

- `generated` is the step's alone, `by_hand` the editors' alone: a box placed by hand leaves the step's own place in `generated`. `by_hand` counts first, key by key: with only `at` there, the rest stays as generated. With nothing by hand it is `{}`.
- To change something in a text editor: write it under `by_hand`, then `mg compose <map>`. A new run of the step keeps it, and so does `mg fresh`. An alternate has a `signs.json` of its own.
- A box with only `at` by hand takes `size` and `lines` from the step, and those can change at its next run. To keep the box as it is, put both under `by_hand` too.
- A sign by hand whose exit the map no longer has stays in the file and is not drawn; compose warns.
- What is wrong in `by_hand` (an unknown key, a word for a number) is named, and the map is composed without signs.
- The colour is the exit's `color` in `exits.json`. Without one a zone gets the first colour of `signs.COLOURS` that the map does not have yet. An editor sets it in `exits.json`.

**For the map editor** (remy): `signs.read(bundle)` gives the file, `signs.work_out(bundle, repo, hand)` what the step would write for this `by_hand`, and `signs.drawn(bundle, tokens, repo, doc)` each sign, number and the box as SVG with its frame in px, by the file or by `doc`, such as a change not saved yet. The editor shows the signs and moves them ([EDITOR.md](EDITOR.md)).

**The addon** gets the brackets as shapes and the numbers and the box's names as label data (section 41).
## 58. The jumps: `jumps.py`, `zones/<zone>/jumps.json`

Added 2026-12-30, chosen by Spalose for the two Riverne sites (29, 30; style guide E-13, E-14). There players get from island to island only by displacements, and the maps did not say which island each leads to.

- **Data of the zone, not a drawing.** `jumps.json` has each jump once, with its two ends: the map and the px of each, `needs` at an end where one has to have something, `"item"` or `"key item"`, and `bend` where a line has to lie another way. compose draws both maps from it, so the lines are the same on both, survive a run from nothing, and no role traces them. `jumps.py` says what each field means. Whoever wants another line edits the file and composes the maps again; the workflow counts the file for the maps it changes (section 48).
- **Where it is drawn:** `decorations.gen.jumps`, over all decorations and under the names, once all that takes a place of its own is made. So nothing moves out of the way of a line, no paper goes round it, and a map of a zone without the file comes out as before. The decorator's previews have the lines, the cartographer's do not.
- **The line** is the stroke `jump`, multiplied; its dashes are fitted, so that it begins and ends on a dash. **The glow** (`jumps` in the tokens) is made of 8 areas one inside the other, cut out where the dashes of any line lie: the red would sink into the light if it lay on it. They are shapes and no blur, so the addon draws the same ones and there is no vector version (section 41).
- **The mark** at an end with `needs` is a common stencil, its middle on the end of the line: `sack` for an item, `key` for a key item (`jumps.NEEDS`). Until 2026-12-31 there was only the key, for both, and only on the map of that end; now every map that shows the jump has the mark (Akaden). Both have the glow of the red arrows (Spalose, 2026-12-30): `tools/style/build.py` makes it from `red_arrow.glow` (`arrows.relit`), compose lays it under every line and fades a wall that the middle of the mark crosses (`light_under`, `arrowfade.py`), and an editor's glow for the red arrows counts for keys and sacks too. The cord of the sack is light and not a gap, so that no dash shows through it.
- **A battlefield's way in and out** is a jump like any other (Akaden, 2026-12-31). The two of Riverne were left out at first.
- **An end on another map** is drawn at the same px, where the pale island of that map lies. That is right only for a zone whose game maps lie over one another px for px.
- **Nothing blocks.** `compose.json` has how many jumps the map shows (`jumps`) and what of the file could not be drawn (`jump_problems`).

## 59. The target dat: `datfiles.py`, `tools/mapdat/`

Added 2026-12-30, asked for by Akaden: our maps in the game's own map window, as in our DAT packs of 2022, without the Windows programs that made those. `mg compose --target dat <map>` writes into `targets/dat/` of the work root:

- `<zone>-<id>.png`, 2048 px in all colours
- `DATs/ROM/<n>/<n>.DAT`, made from it and laid out as XIPivot wants it. It needs the installed game, whose own file it starts from and never changes, and the program `mapdat` on the `PATH` or built in `tools/mapdat` (`cargo build --release`). Without one of them there is only the PNG, and a line says why

**`tools/mapdat`** is a program of its own, for anybody. [Its README](../../tools/mapdat/README.md) has the format of a map DAT. It writes DXT3, also where the game's file has a palette. Our old pack kept the palettes, and those maps came out beige: the colours went to the most frequent shades, and those are paper. Of 48 palettes of that pack none had more than 7 colours of 256 that are neither paper nor ink.

**Place.** The game draws the player's marker by the zone's scale and offset. The offset also stands in the DAT, as the corner of the map, and mapdat keeps it. Our px (0, 0) is that corner. So the map is on its place when all of it is drawn from its first px, `--start 0,0`; the game starts most of its own pictures one px of 512 lower. Checked on 2026-12-30 for the 616 finished maps that have a DAT: 610 have the same offset in `map.svg` and in the file. The DAT of the other six has (0, 0): 1/0, 3/0, 46/0, 58/0, 220/0 and 223/0, all of them ships.

**Which file.** The client's own table says it (`tools/gatherers/dat.py`), each time. `tools/mapdat/maps.tsv` is that table for people, with ids and paths only; `./mgpy -m tools.mapgen.datfiles` writes it anew after an update of the game. Maps that share a file, such as 133 and 189 with 275, are made once, for the map that the picture is named after. 46/101, 58/101, 220/101 and 223/101 have no DAT, as the game has no map there.

**Not in git:** PNGs and DATs. A DAT has 272 bytes of the game's file around our picture: names, sizes and the corner.

**The look** starts from the packs of 2022: the whole map with title, compass, letters and torn edge, and the addon's travel and shop markers. Akaden decided on 2026-12-30: the travel markers have 1.5 px for one of an icon. The shop signs have 1 px, as at 1.5 they hid much of a town, and so do the large blue signs of the travel markers: Residential Area, chocobo stables and porter, airship and ferry. The sizes stand in `dat.json` only. The torn edge stays see-through. The watermark that those packs had at the bottom is gone. Finished DATs may be published.

**Tested in the game** on 2026-12-30 in a copy of the client: 230/0, 100/0 (a palette in the game's own file) and 259/15. The map lies on the window to a tenth of a px, with the colours of the PNG (correlation 0.99). At 29 places in the three zones the marker was at most 6 px of 2048 off. That is the game's rounding to 512 px: with its own files it puts the marker on the same spot of the screen, to one px.

**Brightness.** The game shows its own maps at half the brightness of their pictures. That comes from sixteen colour bytes in the DAT, 7F in every map of the game. mapdat writes FF, so our maps show as the PNG is (Akaden, 2026-12-30). Measured in the game with 100/0 and 230/0: byte / 255 is the brightness, nothing clips at FF, and markers, Wide Scan and the map list look as before. Maps that nobody replaced stay at half, and so look dark beside ours.

## 60. The DAT pack: `datpack.py`

Added 2026-12-31, asked for by Akaden for the beta of 2027-01-01. `mg datpack [--out FOLDER]` makes one zip with all finished maps as map files of the game (section 59), for XIPivot. How to make and release it is in [docs/dat-pack.md](../dat-pack.md). It publishes nothing.

**What is in it.** One folder, `remapster-maps`, which players put into XIPivot's `DATs`: `ROM/<n>/<n>.DAT`, `README.txt` for players (`assets/datpack/`), `MAPS.txt`, which says which file is which map and which maps are not in the pack and why, and `licences/`. XIPivot looks only at folders `ROM*` and `sound*`, so the texts may lie beside them. One zip serves both launchers. The name has the number of this set of maps (`zones/version.txt`), which is the fourth of the addon's version: `remapster-maps-dat-2.zip`. `packs.json` beside it and the README have the commit, and only a clean checkout can be packed. The same commit gives the same bytes.

**Which maps.** Every map with a `map.svg` that has a file in the game. A map marked `same_as` a finished one gets that picture too, in its own file, when the game has the same scale and offset for both: these are the ships, 47/0, 59/0, 221/0 and 224/0 to 226/0. All other files of the game stay out, with a reason from `zone.json`: `empty`, `part_of`, an overview of several zones, or not finished.

**When it stops.** There is no zip when

- a finished map does not compose, or its file belongs to another map
- the installed game has other map files than `tools/mapdat/maps.tsv`. Otherwise an update of the game could lose maps without a word
- a DAT is wrong: its size, its name, its corner against the game's file and against `map.svg`, its brightness, anything else in it that is not the game's own around the picture
- the picture in a DAT is not the map's: it is decoded and compared with the PNG, on the whole (at most 4 of 255) and in each of 16 by 16 tiles, so that a missing sign counts too
- two DATs are the same, or the finished zip, read again file by file, is not what was checked

All maps are tried first, and all that is wrong is said at once. The check is written anew and shares no code with `mapdat`, which made the files.

**The box at the exits** (section 57). The game's menu covers the last 130 px of the map window at the top right, and there the box stood on 18 of the 20 maps that have one. Akaden decided on 2026-12-31 that it moves, in this target only. It may not go to the very bottom instead: the chat log covers that, from about px 1872 when the bottom of the map is in view (seen on 61/0 the same day). So `box_end` in `dat.json` is `[1895, 1871]`. `signs.move_box` takes a box that reaches past the right one out of `map.svg` as it is and looks for its place again by the rules of section 57, with the field ending at those px, and also clear of the target's own markers. 16 of the 18 stay at the top right, further left or below the title; on 61/0 it stands at the bottom right, just above the chat log, on 111/0 at the top left. The box of 51/0 stays at the bottom left, under the chat log: the only free place above it is squeezed between the title and the name of the sea. `signs.json`, `map.svg` and the addon's files stay as they are. For an alternate it needs the built `drawing.svg` and `decor.svg` (section 46), which git does not see. If no place is free, or `map.svg` is older than `signs.json`, the box stays and the command says so.

**Markers.** The pack shows only travel and shop markers, none of them from the community's 893 positions (checked on 2026-12-31, 821 markers).

## 61. The PNG pack and the SVG pack: `pack.py`, `plainsvg.py`

Added 2027-01-01, asked for by Akaden. `mg pack png|svg|dat --out DIR [<map> ...]` makes one pack of all finished maps to download. It publishes nothing. `dat` is `mg datpack` (section 60).

**What it leaves in DIR.** One zip or several, and `packs.json`, which says of each zip its name, kind, size, SHA-256, number of maps and commit (`tools/addon/packsjson.py`). A second run into the same folder replaces the entries of its own kind and leaves the others. With maps named it is a trial: the zip has `trial` in its name and in `packs.json`. It needs a clean checkout and no game. The same commit with the same `rsvg-convert` gives the same bytes.

**The maps** are made from the target `bg-wiki` (section 56), so both packs show its markers: chests, coffers, Cavernous Maws and vortices. What differs for a pack is in `pack.KINDS`.

- Each finished map has one file. An alternate has a drawing of its own in `map.svg`, so it has its own file. A map marked `same_as` or `part_of` another has none, and `MAPS.txt` lists it with the file that shows it, as the addon shows that drawing for it.
- A file is called as the title says: zone, map number, and the map's own name where it has one (`Castle Oztroja - Map 7.png`). A `#` goes, and so does what Windows does not allow. Two maps with one name stop the command.
- In each zip is one folder, `remapster-maps-png` or `remapster-maps-svg`, with `README.txt` (`assets/packs/`), `MAPS.txt`, `ART-LICENCE.txt` and `maps/`.

**The PNG pack** has every colour of the map, at 2048 px. The grain of the paper is noise, so a file has about 6.6 MB, and no other way of packing PNGs got more than 1% off that (measured with each filter and level). All maps are over 5 GB, and a release on GitHub takes files of 2 GB at most. So there are four zips, by regions of `zones/world.json` (`pack.PARTS`). They have the same folder and the same `MAPS.txt`, and can be unpacked in one place. A region that is in no zip stops the command, and so does a zip that is too large.

**The SVG pack** has no picture in it. `plainsvg.make` takes the shapes that `map.svg` has for the addon in place of its pictures (section 41), and then:

- **Paper.** The sheet goes, and the flat paper stays as a plain background. Without any, a map cannot be read on a dark page, and the fades of the sea and of ways are patches, as they are shapes in the colour of the paper.
- **Paper round names** on dark ground is part of a mask in `map.svg`. Here it is a blurred copy of the names, under all lines.
- **Markers** exist only as PNG. They are traced: cut into 24 flat colours, each one shape. So is the wear of Tavnazia's banner.
- **Text** stays text. The fonts are in `fonts/` beside `maps/`, and each SVG names them with `@font-face`. Firefox, Chromium and Inkscape 1.4 find them when a file is opened from the unpacked folder (tried on 2027-01-01 with none installed). Inkscape does not find a file with brackets in its name, so `[wght]` is taken out of the names there. librsvg does not read `@font-face`, so programs that draw with it need the fonts installed.

`plainsvg.check` reads every SVG again out of the finished zip: no `image`, no `feImage`, no data, and no link but to itself and the fonts.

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
