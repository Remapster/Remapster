import json
from shapely.geometry import shape
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'))
P=[(f['properties'],shape(f['geometry'])) for f in g['features']]
U=unary_union([p.buffer(.6) for _,p in P]).buffer(-.6)
for q in U.geoms:
    if q.area<30: continue
    print('PIECE',[round(v) for v in q.bounds],round(q.area),len(q.interiors))
    if q.bounds[0]<300 or q.bounds[1]>1500 or (q.bounds[0]<800 and q.bounds[1]<345) :
        s=q.simplify(1.5)
        print(' ext',[(round(x),round(y)) for x,y in s.exterior.coords])
        for r in s.interiors: 
            print(' hole',[(round(x),round(y)) for x,y in r.coords])
