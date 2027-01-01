# steps of >=T yalm within 4 px inside the drawn floors, farther than D px from any drawn line
import re,subprocess,sys
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
from shapely.prepared import prep
s=open('drawing.svg').read()
def rings(d):
    return [[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',r)] for r in re.split('(?=M)',d) if r.strip()]
P={};L=[]
for m in re.finditer(r'<path id="([^"]+)"[^>]*? d="([^"]+)"',s):
    i,d=m.groups()
    if i.startswith('floor'):
        r=rings(d);P[i]=Polygon(r[0],r[1:]).buffer(0)
    else:
        for sub in re.split('(?=M)',d):
            if not sub.strip():continue
            r=rings(sub)[0]
            if 'Z' in sub:r=r+[r[0]]
            L.append(LineString(r))
U=unary_union(L)
T=float(sys.argv[1]);D=float(sys.argv[2])
for n,p in P.items():
    x0,y0,x1,y1=map(int,p.bounds)
    G={}
    for X in range(x0,x1+1,40):
      for Y in range(y0,y1+1,40):
        o=subprocess.run(['./mgpy','measure.py','grid',*map(str,(X,Y,X+38,Y+38)),'--step','2','--trim','arena'],capture_output=True,text=True).stdout.splitlines()
        h=[i for i,l in enumerate(o) if 'v \\ u' in l]
        if not h:print('no grid',X,Y,o[:2]);continue
        h=h[0]; us=list(map(int,o[h].split()[3:]))
        for l in o[h+1:]:
            f=l.split()
            if len(f)!=len(us)+1:continue
            for u,v in zip(us,f[1:]):
                if v!='-':G[u,int(f[0])]=float(v)
    pp=prep(p);hit=[]
    for (u,v),a in G.items():
        for du,dv in((4,0),(0,4)):
            b=G.get((u+du,v+dv))
            if b is None or abs(a-b)<T:continue
            q=Point(u+du/2,v+dv/2)
            if pp.contains(q) and U.distance(q)>D:hit.append((q,a,b))
    c=unary_union([q.buffer(4) for q,_,_ in hit]) if hit else None
    print(n,len(G),'points',len(hit),'steps')
    if c is not None:
        for g in getattr(c,'geoms',[c]):
            k=[(abs(a-b)) for q,a,b in hit if g.contains(q)]
            print('  ',[round(z) for z in g.bounds],len(k),'max',round(max(k),1))
