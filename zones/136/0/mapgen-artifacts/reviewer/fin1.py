import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The last ledge with floor nobody can reach is bare paper now, and nothing else on the map moved. All raised ground outside the walked floor looks the same, and the north-east terrace is as the remark asks. What is left is one low blemish for compose, the dark knot in the north coast."
d['coverage']['H-11']="unchanged; the way south is open into the dashed tunnel, no line across it"
d['new']=[]
d['changes']=[
{"id":"F001","status":"open","why":"the dark knot at (1465, 565) and the pale coast beside it are still there"},
{"id":"F008","status":"fixed","why":"floor-5 is gone and the ledge is bare paper right up to both lines; wall-15 has its full strength, wall-38 is pale, and the snow south of wall-15 is as it was"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r='out/report.md'; s=open(r).read()
i=s.index('## Routes')
s="""# Review r1, Beaucedine Glacier [S] (136/0), regeneration ticket #221

F008 is fixed: `floor-5` is gone, and the ledge in G-10 is bare paper like the other high ground. Nothing else on the map changed. The remark north-east-terrace-no-floor stays followed. Only F001 is open, the dark knot in the north coast; it is low and for compose. There are no new findings.

"""+s[i:]
s=s.replace("Raised floor-5 beside this route.","The ledge beside this route was floor-5, raised in r0 and now bare paper.")
a=s.index('- **floor-5.**'); b=s.index('- **The cliff drops.**')
s=s[:a]+"- **The ledge in G-10.** The editor's remark names only floor-6. I had floor-5 taken out by the rule for raised ground (F-05); an editor who wants it back can say so.\n"+s[b:]
open(r,'w').write(s)
