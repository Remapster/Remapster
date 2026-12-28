import json,sys
d=json.load(open('walkable.geojson'))
for f in d['features'][:5]: print({k:v for k,v in f['properties'].items()}, f['geometry']['type'], [len(r) for r in (f['geometry']['coordinates'] if f['geometry']['type']=='Polygon' else [])])
