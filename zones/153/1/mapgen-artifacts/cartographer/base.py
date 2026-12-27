import json
from shapely.geometry import Polygon,shape
from shapely.ops import unary_union
import pickle
d=json.load(open('walkable.geojson'))
L0=[shape(f['geometry']).buffer(0) for f in d['features'] if f['properties']['level']==0]
for g in L0: print(round(g.area),[round(v) for v in g.bounds])
u=unary_union(L0)
gs=getattr(u,'geoms',[u])
for g in gs:
    print('piece',round(g.area),[round(v) for v in g.bounds])
    for r in g.interiors:
        p=Polygon(r)
        if p.area>92: print('  hole',round(p.area),[round(v) for v in p.bounds])
pickle.dump(u,open('scratch/u.pkl','wb'))
