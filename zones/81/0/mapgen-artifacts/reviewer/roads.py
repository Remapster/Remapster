import re,itertools
from shapely.geometry import Polygon
from shapely.affinity import affine_transform
s=open('decor.svg').read()
roads={}
for m in re.finditer(r'<path id="(road-\d+)"[^>]*? d="M([^"]*?)Z?"',s):
    p=[tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',m[2])]
    roads[m[1]]=Polygon(p).buffer(0)
t=open('style/stencils/tree.svg').read()
g=t[t.index('<g class="rm-f-tree">'):t.index('<g class="rm-s-highlight">')]
parts=[]
for d in re.findall(r' d="([^"]+)"',g):
    tok=re.findall(r'[MLCQZ]|-?[\d.]+',d);i=0;pts=[]
    c=None
    while i<len(tok):
        if tok[i].isalpha(): c=tok[i];i+=1
        if c=='Z':break
        n={'M':1,'L':1,'Q':2,'C':3}[c]
        q=[(float(tok[i+2*k]),float(tok[i+2*k+1])) for k in range(n)];i+=2*n
        if n==1:pts+=q
        else:
            b=[pts[-1]]+q
            for j in range(1,9):
                u=j/8;P=b
                while len(P)>1:P=[((1-u)*a[0]+u*e[0],(1-u)*a[1]+u*e[1]) for a,e in zip(P,P[1:])]
                pts.append(P[0])
    parts.append(Polygon(pts).buffer(0))
for m in re.finditer(r'<use id="(tree-\d+)"[^>]*?x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"([^>]*)',s):
    x,y,w,h=map(float,m.group(2,3,4,5));k=w/44
    tr=re.search(r'translate\(([\d.]+)',m[6])
    M=[-k,0,0,k,float(tr[1])-x,y] if tr else [k,0,0,k,x,y]
    T=[affine_transform(p,M) for p in parts]
    for r,R in roads.items():
        a=[p.intersection(R) for p in T]; A=sum(q.area for q in a)
        if A>0: print(m[1],r,'covers %.1f px2'%A,[tuple(round(v,1) for v in q.bounds) for q in a if q.area])
print('--- shifts')
from shapely.geometry import LineString
from shapely.ops import unary_union
from shapely.affinity import translate
walls=[]
for m in re.finditer(r'<path [^>]*?>',open('drawing.svg').read()):
    if 'rm-s-wall' not in m[0]: continue
    for sub in re.search(r' d="([^"]+)"',m[0])[1].split('M'):
        p=[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',sub)]
        if len(p)>1: walls.append(LineString(p+([p[0]] if 'Z' in sub else [])))
W=unary_union(walls).buffer(1.5); R=unary_union(list(roads.values()))
Ts={}
for m in re.finditer(r'<use id="(tree-\d+)"[^>]*?x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"([^>]*)',s):
    x,y,w,h=map(float,m.group(2,3,4,5));k=w/44
    tr=re.search(r'translate\(([\d.]+)',m[6])
    M=[-k,0,0,k,float(tr[1])-x,y] if tr else [k,0,0,k,x,y]
    Ts[m[1]]=unary_union([affine_transform(p,M) for p in parts])
for t in ('tree-17','tree-26','tree-33'):
    o=unary_union([v for n,v in Ts.items() if n!=t])
    print(t,'road %.1f wall %.1f tree %.1f'%(Ts[t].distance(R),Ts[t].distance(W),Ts[t].distance(o)))
for t in ('tree-9','tree-12','tree-30'):
    o=unary_union([v for n,v in Ts.items() if n!=t]); c=[]
    for dx in range(-30,31):
        for dy in range(-30,41):
            g=translate(Ts[t],dx,dy)
            d=min(g.distance(R),g.distance(W))
            if d>=2 and g.distance(o)>=1: c.append((dx*dx+dy*dy,dx,dy,round(d,1)))
    print(t,sorted(c)[:4])
