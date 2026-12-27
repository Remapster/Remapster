import json
from shapely.geometry import shape,box
g=json.load(open('walkable.geojson'))
print(g['features'][0]['properties'])
for b in [(915,962,940,982),(955,984,985,1000),(960,1048,985,1064),(980,900,1004,916),(1140,982,1160,1002)]:
  B=box(*b)
  for f in g['features']:
    s=shape(f['geometry']).buffer(0)
    i=s.intersection(B)
    if i.area>1: print(b,{k:v for k,v in f['properties'].items() if k in('level','piece','id')},round(i.area),[ [round(x) for x in p.bounds] for p in getattr(i,'geoms',[i])])
