import re,json,math,random,subprocess,os
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
from shapely.geometry import Polygon,LineString,box,Point,MultiPolygon
from shapely.ops import unary_union
from shapely import wkt
random.seed(7)
os.chdir('.')
D=open('drawing.svg').read()
floors=[]
for m in re.finditer(r'<path id="(floor-\d+)"[^>]*? d="([^"]+)"',D):
    for s in re.split(r'(?=M)',m[2]):
        p=[(float(a),float(b)) for a,b in re.findall(r'(-?[\d.]+),(-?[\d.]+)',s)]
        if len(p)>3: floors.append(Polygon(p).buffer(0))
floor=unary_union(floors).buffer(3)
out={}
def add(area,s): out.setdefault(area,[]).append(s)
def d(p,close=True): return 'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in p)+(' Z' if close else '')
# ---- water
def smooth(p,k=2):
    for _ in range(k):
        q=[p[0]]
        for a,b in zip(p,p[1:]): q+=[(a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75)]
        p=q+[p[-1]]
    return p
def ribbon(pts,w):
    pts=smooth(pts)
    n=len(pts);L=[];R=[]
    for i,(x,y) in enumerate(pts):
        a=pts[max(0,i-1)];b=pts[min(n-1,i+1)];h=math.hypot(b[0]-a[0],b[1]-a[1]);nx,ny=-(b[1]-a[1])/h,(b[0]-a[0])/h
        k=w*min(1,0.3+i*0.1);L.append((x+nx*k,y+ny*k));R.append((x-nx*k,y-ny*k))
    return L,R
def wat(area,id,polys,open_at=None,cls='water'):
    u=unary_union([Polygon(p).buffer(0) for p in polys]).buffer(0.8).buffer(-0.8)
    if u.geom_type!='Polygon': u=max(u.geoms,key=lambda g:g.area)
    u=u.simplify(0.8);c=list(u.exterior.coords)[:-1]
    add(area,f'<path id="{id}" data-layer="water" class="rm-f-{cls}" d="{d(c)}"/>')
    e=LineString(c+[c[0]])
    if open_at: e=e.difference(open_at)
    from shapely.ops import linemerge
    if e.geom_type!='LineString': e=linemerge(e)
    for i,g in enumerate([e] if e.geom_type=='LineString' else e.geoms):
        cc=list(g.coords);cl=cc[0]==cc[-1]
        add(area,f'<path id="{id}.edge{i or ""}" data-layer="water" class="rm-s-water_edge" d="{d(cc[:-1] if cl else cc,cl)}"/>')
P=lambda s:[tuple(map(float,q.split(','))) for q in s.split()]
river=smooth(P('1433,842 1456,836 1480,829 1514,820 1560,817 1612,820 1650,816 1682,815'))+smooth(P('1660,848 1610,854 1560,850 1525,856 1496,872 1468,884 1433,886'))
basin=P('1394,888 1417,884 1424,886 1433,884 1436,878 1436,846 1430,845 1415,852 1413,868 1415,874 1412,879 1400,881 1393,883')
wat('gemini-falls','water.gemini',[river,basin],box(1655,800,1700,860))
wat('gemini-falls','water.gemini-stream-1',[P('1360,872 1370,871 1375,874 1383,874 1387,879 1387,886 1379,881 1369,880 1366,877 1361,878')])
wat('gemini-falls','water.gemini-stream-2',[P('1353,874 1355,879 1351,886 1337,889 1336,885 1341,881 1348,880')])
wat('gemini-falls','pool.gemini-west',[P('1328,878 1333,882 1331,886 1326,886 1323,882')],None,'pond')
wat('gemini-falls','pool.gemini-north',[P('1383,851 1388,846 1398,845 1401,849 1400,853 1391,858 1385,857')],None,'pond')
wat('gemini-falls','pool.gemini-south',[P('1480,968 1485,967 1491,972 1491,983 1486,986 1482,983 1479,974')],None,'pond')
for i,x in enumerate((1445,1452)):
    add('gemini-falls',f'<path id="falls.gemini-{i+1}" data-layer="landmarks" class="rm-s-water_edge" d="M{x},855 L{x-3},861 L{x-2},868 L{x+1},{875+i}"/>')
