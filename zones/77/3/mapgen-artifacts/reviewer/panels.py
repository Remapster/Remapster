# free walkable floor at the middle of each possible link between partition ring and hall wall
import json
from shapely.geometry import shape, LineString
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'))
print(g.get('units'), list(g['features'][0]['properties'].items())[:8])
geo=[shape(f['geometry']).buffer(0) for f in g['features']]
u=unary_union(geo); print(u.bounds)
k=4 if u.bounds[2]<600 else 1
b=json.load(open('barriers.geojson')); B=unary_union([shape(f['geometry']) for f in b['features']])
for cx,cy in [(704,704),(1024,704),(1024,864),(1344,1024),(1024,1184),(704,1344),(1024,1344)]:
  out=[]
  for i in (-36,0,36):
    for s in (-1,1):
      for ax in 'xy':
        # link runs outward at offset i from the ring (36) to the wall (72); cross it at 54
        if ax=='x': x,y=cx+s*54,cy+i; l=LineString([(x/k,(y-5)/k),(x/k,(y+5)/k)])
        else: x,y=cx+i,cy+s*54; l=LineString([((x-5)/k,y/k),((x+5)/k,y/k)])
        miss=l.difference(u).length*k; bar=l.intersects(B)
        if miss>.5 or bar: out.append((x,y,round(miss,1),bar))
  print((cx,cy),out)
