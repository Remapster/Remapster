import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="Both remarks are followed: the east basin ends in the south at one ledge without a gap, and both basins are floor with open ways in. The coasts, hollow, tunnel, exit and names read well, and there is no new finding. Only the low finding F003 for compose stays, now for the north end of the east basin alone."
d['remarks']={"cartographer:east-basin-south-ledge":"followed","cartographer:both-basins-floor":"followed"}
d['coverage']['J-7']="Hediva Isle's east coast just touches the cell, open sea beyond, clean"
d['changes']=[{"id":"F003","status":"open","why":"the south edge at y 1024 is gone, as the floor now ends at ledge-10; the north end at y 924 (x 1159 to 1190) still stops in a hard straight line"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Review r0 of 79/4, Caedarva Mire

Both remarks are followed. ledge-10 runs in one line from wall-6 to wall-5 without a gap, no floor or wall is left south of it, and both basins are floor with open ways in. No new findings. F003 (low, compose) stays open for the north end of the east basin only; its south edge is gone.

## What I am unsure of

- **ledge-3 (H-8)** shuts the east side of the hollow, where the game map shows an open way. The heights show a bank along all of it, and the 3D view shows a band of rock, so I left it. It is lowest at its east end: about 1.2 to 1.5 yalm at x 1078, and about 1.2 at x 1079, close to the climb of 1.0. A walk in the game client near (1078, 971) would settle it. If people get up there, the ledge needs a gap.
- **West inlets of Azouph Isle**: the game map is very faint at the west edge, so the water there is a fair reading, not a certain one.

## What the tools flagged and I did not raise

- Loose ends: the coast at the map's edge, ledges people walk round, and the open north end of the east basin.
- Doors: _27a stands in the north basin with no wall near it. _275 lies on Azouph Isle and _274 in the sea; this map has no floor at either.
- Labels: the exit's name lies on water. The land has no room for it, and it is clear of the coast.
- Drops with no line: 581 beside walked floor. I read only the tallest in the list and measured ledge-3; I did not check every one.
''')
