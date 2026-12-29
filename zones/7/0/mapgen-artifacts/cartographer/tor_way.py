import sys;sys.path[:0]=['.','scratch']
import numpy as np,json,shapely,measure,heapq
from shapely.geometry import shape
from scipy import ndimage as nd
from PIL import Image,ImageDraw
b=(1236,1006,1392,1192)
f,k,o=measure.heights('land',*b);fin=np.isfinite(f)
ys,xs=np.mgrid[0:f.shape[0],0:f.shape[1]];X=o[0]+(xs+.5)/k;Y=o[1]+(ys+.5)/k
w=shapely.contains_xy(shapely.union_all([shape(q['geometry']).buffer(0) for q in json.load(open('walkable.geojson'))['features']]),X,Y)
def sl(sig):
    a=nd.gaussian_filter(np.where(fin,f,0),sig);c=nd.gaussian_filter(fin.astype(float),sig);g=np.where(fin,a/np.maximum(c,1e-6),np.nan)
    gy,gx=np.gradient(g,1.25/k);s=np.degrees(np.arctan(np.hypot(gx,gy)));return np.where(np.isfinite(s),s,90)
s=sl(1.2)
def way(cost,block):
    # bottleneck way from the top to any ground under -12
    D=np.full(s.shape,np.inf);P={};t=(int((1105-o[1])*k),int((1290-o[0])*k));L=[]
    D[t]=0;Q=[(0,0,t)];done=np.zeros(s.shape,bool)
    while Q:
        d,n,p=heapq.heappop(Q)
        if done[p]:continue
        done[p]=1
        if f[p]<-14:
            r=[p]
            while r[-1] in P:r.append(P[r[-1]])
            return d,r[::-1]
        for dy in(-1,0,1):
            for dx in(-1,0,1):
                q=(p[0]+dy,p[1]+dx)
                if (dy or dx) and 0<=q[0]<s.shape[0] and 0<=q[1]<s.shape[1] and not block[q] and not done[q]:
                    e=max(d,cost[q])
                    if e<D[q] or (e==D[q]):
                        D[q]=e;P[q]=p;heapq.heappush(Q,(e,n+1,q))
    return None,[]
im=Image.open('scratch/tor.png') if 0 else None
g=np.nan_to_num((f+42)/85)*255;pic=np.stack([g]*3,-1).astype('uint8');pic[~w]=(200,60,60);pic[~fin]=(20,20,60)
pic=Image.fromarray(pic).resize((f.shape[1]*2,f.shape[0]*2),0);dr=ImageDraw.Draw(pic)
block=~w
for i,c in enumerate(('yellow','cyan','lime','magenta','white','orange')):
    d,r=way(s,block)
    if not r: print('no more');break
    pts=[(p[1]*2,p[0]*2) for p in r];dr.line(pts,fill=c,width=2)
    j=np.argsort([-s[p] for p in r])[:1]
    q=r[j[0]];print(c,'steepest',round(d,1),'at',round(o[0]+q[1]/k,1),round(o[1]+q[0]/k,1),'h',f[q].round(1),'foot',round(o[0]+r[-1][1]/k),round(o[1]+r[-1][0]/k),'len',len(r))
    yy,xx=np.ogrid[:s.shape[0],:s.shape[1]];block=block|((yy-q[0])**2+(xx-q[1])**2<6**2)
pic.save('scratch/tor_way.png');print(pic.size)
for lim in (40,42,44,45,46,48,50):
    l,_=nd.label((s<lim)&w,np.ones((3,3)));t=l[int((1105-o[1])*k),int((1290-o[0])*k)]
    print(lim,'lowest ground joined to the top',np.nanmin(f[l==t]) if t else None)
