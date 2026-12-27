import math
from shapely.geometry import Polygon,LineString,box,Point
from shapely.ops import unary_union
from shapely import affinity as A
shaft=Polygon([(7.7,24.7),(20.4,21.3),(33.3,18.8),(46.3,17.1),(59.5,16.5),(72.9,16.9),(86.3,18.1),(85.7,22.7),(72.6,21.5),(59.6,21.1),(46.7,21.6),(33.8,22.7),(21.1,24.5),(8.3,27.3)]).buffer(0)
head=Polygon([(104,24),(80,9.5),(83,19.5),(76.5,30.5)]).buffer(0)
ar=A.translate(unary_union([shaft,head]),-44,-21)
arc=[(1024+89*math.cos(math.radians(a)),959.2+89*math.sin(math.radians(a))) for a in range(-136,-43)]
arc=[p for p in arc if 960<=p[0]<=1088]
outer=LineString([(963,980),(963,932),(971,932),(971,908),(960,897)]+arc+[(1088,897),(1077,908),(1077,932),(1085,932),(1085,980)]).buffer(1.5)
ledge=LineString([(971,932),(1005,932),(1005,921)]+[(1024-19*math.cos(math.radians(a)),921-19*math.sin(math.radians(a))) for a in range(0,181,6)]+[(1043,932),(1077,932)]).buffer(1.5)
pil=unary_union([box(991.5,916.5,1000.5,926.5),box(1047.5,916.5,1056.5,926.5)])
plats=unary_union([box(971,939,993,961),box(1055,939,1077,961),box(1013,912,1035,934)])
def tri(s): 
  p=Polygon([(996,969),(996,979),(1000,985),(1006,983),(1015,973),(1017,967),(1011,963),(1002,963)]).buffer(1)
  return p if s>0 else A.scale(p,-1,1,origin=(1024,0))
bases=unary_union([tri(1),tri(-1)])
court=Polygon([(971,932),(971,908),(960,897)]+arc+[(1088,897),(1077,908),(1077,932),(1043,932),(1043,921)]+[(1024+19*math.cos(math.radians(a)),921-19*math.sin(math.radians(a))) for a in range(0,181,6)]+[(1005,932)]).buffer(0)
obs={'outer':outer,'pillar':pil,'plat':plats,'base':bases}
res=[]
for m in (1,-1):
  a0=A.scale(ar,1,m,origin=(0,0))
  tip0=Point(60,3*m);tail0=Point(-36,5*m)
  for r in range(-150,-29,3):
    a1=A.rotate(a0,r,origin=(0,0));tp=A.rotate(tip0,r,origin=(0,0));tl=A.rotate(tail0,r,origin=(0,0))
    for x in range(972,1077,2):
      for y in range(910,962,2):
        t=A.translate(tp,x,y)
        if not court.contains(t): continue
        u=A.translate(tl,x,y)
        if court.contains(u): continue
        s=A.translate(a1,x,y)
        o={k:round(s.intersection(g).area,1) for k,g in obs.items()}
        d=ledge.distance(Point(x,y))
        res.append((sum(o.values())*1+0.3*d,m,r,x,y,round(d,1),o))
res.sort(key=lambda q:q[0])
for q in res[:12]: print(q)
print('on edge:'); 
for q in [q for q in res if q[5]==0][:8]: print(q)
print('vertical:')
for q in [q for q in res if q[2]==-90][:8]: print(q)
print('refined'); out=[]
allo=unary_union(list(obs.values()))
for m in (1,-1):
  a0=A.scale(ar,1,m,origin=(0,0))
  for r in range(-140,-39,2):
    a1=A.rotate(a0,r,origin=(0,0));tp=A.rotate(Point(60,3*m),r,origin=(0,0));tl=A.rotate(Point(-36,5*m),r,origin=(0,0))
    for x in range(972,1077):
      for y in range(898,962):
        if not court.contains(A.translate(tp,x,y)) or court.contains(A.translate(tl,x,y)): continue
        s=A.translate(a1,x,y); c=s.distance(allo)
        if c<=0: continue
        i=s.intersection(ledge); n=len(getattr(i,'geoms',[i]))
        out.append((n,round(i.area,1),round(c,2),m,r,x,y,round(ledge.distance(Point(x,y)),1)))
print(len(out)); out=[o for o in out if o[0]==1]
print('by clearance');[print(o) for o in sorted(out,key=lambda o:-o[2]+.05*o[1]+.1*o[7])[:12]]
