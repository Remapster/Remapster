import re,json,math
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import unary_union
from shapely import affinity as A
def pts(d):
    subs=[];cur=[];p=(0,0);cmd=None
    tk=re.findall(r'[A-Za-z]|-?\d*\.?\d+',d);i=0
    while i<len(tk):
        if tk[i].isalpha(): cmd=tk[i];i+=1
        if cmd in'Zz': 
            subs.append((cur,1));cur=[];continue
        n={'M':1,'L':1,'Q':2,'C':3}[cmd]
        q=[(float(tk[i+2*k]),float(tk[i+2*k+1])) for k in range(n)];i+=2*n
        if cmd=='M':
            if cur: subs.append((cur,0))
            cur=[q[0]];cmd='L'
        elif n==1: cur.append(q[0])
        else:
            c=[p]+q
            for t in (.25,.5,.75,1):
                r=c
                while len(r)>1: r=[(a[0]*(1-t)+b[0]*t,a[1]*(1-t)+b[1]*t) for a,b in zip(r,r[1:])]
                cur.append(r[0])
        p=q[-1]
    if cur: subs.append((cur,0))
    return subs
def polys(d): return unary_union([Polygon(s).buffer(0) for s,_ in pts(d) if len(s)>2])
def sym(n):
    t=open(f'style/stencils/{n}.svg').read(); return unary_union([polys(d) for d in re.findall(r'<path class="[^"]*" d="([^"]*)"',t.split('</style>')[1])])
D=open('drawing.svg').read(); els={}
for m in re.finditer(r'<path id="([^"]*)"([^>]*)>',D): els[m[1]]=(m[2],re.search(r' d="([^"]*)"',m[2])[1])
def fl(d):
    r=Polygon()
    for s,_ in pts(d): r=r.symmetric_difference(Polygon(s).buffer(0))
    return r
floor=unary_union([fl(d) for k,(a,d) in els.items() if k.startswith('floor')])
walls=[]
for k,(a,d) in els.items():
    if 'floor' in k: continue
    for s,c in pts(d):
        if c: s=s+[s[0]]
        walls.append(LineString(s).buffer(2.2))
        if 'data-pit' in a: walls.append(Polygon(s))
walls=unary_union(walls)
free=floor.difference(walls)
TREE=sym('tree-giant');CRY=sym('crystal-cluster')
S=open('out/decor.svg').read()
trunks={m[1]:polys(m[2]) for m in re.finditer(r'<path id="(trunk-\d+)"[^>]* d="([^"]*)"',S)}
def tree(x,y,K,mir):
    g=A.translate(TREE,-29.8,-119); g=A.scale(g,-K if mir else K,K,origin=(0,0)); return A.translate(g,x,y)
trees={}
for m in re.finditer(r'<use id="(tree-\d+)"([^>]*)/>',S):
    g=lambda a: float(re.search(r' %s="([\d.]+)"'%a,m[2])[1])
    K=g('width')/54; x=g('x')+29.8*K; y=g('y')+119*K; trees[m[1]]=(round(x),round(y),round(K,3),'scale(-1' in m[2])
