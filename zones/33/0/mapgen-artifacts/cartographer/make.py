import pickle,re,math,numpy as np
from shapely.geometry import box,Polygon,LineString,Point,MultiLineString
from shapely.ops import unary_union,split,linemerge,polygonize
from scipy import ndimage as N
sea,_=pickle.load(open('scratch/sea.pkl','rb'))
g=N.gaussian_filter(sea.astype(float),1.6)>.5
rects=[]
for y in range(790,3560):
  r=np.flatnonzero(np.diff(np.r_[0,g[y].astype(int),0]))
  rects+=[box(a/2,y/2,b/2,y/2+.5) for a,b in zip(r[::2],r[1::2])]
S=unary_union(rects)
S=max(S.geoms,key=lambda p:p.area) if S.geom_type!='Polygon' else S
def ring(r):
  p=LineString(r.coords).simplify(1.3).coords
  q=[]
  for x,y in p:
    v=(round(x),round(y))
    if not q or q[-1]!=v:q.append(v)
  return q
S=Polygon(ring(S.exterior),[ring(i) for i in S.interiors if Polygon(i).area>25])
print('valid',S.is_valid,len(S.interiors)); S=S.buffer(0)
rnd=lambda c:[(round(x),round(y)) for x,y in c]
# way out to the north ends at the zone line y=510; context goes on to 446
cuts=[[(848,786),(806,818)],[(1200,786),(1242,818)],[(688,1160),(706,1230)],[(1354,1160),(1342,1230)],[(985,1440),(1065,1440)],[(1000,510),(1050,510)],[(980,446),(1070,446)]]
P=S
cl=[LineString(c) for c in cuts]
pieces=list(polygonize(unary_union([P.boundary]+cl)))
pieces=[p for p in pieces if P.contains(p.representative_point())]
def at(x,y):return next(p for p in pieces if p.contains(Point(x,y)))
basin=at(1024,1088);neck=at(1024,480);north=at(1024,350) if 0 else None
main=[p for p in pieces if p.area>300 and p is not basin and p is not neck and p.representative_point().y>450]
print('floor',[(round(p.area),[round(v) for v in p.bounds]) for p in main]); 
for p in pieces:
  if p.area<=300: print('small',p.bounds,p.area)
def path(p):
  f=lambda c:'M'+' L'.join('%d,%d'%q for q in rnd(c)[:-1])+' Z'
  return ' '.join([f(p.exterior.coords)]+[f(i.coords) for i in p.interiors])
areas={k:[] for k in ['north-sea','east-sea','south-sea','west-sea','inner-sea','causeway','shrines']}
names={'north-sea':'Northern shallows','east-sea':'Eastern shallows','south-sea':'Southern shallows','west-sea':'Western shallows','inner-sea':'Shore round the Celestial Capital','causeway':'Causeway','shrines':'Shrines'}
def sector(x,y):
  dx,dy=x-1024,y-1088
  if abs(dx)>abs(dy):return 'east-sea' if dx>0 else 'west-sea'
  return 'south-sea' if dy>0 else 'north-sea'
fn=wn=0
def floor(a,d,l='floor-L0',c='rm-f-floor_field'):
  global fn;fn+=1;areas[a].insert(0,f'<path id="floor-{fn}" class="{c}" data-layer="{l}" d="{d}"/>')
def wall(a,pts,c='rm-s-wall',closed=False):
  global wn;wn+=1
  areas[a].append(f'<path id="wall-{wn}" class="{c}" data-layer="walls" d="M'+' L'.join('%d,%d'%q for q in pts)+(' Z' if closed else '')+'"/>')
for p in main:
  c=p.representative_point();floor(sector(c.x,c.y),path(p))
floor('north-sea',path(neck),'context')
# shore lines: the floor's and basin's edges without the cuts
cutbuf=unary_union([c.buffer(1.1) for c in cl])
def shore(poly):
  for r in [poly.exterior,*poly.interiors]:
    co=rnd(r.coords)
    segs=[]; cur=[]
    def isc(a,b):return any(k.distance(Point(a))<1 and k.distance(Point(b))<1 for k in cl)
    flag=[isc(a,b) for a,b in zip(co,co[1:])]
    if not any(flag): yield co[:-1],True;continue
    k=flag.index(True)
    seq=co[:-1][k+1:]+co[:-1][:k+1]; fl=flag[k+1:]+flag[:k+1]
    cur=[seq[0]]
    for i,f in enumerate(fl):
      if f:
        if len(cur)>1:yield cur,False
        cur=[seq[(i+1)%len(seq)]]
      else:cur.append(seq[(i+1)%len(seq)])
for p in main:
  for co,cz in shore(p):
    if cz: 
      c=Polygon(co).centroid;wall(sector(c.x,c.y),co,closed=True)
    else:
      cur=[co[0]];s=sector(*co[0]);n=0
      for q in co[1:]:
        cur.append(q);t=sector(*q);n=n+1 if t!=s else 0
        if n>=12: wall(s,cur);cur=[q];s=t;n=0
      if len(cur)>1:wall(s,cur)
for co,cz in shore(basin):wall('inner-sea',co,closed=cz)
# causeway
L=[(1020,1526),(1020,1468),(1016,1461),(1016,1451),(1020,1444),(1020,1440)]
R=[(2048-x,y) for x,y in L]
D=lambda c:'M'+' L'.join('%d,%d'%q for q in c)+' Z'
floor('causeway',D(L+R[::-1]),'floor-L1','rm-f-floor_built')
floor('causeway',D([(1020,1440),(1028,1440),(1028,1372),(1020,1372)]),'context','rm-f-floor_built')
wall('causeway',L,'rm-s-wall_built');wall('causeway',R,'rm-s-wall_built')
for (fx,fy),(bx,by) in [((1024,1637),(1024,1689)),((711,657),(681,613)),((1337,657),(1367,613)),((519,1253),(468,1268)),((1529,1253),(1580,1268))]:
  l=math.hypot(bx-fx,by-fy);ux,uy=(bx-fx)/l,(by-fy)/l
  T=[(11,4),(32,4),(35,7),(47,7),(l,5),(l,-5),(47,-7),(35,-7),(32,-4),(11,-4)]
  co=[(round(fx+t*ux-w*uy),round(fy+t*uy+w*ux)) for t,w in T]
  floor('shrines',D(co),'floor-L1','rm-f-floor_built');wall('shrines',co,'rm-s-wall_built')
t=open('drawing.svg').read();head=t[:t.index('</defs>')+7]
open('out/drawing.svg','w').write(head+'\n'+'\n'.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(sorted(v,key=lambda s:'<path id="wall' in s))+'\n</g>' for k,v in areas.items())+'\n</svg>\n')
print(fn,wn)
