import re,math
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
from shapely.affinity import rotate,translate
body=[(7.7,24.7),(20.4,21.3),(33.3,18.8),(46.3,17.1),(59.5,16.5),(72.9,16.9),(86.3,18.1),(85.7,22.7),(72.6,21.5),(59.6,21.1),(46.7,21.6),(33.8,22.7),(21.1,24.5),(8.3,27.3)]
head=[(104,24),(80,9.5),(83,19.5),(76.5,30.5)]
A=translate(unary_union([Polygon(body),Polygon(head).buffer(0)]),-44,-21)
t=open('drawing.svg').read(); W=[];L={}
for m in re.finditer(r'<path ([^>]*)>',t):
  a=m.group(1); i=re.search(r'\bid="([^"]+)"',a); d=re.search(r'\bd="([^"]+)"',a)
  if not i or not d or 'rm-s-wall' not in a or 'hidden' in a: continue
  n=[float(x) for x in re.findall(r'-?[\d.]+',d.group(1))]
  if re.search('[a-zHVCQAhv]',d.group(1).replace('Z','')): print('odd',i.group(1)); 
  l=LineString(list(zip(n[::2],n[1::2])))
  (L if i.group(1).startswith('ledge') else {}).update({i.group(1):l}) if i.group(1).startswith('ledge') else W.append(l)
W=unary_union(W)
import sys
P={int(m[0]):(float(m[1])+44,float(m[2])+21,float(m[3])) for m in re.findall(r"one-way-(\d)\"[^>]*x=\"([\d.]+)\" y=\"([\d.]+)\"[^>]*rotate\((-?[\d.]+)",open("decor.svg").read())}
for k,(x,y,r) in P.items():
  now=translate(rotate(A,r,origin=(0,0)),x,y); print(k,'now wall dist',round(now.distance(W),1),'overlap',round(now.intersection(W.buffer(1.4)).area,1))
  continue
  lm=L[f'ledge-{k}']
  for rr in range(r-30,r+31,3):
    R=rotate(A,rr,origin=(0,0))
    for dx in range(-14,15,2):
      for dy in range(-14,15,2):
        p=translate(R,x+dx,y+dy)
        if not p.intersects(lm): continue
        dist=p.distance(W); f=lm.project(p.intersection(lm).centroid)/lm.length
        if .3<f<.75: best.append((round(dist,1),x+dx,y+dy,rr,round(f,2)))
  print(sorted(best)[-3:])
print('try')
H=Polygon(head).buffer(0); H=translate(H,-44,-21)
for k,(x,y,r) in P.items():
  h=translate(rotate(H,r,origin=(0,0)),x,y); print(k,'head to wall',round(h.distance(W),1),'crosses ledge at',round(L[f'ledge-{k}'].project(translate(rotate(A,r,origin=(0,0)),x,y).intersection(L[f'ledge-{k}']).centroid)/L[f'ledge-{k}'].length,2))
  o=[]
  for rr in range(int(r)-14,int(r)+15,2):
    for dx in range(-9,10):
      for dy in range(-9,10):
        a=translate(rotate(A,rr,origin=(0,0)),x+dx,y+dy)
        d=a.distance(W)
        if d<2.2: continue
        hd=translate(rotate(H,rr,origin=(0,0)),x+dx,y+dy).distance(W)
        o.append((round(hd,1),round(d,1),x+dx,y+dy,rr))
  print(sorted(o)[-2:])
