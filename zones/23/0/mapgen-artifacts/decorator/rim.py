import re,json
import numpy as np
from PIL import Image, ImageDraw
s=open('drawing.svg').read()
def pts(i):
    d=re.search(r'id="%s"[^>]*? d="([^"]+)"'%i,s).group(1)
    return [tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',d)]
def xs(P,y): return [round(a[0]+(y-a[1])*(b[0]-a[0])/(b[1]-a[1])) for a,b in zip(P,P[1:]) if min(a[1],b[1])<=y<max(a[1],b[1])]
W,E=pts('wall-1'),pts('wall-2')
im=Image.new('1',(2048,2048));d=ImageDraw.Draw(im)
for f in json.load(open('walkable.geojson'))['features']:
    g=f['geometry'];polys=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    for p in polys: d.polygon([tuple(q) for q in p[0]],fill=1)
a=np.array(im)
h=np.array(Image.open('heightmap.arena.webp').convert('RGBA'));print(h.shape)
al=h[...,3]>0
for y in range(800,1251,15):
    r=np.nonzero(a[y,840:1210])[0]+840;t=np.nonzero(al[y,840:1210])[0]+840
    print(y,'drawn',xs(W,y),xs(E,y),'walk',r.min(),r.max(),'ground',t.min(),t.max())
