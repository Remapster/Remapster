import json
from shapely.geometry import shape,Point
from shapely.ops import unary_union
for name in('walkable','reachable'):
    d=json.load(open(name+'.geojson'));print(name,len(d['features']),d['features'][0]['properties'])
    for f in d['features']:
        g=shape(f['geometry'])
        for p in getattr(g,'geoms',[g]):
            if p.area>500: print(' piece',f['properties'].get('level'),[round(v) for v in p.bounds],round(p.area/2.56),'yalm2')
            for r in p.interiors:
                from shapely.geometry import Polygon
                q=Polygon(r)
                if q.area/2.56>=6 and name=='walkable':print('  hole',[round(v) for v in q.bounds],round(q.area/2.56,1),'yalm2')
d=json.load(open('stops.geojson'))
from collections import Counter
print(Counter(f['properties']['kind'] for f in d['features']))
isl=[]
import re
s=open('walls.svg').read()
pol=[]
for m in re.finditer(r'data-kind="cliff" d="([^"]+)"',s):
    n=[float(x) for x in re.findall(r'-?\d+\.?\d*',m[1])];pol.append(Polygon(list(zip(n[::2],n[1::2]))))
for f in d['features']:
    g=shape(f['geometry']);x=min(p.exterior.distance(g) for p in pol)
    if x>6 or f['properties']['kind']!='unseen':print(f['id'],[round(v) for v in g.bounds],f['properties'],round(x))
b=json.load(open('barriers.geojson'))
for f in b['features']:
    g=shape(f['geometry'])
    x=min(p.exterior.distance(g) for p in pol)
    if x>4:print('barrier',[round(v) for v in g.bounds],f['properties'],round(x))
