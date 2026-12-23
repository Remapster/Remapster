import re,math
from shapely.geometry import Polygon,LineString,box
from shapely.ops import unary_union
C=1024
traced=[]
for m in re.finditer(r'<path id="(wall-t\w+)".*? d="([^"]+)"',open('walls.svg').read()):
    p=[tuple(map(float,a.split(','))) for a in re.findall(r'[-\d.]+,[-\d.]+',m[2])]
    if 'Z' in m[2]: p.append(p[0])
    traced.append((m[1],LineString(p)))
groups={}; names={}; lines=[]
def area(g,n): groups[g]=[]; names[g]=n
for g,n in [('shaft','Round shaft'),('west-rooms','West rooms'),('east-rooms','East rooms'),('north-rooms','North rooms'),('south-rooms','South rooms'),('northwest-corridor','North-west corridor'),('northeast-corridor','North-east corridor'),('southwest-corridor','South-west corridor'),('southeast-corridor','South-east corridor'),('lower-northwest','Lower north-west passage'),('lower-southeast','Lower south-east passage'),('entrance','Entrance corridor')]: area(g,n)
arcs={}
def wall(g,p,layer='walls',arc=None):
    if arc: arcs[len(lines)]=arc
    lines.append((g,layer,[tuple(map(int,q)) for q in p]))
nf=[0]
def ring(r):
    r=[(round(x),round(y)) for x,y in r.coords[:-1]]
    return 'M'+' L'.join(f'{x},{y}' for x,y in r)+' Z'
def floor(g,poly,layer):
    for p in getattr(poly,'geoms',[poly]):
        p=p.simplify(0.1); 
        from shapely.geometry.polygon import orient
        p=orient(p); nf[0]+=1
        groups[g].append((layer,f'<path id="floor-{nf[0]}" class="rm-f-floor_built" data-layer="{layer}" d="{" ".join(ring(r) for r in [p.exterior,*p.interiors])}"/>'))
D=5;V=13
def room(g,x,y,doors,layer='walls',s=52,w=D):
    """square with door gaps; doors: side -> (lo,hi)"""
    per=[((x,y),(x+s,y),'N'),((x+s,y),(x+s,y+s),'E'),((x+s,y+s),(x,y+s),'S'),((x,y+s),(x,y),'W')]
    chains=[[per[0][0]]]
    for a,b,k in per:
        if k in doors:
            lo,hi=doors[k]
            if k in 'NS': p,q=(lo,a[1]),(hi,a[1])
            else: p,q=(a[0],lo),(a[0],hi)
            if k in 'SW': p,q=q,p
            chains[-1].append(p); chains.append([q])
        chains[-1].append(b)
    if len(chains)>1: last=chains.pop(); chains[0]=last+chains[0][1:]
    for c in chains: wall(g,c,layer)
def d(c,w=D): return (c-w,c+w)
def cluster(g,x0,y0,extra,upper=None):
    polys=[]
    for i in (0,1):
        for j in (0,1):
            x,y=x0+64*i,y0+64*j
            ds={('E' if i==0 else 'W'):d(y+26),('S' if j==0 else 'N'):d(x+26)}
            ds.update(extra.get((i,j),{})); room(g,x,y,ds); polys.append(box(x,y,x+52,y+52))
    for j in (0,1):
        y=y0+64*j+26; polys.append(box(x0+52,y-V,x0+64,y+V))
        for t in(-V,V): wall(g,[(x0+52,y+t),(x0+64,y+t)])
        x=x0+64*j+26; polys.append(box(x-V,y0+52,x+V,y0+64))
        for t in(-V,V): wall(g,[(x+t,y0+52),(x+t,y0+64)])
    floor(g,unary_union(polys),'floor-L0')
