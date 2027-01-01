import json,sys
import numpy as np
from PIL import Image
from shapely.geometry import shape,box,Point,Polygon
R=[f for f in json.load(open('reachable.geojson'))['features']]
S=json.load(open('stops.geojson'))['features']
B=json.load(open('barriers.geojson'))['features']
print(R[0]['properties'],S[0]['properties'],B[0]['properties'])
im=Image.open('heightmap.L0.webp');print(im.size,im.mode)
for n,x,y in(('G8',854,992),('H8',1065,1056),('F11',800,1367),('I11',1119,1367)):
    b=box(x-16,y-16,x+16,y+16)
    print('==',n)
    for nm,L in(('reach',R),('stop',S),('barrier',B)):
        for f in L:
            g=shape(f['geometry'])
            if not g.is_valid:g=g.buffer(0)
            if g.intersects(b): print(nm,f['properties'],g.intersection(b).wkt[:600] if nm!='reach' else (g.intersection(b).area,1024))
