import json,numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
im=np.array(Image.open('heightmap.sea.webp'));print(im[0,0],im[2800,2800],im[4096,3200],im[2480,3280])
from shapely.geometry import shape
from shapely.ops import unary_union
F=json.load(open('walkable.geojson'))['features']
for f in sorted(F,key=lambda f:-shape(f['geometry']).area)[:26]:
  s=shape(f['geometry']);print(f['properties'],round(s.area),[round(v) for v in s.bounds],len(s.interiors) if s.geom_type=='Polygon' else '')
