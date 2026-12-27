from PIL import Image
import numpy as np, json
from scipy.ndimage import gaussian_filter, map_coordinates
im=np.asarray(Image.open('views/gamemap-0-0-2048-2048-x1.png').convert('RGB')).astype(float)
g=im.mean(2); r=gaussian_filter(g,2.5)-gaussian_filter(g,10)
cx,cy=1024,1020
R=np.arange(380,570,1.)
th=np.radians(np.arange(0,360,1.))
P=np.array([map_coordinates(r,[cy+R*np.sin(t),cx+R*np.cos(t)],order=1) for t in th])
# dynamic path of darkest line, closed enough
c=P.copy(); n=len(R); back=[]
for i in range(1,len(th)):
    best=np.full(n,1e9); bi=np.zeros(n,int)
    for d in range(-14,15):
        s=np.full(n,1e9); a=max(0,d); b=min(n,n+d)
        s[a:b]=c[i-1][a-d:b-d]+.12*abs(d); m=s<best; best[m]=s[m]; bi[m]=np.arange(n)[m]-d
    c[i]=P[i]+best; back.append(bi)
k=int(c[-1].argmin()); path=[k]
for b in back[::-1]: k=int(b[k]); path.append(k)
path=path[::-1]
for d in range(0,360,3): print(d,int(R[path[d]]),(round(cx+R[path[d]]*np.cos(th[d])),round(cy+R[path[d]]*np.sin(th[d]))),round(P[d][path[d]],1),end=' | ')
