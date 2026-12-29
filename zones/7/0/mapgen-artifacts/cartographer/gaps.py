# where the drawing shuts a way the data has open, or opens one the data has shut
import sys,re;sys.path[:0]=['.','scratch']
import numpy as np,json,shapely,measure
from shapely.geometry import shape,Polygon,LineString
from scipy import ndimage as nd
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
def far(m,a):
    ids=np.arange(m.size).reshape(m.shape);R=[];C=[];L=[]
    for dy,dx in((0,1),(1,0),(1,1),(1,-1)):
        A=(slice(0,m.shape[0]-dy),slice(max(0,-dx),m.shape[1]-max(0,dx)));Q=(slice(dy,None),slice(max(0,dx),m.shape[1]-max(0,-dx)))
        q=m[A]&m[Q];R.append(ids[A][q]);C.append(ids[Q][q]);L.append(np.full(q.sum(),np.hypot(dy,dx)))
    G=coo_matrix((np.concatenate(L),(np.concatenate(R),np.concatenate(C))),shape=(m.size,)*2).tocsr()
    return dijkstra(G,False,ids[tuple(a)]).reshape(m.shape)
B=(556,770,1530,1340)
f,k,o=measure.heights('land',*B);fin=np.isfinite(f);yy,xx=np.mgrid[0:f.shape[0],0:f.shape[1]];X,Y=o[0]+(xx+.5)/k,o[1]+(yy+.5)/k
w=shapely.contains_xy(shapely.union_all([shape(q['geometry']).buffer(0) for q in json.load(open('walkable.geojson'))['features']]),X,Y)
c=nd.gaussian_filter(fin.astype(float),1.);g=np.where(fin,nd.gaussian_filter(np.where(fin,f,0),1.)/np.maximum(c,1e-6),np.nan)
gy,gx=np.gradient(g,1.25/k);s=np.degrees(np.arctan(np.hypot(gx,gy)))
T=np.load('scratch/field.npz')['T'];T=np.kron(T,np.ones((2,2)))[:f.shape[0],:f.shape[1]]
src=open('out/drawing.svg').read();fl=[];wl=[]
for m in re.finditer(r'<path [^>]*/>',src):
    a=dict(re.findall(r'([\w-]+)="([^"]*)"',m[0]));r=[[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',z)] for z in a['d'].split('M')[1:]]
    if a['data-layer']=='floor-L0':
        p=Polygon(r[0]).buffer(0)
        for h in r[1:]: p=p.difference(Polygon(h).buffer(0))
        fl.append(p)
    elif a['data-layer']=='walls': wl+=[LineString(q+(q[:1] if a['d'].strip().endswith('Z') else [])) for q in r]
F=shapely.union_all(fl);W=shapely.union_all(wl).buffer(1.1);D=F.difference(W);shapely.prepare(D);dr=shapely.contains_xy(D,X,Y)
tru=w&(s<50)&(T<2.2);tru&=~((X>1246)&(X<1380)&(Y>1022)&(Y<1183))   # not the Tor
tru=nd.binary_opening(tru,np.ones((3,3)))
def big(m): l,n=nd.label(m);z=np.bincount(l.ravel());return l,z
ld,zd=big(dr);lt,zt=big(tru)
print('drawn pieces',[(int(z/k/k),) for z in sorted(zd[1:])[::-1][:12]],'data pieces',[int(z/k/k) for z in sorted(zt[1:])[::-1][:12]])
for i in np.argsort(-zd[1:])[:14]+1:
    if zd[i][path]<20: continue
    yx=np.argwhere((ld==i)&tru)
    print('piece',int(zd[i][path]),'at',yx.mean(0).round()[::-1]/k+o if len(yx) else None,'data pieces in it',{int(q):int(c/k/k) for q,c in zip(*np.unique(lt[ld==i],return_counts=True)) if q and c>60})
band=tru&~dr;lb,n=nd.label(band,np.ones((3,3)));st=nd.find_objects(lb);out=[]
for i,sl in enumerate(st,1):
    sl=tuple(slice(max(0,q.start-2),q.stop+2) for q in sl);q=nd.binary_dilation(lb[sl]==i,np.ones((3,3)))&dr[sl]
    l,m=nd.label(q,np.ones((3,3)))
    if m<2: continue
    cs=[np.argwhere(l==j)+[sl[0].start,sl[1].start] for j in range(1,m+1)]
    y0,y1=max(0,sl[0].start-160),sl[0].stop+160;x0,x1=max(0,sl[1].start-160),sl[1].stop+160
    dist=far(dr[y0:y1,x0:x1],cs[0][0]-[y0,x0])
    for a in cs[1:]:
        d=dist[tuple(a[0]-[y0,x0])]/k;e=np.hypot(*(a[0]-cs[0][0]))/k
        if d>35+2*e: out.append((round(d,0) if np.isfinite(d) else 'no way',[round(float(v),1) for v in o+cs[0].mean(0)[::-1]/k],[round(float(v),1) for v in o+a.mean(0)[::-1]/k]))
print('shut ways',len(out));[print(*z) for z in out]
