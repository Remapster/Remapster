import json,sys
sys.path.insert(0,'scratch')
from data import *
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
P=lambda p:Polygon(p).buffer(0)
fs=json.load(open('walkable.geojson'))['features']
W=unary_union([shape(f['geometry']).buffer(0.3) for f in fs])
cuts=unary_union([P(p) for d in (CUT,LEG,SHIP) for p in d.values()])
N=W.difference(cuts).buffer(-3).buffer(3.0).intersection(W.difference(cuts))
out=[]
for g in sorted(getattr(N,'geoms',[N]),key=lambda g:-g.area):
  if g.area>60: print(round(g.area),[round(v) for v in g.bounds],len([i for i in g.interiors if Polygon(i).area>23])); out.append(g)
from PIL import Image,ImageDraw
im=Image.open('views/texture.reef-448-448-1600-1600-x1.png').convert('RGB').resize((3456,3456)).point(lambda v:min(255,v*2))
d=ImageDraw.Draw(im); T=lambda c:[((x-448)*3,(y-448)*3) for x,y in c]
for g in out:
  for r in [g.exterior,*g.interiors]: d.line(T(r.coords),fill=(80,255,80),width=2)
for n,q in [*CUT.items(),*LEG.items(),*SHIP.items()]: d.line(T(q+[q[0]]),fill=(255,60,200),width=2)
for v in PLANK.values():
  for q in v:d.line(T(q+[q[0]]),fill=(60,220,255),width=2)
for i,b in enumerate([(640,820,1000,1180),(960,500,1420,900),(960,860,1300,1230),(640,1130,1000,1420),(940,1130,1420,1420)]):
  im.crop([(b[0]-448)*3,(b[1]-448)*3,(b[2]-448)*3,(b[3]-448)*3]).save(f'scratch/look{i}.png')
