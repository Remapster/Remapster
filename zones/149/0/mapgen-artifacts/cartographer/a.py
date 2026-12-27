import json,sys
print(sys.version)
for m in ('shapely','numpy','cv2','skimage','scipy','PIL'):
    try: __import__(m);print(m,'ok')
    except Exception as e: print(m,e)
g=json.load(open('walkable.geojson'))
print({k:v for k,v in g.items() if k!='features'})
from shapely.geometry import shape
for f in sorted(g['features'],key=lambda f:-shape(f['geometry']).area)[:60]:
    s=shape(f['geometry']);print({k:(v if len(str(v))<60 else '..') for k,v in f['properties'].items()},s.geom_type,[round(x) for x in s.bounds],round(s.area),len(getattr(s,'interiors',[])))
g=json.load(open('features.geojson'))
from collections import Counter
print(Counter(str(f['properties'].get('kind')) for f in g['features']))
