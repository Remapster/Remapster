# East Ronfaure [S], 81/0: decorator, r0

This run answers the regeneration ticket and finding F005. Four shapes changed: city-outer, tree-9, tree-12 and tree-30. Labels, water, roads and the other landmarks are as they were.

**Remarks**
- ticket-2026-12-31, the wall: the outer line of San d'Oria's wall no longer stops at (676, 763). It runs on along the slant to (668, 755) and then north to y 572, where the inner line ends too. The gap is 8 px, as along the south side; on the slanted piece it is 8.5 px.
- ticket-2026-12-31, the trees: see F005.
- no-hills-on-open-ground, trees-off-the-roads, banner-san-doria: done in the last run and unchanged. `svgq.py banner` still reports that the banner covers nothing.

**Findings**
- F005, fixed: tree-9 and tree-12 moved 8 px south, tree-30 11 px east and 15 px south. Each is 2 to 3 px clear of its road.

**Unsure of**
- East Ronfaure (101/0) is not among my files, so I followed the ticket's description of its wall and did not compare the two.
- On the east side of the city the wall is a single line from y 626 to 572, above the cliff. The ticket names only the west side, and the game map has one line there, so it stays.
- tree-30 has little room: about 2 px to the road and to the cliff. In the area searched round its old place, no other spot had 2 px on all sides.
- tree-18 touches the soft edge of road-1 by about 1 px. Nobody named it, so it stays; 3 px south would clear it.
- Cheval River has a leader, against N-08. The given position is about 270 px from the river, and the game map draws a leader too. `svgq.py leaders` reports it, as before.
