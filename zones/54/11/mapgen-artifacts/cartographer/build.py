import json,sys,re,math
sys.path.insert(0,'scratch')
from data import *
import shapely
from shapely.geometry import shape,Polygon,LineString,Point,MultiLineString,box
from shapely.ops import unary_union,linemerge
P=lambda p:Polygon(p).buffer(0)
G=lambda g:list(getattr(g,'geoms',[g])) if not g.is_empty else []
grid=lambda g:shapely.set_precision(shapely.set_precision(g,1),0)
fs=json.load(open('walkable.geojson'))['features']
W=unary_union([shape(f['geometry']).buffer(0.4) for f in fs])
hard=unary_union([P(p) for p in CUT.values()]); legs=unary_union([P(p) for p in LEG.values()]); ships=unary_union([P(p) for p in SHIP.values()])
A=W.difference(unary_union([hard,ships]))
A=unary_union([A,*[P(p) for p in LEG.values()]])           # legs are cut again below, so the shore meets them
A=A.buffer(-3).buffer(3.0).intersection(A)
A=unary_union([g for g in G(A) if g.area>900])
A=unary_union([A,*[P(p) for p in ADD]]).difference(hard)
A=A.buffer(1.2).buffer(-1.2)
near=A.buffer(4).intersection(ships.buffer(4)); A=A.union(near.intersection(A.buffer(4)).buffer(0)).difference(ships)
A=A.buffer(-1).buffer(1)
A=unary_union([Polygon(g.exterior,[i for i in g.interiors if Polygon(i).area>30]) for g in G(A) if g.area>900])
A=grid(A.simplify(1.5)).difference(hard.buffer(-.8))
A=grid(A.difference(legs))
A=unary_union([Polygon(g.exterior,[i for i in g.interiors if Polygon(i).area>30]) for g in G(A) if g.area>500])
exitbox=box(700,680,762,762)
EX=grid(A.intersection(exitbox)); A=grid(A.difference(exitbox))
tun=P(TUNNEL); mouth=[LineString([(1120,948),(1133,948)]),LineString([(1120,972),(1133,972)])]
A=grid(A.difference(tun).difference(unary_union([P(q) for i,q in CHAMBER if q[0]==q[-1]])))
ships=grid(ships)
planks={k:grid(unary_union([P(q) for q in v])) for k,v in PLANK.items()}
K=unary_union(list(planks.values()))
ctx={k:(grid(P(p)).difference(A),c) for k,(p,c) in CTX.items()}
ctx['exit-caedarva']=(EX,None)
C=unary_union([g for g,_ in ctx.values()])
area=[('north-reef',lambda x,y:x<1150 and y<664 and x>1020 and not(y>640 and x<1090)),
 ('northeast-isles',lambda x,y:(x>1155 and y<862)),
 ('northern-tunnels',lambda x,y:y<830 and x<960 or (y<720 and x<1090) or (y<870 and x<960 and x>890)),
 ('western-reef',lambda x,y:x<880 and y<1070),
 ('southwest-tunnels',lambda x,y:(y>1300 and x<770) or (y>1402 and x<900) or (x<765 and 1075<y<1150)),
 ('southeast-reef',lambda x,y:x>1222 and y>1200),
 ('southern-reef',lambda x,y:y>1090),
 ('central-reef',lambda x,y:True)]
AN=lambda g:next(n for n,f in area if f(*g.centroid.coords[0])) if g.length else 'central-reef'
els={n:[] for n,_ in area}; els['coast']=[]
for s in SHIP: els[s]=[]
num={'f':0,'w':0}
def pth(g):
  r=''
  for ring in ([g.exterior,*g.interiors] if g.geom_type=='Polygon' else [g]):
    c=[(round(x),round(y)) for x,y in ring.coords]; closed=c[0]==c[-1]
    r+=('' if not r else ' ')+'M'+' L'.join(f'{x},{y}' for x,y in (c[:-1] if closed else c))+(' Z' if closed else '')
  return r
def floor(a,g,layer,cls,extra=''):
  for q in G(g):
    if q.geom_type!='Polygon' or q.area<3: continue
    num['f']+=1; els[a].insert(num['f'] if 0 else len(els[a]),f'<path id="floor-{num["f"]}" class="{cls}" data-layer="{layer}"{extra} d="{pth(q)}"/>')
used=set()
def wall(a,l,cls='rm-s-wall',id=None,layer='walls',extra=''):
  if id is None or id in used: num['w']+=1; id=f'wall-{num["w"]}'
  used.add(id); els[a].append(f'<path id="{id}" class="{cls}" data-layer="{layer}"{extra} d="{pth(l)}"/>')
def ledge(a,l,cls='rm-s-wall',id=None,extra=''):
  num['l']=num.get('l',0)+1; wall(a,l,cls,f"ledge-{num['l']}",extra=extra)
isl=lambda g:g.area<1700*1 or (g.bounds[0]>1000 and g.bounds[3]<670 and g.bounds[2]<1150)
unre=unary_union([g for g in G(A) if isl(g)])
# floors: the reef in one piece per connected part
for g in G(A): 
  a='western-reef' if g.area>90000 else AN(g)
  if g.area<1700 and g.bounds[1]>1200: a='southern-reef'
  floor(a,g,'floor-L0','rm-f-floor_field')
floor('central-reef',tun,'floor-L0','rm-f-paper')
for s in SHIP:
  floor(s,grid(P(SHIP[s])),'floor-L0','rm-f-floor_built'); floor(s,planks[s].difference(ships),'floor-L0','rm-f-floor_built')
