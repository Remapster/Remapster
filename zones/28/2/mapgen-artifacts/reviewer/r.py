import json
for f in ("reachable","stops","walkable"):
    d=json.load(open(f+".geojson"))
    print(f,len(d["features"]),{k:v for k,v in d.items() if k!="features"})
    for ft in d["features"]:
        g=ft["geometry"];c=g["coordinates"]
        rings=c if g["type"]=="Polygon" else [r for p in c for r in p] if g["type"]=="MultiPolygon" else [c] if g["type"]=="LineString" else c
        for r in rings:
            for name,(a,b,x,y) in {"n":(1245,680,1320,725),"nu":(1255,790,1300,835),"sw":(1130,1300,1175,1365),"s":(1255,1315,1305,1375)}.items():
                p=[(round(q[0]),round(q[1])) for q in r if a<=q[0]<=x and b<=q[1]<=y]
                if p: print(f,name,ft["properties"],p[:60])
