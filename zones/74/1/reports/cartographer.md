# Cartographer's report, map 74/1 (Arrapago Remnants), round r1

## This round

- F001, F004: the four column outlines in the middle of halls are taken out and the floor is closed there. The decorator draws the columns.
- F005: the three doorways of the north corridor are necks 5 px long, like all the others, no longer gaps in one line.

The rest of the drawing is as in r0. There were no remarks from the editors.

## Drawn

- 20 square halls and the corridors between them, on one level, all with built walls and laid floor. Positions are those of the traced lines, straightened. Every traced wall of a hall or corridor has a drawn line along it.
- Five area groups: the north corridor and the northwest, northeast, southwest and southeast halls. The area names are only for the drawing; the game names none.
- The composition is that of the game map. The outlines were built by `scratch/build.py`, so the walls have new ids.

## Different from the game map, on purpose

- **Doorways** have their true width, 6 px clear for doors of 6.4 px. The game map draws them as wide as the corridor.
- **North corridor**: three door frames cross it, at y 864, 928 and 992. The game map leaves them out.

## Left out

- The half columns along the hall walls, all columns, the blind niches and the four dummy doors.
- All level 1 pieces of the brief: cornices and pillar tops that nobody reaches.
- Ledges round the teleporter bases (1 yalm, walked on) and at the plinths and stair sides in the corridors (up to 1.4 yalms, under 2 yalms long each). `svgq finish` still lists 48 of these as drops.

## Unsure

- The height tone changes along a slightly slanted edge in the north corridor, near y 890, in the middle of a flight. compose makes it; the drawing has no line there. The other halls, 8 to 20 yalms high, all get one tone. The three heights are left as mapgen sets them.
