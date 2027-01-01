import json
d=json.load(open('stops.geojson'))
print({k:v for k,v in d.items() if k!='features'})
from collections import Counter
print(Counter((f['properties'].get('kind'),str(f['properties'].get('top')),str(f['properties'].get('beyond'))) for f in d['features']))
for f in d['features']:
    print(f['properties'], f['geometry']['coordinates'][:1], f['geometry']['coordinates'][-1:])
