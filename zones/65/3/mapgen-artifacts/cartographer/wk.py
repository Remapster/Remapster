import json
from shapely.geometry import shape,Point,box,Polygon
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'))
fs=[(f.get('id'),f['properties'],shape(f['geometry'])) for f in d['features']]
for i,p,g in fs: print(i,p,[round(v) for v in g.bounds],len(getattr(g,'interiors',[])))
L0=unary_union([g for i,p,g in fs if p.get('level')==0])
print(L0.geom_type)
g=max(getattr(L0,'geoms',[L0]),key=lambda q:q.area)
for y in (917,918,918.5,919): print(y,[ (x,g.contains(Point(x,y))) for x in range(884,910,2)])
print('outer'); s=Polygon(g.exterior).simplify(1.0)
print(' '.join(f'{round(x)},{round(y)}' for x,y in s.exterior.coords))
for h in g.interiors: print('hole',round(Polygon(h).area),' '.join(f'{round(x)},{round(y)}' for x,y in Polygon(h).simplify(1).exterior.coords))
