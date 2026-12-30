# Tor: two ledges whose floors lie within a step (1 yalm) of each other across a narrow strip are joined there
import numpy as np
from scipy import ndimage as nd
from scipy.spatial import cKDTree
def join(f,m,k,step=1.0,reach=1.3,least=3):
    m=m.copy();l,n=nd.label(m);z=np.bincount(l.ravel());got=[]
    edge=m&~nd.binary_erosion(m);p=np.argwhere(edge&(z[l]>=least*k*k));L=l[p[:,0],p[:,1]];h=f[p[:,0],p[:,1]]
    pr=cKDTree(p).query_pairs(reach*k,output_type='ndarray')
    a,b=pr[:,0],pr[:,1];ok=(L[a]!=L[b])&(np.abs(h[a]-h[b])<=step);a,b=a[ok],b[ok]
    for i,j in zip(a,b):
        for t in np.linspace(0,1,9):
            y,x=np.round(p[i]+(p[j]-p[i])*t).astype(int);m[y,x]=np.isfinite(f[y,x]) or m[y,x]
        got.append((min(L[i],L[j]),max(L[i],L[j]),p[i]))
    return m,got
if __name__=='__main__':
    import sys;sys.path[:0]=['.','scratch']
    from tor_mask import tor
    f,k,o,w,s,m=tor()
    m2,g=join(f,m,k);seen={}
    for a,b,p in g: seen.setdefault((a,b),[]).append(p)
    for q,v in seen.items():
        y,x=np.mean(v,0);print(q,len(v),(round(o[0]+x/k,1),round(o[1]+y/k,1)),'h',round(f[tuple(v[0])],1))
    l,n=nd.label(m2,np.ones((3,3)))
    for nm,(x,y,h) in dict(h=(1287,1036,2.3),i=(1260,1063,2.1),j=(1364,1092,-2.6),k=(1260,1124,-2.4),l=(1260,1159,-4.7),m=(1332,1176,-11.2),top=(1290,1105,23),ground=(1245,1100,-18)).items():
        i,j=int((y-o[1])*k),int((x-o[0])*k);b=(slice(i-10,i+11),slice(j-10,j+11));ok=(l[b]>0)&(np.abs(f[b]-h)<1.7);z=np.bincount(l[b][ok]).argmax();print(nm,z,int((l==z).sum()[path]),np.nanmin(f[l==z]).round(1),np.nanmax(f[l==z]).round(1))
