# crowns of the felled palms (palm-crowns) and the shift of palm.south-west (F005)
import re,math,sys
from shapely.geometry import LineString,Polygon,box
from shapely.ops import unary_union
from shapely import affinity
src=open('drawing.svg').read()
W={}
for m in re.finditer(r'<path id="(wall-\d+)" class="(\S+)"[^>]* d="([^"]+)"',src):
    W[m[1]]=(m[2],[[tuple(map(float,a.split(','))) for a in re.findall(r'-?[\d.]+,-?[\d.]+',s)] for s in m[3].split('M') if s.strip()])
def quad(p,q,r,n=8): return [tuple((1-t)**2*a+2*t*(1-t)*b+t*t*c for a,b,c in zip(p,q,r)) for t in [i/n for i in range(n+1)]]
# --- crowns: middle, direction to the near bank, area
C=[('H-7.north',1063,853,(1,0),'north-east'),('H-7.south',1041,883,(-1,0),'north-centre'),
('G-6.north',903,725,(1,0),'north-centre'),('G-6.south',881,755,(-1,0),'north'),
('G-9.north',903,1205,(1,0),'south-centre'),('G-10.south',881,1235,(-1,0),'south-west'),
('I-10.north',1191,1269,(1,0),'south-east'),('I-10.south',1169,1299,(-1,0),'south-centre'),
('E-8.west',589,1049,(0,-1),'west'),('E-8.east',619,1071,(0,1),'south-west')]
shore=unary_union([LineString(p).buffer(1) for c,l in W.values() if c=='rm-s-water_edge' for p in l])
sides=unary_union([LineString(p).buffer(1) for k,(c,l) in W.items() if c=='rm-s-detail' for p in l])
grid=unary_union([box(g-1,0,g+1,2048) for g in range(64,2048,128)]+[box(0,g-1,2048,g+1) for g in range(64,2048,128)])
ANG=[62,86,110,134,158]
s=open('out/decor.svg').read()
s=re.sub(r'<path id="palm-crown\.[^\n]*\n','',s)
f=lambda p:f'{p[0]:.1f} {p[1]:.1f}'
for n,x,y,u,area in C:
    d='';polys=[];ls=[]
    for v in ((-u[1],u[0]),(u[1],-u[0])):
        o=(x+4*v[0],y+4*v[1])
        for a in ANG:
            c,z=math.cos(math.radians(a)),math.sin(math.radians(a))
            e=(u[0]*c+v[0]*z,u[1]*c+v[1]*z); k=(-e[1],e[0])
            L=9.5
            while True:
                w=1.9*min(1,.5+L/20)
                mid=(o[0]+e[0]*L*.6,o[1]+e[1]*L*.6)
                A=(mid[0]+k[0]*w,mid[1]+k[1]*w);B=(mid[0]-k[0]*w,mid[1]-k[1]*w);t=(o[0]+e[0]*L,o[1]+e[1]*L)
                P=Polygon(quad(o,A,t)+quad(t,B,o))
                if P.distance(grid)>=.5: break
                L-=.1
            ls.append(round(L,1));polys.append(P)
            d+=f'M{f(o)} Q{f(A)} {f(t)} Q{f(B)} {f(o)} Z '
    U=unary_union(polys)
    print(n,'lengths',ls,'shore %.1f sides %.1f grid %.1f'%tuple(U.distance(q) for q in (shore,sides,grid)))
    s,c=re.subn(rf'(<g id="{area}" .*?)(</g>)',lambda m:m[1]+f'<path id="palm-crown.{n}" data-layer="decorations" class="rm-f-palm" d="{d.strip()}"/>\n'+m[2],s,count=1,flags=re.S); assert c==1
# --- palm.south-west
sym=re.search(r'<g class="rm-f-palm">(.*?)</g>',open('style/stencils/palm.svg').read(),re.S)[1]
ps=[]
for q in re.findall(r' d="([^"]+)"',sym):
    pts=[];cur=None
    for op,b in re.findall(r'([MQL])([^MQLZ]+)',q):
        z=list(map(float,b.split()));z=list(zip(z[::2],z[1::2]))
        if op=='Q': pts+=quad(cur,*z)
        else: pts+=z
        cur=z[-1]
    ps.append(Polygon(pts).buffer(0))
palm=unary_union(ps)
wall=unary_union([LineString(p).buffer(1.5) for k in ('wall-11','wall-12') for p in W[k][1]])
tun=unary_union([LineString(p).buffer(1) for k in ('wall-1','wall-2') for p in W[k][1]])
def place(X,Y,K): return affinity.translate(affinity.scale(palm,K,K,origin=(0,0)),X-24*K,Y-50*K)
for K in (.95,.9):
    q=place(607,1321,K);print(K,'old',q.distance(wall),q.distance(tun))
    q=place(605,1316,K);print(K,'finding',q.distance(wall),q.distance(tun))
    r=sorted(((min(q.distance(wall),q.distance(tun)),X,Y,round(q.distance(wall),1),round(q.distance(tun),1)) for X in range(598,625) for Y in range(1305,1326) for q in [place(X,Y,K)]),reverse=True)
    print(r[:4])
X,Y,K=609,1315,.95
s,c=re.subn(r'(<use id="palm.south-west" .*?) x="[^"]*" y="[^"]*"',lambda m:f'{m[1]} x="{X-24*K:g}" y="{Y-50*K:g}"',s);assert c==1
open('out/decor.svg','w').write(s)
