import pickle,numpy as np,shapely,sys
from shapely.ops import linemerge,unary_union
from shapely.geometry import LineString,MultiLineString
polys,P=pickle.load(open('scratch/raw.pkl','rb'))
TOL=float(sys.argv[1]) if len(sys.argv)>1 else 3.8
S=[shapely.set_precision(p,1) if 0 else p for p in shapely.coverage_simplify(polys,TOL)]
# round to whole px, keep topology (same vertex -> same rounding)
S=[shapely.transform(p,np.round) for p in S]
S=[p if p.is_valid else p.buffer(0) for p in S]
g=np.load('scratch/g.npy');X0,Y0=636,668
def drop(x,y,r=2.5):
    a,b=int((x-X0-r)*2),int((x-X0+r)*2)+1;c,d=int((y-Y0-r)*2),int((y-Y0+r)*2)+1
    w=g[max(c,0):d,max(a,0):b];w=w[np.isfinite(w)]
    return w.max()-w.min() if w.size else 0
arcs=[]
E={}
V=set()
for p in S:
    for q in getattr(p,'geoms',[p]):
        for ring in [q.exterior,*q.interiors]: V|={tuple(map(int,z)) for z in ring.coords}
def split(a,b):
    x0,x1=sorted((a[0],b[0]));y0,y1=sorted((a[1],b[1]))
    o=[v for v in V if x0<=v[0]<=x1 and y0<=v[1]<=y1 and (b[0]-a[0])*(v[1]-a[1])==(b[1]-a[1])*(v[0]-a[0])]
    o.sort(key=lambda v:(v[0]-a[0])**2+(v[1]-a[1])**2);return zip(o,o[1:])
for i,p in enumerate(S):
    for q in getattr(p,'geoms',[p]):
        for ring in [q.exterior,*q.interiors]:
            c=[tuple(map(int,z)) for z in ring.coords]
            for a,b in [e for a,b in zip(c,c[1:]) if a!=b for e in split(a,b)]:
                if a!=b: E.setdefault(tuple(sorted((a,b))),set()).add(i)
by={}
for e,s in E.items():
    if len(s)==2: by.setdefault(tuple(sorted(s)),[]).append(LineString(e))
for (a,b),ls in sorted(by.items()):
    if P[a]==-99 or P[b]==-99: continue
    m=linemerge(ls) if len(ls)>1 else ls[0]
    for l in getattr(m,'geoms',[m]): arcs.append((a,b,l))
pickle.dump((S,P,arcs),open('scratch/arcs.pkl','wb'))
if __name__=='__main__':
    print('invalid',[i for i,p in enumerate(S) if not p.is_valid])
    for n,(a,b,l) in enumerate(arcs):
        L=int(l.length);d=[drop(*l.interpolate(t).coords[0]) for t in range(0,L+1)]
        low=[];st=None
        for t,x in enumerate(d+[99]):
            if x<6 and st is None: st=t
            if x>=6 and st is not None:
                if t-st>5: low.append((st,t,l.interpolate(st).coords[0],l.interpolate(t).coords[0]))
                st=None
        print(n,(a,b),(P[a],P[b]),'len',L,'pts',len(l.coords),l.coords[0],l.coords[-1],'LOW' if low else '',[(s,t,tuple(round(z) for z in u),tuple(round(z) for z in v)) for s,t,u,v in low])
