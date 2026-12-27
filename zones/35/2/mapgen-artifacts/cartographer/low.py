import json
d=json.load(open('walkable.geojson'))
print(d['features'][0]['properties'])
import collections
for f in d['features']:
    p=f['properties']; g=f['geometry']
    from shapely.geometry import shape
    s=shape(g)
    if s.area>1500 or 'pit' in str(p): print(p, [round(x) for x in s.bounds], round(s.area), len(s.interiors) if g['type']=='Polygon' else '')
