import json
from shapely.geometry import shape,Point
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'))
print(list(g)[:6],g['features'][0]['properties'])
for f in g['features']:
    s=shape(f['geometry'])
    for p in getattr(s,'geoms',[s]):
        if p.geom_type!='Polygon': continue
        for r in p.interiors:
            b=r.bounds; w,h=b[2]-b[0],b[3]-b[1]
            if max(w,h)>=5: print([round(v) for v in b],round(w,1),round(h,1),f['properties'].get('level'))
