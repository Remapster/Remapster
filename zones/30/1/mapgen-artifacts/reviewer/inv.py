import json,re,sys
try:
    from shapely.geometry import shape,Polygon
    from shapely.ops import unary_union
except Exception as e: print(e); sys.exit()
g=json.load(open('walkable.geojson'))
from collections import Counter
print(Counter(str({k:v for k,v in f['properties'].items() if k in('level','kind')}) for f in g['features']))
w=unary_union([shape(f['geometry']).buffer(0) for f in g['features'] if 'Polygon' in f['geometry']['type']])
s=open('drawing.svg').read()
fl={}
for m in re.finditer(r'<path id="(floor-\d+)"[^>]* d="([^"]+)"',s):
    p=None
    for sub in m[2].split('Z'):
        pts=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sub)]
        if len(pts)>2:
            q=Polygon(pts).buffer(0); p=q if p is None else p.symmetric_difference(q)
    fl[m[1]]=p
def show(t,d):
    d=d.buffer(-1.5).buffer(1.5)
    for q in sorted(getattr(d,'geoms',[d]),key=lambda q:-q.area)[:16]:
        if q.area>25: print(t,round(q.area),[round(v) for v in q.bounds])
for k in ('floor-1','floor-2','floor-3','floor-4','floor-5','floor-6'): show(k+' invented',fl[k].difference(w))
show('undrawn',w.difference(unary_union(list(fl.values()))))
