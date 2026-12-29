import numpy as np,json
from PIL import Image as I
from scipy import ndimage as nd
a=np.array(I.open('views/surface-cover-0-0-512.png').convert('RGB')).astype(int);print(a.shape)
a=a[34:34+2048,34:34+2048]
red=(a[...,0]>200)&(a[...,1]<60)&(a[...,2]<60);print(red.sum()/16)
H=np.load('scratch/H.npy');M=np.load('scratch/M.npy')
near=nd.binary_dilation(M,iterations=3)
G=2;n=512//G;k=G*4
bl=lambda x:x.reshape(n,k,n,k).swapaxes(1,2).reshape(n,n,-1)
bad=bl(near).any(-1);v,u=np.mgrid[0:n,0:n]*G
bad|=(u>=172)&(u<200)&(v>=256)&(v<309)|(u>=172)&(u<228)&(v>=257)&(v<309)
left=np.where(bad,0,bl(red).sum(-1)/16.);print('reachable by boxes',left.sum())
cs=lambda x:np.pad(x.cumsum(0).cumsum(1),((1,0),(1,0)))
B=cs(bad.astype(int));res=[]
while len(res)<26:
    L=cs(left);best=(0,)
    for y0 in range(65,200):
        for y1 in range(y0+1,200):
            r=L[y1]-L[y0];b=B[y1]-B[y0]
            if r[-1]<=best[0]: continue
            # two pointers: longest run with no bad cell
            x0=48
            bb=np.nonzero(np.diff(b)[48:206])[0]+48
            e=np.concatenate([[47],bb,[206]])
            g=r[e[1:]]-r[e[:-1]+1];i=g.argmax()
            if g[i]>best[0]+1e-6:best=(g[i],int(e[i]+1),y0,int(e[i+1]),y1)
    if best[0]<14:break
    g,x0,y0,x1,y1=best
    # shrink to the land / red inside
    ys,xs=np.nonzero(left[y0:y1,x0:x1]>0);x0,x1,y0,y1=x0+xs.min(),x0+xs.max()+1,y0+ys.min(),y0+ys.max()+1
    h=H[y0*k:y1*k,x0*k:x1*k];h=h[~np.isnan(h)]
    res.append(dict(box=[int(z)*G for z in(x0,y0,x1,y1)],red=round(float(g),1),h=[round(float(np.percentile(h,q)),1) for q in(0,1,5,50,100)]))
    left[y0:y1,x0:x1]=0;print(res[-1])
json.dump(res,open('scratch/rects.json','w'));print(left.sum())
