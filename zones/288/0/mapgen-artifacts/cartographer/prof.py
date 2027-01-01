exec(open('scratch/strip.py').read())
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
from shapely.geometry import Point
im=Image.open('heightmap.L0.webp');print(im.size,im.mode)
a=np.array(im.convert('RGBA')).astype(float)
print([ (a[...,i].min(),a[...,i].max()) for i in range(4)])
np.save('/dev/null',a[:1,:1]) if 0 else None
H=a[...,0]/255*(13.69+6.994)-6.994; H[a[...,3]<128]=np.nan
k=a.shape[0]/2048
def h(x,y):
    try:return H[int(y*k),int(x*k)]
    except:return np.nan
# walk inward normal from the drawn wall
ring=F.exterior; L=ring.length
rows=[]
for s in np.arange(0,L,6):
    p=ring.interpolate(s);q=ring.interpolate(s+1)
    n=(-(q.y-p.y),q.x-p.x)
    if not F.contains(Point(p.x+n[0]*2,p.y+n[1]*2)): n=(-n[0],-n[1])
    c=[(p.x+n[0]*t,p.y+n[1]*t) for t in np.arange(-6,24,.5)]
    r=next((t for t,cc in zip(np.arange(-6,24,.5),c) if R.contains(Point(cc))),np.nan)
    rows.append([r]+[h(*cc) for cc in c])
A=np.array(rows)
print('dist to reach pct',np.nanpercentile(A[:,0],[5,25,50,75,95]))
m=(A[:,0]>5)&(A[:,0]<14)
print('n',m.sum(),len(A))
# profile relative to the reach edge
pr=[]
for r in A[m]:
    i=int((r[0]+6)/.5)
    pr.append([r[1+i+j] if 0<=i+j<60 else np.nan for j in range(-24,13)])
pr=np.array(pr)
for j,col in zip(range(-24,13),pr.T): print(j*.5,'px',np.round(np.nanpercentile(col,[10,25,50,75,90]),2))
# max local slope inside strip, per sample (rise over 1 px=1.25y and .5px)
print('--- across the break: last data inside vs outside')
