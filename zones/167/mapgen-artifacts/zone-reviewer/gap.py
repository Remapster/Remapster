import json
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
d=json.load(open('maps/16/walkable.geojson'))
rings=[]
for f in d['features']:
  g=f['geometry']; 
  for p in ([g['coordinates']] if g['type']=='Polygon' else g['coordinates']): rings+=p
def ins(x,y):
  c=False
  for r in rings:
    for (a,b),(e,f) in zip(r,r[1:]+r[:1]):
      if (b>y)!=(f>y) and x<(e-a)*(y-b)/(f-b)+a: c=not c
  return c
def spans(fn,lo,hi):
  o=[];s=None;v=lo
  while v<=hi:
    k=fn(v)
    if k and s is None:s=v
    if not k and s is not None:o.append((s,v));s=None
    v+=.25
  if s is not None:o.append((s,hi))
  return o
V=[(1120,840),(1120,888),(800,1032),(800,1080),(928,1160),(928,1208),(1312,1032),(1312,1080),(1120,1224),(1120,1272)]
H=[(648,1120),(696,1120),(968,928),(1000,928),(1032,928),(1080,928),(840,992),(888,992),(1032,992),(1080,992),(968,1120),(1016,1120),(840,1248),(888,1248),(1160,1184),(1208,1184)]
for x,y in V: print('across x at y',x,y,[(o,spans(lambda v:ins(v,y+o),x-9,x+9)) for o in(-3.1,.05)])
for x,y in H: print('across y at x',x,y,[(o,spans(lambda v:ins(x+o,v),y-12,y+12)) for o in(-3.1,.05)])
