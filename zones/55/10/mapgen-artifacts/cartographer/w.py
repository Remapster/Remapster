import json
from shapely.geometry import shape,Polygon
d=json.load(open('walkable.geojson'))
for f in d['features']:
    g=shape(f['geometry']); ps=[g] if g.geom_type=='Polygon' else g.geoms
    for p in ps:
        if p.area<40: continue
        print(f.get('id'),f['properties'],round(p.area))
        for r in [p.exterior,*p.interiors]:
            q=Polygon(r)
            if q.area<15: continue
            s=q.simplify(1.3).exterior
            print('  ring',round(q.area/2.56),'yalm2',' '.join(f'{x:.0f},{y:.0f}' for x,y in s.coords))
