# Bhaflau Thickets, map 52/2, round r0 (regeneration ticket)

## Remarks and findings
- **bare-islets-paler**, and finding F001: done. The coasts of the two bare islets (wall-1, wall-3) are marked as a part nobody can reach and show paler. Their shapes are the same, and all other coast keeps its full strength.
- **drop-f6**: done. The new ledge, ledge-38, runs along the points of the remark from wall-7 to wall-10, with no gap. Both walls and the floor got a point where it meets them; their shapes are the same to within half a px.
- The ticket's reason (scrub as bush, the signal tower) concerns the decorator's files. Nothing in the drawing changed for it.

Everything else is as in the last run.

## Moved or left out on purpose, from the last run
- The wooded high ground is left out, though the data counts it as floor.
- The islet's east coast is moved out by up to about 60 px, so that land lies over two tunnels.
- The islet has a second ledge at x 792 that the game map does not draw (a drop of about 2 yalms).
- The two tents in the south hollow are plain floor.

## Unsure
- The ledge at x 792: the simulated walker finds it one-way, down to the west. I know of no try in the game.
- The valley's south-east edge, from (1064, 1212) to (1114, 1230): only the game map shows it.
- The islet's south-west edge: the ground goes on flat there.
- Whether the hollow on the islet holds water.
- Where the south tunnel leads.

## Checks
- I looked at the preview of the whole map, and closely at Tandjana Islet beside the game map.
- `svgq.py lint` names five open ends: four of the coast, one at the pool.
- `svgq.py reach` names nothing but what the handoff says is meant.
- `svgq.py doors` names all three doors; see the handoff.
- `measure.py drops` lists 131 drops beside walked floor with no line. The tallest are at the tunnels and the high ground. I did not go through them again this round.