s1,r1=ribbon(P('488,1299 520,1303 548,1308 572,1322 596,1328 622,1346 646,1348 664,1360 682,1374 700,1380 716,1389'),6)
s2,r2=ribbon(P('562,1460 584,1477 606,1468 628,1461 648,1444 670,1440 690,1441 716,1442'),6)
wat('south-valley','water.hidden-north',[s1+r1[::-1],P('712,1389 718,1386 727,1389 744,1385 752,1383 761,1389 759,1395 752,1404 745,1402 742,1393 731,1393 729,1400 733,1407 731,1412 722,1417 712,1411 710,1397')],box(480,1290,492,1310))
wat('south-valley','water.hidden-south',[s2+r2[::-1],P('708,1448 708,1446 712,1437 724,1428 732,1436 731,1446 725,1456 713,1458')],box(556,1452,568,1468))
wat('south-valley','pool.hidden-east',[P('815,1413 819,1412 827,1423 836,1425 840,1428 839,1433 825,1431 816,1433 807,1428')],None,'pond')
wat('south-valley','pool.hidden-ledge',[P('844,1426 851,1422 853,1427 850,1430 846,1431')],None,'pond')
wat('south-valley','pool.hidden-south',[P('807,1453 817,1447 824,1448 825,1453 819,1459 812,1459')],None,'pond')
# ---- Mount Yuhtunga: brush strokes, flat side faces
def stroke(pts,w,a0=.45,a1=0.0,seed=0):
    rr=random.Random(seed);L=LineString(pts).segmentize(16);c=list(L.coords)
    q=[(x+(rr.uniform(-2,2) if 0<i<len(c)-1 else 0),y+(rr.uniform(-2,2) if 0<i<len(c)-1 else 0)) for i,(x,y) in enumerate(c)]
    n=len(q);A=[];B=[]
    for i,(x,y) in enumerate(q):
        a=q[max(0,i-1)];b=q[min(n-1,i+1)];h=math.hypot(b[0]-a[0],b[1]-a[1]) or 1
        t=i/(n-1);k=w*(a0+(1-a0)*t*3 if t<.33 else 1-(t-.33)/.67*(1-a1));nx,ny=-(b[1]-a[1])/h*k/2,(b[0]-a[0])/h*k/2
        A.append((x+nx,y+ny));B.append((x-nx,y-ny))
    return 'M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in A+B[::-1])+' Z'
T=lambda s,dy=-14:[(x,y+dy) for x,y in P(s)]
sil=T('1471,500 1452,524 1418,532 1390,556 1360,584 1322,616 1290,640 1248,668 1284,660 1320,672 1356,656 1392,682 1424,660 1456,684 1490,660 1522,662 1536,628 1600,612 1640,612 1668,622 1692,622 1668,586 1628,534 1604,560 1582,584 1560,560 1530,540 1506,518')
add('gemini-falls',f'<path id="mount-yuhtunga.body" data-layer="landmarks" class="rm-f-paper" d="{d(sil)}"/>')
for i,f in enumerate(['1471,500 1484,536 1476,566 1492,596 1484,640 1506,616 1520,646 1528,614 1546,628 1538,596 1520,566 1506,530','1628,534 1634,560 1626,586 1642,610 1652,596 1668,614 1656,576','1418,532 1424,560 1410,588 1420,628 1436,602 1446,634 1448,590 1436,560','1360,584 1364,606 1352,630 1366,652 1378,628 1390,644 1384,610']):
    add('gemini-falls',f'<path id="mount-yuhtunga.face-{i+1}" data-layer="landmarks" class="rm-f-rock" d="{d(T(f))}"/>')
