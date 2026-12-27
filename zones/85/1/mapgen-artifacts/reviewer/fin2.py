import json
p='out/review-delta.json'; d=json.load(open(p))
d['new']=[{"role":"cartographer","cell":"H-7/c3","box":[1039,905,1047,914],"ids":["wall-54","wall-48","wall-49","wall-50"],"severity":"low","category":"design",
"title":"four more thin bank lines poke out past the shore wall",
"text":"The same small nub as in F008, on the land side of the shore wall, at four more places, which I missed in r0: wall-54 at (1043, 909), wall-48 at (689, 1042), wall-49 at (753, 1042) and wall-50 at (909, 1069). W-04: a line that meets another ends inside it. Right: end each about 1 to 2 px earlier, on the water side, as done for wall-46. I looked at both ends of every thin bank line; the others are clean. Also in: E-8, F-8, G-8."}]
d['coverage']['H-7']="bridge open, river clean; the upper end of wall-54 pokes a little past the shore wall"
d['coverage']['E-8']="brown pit and river banks unchanged; the east end of wall-48 pokes a little past the shore wall"
d['summary']="The hollow and the rock bank east of the abbey have their lines, and the three thin bank lines named in F008 end at the shore wall. The map follows today's style guide. Only low blemishes are left: four more such bank ends, the river's cut-off ends for compose, and the editors' question on Devil's Finger."
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
r=r.replace("Only low findings are left, for the editors.","Only low findings are left: one new for the cartographer, on four thin bank lines that poke 1 to 2 px past the shore wall (I missed them in r0), and two for the editors.")
open('out/report.md','w').write(r)
