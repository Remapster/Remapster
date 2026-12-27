import json,math,re
R=json.load(open('scratch/road.json'))
def r(v): return f"{v:.0f}" if abs(v-round(v))<.05 else f"{v:.1f}"
def rib(Q,W):
  Q=[tuple(q) for q in Q]; L=[];Rr=[]
  hw=[min(9,max(6.5,(w or 4)+3))/2 for w in W]
  hw=[(hw[max(0,i-1)]+hw[i]+hw[min(len(hw)-1,i+1)])/3 for i in range(len(hw))]
  for i,p in enumerate(Q):
    a=Q[max(0,i-1)];b=Q[min(len(Q)-1,i+1)];d=math.hypot(b[0]-a[0],b[1]-a[1]);nx,ny=-(b[1]-a[1])/d,(b[0]-a[0])/d
    L.append((p[0]+nx*hw[i],p[1]+ny*hw[i]));Rr.append((p[0]-nx*hw[i],p[1]-ny*hw[i]))
  def curve(P):
    s=""
    for i in range(1,len(P)):
      p0=P[max(0,i-2)];p1=P[i-1];p2=P[i];p3=P[min(len(P)-1,i+1)]
      s+=f" C{r(p1[0]+(p2[0]-p0[0])/6)},{r(p1[1]+(p2[1]-p0[1])/6)} {r(p2[0]-(p3[0]-p1[0])/6)},{r(p2[1]-(p3[1]-p1[1])/6)} {p2[0]:.0f},{p2[1]:.0f}"
    return s
  L=[(round(x),round(y)) for x,y in L];Rr=[(round(x),round(y)) for x,y in Rr][::-1]
  return f"M{L[0][0]},{L[0][1]}{curve(L)} L{Rr[0][0]},{Rr[0][1]}{curve(Rr)} Z"
road=" ".join(rib(*R[k]) for k in 'ABC')
def bone(c,tip0,tip1,ph,wh):
  # c: (x,y,'p'|'w')
  P=[(x,y) for x,y,_ in c]; T=[];B=[]
  for i,(x,y,k) in enumerate(c):
    a=P[i-1] if i else tip0; b=P[i+1] if i<len(P)-1 else tip1
    d=math.hypot(b[0]-a[0],b[1]-a[1]);tx,ty=(b[0]-a[0])/d,(b[1]-a[1])/d; h=ph if k=='p' else wh
    T.append((x+ty*h,y-tx*h,tx,ty));B.append((x-ty*h,y+tx*h,tx,ty))
  def cv(P,sg=1):
    s=""
    for (x0,y0,tx,ty),(x1,y1,ux,uy) in zip(P,P[1:]):
      l=math.hypot(x1-x0,y1-y0)*.42*sg
      s+=f" C{r(x0+tx*l)},{r(y0+ty*l)} {r(x1-ux*l)},{r(y1-uy*l)} {x1:.0f},{y1:.0f}"
    return s
  f=lambda p:f"{p[0]:.0f},{p[1]:.0f}"
  q=lambda a,b,t:f" Q{r(b[0]+(0))},{r(b[1])} {f(b)}"
  d=f"M{f(tip0)} Q{r(T[0][0]-T[0][2]*7)},{r(T[0][1]-T[0][3]*7)} {f(T[0])}"+cv(T)+f" Q{r(T[-1][0]+T[-1][2]*7)},{r(T[-1][1]+T[-1][3]*7)} {f(tip1)}"
  Br=B[::-1]
  d+=f" Q{r(Br[0][0]+Br[0][2]*7)},{r(Br[0][1]+Br[0][3]*7)} {f(Br[0])}"+cv(Br,-1)+f" Q{r(B[0][0]-B[0][2]*7)},{r(B[0][1]-B[0][3]*7)} {f(tip0)} Z"
  j=" ".join(f"M{f(T[i])} L{f(B[i])}" for i,k in enumerate(c) if k[2]=='w')
  return d,j
