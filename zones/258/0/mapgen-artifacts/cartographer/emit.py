import pickle,re
from shapely.geometry import box,Polygon,LineString,MultiLineString,Point
from shapely.ops import unary_union,linemerge
F,B=pickle.load(open('scratch/fb.pkl','rb'))
def parts(g): return [p for p in (g.geoms if hasattr(g,'geoms') else [g]) if not p.is_empty]
def polys(g): return [p for p in parts(g) if p.geom_type=='Polygon']
def lines(g):
    L=[p for p in parts(g) if p.geom_type=='LineString']
    return parts(linemerge(L)) if len(L)>1 else L
FR=box(0,0,1984,2048); EDGE=box(0,0,1983.9,2048)
# exits: (box beyond the zone line, context box)
EX={'z762':box(200,676,256,692),'z764':box(944,740,1000,756),'z760':box(816,1444,860,1460),'z766':box(1420,612,1472,628),'z768':box(1712,1252,1760,1268)}
CTX={'z762':(224,680,256,688),'z764':(944,744,976,752),'z760':(816,1448,848,1456),'z766':(1440,616,1472,624),'z768':(1712,1256,1744,1264)}
lone=box(980,1350,1110,1482); store=box(345,716,398,780)
F=F.difference(box(1752,1300,1770,1350)).intersection(FR); B=unary_union(polys(B.intersection(FR)))
F=unary_union(polys(F.union(box(340,744,343,752))))
Fm=F.difference(unary_union([*EX.values(),lone,store]))
Fm=unary_union(polys(Fm))
# groups by block
def sector(p):
    c=p.envelope.centroid; x,y=c.x,c.y
    if lone.contains(c): return 'lone-hall'
    if store.contains(c): return 'storage-chamber'
    if 918<x<1112 and 780<y<844: return 'long-hall'
    if x<632: return 'northwest-halls' if y<590 else 'west-waterways' if y<970 else 'southwest-halls'
    if x<1016: return 'north-halls-west' if y<720 else 'central-west-waterways' if y<1220 else 'southwest-halls'
    if x<1400: return 'north-halls-east' if y<720 else 'central-east-waterways'
    if x<1790: return 'northeast-halls' if y<590 else 'east-waterways' if y<1000 else 'southeast-halls'
    return 'far-east-north' if y<750 else 'far-east-south'
NAMES={k:k.replace('-',' ').capitalize() for k in ['northwest-halls','north-halls-west','north-halls-east','northeast-halls','far-east-north','west-waterways','central-west-waterways','long-hall','central-east-waterways','east-waterways','far-east-south','southwest-halls','southeast-halls','lone-hall','storage-chamber']}
regs={}
for p in polys(B): regs.setdefault(sector(p),[]).append(p.buffer(4,join_style=2))
regs={k:unary_union(v) for k,v in regs.items()}
# order-free: take away overlaps, give what is left over (exit tunnels) to the nearest
done=None
for k in regs:
    if done is not None: regs[k]=regs[k].difference(done)
    done=regs[k] if done is None else done.union(regs[k])
rest=Fm.difference(done)
for p in polys(rest):
    k=min(regs,key=lambda k:regs[k].distance(p.centroid) if k not in('lone-hall','storage-chamber') else 1e9)
    regs[k]=regs[k].union(p.buffer(1,join_style=2))
tr=[]
for m in re.finditer(r'<path id="wall-(t\w+)"[^>]* d="([^"]+)"',open('walls.svg').read()):
    c=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[2])]
    if len(c)>1: tr.append((m[1],LineString(c)))
used=set(); n=[0]
def ident(l,kind):
    best=None;bf=l.buffer(2.2)
    for t,g in tr:
        if t in used or not g.envelope.intersects(bf): continue
        o=g.intersection(bf).length
        if o>.6*g.length and o>.5*l.length and o>8 and (best is None or o>best[0]): best=(o,t)
    if best: used.add(best[1]); return f'{kind}-{best[1]}'
    n[0]+=1; return f'{kind}-{n[0]}'
def simp(c):
    c=[(int(round(x)),int(round(y))) for x,y in c]
    closed=c[0]==c[-1]
    ch=True
    while ch and len(c)>2:
        ch=False
        for i in range(1,len(c)-1):
            a,m,b=c[i-1:i+2]
            if (m[0]-a[0])*(b[1]-m[1])==(m[1]-a[1])*(b[0]-m[0]): c.pop(i);ch=True;break
    if closed and len(c)>4:
        a,m,b=c[-2],c[0],c[1]
        if (m[0]-a[0])*(b[1]-m[1])==(m[1]-a[1])*(b[0]-m[0]): c=c[1:-1]+[c[1]]
    return c
def dl(l):
    c=simp(l.coords); z=c[0]==c[-1]
    return 'M'+' L'.join(f'{x},{y}' for x,y in (c[:-1] if z else c))+(' Z' if z else '')
