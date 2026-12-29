# Arrapago Remnants, map 74/4: cartographer, r0

No remarks and no findings this round.

## Drawn
- Two separate halves, each one floor on `floor-L0` with built walls: north and west halls, south and east halls. The south half is the north half turned by half a turn, as in the data.
- The walls follow the traced lines, straightened to whole px. The traced lines were broken at the doorways; they now meet the door frames.
- Fourteen doorways are open, those of doors _22b and _22c among them.

## On purpose
- Doorways are narrow, though the game map draws them as wide as the corridor. The frame is 6.4 px wide; drawn 8 px from line to line, so that the opening stays visible.
- The south and east half is floor with walls, not `interiors`, against the brief's warning: the game map draws it as street.
- Shut-door recesses, pillars and the low platforms have no lines. Stairs are left to the decorator.

## Checks
- `svgq.py finish`: lint and doors are in order. Reach reports the two halves as islands, as the map has no exit and they do not join. The drops it lists are pillar bases under 2 px wide.

## Unsure
- At a small zoom the short double lines at the doorways lie close together, with 2 to 3 px of paper between them. One shared wall line would be simpler, but would leave out the wall's true thickness.
