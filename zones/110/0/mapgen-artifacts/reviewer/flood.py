import re,numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import label
s=open('drawing.svg').read(); K=4
def pts(d): 
    n=[float(x) for x in re.findall(r'-?\d+\.?\d*',d)]; return [(n[i]*K,n[i+1]*K) for i in range(0,len(n),2)]
im=Image.new('L',(2048*K,2048*K),0); dr=ImageDraw.Draw(im)
P=re.findall(r'<path id="([^"]+)" data-layer="([^"]+)"[^>]* d="([^"]+)"',s)
for i,l,d in P:
    if i.startswith('floor'):
        for k,sub in enumerate(re.findall(r'M[^M]*',d)): dr.polygon(pts(sub),fill=1 if k==0 else 0)
for i,l,d in P:
    if l=='walls':
        dr.line(pts(d),fill=0,width=3)
a=np.asarray(im); L,n=label(a); 
c=np.bincount(L.ravel())
for k in range(1,n+1):
    if c[k]>400:
        y,x=np.where(L==k); print(k,'px2',c[k]/16,'box',x.min()/K,y.min()/K,x.max()/K,y.max()/K)
for q in [(900,1000),(580,1400),(600,1220),(1200,1300),(1330,1300),(1150,1140)]: print(q,L[q[1]*K,q[0]*K])