def dp(p): return ' '.join('M'+' L'.join(f'{x},{y}' for x,y in simp(r.coords)[:-1])+' Z' for r in [p.exterior,*p.interiors])
G={}
fl=[0]
def floor(k,p,layer='floor-L0'):
    fl[0]+=1; G.setdefault(k,[]).append(f'<path id="floor-{fl[0]}" class="rm-f-floor_built" data-layer="{layer}" d="{dp(p)}" fill-rule="evenodd"/>'.replace(' fill-rule="evenodd"/>','/>'))
def wall(k,l,kind,un=False,layer='walls'):
    if l.length<2: return
    G.setdefault(k,[]).append(f'<path id="{ident(l,kind)}" class="rm-s-wall_built" data-layer="{layer}"{" data-unreached=%s1%s"%(chr(34),chr(34)) if un else ""} d="{dl(l)}"/>')
BR={620:box(1768,616,1800,624),1004:box(1768,1000,1800,1008)}
L1=unary_union(list(BR.values()))
exitline=unary_union([b.buffer(.2,join_style=2) for b in EX.values()])
mainlines=Fm.boundary.intersection(EDGE).difference(exitline)
Bw=B.boundary.intersection(EDGE).difference(Fm.union(F.intersection(unary_union([lone,store]))).buffer(.01,join_style=2))
Bw=Bw.difference(unary_union(list(EX.values())))
for k,r in regs.items():
    un=k in('lone-hall','storage-chamber')
    base=F.intersection(r) if un else Fm.intersection(r)
    fb=base
    for p in polys(fb.difference(L1)): floor(k,p)
    e=(F.boundary.intersection(r) if un else mainlines.intersection(r))
    # the bridges of the two crossings: solid upper edges, lower walls hidden
    for y,br in BR.items():
        if br.intersects(r) and r.contains(br.centroid):
            y0,y1=br.bounds[1],br.bounds[3]
            floor(k,box(1780,y0,1788,y1)); floor(k,br,'floor-L1')
            e=unary_union([e,LineString([(1768,y0),(1800,y0)]),LineString([(1768,y1),(1800,y1)])])
            wall(k,LineString([(1780,y0),(1780,y1)]),'wall',layer='walls-hidden'); wall(k,LineString([(1788,y0),(1788,y1)]),'wall',layer='walls-hidden')
    # T-joins: keep the upper edges whole
    for l in lines(e): wall(k,l,'ledge',un)
    for l in lines(Bw.intersection(r)): wall(k,l,'wall',un)
i=0
for z,b in CTX.items():
    k=min(regs,key=lambda k:regs[k].distance(box(*b).centroid))
    fl[0]+=1; G[k].append(f'<path id="floor-{fl[0]}" class="rm-f-floor_built" data-layer="context" d="{dp(box(*b))}"/>')
# the arena
A='arena'; NAMES[A]='Arena'
S=lambda pts:pts+[(x,2968-y) for x,y in reversed(pts)]
west=[(1797,1424),(1790,1427),(1772,1439),(1760,1458),(1756,1466),(1756,1480),(1724,1480)]
div=[(1832,1424),(1827,1446)]
inner=[(1840,1448),(1851,1459),(1858,1476)]
outer=[(1832,1424),(1860,1440),(1876,1470)]
reach=Polygon(S([(1832,1424)]+west)+[(1827,1522)]+[(x,2968-y) for x,y in inner]+inner[::-1]+[(1827,1446)])
co=S([(1811,1448),(1801,1451),(1790,1459),(1783,1470),(1780,1480)]); ci=S([(1811,1457),(1806,1458),(1797,1466),(1791,1476)])
left=Polygon(co+ci[::-1])
right=Polygon([(3632-x,y) for x,y in co+ci[::-1]])
fin=reach.difference(left).difference(right)
gal=Polygon(S(outer)+[(1827,1522)]+[(x,2968-y) for x,y in inner]+inner[::-1]+[(1827,1446)])
for p in polys(fin): floor(A,p)
floor(A,gal)
wall(A,LineString([(1832,1424)]+S(west)+[(1832,1544)]),'wall')
for h in (left,right): wall(A,LineString(h.exterior.coords),'ledge')
wall(A,LineString([(1832,1426),(1827,1446)]+inner+[(x,2968-y) for x,y in reversed(inner)]+[(1827,1522),(1832,1542)]),'ledge')
wall(A,LineString(S(outer)),'wall',True)
# the gilded chamber behind the sealed slab
C='gilded-chamber'; NAMES[C]='Gilded chamber'
ch=unary_union([box(1752,1320,1756,1328),box(1756,1308,1812,1340)])
floor(C,ch)
wall(C,LineString([(1752,1320),(1756,1320),(1756,1308),(1812,1308),(1812,1340),(1756,1340),(1756,1328),(1752,1328)]),'wall',True)
pre=open('drawing.svg').read(); head=pre[:pre.rindex('</svg>')]
out=head+''.join(f'<g id="{k}" data-name="{NAMES[k]}">\n'+'\n'.join(v)+'\n</g>\n' for k,v in G.items())+'</svg>\n'
open('out/drawing.svg','w').write(out)
print({k:len(v) for k,v in G.items()},'traced ids',len(used),'of',len(tr),'own',n[0])
