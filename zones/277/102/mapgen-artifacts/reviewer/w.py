import json
for f in ("walkable","reachable","barriers"):
    d=json.load(open(f+".geojson"))
    print(f,len(d["features"]))
    for x in d["features"]:
        g=x["geometry"]; 
        ps=[g["coordinates"]] if g["type"]=="Polygon" else g["coordinates"] if g["type"]=="MultiPolygon" else []
        for p in ps:
            r=p[0]; xs=[a[0] for a in r]; ys=[a[1] for a in r]
            if max(xs)>1600 or max(xs)<560: print(x["properties"],[round(v) for v in (min(xs),min(ys),max(xs),max(ys))],[[round(a[0]),round(a[1])] for a in r][:40])
