# thin holes along the road: length, and the largest height step
import json
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'))
u=unary_union([shape(f['geometry']).buffer(0) for f in g['features'] if f['properties']['level']==0])
main=max(u.geoms,key=lambda p:p.area)
for r in main.interiors:
    q=Polygon(r); L=q.length/2; w=2*q.area/q.length
    if L>9 and w<1.3 : print([round(v) for v in q.bounds],round(L),'%.1f'%w)
