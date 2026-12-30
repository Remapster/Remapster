import re,math
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union,polygonize
import subprocess
src=subprocess.run(['git','show','101bfe3:./out/drawing.svg'],capture_output=True,text=True).stdout
assert 'floor-1"' in src
def sub(d): return [([tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',s)],'Z' in s) for s in re.findall(r'M[^M]*',d)]
el={m[2]:(m[1],m[3]) for m in re.finditer(r'(<path id="([^"]+)"[^>]*? d="([^"]*)"[^>]*/>)',src)}
rings=[r for r,_ in sub(el['floor-1'][1])]
polys=sorted((Polygon(r) for r in rings),key=lambda p:-p.area)
F=polys[0]
for q in polys[1:]: F=F.difference(q) if polys[0].contains(q.representative_point()) else F.union(q)
print('floor',F.geom_type,F.area,len(rings))
W,E,N,S=(-1,0),(1,0),(0,-1),(0,1)
T=[[((806,880),W)],[((715,945),W)],[((820,912),W),((784,912),E)],[((816,945),S),((844,973),W)],[((752,980),S)],
[((856,877),E),((882,914),E)],[((944,882),S),((941,934),(947,934))],[((1038,912),S),((978,948),E)],[((1106,880),E),((1166,912),W)],[((1238,912),E)],
[((1234,976),S),((1234,1038),N)],[((850,1010),E),((912,1010),W)],[((978,1010),E),((1006,1008),W)],[((850,1072),E),((914,1042),S)],[((944,1072),E),((960,1069),(960,1075))],[((1042,1040),E),((1102,1072),W)],
[((750,1070),W),((688,1100),N)],[((650,1137),W)],[((624,1172),S)],[((752,1138),S),((720,1196),N)],[((816,1168),E),((848,1230),N)],
[((882,1136),E),((976,1106),S)],[((1008,1137),E),((1010,1200),E)],[((944,1198),N)],[((660,1232),E),((720,1294),N)],[((880,1264),E),((942,1264),W)],[((944,1328),W),((912,1358),N)],
[((1074,1230),N),((1102,1200),W)],[((1136,1328),E),((1167,1358),N)],[((1232,1235),E),((1264,1260),N)],[((1360,1326),N)],[((1490,1295),N)],[((1423,1362),S),((1392,1424),E)],[((750,1360),W)],[((1134,1423),W)]]
OVER={}
try: exec(open('scratch/over.py').read())
except FileNotFoundError: pass
B=F.boundary
verts=[p for g in getattr(B,'geoms',[B]) for p in g.coords]
def chord(P,d):
    best=None;n=(-d[1],d[0])
    for i in range(2,10):
        for j in range(-5,6):
            p=(P[0]+d[0]*i+n[0]*j,P[1]+d[1]*i+n[1]*j)
            if not F.contains(Point(p)): continue
            for a in range(-45,46,9):
                t=math.radians(a);v=(n[0]*math.cos(t)-d[0]*math.sin(t),n[1]*math.cos(t)-d[1]*math.sin(t))
                L=LineString([(p[0]-40*v[0],p[1]-40*v[1]),(p[0]+40*v[0],p[1]+40*v[1])]).intersection(F)
                g=min(getattr(L,'geoms',[L]),key=lambda g:g.distance(Point(p)))
                c=g.length+.35*abs(i-5)+.03*abs(a)
                if best is None or c<best[0]: best=(c,g)
    a,b=best[1].coords[0],best[1].coords[-1]
    def s(q):
        v=min(verts,key=lambda w:math.dist(w,q)); return v if math.dist(v,q)<2.6 else (round(q[0]),round(q[1]))
    return s(a),s(b)
cuts=[];mid=[]
for k,t in enumerate(T):
    row=[]
    for m,(P,d) in enumerate(t):
        c=OVER.get((k+1,m)) or ((P,d) if abs(d[0])+abs(d[1])>2 else chord(P,d)); row.append(c)
    cuts.append(row); print(k+1,row,[round(math.dist(*c),1) for c in row])
ends={p for r in cuts for c in r for p in c}
def insert(c):            # the cut ends become points of a line
    o=[c[0]]
    for a,b in zip(c,c[1:]):
        s=LineString([a,b])
        for q in sorted((e for e in ends if e not in(a,b) and s.distance(Point(e))<.9),key=lambda e:s.project(Point(e))): o.append(q)
        o.append(b)
    return o
def ins_ring(r): r=insert(list(r)+([] if r[0]==r[-1] else [r[0]])); return r
EX=[g for g in F.geoms] if F.geom_type!='Polygon' else [F]
EX.sort(key=lambda g:-g.area);F=EX[0];EX=EX[1:];print('extra',[(round(g.area),[round(v) for v in g.bounds]) for g in EX])
P2=[Polygon(ins_ring(list(F.exterior.coords)),[ins_ring(list(h.coords)) for h in F.interiors])]
pieces=list(polygonize(unary_union([P2[0].boundary]+[LineString(c) for r in cuts for c in r])))
pieces=[p for p in pieces if P2[0].contains(p.representative_point())]
tun=[]
for r in cuts:
    c=[p for p in pieces if all(p.boundary.buffer(.01).contains(LineString(x)) for x in r)]
    c=sorted(c,key=lambda p:p.area); print('  piece',[round(p.area) for p in c],[round(v) for v in c[0].bounds]); tun.append(c[0])
assert len({id(t) for t in tun})==35
rest=[p for p in pieces if not any(p is t for t in tun)]
rest+=EX
print('rest',len(rest),[round(p.area) for p in rest])
fmt=lambda c:' L'.join(f'{round(x)},{round(y)}' for x,y in c)
pd=lambda p:' '.join('M'+fmt(list(r.coords)[:-1])+' Z' for r in [p.exterior,*p.interiors])
num=max(int(x) for x in re.findall(r'id="(?:wall|floor|ledge)-(\d+)"',src))
out=src
def tag(cls,layer,d,kind,extra=''):
    global num; num+=1; return f'<path id="{kind}-{num}" class="{cls}" data-layer="{layer}"{extra} d="{d}"/>'
old=el['floor-1'][0]
new=old.replace(el['floor-1'][1],' '.join(pd(p) for p in rest))+'\n'+'\n'.join(tag('rm-f-paper','floor-L0',pd(p),'floor') for p in tun)
out=out.replace(old,new)
sides=unary_union([t.boundary.difference(unary_union([LineString(c) for c in r]).buffer(.05)) for t,r in zip(tun,cuts)]).buffer(.4)
for i,(tg,d) in el.items():
    if 'data-layer="walls"' not in tg or 'class="rm-s-wall"' not in tg or 'data-pit' in tg or 'data-hole' in tg or i.startswith('ledge'): continue
    s=sub(d)
    if len(s)!=1: continue
    c,cl=s[0]
    if not LineString(c+[c[0]] if cl else c).buffer(1).intersects(sides): continue
    c=insert(c+[c[0]] if cl else c)
    runs=[]
    for a,b in zip(c,c[1:]):
        k=sides.contains(LineString([a,b]))
        if runs and runs[-1][0]==k: runs[-1][1].append(b)
        else: runs.append((k,[a,b]))
    if cl and len(runs)>1 and runs[0][0]==runs[-1][0]: runs[0]=(runs[0][0],runs.pop()[1]+runs[0][1][1:])
    runs=[r for r in runs if r[0] or LineString(r[1]).length>2]
    if all(not k for k,_ in runs): continue
    solid=[r for r in runs if not r[0]]
    keep=max(solid,key=lambda r:LineString(r[1]).length) if solid else runs[0]
    L=[]
    for r in runs:
        dd='M'+fmt(r[1])+(' Z' if cl and len(runs)==1 else '')
        cls='rm-s-trail' if r[0] else 'rm-s-wall'
        L.append(tg.replace(d,dd).replace('rm-s-wall',cls) if r is keep else tag(cls,'walls',dd,'wall'))
        if LineString(r[1]).length<4: print('short',i,r)
    print(i,'runs',''.join('t' if k else 'W' for k,_ in runs),[round(LineString(x).length) for _,x in runs])
    out=out.replace(tg,'\n'.join(L))
for i in ('floor-6','floor-7','floor-8','floor-9','floor-12'):
    t=el[i][0]; out=out.replace(t,t.replace('rm-f-floor_field','rm-f-paper').replace('data-layer="context"','data-layer="context" data-covered="yes"'))
for g,d in (('temple-east','M1229,1127 L1229,1135'),('temple-south','M1030,1325 L1038,1325')):
    out=re.sub(rf'(<g id="{g}" .*?)\n</g>',lambda m:m[1]+'\n'+tag('rm-s-wall_built','walls',d,'ledge')+'\n</g>',out,count=1,flags=re.S)
for i,a,b in (('floor-4','L947,934 L941,934','L948,931 L940,934'),('wall-59','M941,934','M940,934'),('wall-60','M947,934','M948,931'),
 ('floor-5','L960,1069 L960,1075','L960,1069 L959,1067 L957,1075'),('wall-tb891e.2','M960,1069','M959,1067 L960,1069'),('wall-62','M960,1075','M957,1075')):
    t=re.search(rf'<path id="{re.escape(i)}"[^>]*/>',out)[0]; assert a in t,(i,t); out=out.replace(t,t.replace(a,b))
open('out/drawing.svg','w').write(out)
