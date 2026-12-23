import json
g=json.load(open("walkable.geojson"))
pts=[]
for f in g["features"]:
    geo=f["geometry"]; ps=geo["coordinates"] if geo["type"]=="MultiPolygon" else [geo["coordinates"]]
    print({k:v for k,v in f["properties"].items() if len(str(v))<60}, len(ps))
    if f["properties"].get("level")!=0: continue
    for p in ps:
        for r in p: pts+=[(a[0],a[1]) for a in r]
for x in range(136,236,4):
    v=sorted(p[1] for p in pts if x<=p[0]<x+4)
    # clusters
    c=[]
    for q in v:
        if c and q-c[-1][1]<6: c[-1][1]=q
        else: c.append([q,q])
    print(x,[[round(a,1),round(b,1)] for a,b in c])
