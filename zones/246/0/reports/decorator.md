# Port Jeuno, decorator, round r0

## Finding
- **F025**: fixed. The dots of Duty-Free Shop and Chocobo Stables stand in the middle of their shops, at (1012, 1037) and (1206, 1018). Both names and the leaders outside the shops are where they were.

## Remarks
- **ships**: kept as it came. The four airships and the names on their decks have the places and directions the remark gives.
- **labels-larger-again**: kept. Both Air Travel Agency and the four city names have the size and line breaks the remark gives; the city names stand where **ships** puts them.
- **terminal-counters**: kept. Four counters in each of the eight terminal rooms.

## Changed
Only the anchors, offsets and leader points of those two shops in `labels.json`. `decor.svg` is as it came. The outlines of both shops are now dashed in the floorplan; that is the cartographer's work and needed nothing else from the decorator.

## Checked
- `svgq.py labels`: all 13 labels are clear, and the boxes of both shop names are the same as before.
- `svgq.py decor-check`: nothing to report.
- The preview of the whole map, and the bridge and the docks close up.
- F004, F005, F011, F016: their labels are unchanged.

## Unsure
- The S of San d'Oria and the W of Windurst touch the thin inner line of the deck. The remark **ships** gives their places, so they stay; an editor may want them a few px further along.
- `svgq.py leaders` still reports both shop leaders: each crosses its room's outline and the bridge's double south line, one line more than the style guide allows. No way south avoids that, and the names are to stay where they are.
- From earlier runs: the game map does not colour the sea round the port, so it is not drawn.
- From earlier runs: Lower Jeuno stands about 80 px from its arrow, to keep clear of the arcs.
