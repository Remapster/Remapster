import json,sys
d=json.load(open('walkable.geojson'))
f=d['features'];print(len(f),f[0]['properties'],f[0]['geometry']['type'])
print({k:v for k,v in d.items() if k!='features'})
from collections import Counter
print(Counter((x['properties'].get('level'),x['geometry']['type']) for x in f))
