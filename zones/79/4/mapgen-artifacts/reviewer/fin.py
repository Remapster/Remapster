import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"C-13":"south cape of Azouph Isle, coast unbroken","D-13":"south-east corner of the isle, clean","C-14":"open sea with the tip of the cape",
"H-8":"both red arrows are there and right; wall-8 leaves a way open round ledge-6 that a hedge shuts, and wall-7 takes in ground behind a hedge (two new findings); tunnel mouth open"})
d['summary']="The red arrow on ledge-6 is there as the remark asks, and the coasts, basins, tunnel, exit and bushes read well. But the map still shows an open way round the east end of that ledge, where the remark, the simulated walker and the game map all have a hedge. The shelf in the south-east of the hollow is drawn past its hedge too. F003 stays open, low."
d['remarks']={"decorator:h8-north-drop-arrow":"followed"}
d['new']=[
{"role":"cartographer","cell":"H-8/a1","box":[944,916,1034,1012],"ids":["wall-8","ledge-6"],"severity":"high","category":"wrong",
"title":"A way is open between ledge-6 and wall-8, but a hedge shuts it",
"text":"The map shows floor between ledge-6 and the inner hill (wall-8), at about (987, 985), and on over the strip south of the hill down to y 1008. So it looks as if people walk from the hollow round the east end of ledge-6 to the north and back. They cannot: the remark h8-north-drop-arrow says that a hedge stops people there from about (975, 960) to (986, 1002) and that the end of the ledge is no way round. reachable.geojson ends on the same line, from the north by (949, 919), (946, 935), (952, 944), (964, 944), (976, 957) and (980, 979), then (984, 992), (988, 1007) and along y 1008 to ledge-4 at (1030, 1008); everything between it and wall-8 is out of reach. The game map draws the edge of the inner hill there as well, down to about y 1008, and the 3D view shows a thick row of bushes. The heights are flat there, so they do not show it. Right is: the west and south side of wall-8 follow that hedge, from about (949, 918) by those points to ledge-6 at (980, 979), on along its lower leg, then east to ledge-4 at about (1030, 1008), with no gap and no floor between it and the hill. ledge-6 stays from wall-1 to where the hedge meets it, with the arrow one-way-2 as it is, and its south end at (984, 1013) and the open way south of y 1008 stay too. The editor's measurement is from the collision data; nobody tried it in the game. Also in: H-7."},
{"role":"cartographer","cell":"H-8/d2","box":[1034,974,1088,1058],"ids":["wall-7"],"severity":"medium","category":"correctness",
"title":"wall-7 takes in ground behind a hedge in the south-east of the hollow",
"text":"The shelf in the south-east is drawn as floor out to (1086, 995) and (1055, 1046), up to about 30 px too far. reachable.geojson ends at about (1075, 974), (1072, 989), (1068, 1005), (1046, 1008), (1040, 1019), (1037, 1037), (1021, 1040) and (1010, 1051), and the game map draws its wall on nearly the same line, with a corner at about (1042, 1010). The 3D view from (1052, 996) to the south-east shows a closed row of bushes there. The handoff hollow-shape kept the shelf because the data has floor there, but that floor is only the plain ground behind the hedge, cut off in straight lines at x 1088 and y 1024. Right is wall-7 along that line, from the end of ledge-3 to the way down to the tunnel's mouth, as on the game map; the mouth stays as it is, and ledge-3 ends on the new wall. The part of the line from (1021, 1040) to (1010, 1051) is in stops.geojson as an unseen wall."}]
d['changes']=[{"id":"F003","status":"open","why":"the floor of the east basin still stops at y 924 (x 1159 to 1190) in a hard straight line; compose has not changed it"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 79/4, Caedarva Mire (regeneration ticket #2010)

Two new findings for the cartographer, both in the hollow (H-8): one high, one medium. The red arrow of the remark h8-north-drop-arrow is there, at the place, size and direction it names. `gone.md` lists nothing as gone. F003 (low, compose) stays open: the east basin's floor still stops at y 924 in a hard straight line.

Both new findings are about walls that earlier reviews passed, mine among them. The remark says that a hedge shuts the way round ledge-6. The simulated walker stops on that line, and the game map draws the edge of the inner hill there.

## Routes

- Exit to Alzadaal Undersea Ruins to the hollow (G-9, H-9, H-8): the tunnel reads as covered, its mouth is open, arrow and name are clear.
- Hollow, west side, to the pond in the north (H-8, G-8, G-7, H-7): the map shows a way round the east end of ledge-6, but a hedge shuts it. Raised. People only come down here, over the ledge with the red arrow.
- Hollow, east side, to the north (H-8, H-7): one way only, over ledge-3 with its red arrow. This is the only way north. The shelf beside it is drawn too wide. Raised.
- North to the hollow (H-7, G-7, G-8, H-8): open down to ledge-6, then the drop.
- Hollow to the north basin (H-7, I-7, I-6): open, a dead end with walls all round.
- Hollow to the east basin (H-7, I-7, I-8): open. It ends in the south at ledge-10, as the editor's remark asks, and in the north where the data ends (F003).
- Azouph Isle has no floor on this map, only coast and its name.

## What I am unsure of

- **The hedges**: nobody tried either place in the game client. For ledge-6 there are the editor's measurement, the walker, the game map and the 3D view; for the shelf in the south-east there is no remark, only the other three.
- **Other edges of the hollow**: the walker also stops up to about 10 px inside the drawn walls in a few places, such as the east side of the inner hill. I did not raise these; they shut or open no way.
- **hills-stay against bushes-not-hills**: hills-stay (Akaden) gives hill-13 and hill-14 exact places, bushes-not-hills (Bev) takes out all hills but quotes Akaden. I left the bushes as right. An editor should settle it; the decorator asks the same.
- **West inlets of Azouph Isle**: the game map is very faint there, so the water is a fair reading, not a certain one.

## What the tools flagged and I did not raise

- Loose ends (18): the coast at the map's edge, open ends of ledges, and the open north end of the east basin.
- Doors: _27a in the north basin is 1.0 by 0.5 yalm and 1 yalm tall, too small to shut the way. _275 lies on Azouph Isle and _274 in the sea, where this map has no floor.
- Labels: the exit's name lies on water, as the land has no room for it.
- Drops with no line: 41 beside walked floor. I read the 16 tallest in the list and did not check each at its spot. The two tallest, 3.1 and 2.8 yalm in the north basin, are under 4 yalm long; the rest are under 2 yalm.
""")
