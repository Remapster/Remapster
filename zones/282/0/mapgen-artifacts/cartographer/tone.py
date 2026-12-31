import json,numpy as np
from PIL import Image
j=json.load(open('texturemap.field.json'));print({k:v for k,v in j.items() if k in('size','tiles','grid','px_per_yalm')})
a=[[Image.open(f'texturemap.field.{y}_{x}.webp').convert('RGB') for x in(0,1)] for y in(0,1)]
w=a[0][0].size[0];print([[i.size for i in r] for r in a])
W=a[0][0].size[0]+a[0][1].size[0];H=a[0][0].size[1]+a[1][0].size[1]
T=Image.new('RGB',(W,H))
T.paste(a[0][0],(0,0));T.paste(a[0][1],(w,0));T.paste(a[1][0],(0,a[0][0].size[1]));T.paste(a[1][1],(w,a[0][0].size[1]))
T=np.asarray(T.resize((2048,2048),Image.BOX)).astype(int)
h=Image.open('heightmap.field.webp');print(h.mode,h.size)
g=np.asarray(h.convert('RGBA')).astype(int);print(g[1200,1100],g[900,950],g[600,1050],g[1130,1080])
z=-10.57+g[...,0]*0.1502
br=T.sum(2)
boxes={'N field':(940,555,1115,660),'isl big NW':(700,360,990,630),'isl NE':(1200,530,1380,730),'isl E':(1235,820,1430,1015),'small':(1170,815,1240,895),'S field ne':(1030,1035,1300,1200),'SW isl':(430,1090,630,1310),'whole':(250,230,1780,1300)}
for n,(x0,y0,x1,y1) in boxes.items():
  Z=z[y0:y1,x0:x1];B=br[y0:y1,x0:x1];C=T[y0:y1,x0:x1]
  print(n)
  for lo in np.arange(-1.5,1.5,.5):
    m=(Z>=lo)&(Z<lo+.5)
    if m.sum()>10: print('  %.1f n=%d bright=%.0f rgb=%s'%(lo,m.sum(),np.median(B[m]),np.median(C[m],axis=0)),end='')
  print()
