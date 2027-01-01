# Metalworks (237/0), cartographer, round r0

## What was done with each remark

- **deck-step-north, done.** Two wall pieces stand on x 1342 at J-7, from y 904 to 910 and from y 933 to 941. The stairs are open between them. The height map and the 3D view show the same: the deck steps from 14 to 17 yalms, with a wall on both sides of the stairs.
- **deck-step-south, done.** The same at J-9, from y 1107 to 1115 and from y 1138 to 1144. The stairs are open between them.

## Changed without a remark

- **The channel of the great cannon (H-8).** The brief now lists it as a hollow with deep water, so it is a pond (W-12). Its edge is drawn as one closed line, (1037,1014) to (1119,1034), and the floor is left out of it. The last handoff said that the floor runs on there. That was wrong: in 3D it is an open channel with brick sides. The decorator fills it.

Nothing else in the drawing was moved. The remark cid-dot is the decorator's.

## Left out or moved on purpose

- The seven buildings the game map fills with gold have no outline (R-06).
- The side walls of the stairs at J-7 and J-9 are not drawn: the remarks ask for the pieces at the step only. The decorator can draw them with the stairs.
- The great cannon's other parts, the furnace's inner rings and the long line round the west half are the decorator's.
- Small pipes through the terraces, pilasters and buttresses are left out.
- Walls a few px apart, such as the two faces of one wall, are one line.
- The hall wall is open at doors and arches that lie under an upper floor's edge, so that the ways in show.
- The corridor past the exit is on `floor-L0`, not on `context`, because compose faded it into blots.

## Unsure

- Whether the channel at H-8 has water in the game. The data says so; the 3D view shows bare paving, but it never shows such water. If it is dry, it is a pit.
- How the decorator's landmark for the cannon fits the new line: this role does not see it.
- Whether players can get onto the ring gallery. No way up was found. If there is none, its lines should be at half strength (F-03).
- Whether the corridor past the exit should fade out.

## Checks

The preview was looked at round both stairs and round the channel, not over the whole map again.

`svgq.py finish` finds nothing cut off but the places the handoff says are meant. It still lists:

- 10 loose ends and 4 stubs. Two of each are the new pieces beside the stairs, and meant. The rest were there before.
- 15 doors, most of them in the gold buildings, which have no outline.
- 59 drops without a line, the tallest 2.5 yalms. They were there before this round and were not gone through again.
