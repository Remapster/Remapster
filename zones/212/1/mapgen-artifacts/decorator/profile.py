from PIL import Image
import numpy as np
a=np.array(Image.open('heightmap.tunnel.webp').convert('RGBA'))[...,0]*.3094-7.95
for n,p,q in [('west climb, middle',(1040,1064),(1088,1056)),('west climb, south band',(1056,1066),(1084,1062)),('east climb',(1088,1056),(1132,1046)),('J climb middle',(1236,1000),(1284,993)),('J climb south band',(1248,1002),(1276,998))]:
    k=int(max(abs(q[0]-p[0]),1))
    print(n,[round(float(a[round((p[1]+(q[1]-p[1])*i/k)*2),round((p[0]+(q[0]-p[0])*i/k)*2)]),1) for i in range(k+1)])
