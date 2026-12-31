# Report, decorator, 111/0, r0

Changed in this run
- Feedback glacier-tower-stencil: the six towers are now the stencil `tower-beaucedine`, upright, in its own size, at the places the remark gives. The stair lines and the six buttress shapes are out. The six arrows have the gaps and lengths of the remark; angles, heads and names are as before.

Entrance signs (the ticket's reason, #910)
- mapgen draws the signs (E-12), so I drew none. My preview shows no sign and no box. I also composed once without the six arrows, as a test: still no sign. The labels were put back after it.
- The arrows stay in labels.json, because psoxja-one-arrow and glacier-tower-stencil ask for them and rank before E-12, which wants none. Whether signs or arrows show on the finished map has to be checked there; it is in handoff.json.

Unchanged
- Feedback psoxja-one-arrow: each of the six exits has one arrow and no leader.
- Feedback dry-hollows-no-water: no water in the three hollows; they are brown in the preview.
- F001, F002, F003: kept. F001 holds only in part, as before: the middle tower's arrow starts at the tower, but it is long and crosses terraces, as the feedback asks.
- The sea, its name and the four other exits.

Checks
- Leaders and decor-check: OK.
- Towers: 5.7 px or more to the nearest wall or ledge, the southwest one 2.8 px (about 3 px asked). The side people walk in from is free at each.
- Labels: 3 of 11 do not pass, all left as they are.
  - North tower's Pso'Xja (z33c): the grid line at y 704 runs through the name. Its place comes from master.
  - East tower's Pso'Xja (z338): the grid line at y 1344 runs between the name and its map number.
  - Sea of Shu'Meyo: its box is 0.3 px from the coast line; in the preview the letters stand clear.

Unsure
- The signs, as above.
- One-way drops: no red arrows are drawn. That is the last run's judgement from the data, not looked at again and not tried in the game; the places are in handoff.json.
- compose writes a map number under each Pso'Xja name (E-04), while psoxja-one-arrow says the names have none.
- Where the sea ends in the north and south is still a free choice: no source shows a shore there.
