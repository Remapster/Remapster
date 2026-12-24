import re,subprocess,math
from shapely.geometry import Point,LineString,Polygon,MultiLineString
from shapely.ops import unary_union
src=open('decor.svg').read()
G={}
def add(a,x): G.setdefault(a,[]).append(x)
def poly(P,close=False): return 'M'+' L'.join(f'{x:g},{y:g}' for x,y in P)+(' Z' if close else '')
R=lambda v:round(v*2)/2
# ---- water
for a,x0,y0,y1 in(('dock-sandoria',918,WN:=524,794),('dock-kazham',1123,WN,794),('dock-bastok',918,1254,1524),('dock-windurst',1123,1254,1524)):
    add(a,f'<path id="water.{a}" data-layer="water" class="rm-f-water" d="{poly([(x0,y0),(x0+154,y0),(x0+154,y1),(x0,y1)],1)}"/>')
# ---- rings
floors={}
for m in re.finditer(r'<path[^>]*id="(floor-(?:1|2|34|35|36|38|39))"[^>]*?/?>',open('drawing.svg').read()):
    d=re.search(r' d="([^"]+)"',m[0])[1]
    n=[float(v) for v in re.findall(r'-?\d+\.?\d*',d.split('Z')[0])]
    floors[m[1]]=(d,n)
from svgq_floor import F
FL=unary_union(F)
def arc(c,r,a0,a1): # degrees, svg
    n=200; return LineString([(c[0]+r*math.cos(math.radians(a0+(a1-a0)*i/n)),c[1]+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)])
W=(311,1023);C=(678,1023.5);S=(349,1076)
disc=Point(W).buffer(350,128)
def curve(c,r,a,b):
    t0=math.atan2(a[1]-c[1],a[0]-c[0]);t1=math.atan2(b[1]-c[1],b[0]-c[0])
    n=max(2,round(abs(t1-t0)*r/14))
    return [a]+[(R(c[0]+r*math.cos(t0+(t1-t0)*i/n)),R(c[1]+r*math.sin(t0+(t1-t0)*i/n))) for i in range(1,n)]+[b]
def put(name,g,c,r,sweep,snap={}):
    gs=[p for p in getattr(g,'geoms',[g]) if p.length>12]
    for i,p in enumerate(gs):
        a=tuple(round(v) for v in p.coords[0]);b=tuple(round(v) for v in p.coords[-1])
        a=snap.get(a,a);b=snap.get(b,b)
        print(name,i,a,b)
        add('tower',f'<path id="{name}-{i+1}" data-layer="landmarks" class="rm-s-building" d="{poly(curve(c,r,a,b))}"/>')
put('ring.west',arc(W,350,-72,62.4).difference(FL),W,350,1)
near={(829,1063):(829,1072),(826,1072):(829,1072),(827,1072):(829,1072)}
for nm,r in(('outer',188),('inner',156)):
    g=arc(C,r,-170,170).difference(FL).difference(disc)
    put('ring.'+nm,g,C,r,1,near)
o=Point(C).buffer(188,128)
put('ring.south-east',arc(S,439,5,77).difference(o),S,439,1)
# ---- hall dais, boarding canopies
def rect(a,i,x,y,w,h): add(a,f'<path id="{i}" data-layer="landmarks" class="rm-f-paper rm-s-building" d="{poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],1)}"/>')
rect('tower','tower.dais',728,1016,16,16)
for a,x,y in(('dock-sandoria',932,650),('dock-kazham',1137,650),('dock-bastok',1058,1398),('dock-windurst',1262,1398)):
    rect(a,'canopy.'+a[5:],x-6,y-6,12,12)
# ---- stairs
def st(a,name,lines):
    for i,(p,q) in enumerate(lines): add(a,f'<path id="{name}-{i+1}" data-layer="stairs" class="rm-s-stair" d="{poly([p,q])}"/>')
for a,east,south in(('agency-nw',0,0),('agency-ne',1,0),('agency-sw',0,1),('agency-se',1,1)):
    f=lambda x,y:(2195-x if east else x,2048-y if south else y)
    st(a,'stair.'+a+'-upper',[(f(x,963),f(x,984)) for x in range(983,1009,5)])
    st(a,'stair.'+a+'-middle',[(f(x,944),f(x,959)) for x in range(971,1004,5)])
    st(a,'stair.'+a+'-lower',[(f(951,y),f(968,y)) for y in(935,939,943)])
