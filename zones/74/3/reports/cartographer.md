# Arrapago Remnants, map 74/3: cartographer, r1

## This round
- F003, fixed: all 22 doorways are now short necks, 5 px long and 8 px wide, as on the other maps of the zone. The spaces on both sides stand apart, and their floors end at the neck. Nothing else changed.

## What I drew
- Two great halls, nine chambers and the ten corridors between them, all on `floor-L0`, laid floor with built walls. The shapes are those of the data. The walls follow the traced lines.
- Every joint between chamber and corridor is a neck 8 px wide between the lines, 5 px clear of ink; the doors are 6.4 px. The game map draws them as wide as the corridor; dungeon R-06 asks for the true width.

## Moved or left out on purpose
- The small nooks round the pillars along the chamber walls are straightened (W-07).
- No feet of pillars, also not the two traced loops in the middle of the west and the east chamber (`wall-te0252`, `wall-t6eceb`), no pedestals, no stubs of floor in the outer walls. The game map draws none of them; the pillars and platforms are now asked of the decorator (F001, F002).
- The three middle chambers stay closed to each other. I saw the wall with its pillar in 3D between the north and the middle one; for the south one I go by the surveyor and the game map.
- No exits: the map has none. The outline is closed.

## Reports of the tools
- `lint` and `reach` are in order; the island `reach` finds is the whole map, marked as meant.
- `doors` is in order: both are open.
- `drops` lists 88 short edges, up to 1.6 yalm high and mostly 1.6 to 1.9 long. They lie at the feet of the pillars and beside the stairs, and are left without a line.

## Unsure of
- The middle chamber lies 4 yalm lower than the rest. With the usual heights this gives no tone of its own, so only the decorator's stairs will show it. I left the heights as they are.
