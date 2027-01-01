# Mamool Ja Training Grounds, map 66/6, regeneration run, round r0

No remarks.

## Findings
- F003, fixed: each of the 26 footbridges has a solid line along its long side towards the hall (ledge-105 to ledge-130). It joins the two ends of the terrace edge. The faint lines under the bridges and the light floors stay as they were. This is also what the regeneration ticket asks for.

Nothing else in the drawing changed. In the handoff, the notes on the footbridges and corner shelves are up to date, and one that stood there twice is there once.

## Drawn
- The outline of the three halls and the tunnels follows the texture and height maps, not `walkable.geojson`, as the surveyor advised. The walls are natural, and the floor is natural ground.
- The six passages are open, with a short way past each. The four doors are open, `_1uh` inside this map too.
- In each hall: the terrace edges, the corner shelves half way up, and the ramp left open. The game map draws none of these.
- The low step in the east hall and six ledges in the tunnel chambers, each about 2 yalm high. Most of them are not in the traced lines.
- The south-west hall is the north hall mirrored, and the east hall repeats its corners, so their ledges are the north hall's lines moved. I compared them with the measured edges of each hall.

## Left out on purpose
- A line along the footbridges' side towards the cliff: at 5 px width two lines would close up.
- The rock shelves in the cliffs, and the kettle. The rings on the hall floors are tree trunks (F002, the decorator's).
- The low rock steps at the west side of the chamber at (1240, 925), 1.2 to 2 yalm.

## Tone
- The main floor is set to 0 yalm. mapgen's own value, -0.9, puts a hard seam across the north hall's terraces.

## Unsure
- Whether the footbridges look the same as on 66/4, 66/7 and 66/9. I have only this map in my folder.
- Whether the rock steps at (1240, 925) should have a line under W-05.
- Whether so many ledges at this scale (1.6 px per yalm) are too heavy beside the plain halls of the game map.
- `lint` reports free ends: the three ramps, the low step in the east hall and the ledges in the tunnel chambers. They are right.
