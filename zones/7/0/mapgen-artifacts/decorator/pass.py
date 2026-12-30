import sys,json; sys.path.insert(0,'scratch')
from tor import *
from shapely.geometry import shape
W=[(f['properties'],shape(f['geometry']).buffer(0)) for f in json.load(open('walkable.geojson'))['features']]
print({k:W[0][0][k] for k in list(W[0][0])[:8]}, W[0][1].bounds)
F=dict(all_floor())['floor-200']
for b in ((1366,1046,1380,1064),(1274,1172,1292,1184),(1372,1158,1388,1172),(1258,1020,1270,1030)):
    B=box(*b); print(b,'drawn ground',round(F.intersection(B).area),'of',B.area)
    for p,g in W:
        a=g.intersection(B)
        if a.area>1: print('  walk',p.get('id'),p.get('level'),round(a.area),[ [round(v,1) for v in q.bounds] for q in getattr(a,'geoms',[a]) if q.area>1])
