import re,math
import numpy as np
from PIL import Image
a=np.array(Image.open('heightmap.L0.webp'))[:,:,3]==0
for m in re.finditer(r'<path ([^>]*)>',open('drawing.svg').read()):
  s=m.group(1); i=re.search(r'\bid="([^"]+)"',s).group(1)
  if not i.startswith('ledge'): continue
  p=[tuple(map(float,x)) for x in re.findall(r'(-?[\d.]+),(-?[\d.]+)',re.search(r'(?:^|\s)d="([^"]+)"',s).group(1))]
  ds=[]
  for (x0,y0),(x1,y1) in zip(p,p[1:]):
    for t in np.linspace(0,1,8):
      x,y=(x0+(x1-x0)*t)*4,(y0+(y1-y0)*t)*4
      w=a[int(y)-16:int(y)+17,int(x)-16:int(x)+17]; yy,xx=np.nonzero(w)
      ds.append(min(np.hypot(xx-16,yy-16))/4 if len(xx) else 9)
  print(i,p[0],p[len(p)//2],p[-1],'px',round(sum(math.dist(u,v) for u,v in zip(p,p[1:]))),'off max',round(max(ds),1),'mean',round(sum(ds)/len(ds),1))
