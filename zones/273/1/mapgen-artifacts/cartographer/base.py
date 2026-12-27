import json, numpy as np, pickle
from PIL import Image
from scipy import ndimage as nd
from shapely.geometry import shape, box, Polygon, MultiPolygon, Point
from shapely.ops import unary_union
from shapely import make_valid
im=Image.open('heightmap.tunnels.webp'); a=np.array(im); print(im.size, im.mode, a.reshape(-1,a.shape[-1]).max(0) if a.ndim>2 else a.max())
s=json.load(open('heightmap.tunnels.json')); print({k:(v if len(str(v))<300 else '...') for k,v in s.items()})
w=json.load(open('walkable.geojson'))
W=[(f['properties'],make_valid(shape(f['geometry']))) for f in w['features'] if f['properties'].get('kind')=='walkable']
W=[g for p,g in W if g.area>200*2.56]
W0=unary_union(W); print([ (round(g.area),g.bounds) for g in W])
pickle.dump(W0,open('scratch/W0.pkl','wb'))
