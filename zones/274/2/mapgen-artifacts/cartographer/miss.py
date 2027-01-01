import json
exec(open('scratch/check.py').read().split("for i,d in re.findall(r'<path id=\"(wall")[0])
from shapely.geometry import shape
for f in('walkable.geojson','reachable.geojson'):
    W=unary_union([shape(x['geometry']).buffer(0) for x in json.load(open(f))['features'] if x.get('geometry') and 'Polygon' in x['geometry']['type']])
    print(f,W.bounds)
    d=W.difference(U.buffer(1.5)); gs=sorted(getattr(d,'geoms',[d]),key=lambda a:-a.area)
    print([(round(a.area),[round(v) for v in a.bounds]) for a in gs[:25] if a.area>3])
