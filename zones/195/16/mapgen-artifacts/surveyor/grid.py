import json,subprocess,re
g=json.load(open('walkable.geojson'));print(g.keys());print([ (f['properties'],f['geometry']['type']) for f in g['features'][:3]])
import collections;print(collections.Counter(str(f['properties'].get('level'))+str(f['properties'].get('kind')) for f in g['features']))
