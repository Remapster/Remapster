import json
p='out/review-delta.json'; d=json.load(open(p))
d["new"]=[f for f in d["new"] if f["ids"][0]!="quadrangle"]
d["coverage"]["H-8"]="the way from the palace opens wide into the Quadrangle; stairs right; the g of Quadrangle stands 1.8 px from stair.court-1, accepted: between the street wall and the stairs there is no room for 3 px on both sides"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read().replace("three low ones for the cartographer and decorator","one low one each for the cartographer and the decorator")
r+="- **Quadrangle.** Its g stands 1.8 px from the first line of the court stairs. The street is too narrow there for 3 px on both sides, so I accepted it.\n"
open('out/report.md','w').write(r)
print(len(d["new"]),[ (f["role"],f["severity"]) for f in d["new"]])
