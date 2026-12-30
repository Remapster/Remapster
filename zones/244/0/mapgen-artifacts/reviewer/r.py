import json
d=json.load(open("reachable.geojson"))
for f in d["features"]:
    g=f["geometry"];
    ps={"Polygon":[g["coordinates"]],"MultiPolygon":g["coordinates"]}.get(g["type"],[])
    for q in ps:
        for r in q:
            s=[tuple(round(v) for v in p[:2]) for p in r if 1105<p[0]<1185 and 920<p[1]<1015]
            if s: print(f["id"],f["properties"],s)
