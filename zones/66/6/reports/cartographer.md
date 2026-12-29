# Mamool Ja Training Grounds, map 66/6, round r0

There were no remarks and no findings to answer.

## Drawn
- The outline of the three halls and the tunnels follows the texture and height maps, not `walkable.geojson`, as the surveyor advised. The walls are natural, and the floor is natural ground.
- The six passages are open, with a short way past each. The four doors are open, `_1uh` inside this map too.
- In each hall: the terrace edges, the corner shelves half way up, and the ramp left open. The game map draws none of these.
- The low step in the east hall and six ledges in the tunnel chambers, each about 2 yalm high. Most of them are not in the traced lines.
- The south-west hall is the north hall mirrored, and the east hall repeats its corners, so their ledges are the north hall's lines moved. I compared them with the measured edges of each hall.

## Left out on purpose
- The 26 footbridges, about 13 by 4 px each: the terrace runs on over them.
- The rock shelves in the cliffs, the kettle and the rings on the hall floors.
- The low rock steps at the west side of the chamber at (1240, 925), 1.2 to 2 yalm.

## Tone
- The main floor is set to 0 yalm. mapgen's own value, -0.9, puts a hard seam across the north hall's terraces.

## Unsure
- Whether the editors want the footbridges to show, for instance as small landmarks by the decorator.
- Whether the rock steps at (1240, 925) should have a line under W-05.
- Whether so many ledges at this scale (1.6 px per yalm) are too heavy beside the plain halls of the game map.
- `reach` reports the 13 corner shelves as islands; the handoff marks them as meant. `lint` reports the free ends at ramps and slopes, which are right.
