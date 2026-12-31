import re
from shapely.geometry import Polygon,LineString
from shapely.ops import unary_union
from shapely.affinity import rotate,translate,scale
src=open('mapgen-artifacts/arrow.py').read()
ns={}; exec(src.split("A=translate")[0],ns)
A=translate(unary_union([Polygon(ns['body']),Polygon(ns['head']).buffer(0)]),-44,-21)
W=[];L={}
for a in re.findall(r'<path ([^>]*)>',open('drawing.svg').read()):
  i=re.search(r'\bid="([^"]+)"',a);d=re.search(r'\bd="([^"]+)"',a)
  if not i or not d or 'rm-s-wall' not in a or 'hidden' in a: continue
  for s in re.split('(?=M)',d.group(1)):
    n=[float(x) for x in re.findall(r'-?[\d.]+',s)]
    if len(n)<4: continue
    p=list(zip(n[::2],n[1::2])); p+= [p[0]] if 'Z' in s else []
    if i.group(1).startswith('ledge'): L[i.group(1)]=LineString(p)
    else: W.append(LineString(p))
W=unary_union(W)
for m in re.finditer(r'id="one-way-(\d)"[^>]*? x="([\d.]+)" y="([\d.]+)" width="([\d.]+)"[^>]*rotate\((\S+) (\S+) (\S+)\)',open('decor.svg').read()):
  k=m[1];w,r,X,Y=map(float,(m[4],m[5],m[6],m[7])); K=w/112
  a=translate(rotate(scale(A,K,K,origin=(0,0)),r,origin=(0,0)),X,Y)
  l=L['ledge-'+{'6':'13','7':'14'}.get(k,k)]
  c=l.intersection(a)
  print(k,'K',K,'to wall middle',round(a.distance(W),1),'crosses',not c.is_empty,'at',None if c.is_empty else round(l.project(c.centroid)/l.length,2),'ledge ends to wall',[round(W.distance(__import__('shapely').Point(q)),1) for q in (l.coords[0],l.coords[-1])])
