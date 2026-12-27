import json
from shapely.geometry import shape,Polygon
for f in json.load(open('walkable.geojson'))['features']:
    p=shape(f['geometry'])
    if f['properties'].get('piece') in(0,1):
        for r in p.interiors:
            q=Polygon(r); a=q.area/2.56
            if 15<a<160:
                m=q.minimum_rotated_rectangle
                print(f['properties']['piece'],[round(v) for v in q.centroid.coords[0]],round(a),[tuple(round(v) for v in c) for c in list(m.exterior.coords)[:4]],round(q.area/m.area,2))
