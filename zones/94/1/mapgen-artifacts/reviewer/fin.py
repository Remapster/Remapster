import json,os
r=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p=r+"/out/review-delta.json"; d=json.load(open(p))
d["summary"]="The map follows the data closely and has the game map's look: ways, bridges, shores, gold houses and all names are there and in place. One thing misleads: the arch before the Residential Area reads as a wall across the way. The other findings are small ones at the gate before it and at the Optistery's leader."
d["new"]=[
{"role":"decorator","cell":"L-11/a3","box":[1458,1424,1487,1442],"ids":["residential-arch"],"severity":"medium","category":"readability",
 "title":"The arch closes the way to the Residential Area",
 "text":"residential-arch is a solid line from (1460, 1440) over (1472, 1426) to (1485, 1440), nearly as wide and as dark as the walls it stands on. With wall-17 and wall-18 it makes one closed outline, so the only way to the Residential Area reads as a dead end; svgq reach also counts it as shut at (1473, 1426). In 3D it is an open archway with stairs through it (mg view at (1472, 1366), yaw 180). No wall may cross a way people walk (W-04). The game map draws the arch, so it stays, whole and in its place, but it must not look like a wall: for example as a thinner, lighter line (rm-s-decoration), with the two walls beside the way still in full strength. Right is when a player sees an open way under an arch. Also in: K-11."},
{"role":"decorator","cell":"F-7/c3","box":[774,876,786,906],"ids":["building.optistery"],"severity":"low","category":"design",
 "title":"The Optistery's leader runs along the street's edge",
 "text":"The upright part of the leader, at x 779, starts at y 890 and lies against wall-t4f8cb, which runs at x 781 down to y 902: the two lines touch for 12 px, and the leader then crosses the wall right at its corner. A leader never runs along a line and keeps clear of lines beside it (N-11). Move the bend or the upright so that it crosses the edge once, away from the corner, for example with the upright near x 768 and the dot still well inside the west house."},
{"role":"decorator","cell":"L-11/d1","box":[1540,1344,1566,1366],"ids":["gate-tower-3","gate-tower-4"],"severity":"low","category":"missing",
 "title":"The gate wall lacks its outermost east tower",
 "text":"The wall at y 1355 has three equal towers on its east side in the data: at (1501, 1355), (1532, 1355) and about (1564, 1355), the last wholly in the glade (height map of the upper trim, and the ring in the street texture). Only the first two are drawn, and wall-103 runs on through the place of the third. Draw it like gate-tower-4. The west side has a third one too, at about (1380, 1355), half in the bank: draw its free part or leave it out, as reads better. Also in: K-11."},
{"role":"cartographer","cell":"K-11/d2","box":[1434,1396,1510,1414],"ids":["ledge-102","ledge-103"],"severity":"low","category":"correctness",
 "title":"The front terrace has lost its two bays",
 "text":"ledge-102 and ledge-103 run straight along y 1402. In the data the terrace's front swings back in a rounded bay on each side of the stairs, at about x 1441 to 1448 and x 1497 to 1504, down to about y 1411, some 3 to 4 yalms deep; between bay and stairs it comes forward again (height map, street trim). The game map draws these curves clearly. Give each ledge its bay in a few points; the ends at the stairs, (1462, 1402) and (1484, 1402), stay. Also in: L-11."},
]
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
open(r+"/out/report.md","w").write("""# Review r0 of 94/1, Windurst Waters [S]

All 78 cells looked at. Four findings: one medium (the arch before the Residential Area reads as a wall), three low.

## Unsure

- **The arch.** The game map draws it as a closed curve too, and the decorator kept it for that reason (residential-arch). I still raise it, as our line has the strength of a wall. If the editors want it as it is, the finding can be accepted.
- **Floor colour of the roads.** Every floor is laid floor (`rm-f-floor_built`), also the roads outside the town and the glade. The texture shows cobbles there with wide grass edges, so I did not raise it, but the glade could be natural ground as well (F-01).
- **The road to map 94/2.** The game map has an arrow at its south end, at about (832, 1650). Ours has none. The style guide asks for no arrow at a passage, so this is no finding.
- **Yards beside the gate.** Two low fences, left out as clutter (left-out), keep people off the ground left and right of the way behind the gate. The map shows it as plain floor, as the brief asks for floor nobody reaches.
- **The road east** ends at the edge of the data with no name; I do not know where it leads.

## Looked at and fine

- reach: the passages at (713, 1567), (965, 1567) and (1357, 1567) are grassland, river bed and hill, no ways.
- doors: _2m5, _2m6 and _2m7 lie inside a gold house (R-06).
- labels: Huntsman's Court is flagged by its box only; the letters keep clear of both walls.
- leaders: the four that end on no floor end on gold houses in the water.
- drops: of the spots listed, those I followed up are roofs, trees, tents, fences and hills behind the town.
""")
