import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The remark on the two hills is followed: hill-13 and hill-14 stand exactly where it puts them. The coasts, hollow, both basins, tunnel, exit and names read well, and there is no new finding. Only the low finding F003 for compose stays, for the north end of the east basin."
d['remarks']={"decorator:hills-stay":"followed"}
d['changes']=[{"id":"F003","status":"open","why":"the floor of the east basin still stops at y 924 (x 1159 to 1190) in a hard straight line; the south edge stays gone"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Review r0 of 79/4, Caedarva Mire

The remark hills-stay is followed: hill-13 and hill-14 have the values it gives, to the decimal, and stand clear of the coast and of the floor. No new findings. F003 (low, compose) stays open: the east basin's floor still stops at y 924 in a hard straight line.

I could not compare the whole map with the last review by tool, as no earlier copy lies in this folder. I looked at all 43 cells instead.

## What I am unsure of

- **ledge-3 (H-8)** shuts the east side of the hollow, where the game map shows an open way and the data's floor runs on. The heights show a bank along it, so I left it, as the earlier reviews did. It is lowest at its east end: at x 1078 the ground rises about 1.4 yalm within about 1.5 yalm, at y 970 to 972. That is steep, but no single step there is over the climb of 1.0, so the data does not settle it. A walk in the game client near (1078, 971) would. If people get up there, the ledge needs a gap. The way round by the west is open either way.
- **West inlets of Azouph Isle**: the game map is very faint at the west edge, so the water there is a fair reading, not a certain one.

## What the tools flagged and I did not raise

- Loose ends (18): the coast at the map's edge, ledges people walk round, and the open north end of the east basin.
- Doors: _27a stands in the north basin with no wall near it. _275 lies on Azouph Isle and _274 in the sea; this map has no floor at either.
- Labels: the exit's name lies on water. The land has no room for it, and it is clear of the coast.
- Drops with no line: 581 beside walked floor. I read only the tallest in the list and measured ledge-3; I did not check every one. Some of the tallest look like tree crowns in the height map, but I did not check them one by one.
''')
