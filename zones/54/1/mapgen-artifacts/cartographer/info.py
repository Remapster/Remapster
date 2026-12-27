import json,re
from shapely.geometry import shape,Point
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'))
print({k:v for k,v in g.items() if k!='features'})
for f in g['features'][:3]: print(f['properties'], f['geometry']['type'])
L={}
for f in g['features']:
    p=f['properties']; s=shape(f['geometry']).buffer(0)
    L.setdefault(p.get('level'),[]).append((s,p))
for k,v in L.items():
    print('L',k,len(v))
    for s,p in sorted(v,key=lambda t:-t[0].area)[:45]:
        if s.area>60: print(round(s.area),[round(b) for b in s.bounds],'holes',len(getattr(s,'interiors',[])),{a:b for a,b in p.items() if a not in('level',)})
