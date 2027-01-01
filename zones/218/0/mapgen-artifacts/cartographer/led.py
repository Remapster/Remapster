import math
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
IM=Image.open('heightmap.L0.webp').convert('RGBA'); print(IM.size)
def h(x,y):
  q=IM.getpixel((round(x*4),round(y*4))); return -32.995+q[0]/255*65.097 if q[3]>128 else None
L={'E-6':[(676,777),(677,787),(681,791)],'I-7':[(1188,937),(1189,947),(1193,951)],'G-9':[(868,1161),(869,1171),(873,1175)],'C-10':[(420,1321),(421,1331),(425,1335)]}
f=lambda v:'  .  ' if v is None else '%5.1f'%v
for k,l in L.items():
  x0,y0=l[0]; print(k,'heights, x',x0-8,'..',x0+16)
  for y in range(y0-6,y0+22,1): print(y,' '.join(f(h(x,y)) for x in range(x0-8,x0+17)))
  for a,b in zip(l,l[1:]):
    d=math.dist(a,b); n=((b[1]-a[1])/d,-(b[0]-a[0])/d)
    for t in (0,.25,.5,.75,1):
      p=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
      print('  at %.0f,%.0f'%p,'east/north side -> west/south:',[f(h(p[0]+n[0]*s,p[1]+n[1]*s)) for s in (4,3,2,1,0,-1,-2,-3,-4)])
