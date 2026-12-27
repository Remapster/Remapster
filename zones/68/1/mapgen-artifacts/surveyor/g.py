import json
d=json.load(open('walkable.geojson'))
print(d.keys())
fs=d['features'];print(len(fs))
for f in fs[:4]:print(f['properties'],f['geometry']['type'],str(f['geometry']['coordinates'])[:150])
import collections
print(collections.Counter(str((f['properties'].get('level'),f['properties'].get('reached'))) for f in fs))
