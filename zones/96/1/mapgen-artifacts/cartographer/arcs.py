import re,json,numpy as np
from PIL import Image
from scipy import ndimage as N
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from shapely.geometry import Polygon,LineString
from shapely.ops import unary_union
Image.MAX_IMAGE_PIXELS=None
a=np.array(Image.open('heightmap.L0.webp'));H=-27.991+a[...,0]/255*104.323;ok=a[...,3]>0
fl=[]
for m in re.finditer(r'<path id="(floor-[^"]+)"[^>]*data-layer="floor-L0"[^>]* d="([^"]+)"',open('out/drawing.svg').read()):
    rings=[[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',s)] for s in m[2].split('Z') if s.strip()]
    g=Polygon(rings[0])
    for r in rings[1:]: g=g.symmetric_difference(Polygon(r))
    fl.append(g.buffer(0))
F=unary_union(fl)
lab,n=N.label(~ok,np.ones((3,3)))
out=[]
for i,s in enumerate(N.find_objects(lab),1):
    h,w=s[0].stop-s[0].start,s[1].stop-s[1].start
    if max(h,w)<24 or max(h,w)>400: continue
    m=lab[s]==i; ys,xs=np.nonzero(m)
    idx=-np.ones(m.shape,int); idx[ys,xs]=range(len(ys))
    # prefer the middle of the band
    dt=N.distance_transform_edt(np.pad(m,1))[1:-1,1:-1]
    r,c,v=[],[],[]
    for dy,dx in((0,1),(1,0),(1,1),(1,-1)):
        for k,(y,x) in enumerate(zip(ys,xs)):
            Y,X=y+dy,x+dx
            if 0<=Y<h and 0<=X<w and idx[Y,X]>=0:
                r.append(k);c.append(idx[Y,X]);v.append(np.hypot(dy,dx)*(1+2/dt[y,x]**2))
    if not r: continue
    G=coo_matrix((v,(r,c)),shape=(len(ys),)*2).tocsr()
    A=int(np.argmax(dijkstra(G,False,0)));d,p=dijkstra(G,False,A,return_predecessors=True);B=int(np.argmax(d))
    path=[B]
    while path[-1]!=A: path.append(p[path[-1]])
    P=[((xs[k]+s[1].start+.5)/4,(ys[k]+s[0].start+.5)/4) for k in path]
    if len(P)<8: continue
    L=LineString(P)
    if L.intersection(F).length<.5*L.length: continue
    J=[]
    for t in np.linspace(.15,.85,15):
        q=L.interpolate(t,True);q0=L.interpolate(t-.06,True);q1=L.interpolate(t+.06,True)
        nx,ny=-(q1.y-q0.y),q1.x-q0.x;z=np.hypot(nx,ny) or 1;e=[]
        for sg in(1,-1):
            for st in np.arange(.25,3,.125):
                Y,X=int((q.y+sg*ny/z*st)*4),int((q.x+sg*nx/z*st)*4)
                if ok[Y,X]: e.append(H[Y,X]);break
        if len(e)==2:J.append(e[0]-e[1])
    j=float(np.median(J)) if J else 0; S=L.simplify(.25)
    L2=LineString([np.mean(P[max(0,k-3):k+4],0) if 3<=k<len(P)-3 else P[k] for k in range(len(P))])
    q=[(round(x),round(y)) for x,y in L2.simplify(.5).coords]
    q=[x for k,x in enumerate(q) if k==0 or x!=q[k-1]]
    out.append(dict(len=round(S.length,1),jump=round(abs(j),1),mx=round(max(map(abs,J),default=0),1),pts=q,mid=[round(x) for x in L.interpolate(.5,True).coords[0]],edge=round(L.distance(F.boundary),1)))
out.sort(key=lambda o:-o['len'])
json.dump(out,open('scratch/arcs.json','w'))
for o in out: print(o['len'],o['jump'],o['mx'],'edge',o['edge'],o['mid'],o['pts'])
