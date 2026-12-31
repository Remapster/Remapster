import json
from shapely.geometry import shape,Point,box
for f in ("reachable.geojson","walkable.geojson"):
    d=json.load(open(f)); print(f,d.get("units"),{k:(v if len(str(v))<300 else '...') for k,v in d.items() if k!="features"})
    for name,b in (("south",box(787,1305,928,1397)),("west",box(488,757,640,853)),("sout-inner",box(800,1320,850,1370)),("main",box(1330,1330,1350,1350))):
        for g in d["features"]:
            try: s=shape(g["geometry"]).buffer(0)
            except Exception as e: continue
            a=s.intersection(b).area
            if a>1: print(f,name,{k:v for k,v in g["properties"].items() if len(str(v))<150},round(a),[round(x) for x in s.bounds])
d=json.load(open("stops.geojson"))
for g in d["features"]:
    s=shape(g["geometry"])
    print(g["properties"].get("kind"),[round(x) for x in s.bounds],{k:v for k,v in g["properties"].items() if k!='kind'})
