import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="Both coast faults on Azouph Isle are put right, and nothing else on the map changed. Only a low finding for compose stays open: the hard floor edges of the east basin."
d['changes']=[
{"id":"F001","status":"fixed","why":"wall-15 runs in one line round the prong, as on the game map, and the water fills it to its tip; no loose line is left on the land"},
{"id":"F002","status":"fixed","why":"the line of the islet wall-17 is at half strength now, its shape and place are the same"},
{"id":"F003","status":"open","why":"the floor still stops in hard straight lines at y 924 and y 1024; compose has not changed it"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Review r1 of 79/4, Caedarva Mire

F001 and F002 are fixed. F003 (low, compose) stays open: the east basin's floor ends in two hard straight edges. No new findings.

## What I am unsure of, as in r0

- **ledge-3 (H-8)** shuts the east side of the hollow, where the game map shows an open way. The measured rise is mostly 1.5 to 5 yalm and the 3D view shows a bank, so I left it. At its east end, near (1078, 971), the slope is gentler and people may get up. A walk in the game would settle it.
- **The gap between ledge-10 and ledge-11 (I-8)**, near (1161, 1002), is drawn as a ramp but is steep. The measure tool finds no step at x 1160 and 1161, but it does from x 1163 on.
- **North and east basins**: the data has floor, the game map has hills. Whether players get there is not known.
- **West inlets of Azouph Isle**: the game map is very faint at the west edge, so the water there is a fair reading, not a certain one.

## What the tools flagged and I did not raise

- Loose ends: the coast at the map's edge, ledges people walk round, and the open data edges of the east basin.
- Doors: _27a has no wall near it. _275 lies on Azouph Isle and _274 in the sea; this map has no floor at either.
- Drops with no line: 579 beside walked floor. I measured the ledges and looked at the tallest entries, not at every one.
''')
