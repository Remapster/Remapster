"""Place the high hills: game map spots (middle x, foot y, kind), each moved to the nearest free place."""
import re,json,math,random,types,sys
sys.path.insert(0,'.')
import svgq as Q, shapely
from shapely.geometry import box,Polygon,LineString,Point
from shapely import affinity
SP=[(690,606,3),(628,654,2),(765,664,1),(578,706,2),(700,722,3),(765,748,3),(652,758,1),(702,788,1),(825,735,1),(868,784,1),
(620,792,1),(790,818,2),(760,850,1),(610,895,2),(550,905,1),(560,950,1),(630,935,1),(590,985,1),(625,1012,1),(690,1052,3),(705,1092,1),(750,1070,1),(805,1070,2),
(800,905,1),(915,945,1),(905,985,1),(775,1150,3),(815,1185,1),(850,1216,2),(905,1275,2),(945,1290,1),(985,1330,1),(870,1425,2),(1030,1400,2),(1065,1425,1),(1020,1462,1),
(915,1535,2),(890,1580,3),(1045,550,3),(985,550,1),(1105,590,1),(1215,615,1),(1250,652,1),(1205,672,1),(1275,700,3),(1318,728,1),(1200,745,3),(1300,815,1),
(1015,745,2),(1040,785,3),(1035,866,1),(1180,890,1),(1200,915,1),(1390,832,1),(1490,760,3),(1460,800,1),(1450,922,1),(1500,908,1),(1545,935,1),(1500,985,2),(1450,1010,1),(1380,968,1),(1478,1058,3),
(1345,1078,1),(1350,1115,1),(1325,1150,1),(1355,1180,2),(1440,1165,3),(1480,1190,1),(1400,1200,1),(1500,1222,3),(1500,1322,1),(1425,1412,1),
(1205,985,1),(1185,1030,2),(1200,1062,1),(1070,1015,3),(1070,1050,1),(1050,1130,1),(1068,1145,2),(1050,1200,1),(1110,1196,2),(1058,1258,1),(1175,1245,2),(1225,1265,1),(1218,1320,1),(1216,1380,1),(1155,1485,1),(1172,1500,2),(1268,1512,1),(1370,1505,2),(1335,1530,3)]
DROP={(652,758),(702,788),(868,784),(630,935),(590,985),(705,1092),(750,1070),(815,1185),(945,1290),(1065,1425),(1250,652),(1040,785),(1200,915),(1460,800),(1545,935),(1450,1010),(1325,1150),(1480,1190),(1400,1200),(1200,1062),(1070,1050),(1050,1130),(1225,1265),(1155,1485),(1335,1530),(1216,1380),(765,664)}
SP=[q for q in SP if q[:2] not in DROP]
D=Q.Doc('drawing.svg'); C=Q.Doc('out/decor.svg')
SIZ={1:(80,38,40,36),2:(106,66,53,64),3:(102,44,51,42)}
HULL={}
for k in SIZ:
    t=open(f'style/stencils/high-hill-{k}.svg').read()
    pts=[]
    for d in re.findall(r'<path[^>]* d="([^"]*)"',t):
        for r in Q.path_rings(d): pts+=[tuple(p) for p in r[0]]
    HULL[k]=shapely.MultiPoint(pts).convex_hull
block=[];names=[]
for it in D.items:
    g=it.geom
    if it.id=='wall-61': g=Polygon(it.lines[0].coords)
    if it.filled: g=it.area
    if not g.is_empty: block.append(shapely.make_valid(g).buffer(6))
for it in C.items:
    if (it.id or '').startswith('high-hill'): continue
    g=it.area if it.filled else it.geom
    if not g.is_empty: block.append(shapely.make_valid(g).buffer(16 if it.id=='banner' else 4 if 'conifer' in (it.id or '') else 6))
for l in json.load(open('out/labels.json'))['labels']:
    lay=Q.label_layout(l); names.append(Q.label_shape(lay).buffer(6))
    ld=Q.leader_line(l,lay)
    if ld is not None: block.append(ld.buffer(8))
    a=l.get('arrow')
    if a:
        x,y=l['anchor']['map']; t=math.radians(a['angle']); c,s=math.cos(t),math.sin(t)
        block.append(LineString([(x+c*a['gap'],y+s*a['gap']),(x+c*(a['gap']+a['length']),y+s*(a['gap']+a['length']))]).buffer(16)); names.append(Point(x+c*(a['gap']+a['length']-10),y+s*(a['gap']+a['length']-10)).buffer(18))
N=shapely.union_all(names)
B=shapely.union_all(block); shapely.prepare(B)
rnd=random.Random(25); done=[];lost=[]
def shape(k,x,y,sc):
    w,h,ax,ay=SIZ[k]
    return affinity.affine_transform(HULL[k],[sc,0,0,sc,x-ax*sc,y-ay*sc])
off=sorted(((dx,dy) for dx in range(-46,47,2) for dy in range(-46,47,2) if math.hypot(dx,dy)<=46),key=lambda o:math.hypot(*o))
for x,y,k in SP:
    hit=None
    for kk,sc in [(k,round(rnd.uniform(.9,1.0),2) if k>1 else round(rnd.uniform(.92,1.08),2)),(k,.9),(1,.9)]:
        for dx,dy in off:
            g=shape(kk,x+dx,y+dy,sc)
            if B.intersects(g): continue
            w,h,ax,ay=SIZ[kk]
            if N.intersects(box(x+dx-ax*sc,y+dy-ay*sc,x+dx+(w-ax)*sc,y+dy+(h-ay)*sc)): continue
            if any(g.intersection(o).area>.06*min(g.area,o.area) or math.hypot(x+dx-q[0],(y+dy-q[1])*1.3)<34 for o,q in done): continue
            hit=(kk,x+dx,y+dy,sc,math.hypot(dx,dy));break
        if hit:break
    if hit: done.append((shape(*hit[:4]),(hit[1],hit[2],hit[0],hit[3],hit[4],(x,y))))
    else: lost.append((x,y,k))
print(len(done),'placed; no room:',lost)
print('moved over 24:',[(q[5],q[:2],round(q[4])) for _,q in done if q[4]>24])
out=[]
for i,(_,(x,y,k,sc,_,_)) in enumerate(sorted(done,key=lambda d:d[1][1]),1):
    w,h,ax,ay=SIZ[k]
    out.append(f'<use id="high-hill-{i}" data-layer="decorations" href="#rm-high-hill-{k}" x="{x-ax*sc:.1f}" y="{y-ay*sc:.1f}" width="{w*sc:.1f}" height="{h*sc:.1f}"/>\n')
s=open('out/decor.svg').read()
s=re.sub(r'<use id="high-hill-\d+"[^>]*/>\n','',s)
i=s.index('</g>',s.index('<g id="coast"')); s=s[:i]+''.join(out)+s[i:]
open('out/decor.svg','w').write(s)
