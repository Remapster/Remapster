# zones

One directory per zone, with fixed file names, so tools and people find a zone's data without a lookup. The map generation spec defines it: [docs/mapgen/SPEC.md](../docs/mapgen/SPEC.md), sections 4 and 5. Add new names here when a stage starts writing them.

```
zones/<zone>/                zone-wide files (npcs.json, icons.json: names reserved)
zones/<zone>/map<N>/         per-map files; N is Remapster's 1-based map number (151_1 is zones/151/map1)
  frame.json                 the map frame: record, transform, bounds, grids, levels
  heightmap.L<k>.webp .json  height per level, 8-bit; the sidecar holds min and max in yalm
  walkable.geojson           walkable pieces, interiors, water, unreached components (map units)
  edges.geojson              outline and inner edges
  features.geojson           doors, zone lines, lifts, sub-area boxes, markers
  stairs.geojson             stair regions found in the texture map
  brief.md                   generated facts for the drawing agent
  texturemap.L<k>.webp .json textured top-down render per level        not in git (Square Enix data)
  texturemap.full.webp .json the same with no cut                       not in git
  gamemap.webp .json         the client's own map, decoded              not in git
  drawing.svg                the agent's drawing
  labels.json                the agent's labels (ornament entries)
  map.svg                    the composed map, committed after review
```

Rules:

- **Map directories.** Every per-map file goes in `map<N>/`, even for a zone with one map.
- **Images.** Every stored image is lossless WebP. Images over 16383 px a side are tiled as `<name>.<row>_<col>.webp`. Each image has a sidecar `<name>.json` that gives its frame and resolution.
- **Caches.** Collision triangles, Recast spans and check output stay in `build/mapgen/<map>/`, not here.
- **Existing files stay where they are for now:** `metadata/zones`, `metadata/ornaments`, `metadata/mapgen` and `img/maps`.
