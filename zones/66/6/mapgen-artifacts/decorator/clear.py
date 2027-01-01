# distance from each conifer's silhouette to the nearest wall/ledge ink of drawing, trees taken out
import re, numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt as edt
im=np.asarray(Image.open('scratch/notrees.png').convert('RGB')).astype(int); S=im.shape[0]/2048
D=edt(~(im.sum(2)<330))/S
s=Image.new('1',(128,224)); d=ImageDraw.Draw(s)
d.polygon([(64,0),(128,176),(0,176)],fill=1); d.rectangle([58,176,70,216],fill=1)
ys,xs=np.nonzero(np.asarray(s)); xs=xs/4*.9; ys=ys/4*.9
for i,x,y in re.findall(r'id="(tree-\d)".*? x="([\d.]+)" y="([\d.]+)"',open('out/decor.svg').read()):
  x=float(x);y=float(y); v=D[((y+ys)*S).astype(int),((x+xs)*S).astype(int)]; k=v.argmin()
  print(i,S,'clear',round(v[k],1),'at',round(x+xs[k]),round(y+ys[k]))