cluster('west-rooms',838,966,{(0,0):{'N':d(864)},(0,1):{'S':d(864)},(1,0):{'E':d(992)},(1,1):{'E':d(1056)}})
cluster('east-rooms',1094,966,{(1,0):{'N':d(1184),'E':(979,1005)},(1,1):{'S':d(1184)},(0,0):{'W':d(992)},(0,1):{'W':d(1056)}})
cluster('north-rooms',966,838,{(0,0):{'W':d(864)},(1,0):{'E':d(864)},(0,1):{'W':d(928),'S':d(992)},(1,1):{'S':d(1056)}})
cluster('south-rooms',966,1094,{(0,1):{'W':d(1184)},(1,1):{'E':d(1184)},(1,0):{'E':d(1120),'N':d(1056)},(0,0):{'N':d(992)}})
# the two rooms at 0 over rooms at -16
for g,lo,x,y in(('west-rooms','lower-northwest',902,966),('east-rooms','lower-southeast',1094,1030)):
    h=box(x+22,y+22,x+30,y+30); floor(g,box(x,y,x+52,y+52).difference(h),'floor-L1')
    wall(g,[(x+22,y+30),(x+30,y+30),(x+30,y+22),(x+22,y+22),(x+22,y+30)])
    room(lo,x+4,y+4,{'N' if y<1000 else 'S':d(x+26)},'walls-hidden',44)
def corr(g,o,i):
    wall(g,o);wall(g,i);floor(g,Polygon(o+i[::-1]),'floor-L0')
m=lambda p,fx,fy:[(2048-x if fx else x,2048-y if fy else y) for x,y in p]
o,i=[(851,966),(851,851),(966,851)],[(877,966),(877,877),(966,877)]
for g,fx,fy in(('northwest-corridor',0,0),('northeast-corridor',1,0),('southwest-corridor',0,1),('southeast-corridor',1,1)): corr(g,m(o,fx,fy),m(i,fx,fy))
o,i=[(915,966),(915,915),(966,915)],[(941,966),(941,941),(966,941)]
corr('lower-northwest',o,i);corr('lower-southeast',m(o,1,1),m(i,1,1))
corr('entrance',[(1210,979),(1267,979),(1267,816)],[(1210,1005),(1293,1005),(1293,816)])
groups['entrance'].append(('context','<path id="floor-90" class="rm-f-floor_built" data-layer="context" d="M1267,816 L1293,816 L1293,782 L1267,782 Z"/>'))
# shaft
g='shaft'; S=lambda p:[(C+x,C+y) for x,y in p]
out=[(-41,-41),(-29,-50),(-16,-55),(0,-58),(16,-55),(29,-50),(41,-41),(50,-29),(55,-16),(58,0),(55,16),(50,29),(41,41),(29,50),(16,55),(0,58),(-16,55),(-29,50),(-41,41),(-50,29),(-55,16),(-58,0),(-55,-16),(-50,-29)]
rim=[(round(45*math.cos(math.radians(a))),round(45*math.sin(math.radians(a)))) for a in range(0,360,15)]
rim=[(-34,-29) if p==(-32,-32) else (34,29) if p==(32,32) else p for p in rim]
r21=[(-8,19),(-15,15),(-19,8),(-21,0),(-19,-8),(-15,-15),(-8,-19),(0,-21),(8,-19),(15,-15),(19,-8),(21,0),(19,8),(15,15),(8,19)]
wall(g,S(out[0:7]),arc=(58,[2,3,4,6]));wall(g,S(out[12:19]),arc=(58,[2,3,4,6]));wall(g,S(out[8:11]),arc=(58,[1,2]));wall(g,S(out[20:23]),arc=(58,[1,2]))
wall(g,S(rim+rim[:1]),arc=(45,[6,12,18,24]))
for a in(out[6:9],out[10:13],out[18:21],[*out[22:],out[0]]): wall(g,S(a),'walls-hidden',(58,[2]))
for s in(1,-1):
    wall(g,S([(-41*s,-41*s),(-35*s,-29*s)]));wall(g,S([(-55*s,-16*s),(-44*s,-12*s)]));wall(g,S([(-55*s,16*s),(-44*s,12*s)]))
