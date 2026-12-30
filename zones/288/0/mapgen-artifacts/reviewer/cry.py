# very bright small blobs of the texture near each trunk/tree foot
import re,numpy as np
from PIL import Image
from scipy import ndimage as nd
im=np.array(Image.open('views/texture.L0-64-64-1984-1984-x1.png').convert('L'))
l,n=nd.label(im>215)
o=nd.find_objects(l); bl=[]
for i,s in enumerate(o,1):
    a=(l[s]==i).sum()
    if 3<=a<=90: bl.append(((s[1].start+s[1].stop)/2+64,(s[0].start+s[0].stop)/2+64,a))
t=open('decor.svg').read()
P=[]
for m in re.finditer(r'id="(trunk-\d+)".*? d="M(\d+),(\d+)',t): P.append((m[1],int(m[2])+7,int(m[3])-8))
for m in re.finditer(r'id="(tree-\d+)".*?x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"',t):
    P.append((m[1],float(m[2])+float(m[4])/2,float(m[3])+float(m[5])-6))
for n_,x,y in P:
    near=sorted((round(np.hypot(b[0]-x,b[1]-y)),round(b[0]),round(b[1]),int(b[2])) for b in bl if np.hypot(b[0]-x,b[1]-y)<32)
    print(n_,round(x),round(y),near[:5])
