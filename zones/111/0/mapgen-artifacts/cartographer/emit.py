import sys; sys.path.insert(0,'scratch')
from make import *
from lxml import etree
WALL,BUILT,WATER='rm-s-wall','rm-s-wall_built','rm-s-water_edge'
ring=LineString(F.exterior.coords)
# --- interior cliffs: one line per cliff, ends joined to what they run into
inner.sort(key=lambda t:-t[1].length)
kept=[]
for lev,l in inner:
    for k in kept:
        l=l.difference(k.buffer(4.5)) if l.distance(k)<4.5 else l
        if l.geom_type=='MultiLineString': l=max(l.geoms,key=lambda q:q.length)
    if l.length>10: kept.append(l)
RAMPS=[]
def endfix(l,i):
    c=list(l.coords); p=Point(c[i]); q=ring.interpolate(ring.project(p)); best=(p.distance(q),q)
    for k in kept:
        if k is l: continue
        r=k.interpolate(k.project(p))
        if p.distance(r)<best[0] and k.project(r)>12 and k.length-k.project(r)>12: best=(p.distance(r),r)
    if best[0]<9:
        return best[1]
    RAMPS.append((round(p.x),round(p.y))); return None
rd=lambda p:(round(p[0]),round(p[1]))
# the flanks of the ramps: the pair of lines moved 1.5 px apart, so that the way between them stays open when drawn
def spread(l,others):
    out=[]
    for x,y in l.coords:
        p=Point(x,y); s=min(l.project(p),l.length-l.project(p)); k,d=min(((o,o.distance(p)) for o in others),key=lambda t:t[1])
        e=min((Point(l.coords[i]) for i in (0,-1)),key=p.distance)
        free=ring.distance(e)>9 and min(o.distance(e) for o in others)>6
        if free and s<45 and 4<d<13:
            q=k.interpolate(k.project(p)); w=1.5*min(1,(45-s)/15)/d; x+=(x-q.x)*w; y+=(y-q.y)*w
        out.append((x,y))
    return LineString(out)
kept=[spread(l,[o for o in kept if o is not l]) for l in kept]
fixed=[]; J=[]
for l in kept:
    a,b=endfix(l,0),endfix(l,-1)
    c=list(l.coords)
    if a: c=[rd(a.coords[0])]+c[1:]
    if b: c=c[:-1]+[rd(b.coords[0])]
    fixed.append(c); J+= [rd(q.coords[0]) for q in (a,b) if q]
print('free ends (ramps)',RAMPS); print('joins',J)
def simp(c,tol=TOL):
    c=[rd(p) for p in LineString(c).simplify(tol).coords]
    o=[c[0]]
    for p in c[1:]:
        if p!=o[-1]: o.append(p)
    return o
# outer ring, split at joins
cuts=sorted({ring.project(Point(p)) for p in J if ring.distance(Point(p))<1.5})
arcs=[]
for a,b in zip(cuts,cuts[1:]+[cuts[0]+ring.length]):
    if b<=ring.length: s=list(substring(ring,a,b).coords)
    else: s=list(substring(ring,a,ring.length).coords)+list(substring(ring,0,b-ring.length).coords)[1:]
    near=lambda p:min(J,key=lambda j:(j[0]-p[0])**2+(j[1]-p[1])**2)
    s=[near(s[0])]+s[1:-1]+[near(s[-1])]
    arcs.append(simp(s))
ins=[simp(c) for c in fixed]
joined=[p for a in arcs for p in a[:-1]]
FL=Polygon(joined).buffer(0); assert FL.geom_type=='Polygon',FL.geom_type
print('floor points',len(joined),'area',FL.area)
# joins on a cliff (not on the ring) must be vertices of it
for i,c in enumerate(ins):
    for j in J:
        l=LineString(c)
        if j in c or l.distance(Point(j))>3: continue
        if FL.exterior.distance(Point(j))<1: continue
        d=l.project(Point(j)); k=next(n for n in range(1,len(c)) if l.project(Point(c[n]))>=d); c.insert(k,j)
# --- the gate of Fei'Yin
wx,ex,gy=1239,1257,585
top=FL.intersection(LineString([(1248,480),(1248,560)])).bounds[1]
def hit(y,side):
    b=FL.intersection(LineString([(1100,y),(1400,y)])).bounds; return round(b[0] if side<0 else b[2])
ytop=lambda x: round(FL.intersection(LineString([(x,480),(x,560)])).bounds[1])
gateW=[[(hit(gy,-1),gy),(wx,gy),(wx,ytop(wx))],[(hit(gy,1),gy),(ex,gy),(ex,ytop(ex))]]
tunnel=Polygon([(wx,566),(wx,ytop(wx)),(ex,ytop(ex)),(ex,566)])
# --- past the exits
XX,RX,BY=822,590,1550
past={'xarcabard-road':FL.intersection(box(690,740,XX,840)),'ranguemont-tunnel':FL.intersection(box(540,1300,RX,1340)),
      'batallia-tunnel':FL.intersection(box(1000,BY,1070,1600)),'feiyin-gate':tunnel}
