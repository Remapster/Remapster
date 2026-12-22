# Port Windurst, map 1: decorator, round 1

No notes and no findings this round.

## What I drew
- **Water**: the sea round the town, traced from water.webp with the drawn floor taken out and grown to meet the coast walls. The Blacktea River (I-2 to I-6) is drawn by hand from the texture map: the data does not flag it (cartographer's handoff `blacktea-river`). The shallows the game map shows pale (two strips in the harbour and the south-east shore) and four small islets are left out of the water, each with a water-edge line.
- **Landmarks**: gold fills where the game map fills a building: Warehouse 1 and 2, the Fishmonger Landing warehouse, the Consulate of Bastok, the Orastery (hall, dome circle and terrace), the Fishermen's Guild ship, the three shop ships, the Air Travel Agency and its round platform. The lighthouse has an octagonal terrace and a tower (the data has no tower).
- **Decorations**: four palms (three in the square, one by the Guild pier, where the texture shows them) and the booms beside the two rafts.
- **Labels**: every name the game map prints, at or near where it prints it. Fishmonger Landing is two sizes smaller (door type) so it fits where the game map prints it. The Warehouse labels are a size smaller and moved west, off the river. The Consulate label is moved west so its leader does not cross the warehouse leaders. The exit labels are moved inside the grid rows.

## What I am unsure of
- The shoal outlines and the south-west land corner are my reading of the game map and the seabed ridges, not floor data.
- The leaders to the shop cabins and the Agency cross more than one line; the cabins sit inside ships, so I see no way round it.
- Seven labels sit on the sea, as on the game map; `svgq labels` reports them as over water.
- The "PORT WINDURST" banner and the compass rose of the game map are not drawn. I took them as compose's to draw.

## Round 2
- F003: the palms now stand on the data's palm crowns (three on the plaza and road, one by the Guild pier), and a fifth palm is added at (623, 660).
- The drawing changed. I rebuilt the sea against the new floor, and redrew the Blacktea River between its new bank walls (wall-t10d68). The river label is now turned along the river, inside its banks: the banks are walls now, so the game map's horizontal spot crossed them.
