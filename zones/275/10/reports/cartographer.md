# Cartographer, 275/10, round r0

There were no remarks and no findings.

**Drawn.** The north, middle, south and east halls, the west corridors with their four octagonal chambers, and the corridors between them. All floor is laid stone, so every wall is built and straight. Shapes and positions are the data's; the game map agrees to within a few px, apart from the points below.

**On purpose**
- The corridor walls stand at the edge of the walkable floor (18 px apart). The traced lines 3 px further in are thin trim over the floor, not walls.
- The small frames and pillars in the chambers and doorways are left out, as on the game map.
- The slab ends that stick out of the halls are left out, as the surveyor suggested.
- The middle hall has its dividing wall, open at door _7m2, and its narrower waist. The game map draws neither.
- The five ways to other maps are open and run on 32 px. The way west (275/0) is drawn as a straight corridor, though the chamber of the next map begins right behind the door.
- Level 1 has no floor drawn: its pieces are tops of walls, frames and pillars.

**Checks.** `lint` and `reach` are OK. `doors` names _7mw because the corridor is open there over its whole width, and _pmh for the same reason. `drops` still lists 82 drops without a line. I read the whole list: by place, size and symmetry they are frames, pillars, wall and floor ornaments and the red cross, each at most 12 yalm long. I gave none a line. I judged them from the list and a few 3D views, not one by one in 3D.

**Unsure**
- The red cross in the east hall: plain floor on the word of the walkable data and the surveyor, though it looks like a hollow.

**Wall lines.** Walls run as long joined lines from opening to opening, so a line sits in one area group though it also bounds the next hall or corridor.

## Round r1

- F001, fixed: a wall closes the east hall's south corridor at door _pmh, joined to both side walls. Nothing else in the drawing changed.
- The brief changed only by my own handoffs; nothing to redraw.

## Round r2

- F003, fixed: the east hall's south corridor is open at door _pmh again and runs on 32 px in `context` (floor-11). This undoes F001 of round r1. F003 says the same door is open on 275/5, 275/9 and 275/14; I cannot see those maps from here.
- Unsure: no floor lies behind that door on any map of the zone, so the way past it stands for the door, not for floor in the data.
- compose had dashed the sides of floor-11 as covered. I set data-covered to no, as on the other ways of this map; how 275/14 has it I cannot see.
