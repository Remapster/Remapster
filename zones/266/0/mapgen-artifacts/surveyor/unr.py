import json
d=json.load(open('walkable.geojson'))
from collections import Counter
print(Counter((f['properties'].get('kind'),f['properties'].get('level'),f['properties'].get('reached')) for f in d['features']))
print([k for f in d['features'] for k in f['properties']][:0], {k for f in d['features'] for k in f['properties']})
