"""Wall and cliff lines straight from the zone's textured geometry (the visual meshes the texture map is drawn from).

Two tracers: brick_wall_tracer.py (built walls: where a floor-ish triangle meets a wall-ish one) and rock_wall_tracer.py
(natural walls: the floor's own outline where the ground past it rises or falls away). detect.py holds what both read
the geometry with; clean.py turns their lines into drawn lines (merging, dropping duplicates and crossings, joining
ends, squaring corners, dropping sub-pixel jogs and stubs and rounding to whole pixels, never moving a line
otherwise); walls.py puts the two tracers' lines together and writes the map's walls.svg; measure.py counts how good a
set of lines is. `extract build` runs it after the layer maps (SPEC 30); `extract walls <map>` runs it alone.
"""
