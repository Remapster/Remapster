import json
g=json.load(open("walkable.geojson"));print(g.keys());n=0
from collections import Counter
for f in g["features"]:
    p=f["properties"]
    if n<2: print(p,f["geometry"]["type"])
    n+=1
    def pts(c):
        if isinstance(c[0],(int,float)): yield c
        else:
            for x in c: yield from pts(x)
    P=list(pts(f["geometry"]["coordinates"]))
    xs=[q[0] for q in P];ys=[q[1] for q in P]
    if min(xs)<=241.6<=max(xs) and min(ys)<=145<=max(ys) and max(xs)-min(xs)<30: print(min(xs),min(ys),max(xs),max(ys),p)
