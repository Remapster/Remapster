# Decorator, map 91/0, round r1

## Round r1
No open findings. The floorplan changed: five ledge gaps are closed and three field walls are longer (`lines-longer`). No tree, label or road touches them; every tree keeps the room it had. `decor.svg` and `labels.json` are as in r0.

# Round r0

No feedback from the editors. The work of the last run stays, except for the changes below.

## Changed for the ticket
- **Names of water:** Bastore Sea, Fountain of Promises and Fountain of Partings stand at the places of water-names.json, with its line breaks. Fountain of Partings is 14 px further south, because the grid line at y 1216 ran through it.
- **Sea:** it follows the cartographer's new coast, which now reaches the edge of the map in the west and the south, and goes on under the names to the edge. The preview shows colour all round Bastore Sea.

## Findings
- F010: tree.16 moved 2 px east and 10 px north, clear of the road and the cliff.
- F011: Brutus's Field has no leader any more; the label did not move.

## Changed for the new field walls (F009)
- tree.25 moved 21 px south-west, tree.32 and tree.30 3 to 4 px. The trees near the other new walls had room already.

## Kept from earlier runs
- F001, F003, F006, F007: nothing changed at those places, and the preview shows them as they were.

## What the checks still report
- `labels`: two exit names over water, see `labels-on-sea` in the handoff; Brutus's Field 104 px from its anchor, see `brutus-field-label`.
- `leaders`: the two fountain leaders end on ponds, which are not floor. Meant.
- `decor-check`: the keep's fill meets its own wall (meant); the road is as wide as the gate and touches one gate tower for 10 px.

## Unsure
- The fountain names keep their leaders, as on the game map, though N-08 names ponds without one. The names stand over 200 px from their ponds.
- The leaders of the fountains start about 20 px from their names, a little more than elsewhere.
- 15 trees of the game map are missing for want of room; a narrower stencil would fit them.
- The two small ponds have no name on the game map, so they have none here.
