import json,re
from shapely.geometry import shape,Polygon,box,LineString
from shapely.ops import unary_union
from PIL import Image,ImageDraw
d=json.load(open('walkable.geojson'))
W=unary_union([shape(f['geometry']).buffer(0) for f in d['features'] if f['properties']['level']==0])
svg=open('drawing.svg').read()
def rings(i):
  s=re.search(r'id="%s"[^>]* d="([^"]+)"'%i,svg).group(1)
  return [Polygon([tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',q)]) for q in s.split('Z') if q.strip()]
F={}
for i in('floor-1','floor-2','floor-4'):
  r=rings(i);g=r[0].buffer(0)
  for h in r[1:]:g=g.difference(h)
  F[i]=g
if __name__=='__main__':
 for i,g in F.items():
  x=g.difference(W)
  for p in getattr(x,'geoms',[x]):
    if p.area/10.24>12: print(i,round(p.area/10.24,1),[round(v) for v in p.bounds],'holes',[round(Polygon(r).area/10.24,1) for r in p.interiors])
 b=dict(H3=(975,315,1095,505),G5=(830,560,930,680),H8=(985,960,1095,1055),I11=(1080,1370,1200,1470))
 for n,(x0,y0,x1,y1) in b.items():
  z=8;im=Image.new('RGB',((x1-x0)*z,(y1-y0)*z),'white');D=ImageDraw.Draw(im)
  f=lambda c:[((x-x0)*z,(y-y0)*z) for x,y in c]
  for g in F.values():
    D.polygon(f(g.exterior.coords),fill='#8fc0e8')
    for r in g.interiors:D.polygon(f(r.coords),fill='white')
  for p in getattr(W,'geoms',[W]):
    if not p.intersects(box(x0,y0,x1,y1)):continue
    lay=Image.new('L',im.size,0);l=ImageDraw.Draw(lay);l.polygon(f(p.exterior.coords),fill=255)
    for r in p.interiors:l.polygon(f(r.coords),fill=0)
    im.paste((225,190,120),mask=lay)
  for m in re.finditer(r'id="((?:wall|ledge)[^"]*)"[^>]* d="M([^"]+)"',svg):
    c=[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',m.group(2))]
    D.line(f(c),fill='#432206' if m.group(1)[0]=='w' else 'red',width=5)
    for u in c: D.ellipse([(u[0]-x0)*z-4,(u[1]-y0)*z-4,(u[0]-x0)*z+4,(u[1]-y0)*z+4],fill='black')
  for x in range(x0-x0%10+10,x1,10):
    D.line([((x-x0)*z,0),((x-x0)*z,im.size[1])],fill='#bbbbbb');D.text(((x-x0)*z+2,0),str(x),fill='black')
  for y in range(y0-y0%10+10,y1,10):
    D.line([(0,(y-y0)*z),(im.size[0],(y-y0)*z)],fill='#bbbbbb');D.text((0,(y-y0)*z),str(y),fill='black')
  im.save(f'scratch/gap-{n}.png')
