# Seat rows, stand stairs, arena rosette, chamber dais -> out/decor.svg
import math, re
from shapely.geometry import Polygon, LineString
from shapely.ops import unary_union
C=(1088,1004)
P=lambda r,a:(C[0]+r*math.cos(math.radians(a)),C[1]+r*math.sin(math.radians(a)))
d=open('drawing.svg').read()
def poly(i):
    s=re.search(r'id="%s"[^>]* d="([^"]+)"'%i,d).group(1)
    return Polygon([tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',s)])
piers=[poly(i) for i in ('wall-t431fc','wall-t9c9f2','wall-tcd42b','wall-t1c735','wall-t79c6e','wall-tf2f74')]
block=unary_union([p.buffer(17) for p in piers])   # the stairs along the piers
strip=unary_union([p.buffer(13.5) for p in piers]).difference(unary_union([p.buffer(2) for p in piers]))
aisles=unary_union([LineString([P(150,a),P(420,a)]).buffer(9,cap_style=2) for a in range(0,360,60)])
f=lambda pts:' '.join(('M' if i==0 else 'L')+'%d,%d'%(round(x),round(y)) for i,(x,y) in enumerate(pts))
def rows(name,ap):
    out=[]
    for r in ap:
        ring=LineString([P(r/math.cos(math.radians(7.5)),7.5+15*k) for k in range(25)]).difference(block).difference(aisles)
        gs=[list(g.coords) for g in getattr(ring,'geoms',[ring])]
        # the ring's own start point is no end: join the two pieces there
        for a in gs:
            for b in gs:
                if a is not b and a and b and math.dist(a[-1],b[0])<.01: a+=b[1:]; b.clear()
        out+=[f(g) for g in gs if len(g)>1 and LineString(g).length>12]
    return f'<path id="{name}" class="rm-s-stair" data-layer="stairs" d="{" ".join(out)}"/>'
def flight(a,r0,r1,hw,name):
    n=round((r1-r0)/5); u=math.radians(a); t=(-math.sin(u),math.cos(u)); L=[]
    for i in range(1,n):
        x,y=P(r0+(r1-r0)*i/n,a)
        L.append('M%.1f,%.1f L%.1f,%.1f'%(x-t[0]*hw,y-t[1]*hw,x+t[0]*hw,y+t[1]*hw))
    return f'<path id="{name}" class="rm-s-stair" data-layer="stairs" d="{" ".join(L)}"/>'
def pier_flight(part,side,r0,r1,name):
    # treads follow the rows' own 24-sided ring, within the strip beside the pier; side -1/+1: counter-/clockwise end of the part
    n=round((r1-r0)/5); L=[]
    for i in range(1,n):
        r=(r0+(r1-r0)*i/n)/math.cos(math.radians(7.5))
        half=LineString([P(r,part+side*b) for b in (7.5,22.5,30)])   # ring vertices, up to the pier's axis
        g=half.intersection(strip)
        for q in getattr(g,'geoms',[g]):
            if q.length>6: L.append(' '.join(('M' if j==0 else 'L')+'%.1f,%.1f'%p for j,p in enumerate(q.coords)))
    return f'<path id="{name}" class="rm-s-stair" data-layer="stairs" d="{" ".join(L)}"/>'
hexa=lambda x,y,r:f([(x+r*math.sin(math.radians(60*k)),y-r*math.cos(math.radians(60*k))) for k in range(6)])+' Z'
S=[rows('seats.lower',(206,224,242,260)),rows('seats.upper',(333,349.5,366,382.5))]   # fewer than the seats have; under ~14 px apart compose adds lines between
for a,n in zip(range(0,360,60),('e','se','sw','w','nw','ne')):
    S+=[flight(a,203,286,7,f'stair.{n}.lower'),flight(a,316,399,7,f'stair.{n}.upper')]
for a,n in zip(range(0,360,60),('e','se','sw','w','nw','ne')):
    for sd,sn in ((-1,'a'),(1,'b')):
        S+=[pier_flight(a,sd,203,286,f'stair.{n}.pier-{sn}.lower'),pier_flight(a,sd,316,399,f'stair.{n}.pier-{sn}.upper')]
hx=[hexa(*C,15)]+[hexa(*P(47,60*k),23) for k in range(6)]+[hexa(*P(64,30+60*k),9) for k in range(6)]
A=[f'<path id="arena.rosette" class="rm-s-detail" data-layer="landmarks" d="{" ".join(hx)}"/>']
dais=f([(1088+30.5*math.cos(math.radians(15+30*k)),465+30.5*math.sin(math.radians(15+30*k))) for k in range(12)])+' Z'
H=[f'<path id="chamber.dais" class="rm-s-detail" data-layer="landmarks" d="{dais}"/>',
   '<circle id="chamber.light" class="rm-s-detail" data-layer="landmarks" cx="1088" cy="465" r="20"/>',
   '<path id="chamber.steps" class="rm-s-stair" data-layer="stairs" d="M1080,500 L1096,500 M1080,505 L1096,505 M1080,510 L1096,510"/>']
o=open('decor.svg').read()
o=re.sub(r'(<g id="[^"]+" data-name="[^"]+">\n).*?(</g>)',r'\1\2',o,flags=re.S)   # this script draws all of it: start from empty groups
for g,e in (('arena',A),('chambers',H),('stands',S)):
    o=re.sub(r'(<g id="%s"[^>]*>\n)'%g,lambda m:m.group(1)+'\n'.join(e)+'\n',o)
open('out/decor.svg','w').write(o)
