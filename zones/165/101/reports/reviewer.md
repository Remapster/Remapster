# Review r0 of Throne Room, 165/101

All 29 cells were looked at. One finding, low: the first step of the hall stairs ends 4 px clear of its side walls (E-8).

## Routes

The map has no exit and no passage, so the walk starts on the largest floor, the throne room.

- Throne room to the west hall and the dais: G-8, F-8, E-8, D-8, C-8. The stairs read as the only way up; the ledges beside them read as closed. They match the texture and the 3D view. Raised: the loose ends of the first step (low).
- Throne room to the terrace: G-8, H-8. The door _4l2 is open and the braziers leave the way free.
- Terrace to the bridge: H-8, I-8, J-8. The gap in the porch wall is the arch. Cleared up: the floor data runs across the rest of that wall, but the 3D view shows pillars with sills between them and the height map has steps of over 1 yalm there.
- Outside the porch to the ends of the two side walks: I-8, I-7, H-7 and I-8, I-9, H-9. Both are dead ends, closed at x 972 where the data stops.
- Bridge to the end platform: J-8, K-8, L-8, M-8. Both flights lie on the steps in the texture. The end is closed at x 1676, where the data stops and no exit lies.

## Checks

- reach, lint, doors, labels, leaders and decor-check report nothing. The one island reach names is the whole arena, which has no exit; the reason in the handoff no-exit is right.
- drops: the lines it lists are braziers, spikes on the parapet and the slope outside. None needs a ledge.
- There is no game map, so landmarks could not be compared with one.

## Unsure

- The slope outside the parapet (I-7 and its south side) is left as bare paper. I agree: the parapet rises over 1 yalm where I measured it, and a single arena shows only the arena and its rim (T-06). The floor data joins the north slope at L-8, across the parapet. Nobody has tried it in the game.
- The side walks may go on west of x 972 in the game. The data has nothing there.
- The hall lies 5 yalm above the throne room and the end platform 6 below, yet the floor has nearly one tone. That follows from the tone's smallest range (30 yalm each way), so I raised nothing.
