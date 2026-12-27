import json
from shapely.geometry import shape,box,Polygon
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'))
u=unary_union([shape(f['geometry']).buffer(0) for f in g['features'] if f['properties']['level']<2]+[box(1101,966,1130,1099)])
u=u.buffer(2.5).buffer(-4).buffer(1.5)
if u.geom_type!='Polygon': 
    print([ (round(p.area),p.bounds) for p in u.geoms]); u=max(u.geoms,key=lambda p:p.area)
for r in [u.exterior]+[i for i in u.interiors if Polygon(i).area>60]:
    s=r.simplify(1.1)
    print(round(Polygon(r).area),len(s.coords),' '.join('%d,%d'%(round(x),round(y)) for x,y in s.coords));print()
