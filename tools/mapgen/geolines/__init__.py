"""Wall and cliff lines straight from the zone's textured geometry (the visual meshes the texture map is drawn from).

Two tracers: city-wall-tracer (city_wall_tracer.py: built walls, exactly where a floor triangle meets a wall triangle)
and ray-tracer (ray_tracer.py: natural walls and cliffs, where rays sent out from the edge of the walkable floor hit).
detect.py holds what both read the geometry with; smooth.py makes a natural line of the rays' hits; combine.py puts the
two tracers' lines together; clean.py turns them into drawn lines (merging, dropping duplicates and crossings, joining
ends, squaring corners, dropping sub-pixel jogs and stubs and rounding to whole pixels, never moving a line otherwise);
walls.py runs all of it and writes the map's walls.svg; settings.py is what a trim may change about it, per layer;
measure.py counts how good a set of lines is. `extract build` runs it after the layer maps (SPEC 30); `extract walls
<map>` runs it alone.
"""
