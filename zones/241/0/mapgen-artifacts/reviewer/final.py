import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map reads well and matches the game map: all exits, ways, names and landmarks are there, and all five new remarks are followed. Raised banks round the Manustery are filled as floor and read as a path, and the closed farm field looks as if people could get in. The two low findings for compose are unchanged."
d['remarks']={
 "cartographer:road-walls-open":"followed: floor-5 has data-covered=\"no\", both sides are solid and go on from the banks without a step, its shape is kept",
 "cartographer:road-port-open":"followed: floor-6 has data-covered=\"no\", both sides are solid and fade at the end at x 610",
 "decorator:pond-green-water":"followed: lake, canal and fountain all have rm-f-pond, no shape has rm-f-water",
 "decorator:auction-house-leader":"followed: the dot stands at (1262,1606), clear of the stairs, the line crosses the south edge once and ends just above the name, which stayed",
 "decorator:farm-stairs-arrow":"followed: the arrow stands at (1088,759), points north at K 0.4, its tail on the stairs and its head on the deck clear of the hut, and no line closes the top"}
d['coverage'].update({
 "G-9":"both roads round the bank open; the small outcrop at c4 is closed but filled as floor, raised",
 "H-9":"Manustery gold with roof circle and yards; it touches the bank at (1068,1118) in the data too, so no way is lost; ridge at d4 filled as floor, raised with G-9",
 "H-10":"canal and fountain meet, water greener; the raised bank south of the Manustery is filled as floor, raised with G-9",
 "G-10":"terrace lines are the slope of Bomingo Round; the Consulate touches the bank at (853,1217) in data and game map, so no way is lost, clean",
 "G-7":"road side joins wall-t2a771 cleanly; west bank of the farm field at full strength though nobody gets in, raised with H-7",
 "H-7":"lake shores right, tall rock bare inside; the field round it is out of reach but its lines are not paler, raised",
 "J-12":"auction terrace wall shows its drop with a shadow, way up at the north end open; that wall end is still square (F020)",
 "L-12":"stables gold as on the game map; the pen's corner reaches about 1 px past the wall at (1522,1513), too little to see at full size"})
d['new']=[
 {"role":"cartographer","cell":"H-10/c2","box":[900,1176,1086,1296],"ids":["floor-1","wall-t3eaf6","wall-tfc3e0","wall-t73c3f","wall-t7ab3b"],"severity":"medium","category":"wrong",
  "title":"raised banks round the Manustery are filled as street floor",
  "text":"floor-1 runs on inside three closed pieces of raised ground: the bank south of the Manustery between wall-tfc3e0 and wall-t3eaf6 (x 997 to 1073, y 1245 to 1293), the ridge at its north-east end (x 1061 to 1082, y 1179 to 1245), and the small outcrop west of the building (x 904 to 922, y 1193 to 1217). The bank and the ridge read as a light path round the building. The 3D view shows a grassy bank with a cliff down to the plaza; the height map has almost no floor on it and the plaza at its foot is at -2 yalm. The ridge's top is at about 4.3 and the outcrop's at about 4.1, with 2.5 beside them. The game map gives all three the darker colour of the land, not of the street. F-05 asks for a full outline and bare paper inside, the same for all such ground on one map; the rock by the lake, wall-t59d9e, already has it. Right: take these three pieces out of floor-1 and keep their lines as they are. small-outcrop itself calls that piece the top of an outcrop nobody has to get onto. Also in: G-9, H-9."},
 {"role":"cartographer","cell":"H-7/a1","box":[916,714,1101,976],"ids":["wall-tad6d6","wall-t59d9e"],"severity":"low","category":"design",
  "title":"the farm field nobody can get into has lines at full strength",
  "text":"The field of the Dhalmel Farm looks like ground people can walk into, but no way in is drawn and the data has none: reachable.geojson leaves the whole field out, unseen walls run along most of wall-1 and the deck's edge, and no drop leads down from walked floor. The game map gives it the colour of the land (about 224,193,122), not of the floor (242,218,158). When both hold, F-03 wants the part drawn as one nobody can reach: lines at half opacity, floor as it is. Right: data-unreached=\"1\" on wall-tad6d6 and wall-t59d9e. The road's edge wall-1, the deck's edges and the walls beside the stairs belong to walked floor and keep their strength, and the arrow of farm-stairs-arrow stays. If you know of a way into the field, say so in a handoff instead. Also in: G-6, G-7, H-6."}]
d['changes']=[
 {"id":"F015","status":"open","why":"looked again: the level road before the lake bridge still darkens from about x 912 to 950 on the upper side of wall-1; the height map gives about 4 yalm on road and bridge alike"},
 {"id":"F020","status":"open","why":"looked again at zoom 10 and 16: wall-5 still ends square at (1407,1522), and so does the north end of wall-t49576 at (1273,1473)"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
print(len(d['coverage']))
