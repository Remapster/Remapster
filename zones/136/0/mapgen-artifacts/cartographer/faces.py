import sys,json,pickle
sys.path.insert(0,'.')
import numpy as np, measure
from scipy import ndimage as nd
import shapely
from shapely.geometry import box,shape
from shapely.ops import unary_union
X0,Y0,X1,Y1=636,668,1444,1480
r=measure.heights('field',X0,Y0,X1,Y1)
f=r[0] if isinstance(r,tuple) else r
print(f.shape,np.nanmin(f),np.nanmax(f))
f=np.asarray(f,float)[::1,::1]
k=f.shape[1]/(X1-X0);print('k',k)
s=int(round(k/2));g=f[s//2::s,s//2::s];print(g.shape)   # 0.5px cells
nod=~np.isfinite(g)
g2=np.where(nod,-999,g)
g2=nd.median_filter(g2,size=5)
lab=np.where(g2<-900,-99,np.round(g2/20)).astype(int)
lab[(lab!=-99)&(g2<-5)]=-1
lab[lab>5]=6
np.save('scratch/g.npy',g)
# drop small comps -> nearest big label
def comps(lab):
    out=np.zeros(lab.shape,int);n=0
    for v in np.unique(lab):
        l,m=nd.label(lab==v);out[l>0]=l[l>0]+n;n+=m
    return out,n
for it in range(2):
    c,n=comps(lab);a=np.bincount(c.ravel(),minlength=n+1)
    vals=nd.maximum(lab,c,range(n+1))
    bad=np.zeros(n+1,bool)
    for i in range(1,n+1):
        mn=350 if vals[i]==-1 else 2200
        bad[i]=a[i]<mn
    m=bad[c]
    idx=nd.distance_transform_edt(m,return_distances=False,return_indices=True)
    lab=lab[tuple(idx)]
# smooth each label by majority
vs=np.unique(lab);sc=np.stack([nd.gaussian_filter((lab==v).astype(float),1.6) for v in vs]);lab=vs[sc.argmax(0)]
c,n=comps(lab)
polys=[];P=[]
for i in range(1,n+1):
    m=c==i
    bs=[]
    for y in np.where(m.any(1))[0]:
        d=np.diff(np.r_[0,m[y].astype(int),0]);
        for a0,b0 in zip(np.where(d==1)[0],np.where(d==-1)[0]): bs.append(box(X0+a0/2,Y0+y/2,X0+b0/2,Y0+y/2+.5))
    p=unary_union(bs);polys.append(p);P.append(int(np.unique(lab[m])[0]))
pickle.dump((polys,P),open('scratch/raw.pkl','wb'))
wk=json.load(open('walkable.geojson'))
W=unary_union([shape(x['geometry']).buffer(0) for x in wk['features']])
for i,(p,v) in enumerate(zip(polys,P)): print(i,v,round(p.area),[round(z) for z in p.bounds],'walk',round(p.intersection(W).area/p.area,2))
pickle.dump([p.intersection(W).area/p.area for p in polys],open('scratch/walk.pkl','wb'))
