# outline of the tunnels trim's shown surface
from PIL import Image
import numpy as np, json
from shapely.geometry import shape, Polygon
d=json.load(open('walkable.geojson'))
for f in d['features'][:5]:
    g=shape(f['geometry']).simplify(1.6)
    print(f['properties'])
    print(' ext',[(round(x),round(y)) for x,y in g.exterior.coords])
    for r in g.interiors: print(' int',[(round(x),round(y)) for x,y in r.coords])
