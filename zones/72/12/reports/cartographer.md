# Report, map 72/12, round r1

## Findings
- F001 and F004, fixed: the doorways at both exits, (864, 704) and (1344, 1120), have their door frames, with the middle open.
- F003, fixed: the two columns on each lower floor are drawn as small closed outlines.

Nothing else in the drawing changed.

## The drawing as a whole
- Two halls of the same shape, the south-east one turned by 90 degrees, each with its corridor to Caedarva Mire.
- The drop of 4.5 yalms inside each hall and all the narrow doorways are drawn, though the game map has neither.
- Left out on purpose: the terrace outside the arches and the bend past each exit. The stairs and the low platforms are for the decorator.

## Unsure
- The columns are small: with a 3 px line only a dot of floor shows inside. I cannot see the other maps of the zone from here, so I could not compare the size.
- The lower floors: neither the surveyor nor the height map shows a way back up.

## Checks
- `svgq reach` calls both exits shut because it expects an opening of 40 px. The doorways are open, about 7 px clear; the handoff marks this as meant.
- `svgq doors` finds no line across the doors, so they are open. Doors _20r and _20s lie far from this map's floor.
- The drops listed are posts, pillar bases and the terrace that is left out.
