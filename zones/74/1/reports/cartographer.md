# Cartographer's report, map 74/1 (Arrapago Remnants), round r0

There were no remarks and no findings.

## Drawn

- 20 square halls and the corridors between them, on one level, all with built walls and laid floor. Positions are those of the traced lines, straightened. Every traced line has a drawn line within 3 px.
- Five area groups: the north corridor and the northwest, northeast, southwest and southeast halls. The area names are only for the drawing; the game names none.
- The composition is that of the game map. The outlines were built by `scratch/build.py`, so most walls have new ids; only the four columns keep their traced ones.

## Different from the game map, on purpose

- **Doorways** have their true width, 6 px clear for doors of 6.4 px. The game map draws them as wide as the corridor.
- **North corridor**: three door frames cross it, at y 864, 928 and 992. The game map leaves them out.
- **Four thick columns** in the middle of halls are drawn, as they cover about 12 square yalms, over the 9 of W-08.

## Left out

- The half columns along the hall walls, the thin columns, the blind niches and the four dummy doors.
- All level 1 pieces of the brief: cornices and pillar tops that nobody reaches.
- Ledges round the teleporter bases (1 yalm, walked on) and at the plinths and stair sides in the corridors (up to 1.4 yalms, under 2 yalms long each). `svgq finish` still lists 48 of these as drops.

## Unsure

- Whether the editors want the four columns, as the game map has none. At this size each is a small dark ring.
- The height tone changes along a slightly slanted edge in the north corridor, near y 890, in the middle of a flight. compose makes it; the drawing has no line there. The other halls, 8 to 20 yalms high, all get one tone. The three heights are left as mapgen sets them.
