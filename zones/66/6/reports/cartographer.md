# Mamool Ja Training Grounds, map 66/6, round r1

No remarks.

## Findings
- F001, fixed: the 26 wooden footbridges are drawn, each a small built floor with the gully's two sides faint under it. The terrace edges now open at each bridge. The places come from the planks in the texture map. I could not see 66/4 from here, so the likeness to it is to be checked.

## Drawn
- The outline of the three halls and the tunnels follows the texture and height maps, not `walkable.geojson`, as the surveyor advised. The walls are natural, and the floor is natural ground.
- The six passages are open, with a short way past each. The four doors are open, `_1uh` inside this map too.
- In each hall: the terrace edges, the corner shelves half way up, and the ramp left open. The game map draws none of these.
- The low step in the east hall and six ledges in the tunnel chambers, each about 2 yalm high. Most of them are not in the traced lines.
- The south-west hall is the north hall mirrored, and the east hall repeats its corners, so their ledges are the north hall's lines moved. I compared them with the measured edges of each hall.

## Left out on purpose
- Edge lines along the footbridges: at 5 px width they would close up.
- The rock shelves in the cliffs, and the kettle. The rings on the hall floors are tree trunks (F002, the decorator's).
- The low rock steps at the west side of the chamber at (1240, 925), 1.2 to 2 yalm.

## Tone
- The main floor is set to 0 yalm. mapgen's own value, -0.9, puts a hard seam across the north hall's terraces.

## Unsure
- Whether the footbridges look the same as on 66/4, 66/7 and 66/9.
- Whether the rock steps at (1240, 925) should have a line under W-05.
- Whether so many ledges at this scale (1.6 px per yalm) are too heavy beside the plain halls of the game map.
- `lint` reports free ends: the ramps and slopes, and ledges that end at a footbridge. They are right.
