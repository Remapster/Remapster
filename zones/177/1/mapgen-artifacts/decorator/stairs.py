import math,re
S={'nw':((416,511),(416,480),(480,480),(480,416),(512,416),'northwest-palace'),
'nl':((705,352),(736,352),(736,416),(800,416),(800,448),'north-palace'),
'w':((288,1151),(288,1120),(352,1120),(352,1056),(384,1056),'northwest-palace'),
'sw':((352,1409),(352,1440),(416,1440),(416,1504),(448,1504),'southwest-palace'),
'sl':((959,1824),(928,1824),(928,1760),(864,1760),(864,1728),'south-palace')}
from shapely.geometry import LineString,Polygon
from shapely.ops import unary_union
import xml.etree.ElementTree as ET
r=ET.parse('drawing.svg').getroot();polys=[]
for p in r.iter('{http://www.w3.org/2000/svg}path'):
  if p.get('data-layer') in('floor-L0','floor-L1','context'):
    pts=[tuple(map(float,q)) for q in re.findall(r'([\d.]+) ([\d.]+)',p.get('d').split('Z')[0])]
    polys.append((p,Polygon(pts)))
def unit(a,b):
  d=math.dist(a,b);return((b[0]-a[0])/d,(b[1]-a[1])/d)
def treads(P):
  foot,*C,top=P;C=C[:3];out=[]
  for i,(a,b) in enumerate(zip(P,P[1:])):
    d=unit(a,b);n=(-d[1],d[0])
    s=0 if i==0 else 18; L=math.dist(a,b)-(0 if i==3 else 18)
    k=max(1,round((L-s)/4.67))
    for j in range(k+1):
      if i and j==0: continue
      t=s+(L-s)*j/k;c=(a[0]+d[0]*t,a[1]+d[1]*t)
      out.append((c,n))
    if i<3:
      e=unit(b,P[i+2]);O=(b[0]-18*d[0]+18*e[0],b[1]-18*d[1]+18*e[1])
      # from -e direction (at entry) turning to +d direction (at exit)
      for j in range(1,7):
        th=math.pi/2*j/6
        v=(-e[0]*math.cos(th)+d[0]*math.sin(th),-e[1]*math.cos(th)+d[1]*math.sin(th))
        out.append((O,v,1))
  return out
f=lambda x:('%.1f'%x).removesuffix('.0')
res={}
for k,(*P,area) in S.items():
  for m in(0,1):
    Q=[(2048-x,y) if m else (x,y) for x,y in P]
    ar=area.replace('west','east') if m else area
    own=unary_union([p.buffer(.01) for e,p in polys if e.get('data-layer')!='context' and any(LineString([a,b]).intersection(p).length>12 for a,b in zip(Q,Q[1:])) and p.area<3500])
    n=0
    for t in treads(Q):
      c,v=t[0],t[1]
      a=-22 if len(t)==2 else 0; b=22 if len(t)==2 else 46
      g=LineString([(c[0]+v[0]*a,c[1]+v[1]*a),(c[0]+v[0]*b,c[1]+v[1]*b)]).intersection(own)
      if g.geom_type!='LineString':
        g=max(getattr(g,'geoms',[]),key=lambda q:q.length,default=None)
      if g is None or g.length<10: print('odd',k,m,t);continue
      n+=1;(x1,y1),(x2,y2)=g.coords[0],g.coords[-1]
      res.setdefault(ar,[]).append(f'<line id="stair-{k}{"-e" if m else ""}-{n}" data-layer="stairs" class="rm-s-stair" x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}"/>')
    print(k,m,n)
s=open('decor.svg').read()
for a,l in res.items():
  s=re.sub(r'(<g id="%s"[^>]*>\n)'%a,lambda q:q[1]+'\n'.join(l)+'\n',s)
open('out/decor.svg','w').write(s)
