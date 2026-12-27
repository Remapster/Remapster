import numpy as np
from PIL import Image
from math import cos,sin,radians
g=np.array(Image.open('heightmap.cave.webp'))[...,0].astype(float)*.2518-49.24
def h(x,y): return g[int(y*2),int(x*2)]
for nm,cx,cy,a0,a1,base in (('SE',1252,1116,80,275,-36.9),('NE',1371,930,180,440,-39.9)):
    print(nm,'angle: foot point, height 1.25 / 2.5 yalm uphill of foot, steepest rise over 1 yalm (deg), total')
    for a in range(a0,a1,10):
        r=np.arange(0,34,.4); H=np.array([h(cx+t*cos(radians(a)),cy+t*sin(radians(a))) for t in r])
        # foot: first radius where height reaches base+.4, going out
        k=next((i for i in range(len(r)) if H[i]<=base+.3),None)
        if k is None: print(a,'none');continue
        w=4 # 1.6 px = 1 yalm
        rise=[H[i]-H[i+w] for i in range(0,min(k+1,len(r)-w))]
        m=int(np.argmax(rise)); 
        o=[H[i]-H[i+w] for i in range(max(0,k-8),min(k+1,len(r)-w))]
        t=r[k]; print(a,(round(cx+t*cos(radians(a))),round(cy+t*sin(radians(a)))),'near foot',round(max(o),2),'over 1 yalm; over 2:',round(H[max(0,k-8)]-H[k],1),'| anywhere',round(rise[m],2),'at r',round(r[m],1))
