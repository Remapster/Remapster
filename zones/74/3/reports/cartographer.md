# Arrapago Remnants, map 74/3: cartographer, r0

No remarks and no findings were open.

## What I drew
- Two great halls, nine chambers and the ten corridors between them, all on `floor-L0`, laid floor with built walls. The shapes are those of the data. All walls lie within 8 px of the traced lines, 99 % of them within 3 px.
- Every joint between chamber and corridor is a wall with a gap as wide as the doorway (7 px; the doors are 6.4 px). The game map draws them as wide as the corridor; dungeon R-06 asks for the true width.

## Moved or left out on purpose
- The end wall of a corridor and the wall of the chamber beside it are about 5 px apart. I drew one line for both and let the corridor's side walls run on to it.
- The small nooks round the pillars along the chamber walls are straightened (W-07).
- No feet of pillars, also not the two traced loops in the middle of the west and the east chamber (`wall-te0252`, `wall-t6eceb`), no pedestals, no stubs of floor in the outer walls. The game map draws none of them.
- The three middle chambers stay closed to each other. I saw the wall with its pillar in 3D between the north and the middle one; for the south one I go by the surveyor and the game map.
- No exits: the map has none. The outline is closed.

## Reports of the tools
- `lint` and `reach` are in order; the island `reach` finds is the whole map, marked as meant.
- `doors` lists both doors as "no line": each has its opening, 9.6 px between the line ends by its count.
- `drops` lists 88 short edges, up to 1.6 yalm high and mostly 1.6 to 1.9 long. They lie at the feet of the pillars and beside the stairs, and are left without a line.

## Unsure of
- The middle chamber lies 4 yalm lower than the rest. With the usual heights this gives no tone of its own, so only the decorator's stairs will show it. I left the heights as they are.
- The doorways are narrow at normal zoom. If the editors want the look of the game map here, the gaps can be widened to the corridor's width.
