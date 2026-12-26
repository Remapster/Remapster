import json,numpy as np
from PIL import Image
g=json.load(open('walkable.geojson'))
for f in g['features']:
    p=f['properties']; print({k:(v if len(str(v))<60 else '..') for k,v in p.items()}, f['geometry']['type'], len(f['geometry']['coordinates']))
im=Image.open('heightmap.field.webp'); print(im.size,im.mode); print(np.array(im)[700:704,1000:1004])
im=Image.open('walkable.floor-L0.png'); print(im.size,im.mode,np.unique(np.array(im).reshape(-1,np.array(im).ndim>2 and np.array(im).shape[2] or 1),axis=0)[:10])
