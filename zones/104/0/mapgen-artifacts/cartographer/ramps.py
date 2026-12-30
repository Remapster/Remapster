import sys;sys.path.insert(0,'.')
import measure as M,numpy as np,json
from scipy import ndimage as nd
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import minimum_spanning_tree
import heapq
r,s,o=M.heights('L0',640,580,1420,1360);h=np.array(r,float);n=np.isnan(h)
f=h[tuple(nd.distance_transform_edt(n,return_distances=False,return_indices=True))]
g=nd.gaussian_filter(f,1.0); gy,gx=np.gradient(g,0.3125); sl=np.degrees(np.arctan(np.hypot(gx,gy)))
sl[n]=90
B=json.load(open('scratch/banks.json'))
def test(name,p,q):
    m=(np.array(p)+q)/2; R=11
    x0=int((m[0]-R-640)*4);y0=int((m[1]-R-580)*4);w=R*8
    S=sl[y0:y0+w,x0:x0+w];F=f[y0:y0+w,x0:x0+w]
    lo=F<F.min()+1.5; hi=F>-0.9 if F.min()<-5 else F>F.max()-1
    # bottleneck path low -> high: least steepest slope
    D=np.full(S.shape,999.);pq=[]
    for y,x in np.argwhere(lo): D[y,x]=S[y,x];pq.append((S[y,x],y,x))
    heapq.heapify(pq)
    while pq:
        d,y,x=heapq.heappop(pq)
        if d>D[y,x]:continue
        if hi[y,x]: print(name,'steepest place on the best way up: %.0f deg'%d,'at',x/4+m[0]-R,y/4+m[1]-R);return
        for a,b in((1,0),(-1,0),(0,1),(0,-1)):
            Y,X=y+a,x+b
            if 0<=Y<w and 0<=X<w:
                e=max(d,S[Y,X])
                if e<D[Y,X]:D[Y,X]=e;heapq.heappush(pq,(e,Y,X))
for i,j in [(5,6),(7,8),(12,13),(14,15),(21,22),(23,24),(27,28),(29,30),(32,33),(34,35),(36,37)]:
    c=min(((p,q) for p in (B[i][0],B[i][-1]) for q in (B[j][0],B[j][-1])),key=lambda t:np.hypot(t[0][0]-t[1][0],t[0][1]-t[1][1]))
    test((i,j,c),*c)
test('ramp784',(784,1168),(783,1176));test('ramp948',(943,1168),(952,1168))
test('mid of bank 12 (control)',B[12][3],B[12][3])
