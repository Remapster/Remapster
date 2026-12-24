import re,json,math
from shapely.geometry import Polygon,LineString,box
from shapely.ops import unary_union
D=open('drawing.svg').read();t=open('out/decor.svg').read()
P=lambda s:[(float(a),float(b)) for a,b in re.findall(r'(-?[\d.]+),(-?[\d.]+)',s)]
d=lambda p,c=True:'M'+' L'.join(f'{x:g},{y:g}' for x,y in p)+(' Z' if c else '')
rnd=lambda g:[(round(x*2)/2,round(y*2)/2) for x,y in g]
fl=[]
for m in re.finditer(r'<path id="floor-\d+"[^>]*? d="([^"]+)"',D):
    A=None
    for s in re.split(r'(?=M)',m[1]):
        p=P(s)
        if len(p)>2:
            q=Polygon(p).buffer(0);A=q if A is None else A.symmetric_difference(q)
    fl.append(A)
floor=unary_union(fl)
def attr(id): return re.search(rf'<path id="{re.escape(id)}"[^>]*/>',t)[0]
def split(name,river,hole,clip):
    global t
    f=attr(name);e=attr(name+'.edge')
    old=Polygon(P(f)).buffer(0)
    pool=Polygon(P(hole)).buffer(-1,join_style=2)
    r=old.intersection(clip).simplify(.6)
    if r.geom_type!='Polygon': r=max(r.geoms,key=lambda g:g.area)
    pc=rnd(pool.exterior.coords)[:-1]
    # the banks: old edge beyond the wall
    b=LineString(P(e)).intersection(clip);b=list(b.geoms) if hasattr(b,'geoms') else [b]
    b=[g for g in b if g.length>40]
    L=[f'<path id="{name}" data-layer="water" class="rm-f-water" d="{d(pc)}"/>',f'<path id="{name}.edge" data-layer="water" class="rm-s-water_edge" d="{d(pc)}"/>',
       f'<path id="{river}" data-layer="water" class="rm-f-water" d="{d(rnd(r.exterior.coords)[:-1])}"/>']
    for i,g in enumerate(b): L.append(f'<path id="{river}.edge{i or ""}" data-layer="water" class="rm-s-water_edge" d="{d(rnd(g.coords),False)}"/>')
    for m in re.findall(rf'<path id="{re.escape(name)}\.edge\d+"[^>]*/>\n',t):
        g=LineString(P(m)).intersection(clip)
        if g.length>40: L.append(f'<path id="{river}.edge{len(L)}" data-layer="water" class="rm-s-water_edge" d="{d(rnd(g.coords),False)}"/>')
        t=t.replace(m,'')
    t=t.replace(e+'\n','').replace(f,'\n'.join(L));print(name,len(b),len(L))
split('water.gemini','water.gemini-river','1408,879 1413,874 1413,854 1431,846 1437,850 1436,886 1428,888 1410,884 1394,888 1392,883 1394,881',box(1437,700,1800,1000))
split('water.hidden-north','water.hidden-north-stream','718,1385 726,1388 733,1385 743,1385 752,1382 761,1388 759,1396 751,1405 745,1402 743,1396 740,1393 732,1393 730,1400 733,1405 733,1411 723,1418 717,1417 711,1411 710,1396 711,1390',Polygon([(300,1200),(714,1200),(714,1380),(707,1386),(706,1400),(300,1400)]))
# the wood south of Hidden Valley
LX=744;LY=1568
trees=[]
for m in re.finditer(r'<use id="(canopy-\d+)"[^>]*? x="([\d.]+)" y="([\d.]+)" width="([\d.]+)"',t):
    s=float(m[4])/60;trees.append((float(m[2])+30*s,float(m[3])+54*s,m[1]))
def crown(x,y,s): return unary_union([box(x-26*s,y-47*s,x+25*s,y-13*s),box(x-5*s,y-16*s,x+5*s,y+1)])
import random
water=unary_union([Polygon(P(m)).buffer(0) for m in re.findall(r'rm-f-(?:water|pond)" d="([^"]+)"',t)])
base=unary_union([floor.buffer(3),water.buffer(4)])
P0=[(x,y,s) for y in range(1500,1602,3) for x in range(596,840,3) for s in (1,.92) if not crown(x,y,s).intersects(base) and all(math.hypot(x-a[0],y-a[1])>=38 for a in trees)]
LX,LY=735,1580
no=unary_union([floor.buffer(1.5),water.buffer(4),box(534,LY-3,LX+3,LY+3),box(LX-2,1440,LX+2.5,LY)])
wood=[(761,1501,.9),(708,1565,.9),(604,1568,.95),(637,1571,.92),(670,1571,.92),(763,1597,.9)]
for q in wood: assert not crown(*q).intersects(unary_union([floor.buffer(.5),water.buffer(3)])),q
wood.sort(key=lambda q:q[1])
print(len(wood),wood)
L=[f'<use id="canopy-s{i+1}" data-layer="decorations" href="#rm-canopy" x="{x-30*s:.1f}" y="{y-54*s:.1f}" width="{60*s:.1f}" height="{56*s:.1f}"'+(f' transform="translate({2*x} 0) scale(-1 1)"' if i%2 else '')+'/>' for i,(x,y,s) in enumerate(wood)]
t=re.sub(r'(<g id="south-valley".*?)(\n</g>)',lambda m:m[1]+'\n'+'\n'.join(L)+m[2],t,flags=re.S,count=1)
# shared label of the north exits: beside the new terrace
def arrow(a,b):
    h=math.hypot(b[0]-a[0],b[1]-a[1]);ux,uy=(b[0]-a[0])/h,(b[1]-a[1])/h;c=(b[0]-8*ux,b[1]-8*uy)
    return f'M{a[0]},{a[1]} L{c[0]:.1f},{c[1]:.1f}',f'M{b[0]},{b[1]} L{c[0]-uy*4.8:.1f},{c[1]+ux*4.8:.1f} L{c[0]+uy*4.8:.1f},{c[1]-ux*4.8:.1f} Z'
for id,v in zip(('arrow.yhoator-2','arrow.yhoator-2.head'),arrow((1226,1071),(1262,1060))):
    o=attr(id);t=t.replace(o,re.sub(r' d="[^"]*"',f' d="{v}"',o))
open('out/decor.svg','w').write(t)
J=json.load(open('out/labels.json'))
for l in J['labels']:
    if l['id']=='hidden-valley':
        ay=1424 if LX<750 else 1408
        l['anchor']['map']=[LX,ay];l['label']['offset']=[532-LX,LY-ay];l['leader']['points']=[[0,LY-ay]]
    if l['id'].endswith('z3f4'):
        a=l['anchor']['map']=[1222,1008];b=(1262,1022)
        l['arrow']={'angle':round(math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])),1),'gap':4,'length':round(math.hypot(b[0]-a[0],b[1]-a[1])-4)}
        l['label'].update(offset=[1270-a[0],1027-a[1]],wrap=170)
        l['note']+='; wrapped as on the game map, to stay clear of the terrace south of Gemini Falls'
json.dump(J,open('out/labels.json','w'),indent=1)
