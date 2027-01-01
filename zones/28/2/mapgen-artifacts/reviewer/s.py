import json
for f in ("reachable","stops"):
    d=json.load(open(f+".geojson"))
    for ft in d["features"]:
        g=ft["geometry"];c=g["coordinates"]
        if f=="stops": print(ft["properties"],c[:4]); continue
        rings=c if g["type"]=="Polygon" else [r for p in c for r in p]
        for r in rings:
            p=[(round(q[0]),round(q[1])) for q in r if 790<=q[0]<=850 and 815<=q[1]<=848]
            if p: print(f,ft["properties"],p)
