# Bibiki Bay, map 4/1

## Regeneration, 2026-12-31, round r1
- F005, fixed: the terrace on the northern path has one ledge from the north wall to its west end. ledge-1 now goes on through 910,773 and 910,778 to 916,781. The gap there was no way: the heights fall in two steps. This takes back what F001 and the first run said about it.
- F006, fixed: the rock shelf at F-7 is bare paper. wall-ted7e6 runs along its foot, and the path is about 8 px wide from wall to wall, against 5 px in the data. One point of wall-tc1885 moved 1 px west for that.
- The handoff entries terrace-ledge and shelf-f7 say so. The first also tells the decorator of the drop to the east (E-09).
- `svgq.py finish`: the exit is reachable and the door is open. 7 loose ends and 3 short drops, the tallest 1.4 yalms, are as before.
- Unsure: The rock face itself goes on a little past the end of the drawn ledge: from 882,815 to about 878,814 and north to about 877,807, 1 to 2.5 yalms high. I left the line as it was, as F005 wants the west end open at 882,815.
- Unsure, as in r0: the low tunnel at the south end has no line across its blind end.

## Regeneration, 2026-12-31, round r0
- tunnel-end-f6, done: a wall line (wall-23) closes the north-west tunnel where its floor ends, at 749,716 to 755,720.
- tunnel-end-f10, done: a wall line (wall-24) closes the south-west tunnel where its floor ends, at 720,1293 to 716,1299.
- Both lines are solid natural walls, slightly bowed like the end of the floor in the data. The two tunnel floors reach 1 to 2 px further, to the lines. The sides stay dashed and the mouths open.
- Nothing else in the drawing changed. The handoff entry blind-tunnels said that these ends are open; it is put right.
- `svgq.py finish`: the exit is reachable and the door is open. It lists 9 loose ends, all on lines that were there before, and 3 short drops without a line, the tallest 1.4 yalms. I left these.
- Unsure: the rock shelf at F-7 (776,920 to 804,953), which the brief calls out of reach, is drawn as floor of the western path. I left it as reviewed and named it in the handoff (shelf-f7) for the reviewer. (Settled in round r1, F006.)
- Unsure: the low tunnel under the upper way at the south end (about 885,1335) also ends blind, with no line of its own across its end. The remarks do not name it, so I left it.

# Earlier run, 2026-12-27

## Regeneration, round r0
- The ticket asks for the names of waters at the places of water-names.json, and for the sea to go on under them to the edge of the map. Both are the decorator's: water and labels are not in this drawing.
- The drawing did not change. I compared the coast with the game map, the texture map and the height map: it follows them, and ends where they end, at 1296,930 and 1076,1440.
- No shore was added past these ends. Neither the data nor the game map has one, so it would be invented.
- The handoff entry coast-ends now says this to the decorator.
- `svgq.py finish`: the exit is reachable and the door is open. It still lists 13 loose ends and 225 drops without a line beside walked floor, the tallest 5.6 yalms. I did not look at these drops one by one in this round.
- Unsure: how the sea should meet the bare paper beyond the two ends, once it reaches the edge of the map. water-names.json is not in my folder, so I did not check its places.

# Earlier run, 2026-12-24

## Round r2
- F004, fixed: the edges of the pier are built walls, as on 4/2. The pier is wider so that its floor still shows: 8 px at the ferry, 7 px to the square, 6 px round the square. The middle of the square and its walkway lies up to 4 px south and west of its place in the data, the outer edge of the square up to 6 px, clear of the shore line. The mouth to the ferry is open.
- The decorator's water and the ferry's gangway have to follow the new edges.
- Nothing else in the drawing changed.

## Round r1
- F001, fixed: the terrace on the northern path has the missing north piece of its ledge (ledge-1, from the wall at 912,761 to 913,771). The way up at y 771 to 781 stays open. The handoff entry on the terrace was wrong about its north end and is put right.
- The brief changed only by taking in the handoff of round r0. Nothing else in the drawing changed.

## Round r0
First drawing. There were no remarks and no findings.

## What is drawn
- One floor from the exit to Buburimu Peninsula past the Sunset Docks, along the northern and western paths to the south, with natural walls. Only the pier is laid floor.
- The drop round the docks, open at the slope down to them, and the terrace edge on the northern path.
- The south end on two levels: the upper way on level 1, the low tunnel under it with dashed sides.
- The three tunnels as covered ways. The way past the exit goes on in `context`.
- The coast, the island and the headlands as lines without floor.

## Moved or left out on purpose
- Narrow ways are 1 to 3 px wider than the traced lines, so that their floor shows between the walls. The pier and the tunnels are widened too.
- Cliff top and shore are one line where they are 3 to 8 px apart.
- The straight traced lines on the cliffs and at the ends of the terrain (t09b03, t32761, t9ee97, tb9ddd, tca72b, tdbd46, tf4f94, tf6cbd) are left out: no floor lies beside them. So is ta8cf9, a short stray in the western path.
- t4f631, a step of 1 to 1.5 yalms and 8 px long at the docks, is left out: people walk round it, and it read as a stray mark.
- No floor for the ferry: it is a landmark.
- The rocks in the southern bay are not outlined; the game map shows none.
- The round blind end of the low tunnel is left out.

## Unsure
- Whether the north-west and south-west tunnels should be drawn to their ends. The game map shows only their first few px, and the data names no exit there. (Settled on 2026-12-31: drawn to their ends and closed there.)
- Whether the lines between headlands and hills should be as strong as the coast.
- Whether the low tunnel at the south end leads anywhere in the game. The data ends it blind.
- The two ledges above the docks end in the open on both sides of the slope; the exact upper ends are my reading of the heights.
