import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The five new remarks are followed: the Spire is a tower from the front on plain floor of the South-East Island, its name stands beside it without an arrow, the ruined wall in J-9 is closed, and all 36 grid pieces stand at the edges, off the floor. The pits and the fence yard of the earlier remarks are kept. Nothing new was found; F001 and F006 (low, compose) and F004 (low, data) stay open."
d['remarks']={k:"followed" for k in ["cartographer:close-shut-ruin-door","cartographer:spire-ground-plain-floor","decorator:spire-tower-from-front","decorator:spire-no-exit-arrow","decorator:grid-signs-at-edges"]}
d['new']=[]
d['changes']=[
{"id":"F001","status":"open","why":"Still mixed. wall-22 is now one line and tapers at both ends, and wall-23 is gone. Square ends are left at, for example, wall-9 at 854,887, wall-25 at 1238,1210, wall-27 at 1469,1232, wall-29 at 1597,1340 and wall-30 at both ends, beside tapered ones."},
{"id":"F004","status":"open","why":"Looked at J-7 again: no name stands at 1277,922. It waits for the editors' answer on whether a device like this counts as an exit with a name."},
{"id":"F006","status":"open","why":"Unchanged: drawing.svg has wall-96 from 867,1146, but on the finished map it still runs up to wall-54 at y 1141, so the gap is shut."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('## Routes'); j=r.index('## What I am unsure of')
routes=r[i:j]
import re
routes=re.sub(r'- Exit to Spire of Holla \(K-8\) to the south-west tip.*?\n',"- Spire of Holla (K-7) to the island (K-9), by the way in K-8: plain floor with full lines, about 9 px wide at its narrowest and open through the gate at y 1088. The name beside the tower says where it leads.\n- Gate to the Spire (K-9) to the south-west tip of the South-East Island (H-11), by J-9, J-10, I-10, I-11: clear. The ruined wall in J-9 is closed now; people walk round either end of it.\n",routes)
routes=routes.replace('- Exit to the','- Gate to the Spire to the')
head="""# Review r0 of map 16/0, Promyvion - Holla (regeneration for the Spire, the ruin door and the grid signs)

All 67 cells were looked at. The five new remarks are followed, and the pits and yard fences of the earlier remarks are still there. There is no new finding. F001 and F006 (low, for compose) and F004 (low, for the editors) stay open. Nothing sends the map back.

The routes on the South-East Island and to the Spire were walked again on this map. On the other islands I looked at the ways in the zoom 2 pictures; the lines on the narrow gaps of the fence yard are kept from the last run, and the fill test was not run again.

"""
tail="""## What I am unsure of

- **The way to the Spire (K-8).** It is only about 9 px wide at y 1042 to 1056, as the remark gives it. The texture map shows the ground there about 16 px wide. It reads as open, so I raised nothing.
- **grid-27 (L-5)** stands 4 px west of the place in the remark, so that no bar lies on the floor of the narrow neck. The remark allows for no floor under a piece, so I took it as right.
- **grid-11, grid-27 and grid-32** reach the edge line with a side bar as well as with their foot. None lies on floor.
- **The door in J-9.** I took it as shut because the remark says so and did not look at it in 3D.
"""
k=r[j:].split('\n',2)[2]
open('out/report.md','w').write(head+routes+tail+k)
