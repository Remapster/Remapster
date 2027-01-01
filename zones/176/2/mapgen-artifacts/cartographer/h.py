import json
from shapely.geometry import shape,Polygon,box
d=json.load(open('walkable.geojson'))
for (n,b) in dict(H3=(980,320,1090,500),G5=(840,575,925,665),H8=(995,965,1090,1050),I11=(1085,1380,1185,1465),pool=(890,850,945,940)).items():
  print('==',n)
  for f in d['features']:
    g=shape(f['geometry'])
    for k,r in enumerate([g.exterior,*g.interiors]):
      p=Polygon(r)
      if p.within(box(*b)) and p.area/10.24>1: print(f['properties']['piece'],'ext' if k==0 else 'hole',round(p.area/10.24,1),[round(x) for x in p.bounds],f['properties']['h'] if k==0 else '', len(r.coords))
