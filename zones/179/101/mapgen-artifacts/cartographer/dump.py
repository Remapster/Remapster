import json
for f in ("walkable.geojson",):
    for x in json.load(open(f))["features"]:
        p=x["properties"]; g=x["geometry"]
        polys=g["coordinates"] if g["type"]=="MultiPolygon" else [g["coordinates"]]
        print(x.get("id"),{k:v for k,v in p.items() if k in("level","area","h","reason","height")})
        for q in polys:
            for i,r in enumerate(q):
                if x.get("id","").startswith("floor.0") and len(r)>400: print(" ring",i,len(r))
                print("  ring",i," ".join(f"{round(a)},{round(b)}" for a,b,*_ in r)[:3500])
for x in json.load(open("stops.geojson"))["features"]:
    p=x["properties"]
    if p["kind"]!="drop": print(x["id"],p,x["geometry"]["coordinates"])
    else: print(x["id"],{k:p.get(k) for k in("down_to","fall","h","length","top","way_back")})
