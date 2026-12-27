import re,math,json
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import linemerge
from shapely import unary_union
svg=open('drawing.svg').read()
def poly(i):
    d=re.search(f'id="{i}"[^>]* d="([^"]+)"',svg).group(1)
    P=[]
    for c,args in re.findall(r'([MLAZ])([^MLAZ]*)',d):
        v=[float(x) for x in re.findall(r'-?[\d.]+',args)]
        if c in 'ML': P+=list(zip(v[::2],v[1::2]))
        elif c=='A':
            r,_,_,big,sw,x,y=v; x0,y0=P[-1]; h=math.hypot(x-x0,y-y0)/2; r=max(r,h)
            k=math.sqrt(r*r-h*h)*(1 if big!=sw else -1)/(2*h)
            cx,cy=(x0+x)/2-k*(y-y0),(y0+y)/2+k*(x-x0)
            t0=math.atan2(y0-cy,x0-cx); t=math.atan2(y-cy,x-cx)-t0
            if sw and t<0:t+=2*math.pi
            if not sw and t>0:t-=2*math.pi
            n=max(2,int(abs(t)*r/2))
            P+=[(cx+r*math.cos(t0+t*i/n),cy+r*math.sin(t0+t*i/n)) for i in range(1,n)]+[(x,y)]
        elif c not in 'Z': raise SystemExit(c)
    return Polygon(P).buffer(0)
floor=poly('floor-1'); inner=floor.buffer(-1.5)
out={}
def add(g,s): out.setdefault(g,[]).append(s)
cnt={}
def tread(g,name,p,ang,half=45,side=None):
    c,s=math.cos(ang),math.sin(ang)
    a=-half if side is None else 0
    L=LineString([(p[0]+a*c,p[1]+a*s),(p[0]+half*c,p[1]+half*s)]).intersection(inner)
    if L.is_empty: return
    parts=[x for x in getattr(L,'geoms',[L]) if x.length>8]
    if side is None: parts=[x for x in parts if x.distance(Point(p))<1]
    if not parts: print('lost',name,p);return
    x=max(parts,key=lambda q:q.length); q=[f'{round(u)},{round(v)}' for u,v in (x.coords[0],x.coords[-1])]
    cnt[name]=cnt.get(name,0)+1
    add(g,f'<path id="stair-{name}-{cnt[name]}" class="rm-s-stair" data-layer="stairs" d="M{q[0]} L{q[1]}"/>')
V=lambda g,n,y0,y1,x,k: [tread(g,n,(x,y0+(y1-y0)*i/k),0) for i in range(k+1)]
H=lambda g,n,x0,x1,y,k: [tread(g,n,(x0+(x1-x0)*i/k,y),math.pi/2) for i in range(k+1)]
def fan(g,n,c,a0,a1,k): # rays from the pivot inside the bend, a in degrees
    for i in range(1,k): tread(g,n,c,math.radians(a0+(a1-a0)*i/k),75,1)
W,N,S,X='west-corridor','north-corridor','south-corridor','spiral-stairs'
# way up to the passage at H-6
V(W,'h6',709,739,1024,6); fan(W,'h6',(994,739),0,90,9); H(W,'h6',994,930,767,12)
fan(W,'h6',(930,801),270,180,9); V(W,'h6',801,831,896,6)
H(W,'f7',709,754,896,9)
H(W,'i7',1091,1122,896,6); fan(W,'i7',(1122,866),90,0,9); V(W,'i7',866,834,1152,6)
V(S,'f9',1093,1118,768,5); fan(S,'f9',(799,1118),180,90,9); H(S,'f9',799,828,1151,6)
H(S,'h9',964,995,1152,6); fan(S,'h9',(995,1183),270,360,9); V(S,'h9',1183,1214,1024,6)
V(S,'j10',1218,1246,1280,5); fan(S,'j10',(1248,1246),0,90,9); H(S,'j10',1248,1217,1280,6)
V(N,'k7',786,874,1408,19)
H(X,'i8',1095,1135,1024,8)
for i in range(38):
    a=math.radians(30+i*8.6)          # clockwise, from the foot to the open edge
    if 30+i*8.6>355: break
    c=(1024,1024); r0=21.5
    L=LineString([(c[0]+r0*math.cos(a),c[1]+r0*math.sin(a)),(c[0]+80*math.cos(a),c[1]+80*math.sin(a))])
    L=L.intersection(inner).intersection(Point(1024,1024).buffer(54.3,64)); L=min(getattr(L,'geoms',[L]),key=lambda q:q.distance(Point(c)))
    q=[f'{round(u)},{round(v)}' for u,v in (L.coords[0],L.coords[-1])]
    # stop at the stairwell wall, not in the doorway
    add(X,f'<path id="stair-h8-{i+1}" class="rm-s-stair" data-layer="stairs" d="M{q[0]} L{q[1]}"/>')
# the pale outline of the tower, traced from the game map: one eighth, mirrored
C=(1024,1018)
big=[(1024,485),(968,488),(913,499),(861,518),(836,532),(815,550),(785,578)]
l1=[(785,578),(765,575),(746,578),(727,590),(715,611),(711,636)]
l2=[(711,636),(697,652),(685,679)]
def cr(P,n=8):
    Q=[(2*P[0][0]-P[1][0],2*P[0][1]-P[1][1])]+P+[(2*P[-1][0]-P[-2][0],2*P[-1][1]-P[-2][1])]; o=[]
    for i in range(1,len(Q)-2):
        for j in range(n):
            t=j/n; o.append(tuple(.5*(2*Q[i][k]+(Q[i+1][k]-Q[i-1][k])*t+(2*Q[i-1][k]-5*Q[i][k]+4*Q[i+1][k]-Q[i+2][k])*t*t+(3*Q[i][k]-Q[i-1][k]-3*Q[i+1][k]+Q[i+2][k])*t**3) for k in(0,1)))
    return o+[P[-1]]
m=[(2048-x,y) for x,y in big[1:4]][::-1]
topa=cr(m+big)[3*8:]
lobes=[topa,cr(l1),cr(l2)]
lines=[]
for L in lobes:
    for sw in(0,1):
        for sx in(1,-1):
            for sy in(1,-1):
                q=[]
                for x,y in L:
                    a,b=x-C[0],y-C[1]
                    if sw:a,b=b,a
                    q.append((round(C[0]+a*sx,1),round(C[1]+b*sy,1)))
                lines.append(LineString(q))
ring=linemerge(unary_union(lines)); print(ring.geom_type)
cut=ring.difference(floor)
if cut.geom_type!='LineString': cut=linemerge(cut)
n=0
for p in getattr(cut,'geoms',[cut]):
    p=p.simplify(.25)
    print('ring',round(p.length),p.coords[0],p.coords[-1])
    if p.length<14: continue
    n+=1; add('floor',f'<path id="tower-outline-{n}" class="rm-s-decoration" data-layer="landmarks" data-unreached="1" d="M'+' L'.join(f'{round(x)},{round(y)}' for x,y in p.coords)+'"/>')
base=open('decor.svg').read()
base=re.sub(r'<path id="(stair-|tower-outline-)[^>]*/>\n?','',base)
for g,s in out.items():
    base,k=re.subn(f'(<g id="{g}"[^>]*>\n)',lambda mm:mm.group(1)+'\n'.join(s)+'\n',base); assert k==1,g
open('out/decor.svg','w').write(base)
print(cnt,floor.bounds,floor.area)
