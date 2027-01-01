import json,sys
for fn in('walkable','reachable'):
 for f in json.load(open(fn+'.geojson'))['features']:
  g=f['geometry'];ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
  print(fn,{k:v for k,v in f['properties'].items()},len(ps),f.get('id'))
  for p in ps:
    r=p[0];xs=[a[0] for a in r];ys=[a[1] for a in r];print('   ',len(p),[int(v) for v in(min(xs),min(ys),max(xs),max(ys))])
