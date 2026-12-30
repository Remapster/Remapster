import json
d=json.load(open('stops.geojson'))
fs=d['features'];print(len(fs),{k:v for k,v in d.items() if k not in('features',)})
import collections
print(collections.Counter(f['properties'].get('kind') for f in fs))
for f in fs:
    p=f['properties']
    if p.get('kind')=='drop':
        g=f['geometry']['coordinates'];print(p,g[0],g[-1])
