# main floor: the walkable ground without the climbable slivers on the rock
import json,numpy as np
from shapely.geometry import shape,Point,box,Polygon
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'))
u=unary_union([shape(f['geometry']).buffer(0) for f in g['features'] if f['properties']['level']==0])
u=u.buffer(1.2).buffer(-1.2)
# height map
import sys; sys.path.insert(0,'.')
j=json.load(open('heightmap.downs.json')); print({k:(v if len(str(v))<200 else '...') for k,v in j.items()})
