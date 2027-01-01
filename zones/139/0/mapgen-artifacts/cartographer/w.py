import json
for f in json.load(open('walkable.geojson'))['features']:
  g=f['geometry'];ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
  for p in ps:
    for i,r in enumerate(p):
      if len(r)>11 or i==0: print(i,len(r),' '.join('%d,%d'%(a,b) for a,b,*_ in r))
