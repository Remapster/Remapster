import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map reads well: ways, fields, caves, coast, names and exits follow the game map and the data, and every exit can be reached. Two faults need work: a rock step in the big field at H-8 has no line, and the east watchtower hides the room people enter there. One clump of trees near Cape Mazklah does not show."
d['coverage']['H-8']="ways round the wood join, no wall across; the rock step in the field at b3 to c4 has no line, raised"
d['new']=[
{"role":"cartographer","cell":"H-8/b4","box":[1000,1056,1034,1068],"ids":["floor-1","wall-4"],"severity":"medium","category":"missing","title":"The rock step across the big field has no line",
"text":"Inside the big field a rock step runs from the west wall (wall-4) at about (1002,1061) east to about (1031,1063). The ground drops south there by 5 yalm at x 1004, 4 at x 1010 and 1016 and 2.5 at x 1028, within about 3 px, far over the climb of 1 yalm; at x 1034 it has become a slope. The walkable data is cut along it from x 1000 to 1018, and the 3D view from (1040,1080) looking north shows bare rock. The map shows plain floor, so a player would walk straight into it (W-05). The handoff hills-left-out covers only the hills between the ways, not this field. Right: one natural ledge line on floor-1 that starts on wall-4 and ends in the open at about (1031,1063). East of that end the slope is walked and stays without a line."},
{"role":"decorator","cell":"J-9/b2","box":[1244,1116,1284,1155],"ids":["east-tower.body","east-tower.balcony","east-tower.door"],"severity":"medium","category":"wrong","title":"The east watchtower hides the room people enter by door _1g0",
"text":"The paper-filled shape of the east watchtower lies over the whole room floor-15, (1252,1124) to (1276,1148), and its opening to the west at (1259,1136). The room has walkable floor, and the 3D view from (1236,1136) looking east shows its door with a ramp up to it. Only a gold building may hide floor (L-01, R-06, F-06), and the game map does not fill this tower with gold. The drawn door is on the south side, where people cannot see that the way in is from the west. That the room is only 24 px wide, as the handoff east-tower-over-room says, is no reason to hide it. Right: floor-15 and its west opening are visible, and the tower is still there, whole and in the look of the game map. One way: stand it directly north of the room with its foot at about y 1122; it may rise over wall-7 there, as the watchtower in the west rises over its wall on the game map."},
{"role":"decorator","cell":"F-8/b1","box":[688,982,775,1014],"ids":["thicket-12"],"severity":"low","category":"missing","title":"thicket-12 shows no tree",
"text":"The game map has a clump of trees at about (685,985) to (780,1015). thicket-12 is drawn there, but the name Cape Mazklah, the arrow to Halvung and the dashed cave take all its room, so the finished map shows no tree in it. Right: move or reshape the outline so that a few trees show close by, for example on the free land south of the arrow, about (680,1018) to (735,1050), clear of thicket-16. Also in: E-8."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 52/1, Bhaflau Thickets

All 67 cells were looked at. Three findings: two medium, one low.

- H-8: a rock step in the big field has no line (cartographer).
- J-9: the east watchtower hides the room behind door _1g0 (decorator).
- F-8, E-8: thicket-12 shows no tree (decorator).

## What I am unsure of

- **East watchtower.** The game map draws the tower right where the room is. The style guide lets only gold buildings hide floor, so I raised it, but an editor may prefer the tower at its true place.
- **Rock step in H-8.** The walkable data is cut along its western half only. The heights and the 3D view show the step going on to about x 1031; where exactly it stops being too steep is a judgement.
- **The two beaches and the hills.** The data does not prove that players cannot get there. I accepted the drawing, as it follows the game map.
- **The two exits to Aydeewa Subterrane** have a leader and no arrow. The western leader crosses the pale ledge of the beach and the side of its own cave. I accepted both, as there is no room for the names nearer by.

## Lines of the tools that are no findings

- The six loose ends are the coast fading out, as on the game map.
- Door _1g3 stands in the open mouth of the Alzadaal cave.
- Names over water: there is no room on the land.
- Most drops listed are on the hills between the ways, which are left out on purpose. I did not look at each of them.
""")
