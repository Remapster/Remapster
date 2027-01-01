import json,re
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
W=[]
s=json.load(open('stops.geojson'))['features']
w=[shape(f['geometry']) for f in json.load(open('walkable.geojson'))['features']]
print([ (round(p.area),p.bounds,len(p.interiors)) for p in w])
for p in w:
    for i in p.interiors:
        q=Polygon(i)
        if q.area/5.76>1.5: print('hole',round(q.area/5.76,1),[round(v) for v in q.bounds])
u=unary_union(w)
b=unary_union([x.exterior for x in w])
for f in s:
    g=shape(f['geometry']);d=g.interpolate(.5,normalized=True).distance(b)
    if d>14: print(f['id'],[round(v) for v in g.bounds],round(d),f['properties'])
