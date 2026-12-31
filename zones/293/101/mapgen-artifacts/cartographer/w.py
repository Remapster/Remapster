import json
for f in ("walkable.geojson","reachable.geojson","barriers.geojson","stops.geojson"):
    d=json.load(open(f)); print(f,len(d["features"]))
    for x in d["features"]:
        g=x["geometry"]; P=g["coordinates"] if g["type"]=="MultiPolygon" else [g["coordinates"]]
        for p in P:
            r=p[0]; xs=[q[0] for q in r]; ys=[q[1] for q in r]
            print({k:v for k,v in x["properties"].items() if k!="id"}, len(r),len(p)-1,[min(xs),min(ys),max(xs),max(ys)])
            if len(r)>60: print([q for q in r if 850<q[0]<1200])
