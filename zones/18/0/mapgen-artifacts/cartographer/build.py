import re
from shapely.geometry import LineString, Polygon
s=open('walls.svg').read()
T={}
for m in re.finditer(r'<path id="([^"]+)"[^>]*? d="([^"]+)"',s):
    T[m[1]]=[tuple(map(float,p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+',m[2])]
def simp(p,closed=True,tol=1.3):
    if closed:
        p=p[:-1] if p[0]==p[-1] else p
        i=max(range(len(p)),key=lambda i:(p[i][0]-p[0][0])**2+(p[i][1]-p[0][1])**2)
        a=list(LineString(p[:i+1]).simplify(tol).coords); b=list(LineString(p[i:]+p[:1]).simplify(tol).coords)
        q=a[:-1]+b[:-1]
    else: q=list(LineString(p).simplify(tol).coords)
    out=[]
    for x,y in q:
        r=(round(x),round(y))
        if not out or out[-1]!=r: out.append(r)
    return out
def d(p,closed=True): return 'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if closed else '')
G={}
def wall(area,id,p,closed=True,cls='rm-s-wall',extra=''):
    G.setdefault(area,[]).append(f'<path id="{id}" data-layer="walls" class="{cls}"{extra} d="{d(p,closed)}"/>')
def floor(area,id,rings,layer='floor-L0'):
    G.setdefault(area,[]).insert(0,f'<path id="{id}" data-layer="{layer}" class="rm-f-floor_field" fill-rule="evenodd" d="{" ".join(d(r) for r in rings)}"/>')
PIT=' data-pit="1"'
# north-west: the neck at door _0ic is a line of its own; joined to the outline
nw=simp(T['wall-t9dfb9']+T['wall-t377bd'])
hole=simp(T['wall-tcaff2'])
wall('north-west','wall-t9dfb9',nw); wall('north-west','wall-tcaff2',hole,extra=PIT)
floor('north-west','floor-1',[nw,hole])
w=simp(T['wall-t9f103']); wall('west','wall-t9f103',w); r=[w]
for t in ('wall-t1e31d','wall-tfb39f','wall-t22197','wall-t9094d'):
    h=simp(T[t]); r.append(h); wall('west',t,h,extra=PIT)
floor('west','floor-2',r)
FIX={(966,1631):(968,1634),(959,1628):(957,1627),(1084,1503):(1082,1501),(1087,1510):(1089,1512)}
o=[FIX.get(q,q) for q in simp(T['wall-tb90a0'])]; i=[FIX.get(q,q) for q in simp(T['wall-tc9ea4'])]
print('eased',[q for q in FIX.values() if q in o+i])
wall('south','wall-tb90a0',o); wall('south','wall-tc9ea4',i); floor('south','floor-3',[o,i])
o=simp(T['wall-t28c85']); wall('south-east','wall-t28c85',o); floor('south-east','floor-4',[o])
# north-east, cut open at the way to the Spire (y 996)
Y=996
P=T['wall-t4f240']; P=P[:-1] if P[0]==P[-1] else P
cut=[k for k,(x,y) in enumerate(P) if Y<y<1060 and 1065<x<1110]
print('spire pts',[P[k] for k in cut],'before',P[cut[0]-1],'after',P[cut[-1]+1])
def at(a,b): 
    t=(Y-a[1])/(b[1]-a[1]); return (round(a[0]+t*(b[0]-a[0])),Y)
A=at(P[cut[0]-1],P[cut[0]]); B=at(P[cut[-1]],P[cut[-1]+1])
line=[B]+P[cut[-1]+1:]+P[:cut[0]]+[A]
ne=simp(line,False)
print(A,B)
wall('north-east','wall-t4f240',ne,False)
loop=simp(T['wall-t500c8']); rnd=simp(T['wall-te7ec8']); sm=simp(T['wall-t4fae3'])
wall('north-east','wall-t500c8',loop); wall('north-east','wall-te7ec8',rnd,extra=PIT); wall('north-east','wall-t4fae3',sm,extra=PIT)
floor('north-east','floor-5',[ne,loop,rnd,sm])
R=[(1099,1008),(1095,1024),(1096,1040),(1101,1056),(1105,1062),(1106,1082),(1112,1091),(1128,1092),(1132,1103),(1168,1103),(1171,1092),(1168,1084),(1177,1073),(1196,1073),(1212,1081),(1212,1098),(1200,1109),(1180,1110),(1172,1117),(1162,1128),(1161,1144),(1167,1154),(1163,1168),(1151,1180),(1138,1202),(1120,1217),(1100,1226),(1097,1244),(1108,1257),(1110,1284),(1103,1295)]
L=[(2176-x,y) for x,y in reversed(R)]
right,left=(A,B) if A[0]>B[0] else (B,A)
floor('spire-of-dem','floor-6',[[right]+R+L+[left]],'context')
def ruin(a,*pts): wall(a,'wall-%d'%(sum('rm-s-wall_built' in e for v in G.values() for e in v)+1),list(pts),False,'rm-s-wall_built')
ruin('north-west',(762,733),(762,764))
ruin('north-west',(806,739),(781,739),(781,759))
ruin('north-west',(806,771),(848,771))
ruin('north-west',(800,700),(800,720))
ruin('north-west',(845,701),(870,701))
ruin('north-west',(918,758),(944,758))
ruin('north-west',(931,758),(931,778))
ruin('north-east',(1513,586),(1513,643))
ruin('north-east',(1482,618),(1513,618))
ruin('north-east',(1466,598),(1495,598))
ruin('north-east',(1449,735),(1449,777),(1472,777))
ruin('south',(851,1613),(851,1648))
ruin('south',(877,1587),(877,1612))
ruin('south',(877,1629),(877,1667))
ruin('south',(915,1655),(935,1655))
def tiny(a,n,x0,y0,x1,y1):
    r=[(x0,y0+3),(x0+3,y0),(x1-2,y0+1),(x1,y1-3),(x1-4,y1),(x0+2,y1-1)]
    wall(a,'wall-%d'%n,r,extra=PIT)
    G[a][0]=G[a][0].replace('"/>',' '+d(r)+'"/>')
tiny('north-west',101,870,748,880,756)
tiny('north-east',102,1356,944,1364,954)
tiny('west',103,720,1100,730,1108)
tiny('west',104,742,1260,752,1268)
G['north-east']=[e.replace('M1449,735 L1449,777 L1472,777','M1449,730 L1449,777 M1444,777 L1482,777') for e in G['north-east']]
def bw(a,n,*q): wall(a,'wall-%d'%n,list(q),False,'rm-s-wall_built')
bw('north-west',16,(829,752),(858,752))
bw('north-east',17,(1408,531),(1408,539)); bw('north-east',18,(1408,549),(1408,557))
bw('north-west',19,(1024,788),(1024,795)); bw('north-west',20,(1024,805),(1024,813))
bw('west',21,(576,1236),(576,1243)); bw('west',22,(576,1253),(576,1260))
N={'north-west':'North-west part','north-east':'North-east part','west':'West part','south':'South part','south-east':'South-east part','spire-of-dem':'Spire of Dem'}
f=open('out/drawing.svg').read()
head=f[:f.index('</defs>')+7]
open('out/drawing.svg','w').write(head+'\n'+'\n'.join(f'<g id="{k}" data-name="{n}">\n'+'\n'.join(G[k])+'\n</g>' for k,n in N.items())+'\n</svg>\n')
for a in G: print(a,[len(re.findall(',',e)) for e in G[a]])
