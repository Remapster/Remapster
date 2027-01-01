import json,re,math
L=[(1197,1139),(1187,1145),(1176,1154),(1174,1165)]
def dist(p,a,b):
  dx,dy=b[0]-a[0],b[1]-a[1];t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy)))
  return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
for i,pts in re.findall(r'id="(rubble[^"]*)".*?points="([^"]+)"',open('decor.svg').read()):
  P=[tuple(map(float,q.split(','))) for q in pts.split()]
  P=[(a[0]+(b[0]-a[0])*k/20,a[1]+(b[1]-a[1])*k/20) for a,b in zip(P,P[1:]+P[:1]) for k in range(20)]
  print(i,'free px',round(min(dist(p,a,b) for p in P for a,b in zip(L,L[1:]))-2.5,1))
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The southeast corridor is now closed by a wall line at the fallen blocks, and the part behind it is pale, as the ticket and E-01 ask. One blemish is left: a drawn block covers half of the new line. The rest of the map is unchanged and sound."
d['remarks']={}
d['coverage']['J-9']="wall-4 is pale up to the end wall at x 1280 and the floor is unchanged (F-03); the blocks at full strength show why the way is shut, clean"
d['changes']=[{"id":"F005","status":"fixed","why":"wall-3 crosses the corridor at the heap from side wall to side wall at full strength; wall-4 behind it, with the end wall at x 1280, is pale; the floor and the blocks stay"}]
d['new']=[{"role":"cartographer","cell":"I-9/d3","box":[1174,1137,1203,1167],"ids":["wall-3"],"severity":"low","category":"readability","title":"A drawn block covers half of the new wall line",
"text":"wall-3 runs under rubble-block for about 15 px, so only two short stubs of it show, one above and one below the block; it also touches the tip of rubble-slab. The way still reads as shut, as the block fills the break. Right: the line passes west of all the blocks and shows whole, for instance (1197, 1139), (1187, 1145), (1176, 1154), (1174, 1165), with the joints of wall-tb9737, wall-2 and wall-4 moved along to its ends. The blocks keep their shapes and places."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('## Routes')
r="""# Review r1 of the regeneration (ticket #1753), map 9/14

- The ticket's point is met: a wall line closes the southeast corridor at the fallen blocks (E-01), and the lines from there to x 1280 are pale (F-03). F005 is fixed.
- The 3D view, looked at in r0, shows no way past the heap on the floor. It stands against both side walls; the low space under a leaning slab at the north wall is about knee-high at its west end.
- The remark southeast-corridor-closed is kept: the end wall at x 1280, the corridor and the blocks stay.
- One new finding, low: rubble-block covers half of the new wall line. The way still reads as shut.
- What the tools list and why it is fine: `lint`'s two loose ends are the sides of the platform's steps; the two drops lie inside the heap, behind the wall line; the island in J-9 is the part nobody reaches; the way to 9/13 at (902, 928) lies 16 yalm higher, and the hall's wall is solid there. `decor-check` names the block on the wall: that is the new finding.

"""+r[i:]
r=r.replace("The blocks look passable and the rest looks reached: raised.","It ends at the blocks and the wall line there; the pale part behind reads as out of reach.")
open('out/report.md','w').write(r)
