import json,collections
f=json.load(open('features.geojson'))
print(f.keys(), len(f['features']))
for x in f['features']:
    p=x['properties']; g=x['geometry']
    s=json.dumps(p)[:330]
    print(g['type'],json.dumps(g['coordinates'])[:230],s)
w=json.load(open('walkable.geojson'))
print({k:(v if k!='features' else len(v)) for k,v in w.items()})
from shapely.geometry import shape
for x in sorted(w['features'],key=lambda x:-shape(x['geometry']).area)[:14]:
    g=shape(x['geometry']);print(round(g.area),[round(v) for v in g.bounds],json.dumps(x['properties'])[:250])
