# where the one-way arrow (tail, shaft, head) fits inside the south caves floor
import re,math
from shapely.geometry import Polygon,LineString,Point
s=open('drawing.svg').read()
d=re.search(r'id="floor-2"[^>]* d="([^"]*)"',s).group(1)
P=[tuple(map(float,p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+',d)]
f=Polygon(P).buffer(0)
arrow=[(7.7,24.7),(33.3,18.8),(59.5,16.5),(86.3,18.1),(80,9.5),(104,24),(76.5,30.5),(85.7,22.7),(59.6,21.1),(33.8,22.7),(8.3,27.3)]
res=[]
for sc in (1,.95,.9,.75,.6,.5):
  best=None
  for ang in range(60,121,2):
    for ex in range(666,677):
      a=math.radians(ang);q=[]
      for x,y in arrow:
        u,v=(x-44)*sc,(y-21)*sc
        q.append((ex+u*math.cos(a)-v*math.sin(a),1315+u*math.sin(a)+v*math.cos(a)))
      A=Polygon(q).buffer(0); o=A.difference(f.buffer(-1.5)).area
      if best is None or o<best[0]: best=(round(o,1),ang,ex,[tuple(map(round,q[5])),tuple(map(round,q[0]))])
  print(sc,best)
print('full size, slid back along its own axis')
for back in (0,4,8,10,12,16,20):
  best=None
  for ang in range(70,111,2):
    for ex in range(666,677):
      a=math.radians(ang);q=[]
      for x,y in arrow:
        u,v=x-44-back,y-21
        q.append((ex+u*math.cos(a)-v*math.sin(a),1315+u*math.sin(a)+v*math.cos(a)))
      o=Polygon(q).buffer(0).difference(f.buffer(-1.5)).area
      if best is None or o<best[0]: best=(round(o,1),ang,ex,[tuple(map(round,q[5])),tuple(map(round,q[0]))])
  print(back,best)