S=[('1471,500 1452,524 1418,532 1390,556 1360,584 1322,616 1290,640 1236,676',5),('1471,500 1506,518 1530,540 1560,560 1582,584 1600,606',5),('1628,534 1604,560 1580,584 1556,606',4.5),('1628,534 1650,560 1668,586 1690,606 1712,632',4.5),
('1471,500 1484,536 1474,566 1490,600 1482,646',4),('1466,512 1452,544 1440,560 1424,592 1404,624',3.5),('1418,532 1424,560 1408,592 1416,632',3.5),('1500,526 1520,566 1536,594 1544,630',3),('1360,584 1364,606 1350,632 1356,652',3.5),('1392,562 1380,596 1392,622',3),('1322,616 1326,636 1312,656',3),('1628,534 1634,560 1624,590 1636,620',3.5),('1456,570 1450,604 1460,636',3),('1652,572 1658,594 1674,618',2.5),('1512,586 1504,616 1512,640',2.5)]
add('gemini-falls','<path id="mount-yuhtunga.lines" data-layer="landmarks" class="rm-f-ink_deco" d="'+' '.join(stroke(T(p),w,seed=i) for i,(p,w) in enumerate(S))+'"/>')
mount=unary_union([Polygon(sil).buffer(0)]).buffer(4)
# ---- outpost: hut stands on the palisade south of the marker
add('south-valley','<use id="outpost" data-layer="landmarks" href="#rm-hut" x="881" y="1429" width="32" height="28"/>')
hut=box(880,1428,914,1458)
# ---- trees
gm=np.asarray(Image.open('gamemap.webp').convert('RGB')).astype(float)
r,g,b=gm[...,0],gm[...,1],gm[...,2]
bg=ndi.median_filter(gm.mean(2),41);dark=(bg-gm.mean(2)>22)
cov=ndi.uniform_filter(dark.astype(float),9)
belt=ndi.binary_opening(cov>.36,iterations=2)
belt=ndi.binary_dilation(belt,iterations=1)
belt[280:330,310:395]=False   # the printed name Yhoator Jungle
from PIL import ImageDraw
im=Image.new('L',(512,512));dr=ImageDraw.Draw(im)
for q in ['1270,1108 1430,1104 1590,1060 1640,1100 1560,1172 1400,1180 1300,1150','1545,900 1660,880 1650,980 1610,1100 1540,1080','600,1505 850,1490 850,1590 640,1600','560,1385 650,1385 650,1440 560,1440']: dr.polygon([(x/4,(y-28)/4) for x,y in P(q)],fill=1)
belt|=np.asarray(im)>0
bb=np.zeros_like(belt);bb[132:398,98:416]=True;belt&=bb
Image.fromarray((belt*255).astype('uint8')).resize((1024,1024)).save('scratch/belt.png')
water=unary_union([Polygon(P(m.replace('L','').replace('Z','').replace('M',''))).buffer(0) for m in re.findall(r'rm-f-(?:water|pond)" d="([^"]+)"','\n'.join(sum(out.values(),[])))]).buffer(3)
keep=json.load(open('scratch/keepout.json')) if os.path.exists('scratch/keepout.json') else []
no=unary_union([floor,water,mount,hut]+[box(*k) for k in keep])
gmfloor=None
def crown(x,y,s,kind):
    if kind=='canopy': return unary_union([box(x-26*s,y-47*s,x+25*s,y-13*s),box(x-5*s,y-16*s,x+5*s,y)])
    return unary_union([box(x-20*s,y-47*s,x+20*s,y-24*s),box(x-5*s,y-26*s,x+5*s,y)])
trees=[]
def area_of(y,x):
    if x>1230: return 'gemini-falls'
    if y<900 and x>780: return 'kazham-valley'
    if x<800 and y>1240: return 'south-valley'
    if x<800: return 'west-valley'
    if y>1360: return 'maze-h11' if x>1000 else 'south-valley'
    return 'maze-i8' if x>1060 else 'maze-centre'
