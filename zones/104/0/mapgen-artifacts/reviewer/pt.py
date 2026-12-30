import json
from shapely.geometry import shape,box
from shapely.ops import unary_union
r=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('reachable.geojson'))['features']])
c=r.intersection(box(1376,838,1420,892)); print([ (round(g.area),[round(v) for v in g.bounds]) for g in getattr(c,'geoms',[c])])
for y in range(840,892,3): print(y,''.join('#' if r.contains(shape({'type':'Point','coordinates':[x,y]})) else '.' for x in range(1370,1424)))
