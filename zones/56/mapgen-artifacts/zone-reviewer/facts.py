import json,glob
from collections import Counter
for m in range(1,11):
    g=json.load(open(f'maps/{m}/walkable.geojson'))
    print(m,len(g['features']),Counter(json.dumps({k:v for k,v in f['properties'].items() if k in('level','kind','room','layer')}) for f in g['features']).most_common(4), list(g['features'][0]['properties'].items())[:10])
