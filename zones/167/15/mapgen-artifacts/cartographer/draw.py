from shapely.geometry import box, Polygon
from shapely.ops import unary_union
import re
W={}; R={}; fl=[]
def rooms(area,cells):
    for i,(pts,polys) in enumerate(cells):
        R.setdefault(area,[]).append(pts); fl.extend(polys)
def cell_v(x0,x1,n0,n1,yc,yn,ye):   # corridor line yc, neck end yn, far end ye
    return [(n0,yc),(n0,yn),(x0,yn),(x0,ye),(x1,ye),(x1,yn),(n1,yn),(n1,yc)],[box(x0,min(yn,ye),x1,max(yn,ye)),box(n0,min(yc,yn),n1,max(yc,yn))]
def cell_h(y0,y1,n0,n1,xc,xn,xe):
    return [(xc,n0),(xn,n0),(xn,y0),(xe,y0),(xe,y1),(xn,y1),(xn,n1),(xc,n1)],[box(min(xn,xe),y0,max(xn,xe),y1),box(min(xc,xn),n0,max(xc,xn),n1)]
E=[(1104,1130,1110,1123),(1139,1165,1146,1158),(1174,1200,1181,1194)]
Wc=[(848,874,854,867),(883,909,890,902),(918,944,925,938)]
S=[(1040,1066,1046,1059),(1075,1101,1082,1094),(1110,1136,1117,1130)]
rooms('east-cells',[cell_v(*c,819,813,787) for c in E]+[cell_v(*c,845,851,877) for c in E])
rooms('west-cells',[cell_v(*c,947,941,915) for c in Wc]+[cell_v(*c,973,979,1005) for c in Wc])
rooms('south-cells',[cell_h(*c,1011,1005,979) for c in S]+[cell_h(*c,1037,1043,1069) for c in S])
rooms('far-west-cell',[cell_v(755,781,765,772,992,998,1024)])
hall=Polygon([(1011,784),(1037,784),(1037,800),(1043,813),(1043,979),(1037,992),(1037,1216),(1011,1216),(1011,992),(1005,979),(1005,813),(1011,800)])
fl+= [hall,box(1043,819,1280,845),box(755,947,1005,973),box(755,973,781,992),box(659,954,755,966),box(634,947,659,973)]
floor=unary_union(fl); assert floor.geom_type=='Polygon' and not floor.interiors
def runs(axis,fixed,a,b,gaps):
    out=[];p=a
    for g0,g1 in gaps: out.append((p,g0)); p=g1
    out.append((p,b))
    return [[(q,fixed),(r,fixed)] if axis=='h' else [(fixed,q),(fixed,r)] for q,r in out]
g=lambda L:[(c[2],c[3]) for c in L]
# traced id, points (None: a line of our own)
nr=runs('h',819,1043,1280,g(E)); sr=runs('h',845,1043,1280,g(E))
wn=runs('h',947,755,1005,g(Wc)); ws=runs('h',973,781,1005,g(Wc))
sl=runs('v',1011,992,1216,g(S)); se=runs('v',1037,992,1216,g(S))
W['main-hall']=[
 ('wall-te9dbd',[wn[-1][0],(1005,947),(1005,813),(1011,800),(1011,784)]),
 ('wall-td3508',[nr[0][1],(1043,819),(1043,813),(1037,800),(1037,784)]),
 ('wall-t63b5b',[sr[0][1],(1043,845),(1043,979),(1037,992),se[0][1]]),
 ('wall-t602a6',[ws[-1][0],(1005,973),(1005,979),(1011,992),sl[0][1]]),
]
W['east-corridor']=[('wall-tb9483',[nr[-1][0],(1280,819),(1280,845),sr[-1][0]]),*[(None,r) for r in nr[1:-1]+sr[1:-1]],
 (None,[(1072,819),(1072,826)]),(None,[(1072,845),(1072,838)])]
W['west-corridor']=[('wall-te1619',[ws[0][1],(781,973),(781,992),(772,992)]),(None,[wn[0][1],(755,947),(755,956)]),(None,[(755,963),(755,992),(765,992)]),
 *[(None,r) for r in wn[1:-1]+ws[1:-1]],(None,[(977,947),(977,953)]),(None,[(977,973),(977,966)])]
W['south-corridor']=[('wall-te4e24',[sl[-1][0],(1011,1216),(1037,1216),se[-1][0]]),*[(None,r) for r in sl[1:-1]+se[1:-1]],
 (None,[(1011,1007),(1017,1007)]),(None,[(1037,1007),(1030,1007)])]
W['trap-door-stairs']=[('wall-td7898',[(659,954),(755,954)]),('wall-t7cb62',[(659,966),(755,966)])]
W['trap-door-room']=[('wall-t6aa59',[(659,963),(659,973),(634,973),(634,947),(659,947),(659,956)])]
names={'north-stairway':'North Stairway','main-hall':'Main Hall','east-corridor':'East Corridor','west-corridor':'West Corridor','south-corridor':'South Corridor','trap-door-stairs':'Stairs to the Trap Door Room','trap-door-room':'Trap Door Room','east-cells':'East Cells','west-cells':'West Cells','south-cells':'South Cells','far-west-cell':'Far West Cell'}
d=lambda p,z=False:'M'+' L'.join(f'{int(x)},{int(y)}' for x,y in p)+(' Z' if z else '')
import itertools; rn=itertools.count(101)
out=[];n=0
for a,nm in names.items():
    out.append(f'<g id="{a}" data-name="{nm}">')
    if a=='north-stairway': out.append('<path id="floor-2" class="rm-f-floor_built" data-layer="context" data-covered="no" d="M1011,752 L1037,752 L1037,784 L1011,784 Z"/>')
    if a=='main-hall': out.append(f'<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" d="{d(list(floor.simplify(0).exterior.coords)[:-1],True)}"/>')
    for i,p in W.get(a,[]):
        if not i: n+=1; i=f'wall-{n}'
        out.append(f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{d(p)}"/>')
    for k,p in enumerate(R.get(a,[]),1): out.append(f'<path id="floor-{next(rn)}" class="rm-s-room" data-layer="interiors" d="{d(p)}"/>')
    out.append('</g>')
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(out)+'\n</svg>'))
