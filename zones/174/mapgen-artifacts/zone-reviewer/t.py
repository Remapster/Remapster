import json,numpy as np
from PIL import Image
from shapely.geometry import shape,Point
import shapely
for m,pts in ((15,[(908,1172),(906,1196),(896,1232),(885,1244)]),):
    g=json.load(open(f'maps/{m}/walkable.geojson'))['features']
    for p in pts: print(p,[f['properties'] for f in g if shape(f['geometry']).buffer(-0.5).contains(Point(p))], min(shape(f['geometry']).boundary.distance(Point(p)) for f in g))
