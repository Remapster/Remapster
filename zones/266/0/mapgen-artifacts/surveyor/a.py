import json,sys
d=json.load(open('walkable.geojson'))
print(d.keys(),len(d['features']))
import collections
c=collections.Counter()
for f in d['features'][:4]: print(f['properties'],f['geometry']['type'])
for f in d['features']: c[tuple(sorted(f['properties']))]+=1
print(c)