ys=[940,943,946,946,946,946,946,946,946,950,952.5,955,959,962.5,965,969,972,974.5,978,981,984.5,984.5,984.5,987.5,991,994.5,997,1000,1004,1007.5]+[1010]*13+[1006,1003.5,1003.5,1003.5,1007,1010,1010,1010]
c=[(608+16*i,y,'pw'[i%2]) for i,y in enumerate(ys)]
print(c[-1])
sp=bone(c,(596,939),(1425,1010),6.4,2.6)
b2=bone([(522,746,'p'),(530,761,'w'),(536,775,'p'),(545,788,'w'),(555,802,'p')],(514,729),(560,810),6,2.6)
S={}
S['drogarogas-spine']=f'''<path id="spine.bone" data-name="Drogaroga's Spine" data-layer="landmarks" class="rm-f-paper rm-s-building" d="{sp[0]}"/>
<path id="spine.joints" data-layer="landmarks" class="rm-s-detail" d="{sp[1]}"/>'''
S['outpost']='''<path id="outpost.house" data-name="Outpost" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M666,675 L675,683 L667,691 L658,682 Z"/>'''
# islands: hills where the game map draws its peaks (apex)
D=open('drawing.svg').read()
I=[]
for m in re.finditer(r'id="(wall-t\w+)"[^>]* d="([^"]+Z)"',D):
  I.append((m[1],[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',m[2])]))
def dist(p,P):
  ins=False;m=1e9
  for (x0,y0),(x1,y1) in zip(P,P[1:]+P[:1]):
    if (y0>p[1])!=(y1>p[1]) and p[0]<(x1-x0)*(p[1]-y0)/(y1-y0)+x0: ins=not ins
    L=(x1-x0)**2+(y1-y0)**2;t=max(0,min(1,((p[0]-x0)*(x1-x0)+(p[1]-y0)*(y1-y0))/L)) if L else 0
    m=min(m,math.hypot(p[0]-x0-t*(x1-x0),p[1]-y0-t*(y1-y0)))
  return m if ins else -m
C=[(668,618),(676,640),(755,650),(785,620),(812,630),(715,585),(745,585),(968,636),(1000,672),(1010,706),(1100,665),(1090,690),(1068,735),(985,590),(1035,585),(1065,585),(990,774),(975,798),(1010,802),(1050,866),(1066,860),(1410,515),(1388,546),(1432,546),(1450,535),(480,810),(493,798),(518,812),(1312,842),(1352,842),(1312,864),(1345,890),(530,994),(546,980),(570,994),(554,1018),(740,1030),(578,1098),(600,1100),(628,1100),(684,1062),(655,1075),(684,1098),(704,1070),(604,1144),(650,1138),(1118,1096),(1110,1132),(1150,1120),(1172,1142),(1152,1170),(890,1180),(870,1216),(895,1235),(925,1195),(968,1217),(1014,1238),(980,1275),(1045,1250),(1062,1275),(995,1310),(540,1256),(525,1282),(560,1284),(600,1290),(642,1320),(1312,1162),(1303,1195),(1345,1185),(1315,1216),(1350,1216),(1112,1288),(1150,1290),(1112,1335),(1148,1312)]
used=[]
for lim in (5,1.5):
 for ax,ay in C:
  if lim==1.5 and (ax,ay) not in ((740,1030),(642,1320)): continue
  hw=17 if lim==5 else 15
  best=None
  for dx in range(-26,27,2):
    for dy in range(-10,33,2):
      x,y=ax+dx,ay+28+dy
      if any(abs(x-u)<30 and abs(y-v)<27 for u,v,_ in used): continue
      for n,P in I:
        m=min(dist(q,P) for q in((x-hw,y),(x+hw,y),(x,y-30),(x-9,y-15),(x+9,y-15)))
        if m>=lim:
          sc=dx*dx+dy*dy
          if best is None or sc<best[0]: best=(sc,x,y)
  if best: used.append((*best[1:],lim))
print(len(used),'of',len(C))
hs=[]
for i,(x,y,lim) in enumerate(sorted(used,key=lambda p:p[1])):
  s=[1,1.08,.92,1.05,.95][i%5] if lim==5 else .9; w,h=36*s,34*s
  t=f' transform="translate({2*x} 0) scale(-1 1)"' if i%2 else ''
  hs.append(f'<use id="hill.{i+1}" href="#rm-hill" data-layer="decorations" x="{x-18*s:.1f}" y="{y-32*s:.1f}" width="{w:.1f}" height="{h:.1f}"{t}/>')
S['mountains']=f'<path id="road" data-name="Road" data-layer="decorations" class="rm-f-road" d="{road}"/>\n<path id="bone.small" data-name="Bone" data-layer="landmarks" class="rm-f-paper rm-s-building" d="{b2[0]}"/>\n<path id="bone.small.joints" data-layer="landmarks" class="rm-s-detail" d="{b2[1]}"/>\n'+"\n".join(hs)
o=open('decor.svg').read()
for g,t in S.items():
  o,n=re.subn(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+t+"\n",o); assert n==1,g
open('out/decor.svg','w').write(o)
