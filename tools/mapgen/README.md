# tools/mapgen

Generates Remapster SVG maps from the game's own data. The design is in `docs/mapgen/SPEC.md` (v2, not built yet). The code here is v1 ([`SPEC-v1.md`](../../docs/mapgen/SPEC-v1.md)), up to its build step 4: the agent's candidates, its contract and stylecheck, and the full assemble (line classes, wobble, stencils, labels, `.art` copy-through and the hide hook), on top of steps 1-3 (Recast bakes, reachability, levels, pieces, edges, heights, R0 render, features, cuts, steps and exit ornaments).

Run from the repo root (needs numpy, shapely, scipy, pillow, pyyaml, jsonschema, lxml, `rsvg-convert`, and g++ for Recast). Build Recast once; it is fetched into `build/third_party/` and checked against a pinned SHA-256:

```
uv run --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml python -m tools.mapgen build-recast
uv run --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml python -m tools.mapgen all 245
uv run --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml python -m tools.mapgen regress
uv run --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml python -m tools.mapgen stylecheck 245
uv run --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml python -m unittest discover -s tools/mapgen/tests -t .
```

Stages: `frame`, `collision`, `bake`, `reach`, `features`, `walkable`, `heights`, `steps`, `render`, `refs`, `candidates`, `assemble`, `check` (`all` runs them in order; a single stage needs the ones before it, and `frame` alone resets what later stages add to `frame.json`). `bake` runs `build/third_party/bin/bake` on the main zone and on each sub-area; `reach` floods from the RID boxes and labels levels and pieces; `features` writes the RID boxes and markers, zone-line destinations and the exit ornaments; `walkable` writes the fill, interiors, unreached and water components and the edges, with door and exit cuts; `steps` writes step lines and flights; `render` writes the R0 top-down views; `candidates` writes what the styling agent decides (`agent/`); `assemble` draws the SVG from the geometry, the style file and the ornament file and carries hand work over from `img/svg/<map>.svg`. `stylecheck <map>` checks the agent's style file and exits 1 on errors (`assemble` runs it too). A map key is the zone, with `_<n>` for the nth Remapster map of a multi-map zone (`151_1`). The client is read-only and defaults to the gatherers' install path; `--client` overrides it.

Output goes to `build/mapgen/<map>/`: `frame.json`, `collision.npz`, `nav/` (spans and reach), `geometry/*.geojson`, `heights/`, `render/` (`R0_full`, `R0_L0`, `R0_L1`), `ref/`, `agent/` (`candidates.geojson`, `candidates.png`, `brief.md`, `stylecheck.json`), `out/<map>.svg` and `.png` (with `out/assemble.json` and, in fields, `out/hillshade.png`, linked from the SVG), `check/` (report, overlay, diff, structure images) and `log.txt`. `regress` runs 151_1, 230, 235, 100 and 245 and compares them with `baselines.json` in `build/mapgen/regress.md`.

Renders and decoded images are Square Enix data: they stay in `build/` and are never committed. `collision.py` is GordianXI-derived (MIT) and Recast (Zlib) is fetched at build time, see `THIRD_PARTY.md`. Per-map settings, findings and the hide hook's `hidden` list live in `metadata/mapgen/<map>.json`; the agent's decisions in `metadata/mapgen/<map>.style.json` (instructions: `agent/PROMPT.md`, schema `agent/style.schema.json`, classes `agent/classes.json`). `features` rewrites the `generated` section of `metadata/ornaments/<map>.json` only for maps that have a settings file or an ornament file (245 today); every map gets the bundle copy `ornaments.json`.
