import re,sys
sys.path.insert(0,'scratch')
import numpy as np
from ext import *
from shapely.geometry import Polygon,LineString
m=N.binary_closing(np.pad(al,8),iterations=3)[8:-8,8:-8]
g=max(getattr(poly(m),'geoms',[poly(m)]),key=lambda p:p.area)
rings=[g.exterior]+[r for r in g.interiors if Polygon(r).area>100]
def simp(r):
    c=[(round(x),round(y)) for x,y in r.simplify(1.3).coords][:-1]
    o=[]
    for p in c:
        if not o or p!=o[-1]: o.append(p)
    return o
# passages: the two corners at each cut, and the way beyond
P={'_1ug':([(768,986),(768,998)],(-34,0)),'_1uv':([(1024,666),(1024,678)],(34,0)),'_1uu':([(960,730),(960,742)],(-34,0)),
   '_1uc':([(922,1216),(934,1216)],(0,34)),'_1ue':([(1088,1242),(1088,1254)],(34,0)),'_1ui':([(1280,922),(1280,934)],(34,0))}
R=[simp(r) for r in rings]
R=[[p for p in r if not(1091<=p[0]<=1096 and 978<=p[1]<=982)] for r in R]
corner={}
for k,(cs,_) in P.items():
    for c in cs:
        i=min(range(len(R[0])),key=lambda i:(R[0][i][0]-c[0])**2+(R[0][i][1]-c[1])**2)
        d=R[0][i]; assert abs(d[0]-c[0])+abs(d[1]-c[1])<5,(k,c,d)
        R[0][i]=c; corner[c]=k
def area(a,b):
    x,y=(a[0]+b[0])/2,(a[1]+b[1])/2
    if 908<=x<=1074 and 846<=y<=954: return 'north-hall'
    if 782<=x<=946 and 1043<=y<=1146: return 'south-west-hall'
    if 1036<=x<=1197 and (980<=y<=1082 or (y>=910 and x>=1101)): return 'east-hall'
    return 'tunnels'
W=[]
for r in R:
    n=len(r); seg=[(r[i],r[(i+1)%n]) for i in range(n)]
    lab=[None if a in corner and corner.get(b)==corner[a] else area(a,b) for a,b in seg]
    s=next(i for i in range(n) if lab[i]!=lab[i-1])
    cur=None
    for j in range(n):
        i=(s+j)%n
        if lab[i] is None: cur=None; continue
        if cur and cur[0]==lab[i]: cur[1].append(seg[i][1])
        else: cur=(lab[i],[*seg[i]]); W.append(cur)
# ledges, measured in the north hall; the other halls repeat its pattern
NW=[(954,864),(941,862),(937,871),(932,876),(924,877),(926,887),(928,892)]
nw=[(954,864),(948,868),(947,880),(943,884),(931,883),(926,887)]
SWs=[(928,892),(928,902),(926,907),(926,914),(935,919),(940,925),(940,932),(951,929),(963,928),(972,918),(980,917),(994,911)]
sws=[(928,902),(933,909),(944,909),(948,914),(947,925),(951,929)]
NE=[(1031,863),(1035,860),(1044,860),(1044,868),(1049,873),(1058,878),(1058,886),(1056,891)]
ne=[(1031,863),(1036,866),(1038,880),(1041,883),(1050,882),(1056,891)]
SE=[(1056,901),(1060,908),(1060,915),(1052,916),(1047,921),(1042,930),(1031,929),(1014,929),(1007,923),(999,919),(984,925)]
se=[(1056,901),(1054,909),(1042,908),(1037,912),(1037,923),(1031,929)]
ns=lambda l,f:[f(*p) for p in l]
sh=lambda dx,dy:(lambda x,y:(x+dx,y+dy))
north=[[(985,857),(976,863)]+NW+SWs[1:],nw,sws,[(1001,857),(1012,861),(1020,864)]+NE+SE,ne,se]
mir=lambda x,y:(1856-x,y+192)
a,b,c=sh(128,128),sh(192,64),sh(128,64)
east=[ns(SWs[::-1],a)+ns(NW[::-1],a)[1:]+[(1101,991),(1115,998),(1121,998),(1126,992),(1126,982),(1119,974),(1120,966),(1120,956)]+ns(NW[::-1],b)[1:]+ns(NE,c)+[(1184,972),(1191,985)],
 ns(nw,a),ns(sws,a),ns(nw,b),ns(ne,c),ns(se,a),[(1192,999),(1188,1011),(1184,1018)]+ns(SE,a)]
L={'north-hall':north,'south-west-hall':[ns(l,mir) for l in north],'east-hall':east}
L['east-hall'].append([(1091,992),(1101,1001),(1108,1003),(1113,1008),(1121,1011),(1128,1007),(1131,1000),(1139,992),(1139,984),(1135,978)])
L['tunnels']=[[(875,1004),(869,1001),(861,1000)],[(939,981),(937,987),(935,995)],[(1003,1068),(997,1065),(989,1063)],
 [(1003,1172),(1001,1178),(999,1187)],[(916,1195),(919,1188),(921,1180)],[(1043,1235),(1047,1242),(1049,1251)]]
