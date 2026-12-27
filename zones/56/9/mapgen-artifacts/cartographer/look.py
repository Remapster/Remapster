import numpy as np, json
from PIL import Image
from scipy import ndimage as nd
from shapely.geometry import shape
g=json.load(open('walkable.geojson'))
f=g['features'][0]
p=shape(f['geometry'])
print('outer',p.area)
for r in p.interiors:
    from shapely.geometry import Polygon
    q=Polygon(r); c=q.centroid
    print([round(v) for v in q.bounds], 'yalm2',round(q.area/2.56,1))
