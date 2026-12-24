import numpy as np
from PIL import Image
from scipy import ndimage as nd
Image.MAX_IMAGE_PIXELS=None
a=np.array(Image.open('heightmap.canyon.webp'))
h=a[...,0].astype(np.float32)*0.5043-64.02
ok=a[...,3]>0
np.save('scratch/h.npy',h); np.save('scratch/ok.npy',ok)
x0,y0,x1,y1=830,560,1100,1160
H=nd.median_filter(h[y0*4:y1*4,x0*4:x1*4],7)
G=nd.gaussian_filter(H,1.2); gy,gx=np.gradient(G); s=np.hypot(gx,gy)*3.2
for t in (0.9,1.19,1.5,2,2.5,3,4):
  l,n=nd.label(s<t)
  g=lambda x,y:l[int((y-y0)*4),int((x-x0)*4)]
  print(t,{k:g(*p)==g(1000,720) for k,p in dict(A=(858,655),B=(878,705),B2=(895,720),C=(978,800),D=(970,875),E=(880,960),F=(884,995),F2=(910,1025)).items()})
# local relief (max-min in 2.5px) for plain arcs
r=nd.maximum_filter(H,11)-nd.minimum_filter(H,11)
import re
for m in re.finditer(r'<path id="(wall-\w+)"[^>]*data-h="([-\d.]+)"[^>]* d="([^"]+)"',open('walls.svg').read()):
  p=[(float(x),float(y)) for x,y in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[3])]
  if m[1][5:] in ('tbe5a5','t5c750','t0c3ea','tb8256','t08626','taa9da','t693c5','t6b912','tbd8c4','td0b95','t0affe','tb4136'):
    hs=[]
    for x,y in p:
      w=h[int((y-3)*4):int((y+3)*4),int((x-3)*4):int((x+3)*4)]; hs.append(round(float(np.percentile(w,97)-np.percentile(w,3)),1))
    print(m[1],p[0],hs)
