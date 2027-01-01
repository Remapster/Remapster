import json
for f in json.load(open('stops.geojson'))['features']:
  p=f['properties']; g=f['geometry']; c=g['coordinates']
  while isinstance(c[0][0],list): c=[q for s in c for q in s]
  xs=[q[0] for q in c]; ys=[q[1] for q in c]
  if p.get('kind',p.get('type'))=='unseen': continue
  print([round(v) for v in (min(xs),min(ys),max(xs),max(ys))],{k:v for k,v in p.items()})
