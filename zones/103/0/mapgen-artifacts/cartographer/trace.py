import numpy as np,sys,json
sys.path.insert(0,'.')
from scipy import ndimage as nd
import measure,shapely
from shapely.geometry import Polygon,LineString,box
from shapely.ops import unary_union
f=np.load('views/h.npy').astype(float); m=np.load('views/m.npy')
m=nd.binary_dilation(m,iterations=1)&np.isfinite(f)
V,U=np.mgrid[0:4096,0:4096]/2.
west=U<330
low=np.where(west,3.7,-4.2)
h=np.where(np.isfinite(f),f,99)
hs=nd.gaussian_filter(np.where(np.isfinite(f),f,0),3)
sea=np.isfinite(f)&(h<low)
sea=nd.binary_opening(nd.binary_closing(sea,iterations=4),iterations=4)
land=m&~sea
T={'tunnel-west-beach':(366,780,442,892),'tunnel-konschtat':(1424,1160,1494,1242),'tunnel-gustav':(208,978,282,1014),'tunnel-whitebone':(606,1126,654,1170),'tunnel-siren':(1165,1158,1218,1200)}
def poly(mask,minA=100):
    lab,n=nd.label(mask); out=[]
    for i,s in enumerate(nd.find_objects(lab)):
        a=lab[s]==i+1
        if a.sum()/4<minA: continue
        out.append(measure.mask_polygon(a,2,(s[1].start/2,s[0].start/2)))
    return out
res={}
rest=land.copy()
for k,(a,b,c,d) in T.items():
    bx=(U>=a)&(U<c)&(V>=b)&(V<d)
    ps=poly(land&bx,60); res[k]=ps; rest&=~bx
    print(k,[(p.area,p.bounds) for p in ps])
# streaks: close
filled=nd.binary_closing(rest,iterations=5)&~sea
fl=poly(filled,300)
import pickle
res['floor']=fl; res['sea']=poly(sea,1000)
for p in fl:
    print('floor',p.geom_type,p.bounds,p.area)
    for r in p.interiors:
        q=Polygon(r)
        if q.area>5: print('  hole',[round(x) for x in q.bounds],round(q.area))
for p in res['sea']: print('sea',p.bounds,p.area)
pickle.dump(res,open('views/tr.pkl','wb'))
