import sys; sys.path.insert(0,'scratch'); sys.path.insert(0,'.')
from geo import *
import numpy as np, shapely, measure
D=paths('drawing.svg'); C=paths('out/decor.svg')
F={k:poly(v[1]) for k,v in D.items() if k.startswith('floor-')}
tor=unary_union([F[k] for k in F if D[k][0]=='parradamo-tor'])
box=(1240,1016,1392,1192)
H=[]
for l in ('L0','L1','L2','L3','L4'):
    f,k,o=measure.heights(l,*box); H.append(f)
H=np.array(H)
u,v=np.meshgrid(o[0]+(np.arange(H.shape[2])+.5)/k,o[1]+(np.arange(H.shape[1])+.5)/k)
T=shapely.contains_xy(tor,u,v); G=shapely.contains_xy(F['floor-200'],u,v)
if __name__=='__main__':
    print(k,o,H.shape,'tor px',T.sum(),'overlap w ground',(T&G).sum(),'neither',(~T&~G).sum())
    for i in range(5): print('L',i,'finite on tor',np.isfinite(H[i])[T].sum(),'on ground',np.isfinite(H[i])[G].sum(),'nonfloor',np.isfinite(H[i])[~T&~G].sum())
    n=np.isfinite(H).sum(0); print('levels per tor px',np.bincount(n[T])); 
    with np.errstate(all='ignore'): r=np.nanmax(H,0)-np.nanmin(H,0)
    print('spread where 2+',np.nanpercentile(r[T&(n>1)],[5,50,95]) if (T&(n>1)).any() else '')
    # pieces overlapping
    ks=[k for k in F if D[k][0]=='parradamo-tor']; print('sum',sum(F[k].area for k in ks),'union',tor.area)
