import json
g=json.load(open('walkable.geojson'));print(g.keys());f=g['features'][0];print(f['properties'], f['geometry']['type'])
