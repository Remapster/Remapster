import json,os
r=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")
d=json.load(open(os.path.join(r,"stops.geojson")))
print(len(d["features"]), d["features"][0]["properties"])
for f in d["features"]:
    p=f["properties"]; g=f["geometry"]; c=g["coordinates"]
    if g["type"]!="LineString": c=[q for l in c for q in l]
    xs=[q[0] for q in c]; ys=[q[1] for q in c]
    if p.get("kind")=="drop" or (min(ys)>1380):
        print({k:v for k,v in p.items()}, [round(v) for v in (min(xs),min(ys),max(xs),max(ys))])
