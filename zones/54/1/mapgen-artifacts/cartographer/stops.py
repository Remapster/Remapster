import json,re
from shapely.geometry import shape,LineString
from shapely.ops import unary_union
s=open('out/drawing.svg').read()
L=[]
for m in re.finditer(r'<path id="([^"]+)"[^>]*data-layer="walls"[^>]* d="([^"]*)"',s):
    p=[tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',m[2])]
    if m[2].endswith('Z'): p.append(p[0])
    L.append(LineString(p))
U=unary_union(L).buffer(4)
from collections import Counter
n=Counter()
for f in json.load(open('stops.geojson'))['features']:
    p=f['properties']; g=shape(f['geometry']); r=g.difference(U)
    n[p['kind'],p.get('top'),p.get('beyond')]+=1
    if r.length>4 and p.get('top')!='not reached':
        c=r.representative_point() if r.geom_type!='LineString' else r.interpolate(.5,True)
        print(p['kind'],p.get('beyond'),p.get('down_to') or p.get('from'),'fall',p.get('fall'),'h',p.get('h'),'len',p['length'],'back',p.get('way_back'),'uncov',round(r.length),[round(v) for v in g.bounds])
print(n)
