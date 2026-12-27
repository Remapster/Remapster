import json,re,numpy as np
from PIL import Image,ImageDraw
im=np.array(Image.open('heightmap.cavern.webp').convert('RGBA')).astype(int)
s=im.shape[0]/2048
print(im.shape,s)
for x,y in [(866,1240),(870,1228),(876,1248),(860,1236),(880,1236)]: print(x,y,im[int(y*s),int(x*s)])
t=open('drawing.svg').read()
d=re.search(r'id="wall-33"[^>]* d="([^"]+)"',t).group(1)
P=[tuple(float(v)*s for v in p.split(',')) for p in re.findall(r'[\d.]+,[\d.]+',d)]
m=Image.new('1',(im.shape[1],im.shape[0]));ImageDraw.Draw(m).polygon(P,fill=1);m=np.array(m)
lava=im[int(1228*s),int(870*s)]
rock=(abs(im[...,:3]-lava[:3]).sum(-1)>0)&m
k=(1/s)**2
print('pit px2',m.sum()*k,'rock inside px2',rock.sum()*k,'yalm2',rock.sum()*k/2.56)
ys,xs=np.where(rock);print(xs.min()/s,xs.max()/s,ys.min()/s,ys.max()/s)
