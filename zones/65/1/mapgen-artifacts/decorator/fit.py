import re,math,json
import xml.etree.ElementTree as ET
from shapely.geometry import LineString,Polygon,Point
from shapely.ops import unary_union
r=ET.parse('drawing.svg').getroot()
S=.55
D=[("c4","ledge-5",45),("e9","ledge-4",-135),("g9-north","ledge-109",-45),("g9-south","ledge-56",-45),("i10","ledge-117",-45),("k11","ledge-57",-135)]
E={}
for e in r.iter():
  c=e.get('class') or ''; d=e.get('d')
  if d and 'rm-s-' in c:
    if re.search('[a-zB-KN-Y]',re.sub('[MLZz]','',d)): print('curve',e.get('id'),d[:60])
    ls=[]
    for sub in re.split('M',d)[1:]:
      n=list(map(float,re.findall(r'-?\d+\.?\d*',sub)));p=list(zip(n[::2],n[1::2]))
      if 'z' in sub.lower():p.append(p[0])
      if len(p)>1: ls.append(LineString(p))
    if ls:E[e.get('id')]=(unary_union(ls),p,c)
head=[(78,25.9),(54,11.4),(57,18),(57,21.4),(50.5,32.4)]
def tf(p,X,Y,a,s=S):
  x,y=(p[0]-44)*s,(p[1]-21)*s;c,q=math.cos(a),math.sin(a)
  return X+x*c-y*q,Y+x*q+y*c
for n,l,want in D:
  g,p,_=E[l]; L=LineString(p); mid=L.interpolate(.5,True)
  a0=math.degrees(math.atan2(p[-1][1]-p[0][1],p[-1][0]-p[0][0]))
  nrm=min((a0+90,a0-90),key=lambda a:abs((a-want+180)%360-180))
  W=[(k,v[0]) for k,v in E.items() if k!=l and v[0].distance(mid)<40]
  def ev(X,Y,a):
    H=Polygon([tf(q,X,Y,a) for q in head]);T=LineString([tf(q,X,Y,a) for q in ((27.7,20.9),(60,22.4))])
    tail=Point(tf((27.7,20.9),X,Y,a))
    wd=min((v.distance(H.union(T)),k) for k,v in W)
    return H.distance(g)-1.5,tail.distance(g)-1.5,wd[0]-1.5,wd[1]
  best=None
  for da in range(-12,13,2):
    a=math.radians(nrm+da)
    for f in (0,.5,1,1.5,2,2.5):
      for t in (-2,-1,0,1,2):
        b=math.radians(nrm)
        X=mid.x+f*math.cos(b)-t*math.sin(b);Y=mid.y+f*math.sin(b)+t*math.cos(b)
        h,ta,w,k=ev(X,Y,a); sc=min(h,2.5)+min(ta-3,1)+.8*min(w,3)-.02*abs(da)-.05*abs(t)
        if best is None or sc>best[0]: best=(sc,X,Y,nrm+da,h,ta,w,k)
  X,Y,A=round(best[1],1),round(best[2],1),round(best[3])
  print(n,'mid',mid.wkt,'nrm %.0f'%nrm,'->',X,Y,A,'head %.1f tail %.1f wall %.1f %s'%best[4:])
  print(f'<use id="drop.{n}" data-layer="decorations" href="#rm-one-way" x="{X-44*S:.2f}" y="{Y-21*S:.2f}" width="61.6" height="22" transform="rotate({A} {X} {Y})"/>')
