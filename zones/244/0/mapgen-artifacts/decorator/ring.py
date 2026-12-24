import math,numpy as np
from PIL import Image
g=np.asarray(Image.open('gamemap.webp').convert('L')).astype(float)
def val(x,y):
    x=(x+1)/4-.5;y=(y+4)/4-.5
    i,j=int(x),int(y);a,b=x-i,y-j
    return g[j,i]*(1-a)*(1-b)+g[j,i+1]*a*(1-b)+g[j+1,i]*(1-a)*b+g[j+1,i+1]*a*b
def fit(name,cx,cy,r,ranges):
    for it in range(8):
        P=[]
        for a0,a1 in ranges:
            for a in np.arange(a0,a1,1.5):
                c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
                w=30 if it<2 else 14 if it<4 else 8
                ds=np.arange(-w,w+.1,1)
                v=np.array([val(cx+(r+d)*c,cy+(r+d)*s) for d in ds])
                k=v.argmin()
                if np.median(v)-v[k]>10:P.append((cx+(r+ds[k])*c,cy+(r+ds[k])*s))
        P=np.array(P);A=np.c_[2*P,np.ones(len(P))]
        for _ in range(3):
            q=np.linalg.lstsq(A,(P**2).sum(1),rcond=None)[0];rr=math.sqrt(q[2]+q[0]**2+q[1]**2)
            e=abs(np.hypot(P[:,0]-q[0],P[:,1]-q[1])-rr);k=e<max(3,2*np.median(e));P=P[k];A=A[k]
        cx,cy,r=q[0],q[1],rr
    print(name,round(cx,1),round(cy,1),round(r,1),'n',len(P),'maxerr',round(e[k].max(),1),'ang',ranges)
fit('Aout',1200,1410,206,[(150,220),(255,335)])
fit('Ain',1200,1410,167,[(150,175),(195,225),(255,330)])
fit('B',1440,1560,335,[(255,310)])
fit('C',1380,1710,367,[(165,235),(255,315)])
fit('D',1381,1707,208,[(160,225),(240,315)])
print('trace B')
y=1235;pts=[]
for x in range(1326,1730,14):
    ys=np.arange(y-7,y+14,1.); v=np.array([val(x,q) for q in ys]);k=v.argmin();y=ys[k];pts.append((x,int(y),int(np.median(v)-v[k])))
print(pts)
P=np.array([p[:2] for p in pts if p[2]>8],float);A=np.c_[2*P,np.ones(len(P))]
for _ in range(4):
    q=np.linalg.lstsq(A,(P**2).sum(1),rcond=None)[0];r=math.sqrt(q[2]+q[0]**2+q[1]**2);e=abs(np.hypot(*(P-q[:2]).T)-r);k=e<=max(3,2*np.median(e));P=P[k];A=A[k]
print('B',q[:2],r,e.max(),len(P))
