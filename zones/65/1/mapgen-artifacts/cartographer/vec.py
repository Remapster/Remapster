import json,numpy as np
from scipy import ndimage as N
import contourpy
from shapely.geometry import Polygon,LineString,MultiPolygon,box
from shapely.ops import unary_union
z=np.load('scratch/seg.npz');m=np.load('scratch/m.npz')
l,h,rng=z['l'],z['h'],z['rng'];wat,sg,pocket,Wf,hu,vu=[m[k] for k in('wat','sg','pocket','Wf','hu','vu')]
def polys(mask,sig,mina):
    a=N.gaussian_filter(np.pad(mask.astype(float),4),sig)
    c=contourpy.contour_generator(z=a,fill_type='OuterOffset')
    P=[]
    for pts,off in zip(*c.filled(.5,9)):
        r=[(pts[off[i]:off[i+1]]-4+.5)/2 for i in range(len(off)-1)]
        p=Polygon(r[0],[q for q in r[1:] if Polygon(q).area>mina]).buffer(0)
        if p.area>mina: P.append(p)
    return unary_union(P)
F=(Wf|wat|N.binary_closing(Wf|wat,iterations=6))
keep_out=sg&~N.binary_opening(pocket,iterations=1)
F=F&~keep_out
F=N.binary_opening(F,iterations=4)
lab,n=N.label(F);F=lab==np.argmax(np.bincount(lab.ravel())[1:])+1
G=polys(F,2.2,25)
wp=polys(wat,2.5,20)
print(G.geom_type,G.bounds,len(G.interiors),wp.geom_type,[tuple(map(round,p.bounds)) for p in getattr(wp,'geoms',[wp])])
# ledges
inner=N.binary_erosion(F,iterations=7)
hv=np.where(vu,hu,-13);hv=N.median_filter(hv,3)
sr=N.maximum_filter(hv,3)-N.minimum_filter(hv,3)
big=N.maximum_filter(hv,9)-N.minimum_filter(hv,9)
S=(sr>.95)&(big>1.3)&inner&~N.binary_dilation(wat,iterations=5)
S=N.binary_closing(S,iterations=2)
ll,k=N.label(S,np.ones((3,3)));ob=N.find_objects(ll);cn=np.bincount(ll.ravel())
for i,q in enumerate(ob,1):
    if max(q[0].stop-q[0].start,q[1].stop-q[1].start)<18 : S[q]&=ll[q]!=i
S=N.gaussian_filter(S.astype(float),1.2)>.42
def thin(a):
    a=np.pad(a,1).astype(np.uint8)
    while 1:
        ch=0
        for st in(0,1):
            P=[np.roll(a,s,(0,1)) for s in[(1,0),(1,-1),(0,-1),(-1,-1),(-1,0),(-1,1),(0,1),(1,1)]]
            B=sum(P);A=sum((P[i]==0)&(P[(i+1)%8]==1) for i in range(8))
            c=(P[0]*P[2]*P[4]==0)&(P[2]*P[4]*P[6]==0) if st==0 else (P[0]*P[2]*P[6]==0)&(P[0]*P[4]*P[6]==0)
            d=(a==1)&(B>=2)&(B<=6)&(A==1)&c
            ch+=d.sum();a[d]=0
        if not ch: return a[1:-1,1:-1]>0
T=thin(S)
pts=set(map(tuple,np.argwhere(T)))
def nb(p): 
    y,x=p;o=[(y+a,x+b) for a,b in((0,1),(1,0),(0,-1),(-1,0)) if (y+a,x+b) in pts]
    for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
        q=(y+a,x+b)
        if q in pts and (y+a,x) not in pts and (y,x+b) not in pts:o.append(q)
    return o
deg={p:len(nb(p)) for p in pts};node={p for p in pts if deg[p]!=2}
seen=set();E=[]
def walk(a,b):
    r=[a,b];seen.add((a,b))
    while r[-1] not in node and r[-1]!=a:
        q=[x for x in nb(r[-1]) if x!=r[-2]]
        if not q:break
        r.append(q[0])
    seen.add((r[-1],r[-2]));return r
for p in list(node):
    for q in nb(p):
        if (p,q) not in seen:E.append(walk(p,q))
used={x for e in E for x in e}
for p in list(pts):
    if p not in used and deg[p]==2:
        e=walk(p,nb(p)[0]);E.append(e);used|=set(e)
# prune spurs, merge
for it in range(3):
    dg={}
    for e in E: 
        for x in(e[0],e[-1]):dg[x]=dg.get(x,0)+1
    E=[e for e in E if not(len(e)<14 and e[0]!=e[-1] and min(dg[e[0]],dg[e[-1]])==1 and max(dg[e[0]],dg[e[-1]])>1)]
    ch=1
    while ch:
        ch=0;at={}
        for i,e in enumerate(E):
            for x in(e[0],e[-1]):at.setdefault(x,[]).append(i)
        for x,v in at.items():
            if len(v)==2 and v[0]!=v[1]:
                a,b=E[v[0]],E[v[1]]
                if a[0]==x:a=a[::-1]
                if b[-1]==x:b=b[::-1]
                E[v[0]]=a+b[1:];del E[v[1]];ch=1;break
L=[]
for e in E:
    if len(e)<16:continue
    ls=LineString([((x+.5)/2,(y+.5)/2) for y,x in e]).simplify(.9)
    L.append([(round(a),round(b)) for a,b in ls.coords])
G=G.simplify(.8);wp=wp.simplify(.8)
from shapely import wkt
json.dump({'G':wkt.dumps(G),'W':wkt.dumps(wp),'L':L},open('scratch/vec.json','w'))
print(len(L),'ledges',len(G.exterior.coords))
for i,q in enumerate(L): print(i,q[0],q[-1],len(q),round(LineString(q).length) if len(q)>1 else 0)
