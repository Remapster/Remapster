import math,re
try:
    import shapely
except ImportError: print('no shapely'); raise
from shapely.geometry import *
from shapely import affinity as A
from shapely.ops import unary_union as U
from shapely.prepared import prep
shaft=[(7.7,24.7),(20.4,21.3),(33.3,18.8),(46.3,17.1),(59.5,16.5),(72.9,16.9),(86.3,18.1),(85.7,22.7),(72.6,21.5),(59.6,21.1),(46.7,21.6),(33.8,22.7),(21.1,24.5),(8.3,27.3)]
sh=Polygon(shaft); hd=Polygon([(104,24),(80,9.5),(83.6,17),(83,19.5),(76.5,30.5)])
g0=A.translate(U([sh,hd]),-44,-21); h0=A.translate(hd,-44,-21); t0=A.translate(Point(8,26),-44,-21)
def path(d):
    pts=[];cur=None
    tok=re.findall(r'[MLCZ]|-?[\d.]+',d);i=0;c=None;nums=[]
    while i<len(tok):
        if tok[i] in 'MLCZ':
            c=tok[i];i+=1
            if c=='Z': pts.append(pts[0])
            continue
        if c in 'ML': pts.append((float(tok[i]),float(tok[i+1])));i+=2
        else:
            p=[pts[-1]]+[(float(tok[i+2*k]),float(tok[i+2*k+1])) for k in range(3)];i+=6
            for s in range(1,17):
                s/=16;pts.append(tuple((1-s)**3*p[0][k]+3*(1-s)**2*s*p[1][k]+3*(1-s)*s*s*p[2][k]+s**3*p[3][k] for k in(0,1)))
    return LineString(pts)
el={}
for f in('drawing.svg','out/decor.svg'):
    for m in re.finditer(r'<path id="([^"]+)"[^>]* d="([^"]+)"',open(f).read()): el[m[1]]=path(m[2])
led=el['ledge-t0a632']
obs=[v.buffer(1.5) for k,v in el.items() if k.startswith(('wall','column-base'))]+[Polygon(v.coords).buffer(1) for k,v in el.items() if k.startswith('basin')]
O=U(obs); court=Polygon(el['wall-tb9d71'].coords).difference(Polygon([(1005,1100),*led.coords[1:-1],(1043,1100)]))
hall=box(963,995,1085,1116).union(Polygon(list(led.coords)[1:-1]))
def rows(clear_basins=True):
    res=[]
    for th in range(30,151,3):
        g1,h1,t1=(A.rotate(q,th,origin=(0,0)) for q in(g0,h0,t0))
        for X in range(964,1086,1):
            for Y in range(1070,1140,1):
                h=A.translate(h1,X,Y)
                if not court.contains(h): continue
                if not hall.contains(A.translate(t1,X,Y)): continue
                g=A.translate(g1,X,Y); d=g.distance(O); e=h.distance(led)-1.5
                if d<0.7 or e<1: continue
                res.append((round(min(d,3)+min(e,3)-0.12*Point(X,Y).distance(led)-0.02*abs(th-90),2),X,Y,th,round(d,1),round(e,1),round(Point(X,Y).distance(led),1)))
    return sorted(res,reverse=True)
if __name__=='__main__':
    r=rows(); print(len(r)); seen=[]
    for q in r:
        if all(abs(q[1]-s[1])>4 or abs(q[3]-s[3])>9 for s in seen): seen.append(q); print(q)
        if len(seen)>14: break
