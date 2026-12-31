import json
for f in json.load(open('walkable.geojson'))['features']:
  g=f['geometry'];p=f['properties']
  for poly in ([g['coordinates']] if g['type']=='Polygon' else g['coordinates']):
    for r in poly:
      print(p,len(r),' '.join('%d,%d'%(round(a[0]),round(a[1])) for a in r) if len(r)<4000 else '')
