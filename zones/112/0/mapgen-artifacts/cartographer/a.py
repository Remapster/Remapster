import json
from shapely.geometry import shape
d=json.load(open('walkable.geojson'))
print({k:(v if k!='features' else len(v)) for k,v in d.items()})
fs=[]
for f in d['features']:
    g=shape(f['geometry']); fs.append((g.area,f['properties'],g))
fs.sort(key=lambda t:-t[0])
for a,p,g in fs[:8]: print(round(a),p,g.geom_type,[round(x) for x in g.bounds],len(getattr(g,'interiors',[])))
g=fs[0][2]
from shapely.geometry import Polygon
gs=[g] if g.geom_type=='Polygon' else list(g.geoms)
for q in gs:
    print('ring',len(q.exterior.coords),q.bounds, 'simpl',len(q.simplify(1.2).exterior.coords))
    for r in q.interiors:
        P=Polygon(r)
        if P.area>12: print(round(P.area),[round(x) for x in P.bounds],len(P.simplify(1.0).exterior.coords))
