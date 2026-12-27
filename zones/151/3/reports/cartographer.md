# Castle Oztroja, map 151/3: run of 2026-12-27, round 0

The ticket asks for today's style guide. There are no remarks from editors and no open findings for the cartographer.

Changed:
- Both open ends: the floor past them is now 32 px long (was 20 px), to x 800 in the west and x 992 in the south. compose now runs the walls on beside it and fades the end (E-02, E-03). This also settles the earlier finding F001, which was addressed to compose.
- Pool: the wall line round it is taken out. The edge of a basin inside the floor is the decorator's (S-04). The round opening in the floor stays.
- The styles inside the drawing are those of today's `tokens.css`.

Looked at and left as it was:
- Walls: straight and built in the passages, closed across the ribs; in the hall they follow the wavy stone band, as on the game map. All of it is laid stone, so floor and walls keep the built classes.
- Holes and pits: none on this map. The pool is water and has no mark.
- Rooms: none. The hall is floor with walls (R-02).
- Tone: main floor at 39.8 yalm, as set in the last run.

Checks: lint, reach and doors are OK. The 12 drops still listed without a line are the lamp stands and the pool's stone rim, no ledges. Two more have the hall's wavy wall just beside them.

Unsure:
- The faded ends show to about x 805 and x 997, a few px further than on the game map. A length of 20 or 24 px gets no fade from compose.
- The pool's opening is at the water's edge (radius 15 px), not at the outside of the stone rim (about 20 px).
- The pool looks bare in the preview until the decorator has drawn its water and edge.
