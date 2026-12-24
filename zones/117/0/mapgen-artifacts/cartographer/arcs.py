import numpy as np
from scipy import ndimage as nd
from shapely.geometry import shape,Point
from shapely.ops import unary_union
import json
h=np.load('scratch/h.npy',mmap_mode='r')
x0,y0,x1,y1=830,560,1100,1160
H=nd.median_filter(h[y0*4:y1*4,x0*4:x1*4],7)
G=nd.gaussian_filter(H,1.2); gy,gx=np.gradient(G); s=np.hypot(gx,gy)*3.2
for t in (1.19,1.5,2,2.5,3,3.5,4):
  l,n=nd.label(s<t); g=lambda x,y:l[int((y-y0)*4),int((x-x0)*4)]
  print(t,[bool(g(*p)==g(1000,720)) for p in ((880,990),(882,985),(930,1038),(880,700),(905,721),(975,800),(882,950))])
# arcs over the whole plain
from shapely.geometry import Polygon
p=shape(json.load(open('walkable.geojson'))['features'][0]['geometry'])
p=Polygon(p.exterior,[r for r in p.interiors if Polygon(r).area>100])
X0,Y0,X1,Y1=600,340,1460,1640
H=nd.median_filter(h[Y0*4:Y1*4,X0*4:X1*4],7)
G=nd.gaussian_filter(H,1.2); gy,gx=np.gradient(G); s=np.hypot(gx,gy)*3.2
l,n=nd.label(s>1.19,np.ones((3,3)))
q=p.buffer(-4)
out=[]
for i,sl in enumerate(nd.find_objects(l),1):
  m=l[sl]==i
  if m.sum()<60: continue
  hh=H[sl]
  L=np.hypot(*m.shape)/4
  ys,xs=np.nonzero(m); cx,cy=X0+(sl[1].start+np.median(xs))/4,Y0+(sl[0].start+np.median(ys))/4
  if L>80 or L<6 or not q.contains(Point(cx,cy)): continue
  # median local rise across
  d=nd.maximum_filter(hh,9)-nd.minimum_filter(hh,9)
  out.append((round(float(np.median(d[m])),1),round(L),round(cx),round(cy)))
out.sort(reverse=True); print(len(out)); print(out)
