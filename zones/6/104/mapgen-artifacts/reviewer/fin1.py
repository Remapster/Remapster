import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A clear, simple map: one ice tunnel from the exit to Uleguerand Range up to the arena, with the crevasse behind it. The two steep steps, in the arena and in the tunnel's bend, now have their ledge lines. Nothing is left to fix."
d['new']=[]
d['changes']=[{"id":"F001","status":"fixed","why":"ledge-1 runs down the steep face in the arena from wall-5 to (1153, 627), and ledge-2 along the step in the bend from (1186, 1415) to (1227, 1380). Both lie on the face in the height map and taper where the step turns into a slope. The longer ends of ledge-2 are right: the step goes on there. wall-1, wall-6 and the shelves' floor are as they were."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
a=r.index('## Routes'); r="""# Review r1 of map 6/104, Bearclaw Pinnacle

The 15 cells of this review looked at. F001 is fixed, and there is no new finding.
lint lists three open ends of ledge-1 and ledge-2. All three are meant: the steps run out there, and a slope leads up to each shelf. So neither needs a red arrow.
The drops listed are those of r0: one lies past the exit in the part left out, two are rock behind the drawn wall.

"""+r[a:]
r=r.replace("Raised: the step in the bend (J-11, I-11) and the one at the arena's east side (I-5).","Walked again in r1: the steps in the bend (J-11, I-11) and at the arena's east side (I-5) have their lines, and the way past both stays wide.")
open('out/report.md','w').write(r)
