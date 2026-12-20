# zones

One directory per zone, with fixed file names, so tools and people find a zone's data without a lookup. The map generation spec defines it: [docs/mapgen/SPEC.md](../docs/mapgen/SPEC.md), sections 4 and 5. Add new names here when a stage starts writing them.

```
zones/<zone>/                zone-wide files (npcs.json, icons.json: names reserved)
zones/<zone>/map<N>/         per-map files; N is Remapster's 1-based map number (151_1 is zones/151/map1);
                             L<k> below is the 0-based level (0 is the lowest floor)
  frame.json                 the map frame: record, transform, bounds, grids, levels
  heightmap.L<k>.webp .json  height per level, 8-bit gray stored as RGBA; the sidecar holds that level's min and max in yalm
                             (compose's tone source, for every map; a map with trim.json also has layer maps, below)
  trim.json                  the surveyor's trim: layers and the geometry each removes (SPEC 16)
  <role>.notes.json          notes from people for the surveyor, cartographer or decorator on this map (SPEC 18, 21)
  <role>.status.json         that role's state, decisions, handoff to the later roles, approvals and history
  findings.json              every finding of the reviewer on this map, with its history and the roles' answers (SPEC 27)
  notes/<role>.md            the notes the role's agent kept for itself and for people, from its last run
  walkable.geojson           walkable pieces, interiors, water, unreached components (map units)
  edges.geojson              outline and inner edges
  features.geojson           doors, zone lines, lifts, sub-area boxes, markers
  drawing.svg                the cartographer's drawing: 2048 px, pieces grouped by area (SPEC 25; older maps 512, by layer)
  labels.json                the decorator's labels (ornament entries; in px when it says "units": "px")
  map.svg                    the composed map, committed after review
  map.png                    map.svg rendered by compose                not in git (rebuilt)
```

Rebuilt from the DATs, so never here: they go to the map's cache folder in the work root, `<work root>/cache/<zone>/map<N>/`
(`python -m tools.mapgen workdir` prints the work root; docs/mapgen/SPEC.md section 24):

```
  texturemap.L<k>.webp .json textured top-down render per level (Square Enix data)
  texturemap.full.webp .json the same with no cut
  gamemap.webp .json         the client's own map, decoded
  extract/                   the replay of trim.json: heightmap.<layer> and texturemap.<layer> per layer; floor.geojson,
                             the floor nobody walks (SPEC 18); water.webp .json, the water seen from above (SPEC 23);
                             walls.svg, each layer's wall lines traced from its trimmed geometry (SPEC 30)
```

Rules:

- **Map directories.** Every per-map file goes in `map<N>/`, even for a zone with one map.
- **Images.** Every image here is lossless WebP. Any image over 16383 px a side (in practice the texture maps at scale 3 and below) is tiled as `<name>.<row>_<col>.webp`, for example `texturemap.L0.0_1.webp`, and its sidecar lists the tiles. Every image has a sidecar `<name>.json` with its frame and resolution, and for a height map that level's min and max height in yalm.
- **Levels.** A level with no floor gets no file of any kind.
- **Committed**: `frame.json`, the geojsons, `trim.json`, the notes, status and findings files, the height maps, `drawing.svg`, `labels.json` and, after review, `map.svg`. Stages write them deterministically (sorted keys, floats rounded to 3 places, the same WebP settings), so a rerun leaves no diff. Nothing here shows Spalose's art.
- **Writes** go through a temporary file and a rename, so a file made read-only through a hardlink (the agent's sandbox) can still be replaced. `tools/mapgen/imgio.py` reads and writes the images; `zone_dir()` in `tools/mapgen/bundle.py` is the one place that maps a map key to its folder.
- **Caches and runs.** Collision triangles, Recast spans, renders and the extraction go to the work root's `cache/<zone>/map<N>/`; the agents' sandboxes, check output and run reports to its `runs/<zone>/map<N>/`. Not here.
- **Existing files stay where they are for now:** `metadata/zones`, `metadata/ornaments`, `metadata/mapgen` and `img/maps`.
