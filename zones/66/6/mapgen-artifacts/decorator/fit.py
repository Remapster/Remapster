import re, numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt as edt
im=np.asarray(Image.open('preview/map.png').convert('RGB')).astype(int); print(im.shape)
S=im.shape[0]/2048
dark=im.sum(2)<330            # wall and ledge ink; grid is paler
D=edt(~dark)/S
T={'sw':(905,1090),'n':(1004,895),'e-w':(1091,1014),'e-ne':(1169,972),'e-se':(1152,1038)}
# silhouette, px of the stencil from the foot (16,54)
sil=Image.new('1',(32*4,56*4)); d=ImageDraw.Draw(sil)
d.polygon([(16*4,0),(32*4,44*4),(0,44*4)],fill=1); d.rectangle([14.5*4,44*4,17.5*4,54*4],fill=1)
a=np.asarray(sil); ys,xs=np.nonzero(a); xs=xs/4-16; ys=ys/4-54
k=np.random.default_rng(0).choice(len(xs),2500,replace=False); xs,ys=xs[k],ys[k]
for n,(x,y) in T.items():
  for sc in (1,.95,.9):
    for clear in (3,1.5):
      best=None
      for dx in range(-30,31):
        for dy in range(-10,45):
          m=np.hypot(dx,dy)
          if best and m>=best[0]: continue
          c=D[((y+dy+ys*sc)*S).astype(int),((x+dx+xs*sc)*S).astype(int)].min()
          if c>=clear: best=(m,x+dx,y+dy,c)
      print(n,sc,clear,best)
print('north, mouth free')
for clear in (3,2,1.5):
  r=[]
  for X in range(970,1035):
    for Y in range(908,930):
      c=D[((Y+ys*.9)*S).astype(int),((X+xs*.9)*S).astype(int)].min()
      if c>=clear: r.append((round(float(np.hypot(X-1004,Y-895)),1),X,Y,round(float(c),1)))
  print(clear,sorted(r)[:4])
