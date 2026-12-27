import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='machines': e['text']="The ring on three legs in the central shaft and in the ten hexagons of the towers comes from the texture and the 3D view. The game map does not draw it. The rings are platforms people walk on, so they have no fill and are open on the side of their ramp. The central ring is a half ring: the pit outline round the platform closes its sides."
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("# Decorator, 35/2, round r0\n\nThere were no remarks and no findings.\n","""# Decorator, 35/2, round r1

## Findings
- F002, fixed: the eleven rings have no fill, so the floor shows inside. The central ring is open at the south, where its ramp comes up. The ten rings in the hexagons are open on the side of their ramps too, which the finding did not ask for: the ramp there is the same.

There were no remarks. The rest is as in r0.
""")
open('out/report.md','w').write(r)
