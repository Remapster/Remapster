import json
g=json.load(open('walkable.geojson'))
print(g.keys()); 
from collections import Counter
print(Counter(json.dumps({k:v for k,v in f['properties'].items() if not isinstance(v,(list,dict,float))})[:200] for f in g['features']).most_common(20))
print(json.dumps(g['features'][0]['properties'])[:800])
