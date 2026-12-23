import json,re,subprocess
import numpy as np
from shapely.geometry import shape,Polygon,LineString,Point,box,MultiPolygon
from shapely.ops import unary_union
W=open('walls.svg').read()
T={}
for m in re.finditer(r'<path id="(wall-\w+)"[^>]*? d="([^"]+)"',W):
  p=[(float(x),float(y)) for x,y in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[2])]
  if len(p)>1: T[m[1]]=LineString(p)
g=shape(json.load(open('walkable.geojson'))['features'][0]['geometry'])
g=Polygon(g.exterior,[r for r in g.interiors if Polygon(r).area>1000 and not Polygon(r).contains(Point(1168,720))])
tunE=box(1382.5,520,1450,602); tunW=box(600,660,664.5,712)
big=lambda x:max(x.geoms,key=lambda k:k.area) if x.geom_type!='Polygon' else x
tE=big(g.intersection(tunE)); tW=big(g.intersection(tunW))
m=g.difference(tunE).difference(tunW); m=big(m)
m=m.buffer(2.5).buffer(-4).buffer(1.5); m=big(m)
def simp(r,t):
  c=list(r.coords)[:-1]
  p=Polygon(c).simplify(t); return [(round(x),round(y)) for x,y in list(p.exterior.coords)[:-1]]
def dd(c):
  o=[]
  for p in c:
    if not o or o[-1]!=p: o.append(p)
  return o if o[0]!=o[-1] else o[:-1]
ext=dd(simp(m.exterior,1.6)); holes=[dd(simp(r,1.6)) for r in m.interiors if Polygon(r).area>200]
print('ext',len(ext),'holes',[(len(h),Polygon(h).area) for h in holes],Polygon(ext,holes).is_valid)
json.dump(dict(ext=ext,holes=holes,tE=dd(simp(tE.buffer(1).buffer(-1).exterior,1)),tW=dd(simp(tW.buffer(1).buffer(-1).exterior,1))),open('scratch/rings.json','w'))
from PIL import Image,ImageDraw
im=Image.open('texturemap.canyon.7_7.webp') if 0 else None
S=2;I=Image.new('RGB',(900*S,1330*S),'white');d=ImageDraw.Draw(I)
f=lambda c:[((x-590)*S,(y-340)*S) for x,y in c]
d.polygon(f(ext),fill=(240,215,160),outline=0)
for h in holes:d.polygon(f(h),fill='white',outline=0)
for r in ('tE','tW'): d.polygon(f(json.load(open('scratch/rings.json'))[r]),fill=(200,160,90))
for t in T.values(): d.line(f(t.coords),fill=(230,0,200))
d.line(f(g.exterior.coords),fill=(0,150,0))
for r in g.interiors:d.line(f(r.coords),fill=(0,150,0))
for i,(x,y) in enumerate(ext): 
  d.rectangle([(x-590)*S-1,(y-340)*S-1,(x-590)*S+1,(y-340)*S+1],fill='red')
I.crop((0,0,1800,1330)).save('views/r1.png');I.crop((0,1330,1800,2660)).save('views/r2.png')
j=json.load(open('scratch/rings.json')); print(j['tE'],j['tW'])
for a,b in (((833,429),14),((972,1585),16),((1381,1024),16),((1382,600),10),((666,678),12)):
  print(a,[(i,p) for i,p in enumerate(ext) if Point(p).distance(Point(a))<b])
