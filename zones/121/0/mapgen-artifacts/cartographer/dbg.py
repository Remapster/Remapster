import json,re
from shapely.geometry import *
from shapely.ops import unary_union
from shapely.strtree import STRtree
U=shape(json.load(open('scratch/u.json')))
def rnd(p,t=1.5):
  p=p.simplify(t); q=lambda r:[(round(x),round(y)) for x,y in r.coords]
  g=Polygon(q(p.exterior),[q(r) for r in p.interiors]).buffer(0)
  return max(getattr(g,'geoms',[g]),key=lambda g:g.area)
U=U.difference(unary_union([box(1110,1239.5,1141,1262),box(1415,1559,1434,1580),box(1270,1465,1290,1492)]))
U=max(getattr(U,'geoms',[U]),key=lambda g:g.area)
S=rnd(U)
# name: (box, axis, value, extension of the context or None)
cuts={
 'z3d8':(box(760,500,840,570),'y',570,[(782,571),(818,571),(810,556),(809,534),(791,534),(790,556)]),
 'z3d0':(box(600,1475,650,1560),'y',1475,None),
 'z3d2':(box(1427,1535,1460,1600),'x',1427,[(1428,1565),(1438,1562),(1446,1580),(1436,1584)]),
 'z3d4':(box(1262,1465,1306,1487),'y',1487,[(1284,1475),(1284,1485),(1266,1483),(1266,1474)]),
 'z3d6':(box(1110,1222,1134,1262),'x',1134,[(1124,1245),(1134,1248),(1130,1266),(1120,1264)]),
 's1':(box(1052,890,1075,920),'x',1052,None),'s2':(box(1341,1015,1360,1042),'x',1341,None),'s3':(box(733,1255,750,1285),'x',733,None)}
F=S; ctx={}
for k,(b,a,v,e) in cuts.items():
  if k[0]=='z':
    c=S.intersection(b)
    if e: c=unary_union([c,Polygon(e).intersection(b.buffer(40) if a=='x' and 0 else Polygon(e))]).buffer(.5).buffer(-.5)
    c=max(getattr(c,'geoms',[c]),key=lambda g:g.area); ctx[k]=rnd(c,.8)
  F=F.difference(b)
F=max(getattr(F,'geoms',[F]),key=lambda g:g.area); F=rnd(F,0)
ncut=0
def iscut(p,q):
  m=((p[0]+q[0])/2,(p[1]+q[1])/2)
  for b,a,v,_ in cuts.values():
    i=0 if a=='x' else 1
    if p[i]==q[i]==v and b.buffer(1).contains(Point(m)): return True
tr=[]
for m in re.finditer(r'<path id="(wall-t\w+)"[^>]*? d="([^"]+)"',open('walls.svg').read()):
  n=list(map(float,re.findall(r'-?[\d.]+',m[2]))); tr.append((m[1],LineString(list(zip(n[::2],n[1::2])))))
def near(p,q):
  s=LineString([p,q]); m=s.interpolate(.5,normalized=True)
  d,i=min((l.distance(m),i) for i,l in tr); return i if d<5 else None
used={}; out=[]
def lines(ring):
  c=list(ring.coords); segs=list(zip(c,c[1:])); cutix=[i for i,s in enumerate(segs) if iscut(*s)]
  if not cutix: return [(segs,True)]
  k=cutix[0]; segs=segs[k:]+segs[:k]; r=[];cur=[]
  for s in segs:
    if iscut(*s):
      if cur:r.append((cur,False))
      cur=[]
    else:cur.append(s)
  if cur:r.append((cur,False))
  return r
ln=lambda s:LineString(s).length
def d(pts,close=False): return 'M'+' L'.join('%d,%d'%p for p in pts)+('Z' if close else '')
def area(p):
  x,y=p
  if y<842 and x<840 : return 'north-arm'
  if x>1150 and y<1165: return 'northeast-glades'
  if y>1375 and x>1240: return 'southeast-glades'
  if x>1395: return 'east-glade'
  if x>1150: return 'east-woods'
  if y>1270: return 'south-woods'
  if x<840: return 'west-woods'
  return 'outpost-woods'
