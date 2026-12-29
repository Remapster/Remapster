import re,json,numpy as np
from PIL import Image
from scipy import ndimage as N
C=re.findall(r'\((\d+), (\d+)\)',json.load(open('findings.json'))['findings'][0]['text'])
T=json.load(open('texturemap.caves.json'))['tiles']
B=[]
for cx,cy in C:
    cx,cy=int(cx),int(cy); a=np.zeros((192,192,3),np.uint8)
    X,Y=(cx-12)*8,(cy-12)*8
    for t in T:
        x0,y0=max(X,t['x']),max(Y,t['y']);x1,y1=min(X+192,t['x']+t['w']),min(Y+192,t['y']+t['h'])
        if x0<x1 and y0<y1:
            im=Image.open(t['file']).convert('RGB')
            a[y0-Y:y1-Y,x0-X:x1-X]=np.asarray(im.crop((x0-t['x'],y0-t['y'],x1-t['x'],y1-t['y'])))
    f=N.uniform_filter(a.astype(float),(9,9,1)); m=(f[...,0]>f[...,1]*1.03)&(f.sum(2)>70)&(f.sum(2)<560)
    l,n=N.label(N.binary_opening(m,iterations=6))
    if not n: print(cx,cy,'none'); continue
    k=l[96,96] or 1+np.argmax(np.bincount(l.ravel())[1:])
    ys,xs=np.where(l==k)
    b=[(X+xs.min())/8,(Y+ys.min())/8,(X+xs.max()+1)/8,(Y+ys.max()+1)/8]; B.append(b)
    print((cx,cy),b,'size',round(b[2]-b[0],1),round(b[3]-b[1],1))
