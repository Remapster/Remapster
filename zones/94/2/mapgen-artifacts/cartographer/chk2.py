import json
for f in ("walkable.geojson","reachable.geojson"):
    for i,ft in enumerate(json.load(open(f))["features"]):
        g=ft["geometry"]; P=g["coordinates"] if g["type"]=="MultiPolygon" else [g["coordinates"]]
        for p in P:
            for k,r in enumerate(p):
                if any(1070<=x[0]<=1138 and 860<=x[1]<=940 for x in r):
                    xs=[x[0] for x in r]; ys=[x[1] for x in r]
                    print(f,i,ft["properties"],"ring",k,"bbox",min(xs),min(ys),max(xs),max(ys))
