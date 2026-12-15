# tools/mapgen

Generates Remapster SVG maps from the game's own data. The design is in `docs/mapgen/SPEC.md`; this is build step 2 of its section 12: Recast bakes, reachability, levels, pieces, inner edges, heights and the R0 render, on top of step 1's bundle formats and check.

Run from the repo root (needs numpy, shapely, scipy, pillow, `rsvg-convert`, and g++ for Recast). Build Recast once; it is fetched into `build/third_party/` and checked against a pinned SHA-256:

```
uv run --with numpy,shapely,scipy,pillow,pyyaml python -m tools.mapgen build-recast
uv run --with numpy,shapely,scipy,pillow,pyyaml python -m tools.mapgen all 245
uv run --with numpy,shapely,scipy,pillow,pyyaml python -m tools.mapgen regress
uv run --with numpy,shapely,scipy,pillow,pyyaml python -m unittest discover -s tools/mapgen/tests -t .
```

Stages: `frame`, `collision`, `bake`, `reach`, `walkable`, `heights`, `render`, `refs`, `assemble`, `check` (`all` runs them in order). `bake` runs `build/third_party/bin/bake` on the main zone and on each sub-area; `reach` floods from the RID boxes and labels levels and pieces; `walkable` writes the fill, interiors, unreached and water components and the edges; `render` writes the R0 top-down views. A map key is the zone, with `_<n>` for the nth Remapster map of a multi-map zone (`151_1`). The client is read-only and defaults to the gatherers' install path; `--client` overrides it.

Output goes to `build/mapgen/<map>/`: `frame.json`, `collision.npz`, `nav/` (spans and reach), `geometry/*.geojson`, `heights/`, `render/` (`R0_full`, `R0_L0`, `R0_L1`), `ref/`, `out/<map>.svg` and `.png`, `check/` (report, overlay, diff, structure images) and `log.txt`. `regress` runs 151_1, 230, 235, 100 and 245 and compares them with `baselines.json` in `build/mapgen/regress.md`.

Renders and decoded images are Square Enix data: they stay in `build/` and are never committed. `collision.py` is GordianXI-derived (MIT) and Recast (Zlib) is fetched at build time, see `THIRD_PARTY.md`. Per-map settings and findings live in `metadata/mapgen/<map>.json`.
