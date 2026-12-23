import json
g=json.load(open('walkable.geojson'))
for f in g['features']:
  p=f['properties']; print(p['level'],p['piece'],p['h'],len(json.dumps(f['geometry']))) if p['piece'] in(4,8,12,13,16,0,24,25) else 0
