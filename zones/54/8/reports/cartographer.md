# Report: 54/8, round r1

F001, fixed: the back walls and partitions of the six cells are now faint covered lines under the decks. The fronts keep their solid line and three door gaps each. Nothing else changed since r0.

## Drawn
- One natural outline round the two west caves, the corridors and the two east caves. It follows the walkable floor, with small nooks left out.
- Four rock pillars, three wooden platforms with their ramps, and the six cells of room 579 with their doors.
- Door-wide openings at the four gates, and a short way past each of the three passages to 54/11.

## Moved or left out on purpose
- The traced loop that cut across the rock to (998, 1024) is replaced by the line along the floor's edge.
- Traced lines on the decks that follow overhanging rock or thin rails are left out, and so are the two hollows beside the north gate.
- Ramp feet are drawn flush with the deck fronts, 2 px short of their true end.
- Crates and barrels have no line. They are the drops that `finish` still reports.

## Checks
`finish`: lint, reach and doors are OK (10 of 10 doors open). Its drops check is not OK, for the crates above.

## Unsure
- The six cells are only 6 px wide each. They are true to the data, but may be too fine at normal zoom.
- The outlines of the cells are only their fronts and sides now, so `svgq room 579` finds only 1 and 13 % of the floor inside.
- The north-west deck is drawn as walkable, on the surveyor's word and the 3D view; the data calls it unreached.
- The ways past the north and east gates are dashed by compose. Rock overhangs roughly their first 20 px, then the ground is open.
