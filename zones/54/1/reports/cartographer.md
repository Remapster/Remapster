# Report, cartographer, 54/1, round r1

**Round r1.** Seven findings (F001, F003 to F008), all fixed; what was done with each is in replies.json. There are no remarks. The rest of the drawing is as in r0.

**How it was drawn.** The floor comes from the walkable floor of the data, simplified; its edge is the wall line. Walls that run along a traced line carry that line's id. Drops inside the floor were read off the height map and drawn by hand.

**Changed or left out on purpose**
- Driftwood, crates and broken hull pieces in the water are left out, also where the data has floor on them.
- The feet of the arches and the pillars on the shore are closed rock outlines without floor.
- The three wrecks are plain straight shapes with floor. The steps on their decks are stairs, for the decorator. The hold of the middle wreck lies under its deck, with one hidden line at its end.
- Room 576 is only a doorway on a way people walk through: it is drawn as street, narrowed to the door.
- The ways to 54/4 are as wide as their doors.
- Past the two exits the tunnel goes on for a short piece, in `context`.
- Added to the game map: the north-east strip, the cave with trees, the tunnel system round it and the shore from (960, 600) to (1048, 760).

**What the checks still list**
- Ways "with no drawn floor" at F-8, F-11 and G-10 are water or the foot of the shore. At the four doors to 54/4 they are the ledges over the door frames.
- Loose ends (8): ledges that run out where the ground becomes a slope, and the open end of the north-east strip.
- Drops with no line: mostly driftwood, rock tops and steep but walkable slopes. The list was looked at from the top, not to its end.

**Unsure**
- Whether players reach the north-east strip. On the heights sheer rock at (915, 610) cuts it off, so its lines are pale.
- Whether the three islets (990, 740), (1124, 865) and (864, 1121) can be reached. Drawn as not reached.
- How people get into the hold of the middle wreck: no floor leads to its broken end.
- The shapes of the ways on to 54/10 were read from 3D views by eye, to a few px.
