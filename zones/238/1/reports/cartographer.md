# Windurst Waters, map 1: cartographer, round 1

No notes or findings this round.

What I did
- The level-0 floor (floor-1) is built from the walkable data, with the room footprints filled in and small holes under decorations closed. It covers the grass as well as the paths, out to the data's map bounds. Ponds, the Acolyte Hostel blocks and the hedge strip north of them are holes.
- The walls follow every pond shore and boardwalk edge: ruled lines (wall_built) on long straight runs, natural lines (wall) on shores. The straight outer bounds carry no line. The north exit to West Sarutabaruta is open, and its road beyond is drawn in context (floor-900). The residential exit and the south link to the other map are open.
- Changes made on purpose: the hut tops, the Optistery's whole ovals and the terrace to its west are filled in as floor. The Aurastery's inner L pool is cut out as water. The hill south of the sunken plaza and the floor past the residential exit are cut. The gate wall is ruled straight. I added a wall between the Optistery court and the ramp east of it (wall-1900).
- Rooms: 379, 380, 383, 398 and 399 come from measure room. 394/395 are ovals cut at the roof line. 384/386 and 385/387 are hand-fitted ovals, with 387 open at its stair notch.

What I am unsure of
- Whether the grass should be floor at all: the game map draws only the paths. I followed the data and the rule to draw all floor.
- The Aurastery inner pool: the data has it at 0 yalm as floor, but the game map shows water.
- Doors _6m2 and _6m4 read as shut or narrow because the upper storey outlines cross them.
- The remaining drops are mostly outside this map (south and west of the bounds) or gentle grass slopes of 1 to 3 yalm. A few shore drops sit 2 to 3 yalm from the wall line, where the walkable edge runs a little past the drop.

## Round 2
- F002: the Acolyte Hostel ridge now runs on as a band of two lines down the east side to the shore band at y 585, and down the west side to (1372,560). Its floor is filled all along: the north part was a hole before.
- F005: the north-west shore of the Aurastery pond now joins up. The spike into the empty slot at (1216,614) is gone.
- From now on I edit the drawing in place: the ids stay as they are.

## Round 3
- F007: added shore lines at the two pond corners north of the Optistery: wall-1905 with floor-901 on the north-east, and wall-1025 rerouted with floor-902 on the north-west. The old step lines wall-1026..1029 are gone. The new bank strips are steep and lie beyond the road's walls, so reach shows them as small islands.
- F009: the hostel ridge is now a single line on the court's side, and its outer lines are gone. wall-1903 now runs east of the stairs.
