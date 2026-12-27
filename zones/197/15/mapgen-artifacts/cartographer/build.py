import json,subprocess,re
from shapely.geometry import Polygon,Point,LineString
b=json.load(open('scratch/base.json'))
F=Polygon(b['ext'],b['holes'])
# rock shelf in the east wall of the middle chamber
F=F.difference(Polygon([(1241,1105),(1254,1102),(1256,1117),(1248,1117)])).buffer(-1).buffer(1)
if F.geom_type!='Polygon': F=max(F.geoms,key=lambda g:g.area)
TOL=2
ext=LineString(F.exterior.coords); N=ext.length
from shapely.ops import substring
def at(p): return ext.project(Point(p))
def run(p,q,near):
    """the way along the outline from p to q that passes near `near`"""
    a,c,n=at(p),at(q),at(near)
    def fwd(a,c):
        if a<=c: return list(substring(ext,a,c).coords)
        return list(substring(ext,a,N).coords)+list(substring(ext,0,c).coords)[1:]
    def isin(a,n,c): return (n-a)%N <= (c-a)%N
    co=fwd(a,c) if isin(a,n,c) else fwd(c,a)[::-1]
    co=list(LineString(co).simplify(TOL).coords)
    out=[]
    for x,y in co:
        r=(round(x),round(y))
        if not out or out[-1]!=r: out.append(r)
    return out
runs=[ # id, from, to, passes near
 ('wall-t55d23',(1050,992),(1129,999),(1085,951)),
 ('wall-t4b530',(1129,999),(1392,995),(1223,896)),
 ('wall-t4785e',(1392,995),(1624,980),(1535,1009)),
 ('exitN',(1624,980),(1664,953),(1619,966)),
 ('exitS',(1664,966),(1638,980),(1639,968)),
 ('wall-t0deec',(1638,980),(1431,1069),(1516,1080)),
 ('wall-t0d6e2',(1431,1069),(1241,1312),(1190,1209)),
 ('wall-te821c',(1255,1312),(813,1093),(1167,1283)),
 ('wall-tdcb88',(813,1093),(1063,992),(1000,1071)),
]
R={i:run(p,q,n) for i,p,q,n in runs}
order=[i for i,*_ in runs]
for a,c in zip(order,order[1:]+order[:1]):
    if a in('exitN','wall-t0d6e2','wall-tdcb88'): continue   # open ends
    R[c][0]=R[a][-1]
hole=[(round(x),round(y)) for x,y in LineString(max(F.interiors,key=lambda i:Polygon(i).area).coords).simplify(TOL).coords]; hole[-1]=hole[0]
B={'west-chamber':[('wall-t91f9d',[(833,1095),(842,1096),(845,1101),(851,1104),(854,1112),(851,1117),(839,1117),(835,1113),(838,1107),(832,1099)]),
 ('wall-t883f2',[(822,1128),(828,1127),(835,1130),(836,1135),(829,1138),(827,1142),(822,1141),(820,1133)])],
 'north-chamber':[('wall-t579b9',[(1200,916),(1205,915),(1213,920),(1212,925),(1207,927),(1204,932),(1198,923)])],
 'middle-chamber':[('wall-tc6712',[(1212,1136),(1219,1134),(1221,1130),(1225,1131),(1228,1139),(1226,1145),(1220,1144),(1212,1141)])],
 'south-east-chamber':[('wall-tc00ee',[(1328,1247),(1338,1247),(1344,1245),(1346,1248),(1345,1254),(1351,1260),(1349,1265),(1342,1265),(1338,1261),(1332,1259),(1327,1252)])]}
P=lambda pts,z=False:'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if z else '')
main=[]
for i in order:
    if i.startswith('exit'): continue
    for p in R[i]:
        if not main or main[-1]!=p: main.append(p)
d=P(main,True)+' '+P(hole[:-1],True)+''.join(' '+P(p,True) for v in B.values() for _,p in v)
ctx=[('floor-2',R['exitN']+R['exitS']),
 ('floor-3',[R['wall-t55d23'][0],(1048,1002),(1044,1014),(1046,1024),(1060,1024),(1060,1012),(1061,1002),R['wall-tdcb88'][-1]]),
 ('floor-4',[R['wall-t0d6e2'][-1],(1243,1300),(1245,1290),(1247,1281),(1260,1281),(1261,1289),(1257,1302),R['wall-te821c'][0]])]
# the lip: ends on the nearest corner of each wall
def corner(l,p): return min(l,key=lambda q:(q[0]-p[0])**2+(q[1]-p[1])**2)
e1=corner(R['wall-t4b530'],(1233,1095)); e2=corner(hole,(1239,1104)); print('interiors',[Polygon(i).area for i in F.interiors])
lip=[e1,(1228,1101),(1225,1106),(1228,1110),(1234,1108),e2]
s=open('drawing.svg').read()
g='<g id="nest-tunnels" data-name="Tunnels of the nest">\n'
g+=f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{d}"/>\n'
for i,p in ctx: g+=f'<path id="{i}" class="rm-f-floor_field" data-layer="context"{' data-covered="no"' if i=='floor-2' else ''} d="{P(p,True)}"/>\n'
for i in order:
    if not i.startswith('exit'): g+=f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{P(R[i])}"/>\n'
g+=f'<path id="wall-t33ff5" class="rm-s-wall" data-layer="walls" d="{P(hole[:-1],True)}"/>\n</g>\n'
for k,v in B.items():
    g+=f'<g id="{k}" data-name="{k.replace("-"," ").capitalize()}">\n'
    for i,p in v: g+=f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{P(p,True)}"/>\n'
    if k=='middle-chamber': g+=f'<path id="ledge-1" class="rm-s-wall" data-layer="walls" d="{P(lip)}"/>\n'
    g+='</g>\n'
open('out/drawing.svg','w').write(s.replace('</svg>',g+'</svg>'))
print({k:len(v) for k,v in R.items()},len(hole),lip,R['exitN'],R['exitS'])
print(Polygon(main,[hole]).is_valid,[R[i][0] for i in order],[R[i][-1] for i in order])
