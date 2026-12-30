import json,math
d=json.load(open('stops.geojson'))
import collections
print(collections.Counter((f['properties'].get('kind'),f['properties'].get('beyond')) for f in d['features']))
print(d['features'][0]['properties'])
R=[]
for f in d['features']:
    p=f['properties']
    if p.get('kind')!='drop': continue
    c=f['geometry']['coordinates']
    if f['geometry']['type']=='MultiLineString': c=[q for s in c for q in s]
    xs=[q[0] for q in c]; ys=[q[1] for q in c]
    R.append((max(max(xs)-min(xs),max(ys)-min(ys)),[round(v) for v in (min(xs),min(ys),max(xs),max(ys))],{k:v for k,v in p.items() if k not in('kind',)}))
R.sort(key=lambda r:-r[0])
for r in R[:40]: print(r)
