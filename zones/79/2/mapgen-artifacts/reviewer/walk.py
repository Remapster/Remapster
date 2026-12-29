import json
from shapely.geometry import shape, box
g=json.load(open('walkable.geojson'))
b=box(800,1316,900,1360)
for f in g['features']:
    s=shape(f['geometry'])
    try: i=s.intersection(b)
    except Exception: i=s.buffer(0).intersection(b)
    print({k:str(v)[:70] for k,v in f['properties'].items()}, 'area px2',round(s.area), 'south of 1316:',round(i.area), [round(x) for x in s.bounds])
