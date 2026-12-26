import json,sys
g=json.load(open('walkable.geojson'))
print(g.keys()); f=g['features']; print(len(f)); print({k:v for k,v in f[0]['properties'].items()}); print(f[0]['geometry']['type'])
