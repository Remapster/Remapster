import math
from PIL import Image
import numpy as np
from scipy import ndimage as nd
a=np.array(Image.open('heightmap.upper.webp'))
print(a[1330,560],a[1370,630],a[600,600])
h=-17.77+a[...,0].astype(float)*(48.53+17.77)/255
h[a[...,3]==0]=np.nan
for n,cx,cy in(('E11',630,1398),('M9',1654,1162)):
    print(n,'angle: r(top edge) h ; steepest fall over 2 yalm(6px)')
    for g in range(0,360,12):
        c,s=math.cos(math.radians(g)),math.sin(math.radians(g))
        v=[h[round(cy+s*r),round(cx+c*r)] for r in range(20,66)]
        d=[(v[i+5]-v[i],i) for i in range(40) if v[i+5]==v[i+5] and v[i]==v[i]]
        m=max(q[0] for q in d);b=[q for q in d if q[0]>m-.3][0][1]
        R=20+b+4
        print(g,'fall',round(m,1),'at r',20+b,'-',25+b,(round(cx+c*R),round(cy+s*R)),' '.join('%.0f'%x if x==x else '-' for x in v[::3]))
def rock(nm,H,x0,y0,x1,y1):
    w=H[y0:y1,x0:x1]
    yy,xx=np.mgrid[y0:y1,x0:x1]
    edge=np.zeros(w.shape,bool);edge[:2]=edge[-2:]=1;edge[:,:2]=edge[:,-2:]=1
    A=np.c_[xx[edge],yy[edge],np.ones(edge.sum())];k=np.linalg.lstsq(A,w[edge],rcond=None)[0]
    r=w-(k[0]*xx+k[1]*yy+k[2])
    m=r>0.5;l,q=nd.label(m)
    if not q:return print(nm,'none')
    z=np.bincount(l.ravel());z[0]=0;m=l==z.argmax()
    ys,xs=np.nonzero(m);cx,cy=xs.mean(),ys.mean()
    o=[]
    for g in range(0,360,36):
        c,s=math.cos(math.radians(g)),math.sin(math.radians(g));R=0
        for t in range(0,30):
            i,j=round(cy+s*t),round(cx+c*t)
            if 0<=i<m.shape[0] and 0<=j<m.shape[1] and m[i,j]:R=t
        R+=1;o.append(f'{round(x0+cx+c*R)},{round(y0+cy+s*R)}')
    print(nm,'area yalm2',round(m.sum()/10.24,1),'tall',round(r[m].max(),1),'box',x0+xs.min(),y0+ys.min(),x0+xs.max(),y0+ys.max(),' '.join(o))
b=np.array(Image.open('heightmap.tunnels.webp'));hm=__import__('json').load(open('heightmap.tunnels.json'))['height']
t=hm['min']+b[...,0].astype(float)*(hm['max']-hm['min'])/255
for q in[('e1',h,1560,1200,1598,1228),('e2',h,1612,1218,1640,1250),('e3',h,1584,1242,1610,1264),('w1',h,560,1300,586,1336),('w2',h,598,1324,618,1346),('w3',h,544,1356,568,1382),
 ('n1',h,932,930,956,958),('n2',h,980,942,1006,980),('n3',h,920,992,952,1014),('f1',t,776,1794,808,1814),('f2',t,794,1772,814,1790),('f3',t,822,1758,836,1774)]:rock(*q)
