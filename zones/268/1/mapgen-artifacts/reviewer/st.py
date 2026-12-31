import json
g=json.load(open('stops.geojson'))
for f in g['features']:
    c=f['geometry']['coordinates']; 
    while isinstance(c[0][0],list): c=c[0]
    print({k:v for k,v in f['properties'].items()}, [round(x) for x in c[0][:2]],[round(x) for x in c[-1][:2]])
import numpy as np
from PIL import Image
from scipy import ndimage as nd
im=Image.open('heightmap.L0.webp'); print(im.size,im.mode); print(open('heightmap.L0.json').read()[:600])
