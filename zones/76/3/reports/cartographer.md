# Report, map 76/3, round r1

## This round

- F003, fixed: the cross-shaped wall in the Centre Chamber is drawn, two lines of 24 px (wall-1, wall-2). I had left it out in r0 as thin screens; the 3D view shows solid panels that players walk round. The game map does not draw it.
- F002 is the decorator's, but my handoff caused it: it said the stairs run from wall to wall. It now says x 1018 to 1030.
- Nothing else in the drawing is changed. There are no remarks.

## What I drew

- Four halls, seventeen chambers and the corridors between them, all on level 0, as laid floor with straight built walls. Everything is joined; the map has no exit.
- The notched traced walls are ruled straight, as on the game map. The wall lines keep their traced ids.
- Every doorway is 8 px (5 yalm) wide, as wide as the doors in the data. The eight doors are open.

## Different from the game map on purpose

- The doorways are narrow. The game map draws them as wide as the corridor (R-06, dungeon).
- The cross in the Centre Chamber is drawn (F003).

## Left out on purpose

- Free-standing columns, the low bases in the halls, half columns, and the blank door niches.
- Stairs and teleporter platforms are plain floor; the handoff tells the decorator where they are.

## Checks

- Reach and doors are clear. Lint lists four loose ends: the free ends of the cross, which are meant. The one island that reach lists is the whole map, as there is no exit.
- The drops check still lists 128 drops, up to 1.5 yalm. All are under 2 yalm long and 4 to 7 px from a wall: feet of the columns along the walls. I drew none.

## Unsure

- Doorway width: the surveyor gives about 6.4 px, the data's doors are 8 px. I took 8 px for all, also where no door stands.
- The floor at 0 and at 4 yalm has the same tone in the preview, as the tone steps are 15 yalm. I left the heights as they are; only the stairs will show the climb.
- The area names in the drawing are my own; the data names none.
