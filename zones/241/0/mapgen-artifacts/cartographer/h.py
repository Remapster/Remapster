import json,numpy as np
from PIL import Image
from shapely.geometry import shape,Point
im=Image.open('gamemap.webp').convert('RGB');print(im.size)
k=im.size[0]/2048
R=[shape(f['geometry']).buffer(0) for f in json.load(open('reachable.geojson'))['features'] if f['properties'].get('by')=='foot']
print('gamemap colour, and * where reached')
for y in range(1180,1296,6):
    print(y,' '.join('%3d,%3d%s'%(*im.getpixel((int((x+1)*k),int((y+2)*k)))[::2],'*' if any(g.contains(Point(x,y)) for g in R) else ' ') for x in range(1000,1092,5)))