def ok(x,y,s,kind,mind):
    return not crown(x,y,s,kind).intersects(no) and all(math.hypot(x-t[0],y-t[1])>=mind for t in trees)
def near(x,y,kind,R,mind=30,scales=(1.0,.92)):
    best=None
    for s in scales:
        for dy in range(-R,R+1,3):
            for dx in range(-R,R+1,3):
                k=math.hypot(dx,dy)
                if k<=R and (best is None or k<best[0]) and ok(x+dx,y+dy,s,kind,mind): best=(k,x+dx,y+dy,s)
        if best: break
    return best
for x,y in [(763,938),(808,998),(877,1018),(786,1050),(1040,1046),(908,1126),(943,1177),(1126,1470)]:
    n=near(x,y,'palm',60)
    if n: trees.append((n[1],n[2],n[3],'palm'))
    else: print('no palm',x,y)
for x,y in [(960,760),(936,1312),(965,1312)]:
    n=near(x,y,'canopy',60)
    if n: trees.append((n[1],n[2],n[3],'canopy'))
    else: print('no single',x,y)
row=0;y=560
def cover(x,y): # crown centre in belt
    X,Y=int(x/4),int((y-28)/4)
    return belt[Y-3:Y+4,X-4:X+5].mean()
cand=[]
while y<1660:
    x=380+(row%2)*24
    while x<1680:
        cand.append((x+random.uniform(-6,6),y+random.uniform(-5,5)));x+=48
    y+=33;row+=1
for x,y in cand:
    if cover(x,y)<.5: continue
    s=random.choice((.92,.95,1,1,1.06))
    n=(0,x,y,s) if ok(x,y,s,'canopy',36) else near(x,y,'canopy',15,36,(.92,))
    if n and cover(n[1],n[2])>.35: trees.append((n[1],n[2],n[3],'canopy'))
trees.sort(key=lambda t:t[1])
SZ={'canopy':(60,56,30,54),'palm':(48,52,24,50)}
for i,(x,y,s,k) in enumerate(trees):
    w,h,ax,ay=SZ[k];x=round(x);y=round(y);m=f' transform="translate({2*x} 0) scale(-1 1)"' if random.random()<.45 else ''
    add(area_of(y,x),f'<use id="{k}-{i+1}" data-layer="decorations" href="#rm-{k}" x="{x-ax*s:.1f}" y="{y-ay*s:.1f}" width="{w*s:.1f}" height="{h*s:.1f}"{m}/>')
print(len(trees),'trees')
# ---- second arrows of the shared exit labels
def arrow(area,id,a,b):
    h=math.hypot(b[0]-a[0],b[1]-a[1]);ux,uy=(b[0]-a[0])/h,(b[1]-a[1])/h;c=(b[0]-8*ux,b[1]-8*uy)
    add(area,f'<path id="{id}" data-layer="decorations" class="rm-s-leader" d="M{a[0]},{a[1]} L{c[0]:.1f},{c[1]:.1f}"/>')
    add(area,f'<path id="{id}.head" data-layer="decorations" class="rm-f-label" d="M{b[0]},{b[1]} L{c[0]-uy*4.8:.1f},{c[1]+ux*4.8:.1f} L{c[0]+uy*4.8:.1f},{c[1]-ux*4.8:.1f} Z"/>')
arrow('ways-on','arrow.yhoator-2',(1228,1071),(1282,1057))
arrow('ways-on','arrow.yhoator-4',(1222,1452),(1294,1410))
t=open('decor.svg').read()
for a,l in out.items():
    t,n=re.subn(rf'(<g id="{a}"[^>]*>\n)',lambda m:m[1]+'\n'.join(l)+'\n',t);assert n==1,a
open('out/decor.svg','w').write(t)
