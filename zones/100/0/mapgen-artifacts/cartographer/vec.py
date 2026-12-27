import json,pickle
from shapely.geometry import shape,Polygon,Point,box
from shapely.ops import unary_union
fs=json.load(open('walkable.geojson'))['features']
g=unary_union([shape(f['geometry']).buffer(0) for f in fs if f['properties']['piece']==0])
bars=[Polygon(f['geometry']['coordinates'][0]).buffer(.3) for f in json.load(open('features.geojson'))['features'] if f['properties'].get('rid') in('z2s4','z2s6')]
g=g.difference(unary_union(bars))
# drop tiny holes first (trunks, posts), so that they do not eat floor
g=max(g.geoms,key=lambda a:a.area) if hasattr(g,'geoms') else g
g=Polygon(g.exterior,[h for h in g.interiors if Polygon(h).area>6])
o=g.buffer(-2.5).buffer(2.5)
P=[p for p in (o.geoms if hasattr(o,'geoms') else [o])]
m=next(p for p in P if p.contains(Point(980,1200)))
print('pieces',[(round(p.area),[round(v) for v in p.bounds]) for p in sorted(P,key=lambda p:-p.area)[:8]])
print('EXT',' '.join('%d:%d,%d'%(i,x,y) for i,(x,y) in enumerate(m.simplify(1.6).exterior.coords)))
H=sorted([Polygon(h) for h in m.interiors],key=lambda h:-h.area)
for k,h in enumerate(H):
    if h.area<20:continue
    print('HOLE',k,round(h.area),[round(v) for v in h.bounds],' '.join('%d,%d'%(x,y) for x,y in h.simplify(1.3).exterior.coords))
pickle.dump((m,H),open('scratch/vec.pkl','wb'))
