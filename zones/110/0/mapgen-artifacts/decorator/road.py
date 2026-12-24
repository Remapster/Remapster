import numpy as np, heapq, json
from PIL import Image
from scipy.ndimage import gaussian_filter
from shapely.geometry import LineString
Image.MAX_IMAGE_PIXELS=None
Z=4;X0,Y0=760,690
im=np.asarray(Image.open('views/texture.field-760-690-1300-1670-x4.png').convert('RGB')).astype(float)
g=np.stack([gaussian_filter(im[...,i],4) for i in range(3)],-1)
r=g[...,0]-g[...,1]   # brown: red over green
b=g[...,2]
s=2
r=r[::s,::s]; z=Z/s
print('at road',[r[int((y-Y0)*z),int((x-X0)*z)] for x,y in [(943,1329),(1007,1250)]],'median',np.median(r))
cost=1+60/(1+np.exp((r-0)/2.0))
def path(a,b):
    h,w=cost.shape
    A=(int((a[1]-Y0)*z),int((a[0]-X0)*z));B=(int((b[1]-Y0)*z),int((b[0]-X0)*z))
    D=np.full((h,w),1e18);D[A]=0;P={};q=[(0,A)]
    while q:
        d,u=heapq.heappop(q)
        if u==B:break
        if d>D[u]:continue
        for dy in(-1,0,1):
            for dx in(-1,0,1):
                v=(u[0]+dy,u[1]+dx)
                if v==u or not(0<=v[0]<h and 0<=v[1]<w):continue
                n=d+cost[v]*(dx*dx+dy*dy)**.5
                if n<D[v]:D[v]=n;P[v]=u;heapq.heappush(q,(n,v))
    o=[B]
    while o[-1]!=A:o.append(P[o[-1]])
    p=np.array(o[::-1],float)
    k=9
    ps=np.array([p[max(0,i-k):i+k+1].mean(0) for i in range(len(p))])
    l=LineString([(x/z+X0,y/z+Y0) for y,x in ps]).simplify(0.8)
    return [(round(x),round(y)) for x,y in l.coords]
R={'main':path((1264,722),(1137,1645)),'branch':path((848,1329),(943,1329))}
json.dump(R,open('scratch/road.json','w'))
for k,v in R.items():print(k,len(v),v)
