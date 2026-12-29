# Arrapago Remnants, map 74/2: cartographer, r0

There were no remarks and no findings to answer.

## Drawn
- Four halls, the crossing and the four corridors, as built floor with straight walls. All of it is on `floor-L0`; the upper pieces in the brief are cornices, column tops and towers.
- The two lower terraces at the south halls, each with the round-ended edge of the hall above it as a ledge. The drop is 4.5 yalms. The game map leaves this edge out.
- All twelve joints of the corridors as doorways, about 4 yalms wide. The four doors of the brief are among them. The game map draws the corridors at one width.

## Simplified or left out on purpose
- Between two corridor pieces the data has a neck about 6 px long. It is one wall line with an opening.
- The small nooks at the columns of the crossing are straightened.
- Left out: the columns on the terraces, the pillars of the arcades, and the paving, roof edge, rocks and towers beyond the arcades.
- No line at the steps of about 1 yalm at the arcade, nor round the middle platform of the crossing (4.1 to 5.1 yalms).

## Checks
- `lint` finds nothing. `reach` reports the connected area and the two terraces, all marked as meant.
- `doors` lists the four doors as "no line": the openings are there, 9.6 px measured for a 6.4 px door.
- `drops` lists five steps of 1 yalm at the arcade, left without a line as above.
- The heights for the floor colours are as mapgen set them. The terraces get a shadow at the ledge but no tone of their own.

## Unsure
- Whether players can get back up from the terraces. No stairs or ramp were found, so no way up is drawn.
- Whether the editors want the doorways at the eight joints without a door, since the game map shows none.
