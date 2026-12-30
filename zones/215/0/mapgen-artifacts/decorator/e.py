from pic import *
from shapely.geometry import box, Polygon, LineString, Point
from scipy import ndimage as nd
B=box(1240,1014,1388,1188)
H=max(B.difference(G).geoms,key=lambda p:p.area)
# touching pieces
import itertools
for a,b in itertools.combinations(TK,2):
    d=F[a].distance(F[b])
    if d<.3: 
        s=F[a].buffer(.15).intersection(F[b].buffer(.15)); print('touch',a,b,round(d,2),[round(x,1) for x in s.bounds],round(s.area,2),'overlap',round(F[a].intersection(F[b]).area,2))
for a in TK:
    s=F[a].buffer(.15).intersection(G)
    if s.area>.02: print('ground touch',a,[([round(x,1) for x in p.bounds],round(p.area,2)) for p in getattr(s,'geoms',[s])], round(F[a].intersection(G).area,2))
# walls near
for kk,vv in D.items():
    if kk.startswith('wall-') or vv[0]!='x':
        if 'floor' in kk: continue
        for r in rings(vv[1]):
            l=LineString(r); 
            if l.distance(H)<2.5 and l.intersects(box(1245,1018,1386,1186)): print('wall',kk,vv[0],re.search(r'class="[^"]*"',vv[2])[0],[round(x,1) for x in l.bounds],r[0]==r[-1],'Z' in vv[1])
fl=shapely.contains_xy(tor.union(G),u,v); T=shapely.contains_xy(tor,u,v)
idx=nd.distance_transform_edt(np.isnan(Z),return_distances=False,return_indices=True); Zf=Z[idx[0],idx[1]]
nanT=np.isnan(Z)&T
# internal steps, on floor eroded .25 from its edges
inn=shapely.contains_xy(tor.buffer(-.2),u,v)&~np.isnan(Z)
S=np.zeros_like(T)
for ax in (0,1):
    d=np.abs(np.diff(Z,axis=ax))>1
    if ax==0: S[:-1]|=d&inn[:-1]&inn[1:]
    else: S[:,:-1]|=d&inn[:,:-1]&inn[:,1:]
lab,n=nd.label(S,np.ones((3,3)))
for i in range(1,n+1):
    r,c=np.nonzero(lab==i)
    if len(r)<4: continue
    zz=Z[max(0,r.min()-1):r.max()+2,max(0,c.min()-1):c.max()+2]
    x=o[0]+c.mean()/k; y=o[1]+r.mean()/k
    print('step',len(r),[round(q,1) for q in (o[0]+c.min()/k,o[1]+r.min()/k,o[0]+c.max()/k,o[1]+r.max()/k)],[a for a in TK if F[a].distance(Point(x,y))<1],round(np.nanmin(zz),1),round(np.nanmax(zz),1))
