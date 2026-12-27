import json,re
from shapely.geometry import shape,LineString,Point
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'))
fs=g['features']; print(len(fs), fs[0]['properties'])
polys=unary_union([shape(f['geometry']).buffer(0) for f in fs])
print(polys.bounds)
s=open('drawing.svg').read()
L=[]
for m in re.finditer(r'<path id="((?:wall|ledge)-[^"]*)"[^>]* d="([^"]*)"',s):
    n=[float(x) for x in re.findall(r'-?\d+\.?\d*',m[2])]
    pts=list(zip(n[::2],n[1::2]))
    if len(pts)>1:L.append(LineString(pts))
U=unary_union(L)
gs=polys.geoms if hasattr(polys,'geoms') else [polys]
out=[]
for p in gs:
    for r in p.interiors:
        l=LineString(r.coords)
        b=l.bounds; far=l.difference(U.buffer(5))
        if far.length>14: out.append((round(far.length),[round(x) for x in far.bounds]))
    e=LineString(p.exterior.coords); far=e.difference(U.buffer(5))
    for q in (far.geoms if hasattr(far,'geoms') else [far]):
        if q.length>14: out.append(('ext',round(q.length),[round(x) for x in q.bounds]))
for o in sorted(out,key=str): print(o)