def mouth(a,v,lo,hi):
  i=0 if a=='x' else 1
  c=sorted(p[1-i] for p in F.exterior.coords if p[i]==v and lo<p[1-i]<hi); return c[0],c[-1]
def P(*p): return Polygon(p)
a,b=mouth('y',570,760,840); ctx['z3d8']=P((a,570),(b,570),(809,556),(808,534),(791,534),(791,556))
a,b=mouth('y',1475,600,650); ctx['z3d0']=P((a,1475),(b,1475),(625,1489),(634,1518),(629,1536),(620,1536),(623,1518),(614,1489))
a,b=mouth('x',1427,1535,1600); ctx['z3d2']=P((1427,a),(1427,b),(1444,b+2),(1461,b+2),(1461,a+2),(1444,a+1))
a,b=mouth('y',1487,1270,1306); ctx['z3d4']=P((a,1487),(b,1487),(b-1,1470),(b-2,1453),(a-2,1453),(a-1,1470))
print([p for p in F.exterior.coords if 1120<p[0]<1190 and 1215<p[1]<1262],[p for p in S.exterior.coords if 1110<p[0]<1160 and 1215<p[1]<1262]);raise SystemExit
walls=[]; n=0
for ring in [F.exterior,*F.interiors]:
  for segs,closed in lines(ring):
    runs=[]
    for s in segs:
      i=near(*s)
      if runs and (i is None or runs[-1][0]==i): runs[-1][1].append(s)
      elif runs and runs[-1][0] is None: runs[-1][0]=i; runs[-1][1].append(s)
      else: runs.append([i,[s]])
    L=lambda r:sum(ln(s) for s in r[1])
    while len(runs)>1:
      k=min(range(len(runs)),key=lambda k:L(runs[k]))
      if L(runs[k])>=70: break
      j=k-1 if k and (k==len(runs)-1 or L(runs[k-1])>=L(runs[k+1])) else k+1
      a,b=sorted((j,k)); runs[a:b+1]=[[runs[j][0],runs[a][1]+runs[b][1]]]
    for i,ss in runs:
      pts=[ss[0][0]]+[s[1] for s in ss]
      if i is None or i in used: n+=1; i='wall-%d'%n
      used[i]=1; mid=LineString(pts).interpolate(.5,normalized=True)
      cl=closed and len(runs)==1
      walls.append((area((mid.x,mid.y)),i,d(pts[:-1] if cl else pts,cl)))
led=[('ledge-1',[(794,570),(791,582),(791,604),(783,618),(768,626),(760,634),(758,648),(761,664),(758,680),(747,694),(731,702),(724,712)]),
 ('ledge-2',[(807,570),(809,586),(811,604),(809,622),(807,642),(793,650),(781,658),(778,676),(776,694),(778,716),(777,736),(768,744),(752,751),(748,764),(746,780)])]
walls+=[('north-arm',i,d(p)) for i,p in led]
fl=' '.join(d([(int(x),int(y)) for x,y in list(r.coords)[:-1]],True) for r in [F.exterior,*F.interiors])
names={'forest':'Forest floor','north-arm':'Northern arm','west-woods':'Western woods','outpost-woods':'Outpost woods','east-woods':'Eastern woods','south-woods':'Southern woods','east-glade':'Eastern glade','northeast-glades':'North-east glades','southeast-glades':'South-east glades'}
g={k:[] for k in names}
g['forest'].append(f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{fl}"/>')
for j,(k,c) in enumerate(ctx.items()):
  g['forest'].append(f'<path id="floor-{j+2}" class="rm-f-floor_field" data-layer="context" d="{d([(int(x),int(y)) for x,y in list(c.exterior.coords)[:-1]],True)}"/>')
  print(k,list(c.exterior.coords))
g['outpost-woods'].append('<path id="wall-t75576" class="rm-s-wall_built" data-layer="walls" d="M953,1210 L967,1210 L967,1220 L953,1220Z"/>')
for a,i,p in walls: g[a].append(f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{p}"/>')
head=open('drawing.svg').read().replace('</svg>','')
open('out/drawing.svg','w').write(head+'\n'.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(v)+'\n</g>' for k,v in g.items())+'\n</svg>\n')
print(len(walls),n)
