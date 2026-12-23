import math,re
from shapely.geometry import Polygon,box
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
W='rm-s-wall_built';F='rm-f-floor_built'
def d(pts,z=False): return 'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if z else '')
def poly(g):
    out=[]
    for p in getattr(g,'geoms',[g]):
        p=orient(p)
        for r in [p.exterior,*p.interiors]:
            out.append(d([(round(x),round(y)) for x,y in r.simplify(0).coords[:-1]],True))
    return ' '.join(out)
G={}
def wall(a,*pts): G.setdefault(a,([],[]))[1].append(d(pts))
def raw(a,s): G.setdefault(a,([],[]))[1].append(s)
def floor(a,s): G.setdefault(a,([],[]))[0].append(s)
S=52
# one side of a room: side n/e/s/w, gap (lo,hi), or None
def room(a,x0,y0,x1,y1,gaps):
    # walk clockwise from the top left corner and split at the gaps
    lines=[[(x0,y0)]]
    for side,p0,p1 in(('n',(x0,y0),(x1,y0)),('e',(x1,y0),(x1,y1)),('s',(x1,y1),(x0,y1)),('w',(x0,y1),(x0,y0))):
        g=sorted(gaps.get(side,[]))
        if side in 'sw': g=[(b,c) for c,b in g][::-1]
        for lo,hi in g:
            f=(lambda v:(v,p0[1])) if side in 'ns' else (lambda v:(p0[0],v))
            lines[-1].append(f(lo)); lines.append([f(hi)])
        lines[-1].append(p1)
    if len(lines)>1: lines[0]=lines.pop()+lines[0][1:]
    for l in lines: G.setdefault(a,([],[]))[1].append(d(l))
R={ 'west-rooms':dict(A=(838,966,890,1018),B=(903,966,954,1018),C=(838,1030,890,1082),D=(903,1030,954,1082)),
 'north-rooms':dict(A=(966,838,1018,890),B=(1030,838,1082,890),C=(966,902,1018,954),D=(1030,902,1082,954)),
 'east-rooms':dict(A=(1094,966,1146,1018),B=(1158,966,1210,1018),C=(1094,1030,1146,1082),D=(1158,1030,1210,1082)),
 'south-rooms':dict(A=(966,1094,1018,1146),B=(1030,1094,1082,1146),C=(966,1158,1018,1210),D=(1030,1158,1082,1210))}
gaps={k:{r:{} for r in 'ABCD'} for k in R}
al={k:[] for k in R}
def g(k,r,s,lo,hi): gaps[k][r].setdefault(s,[]).append((lo,hi))
def alcove(k,own,other):   # a niche of `own`, 26 wide, with a 10 px doorway in the wall of `other`
    a,b=R[k][own],R[k][other]
    if a[0]==b[0]:
        m=992+(a[0]-966) if a[0]!=838 else 864
        s,t,y0,y1=('s','n',a[3],b[1]) if a[1]<b[1] else ('n','s',a[1],b[3])
        g(k,own,s,m-13,m+13); g(k,other,t,m-5,m+5)
        for x in(m-13,m+13): wall(k,(x,y0),(x,y1))
        al[k].append(box(m-13,min(y0,y1),m+13,max(y0,y1)))
    else:
        m=a[1]+26
        s,t,x0,x1=('e','w',a[2],b[0]) if a[0]<b[0] else ('w','e',a[0],b[2])
        g(k,own,s,m-13,m+13); g(k,other,t,m-5,m+5)
        for y in(m-13,m+13): wall(k,(x0,y),(x1,y))
        al[k].append(box(min(x0,x1),m-13,max(x0,x1),m+13))
for k,p in {'west-rooms':['AC','DC'],'north-rooms':['AB','AC','DC','DB'],'east-rooms':['BA','CA','BD','CD'],'south-rooms':['AB','AC','DB','DC']}.items():
    for o,t in p: alcove(k,o,t)
