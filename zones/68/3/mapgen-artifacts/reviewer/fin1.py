import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map is right and readable. The middle way to Wajaom Woodlands now turns east clear of the round chamber, and both exit arrows start at the open ends of their roads. Only the light border of the red arrows is left, which is for compose and the editors."
d['changes']=[
{"id":"F001","status":"fixed","why":"floor-5 turns east at about y 945 and ends open at x 973, about 10 px clear of the round chamber's wall and joined to the tunnel without a seam. It no longer seems to lead into the chamber."},
{"id":"F002","status":"fixed","why":"Both arrows start just past the open end of their road, z1wc at floor-4 and z1wi at floor-5, and clear every wall. That of z1wc is steeper than straight at the name, which is fine: straight it would run into the round hall."},
{"id":"F003","status":"open","why":"Unchanged: the light border still fades ledge-1, ledge-2, ledge-t7a2a1 and the walls beside them. ledge-t1541d is in K-8, which has not changed. It waits for compose and the editors."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
a,b=r.split('## What I am unsure of',1)
import re
b=re.sub(r"- \*\*The middle way to Wajaom Woodlands\.\*\*.*\n","- **The middle way to Wajaom Woodlands.** It now bends east, to the shared name, as I asked. The game map's arrow there points west, and the data has nothing past the cut, so the bend is a choice.\n",b)
open('out/report.md','w').write("# Report, review r1 of map 68/3 (Aydeewa Subterrane)\n\nThe 16 cells of this review were looked at. F001 and F002 are fixed. F003, the light border of the red arrows, stays open for compose and the editors. Nothing new was found.\n\n## What I am unsure of"+b)
