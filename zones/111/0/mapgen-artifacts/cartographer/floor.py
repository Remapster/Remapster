import json
from shapely.geometry import shape,box,Polygon
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'))
g=shape(d['features'][0]['geometry'])
print(sorted([(round(Polygon(i).area),[round(v) for v in Polygon(i).bounds]) for i in g.interiors],reverse=True)[:45])
f=Polygon(g.exterior)
c=f.buffer(4).buffer(-4)
print(f.area,c.area,c.geom_type,len(c.interiors),[(round(Polygon(i).area),[round(v) for v in Polygon(i).bounds]) for i in c.interiors])
add=c.difference(f)
print([(round(a.area),[round(v) for v in a.bounds]) for a in sorted(add.geoms,key=lambda a:-a.area)[:40]])
