import json,numpy as np
from PIL import Image
def load(m):
    a=np.array(Image.open(f'maps/{m}/heightmap.tunnel.webp')).astype(float);j=json.load(open(f'maps/{m}/heightmap.tunnel.json'))['height']
    return j['min']+(j['max']-j['min'])*a[...,0]/255, a[...,3]>0
def row(m,y,x0,x1,s=3):
    h,ok=load(m);print(m,'y',y,x0,' '.join(f'{h[y,x]:.0f}' if ok[y,x] else '.' for x in range(x0,x1,s)))
def col(m,x,y0,y1,s=3):
    h,ok=load(m);print(m,'x',x,y0,' '.join(f'{h[y,x]:.0f}' if ok[y,x] else '.' for y in range(y0,y1,s)))
for y in (815,822,830,838,846,853): row(1,y,984,1064)
row(2,825,790,890);row(2,1160,870,940);row(2,992,1370,1450);row(2,1425,990,1060);row(16,1010,1190,1250)
for y in (1180,1190,1200,1230,1240,1250): row(15,y,850,935)
for y in (1040,1050,1060): row(2,y,855,935)
for y in (1540,1550,1560): row(2,y,745,815)
