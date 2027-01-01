import json
from PIL import Image
import numpy as np
a=np.array(Image.open('heightmap.L0.webp').convert('RGBA'))
print(a.shape)
R=a[...,0].astype(int)
s=a.shape[0]/2048
def row(n,p,q):
    k=max(abs(q[0]-p[0]),abs(q[1]-p[1]))
    print(n,[int(R[round((p[1]+(q[1]-p[1])*i/k)*s),round((p[0]+(q[0]-p[0])*i/k)*s)]) for i in range(k+1)])
row('climb H-8/I-8',(1040,1066),(1132,1046))
row('climb J-8',(1236,1002),(1290,990))
row('climb K-8',(1376,1000),(1376,940))
for n,x,y in [('patch 1321,988',1321,988),('boulder 1144,1021',1144,1021),('patch 1184,1046',1184,1046),('patch 1197,1054',1197,1054),('patch 1448,854',1451,854),('patch 1494,919',1494,919)]:
    row(n+' E-W',(x-14,y),(x+14,y))
