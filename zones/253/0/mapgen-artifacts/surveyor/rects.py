import numpy as np,json
from scipy import ndimage as nd
H=np.load('scratch/H.npy');M=np.load('scratch/M.npy')
S=4 # m.u. grid
land=~np.isnan(H)
near=nd.binary_dilation(M,iterations=4)   # 1 m.u. margin
n=512//S;k=S*4
bl=lambda a:a.reshape(n,k,n,k).swapaxes(1,2).reshape(n,n,-1)
bad=bl(near).any(-1); area=bl(land).sum(-1)/16.
v,u=np.mgrid[0:n,0:n]*S
# leave the ridge with its falls and tunnel storeys alone
bad|=(u>=168)&(u<232)&(v>=244)&(v<312)
left=np.where(bad,0,area)
res=[]
while len(res)<40:
    best=(0,)
    I=np.pad(left.cumsum(0).cumsum(1),((1,0),(1,0)));B=np.pad(bad.astype(int).cumsum(0).cumsum(1),((1,0),(1,0)))
    E=np.pad((area==0).astype(int).cumsum(0).cumsum(1),((1,0),(1,0)))
    for y0 in range(30,102):
        for y1 in range(y0+1,102):
            for x0 in range(22,107):
                x=np.arange(x0+1,108)
                b=B[y1,x]-B[y0,x]-B[y1,x0]+B[y0,x0]
                a=I[y1,x]-I[y0,x]-I[y1,x0]+I[y0,x0]
                a=np.where(b==0,a,0);i=a.argmax()
                if a[i]>best[0]:best=(a[i],x0,y0,int(x[i]),y1)
    if best[0]<60:break
    _,x0,y0,x1,y1=best
    h=H[y0*k:y1*k,x0*k:x1*k];h=h[~np.isnan(h)]
    res.append(dict(box=[x0*S,y0*S,x1*S,y1*S],area=float(best[0]),h=[round(float(np.percentile(h,q)),1) for q in (0,1,5,50,100)]))
    left[y0:y1,x0:x1]=0
    print(res[-1])
json.dump(res,open('scratch/rects.json','w'))
print(sum(r['area'] for r in res), left.sum())
