import json
def inr(x,y,r):
    c=False
    for (a,b),(d,e) in zip(r,r[1:]+r[:1]):
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: c=not c
    return c
for n in("reachable","walkable"):
    for f in json.load(open(n+".geojson"))["features"]:
        g=f["geometry"]; ps=g["coordinates"] if g["type"]=="MultiPolygon" else [g["coordinates"]] if g["type"]=="Polygon" else []
        for w,x,y in(("W",840,1305),("W2",890,1305),("E",1160,1305),("E2",1210,1305)):
            if any(inr(x,y,[q[:2] for q in p[0]]) and not any(inr(x,y,[q[:2] for q in h]) for h in p[1:]) for p in ps):
                print(n,w,{k:v for k,v in f["properties"].items() if len(str(v))<80})
for f in json.load(open("stops.geojson"))["features"]: print(f["properties"],f["geometry"]["coordinates"])
