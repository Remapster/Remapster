import re,numpy as np,collections,sys
from PIL import Image as I
from scipy import ndimage as nd
H=np.full((512*4,512*4),np.nan)
for l in open('scratch/t/log.txt'):
    m=re.match(r'(\d+) (\d+) .*height ([-\d.]+) \(dark\) to ([-\d.]+)',l)
    u,v,lo,hi=int(m[1]),int(m[2]),float(m[3]),float(m[4])
    if hi-lo<=1.01: continue
    a=np.array(I.open(f'views/surface-depth-{u}-{v}-64.png').convert('RGB')).astype(float)[34:34+512,34:34+512]
    flat=(abs(a[...,0]-a[...,1])<1)&(abs(a[...,1]-a[...,2])<1)   # checker = nothing there
    r=nd.median_filter(a[...,0],5); f=nd.median_filter(flat.astype(np.uint8),5)>0
    h=lo+(r-20)/234*(hi-lo); h[f]=np.nan
    H[v*4:v*4+256,u*4:u*4+256]=h[1::2,1::2]
np.save('scratch/H.npy',H)
seeds={'W':(150,262),'SW':(215,332),'SE':(330,335),'NE':(345,232),'N':(292,165),'NW2':(205,172),'H8':(246,252)}
for name,(u,v) in seeds.items(): print(name,round(H[v*4,u*4],1))
out={}
for lim in (1.7,2.2,3.0):
    R=np.zeros(H.shape,np.uint8);q=collections.deque()
    for i,(n,(u,v)) in enumerate(seeds.items()):
        R[v*4,u*4]=i+1;q.append((v*4,u*4))
    while q:
        y,x=q.popleft();h=H[y,x]
        for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):
            Y,X=y+dy,x+dx
            if R[Y,X]==0 and H[Y,X]-h<=lim: R[Y,X]=R[y,x];q.append((Y,X))
    np.save(f'scratch/R{lim}.npy',R);print(lim,'land',(~np.isnan(H)).sum()/16,'reached',(R>0).sum()/16)
    im=np.zeros(H.shape+(3,),np.uint8)+255
    g=np.clip((H+20)/280*200+30,0,255);ok=~np.isnan(H)
    im[ok]=np.stack([g,g,g],-1)[ok].astype(np.uint8)
    im[R>0]=(im[R>0]*.4+np.array([30,200,60])*.6).astype(np.uint8)
    I.fromarray(im[480:1660,360:1680]).save(f'views/flood{lim}.png')
