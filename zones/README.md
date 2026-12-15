# zones

One directory per zone, with fixed file names, so tools and people find a zone's data without a lookup. The map generation spec defines it: [docs/mapgen/SPEC.md](../docs/mapgen/SPEC.md), sections 4 and 5. Add new names here when a stage starts writing them.

```
zones/<zone>/                zone-wide files (npcs.json, icons.json: names reserved)
zones/<zone>/map<N>/         per-map files; N is Remapster's 1-based map number (151_1 is zones/151/map1);
                             L<k> below is the 0-based level (0 is the lowest floor)
  frame.json                 the map frame: record, transform, bounds, grids, levels
  heightmap.L<k>.webp .json  height per level, 8-bit gray stored as RGBA; the sidecar holds that level's min and max in yalm
                             (a map with trim.json keeps these in build/ instead: its layer maps are in extract/)
  trim.json                  the surveyor's trim: layers and the geometry each removes (SPEC 16)
  extract/                   heightmap.<layer> and texturemap.<layer> (not in git) per layer; floor.geojson, the floor
                             nobody walks (SPEC 18)
  <role>.notes.json          notes for the surveyor, cartographer or decorator on this map (SPEC 18)
  <role>.status.json         that role's state, decisions, findings, approvals and history
  walkable.geojson           walkable pieces, interiors, water, unreached components (map units)
  edges.geojson              outline and inner edges
  features.geojson           doors, zone lines, lifts, sub-area boxes, markers
  stairs.geojson             stair regions found in the texture render (colour or visual depth)
  texturemap.L<k>.webp .json textured top-down render per level        not in git (Square Enix data)
  texturemap.full.webp .json the same with no cut                       not in git
  gamemap.webp .json         the client's own map, decoded              not in git
  drawing.svg                the agent's drawing
  labels.json                the agent's labels (ornament entries)
  map.svg                    the composed map, committed after review
  map.png                    map.svg rendered by compose                not in git (rebuilt)
```

Rules:

- **Map directories.** Every per-map file goes in `map<N>/`, even for a zone with one map.
- **Images.** Every image here is lossless WebP. Any image over 16383 px a side (in practice the texture maps at scale 3 and below) is tiled as `<name>.<row>_<col>.webp`, for example `texturemap.L0.0_1.webp`, and its sidecar lists the tiles. Every image has a sidecar `<name>.json` with its frame and resolution, and for a height map that level's min and max height in yalm.
- **Levels.** A level with no floor gets no file of any kind.
- **Committed**: `frame.json`, the geojsons, `trim.json`, the notes and status files, the height maps, `drawing.svg`, `labels.json` and, after review, `map.svg`. Stages write them deterministically (sorted keys, floats rounded to 3 places, the same WebP settings), so a rerun leaves no diff. Nothing here shows Spalose's art.
- **Writes** go through a temporary file and a rename, so a file made read-only through a hardlink (the agent's sandbox) can still be replaced. `tools/mapgen/imgio.py` reads and writes the images; `zone_dir()` in `tools/mapgen/bundle.py` is the one place that maps a map key to its folder.
- **Caches.** Collision triangles, Recast spans and check output stay in `build/mapgen/<map>/`, not here.
- **Existing files stay where they are for now:** `metadata/zones`, `metadata/ornaments`, `metadata/mapgen` and `img/maps`.
