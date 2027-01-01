import json
from shapely.geometry import shape,box
F=[(f['properties'],shape(f['geometry']).buffer(0)) for f in json.load(open('walkable.geojson'))['features']]
S=[(f['properties'],shape(f['geometry'])) for f in json.load(open('stops.geojson'))['features']]
B=[(f['properties'],shape(f['geometry'])) for f in json.load(open('barriers.geojson'))['features']]
a=[g for p,g in F if p.get('piece')==5][0]; b=[g for p,g in F if p.get('piece')==3][0]
print(a.distance(b))
m=box(1015,380,1055,420)
print('5',a.intersection(m).wkt[:1200]);print('3',b.intersection(m).wkt[:1500])
for n,L in(('stop',S),('bar',B)):
  for p,g in L:
    if g.intersects(m): print(n,p,g.wkt[:500])
