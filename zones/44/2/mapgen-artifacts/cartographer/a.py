import json
from shapely.geometry import shape
g=json.load(open('walkable.geojson'))
for f in g['features']:
    s=shape(f['geometry']); p=f['properties']
    print({k:v for k,v in p.items()}, s.geom_type, [round(x) for x in s.bounds], round(s.area), len(getattr(s,'interiors',[])) )
for i in ('numpy','PIL','cv2','shapely','scipy','skimage'):
    try: __import__(i); print(i,'ok')
    except Exception as e: print(i,e)
