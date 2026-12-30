import re,json,subprocess
from shapely.geometry import LineString,Polygon,Point,box
from shapely.ops import unary_union,polygonize,snap
src=open('drawing.svg').read()
# walls from svgq
out=subprocess.run(['./mgpy','svgq.py','list','-f','drawing.svg','--layer','walls','--json','--points'],capture_output=True,text=True).stdout
open('scratch/walls.json','w').write(out)
txt=subprocess.run(['./mgpy','svgq.py','list','-f','drawing.svg','--layer','walls','--points'],capture_output=True,text=True).stdout
W={}
cur=None
for l in txt.splitlines():
    m=re.search(r': (wall-\d+) ',l)
    if m: cur=m[1];continue
    p=[tuple(map(float,a.split(','))) for a in re.findall(r'-?[\d.]+,-?[\d.]+',l)]
    if cur and len(p)>1: W.setdefault(cur,[]).append(p)
# banks and coasts away from the floor: (id, area, points)
B={
'bank.north-west.w':('west',[(682,712),(685,690),(680,664),(668,636),(652,608),(634,582),(616,552)]),
'bank.north-west.e':('north',[(716,709),(717,690),(710,664),(705,636),(700,610),(686,588),(664,556),(640,526)]),
'bank.north.w':('north',[(984,594),(1000,582),(1008,560),(1022,538),(1036,520),(1045,502),(1050,484)]),
'bank.north.e':('north-centre',[(944,613),(958,624),(982,624),(1002,610),(1020,594),(1030,568),(1050,548),(1068,526),(1078,506),(1082,486)]),
'bank.north-east.w':('north-centre',[(1112,658),(1136,646),(1166,642),(1180,628),(1186,608),(1204,592),(1220,568),(1232,540)]),
'bank.north-east.e':('north-east',[(1116,693),(1148,686),(1178,680),(1198,666),(1208,642),(1218,620),(1236,602),(1248,578),(1258,552)]),
'bank.west.w':('south-west',[(458,1032),(454,1008),(440,986),(422,966),(406,946),(392,926)]),
'bank.west.e':('west',[(494,1064),(484,1044),(482,1018),(478,994),(464,972),(454,956),(440,934),(424,908)]),
'bank.east.e':('north-east',[(1486,1184),(1488,1190),(1493,1195),(1502,1198),(1516,1199),(1534,1200)]),
'bank.east.w':('south-east',[(1418,1120),(1432,1132),(1438,1152),(1434,1176),(1438,1200),(1452,1220),(1476,1236),(1500,1248),(1520,1254)]),
'coast.west':('south-west',COASTW:=[(524,1288),(508,1272),(500,1256),(482,1244),(460,1240),(444,1224),(422,1216),(396,1206)]),
'coast.south-east':('south-east',COASTE:=[(1352,1425),(1378,1428),(1398,1436),(1414,1450)]),
}
import sys
WEST=[(396,1206),(300,1216),(160,1250),(0,1300)]
EAST=[(1414,1450),(1500,1470),(1640,1458),(1800,1476),(2048,1460)]
lines=[LineString(p) for v in W.values() for p in v]+[LineString(p) for _,p in B.values()]+[LineString(WEST),LineString(EAST)]
for n in ('north-west','north','north-east','west','east'):
    lines.append(LineString([B[f'bank.{n}.w'][1][-1],B[f'bank.{n}.e'][1][-1]]))
lines+=[LineString(box(0,0,2048,2048).exterior.coords)]
u=unary_union(lines)
# close tiny gaps between line ends
ends=[Point(l.coords[i]) for l in lines for i in (0,-1)]
ext=[LineString([a,b]) for i,a in enumerate(ends) for b in ends[i+1:] if 0<a.distance(b)<=4]
faces=list(polygonize(unary_union([u]+ext)))
water=[f for f in faces if any(f.contains(Point(s)) for s in [(900,960),(300,1700),(700,900)])]
print('faces',len(faces),[ (round(f.area),f.bounds) for f in water])
def path(poly):
    s=''
    for r in [poly.exterior,*poly.interiors]:
        if Polygon(r).area<20: continue
        c=[(round(x),round(y)) for x,y in r.coords[:-1]]
        d=[p for i,p in enumerate(c) if p!=c[i-1]]
        s+='M'+' L'.join(f'{x} {y}' for x,y in d)+' Z '
    return s.strip()
items={}
def add(a,s): items.setdefault(a,[]).append(s)
wp=unary_union(water)
wp=[wp] if wp.geom_type=='Polygon' else list(wp.geoms)
for i,f in enumerate(wp):
    add('south-centre',f'<path id="water.sea-and-rivers{"" if i==0 else "-"+str(i)}" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="{path(f)}"/>')
for k,(a,p) in B.items():
    add(a,f'<path id="{k}" data-layer="decorations" class="rm-s-decoration" d="M'+' L'.join(f'{x} {y}' for x,y in p)+'"/>')
exec(open('scratch/woods.py').read())
for k,(a,p) in WOODS.items():
    add(a,f'<path id="wood.{k}" data-layer="decorations" class="rm-s-wood" data-tree="tree-adoulin" d="M'+' L'.join(f'{x} {y}' for x,y in p)+' Z"/>')
for k,(a,x,y,s,m) in PALMS.items():
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    add(a,f'<use id="palm.{k}" data-layer="decorations" href="#rm-palm" x="{x-24*s:g}" y="{y-50*s:g}" width="{48*s:g}" height="{52*s:g}"{t}/>')
exec(open('scratch/band.py').read())
s=open('decor.svg').read()
s=re.sub(r'(<g id="[^"]+" data-name=[^>]*>\n).*?(</g>)',r'\1\2',s,flags=re.S)
for a,l in items.items():
    s=re.sub(rf'(<g id="{a}" [^>]*>\n)',lambda m:m[1]+'\n'.join(l)+'\n',s)
open('out/decor.svg','w').write(s)
