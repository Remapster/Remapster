import json
for f in ("features.geojson","walkable.geojson","reachable.geojson","stops.geojson","barriers.geojson"):
    d=json.load(open(f)); print("==",f,len(d["features"]),{k:v for k,v in d.items() if k!="features"} if len(str({k:v for k,v in d.items() if k!="features"}))<800 else "")
    for x in d["features"]:
        p=x["properties"]; s=json.dumps(p)
        if f=="features.geojson" and not any(w in s.lower() for w in ("water","terrain","hollow")): continue
        g=x["geometry"]; c=json.dumps(g["coordinates"])
        print(s[:400],g["type"],c[:700] if f=="features.geojson" else len(c))
