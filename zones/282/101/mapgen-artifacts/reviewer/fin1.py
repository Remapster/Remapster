import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['I-9']="open floor"; d['coverage']['I-10']="open floor"
d['summary']="The two rocks south of the island are closed outlines now and look like all the others. The arena is closed, its rocks and island read at once, and nothing is left open."
d['new']=[]
d['changes']=[{"id":"F001","status":"fixed","why":"wall-9 and wall-10 are closed, with paper inside and no floor, and lie on the feet of the rocks in the arena height map. The stencil rock-south keeps clear of wall-9."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
r=r.replace("# Review r0 of","# Review r1 of").replace("two open hooks that nobody can read as rocks. Raised.","two closed rocks, wall-9 and wall-10, with a free way round each and between them and the island. Walked again in r1; F001 is fixed.")
r=r.replace("- Whether people can really get up the two rocks south of the island was not tried in the game.","- One flank of each rock south of the island may be walked up. They are drawn closed, like the other rocks; nobody tried it in the game.")
open('out/report.md','w').write(r)
