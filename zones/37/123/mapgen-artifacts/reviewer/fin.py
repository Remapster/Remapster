import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Both teleporter shafts have the paler lines that rim-pieces-pale asks for, on the four rim pieces behind the pillars; the pieces beside the corridor, the bridge and the platform keep full lines. The four shut gates are still closed and every hall can be reached. No findings."
d['remarks']={"cartographer:rim-pieces-pale":"followed"}
d['new']=[]; d['changes']=[]
json.dump(d,open(p,'w'),indent=1); print(len(d['coverage']))
r=open('out/report.md').read()
a=r.index('## Routes'); b=r.index('## What the checks flagged')
routes=r[a:b].rstrip()+"\n- Walked again in this run on four zoom 2 pictures, as all cells count as changed: the routes above still hold. In both shaft chambers the way ends on the platform; the paler rim behind the pillars reads as out of reach.\n\n"
open('out/report.md','w').write("""# Review r0, Temenos 37/123 (regeneration)

No findings. All 68 cells were looked at. There is no game map to compare with.

## Remark rim-pieces-pale

Followed, in both chambers alike (G-11, G-12, F-11, H-11 and I-11, I-12, J-11).

- Paler: the outer wall behind the upper pillars (wall-29, wall-32), the three lower pillars (wall-13 to wall-15, wall-19 to wall-21) and the shaft's edge along those pieces (wall-17, wall-23).
- Full: the two pieces beside the corridor, the two upper pillars, the bridge and the platform.
- Checked at a point in each piece: `reachable.geojson` has floor in the two pieces beside the corridor and on the platform, and none in the four behind the pillars.
- The marker map_to_a is at (1151,1455) in the brief, on the platform. The drawing has no sign for it, which is right (N-02).
- The four gates of the remark shut-gates are still closed: wall-24 (H-5), wall-25 (H-9), wall-26 (G-8), wall-27 (I-8).

"""+routes+"""## What the checks flagged

- lint: the four gaps at y 1297 are the jambs beside the door openings; the loose ends are the lower ends of the ramps, which are open; the stubs are the gate jambs.
- doors: _j1d is a box in the middle of the west platform, in no wall.
- drops: the four of about 1 yalm at y 1380 are the thin rails into the chambers, about 1 yalm long, too small for a line.
- reach: eight islands are the rim pieces behind the pillars, now paler; the ninth is the map itself, which has no walked exit to start from.

## Unsure

- Where the teleporter in the west shaft leads: the data names no target. If it is another zone, it needs that zone's name (N-02). The earlier question whether the shafts are lifts is settled by rim-pieces-pale, which calls them teleporter shafts.
- The halls at height 6 have the same tone as those at 0. H-01 allows it for a map with little height. An editor may want more contrast.
- The open gates and the shut door leaves were not looked at again in 3D in this run; the last run did, and their lines are at the same px.
""")
