import json
for n in('walkable','reachable'):
  for f in json.load(open(n+'.geojson'))['features']:
    g=f['geometry'];ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    print(n,f.get('id'),f['properties'],[[len(r) for r in p] for p in ps])
    if n=='walkable':
      for p in ps:
        for r in p:
          print('  ring',' '.join('%d,%d'%(a,b) for a,b in r))
