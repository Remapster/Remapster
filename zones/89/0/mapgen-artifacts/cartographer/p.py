import json
d=json.load(open('walkable.geojson'))
for f in d['features']:
  c=f['geometry']['coordinates'];e=c[0]
  print(f['properties'],[round(v) for v in (min(p[0] for p in e),min(p[1] for p in e),max(p[0] for p in e),max(p[1] for p in e))],len(c))
