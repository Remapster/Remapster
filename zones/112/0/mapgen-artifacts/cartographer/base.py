import json,shapely
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
g=shape(json.load(open('walkable.geojson'))['features'][0]['geometry'])
if __name__=='__main__':
  hs=sorted([Polygon(r) for r in g.interiors],key=lambda p:-p.area)
  for h in hs:
    b=[round(x) for x in h.bounds]
    print(b, 'area',round(h.area), 'len',round(h.length),'thin' if h.buffer(-1.3).is_empty else '')
  box=shapely.box(400,600,1460,1400)
  N=box.difference(g); O=N.buffer(-1.3).buffer(1.35)
  T=N.difference(O)
  print('THIN')
  for t in T.geoms:
    if t.length>14: print([round(x) for x in t.bounds], round(t.area,1), round(t.length))
