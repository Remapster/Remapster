import json
from collections import Counter
d=json.load(open('stops.geojson'))
fs=d['features']; print(len(fs), {k:v for k,v in d.items() if k!='features'})
print(Counter((f['properties'].get('kind'),f['properties'].get('type')) for f in fs))
for f in fs:
    if 'drop' in json.dumps(f['properties']): print(f['properties'], f['geometry']['coordinates'][:1])