yr=lambda x:43
wall(g,S([(-8,44)]+r21+[(8,44)]),arc=(21,[8,15]))
wall(g,S([(-15,-55),(-12,-44)][0:0] or [(-16,-55),(-12,-44)]),'walls-hidden')
wall(g,S([(16,-55),(12,-44)]),'walls-hidden');wall(g,S([(-16,55),(-12,44)]),'walls-hidden');wall(g,S([(-8,44),(-8,57)]),'walls-hidden')
wall(g,S([(-11,11),(-14,6),(-15,0),(-14,-6),(-11,-11),(-6,-14),(0,-15),(6,-14),(11,-11),(14,-6),(15,0),(14,6),(11,11)]),arc=(15,[6,12]))
a0=[(-70,-45),(-58,-45),(-47,-42),(-41,-41)];b0=[(-70,-19),(-58,-19),(-55,-16)]
O=Polygon(out);R=Polygon(rim);ann=O.difference(R)
floor(g,Polygon(S(out)),'floor-L0')
sh=lambda P:__import__('shapely').affinity.translate(P,C,C)
import shapely.affinity
for sw in(0,1):
    for fx in(1,-1):
        for fy in(1,-1):
            t=lambda p:[((y*fx,x*fy) if sw else (x*fx,y*fy)) for x,y in p]
            wall(g,S(t(a0)));wall(g,S(t(b0)))
            floor(g,Polygon(S(t(a0+[(-50,-29)]+b0[::-1]))),'floor-L0')
low=[Polygon([(-41,-41),(-29,-50),(-16,-55),(-12,-43),(-22,-39),(-34,-29)]),Polygon([(41,-41),(29,-50),(16,-55),(12,-43),(22,-39),(32,-32)]),
 Polygon([(-41,41),(-29,50),(-16,55),(-12,43),(-22,39),(-32,32)]),
 Polygon(r21+[(8,43),(12,43),(22,39),(34,29),(41,41),(29,50),(16,55),(0,58),(-8,57)])]
for p in low: floor(g,sh(p),'floor-L1')
floor(g,sh(ann),'floor-L2')
for s in(1,-1): floor(g,sh(Polygon([(s*x,s*y) for x,y in[(-41,-41),(-50,-29),(-55,-16),(-43,-12),(-39,-22),(-34,-29)]])),'floor-L3')
# ids: the traced line each runs along
cand=[]
for k,(gg,l,p) in enumerate(lines):
    b=LineString(p).buffer(3.5)
    for i,t in traced:
        n=t.intersection(b).length
        if n>.4*t.length or n>.5*LineString(p).length: cand.append((-n,k,i))
ids={};used=set()
for n,k,i in sorted(cand):
    if k not in ids and i not in used: ids[k]=i;used.add(i)
n=0
for k,(gg,l,p) in enumerate(lines):
    if k not in ids: n+=1;ids[k]=f'wall-{n}'
    closed=p[0]==p[-1]; q=p[:-1] if closed else p
    if k in arcs:
        r,st=arcs[k]; body=f'M{q[0][0]},{q[0][1]}'; f=0
        if r==21: body+=f' L{q[1][0]},{q[1][1]}'; 
        for j in [x for x in st] if r==21 else st:
            body+=f' A{r},{r} 0 0 1 {p[j][0]},{p[j][1]}'
        if r==21: body+=f' L{q[-1][0]},{q[-1][1]}'
        if closed: body+=' Z'
        groups[gg].append((l,f'<path id="{ids[k]}" class="rm-s-wall_built" data-layer="{l}" d="{body}"/>')); continue
    groups[gg].append((l,f'<path id="{ids[k]}" class="rm-s-wall_built" data-layer="{l}" d="M'+' L'.join(f'{x},{y}' for x,y in q)+(' Z' if closed else '')+'"/>'))
src=open('drawing.svg').read().split('</svg>')[0]
for gg,els in groups.items():
    order=['floor-L0','context','floor-L1','floor-L2','floor-L3','walls-hidden','walls']
    src+=f'<g id="{gg}" data-name="{names[gg]}">\n'+'\n'.join(e for _,e in sorted(els,key=lambda e:order.index(e[0])))+'\n</g>\n'
open('out/drawing.svg','w').write(src+'</svg>\n')
print(len(lines),'lines',n,'own')
