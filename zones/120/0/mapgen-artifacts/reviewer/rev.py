import json,re
from shapely.geometry import shape,LineString
from shapely.ops import unary_union
polys=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features']])
B=polys.boundary.buffer(4)
s=open('drawing.svg').read()
for m in re.finditer(r'<path id="((?:wall|ledge)-[^"]*)"[^>]* d="([^"]*)"',s):
    n=[float(x) for x in re.findall(r'-?\d+\.?\d*',m[2])]
    pts=list(zip(n[::2],n[1::2]))
    if len(pts)<2: continue
    l=LineString(pts); d=l.difference(B)
    for q in (d.geoms if hasattr(d,'geoms') else [d]):
        if q.length>8 and (m[1].startswith('ledge') or q.length>12): print(m[1],round(l.length),'over walkable',round(q.length),[round(x) for x in q.bounds])
