# tools/mapgen

Generates Remapster SVG maps from the game's own data. The design is in `docs/mapgen/SPEC.md`; this is build step 1 of its section 12: the POC's walkable method behind the bundle formats, plus the check.

Run from the repo root (needs numpy, shapely, scipy, pillow and `rsvg-convert`):

```
uv run --with numpy,shapely,scipy,pillow,pyyaml python -m tools.mapgen all 245
uv run --with numpy,shapely,scipy,pillow,pyyaml python -m tools.mapgen regress
uv run --with numpy,shapely,scipy,pillow,pyyaml python -m unittest discover -s tools/mapgen/tests -t .
```

Stages: `frame`, `collision`, `walkable`, `refs`, `assemble`, `check` (`all` runs them in order). A map key is the zone, with `_<n>` for the nth Remapster map of a multi-map zone (`151_1`). The client is read-only and defaults to the gatherers' install path; `--client` overrides it.

Output goes to `build/mapgen/<map>/`: `frame.json`, `collision.npz`, `geometry/*.geojson`, `ref/`, `out/<map>.svg` and `.png`, `check/` (report, overlay, diff) and `log.txt`. `regress` runs 151_1, 230, 235 and 245 and compares them with `baselines.json` in `build/mapgen/regress.md`.

Renders and decoded images are Square Enix data: they stay in `build/` and are never committed. `collision.py` is GordianXI-derived (MIT), see `THIRD_PARTY.md`.
