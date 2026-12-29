import json
d=json.load(open('walkable.geojson'))
print(d.keys()); f=d['features']; print(len(f)); print(json.dumps(f[0])[:700]); print(f[1]['properties'])
