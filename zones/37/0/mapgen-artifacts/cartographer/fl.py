import json
for f in ("walkable","reachable"):
    d=json.load(open(f+".geojson"))
    for x in d["features"]:
        p=x["properties"]; g=x["geometry"]
        c=g["coordinates"]; r=c[0] if g["type"]=="Polygon" else c[0][0]
        xs=[q[0] for q in r]; ys=[q[1] for q in r]
        if max(ys)>1270: print(f,p,g["type"],int(min(xs)),int(min(ys)),int(max(xs)),int(max(ys)), "holes",len(c)-1)
