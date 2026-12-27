import math, re
from shapely.geometry import Polygon, LineString, Point, box
from shapely.affinity import affine_transform
from shapely.ops import unary_union
svg=open('style/stencils/one-way.svg').read()
d=re.findall(r'class="rm-f-one_way" d="([^"]+)"',svg)
shaft=Polygon([tuple(map(float,p)) for p in re.findall(r'([\d.]+) ([\d.]+)',d[0])])
head=Polygon([(104,24),(80,9.5),(82.9,15),(83,19.5),(80.3,24.5),(76.5,30.5)])
arrow=unary_union([shaft.buffer(.2),head]); 
arc=[(1024+19*math.cos(t*math.pi/24),1095+19*math.sin(t*math.pi/24)) for t in range(25)]
ledge=LineString([(1077,1084),(1043,1084),*arc,(1005,1084),(971,1084)])
def bez(a,b,c,e,n=24):
    return [tuple((1-t)**3*a[i]+3*(1-t)**2*t*b[i]+3*(1-t)*t*t*c[i]+t**3*e[i] for i in(0,1)) for t in [k/n for k in range(n+1)]]
curve=bez((1087,1119),(1071,1136),(1048,1146),(1024,1146))+bez((1024,1146),(1000,1146),(977,1136),(961,1119))
floor=Polygon([(963,1027),(1012,1027),(1012,994),(1036,994),(1036,1027),(1085,1027),(1085,1084),(1077,1084),(1077,1108),*curve,(971,1108),(971,1084),(963,1084)])
walls=LineString(list(floor.exterior.coords)).buffer(1.5)
hexa=lambda x:Polygon([(x,1098),(x+3,1096),(x+3,1093),(x,1091),(x-3,1093),(x-3,1096)]).buffer(1.5)
plat=[box(x-10,y-10,x+10,y+10) for x,y in((982,1066),(1066,1066),(1024,1092))]
obs=unary_union([walls,hexa(996),hexa(1052),*plat])
ln=ledge.buffer(1.5)
res=[]
for scale in (1,):
  best=[]
  for flip in(1,-1):
    for s in range(40,84,4):
      # the point s on the shaft lies on the ledge
      for i in range(int(ledge.length)):
        p=ledge.interpolate(i)
        for a in range(0,360,2):
          c,n=math.cos(math.radians(a)),math.sin(math.radians(a))
          A=affine_transform(arrow,[scale*c,-scale*n*flip,scale*n,scale*c*flip,p.x-scale*(c*s-n*flip*19.5),p.y-scale*(n*s+c*flip*19.5)])
          if not floor.contains(A): continue
          k=A.distance(obs)
          if k<=0 : continue
          tip=Point(p.x+scale*(c*(104-s)-n*flip*4.5),p.y+scale*(n*(104-s)+c*flip*4.5))
          tail=Point(p.x-scale*c*(s-8),p.y-scale*n*(s-8))
          H=affine_transform(head,[scale*c,-scale*n*flip,scale*n,scale*c*flip,p.x-scale*(c*s-n*flip*19.5),p.y-scale*(n*s+c*flip*19.5)])
          if H.distance(ln)<=1: continue
          x=A.intersection(ln)
          if x.geom_type!='Polygon': continue
          up=Polygon([(963,1027),(1085,1027),(1085,1084),*list(ledge.coords),(963,1084)]).buffer(0)
          if up.contains(tip) or not up.contains(tail): continue
          q=ledge.interpolate(min(i+.5,ledge.length)); r=ledge.interpolate(max(i-.5,0)); t=math.degrees(math.atan2(q.y-r.y,q.x-r.x)); sq=abs((a-t+90)%180-90); best.append((round(k,2),s,flip,round(p.x,1),round(p.y,1),a,round(sq),round(x.area,1),round(H.distance(obs),1)))
  best.sort(reverse=True); print(scale,len(best),best[:6],'| s=44:',[b for b in best if b[1]==44][:2])
  print()
  for m in (30,40,50,60,70):
    print(m,[b for b in best if b[6]>=m and b[7]<30][:4])
