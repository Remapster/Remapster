import json,numpy as np
from PIL import Image
from scipy import ndimage as n
Image.MAX_IMAGE_PIXELS=None
g=json.load(open('walkable.geojson'))
from shapely.geometry import shape
for f in g['features']:
    s=shape(f['geometry'])
    for p in (s.geoms if hasattr(s,'geoms') else [s]):
        for h in p.interiors:
            from shapely.geometry import Polygon
            q=Polygon(h); a=q.area/2.56
            if a>4 and a<400: print(round(a,1),[round(v) for v in q.bounds],f['properties'].get('level'))
