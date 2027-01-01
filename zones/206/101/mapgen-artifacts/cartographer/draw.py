import re,math
from shapely.geometry import Polygon,LineString,Point,box,MultiLineString
from shapely.ops import unary_union,linemerge
C=(1088,1004)
def P(a,dx,r):
    a=math.radians(a);return (round(C[0]+r*math.sin(a)+dx*math.cos(a)),round(C[1]-r*math.cos(a)+dx*math.sin(a)))
def gon(R): return Polygon([P(7.5+15*i,0,R) for i in range(24)])
traced={}
for m in re.finditer(r'<path id="([^"]+)"[^>]* d="([^"]+)"',open('walls.svg').read()):
    n=[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',m[2])]
    if len(n)>1: traced[m[1]]=LineString(n)
used=set(); out={}
def pts(g): return [(round(x),round(y)) for x,y in g.coords]
def dstr(p,z=False): return 'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if z else '')
def add(area,layer,line,ledge=False,close=False):
    p=pts(line); q=[p[0]]
    for a in p[1:]:
        if a!=q[-1]:q.append(a)
    if len(q)<2:return
    L=LineString(q);buf=L.buffer(5);best=None
    for i,t in traced.items():
        if i in used:continue
        c=t.intersection(buf).length
        if c>.55*t.length and c>12 and (best is None or c>best[0]):best=(c,i)
    if best: id=best[1];used.add(id)
    else: id='auto'
    if ledge:id=id.replace('wall-','ledge-')
    if id=='auto':
        add.n+=1; id=('ledge-' if ledge else 'wall-')+str(add.n)
    if close:q=q[:-1]
    out.setdefault(area,[]).append(f'<path id="{id}" class="rm-s-wall_built" data-layer="{layer}" d="{dstr(q,close)}"/>')
add.n=0
def floor(area,layer,g,extra=''):
    gs=g.geoms if hasattr(g,'geoms') else [g]
    for h in gs:
        if h.area<20:continue
        floor.n+=1
        d=' '.join(dstr(pts(r)[:-1],True) for r in [h.exterior,*h.interiors])
        out.setdefault(area,[]).insert(0,f'<path id="floor-{floor.n}" class="rm-f-floor_built" fill-rule="evenodd" data-layer="{layer}" d="{d}"{extra}/>')
floor.n=0
def lines(g): 
    if g.geom_type=='LineString':return [g]
    g=[x for x in getattr(g,'geoms',[]) if x.geom_type=='LineString' and x.length>.5]
    if not g:return []
    m=linemerge(MultiLineString(g));return [m] if m.geom_type=='LineString' else list(m.geoms)
OUT=gon(459);RIM=gon(170)
inner=[];outer=[]
def side(a,s): return [P(a,s*x,r) for x,r in [(-36,411),(-35,352),(-24,170),(-24,129),(-20,123),(-16,123),(-13,130)]]
for k in range(6):
    a=60*k
    inner.append(Polygon(side(a,1)+side(a,-1)[::-1]))
    outer.append(Polygon([P(a,-47,455),P(a,-44,424),P(a,44,424),P(a,47,455)]))
piers=unary_union(inner+outer)
north=box(1075,860,1101,880)
arena=RIM.difference(unary_union(inner))
arena=max(arena.geoms,key=lambda g:g.area) if hasattr(arena,'geoms') else arena
# blind corridors
corr=[];mouth=[]
for k in range(6):
    a=30+60*k
    if k!=3: corr.append(Polygon([P(a,-13,506),P(a,-13,450),P(a,13,450),P(a,13,506)]))
sw=[(871,1404),(837,1465),(724,1465),(724,1439),(822,1439),(850,1392)]
swp=Polygon([(880,1388)]+sw+[(859,1377)])
stands=unary_union([OUT]+corr+[swp]).buffer(0)
L1=stands.difference(unary_union([piers,arena]))
# lower level
nch=[(1075,513),(1075,516),(1071,516),(1050,504),(1053,498),(1062,484),(1060,479),(1046,481),(1036,479),(1036,451),(1050,427),(1074,413),(1081,418),(1084,431),(1088,434)]
nch=nch+[(2176-x,y) for x,y in nch[::-1]][1:]
wch=[(989,599),(980,574),(955,560),(927,560),(903,574),(889,598),(889,626),(903,650),(927,664),(955,664),(980,650),(989,625)]
ech=[(2176-x,y) for x,y in wch]
low=unary_union([Polygon(nch),Polygon(wch),Polygon(ech),box(1075,510,1101,874),box(985,599,1191,625)])
L0=unary_union([arena,low])
A='arena';S='stands';U='chambers'
floor(A,'floor-L0',L0); floor(S,'floor-L1',L1)
floor('fei-yin-corridor','context',Polygon([(724,1439),(724,1465),(680,1465),(680,1439)]))
# stands walls
b=stands.boundary
cutx=LineString([(724,1439),(724,1465)]).buffer(.4)
for l in lines(b.difference(cutx)): add(S,'walls',l)
for p in outer:
    for l in lines(p.boundary.difference(b.buffer(1))): add(S,'walls',l)
gate=LineString([(1075,874),(1101,874)]).buffer(1.2)
for i,p in enumerate(inner):
    add(S,'walls',p.exterior,close=True) if i else [add(S,'walls',l) for l in lines(p.boundary.difference(gate))]
# rim
for l in lines(RIM.boundary.difference(unary_union(inner))): add(A,'walls',l)
# lower walls
hid=OUT
lb=low.boundary.difference(box(1070,872,1106,880))
for l in lines(lb.difference(hid)): add(U,'walls',l)
for l in lines(lb.intersection(hid)): add(U,'walls-hidden',l)
# edges of the walks in the stands, open at the stair in the middle of each sector
def edge(R,skip=()):
    g=gon(R).boundary.difference(piers)
    for k in range(6):
        if k in skip: continue
        a=30+60*k
        g=g.difference(Polygon([P(a,-8,R-15),P(a,-8,R+15),P(a,8,R+15),P(a,8,R-15)]))
    return g
E3=edge(402,(3,))
w=(803,1362)
# unseen wall: the edge turns to the outer wall west of the mouth
sect=Polygon([C,P(210,0,600),P(225,0,600),P(258,0,600)])
ring=[]
for l in lines(E3): ring.append(l)
for l in ring: add(S,'walls',l,ledge=True)
add(S,'walls',LineString([(844,1323),(830,1340),(820,1353),(803,1362)]),ledge=True)
for R in (319,288):
    for l in lines(edge(R)): add(S,'walls',l,ledge=True)
fix=1
svg=open('out/drawing.svg').read()
head=svg[:svg.index('</defs>')+7]
names={A:'Arena',U:'Corridor and Chambers',S:'Stands','fei-yin-corridor':"Corridor to Fei'Yin"}
open('out/drawing.svg','w').write(head+'\n'+'\n'.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(out[k]).replace("wall-tee05e","wall-tb0e7b")+'\n</g>' for k in (A,U,S,'fei-yin-corridor'))+'\n</svg>\n')
