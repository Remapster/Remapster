# Report, review r0 of map 110/0 (Rolanberry Fields)

All 96 cells of this review were looked at. Two new findings, both low: one for compose (two of the three bridges come out in the colour of natural ground), one for the decorator (hill-27 runs into the wall of its massif). F003, the steps in the height tone, no longer shows and is closed.

## The ticket

- Bastore Sea stands at (1672, 1536), on coloured water, with the drawn sea going on under it to the edge of the map.
- Fountain of Promises and Fountain of Partings stand west of their ponds, near where the game map prints them. Partings is 19 px lower than given, as a grid line would run through it.
- `water-names.json` is not in my folder. I checked the positions against the notes in `labels.json` and the game map, not against the file itself.

## What I am unsure of

- **The bridges' colour.** Compose may do it on purpose, as the way past an exit goes on from the floor before it (E-02). The drawing has all three as laid floor.
- **The leaders of the two fountains.** Names of ponds usually have none (N-08). I accepted them: the names stand about 200 px from their ponds, and the game map has leaders too.
- **Three exit labels lie on the sea.** I accepted that: the bridges end there and the game map prints them there.
- **The gap at `ledge-tf6445`.** It is open on the map. I did not test in the game that people climb the bank there.
- **The ruined walls south of the gate** (I-6, J-6, J-7) are left out under W-08, as before. The rule can be read either way.

## Lines of the checks that are no findings

- The loose ends are the open ends of ledges, the gates in the three stone walls and the two ends of the coast at the edge of the map.
- `leaders` finds no floor at the fountains, as their leaders end in the ponds.
- `labels` names boxes that come close to a line at Great Jeuno Bridge and Brutus's Field; the letters themselves keep clear.
- `decor-check` names shell-4, which lies over the wall in the texture too.
- I did not go through all the drop lines one by one.
