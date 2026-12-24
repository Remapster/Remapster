# Metalworks (237/0), cartographer, round r1

## What was done with each finding

- **F002, fixed.** The two doorways onto the platform before Cid's Lab are clearly open, and the dashed wall below no longer runs through them.
- **F003, fixed.** The lab's west wall now reaches the walls north and south of it.
- **F004, fixed.** The floors and walls under the consulates' circles and beside the President's Office are drawn in, so that the gold covers them. The short walls beside the steps stay.

Nothing else in the drawing was moved.

## Left out or moved on purpose

- The seven buildings the game map fills with gold have no outline (R-06).
- The great cannon, the furnace's inner rings and the long line round the west half are the decorator's.
- Small pipes through the terraces, pilasters and buttresses are left out.
- Walls a few px apart, such as the two faces of one wall, are one line.
- The hall wall is open at doors and arches that lie under an upper floor's edge, so that the ways in show.
- The corridor past the exit is on `floor-L0`, not on `context`, because compose faded it into blots.

## Unsure

- F004 could not be checked under the gold itself, which this role does not see.
- Whether players can get onto the ring gallery. No way up was found. If there is none, its lines should be at half strength (F-03).
- Whether the corridor past the exit should fade out.

## Checks

`svgq.py finish` finds nothing cut off but the places the handoff says are meant. It still lists loose ends (the banner walls, the open ends of the corridor past the exit, the walls beside the President's Office), doors without a line (the gold buildings, and the lifts' _6lj and _6lk) and drops (the tallest are mostly on the gold buildings, furniture and pipes).
