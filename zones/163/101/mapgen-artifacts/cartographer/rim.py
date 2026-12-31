import json
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'))
fs=[shape(f['geometry']).buffer(0) for f in d['features'] if f['properties'].get('level',0)==0]
u=unary_union(fs)
u=u.buffer(5,join_style=2).buffer(-5,join_style=2)
u=u.buffer(-11,join_style=2).buffer(11,join_style=2)
gs=list(u.geoms) if u.geom_type!='Polygon' else [u]
for g in gs:
    print(int(g.area),' '.join('%d,%d'%(round(x),round(y)) for x,y in Polygon(g.exterior).simplify(3.5).exterior.coords))