# footbridges: plank box, then the gully's two sides under it (edge of the hall side, cliff)
BR={'NW':[((940,857,953,862),[(941,862),(942,854)],[(954,864),(949,855)]),((919,873,924,886),[(924,877),(915,877)],[(926,887),(924,884),(916,883)])],
 'SW':[((921,903,926,916),[(926,914),(918,914)],[(926,907),(918,908)]),((937,932,950,937),[(940,932),(940,941)],[(951,929),(949,932),(947,940)])],
 'NE':[((1034,855,1047,860),[(1044,860),(1044,851)],[(1035,860),(1037,852)]),((1058,876,1063,889),[(1058,878),(1067,879)],[(1058,886),(1066,885)])],
 'SE':[((1060,906,1065,919),[(1060,915),(1069,915)],[(1060,908),(1068,909)]),((1031,930,1044,935),[(1042,930),(1042,938)],[(1031,929),(1034,930),(1036,938)])]}
idn=lambda x,y:(x,y)
BA=[('north-hall',idn,k) for k in BR]+[('south-west-hall',mir,k) for k in BR]+[('east-hall',f_,k) for f_,k in ((a,'NW'),(a,'SW'),(a,'SE'),(b,'NW'),(c,'NE'))]
bridges=[]; gaps=set()
for ar,t,k in BA:
    for (x0,y0,x1,y1),u,v in BR[k]:
        q=ns([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],t); u,v=ns(u,t),ns(v,t)
        fl=Polygon(R[0],R[1:])
        def fit(w):
            (x0_,y0_),(x1_,y1_)=w[-2:]; d_=((x1_-x0_)**2+(y1_-y0_)**2)**.5
            e=LineString([w[-2],(x1_+(x1_-x0_)*8/d_,y1_+(y1_-y0_)*8/d_)]).intersection(fl)
            e=min(getattr(e,'geoms',[e]),key=lambda g_:g_.distance(__import__('shapely').Point(w[-2])))
            return w[:-1]+[tuple(round(z) for z in e.coords[-1])]
        u,v=fit(u),fit(v)
        bridges.append((ar,q,u,v)); gaps.add(frozenset((u[0],v[0])))
extra=[]; nb=0
for ar,ls in L.items():
    for i_,l in enumerate(ls):
        parts=[[l[0]]]
        for p,q in zip(l,l[1:]):
            if frozenset((p,q)) in gaps: nb+=1; parts.append([q])
            else: parts[-1].append(q)
        ls[i_]=parts[0]; extra+=[(ar,z) for z in parts[1:]]
assert nb==26 and len(bridges)==26,(nb,len(bridges))
if len(sys.argv)>1: exec(open(sys.argv[1]).read())
f=lambda l,z='':'M'+' L'.join(f'{x},{y}' for x,y in l)+z
G={k:[] for k in ('tunnels','north-hall','south-west-hall','east-hall')}
names={'tunnels':'Tunnels','north-hall':'North Hall','south-west-hall':'South-west Hall','east-hall':'East Hall'}
G['tunnels'].append(f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{" ".join(f(r," Z") for r in R)}"/>')
for i,(k,(cs,(dx,dy))) in enumerate(P.items(),1):
    q=cs+[(cs[1][0]+dx,cs[1][1]+dy),(cs[0][0]+dx,cs[0][1]+dy)]
    G['tunnels'].append(f'<path id="floor-{i+1}" class="rm-f-floor_field" data-layer="context" d="{f(q," Z")}"/>')
for i,(ar,l) in enumerate(W,1): G[ar].append(f'<path id="wall-{i}" class="rm-s-wall" data-layer="walls" d="{f(l)}"/>')
i=0
for ar,ls in L.items():
    for l in ls: i+=1; G[ar].append(f'<path id="ledge-{i}" class="rm-s-wall" data-layer="walls" d="{f(l)}"/>')
for ar,l in extra: i+=1; G[ar].append(f'<path id="ledge-{i}" class="rm-s-wall" data-layer="walls" d="{f(l)}"/>')
for n_,(ar,q,u,v) in enumerate(bridges):
    G[ar].append(f'<path id="floor-{8+n_}" class="rm-f-floor_built" data-layer="floor-L1" d="{f(q," Z")}"/>')
    for w in (u,v): i+=1; G[ar].append(f'<path id="ledge-{i}" class="rm-s-wall" data-layer="walls-hidden" d="{f(w)}"/>')
s=open('drawing.svg').read()
s=s[:s.index('<g id=')]+'</svg>' if '<g id=' in s else s
body=''.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(v)+'\n</g>\n' for k,v in G.items())
open('out/drawing.svg','w').write(s.replace('</svg>',body+'</svg>'))
print(len(W),'walls',i,'ledges')
