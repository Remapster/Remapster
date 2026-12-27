import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The 16 walkable islands are all there, closed, and on their true rims, and the floor, tones and positions agree with the data and the game map. The faults are in the scenery nobody reaches: one hill line of the game map breaks off in the south, and a few lines look built or are cut off square."
c=d['coverage']
c['C-10']="west half of island-13: rim closed, south edge along the paved platform; the paving is drawn as natural ground"
c['K-10']="hill lines and the closed plateau in place; both ends of hill-arc are cut off square"
c['L-10']="coast and hill line run apart and unbroken, as in the height map; the rocks in the bay are left out"
c['K-11']="south end of the T-shaped plateau closed, on the rock edge of the texture"
c['L-11']="coast and hill line stop at the cut of the data; both ends have a small hook"
c['M-10']="east coast in place with its notch, nothing else to draw"
c['M-11']="south-east corner of the coast closed; the walkable-looking corner further south has no floor in this data and is not on the game map"
c['F-8']="island-14: closed round rim on the upper turf; the rocks north-west are scenery"
d['new']+=[
 {"role":"cartographer","cell":"H-10/a1","box":[944,1236,990,1340],"ids":["wall-22"],"severity":"medium","category":"missing",
  "title":"a hill line of the game map breaks off at the data's cut",
  "text":"wall-22 ends at 972,1244, but the game map carries this hill line on for about 100 px: from there a small bulge east to about 980,1256, back west along y 1270 to 956,1272, down by 948,1290 and 960,1302, and out at about 962,1335. south-lines says the open ends stop where the game map lets its lines run out; for this one that is not so. The coast beside it (wall-17) and the hill to the east (wall-27) are drawn past the same cut by the game map, so the gap looks like a slip. Right is wall-22 going on along the game map's line to about 962,1335 and tapering there, with data-unreached as now. It must stay clear of wall-17. Also in: G-10."},
 {"role":"cartographer","cell":"G-10/c3","box":[836,1258,948,1392],"ids":["wall-17","wall-27"],"severity":"low","category":"design",
  "title":"the lines drawn by the game map alone are too straight",
  "text":"South of y 1258 wall-17 runs in straight legs of 20 to 35 px with hard corners (at 882,1309, 920,1342 and 912,1362), and so does wall-27 (corners at 1012,1272 and 1060,1262). North of the cut the same coast is wavy, so the change of hand shows. The game map draws both parts with small bays: for the coast at about 912,1280, 916,1296 and 895,1332. Right is those bays and a few more points per leg; the course as a whole and the tapered ends stay. Also in: G-11, H-10, H-11, I-10."},
 {"role":"cartographer","cell":"L-11/b2","box":[1474,1386,1522,1404],"ids":["wall-17","wall-22"],"severity":"low","category":"design",
  "title":"small hooks at two line ends in the south-east",
  "text":"The end of wall-17 turns back sharply at 1514,1396 and runs 8 px to 1519,1402, and wall-22 ends in a tiny hook at 1476,1397. Both read as slips of the pen where the data is cut off. Right is wall-17 ending in a taper at about 1514,1396 and wall-22 at 1478,1399, without the last point."},
 {"role":"cartographer","cell":"C-10/d4","box":[424,1318,446,1330],"ids":["floor-2"],"severity":"low","category":"design",
  "title":"the paved platform is drawn as natural ground",
  "text":"The texture shows a paved stone platform on the south edge of island-13, at about 425 to 445,1319 to 1328, where the geomagnetic fount stands. F-01 and W-03 ask for laid floor where the ground is built, and give no smallest size. stone-platform explains the choice by its size, but it is some 250 square yalms and the one built spot on the map. Right is a small straight-edged piece of rm-f-floor_built over that spot, with floor-2 round it and no line between them, as both are level."},
 {"role":"decorator","cell":"K-10/a4","box":[1346,1290,1397,1337],"ids":["hill-arc"],"severity":"low","category":"design",
  "title":"both ends of hill-arc are cut off square",
  "text":"hill-arc ends in the open at 1350,1316 and 1393,1333 with square cuts, while every other open line on the map tapers to a point, as W-10 asks. As rm-s-building it is not tapered by compose. Right is the same arc in a class that compose draws as a natural wall (S-04 names rm-s-decoration for the outline of land away from the floor), so that both ends taper; if that does not taper it either, hand the line to the cartographer as a wall line. Place and shape are fine."},
 {"role":"data","cell":"M-9/d1","box":[640,1080,1780,1120],"ids":[],"severity":"medium","category":"missing",
  "title":"two zone markers but no exit in the data",
  "text":"The data has zone markers at 655,1097 (zone 31) and 1764,1105 (zone 25), but exits.json is empty and the brief lists no exit, so the map names no way out and a player cannot see where to leave. Both markers stand in the open air: the first some 50 px south of island-12, the second some 80 px east of island-6. Please check whether these are exits of this map, and from which island each is reached; if so, they belong in exits.json. If the exits belong to the zone's other map, this can be withdrawn. Also near: E-9, N-9."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
