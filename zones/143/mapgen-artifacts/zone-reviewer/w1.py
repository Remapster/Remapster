import json
s="All three findings are fixed. The mill chamber now matches on maps 2 and 3, with the mill at the same place and in the same style and the open drop filled as a hole, and the lift has one label style on maps 1 and 3. The changes touched no passage, and the three maps fit together."
ch=[("F001","The mill stands at (1116, 797) to (1124, 817), the same place in the game as on map 2, with the same outline and paper fill. The way past it is open on both sides."),
("F002","wall-25 is filled as a hole right up to its line and reads as an open drop, no longer as rock. The mill lies over its south edge, as on map 2."),
("F003","Elevator is now in the same small, pale italic on map 1 as on map 3. It is clear of all lines, and its leader still ends on the platform.")]
json.dump({"format":"remapster-review-delta/1","summary":s,"new":[],"changes":[{"id":i,"status":"fixed","why":w} for i,w in ch]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("# Zone review r1, zone 143 (Palborough Mines)\n\n"+s+"""

No new findings, and none is open.

## What I am still unsure of

- **The hole in the mill chamber (map 3, wall-25).** Fences stand along part of the edge. I could not test in the game that a player can drop there.
- **How far a chamber of another map is drawn.** E-02 goes by the game map, Z-02 keeps a hall on one map. Map 3 draws the whole mill chamber, whose floor belongs to map 2; map 2 draws only short pieces towards the two caves of map 1, though its game map prints them. The ways are clear on both, so I raised neither. This is for the editors to settle.
- **The lift and map 2.** passages.json lists the lift for map 2 too, but map 2 has no floor there. I take it that the lift does not stop at that level.
- **The south way out on map 3, at (1121, 1206).** It shares the label Waughroon Shrine with the east one and has no arrow of its own. That is for the map's own reviewer.
- **The pale tunnel on map 3, at (860, 920).** The walkable floor joins it to the way south of it, but the 3D view and the game map show it closed, as drawn.
""")
