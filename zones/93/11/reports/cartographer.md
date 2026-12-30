# Ruhotz Silvermines, map 93/11: cartographer, round r0 of the run of 2026-12-29

## Remarks
- rubble-heap-solid, done: the solid part of the rubble heap in H-8 is a small rock now, one closed natural outline (wall-4, 13 by 13 px, x 1023 to 1036, y 1024 to 1037), with the floor cut out inside. The low foot round it stays floor, open on all sides. The handoff rubble-heap-floor is corrected. Nothing else in the drawing changed.

There were no open findings.

## Drawn
- One floor of natural ground: the cavern, the west and south tunnels, and the east tunnel with its chamber. All walls are natural rock.
- The pool's shore and the rock round it, with the short opening to the north that the game map shows. The pool has no floor; its water is the decorator's.
- Both passages (to 93/10 and 93/14) open, with a short way past each boulder door, its sides solid and fading out.

## Moved or left out on purpose
- The traced lines were simplified and moved to the edge of the walkable floor, by a few px. The gap in the south tunnel's wall is closed (wall-teacdc is now part of wall-tc92cc).
- Left out: the cleft north of the pool (wall-tab146), the traced line on the rubble heap (wall-t69a53; wall-4 takes its place) and the rock shelf (wall-t2e9ae).
- The game map lies about 6 to 10 px off to the south-east; positions follow the data.

## Unsure
- **Rubble heap.** The outline joins the points where the tester was stopped. Two spots are less sure: the west side has only one such point, so its line follows the remark's size and the height map; and the tester's point (1031, 1034) lies 1 to 2 px inside the line, as a notch that small is left out (W-07).
- **Past the west door.** The bend to the south-west is read by eye from the 3D view, not measured.
- **North-west corner of the pool.** A strip of floor 3 to 5 px wide runs up beside the water. It is walkable in the data, so it is drawn, but the game map hardly shows it.
- **A small drop in the west of the cavern.** `svgq.py finish` lists a drop of 1.4 yalms, 2.8 yalms long, at about (1006, 976) with no line. It was there before and is left as it is, since rubble-heap-solid asks for no other change.
