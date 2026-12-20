"""Wall and cliff lines straight from the zone's textured geometry (the visual meshes the texture map is drawn from).

A line is where a floor-ish triangle meets a wall-ish or cliff-ish triangle. detect.py finds those meeting segments in
3D, clean.py turns them into drawn lines (merging, dropping duplicates and crossings, joining ends, squaring corners,
dropping sub-pixel jogs and stubs and rounding to whole pixels, never moving a line otherwise), walls.py writes the
map's walls.svg. `extract build` runs it after the layer maps
(SPEC 30); `extract walls <map>` runs it alone.
"""
