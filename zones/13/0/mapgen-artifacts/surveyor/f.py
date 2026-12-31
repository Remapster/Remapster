import json
d=json.load(open('walkable.geojson'))
print([k for k in d if k!='features'])
for f in d['features']: 
  p=f['properties']; print(p, f['geometry']['type'], [len(r) for r in (f['geometry']['coordinates'] if f['geometry']['type']=='Polygon' else f['geometry']['coordinates'][0])])