for a,east,south in(('dock-way-nw',0,0),('dock-way-ne',1,0),('dock-way-sw',0,1),('dock-way-se',1,1)):
    f=lambda x,y:(x+205 if east else x,2048-y if south else y)
    for n,x in(('west',966),('east',1017)):
        st(a,f'stair.{a}-{n}',[(f(x+1.5,y),f(x+5.5,y)) for y in(825,829,833)])
for a,x,s in(('dock-sandoria',920,0),('dock-kazham',1125,0),('dock-bastok',1058,1),('dock-windurst',1263,1)):
    st(a,'stair.'+a,[((x,2048-y if s else y),(x+12.5,2048-y if s else y)) for y in(685,689,693)])
st('harbor-bridge','stair.bridge-north',[((x,993.5),(x,1004.5)) for x in range(1072,1123,5)])
st('harbor-bridge','stair.bridge-south',[((x,1043.5),(x,1053.5)) for x in range(1073,1124,5)])
st('residential-way','stair.residential',[((x,1013.5),(x,1034.5)) for x in range(662,712,5)])
st('tower','stair.tower-north',[((x,987.5),(x,1011)) for x in(781.5,786)])
st('tower','stair.tower-south',[((x,1037),(x,1060.5)) for x in(781.5,786)])
def fan(a,n,L,Rr,s0,s1,step):
    L=LineString(L);Q=LineString(Rr);k=round((L.length+Q.length)/2*(s1-s0)/step)
    o=[]
    for i in range(k+1):
        t=s0+(s1-s0)*i/k;p=L.interpolate(t,True);q=Q.interpolate(t,True)
        d=math.dist((p.x,p.y),(q.x,q.y));ux,uy=(q.x-p.x)/d*1.5,(q.y-p.y)/d*1.5
        o.append(((R(p.x+ux),R(p.y+uy)),(R(q.x-ux),R(q.y-uy))))
    st(a,n,o)
fan('qufim-way','stair.qufim',[(654,773),(678,812),(690,836),(707,878),(720,926),(725,962),(726,999)],[(669,763),(689,794),(712,839),(724,870),(733,898),(739,927),(744,960),(746,999)],.01,.98,5.5)
fan('jeuno-way','stair.jeuno',[(726,1049),(725,1086),(724,1094)],[(746,1049),(744,1088),(743,1097)],.04,.98,5.5)
# ---- counters: the counter's front and back edge
for r,x0,x1,l,rt,s in((470,945,995,965,975,0),(495,995,1045,1016,1026,0),(473,1150,1200,1170,1180,0),(498,1200,1250,1221,1231,0),
                 (496,945,995,965,975,1),(471,995,1045,1016,1026,1),(497,1150,1200,1170,1180,1),(472,1200,1250,1221,1231,1)):
    Y=lambda y:2048-y if s else y
    for side,w,e,d in(('west',x0,l,1),('east',x1,rt,-1)):
        w+=2*d
        A=[(w,846),(e-4*d,846),(e,850),(e,858),(e-4*d,862),(w,862)]
        Ai=[(w,850),(e-6*d,850),(e-4*d,852),(e-4*d,856),(e-6*d,858),(w,858)]
        B=[(w,878),(e-11*d,878),(e,887),(e,900)]
        Bi=[(w,882),(e-12.5*d,882),(e-4*d,889),(e-4*d,900)]
        for n,O,I,c in(('dock',A,Ai,None),('hall',B,Bi,(w,900))):
            O=[(x,Y(y)) for x,y in O];I=[(x,Y(y)) for x,y in I]
            fill=O+([(w,Y(900))] if c else [])
            add(f'room-{r}',f'<path id="counter.{r}-{n}-{side}-fill" data-layer="decorations" class="rm-f-paper" d="{poly(fill,1)}"/>')
            add(f'room-{r}',f'<path id="counter.{r}-{n}-{side}" data-layer="decorations" class="rm-s-decoration" d="{poly(O)} {poly(I)}"/>')
out=src
for a,x in G.items():
    m=re.search(rf'(<g id="{a}"[^>]*>\n)',out);assert m,a
    out=out[:m.end()]+'\n'.join('  '+e for e in x)+'\n'+out[m.end():]
open('out/decor.svg','w').write(out);print(sum(map(len,G.values())))