for k,(g,c) in ctx.items(): floor('southeast-reef' if '54-10' in k else 'northern-tunnels' if 'caedarva' in k else 'southern-reef' if k.endswith('54-7') else 'western-reef',g,'context','rm-f-floor_field',f' data-covered="{c}"' if c else '')
# traced lines, to keep their ids
tr=[(m[1],LineString([tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',m[2])])) for m in re.finditer(r'<path id="wall-(t\w+)"[^>]* d="([^"]+)"',open('walls.svg').read())]
tr=[(i,l) for i,l in tr if i not in DROP_IDS]
opening=unary_union([K.buffer(-.4),C.buffer(.8,cap_style='flat').intersection(A.buffer(1.5)),tun.buffer(.5)])
trim=lambda l:l.difference(opening)
rocks=unary_union([P(q) for i,q in CHAMBER if q[0]==q[-1]]).buffer(1)
B=unary_union([g.boundary for g in G(A)]).difference(rocks).difference(ships.buffer(1.6)).difference(unary_union([P(p) for p in LEG.values()]).buffer(1.3)).difference(opening)
B=linemerge(B) if B.geom_type!='LineString' else B
def split(l):
  # one piece per traced line it runs along
  pts=[(round(x),round(y)) for x,y in l.coords]; lab=[]
  for a,b in zip(pts,pts[1:]):
    m=LineString([a,b]).interpolate(.5,normalized=True); d=min(((t.distance(m),i) for i,t in tr),default=(9,None)); lab.append(d[1] if d[0]<4.5 else None)
  runs=[]
  for k,(a,b) in enumerate(zip(pts,pts[1:])):
    if a==b: continue
    if runs and (runs[-1][0]==lab[k]): runs[-1][1].append(b)
    else: runs.append([lab[k],[a,b]])
  # short runs join the one before
  out=[]
  for r in runs:
    L=LineString(r[1]).length
    if out and (L<25 or r[0] is None and L<40): out[-1][1]+=r[1][1:]
    elif out and out[-1][0]==r[0]: out[-1][1]+=r[1][1:]
    elif out and LineString(out[-1][1]).length<25: out[-1]=[r[0],out[-1][1]+r[1][1:]]
    else: out.append(r)
  return out
for l in G(B):
  if l.length<9: continue
  un=unre.buffer(1).contains(l.interpolate(.5,normalized=True))
  if l.is_closed and l.length<140 or un:
    i=min(((t.hausdorff_distance(l),i) for i,t in tr))
    wall(AN(l),l,id=f'wall-{i[1]}' if i[0]<12 else None,extra=' data-unreached="1"' if un else ''); continue
  for i,c in split(l):
    q=LineString(c); wall(AN(q),q,id=f'wall-{i}' if i else None)
for k,p in LEG.items(): wall(AN(P(p)),grid(P(p)).exterior)
for s in SHIP:
  h=P(SHIP[s]).exterior.difference(K.buffer(-.4)); h=linemerge(h) if h.geom_type!='LineString' else h
  for l in G(h): wall(s,l,'rm-s-wall_built')
  for r in RAIL[s]: wall(s,LineString(r),'rm-s-wall_built')
  e=planks[s].boundary.difference(ships.buffer(.4)).difference(A.buffer(.6))
  for l in G(linemerge(e) if e.geom_type!='LineString' else e):
    if l.length>7: wall(s,l,'rm-s-wall_built')
for x in (1120,1133): wall('central-reef',LineString([(x,948),(x,972)]),'rm-s-trail')
for q in CHAMBER: (wall if q[0] else ledge)(AN(LineString(q[1])),LineString(q[1]) if q[1][0]!=q[1][-1] else Polygon(q[1]).exterior,id=q[0],extra=' data-ledge="1"')
for q in JAMB: wall(AN(LineString(q)),LineString(q))
for k,p in COAST.items(): wall('coast',LineString(p),extra=' data-ledge="1"')
def dummy(): pass
import xml.etree.ElementTree as ET
def lines():
  return [LineString([tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',m)]+([tuple(map(float,re.findall(r'[\d.]+,[\d.]+',m)[0].split(',')))] if 'Z' in m else [])) for m in BASE]
BASE=[re.search(r' d="([^"]+)"',e)[1] for v in els.values() for e in v if 'data-layer="walls"' in e and 'data-ledge' not in e]
L=lines(); V=[Point(c) for l in L for c in l.coords]
def fix(e):
  if 'data-ledge' not in e: return e
  d=re.search(r' d="([^"]+)"',e)[1]; p=[tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',d)]
  if 'Z' in d: return e.replace(' data-ledge="1"','')
  for k in (0,-1):
    v=min(V,key=lambda q:q.distance(Point(p[k])))
    if v.distance(Point(p[k]))<=5: p[k]=(v.x,v.y); continue
    q=min((l.interpolate(l.project(Point(p[k]))) for l in L),key=lambda q:q.distance(Point(p[k])))
    if q.distance(Point(p[k]))<=9: p[k]=(q.x,q.y)
  return e.replace(d,pth(LineString(p))).replace(' data-ledge="1"','')
for v in els.values(): v[:]=[fix(e) for e in v]
src=open('drawing.svg').read(); head=src[:src.index('</defs>')+7]
o=head+'\n'
for n,e in els.items():
  if e: o+=f'<g id="{n}" data-name="{n.replace("-"," ").capitalize()}">\n'+'\n'.join(e)+'\n</g>\n'
open('out/drawing.svg','w').write(o+'</svg>\n')
print({n:len(e) for n,e in els.items()},[(round(g.area),[round(v) for v in g.bounds]) for g in G(A)],sum(u.startswith('wall-t') for u in used))
