import json
from shapely.geometry import shape,Polygon
g=json.load(open('walkable.geojson'))
for f in g['features']:
    s=shape(f['geometry'])
    for p in getattr(s,'geoms',[s]):
        for r in getattr(p,'interiors',[]):
            q=Polygon(r); b=q.bounds
            if max(b[2]-b[0],b[3]-b[1])>=9 : 
                m=q.minimum_rotated_rectangle; c=list(m.exterior.coords)
                from math import dist
                print([round(v) for v in b],'px2',round(q.area),'yalm2',round(q.area/2.56,1),'sides',round(dist(c[0],c[1]),1),round(dist(c[1],c[2]),1), [tuple(round(v) for v in x) for x in q.simplify(1).exterior.coords] if q.area<500 else '')
