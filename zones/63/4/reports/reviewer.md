# Review r0, map 63/4 (Lebros Cavern)

All 21 cells looked at. One finding, low: the ways past the passages at (800, 1024) and (736, 1280) have solid sides, the other five dashed ones.

## Checked and fine

- Doors: `svgq.py doors` flags _1rx, _1ry, _1rz, _jr0 and _jr1. The tunnel narrows to a neck there in the data, and the way is open (R-06).
- Drops: the lines listed at the passages are where the data was cut. The tallest other one, 3.3 yalm at (1108, 980), looks like a rock bump on the tunnel wall in the height map; I did not look at it in 3D.
- Height tone: the floor runs from about 30 to 40 yalm and shows no change of tone. One step of tone is 15 yalm, so this is as `mg tone` sets it.

## Unsure

- Lava: no class is named for lava in the style guide. The decorator used `rm-f-canopy`, a darker ochre. It keeps to M-04 and reads well, but the editors may want a class of its own.
- Lava pits: the data has an invisible floor across each of the six pits, so people may be able to walk over them. Nobody checked this in the game. The game map leaves the pits out.
- The two rock pillars in the lake are left out, as on the game map. Nobody reaches them.
