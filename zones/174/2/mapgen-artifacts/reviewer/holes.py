import json,re
from xml.etree import ElementTree as ET
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
fs=json.load(open("walkable.geojson"))["features"]
print({k:v for k,v in fs[0]["properties"].items()}, len(fs), fs[0]["geometry"]["type"])
W=unary_union([shape(f["geometry"]).buffer(0) for f in fs])
R=unary_union([shape(f["geometry"]).buffer(0) for f in json.load(open("reachable.geojson"))["features"]])
F=[];O=[]
for e in ET.parse("drawing.svg").iter():
    d=e.get("d");i=e.get("id") or ""
    if not d: continue
    rings=[[tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',s)] for s in d.split("M") if s.strip()]
    if i=="floor-1":
        ps=sorted((Polygon(r).buffer(0) for r in rings if len(r)>2),key=lambda p:-p.area)
        X=ps[0]
        for p in ps[1:]: X=X.difference(p)
        print("floor rings",[(int(p.area),tuple(int(v) for v in p.bounds)) for p in ps]); FL=X
for n,A in (("walkable",W),("reachable",R)):
    D=FL.difference(A)
    print(n,"not in it, inside the drawn floor:")
    for g in sorted(getattr(D,"geoms",[D]),key=lambda g:-g.area)[:25]:
        q=g.buffer(-3)
        if q.area>5: print("  area",int(g.area),"thick",int(q.area),[int(v) for v in g.bounds],"at",[int(v) for v in q.representative_point().coords[0]],"touches edge" if g.distance(FL.exterior)<1 or any(g.distance(Polygon(r).exterior)<1 for r in FL.interiors) else "FREE")
E=W.difference(FL)
print("walkable outside drawn floor:")
for g in sorted(getattr(E,"geoms",[E]),key=lambda g:-g.area)[:15]:
    if g.buffer(-3).area>5: print("  ",int(g.area),[int(v) for v in g.bounds])
