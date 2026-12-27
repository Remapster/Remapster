import json
from shapely.geometry import shape,Point
g=json.load(open('walkable.geojson'))
S=[shape(f['geometry']) for f in g['features']]
for d in [f for f in json.load(open('features.geojson'))['features'] if f['properties'].get('kind')=='door']:
  c=shape(d['geometry']).centroid
  h=[i for i,s in enumerate(S) if s.contains(c)]
  print(d['properties'].get('id') or d.get('id'),(round(c.x),round(c.y)),h,end='; ')
