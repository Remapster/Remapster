import json,re
from PIL import Image
import numpy as np
for m,t in((15,'cave'),(16,'caves')):
    j=json.load(open(f'maps/{m}/heightmap.{t}.json')); im=Image.open(f'maps/{m}/heightmap.{t}.webp'); print(m,im.size,im.mode,{k:v for k,v in j.items() if k!='tiles'} if len(str(j))<3000 else list(j))
s=open('maps/15/drawing.svg').read()
for p in re.findall(r'<path[^>]*data-pit[^>]*>',s): print(p)
g=json.load(open('maps/16/walkable.geojson'))
print([ (f['properties'],f['geometry']['type']) for f in g['features']][:12])
