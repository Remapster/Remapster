# Ru'Lude Gardens, map 243/0, round r0

There was no feedback and no open finding. The map is drawn new from the traced lines and both trims.

## Earlier fixes, kept

- F003: the oval round the hall has an unbroken outer edge, rim line and inner edge on both sides, with the walk filled.
- F004: both west niches of the auction house are walled.
- F005: the corridor from the Quadrangle to the palace has no line across it at y 1008.
- F006: the sunk rooms show as outlines only, now dashed (F011).
- F007: the walls north of room 431 are joined runs.

## On purpose

- Buildings the game map fills with gold have no outline and no door gap (R-06): the palace, rooms 438 and 439. `svgq doors` and `svgq reach` therefore name doors _6ra to _6re and those floors.
- The oval ends at the hall instead of crossing the way, unlike the game map.
- Left out: the thin arch over the lower court, two small platforms the game map does not have, and traced lines of furniture and of the sunk rooms on the plaza.
- Three walls end free, as they do in the game: two at the auction house stairs, one beside the east stair.

## Unsure

- Whether the gold palace and rooms 438 and 439 should show their doors after all.
- Whether the oval should cross the way, as on the game map.
- On the east and west sides the oval's three lines are only about 6 px apart, because the walk is narrow there.

## Round r1

- F011: the outlines of rooms 431 to 436 and their back passages are dashed wherever the plaza lies over them. They moved from `interiors` to `walls-hidden`, the only way found to get them dashed. Two corners past the plaza's edge stay solid.
- F012: the arc and the oval's outer edge and rim are curves now, with the same course and ends.
- Unsure: `svgq room` no longer finds the outlines of the sunk rooms, as it looks for them on `interiors`.
