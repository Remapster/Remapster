import json
d=json.load(open('walkable.geojson'))
for f in d['features']:
  g=f['geometry'];p=f['properties']
  polys=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
  print({k:str(v)[:60] for k,v in p.items()})
  for q in polys:
    for r in q: print('  ',len(r),' '.join('%d,%d'%(round(a[0]),round(a[1])) for a in r)[:900])