main=FL.difference(unary_union([p.buffer(.01) for p in past.values()]))
main=largest(main)
# openings: outer walls end at the zone's own end
OPEN=unary_union([box(690,760,705.2,800),box(540,1310,558.5,1340),box(1020,1585,1050,1600),box(wx,ytop(1248)-12,ex,ytop(1248)+12)])
T=[]
for m in re.finditer(r'<path id="wall-(t\w+)"[^>]*? d="([^"]+)"',(R/'walls.svg').read_text()):
    pts=[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',m[2])]
    if len(pts)>1: T.append((m[1],LineString(pts)))
print('traced',len(T)); used=set(); n={}
def ident(kind,c):
    b=LineString(c).buffer(3); best=(6,None)
    for t,l in T:
        if t in used: continue
        o=l.intersection(b).length
        if o>best[0] and o>.6*l.length: best=(o,t)
    if best[1]: used.add(best[1]); return f'{kind}-{best[1]}'
    n[kind]=n.get(kind,0)+1; return f'{kind}-{n[kind]}'
G={}
ALL=[]
def add(area,layer,cls,c,kind,closed=False):
    c=[rd(p) for p in c]
    if layer=='walls': ALL.append(LineString(c+(c[:1] if closed else [])))
    d='M'+' L'.join(f'{x},{y}' for x,y in c)+('Z' if closed else '')
    G.setdefault(area,[]).append(f'<path id="{ident(kind,c)}" class="{cls}" data-layer="{layer}" d="{d}"{"@J%d@"%(len(ALL)-1) if layer=="walls" else ""}/>')
def poly(area,layer,p,cls='rm-f-floor_field'):
    n['floor']=n.get('floor',0)+1
    d=''.join('M'+' L'.join('%d,%d'%rd(q) for q in r.coords[:-1])+'Z' for r in [p.exterior,*p.interiors])
    G.setdefault(area,[]).append(f'<path id="floor-{n["floor"]}" class="{cls}" fill-rule="evenodd" data-layer="{layer}" d="{d}"/>')
def area(c):
    p=LineString(c).interpolate(.5,normalized=True); x,y=p.x,p.y
    if x>1140 and y<815: return 'feiyin-basin'
    if x<1000 and y<1000 and not (x<790 and y>850): return 'xarcabard-road'
    if x<960 and y<1150: return 'western-heights'
    if x<855: return 'ranguemont-road'
    if y>1240: return 'southern-canyon'
    if x>1140: return 'eastern-shore'
    return 'central-terraces'
PIT=[]
for p in pits: PIT.append(Polygon(simp(p.buffer(1).exterior.coords,1)))
poly('glacier-floor','floor-L0',main.difference(unary_union(PIT)))
for a,p in past.items(): poly(a,'context',largest(p),'rm-f-floor_built' if a=='feiyin-gate' else 'rm-f-floor_field')
for a in arcs:
    l=LineString(a).difference(OPEN)
    l=linemerge(l) if l.geom_type=='MultiLineString' else l
    for q in getattr(l,'geoms',[l]):
        if q.length>1: add(area(q.coords),'walls',WALL,q.coords,'wall')
for c in ins: add(area(c),'walls',WALL,c,'ledge')
for c in gateW: add('feiyin-gate','walls',BUILT,c,'wall')
for p,nm in zip(PIT,PIT): add(area(p.exterior.coords),'walls',WATER,p.exterior.coords[:-1],'ledge',True)
S={'psoxja-tower-west':((749,881,755,897),'v',912),'psoxja-tower-north':((1101,881,1107,897),'v',904),'psoxja-tower-middle':((1005,1041,1011,1057),'v',0),
   'psoxja-tower-east':((1201,1037,1217,1043),'h',0),'psoxja-tower-southwest':((849,1197,865,1203),'h',0),'psoxja-tower-south':((1069,1311,1075,1327),'v',0)}
for a,(b,o,_) in S.items():
    B=box(*b); poly(a,'context',B,'rm-f-floor_built')
    if a!='psoxja-tower-north':
        c=B.intersection(main); c=largest(c)
        if c.area>10: poly(a,'floor-L1',box(*c.bounds) if a not in ('psoxja-tower-west','psoxja-tower-south') else c)
    x0,y0,x1,y1=b
    for c in ([[(x0,y0),(x0,y1)],[(x1,y0),(x1,y1)]] if o=='v' else [[(x0,y0),(x1,y0)],[(x0,y1),(x1,y1)]]): add(a,'walls-hidden',BUILT,c,'wall')
NAME={'glacier-floor':'Beaucidine Glacier','xarcabard-road':'Road to Xarcabard','ranguemont-tunnel':'Tunnel to Ranguemont Pass','batallia-tunnel':'Tunnel to Batallia Downs',
 'feiyin-gate':"Gate of Fei'Yin",'feiyin-basin':"Fei'Yin Basin",'western-heights':'Western Heights','ranguemont-road':'Road to Ranguemont Pass','southern-canyon':'Southern Canyons',
 'eastern-shore':'Eastern Shore','central-terraces':'Central Terraces'}
from xml.sax.saxutils import quoteattr
src=(R/'drawing.svg').read_text()
i=src.rindex('</svg>')
out=src[:i]+''.join(f'<g id="{a}" data-name={quoteattr(NAME.get(a) or a.replace("psoxja-tower-","Pso\'Xja Tower, "))}>\n'+'\n'.join(v)+'\n</g>\n' for a,v in sorted(G.items(),key=lambda t:t[0]!='glacier-floor'))+src[i:]
jo={}
for t,l in T:
    if t in used: continue
    b,i=max((l.intersection(a.buffer(3)).length,i) for i,a in enumerate(ALL))
    if b>.7*l.length: jo.setdefault(i,[]).append('wall-'+t)
out=re.sub('@J(\\d+)@',lambda m:(' data-joined="'+' '.join(jo[int(m[1])])+'"') if int(m[1]) in jo else '',out)
(R/'out/drawing.svg').write_text(out)
print({a:len(v) for a,v in G.items()},'traced ids kept',len(used))
