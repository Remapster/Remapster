# Everbloom Hollow, map 86/2: cartographer, r0

A run for a regeneration ticket, with one remark and no findings.

## The remark
- `ticket-2026-12-31`: it holds, and is carried out. The brief's table "Hollows with water" lists both parts of the north-east hollow, (1108, 997) and (1104, 1011), as deep water. The walkable floor has its gap at the same place.
- The floor is cut out there, and the piece beyond it, on the way to 86/3, is now `floor-5`. The two parts are drawn as one pond.
- The pond reaches from wall to wall across the way. Its west and east shores (`wall-2`, `wall-4`) are light landing lines, so the way stays open. The north shore (`wall-3`) is an ordinary shore line under a narrow rock shelf. `wall-1` has one new point, where the east shore meets it.
- The pond colour is the decorator's to add; the shape is in the handoff (`hollow-is-pond`).

## Left as it was
- The rest of the cave, the pillar and the three open passages.
- `side-holes`: the wall runs past the four dark holes. The data has water in the one at (1120, 984) too, but it lies behind the wall, an unseen wall closes its mouth, and the table of hollows does not list it.
- Low rock steps and boulders inside the cave have no line, as on the game map. `svgq.py finish` lists 7 such drops, the tallest 1.6 yalm; lint, reach and doors are clean.
- The tiny level 1 piece at about (931, 1028) is the top of a boulder: it is not drawn as a level of its own.

## Unsure
- The pond: the water comes from the floor data alone. The game map and the 3D view show dry sand, and nobody has reported looking at this spot in the game.
- W-12 asks for one closed wall line round a pond. That would shut the way to 86/3, so I followed the remark.
- Whether people can wade through: the walkable floor stops at both shores.
- The passages: the game map draws a closed rim at all three, and a rock slab fills each in 3D. I followed the brief, which lists them as doors.
- The low rock steps: the style guide (W-05) asks for a line at about 1 yalm. A reviewer may want the longer ones drawn.
- The ways past the passages are straight. I did not measure the floor of the neighbour maps.
