import json
d=json.load(open('walkable.geojson'))
print(len(d['features']),d['features'][0]['properties'])
from collections import Counter
c=Counter()
for f in d['features']:
  p=f['properties']; c[str({k:p[k] for k in p if k in('level','h','reached','kind')})]+=1
for k,v in c.most_common(80): print(v,k)
b=json.load(open('barriers.geojson'))
for f in b['features']: print(f['properties'])
