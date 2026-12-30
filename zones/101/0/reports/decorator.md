# East Ronfaure, 101/0, decorator, r1

## This round
- F006, fixed: the brown arrow at the tunnel from King Ranperre's Tomb is out, as people only arrive there (E-09). The name moved up, right under the tunnel.
- F007, fixed: tree.7, tree.11, tree.15 and tree.40 moved by 7 to 9 px, clear of the trail. tree.41 moved 6 px to make room for tree.40.

## The remarks
- banner-san-doria, done: the banner of San d'Oria stands in the north-west in full size, box (160, 451) to (640, 837). It is the free place nearest to the city's exits, close to where the game map has it. The small name place.san-doria and its line are out.
- tomb-tunnel-one-way, done with one change: the red arrow stands across the mouth of the tunnel, pointing north, in the size 0.3. It crosses at y 1450, on the ledge, not at y 1454: there its head lay on the ledge line. Its tip is now near y 1440, about 10 px from the tower's wall. The dashed sides are as they were. The brown arrow, which the remark keeps, is out since r1: Spalose's rule E-09 goes before it.
- The only drops in stops.geojson are at this tunnel.

## Drawn before, kept
- The Cheval River, the trails of the game map, the mountains in the middle and 40 of the 41 trees. About 20 trees are moved, clear of walls, trails and river; the one at (1216, 1125) has no room.
- The outline of San d'Oria, carried on to y 568 as on the game map.
- Names: Cheval River and the six exits.

## Unsure
- Cheval River has a leader, against N-08: its given position is some 260 px from the water. The leader crosses the east cliff and a trail, which svgq.py leaders reports.
- The west side of the city outline has no data; it mirrors the east side.
- The arrows of three exits are turned against the data's direction (West Ronfaure twice, the ruined arch to King Ranperre's Tomb), as the ways lead west and south.
- The arrow of the ruined arch starts below the pale land, 72 px from the arch.
