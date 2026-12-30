import re,random,subprocess
from shapely.geometry import LineString,Polygon,Point
from shapely.ops import unary_union
random.seed(4)
s=subprocess.run(['git','show','HEAD:./out/drawing.svg'],capture_output=True,text=True).stdout
assert s
src=open('mapgen-artifacts/build.py').read()
K=eval(re.search(r"^K=(\[.*?\])\nparts",src,re.S|re.M)[1])
num=lambda t:[tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',t)]
d=lambda p,z=0:'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in p)+(' Z' if z else '')
old={m[1]:Polygon(num(m[2])) for m in re.finditer(r'id="(wall-1\d\d)"[^>]*data-pit="1" d="([^"]*)"',s)}
print('old pits',len(old))
ends=[p for k in K for p in (num(k)[0],num(k)[-1])]
lines=[LineString(num(k)) for k in K]
def free(p,i): return all(l.distance(Point(p))>1.5 for j,l in enumerate(lines) if j!=i)
parts=[]
for i,ln in enumerate(lines):
    a=2.8 if free(ln.coords[0],i) else 0; b=2.8 if free(ln.coords[-1],i) else 0
    L=ln.length; n=max(2,int(L//8))
    ps=[ln.interpolate(a+(L-a-b)*j/n) for j in range(n+1)]
    rs=[random.uniform(6.1,6.8) for _ in ps]
    parts+=[unary_union([p.buffer(r),q.buffer(t)]).convex_hull for p,q,r,t in zip(ps,ps[1:],rs,rs[1:])]
U=unary_union(parts).buffer(1.5).buffer(-1.5)
new={}
for g in U.geoms:
    k=max(old,key=lambda k:old[k].intersection(g).area)
    assert k not in new,k
    pts=[(round(x),round(y)) for x,y in Polygon(g.exterior).simplify(.8).exterior.coords][:-1]
    new[k]=Polygon(pts); assert new[k].is_valid
    if len(g.interiors): print('ring closed',k,[round(Polygon(r).area) for r in g.interiors])
print('new pits',len(new),set(old)-set(new))
ks=list(new)
for i,a in enumerate(ks):
    for b in ks[i+1:]:
        q=new[a].distance(new[b])
        if q<20: print('gap',a,b,round(q,1),'was',round(old[a].distance(old[b]),1))
PG=unary_union(list(new.values()))
for k,g in new.items(): s=re.sub(rf'(id="{k}"[^>]* d=")[^"]*',lambda m:m[1]+d(list(g.exterior.coords)[:-1],1),s)
# F001: one shared point, no step
s=s.replace('L1377,946 L1408,956"/>','L1377,946 L1408,957"/>').replace('d="M1408,956 L1408,960 L1437,952','d="M1408,957 L1437,952').replace('L1437,952 L1408,960 L1408,956 L1377,946','L1437,952 L1408,957 L1377,946')
# plateau: bare paper inside a full outline (F-05)
s=s.replace(' data-unreached="1"','')
pl=num(re.search(r'id="ledge-14"[^>]* d="([^"]*)"',s)[1])
plateau=Polygon(pl+[(1254,1135),(1254,1115)]); assert plateau.is_valid
# ledges end on the new pits
def cut(m):
    if m[1]=='ledge-14':
        assert True
    ln=LineString(num(m[3])); g=ln.difference(PG)
    gs=[x for x in getattr(g,'geoms',[g]) if x.length>4]
    if len(gs)!=1: print('split',m[1],[(round(x.length),x.coords[0],x.coords[-1]) for x in gs])
    if len(gs)==0: return m[0]
    out=[]
    for i,g in enumerate(gs):
        p=[(round(x),round(y)) for x,y in g.coords]; p=[q for j,q in enumerate(p) if j==0 or q!=p[j-1]]
        out.append(f'<path id="{m[1]}{"" if i==0 else "."+str(i)}"{m[2]}d="{d(p)}"/>')
    return '\n'.join(out)
s=re.sub(r'<path id="(ledge-[^"]*)"([^>]*?)d="([^"]*)"/>',cut,s)
# floor
m=re.search(r'(id="floor-1"[^>]* d=")([^"]*)',s)
rings=[num(r) for r in m[2].split('M')[1:]]
F=Polygon(rings[0]); 
keep=[r for r in rings[1:] if not any(old[k].symmetric_difference(Polygon(r)).area<25 for k in old)]
print('holes',len(rings)-1,'kept',len(keep))
for r in keep: F=F.difference(Polygon(r))
F=F.difference(PG).difference(plateau)
gs=sorted(getattr(F,'geoms',[F]),key=lambda g:-g.area); print('floor pieces',[(round(g.area),[round(v) for v in g.bounds]) for g in gs])
G=[g for g in gs if g.area>30]
fd=lambda g:' '.join(d(list(r.coords)[:-1],1) for r in [g.exterior,*g.interiors])
s=s.replace(m[0],m[1]+fd(G[0]))
assert len(G)==1
# arena
A=num('677,660 670,654 666,659 659,659 653,655 644,655 640,658 630,659 617,648 616,638 612,632 602,627 596,627 590,621 585,614 582,609 585,602 590,604 596,599 602,599 606,596 615,600 616,595 613,590 618,585 620,577 630,567 634,567 641,576 645,577 648,588 658,598 668,599 674,604 678,602 682,608 679,609 678,620 675,624 675,633 679,638 678,651 687,656')
W=num('672,693 671,687 673,682 677,677 679,670 678,663 677,660'); E=num('684,693 681,686 682,679 686,672 689,663 687,656')
way=W[:-1]+E[:-1][::-1]; arena=[W[-2]]+A+[E[-2]]
print('valid',Polygon(way).is_valid,Polygon(arena).is_valid,round(Polygon(arena).area/.64),'yalm2')
w=lambda i,p:f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d(p)}"/>\n'
f=lambda i,p:f'<path id="{i}" class="rm-f-floor_field" data-layer="floor-L0" d="{d(p,1)}"/>\n'
grp='<g id="north-west-spur" data-name="Way to the arena">\n'+f('floor-12',way)+w('wall-130',W)+w('wall-131',E)+w('wall-132',[W[0],E[0]])+w('wall-133',[W[-2],E[-2]])+'</g>\n<g id="arena" data-name="Arena of Achuka">\n'+f('floor-13',arena)+w('wall-134',A)+'</g>\n'
s,n=re.subn(r'<g id="north-west-spur".*?</g>\n',lambda m:grp,s,flags=re.S); assert n==1
open('out/drawing.svg','w').write(s)
