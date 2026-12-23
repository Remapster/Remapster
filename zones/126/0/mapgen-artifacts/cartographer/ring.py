import json
from shapely.geometry import shape,Polygon
g=shape(json.load(open('walkable.geojson'))['features'][0]['geometry'])
print(g.area/.64)
for h in g.interiors:
    p=Polygon(h); print('hole',[round(v) for v in p.bounds],round(p.area/.64,1))
s=g.buffer(-1.2).buffer(2.4).buffer(-1.2)
print(s.geom_type)
for p in getattr(s,'geoms',[s]):
    q=p.simplify(1.3)
    print('OUTER',len(q.exterior.coords),' '.join(f'{i}:{round(x)},{round(y)}' for i,(x,y) in enumerate(q.exterior.coords)))
    for h in q.interiors:
        a=Polygon(h).area/.64
        if a>9: print('H',round(a),' '.join(f'{round(x)},{round(y)}' for x,y in h.coords))
