import json,numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
j=json.load(open('heightmap.field.json'))
print({k:(v if len(str(v))<300 else str(v)[:300]) for k,v in j.items()} if isinstance(j,dict) else str(j)[:500])
im=Image.open('heightmap.field.webp');print(im.size,im.mode)
g=json.load(open('walkable.geojson'));print({k:str(v)[:200] for k,v in g.items() if k!='features'},len(g['features']))
for f in g['features'][:4]:print(f['properties'],str(f['geometry'])[:200])
from collections import Counter
print(Counter((f['geometry']['type'],f['properties'].get('reachable'),f['properties'].get('level')) for f in g['features']))
