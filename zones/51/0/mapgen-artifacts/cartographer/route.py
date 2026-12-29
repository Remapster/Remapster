import sys; sys.path.insert(0,'scratch')
import numpy as np, heapq
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from ways import W,POCK
X0,Y0=320,480
z=np.load('scratch/base.npz'); s=np.load('scratch/s.npy'); ok=z['ok']
bar4=(s>0.85)|~ok
D=nd.distance_transform_edt(~bar4)
# work at 2 px of image per map px
D2=D[::2,::2]; hh,ww=D2.shape
cost=1/(np.minimum(D2,16)+.3)**1.5+ (D2<=1)*60

def seg(a,b,m=110):
    y0,x0=max(0,min(a[0],b[0])-m),max(0,min(a[1],b[1])-m); cs=cost[y0:max(a[0],b[0])+m,x0:max(a[1],b[1])+m]
    hh,w=cs.shape; idx=np.arange(hh*w).reshape(hh,w); r=[];c=[];v=[]
    for dy,dx in ((0,1),(1,0),(1,1),(1,-1)):
        p=idx[:hh-dy, max(0,-dx):w-max(0,dx)]; q=idx[dy:, max(0,dx):w+min(0,dx)]
        r.append(p.ravel()); c.append(q.ravel()); v.append(((cs.ravel()[p]+cs.ravel()[q])/2*np.hypot(dy,dx)).ravel())
    G=coo_matrix((np.concatenate(v),(np.concatenate(r),np.concatenate(c))),shape=(hh*w,)*2).tocsr()
    _,pr=dijkstra(G,directed=False,indices=idx[a[0]-y0,a[1]-x0],return_predecessors=True); k=idx[b[0]-y0,b[1]-x0]; path=[]
    while k!=-9999: path.append((k//w+y0,k%w+x0)); k=pr[k]
    return path
def snap(p,R=10):
    x,y=(p[0]-X0)*2,(p[1]-Y0)*2; y0,x0=max(0,y-R),max(0,x-R); w=D2[y0:y+R+1,x0:x+R+1]
    yy,xx=np.mgrid[y0:y0+w.shape[0],x0:x0+w.shape[1]]
    q=np.where(w>3,0,50)+np.hypot(yy-y,xx-x)-np.minimum(w,10)*.8
    j=np.unravel_index(q.argmin(),q.shape); return y0+j[0],x0+j[1]
def route(P):
    q=[snap(p) for p in P]; out=[]
    for a,b in zip(q,q[1:]):
        path=seg(a,b)
        cr=[(x//2+X0,y//2+Y0) for y,x in path if D2[y,x]<=1]
        if cr: print('crosses bank',P[q.index(a)],P[q.index(b)],len(cr),cr[0],cr[-1])
        L=len(path)/2; d=np.hypot(a[0]-b[0],a[1]-b[1])/2
        if L>1.7*d+15: print('detour',P[q.index(a)],P[q.index(b)],round(L),round(d))
        out+=[(x/2+X0,y/2+Y0) for y,x in path[::-1]]
    return out
if __name__=='__main__':
    R=[route(w) for w in W]; Pk={k:route(w) for k,w in POCK.items()}
    import pickle; pickle.dump((R,Pk),open('scratch/routes.pkl','wb'))
