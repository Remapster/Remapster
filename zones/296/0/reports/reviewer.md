# Review r1 of 296/0, Dynamis - Windurst [D]

Review r1: the exit to Windurst Walls has its name and arrow (F001, fixed). Looked at the 14 cells round it; nothing new.

## From review r0

An alternate of 239/0. Looked at: S1 to S9, the whole map beside its original, 3D views of the canal gate, the tower's door, the west and south roads, the Residential Area arch and North Auction House. One finding, for the decorator: the exit to Windurst Walls has no name.

## Routes

- Tower ring (H-7) to the west isle (F-7), by the bridge at G-7: open. The exit at the tower's door had no name: raised in r0 as F001, now named, with an arrow into the archway.
- West isle to the closed west road (C-6), by the bridge at D-6: ends at a wall, reads as closed.
- West isle to the House of the Hero (G-3), by F-5 and the bridge at G-4: open.
- House of the Hero to the canal gate (H-3), by H-4, then under the bridge at I-4 (dashed there) and north through I-3: the way ends at wall-24. The lower ground is wet under the bridge and the data has no floor there; it is drawn as in the original. The 3D view shows a shut stone gate there: cleared up.
- House of the Hero to the east isle (K-5, K-6, K-7), by the bridge at I-4 and J-5: open.
- East isle to North Auction House (J-11), by J-8, J-9 and I-10: open.
- West isle to H-10, by the bridges at F-9 and G-10: open.
- North Auction House to the closed south road (J-14), by J-12 and J-13: ends at a wall, reads as closed.
- H-11 to the closed arch of the Residential Area (B-13), by G-12, F-13 and D-13: ends at the facade, reads as closed.

## Checks

- lint, doors and leaders: nothing but what the approved original has too.
- labels: one line, Windurst Walls over water. Meant: the land by the archway has no room.
- reach: one new line, 5 px beside Yoran-Oran's Manor (E-5). The drawing there is the original's; no finding.
- drops: the long list is mostly the manors' terrace walls, which the original leaves without a line too.

## Unsure of

- The label's id, exit.windurst-walls, is the decorator's own, and exits.json is still empty. Whether the finished map's button to zone 239 needs an id from the data cannot be told from here.
- The canal gate is shut in the 3D view, but the data has floor behind it and no door. Not tried in the game.
- The unseen wall in the tower's archway at y 838 lies behind the exit point and under the gold, so it changes nothing people see. The exit's position is set by hand and not exact.
- North Auction House keeps its name. Its door and windows are shuttered here, but the original draws no room there either, so I read N-15 as not taking it out. An editor may see it otherwise.
- This map has no game map, so nothing could be compared with one.
