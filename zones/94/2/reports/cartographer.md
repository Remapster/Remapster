# Report, 94/2 Windurst Waters [S], r0

Regeneration run. The drawing goes on from the last run; only the line of the Blacktea River was changed.

## Remarks and findings

- blacktea-south-end-open and F007: done. The line across the river's south end is gone. The banks are two lines now, wall-t475e6 (west) and wall-t475e6.1 (east), which stop apart at (1581,755) and (1613,755). Their course and the north end are as before.
- islet-paler-line: done in the last run and kept (wall-t28aa7).
- grove-yard-paler-lines: done in the last run and kept (wall-t8715a, floor-2).

## Drawn (from the last run)

- The road from Gingerberry Grove, the lakeside street, the south road and the path north to 94/1, bounded by their banks. The wooded land beside them is no floor here, as on the game map.
- The forked bridge, the Rhinostery's island with its lower south terrace, the deck in the east, the islet, the shore of the pond and the banks of the Blacktea River.
- Laid floor on the street, the bridges, the shops and the Rhinostery; natural ground on the roads, the grove and the islet.

## Different from the game map, on purpose

- The east arm of the forked bridge has a gap: it is broken in this zone.
- Only the west shop on the pond has a walkway.
- The Rhinostery's island reaches further north, to y 915, as in the data.
- Two stone gates are drawn that the game map leaves out.
- The Blacktea River follows its real course, which lies up to about 100 px east of the game map's in the south.
- The west of Gingerberry Grove is left out: the data has no geometry there. Short ends fade out at the edge.

## Left out on purpose

- Outlines for the gold buildings (R-06), and with them the Rhinostery's roof terraces and footbridge.
- Traced lines round trees, fallen planks, stands, garden beds and the terrain's straight ends, and shore of the water in the far east (x over 1670), which the game map does not show.

## Unsure

- Whether the editors want the west of Gingerberry Grove drawn after the game map although the data has nothing there.
- The river: its course is read from 3D views, a few px of error. In the south it lies under the ground; it could also stop near y 560 or follow the game map.
- Whether the road's south and west ends are open to players.
- Whether players can get to the grove's house. The walkable floor is missing there in an exact rectangle (x 576 to 704, y 736 to about 991), though the texture map shows ground and the house: this may be a gap in the data. Its lines are pale, as the remark asks.
- The game map gives the yard and the islet its floor colour. F-03 leaves such a case to an editor, so an editor should confirm both.
- Whether the river's water fades out at the south end: the water is the decorator's and not in this sandbox. The handoff river-banks asks for it.
- `svgq.py finish` still lists 19 drops with no line, and ways to 94/1 with no floor, in parts this run did not change. The drops were not looked at again one by one; the ways are the wooded banks of the handoff wooded-land.
