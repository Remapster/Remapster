import json
d=json.load(open("stops.geojson"));from collections import Counter
print({k:v for k,v in d.items() if k!="features"})
F=d["features"];print(Counter(f["properties"].get("kind") for f in F))
for f in F:
    p=f["properties"]
    g=f["geometry"]; c=g["coordinates"]; c=c if g["type"]=="LineString" else sum(c,[])
    xs=[q[0] for q in c];ys=[q[1] for q in c]
    if p.get("kind")=="drop": print([round(v) for v in(min(xs),min(ys),max(xs),max(ys))],p)
print([f["properties"] for f in F if f["properties"].get("kind")!="drop"][:2])
