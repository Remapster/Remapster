import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The hills are gone and 17 clumps of bushes stand in their place, clear of walls, floor, tunnel, coast, name and arrow, near the clusters of the game map. The coasts, hollow, both basins, tunnel and exit read as before. One new finding: ledge-3 can be jumped down but shows no red arrow; the low finding F003 for compose stays."
d['remarks']={"decorator:bushes-not-hills":"followed"}
d['new']=[{"role":"decorator","cell":"H-8/d1","box":[1032,966,1080,988],"ids":["ledge-3"],"severity":"medium","category":"missing",
"title":"ledge-3 has no red arrow, though people can drop down it",
"text":"ledge-3 runs across the whole way on the east side of the hollow, from wall-8 to wall-7, so the way looks shut in both directions. It is a drop: the shelf south of it lies about 2 to 2.6 yalm higher (x 1056: 7.2 at y 985 over 4.9 at y 984; x 1064: 6.8 over 4.2). stops.geojson has it as a drop down to the north-west, 1.9 yalm over 46 yalm, with no way back up near there; the way back is the long one round the west side of the inner hill. By E-09 it needs one rm-one-way across the edge, at about (1058, 984), pointing north to the lower floor, small enough to keep floor free round it. The ledge itself stays as it is. ledge-6 needs none: people walk round its open end close by."}]
d['changes']=[{"id":"F003","status":"open","why":"the floor of the east basin still stops at y 924 (x 1159 to 1190) in a hard straight line; the south edge stays gone"}]
d['coverage']['H-8']="bushes scrub-22 to 24 in the inner hill and scrub-35 to 38 east of wall-7 are clear of all lines; ledge-3 is a drop without its red arrow (new finding); ledge-6 has a flat way round its open end; tunnel mouth open"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Review r0 of 79/4, Caedarva Mire

The remark bushes-not-hills is followed, and with it the ticket: no hill stencil is left, and 17 clumps of bushes stand near the clusters of the game map. In the cell pictures they are clear of walls, floor, dashed tunnel, coast, name and arrow. The signal tower of the ticket is on other maps.

One new finding (medium, decorator): ledge-3 in H-8 is a drop to the north-west and has no red arrow. F003 (low, compose) stays open: the east basin's floor still stops at y 924 in a hard straight line.

## Routes

- Exit to Alzadaal Undersea Ruins to the hollow (G-9, H-9, H-8): the tunnel reads as covered, its mouth is open, arrow and name are clear.
- Hollow, west side, to the pond in the north (H-8, G-8, G-7, H-7): open. The gap past ledge-6 is real: at x 987 to 990 the ground is smooth from y 940 to 1030.
- Hollow, east side, to the north (H-8, H-7): shut by ledge-3, which people can jump down to the north-west. Raised.
- Hollow to the north basin (H-7, I-7, I-6): open, a dead end with walls all round.
- Hollow to the east basin (H-7, I-7, I-8): open. It ends in the south at ledge-10, as the editor's remark asks, and in the north where the data ends (F003).
- Azouph Isle has no floor on this map, only coast and its name.

## What I am unsure of

- **hills-stay against bushes-not-hills.** The remark hills-stay (Akaden) gives hill-13 and hill-14 exact places; bushes-not-hills (Bev) takes out all hills, those two with them. An editor's remark ranks higher, but Bev's quotes Akaden that this zone gets bushes, and the ticket asks for the same. I judged it as the decorator did and counted the bushes as right. An editor should confirm it, and hills-stay should then be taken out.
- **ledge-3**: earlier reviews left it without an arrow. The drop comes from the heights and a simulated walker; nobody tried it in the game client. At its east end, near (1078, 971), the rise is less sharp, so people may get up there; then it needs a gap or a two-way arrow.
- **West inlets of Azouph Isle**: the game map is very faint there, so the water is a fair reading, not a certain one.

## What the tools flagged and I did not raise

- Loose ends (18): I read 11 of them in the list: the coast at the map's edge, ledges people walk round, and the open north end of the east basin.
- Doors: _27a stands in the open north basin with no wall near it; _275 lies on Azouph Isle and _274 in the sea, where this map has no floor.
- Labels: the exit's name lies on water, as the land has no room for it.
- Drops with no line: 41 beside walked floor. I read the 16 tallest in the list and did not check each at its spot.
''')
