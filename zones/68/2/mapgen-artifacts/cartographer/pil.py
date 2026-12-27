import numpy as np
from PIL import Image
from scipy import ndimage as nd
g=np.array(Image.open('heightmap.cave.webp'))[...,0].astype(float)*.2518-49.24
for x,y in [(1202,1087),(1217,1127),(1287,1138),(1270,1152),(1213,1169),(1327,893),(1381,869),(1430,931),(1400,954),(1422,971)]:
    s=g[(y-9)*2:(y+9)*2,(x-9)*2:(x+9)*2]; m=s>np.median(s)+.7
    L,n=nd.label(m,np.ones((3,3))); k=max(range(1,n+1),key=lambda i:np.ptp(np.where(L==i)[0]))
    b,a=np.where(L==k); print((x,y),'x',x-9+a.min()/2,x-9+(a.max()+1)/2,'y',y-9+b.min()/2,y-9+(b.max()+1)/2)
