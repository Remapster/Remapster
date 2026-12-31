import json,re
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
R=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('reachable.geojson'))['features']])
s=open('drawing.svg').read()
for m in re.finditer(r'<path\b[^>]*>',s):
    t=m.group(0); i=re.search(r'\bid="(floor-[^"]*)"',t); d=re.search(r'\sd="([^"]*)"',t)
    if not i or not d or 'data-layer="floor' not in t: continue
    g=None
    for sub in d.group(1).split('M')[1:]:
        n=[float(x) for x in re.findall(r'-?\d+\.?\d*',sub)]
        p=list(zip(n[::2],n[1::2]))
        if len(p)<3: continue
        q=Polygon(p).buffer(0); g=q if g is None else g.symmetric_difference(q)
    if g is None: continue
    u=g.difference(R.buffer(1)).buffer(-2.5).buffer(2.5)
    for p in getattr(u,'geoms',[u]):
        if p.area>90: print(i.group(1),'box',[round(v) for v in p.bounds],'px2',round(p.area),'at',[round(c.x) if 0 else round(c.x) for c in [p.representative_point()]],round(p.representative_point().y))
