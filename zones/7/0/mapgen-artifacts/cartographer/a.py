import json,shapely
from shapely.geometry import shape,box
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'));print({k:v for k,v in d.items() if k!='features'},len(d['features']),d['features'][0]['properties'])
for i,f in enumerate(d['features']):
    g=shape(f['geometry']);p=f['properties']
    if g.area>30: print(i,g.geom_type,round(g.area),[round(x) for x in g.bounds],len(g.interiors) if g.geom_type=='Polygon' else '',{k:p[k] for k in p if k in('level','reached','id','h_min','h_max')})
u=unary_union([shape(f['geometry']).buffer(0) for f in d['features'] if f['properties'].get('level')==0])
hs=[]
for p in getattr(u,'geoms',[u]):
    for r in p.interiors:
        q=shapely.Polygon(r); hs.append((q.length/2,q.area,q))
hs.sort(key=lambda t:-t[0]);print(len(hs))
for L,A,q in hs[:70]: print(round(L),round(A),[round(x) for x in q.bounds])
