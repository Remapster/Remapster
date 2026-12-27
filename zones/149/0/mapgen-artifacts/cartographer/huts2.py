import json,math
from shapely.geometry import shape,Polygon,box
from shapely import affinity
import shapely
pieces=[shape(f['geometry']) for f in json.load(open('walkable.geojson'))['features'] if f['properties'].get('piece')==0]
hs=[]
for r in pieces[0].interiors:
    q=Polygon(r)
    if not 40<q.area/2.56<160: continue
    c=[tuple(round(v,1) for v in p) for p in q.simplify(1).exterior.coords]
    if q.area/2.56>100: print('pair',round(q.area/2.56),c)
