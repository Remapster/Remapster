# distance from each drawn wall (sampled, arcs included) to the traced base outline
import re,math
from shapely.geometry import LineString,Polygon,shape,Point
from shapely.ops import unary_union
import json
def parse(d):
    t=re.findall(r'[MLAZ]|-?[\d.]+',d);i=0;subs=[];cur=None;c=None
    while i<len(t):
        if t[i] in 'MLAZ': c=t[i];i+=1
        if c=='Z': cur.append(cur[0]);continue
        if c=='M': cur=[(float(t[i]),float(t[i+1]))];subs.append(cur);i+=2;c='L'
        elif c=='L': cur.append((float(t[i]),float(t[i+1])));i+=2
        elif c=='A':
            r=float(t[i]);la=int(t[i+3]);sw=int(t[i+4]);x2,y2=float(t[i+5]),float(t[i+6]);i+=7
            x1,y1=cur[-1];dx,dy=x2-x1,y2-y1;D=math.hypot(dx,dy);h=math.sqrt(max(r*r-D*D/4,0))
            s=1 if la!=sw else -1
            cx=(x1+x2)/2-s*h*dy/D;cy=(y1+y2)/2+s*h*dx/D
            a1=math.atan2(y1-cy,x1-cx);a2=math.atan2(y2-cy,x2-cx)
            if sw and a2<a1:a2+=2*math.pi
            if not sw and a2>a1:a2-=2*math.pi
            r=math.hypot(x1-cx,y1-cy)
            cur+= [(cx+r*math.cos(a1+(a2-a1)*k/24),cy+r*math.sin(a1+(a2-a1)*k/24)) for k in range(1,25)]
    return subs
s=open('drawing.svg').read()
g=lambda i:parse(re.search(r'id="%s".*? d="([^"]+)"'%i,s).group(1))
f=g('floor-1');F1=Polygon(f[0]).buffer(0);f2=g('floor-2');F2=Polygon(f2[0],f2[1:]).buffer(0)
D=unary_union([F1,F2])
w=json.load(open('walkable.geojson'))['features']
W0=unary_union([shape(x['geometry']).buffer(0) for x in w if x['properties'].get('level')==0])
for n,q in (('walk L0 not drawn (off >2px)',W0.difference(D.buffer(2))),('drawn, no walk (off >2px)',D.difference(unary_union([shape(x["geometry"]).buffer(0) for x in w]).buffer(2)))):
    print(n)
    for r in sorted(getattr(q,'geoms',[q]),key=lambda q:-q.area)[:14]:
        if r.area>15:
            print('  area',round(r.area),[round(b) for b in r.bounds])
