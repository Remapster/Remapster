import re,json
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
p='out/drawing.svg'; s=open(p).read()
def d(i): return re.search(r'<path id="%s"[^>]* d="([^"]*)"'%i,s)[1]
def setd(i,new):
    global s
    m=re.search(r'<path id="%s"[^>]* d="([^"]*)"'%i,s); s=s[:m.start(1)]+new+s[m.end(1):]
def pts(t): return re.findall(r'-?\d+,-?\d+',t)
def close(i,a,b,neck,new,start=None,end=None):
    """full wall crosses the neck; the part from a to b becomes the pale line new.
    start/end: points on the old line put in after a / before b"""
    global s
    P=pts(d(i)); ia=P.index(a); ib=P.index(b); assert ia<ib
    bay=([start] if start else [a])+P[ia+1:ib]+([end] if end else [b])
    full=P[:ia+1]+([start] if start else [])+neck+([end] if end else [])+P[ib:]
    setd(i,'M'+' L'.join(full))
    m=re.search(r'<path id="%s"[^>]*/>'%i,s)
    s=s[:m.end()]+f'\n<path id="{new}" class="rm-s-wall" data-layer="walls" data-unreached="1" d="M{" L".join(bay)}"/>'+s[m.end():]
n=[int(x) for x in re.findall(r'id="wall-(\d+)"',s)]; k=max(n)+1
close('wall-20','935,946','944,958',['939,953'],f'wall-{k}')
close('wall-20','956,976','938,978',['950,981'],f'wall-{k+1}',end='943,983') if '938,978' in d('wall-20') else None
close('wall-21','912,1126','906,1138',['912,1135'],f'wall-{k+2}',start='917,1130')
close('wall-23','1008,1210','994,1202',['1002,1206'],f'wall-{k+3}',end='999,1200')
hook='L1137,1193 L1134,1190 L1135,1184 L1139,1187 L1139,1192 '
assert hook in d('wall-26'); setd('wall-26',d('wall-26').replace(hook,'L1138,1193 '))
setd('wall-8','M1138,1193 L'+d('wall-8')[1:])
h2='L1139,1192 L1139,1187 L1135,1184 L1134,1190 L1137,1193 '
assert h2 in d('floor-5'); setd('floor-5',d('floor-5').replace(h2,'L1138,1193 '))
def ins(a,b,x):
    t=d(F); assert f'{a} L{b}' in t,(a,b); setd(F,t.replace(f'{a} L{b}',f'{a} L{x} L{b}'))
F='floor-1'; ins('938,978','946,986','943,983')
F='floor-3'; ins('922,1134','912,1126','917,1130')
F='floor-4'; ins('1003,1198','994,1202','999,1200')
open(p,'w').write(s)
R=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('reachable.geojson'))['features']])
W=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features']])
for i in ('floor-1','floor-3','floor-4','floor-5'):
    G=Polygon([tuple(map(int,q.split(','))) for q in pts(d(i).split(' Z')[0])]).buffer(0)
    U=(G&W-R.buffer(1)).buffer(-1.5).buffer(1.5)
    for g in getattr(U,'geoms',[U]):
        if g.area>25: print(i,round(g.area),[round(v) for v in g.bounds])
