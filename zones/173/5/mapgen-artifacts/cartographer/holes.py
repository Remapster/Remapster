import json,shapely.geometry as g
d=json.load(open('walkable.geojson'))
for f in d['features']:
    s=g.shape(f['geometry'])
    for p in (s.geoms if hasattr(s,'geoms') else [s]):
        print('P',{k:v for k,v in f['properties'].items()},[round(b) for b in p.bounds],round(p.area/10.24))
        for h in p.interiors:
            q=g.Polygon(h)
            if q.area>60:
                q=q.simplify(1.2); print('  H',round(q.area/10.24),[(round(x),round(y)) for x,y in q.exterior.coords])
