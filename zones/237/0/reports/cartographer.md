# Metalworks (237/0), cartographer, round r0

There were no remarks and no findings.

## What is drawn

- **West half:** the main hall at -2, the corridor under the gallery, the ring gallery with the wall walk, the side rooms and entrance hall at 0, and the walkways at 10 to 14.
- **East half:** the deck with its double parapet, the ledges round the gold buildings, and the ramps to the Cannonries.
- **Rooms:** Blacksmiths' Guild, the unnamed room 294, Gunpowder Room, Craftsmen's Eatery, Cid's Lab, Cermet Refinery, Darksteel Forge and the sunken room 310.
- What lies under another floor is dashed.

## Left out or moved on purpose

- The seven buildings the game map fills with gold have no outline (R-06). Their room groups are gone.
- The great cannon and the furnace's inner rings are left for the decorator.
- The game map's long outer line round the west half is left out: the data has nothing that it follows.
- Small pipes through the terraces, pilasters and buttresses are left out.
- Walls a few px apart, such as the two faces of one wall, are one line.
- The hall wall is open at doors and arches that lie under an upper floor's edge, so that the ways in show.
- The corridor past the exit is on `floor-L0`, not on `context`, because compose faded it into blots.

## Unsure

- Whether players can get onto the ring gallery. No way up was found. If there is none, its lines should be at half strength (F-03).
- Whether the outer line round the west half is wanted.
- Whether the corridor past the exit should fade out.
- Whether the many dashed lines round Cid's Lab are too much at normal size.

## Checks

`svgq.py finish` still lists loose ends (the banner walls, the open ends of the corridor past the exit, the sides of the stair before the President's Office, the two ends of its terrace), doors without a line (the gold buildings, and the lifts' _6lj and _6lk) and drops (most of them on the gold buildings, furniture and pipes).
