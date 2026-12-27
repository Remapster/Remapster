import json
from shapely.geometry import shape,Polygon
for f in json.load(open('walkable.geojson'))['features']:
    if f['properties']['level']==0:
        for r in shape(f['geometry']).interiors:
            b=r.bounds
            if b[3]<1115 and not(b[0]>1140): 
                q=Polygon(r).simplify(1.0); print(round(q.area),' '.join(f'{round(x)},{round(y)}' for x,y in q.exterior.coords))
