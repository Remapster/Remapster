import json
for f in ("reachable","walkable"):
    d=json.load(open(f+".geojson"))
    for x in d["features"]:
        g=x["geometry"]; ps=g["coordinates"] if g["type"]=="Polygon" else [r for p in g["coordinates"] for r in p]
        print(f,x.get("id"),str(x["properties"])[:300],g["type"],[len(r) for r in ps])
        if f=="reachable":
            for r in ps: print(" ".join("%d,%d"%tuple(p[:2]) for p in r)[:9000])