k='west-rooms'
g(k,'A','w',979,1005);g(k,'A','e',979,1005);g(k,'B','w',979,1005)
wall(k,(890,979),(903,979));wall(k,(890,1005),(903,1005));al[k].append(box(890,979,903,1005))
g(k,'B','e',987,997);g(k,'D','e',1051,1061)
g('north-rooms','D','s',1051,1061);g('east-rooms','C','w',1051,1061);g('south-rooms','A','n',987,997)
pit={'north-rooms':(979,915,1005,941),'east-rooms':(1107,979,1133,1005),'south-rooms':(1043,1107,1069,1133)}
for k in R:
    for r in 'ABCD': room(k,*R[k][r],gaps[k][r])
    u=unary_union([box(*v) for v in R[k].values()]+al[k])
    if k in pit:
        p=pit[k];u=u.difference(box(*p));raw(k,d([(p[0],p[1]),(p[2],p[1]),(p[2],p[3]),(p[0],p[3])],True))
    floor(k,poly(u))
c='entrance-corridor'
wall(c,(838,979),(755,979),(755,1232));wall(c,(838,1005),(781,1005),(781,1232))
floor(c,d([(755,979),(838,979),(838,1005),(781,1005),(781,1232),(755,1232)],True))
h='round-hall';A='A58,58 0 0'
shaft1='A44,44 0 0'
raw(h,'M954,980 L973,980 L982,984 '+A+',1 1043,969 L1043,954')
raw(h,'M1069,954 L1069,972 L1064,982 '+A+',1 1079,1042 L1082,1043 L1094,1043')
raw(h,'M1094,1069 L1082,1069 L1066,1064 '+A+',1 1009,1080 L1005,1084 L1005,1094')
raw(h,'M979,1094 L980,1075 L983,1065 L973,1069 L954,1069')
raw(h,'M954,1043 L965,1043 L968,1038 '+A+',1 968,1010 L966,1005 L954,1005')
e1=[('968,1010'),'L977,1010 Q988,1009 991,995 A44,44 0 0,1 1064,1042 Q1054,1051 1066,1064']
e2=[('968,1038'),'L977,1037 Q988,1037 990,1050 L998,1058 Q1011,1059 1011,1072 L1009,1080']
raw(h,'M'+' '.join(e1));raw(h,'M'+' '.join(e2))
floor(h,'M954,980 L973,980 L982,984 A58,58 0 0,1 1043,969 L1043,954 L1069,954 L1069,972 L1064,982 A58,58 0 0,1 1079,1042 L1082,1043 L1094,1043 L1094,1069 L1082,1069 L1066,1064 Q1054,1051 1064,1042 A44,44 0 0,0 991,995 Q988,1009 977,1010 L968,1010 L966,1005 L954,1005 Z')
floor(h,'M954,1043 L965,1043 '+'L'+' '.join(e2)+' L1005,1084 L1005,1094 L979,1094 L980,1075 L983,1065 L973,1069 L954,1069 Z')
src=open('drawing.svg').read();n=w=0;o=''
names={c:'Entrance Corridor','west-rooms':'West Rooms','north-rooms':'North Rooms',h:'Round Hall','east-rooms':'East Rooms','south-rooms':'South Rooms'}
for a,nm in names.items():
    o+=f'<g id="{a}" data-name="{nm}">\n'
    for s in G[a][0]: n+=1;o+=f'<path id="floor-{n}" class="{F}" data-layer="floor-L0" d="{s}"/>\n'
    if a==c: n+=1;o+=f'<path id="floor-{n}" class="{F}" data-layer="context" d="M755,1232 L781,1232 L781,1293 L755,1293 Z"/>\n'
    for s in G[a][1]: w+=1;o+=f'<path id="wall-{w}" class="{W}" data-layer="walls" d="{s}"/>\n'
    o+='</g>\n'
open('out/drawing.svg','w').write(src.replace('</svg>',o+'</svg>'))
