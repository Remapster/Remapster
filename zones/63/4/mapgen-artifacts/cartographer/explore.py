import json
from shapely.geometry import shape,box,Polygon
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'))
fs=[]
for f in d['features']:
    g=shape(f['geometry'])
    m=max(abs(v) for v in g.bounds)
    fs.append(g.buffer(0))
print(m)
u=unary_union(fs).buffer(.7).buffer(-.7)
ps=list(u.geoms) if u.geom_type=='MultiPolygon' else [u]
for p in ps:
    print(p.area,p.bounds,[ (round(Polygon(r).area),Polygon(r).bounds) for r in p.interiors])
p=max(ps,key=lambda p:p.area)
s=p.simplify(1.0)
c=[(round(x),round(y)) for x,y in s.exterior.coords]
print(len(c)); print(c)
