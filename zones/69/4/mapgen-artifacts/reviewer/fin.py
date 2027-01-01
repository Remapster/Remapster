import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The south dead end in G-12 is now blunt, on the points the ticket gives, and the finding on it is closed. The map reads well: every way is open, all eight passages run on and fade, and the three one-way arrows are in place. No new finding."
d['remarks']={"cartographer:ticket-2026-12-31":"followed"}
d['new']=[]
d['changes']=[{"id":"F001","status":"fixed","why":"Looked at zoom 10: wall-tdb1c2 and the edge of floor-1 both run (870,1562), (869,1567), (865,1570), (859,1569), (858,1562). The end is blunt, about 10 px wide, and lies on the end of the texture and the walkable floor."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('## Routes'); routes=r[i:r.index('## Unsure')]
routes=routes.replace("- G-12 to the south dead end: closed, but its tip is a point (F001).","- G-12 to the south dead end: closed, and its end is blunt now (F001 fixed). Clear.")
open('out/report.md','w').write('''# Review r0, map 69/4 (Leujaoam Sanctum)

No new finding, and none left open.

The ticket `ticket-2026-12-31` is followed: the south dead end in G-12 ends blunt and about 10 px wide. The wall and the edge of the floor run on the points the ticket gives, and they lie on the end of the texture and the walkable floor. F001 is fixed.

Looked at again and found right:

- **The other two dead ends**, G-7 and J-11: at zoom 12 their drawn ends are rounded and lie within about 3 px of the walkable floor. They narrow a little more than the data does, too little to raise.
- **Ledges and arrows**: ledge-1 and ledge-2 cross the whole way, and `stops.geojson` has its only drops there. Both arrows point to the low side. The small arrow in the west passage of H-4 is in place, with floor free on both sides.
- **Doors**: the six "wall through" are the side walls of the tunnel inside the door's long box. No wall crosses the way.
- **Drops without a line**: I judged them by the heights and the texture in the cell pictures: ice frames, tunnel sides and rough rock. I saw no further edge across a way.
- **Stepped bends**: the five climb about 4 yalms each, and the texture shows treads. The stair lines stay.
- **Rock pillar** in I-8: closed, with bare paper inside.

'''+routes+'''## Unsure

- That nobody can climb back up the three drops is judged from the heights, not tried in the game.
- I made no 3D views in this review. That the ground drops behind the H-4 passage, and not behind five of the others, comes from the last review, which also noted that ice hid part of the view at some of them.
''')
