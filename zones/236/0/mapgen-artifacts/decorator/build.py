import re,json
from shapely.geometry import Polygon,LineString
from shapely.ops import unary_union
src=open('decor.svg').read()
src=re.sub(r'(<g id="[^"]+" data-name="[^"]*">\n).*?(</g>)',r'\1\2',src,flags=re.S)  # empty groups: all in them is drawn below
d=open('drawing.svg').read()
def P(s): return [tuple(map(float,a.split(','))) for a in s.split()]
def pts(dd):
    return [tuple(map(float,m)) for m in re.findall(r'(-?[\d.]+),(-?[\d.]+)',dd)]
fl=[]
for m in re.finditer(r'<path id="(floor-\d+)" class="([^"]+)" data-layer="([^"]+)"[^>]* d="([^"]+)"',d):
    if m[3] in('floor-L0','floor-L1','context') or m[1]=='floor-20': fl.append(Polygon(pts(m[4])).buffer(0))
F=unary_union(fl)
cliffW="215,1330 232,1305 256,1283 280,1290 312,1288 330,1278 342,1260 338,1240 355,1210 352,1195 340,1175 343,1150 350,1140"
cliffN="350,1140 330,1115 300,1088 295,1060 310,1030 303,985 305,950 347,910 352,885 360,865 375,856 390,862 420,848 428,830 455,812 462,795 478,772 515,748 526,740 530,725 530,690 550,668 570,667 602,680 630,664 640,648 668,625 675,600 700,578 705,545 740,518 755,498 768,495 785,500 810,522 835,521 860,508 880,500 900,486 960,476 985,490 1010,484 1040,483 1075,487 1090,492 1115,511 1148,512 1190,534 1205,527 1260,522 1290,500 1320,498 1345,507 1365,540 1380,555 1395,595 1405,612 1445,628 1475,624 1500,630 1510,665 1540,685 1550,717 1565,718 1588,740"
cliffE="1614,740 1650,732 1670,745 1682,772 1725,798 1732,808 1727,850 1740,895 1733,912 1775,980 1792,992 1800,1003"
shoreE="1800,1003 1808,1012 1835,1012 1855,1024 1895,1024 1912,1012 1930,1018"
bankW="205,1577 240,1574 255,1550 275,1541 300,1548 318,1572 318,1425 325,1420 425,1420 425,1393 434,1390"
bankM="500,1390 510,1393 510,1420 750,1420 755,1425 755,1475 780,1458 832,1447 875,1455 900,1470 1010,1472 1010,1425 1018,1420 1098,1420 1098,1375 1105,1370 1152,1370 1177,1395"
bankE="1382,1395 1407,1370 1458,1370 1458,1446 1925,1446"
shoreW="350,1140 373,1140 398,1115 396,1065 422,1038 422,1028"
shoreH="1562,1055 1573,1063 1664,1063 1683,1040 1700,1052 1750,1052 1800,1003"
pond="422,943 413,925 425,910 450,897 470,885 486,885"
R=P(cliffW)+P(shoreW)+[(430,1020),(430,950)]+P(pond)+P("515,900 535,930 548,940 570,985 600,985 700,955 750,930 790,922 830,900 940,890 1130,890 1195,900 1250,868 1290,900 1300,1000 1330,1055 1400,1100 1505,1105 1561,1058")+P(shoreH)+P(shoreE)+P(bankE)[::-1]+[(1380,1440),(1180,1440)]+P(bankM)[::-1]+[(490,1395),(445,1395)]+P(bankW)[::-1]
r=Polygon(R); assert r.is_valid
w=r.difference(F)
w=[g for g in (w.geoms if hasattr(w,'geoms') else [w]) if g.area>30]
print([(round(g.area),[round(x) for x in g.bounds]) for g in w])
def path(g): 
    f=lambda c:'M'+' L'.join('%g,%g'%(round(x,1),round(y,1)) for x,y in list(c)[:-1])+' Z'
    return ' '.join([f(g.exterior.coords)]+[f(i.coords) for i in g.interiors])
add={}
def A(area,x): add.setdefault(area,[]).append(x)
wd=' '.join(path(g) for g in w)
A('north-quay',f'<path id="water.river" data-layer="water" class="rm-f-water_city" fill-rule="evenodd" d="{wd}"/>')
def line(area,id,s,cls='rm-s-decoration',layer='decorations'):
    A(area,f'<path id="{id}" data-layer="{layer}" class="{cls}" d="M{s.replace(" "," L")}"/>')
def poly(area,id,s,cls='rm-s-building rm-f-building'):
    A(area,f'<path id="{id}" data-layer="landmarks" class="{cls}" d="M{s.replace(" "," L")} Z"/>')
for a,i,s in [('rye-bridge','deco.land-edge-west',cliffW),('west-street','deco.land-edge-north',cliffN),('beligen-square','deco.land-edge-east',cliffE+' '+shoreE.split(' ',1)[1]),
 ('rye-bridge','deco.bank-west',bankW),('south-gate','deco.bank-middle',bankM),('south-gate','deco.bank-east',bankE),
 ('rye-bridge','deco.shore-west',shoreW),('beligen-square','deco.shore-east',shoreH),
 ('sheep-terrace','deco.shore-pond','347,910 370,935 402,935 413,925 425,910 450,897 470,885 486,885'),
 ('rye-bridge','deco.shore-pond-foot','413,925 422,943'),
 ('warehouse-yard','deco.ground-yard-west','682,598 736,659'),
 ('warehouse-yard','deco.ground-yard-east','1080,489 1080,585 1062,607'),
 ('shop-terraces','deco.ground-shops','1365,540 1280,620 1280,690'),
 ('beligen-square','deco.ground-gate','1540,687 1540,700 1483,757 1459,757 1459,781'),
 ('beligen-square','deco.high-ground','1566,831 1676,831 1676,1032 1683,1040')]: line(a,i,s)
# landmarks
poly('warehouse-yard','ore-heap-1','853,640 883,608 909,608 909,633 927,655 916,666 876,666')
poly('warehouse-yard','ore-heap-2','909,608 934,582 1037,582 1088,634 1062,646 1036,672 944,672 927,655 909,633')
for n,area,name in [(21,'room-316','agency'),(22,'room-317','warehouse-2'),(23,'room-318','restaurant'),(24,'room-319','travel-gear'),(25,'room-320','warehouse-1'),(26,'room-321','shop-321'),(27,'room-322','shop-322'),(28,'room-323','shop-323')]:
    dd=re.search(rf'id="floor-{n}"[^>]* d="([^"]+)"',d)[1]
    q=pts(dd)
    A(area,f'<path id="building.{name}" data-layer="landmarks" class="rm-f-building" d="M'+' L'.join('%g,%g'%x for x in q)+' Z"/>')
    A(area,f'<path id="building.{name}.outline" data-layer="landmarks" class="rm-s-building" d="{dd}"/>')
for side,f,o in [
 ('north','820,818 820,812 824,809 840,809 844,812 844,818','M820,816 L820,812 L824,809 L827,809 M837,809 L840,809 L844,812 L844,816'),
 ('west','781,844 770,846 764,853 764,861 770,868 781,870','M780,844 L770,846 L764,852 M764,862 L770,868 L780,870'),
 ('east','898,849 904,851 907,854 907,860 904,863 898,865','M899,849 L904,851 L906,852 M906,862 L904,863 L899,865'),
 ('south','824,910 824,919 840,919 840,910','M824,912 L824,919 L827,919 M837,919 L840,919 L840,912')]:
    poly('room-316','porch.agency-'+side,f,'rm-f-building')
    A('room-316',f'<path id="porch.agency-{side}.outline" data-layer="landmarks" class="rm-s-building" d="{o}"/>')
for i,(a,s) in enumerate([('agency-quay','917,819 933,812 939,833 930,838'),('agency-quay','925,854 938,854 938,878 925,878'),
 ('harbor-way','1207,820 1231,823 1229,837 1205,833'),('harbor-way','1240,832 1258,847 1251,855 1234,841'),('harbor-way','1267,855 1285,871 1278,879 1261,864')],1): poly(a,f'stall-{i}',s)
poly('beligen-square','cart-1','1372,1019 1385,1033 1365,1053 1352,1039')
poly('beligen-square','cart-2','1408,1040 1423,1043 1416,1077 1401,1074')
poly('warehouse-yard','crates-1','1094,749 1107,749 1107,761 1094,761')
poly('warehouse-yard','crates-2','1110,749 1123,749 1123,761 1110,761')
poly('north-quay','crane','1140,890 1151,890 1151,921 1140,921','rm-s-building rm-f-paper')
line('north-quay','crane-arm','1146,921 1146,961','rm-s-building','landmarks')
for a,i,x,y,r_ in [('sheep-terrace','fountain-west',544,883,13),('beligen-square','fountain-beligen',1459,960,18)]:
    A(a,f'<circle id="{i}" data-layer="landmarks" class="rm-s-building rm-f-pond" cx="{x}" cy="{y}" r="{r_}"/>')
poly('south-gate','counter','1242,1522 1318,1522 1318,1534 1242,1534','rm-s-building')
for y in (1216,): line('drawbridge',f'deco.drawbridge-{y}',f'1262,{y} 1298,{y}')
A('room-315','<path id="airship.cabin" data-layer="landmarks" class="rm-f-canopy" d="M1005,1061 L1049,1061 L1049,1098 L1005,1098 L1005,1085 L998,1085 L998,1074 L1005,1074 Z"/>')
for a,x in add.items():
    src,n=re.subn(rf'(<g id="{a}"[^>]*>\n)',lambda m:m[1]+'\n'.join(x)+'\n',src); assert n==1,a
open('out/decor.svg','w').write(src)
# labels
L=[]
def lab(id,type,text,anchor,at,align='center',note='',**k):
    l={'text':text,'offset':[at[0]-anchor[0],at[1]-anchor[1]],'align':align,'valign':'middle'}
    for q in('wrap','rotate'):
        if q in k:l[q]=k.pop(q)
    L.append(dict(id=id,type=type,anchor={'map':list(anchor)},label=l,note=note,**k))
def ld(*p,**k): return dict(points=[list(x) for x in p],shape='straight',start='none',**k)
lab('building.warehouse-2','building','Warehouse 2',(768,725),(710,346),'right','gamemap: printed at (566, 318); just under the grid line that runs through it there',room=317,leader=ld((0,-379)))
lab('building.warehouse-1','building','Warehouse 1',(831,725),(890,416),'left','gamemap: printed at (1030, 418)',room=320,leader=ld((0,-309)))
lab('building.restaurant','building','Steaming Sheep\nRestaurant',(588,790),(90,656),'left','gamemap: printed at (110-460, 660-755); moved up between two grid lines',room=318,leader=ld((-102,-112)))
lab('building.agency','building','Air Travel Agency',(850,885),(885,1126),'left','gamemap: printed at (380, 555); there its leader would cut through the yard wall and Warehouse 2, so it stands in the river south of the walkway and the leader crosses only the walkway',room=316,leader=ld((0,241)))
lab('building.travel-gear','building',"Galvin's Travel Gear",(650,895),(742,1178),'left',"gamemap: printed at (966, 1132); one line lower, under the Air Travel Agency label",room=319,leader=ld((0,283)))
lab('place.harbor-way','region','Harbor Way',(866,787),(866,787),note='gamemap: printed at (982, 790); moved west off the dashed passage, one size smaller to clear both street edges')
lab('place.beligen','place','Beligen\nSquare',(1470,892),(1470,892),note='gamemap: printed at (1470, 905) and (1465, 1010); both words above the fountain, to keep off the grid line through it')
lab('place.rye-bridge','region','Rye Bridge',(467,1230),(467,1230),note='gamemap: printed at (489, 1262); turned along the bridge, as it crosses both walls level',rotate=90)
lab('place.drawbridge','door','Drawbridge',(1280,1305),(1282,1305),note='gamemap: printed at (1280, 1262); turned along the bridge, as it crosses both walls level',rotate=90)
lab('place.north-gate','door','North\nGate',(1566,824),(1592.5,876),'left',note='gamemap: printed at (1606, 795); there it touches the passage or the land edge, so it stands south-east of the gate with a short leader',leader=dict(points=[[10,26]],shape='straight',start='none'))
lab('water.dalha-river','water_name','Dalha River',(932,1250),(932,1250),note='gamemap: printed at (932, 1190); one grid row lower, under the two labels')
ex={l['id']:l for l in json.load(open('exits.json'))['exits'] if l['type']=='exit'}
def exl(id,an,gap,off,**k):
    l=ex[id];l.pop('source');l['anchor']={'map':an};l['arrow'].update(gap=gap);l['label'].update(offset=off,valign='middle',**k);L.append(l);return l
exl('exit.zone_line:z6k0',[1596,714],24,[90,-74],text='North\nGustaberg',align='left')['note']='exits: North Gustaberg; gamemap: printed at (1790, 580), two lines'
exl('exit.zone_line:z6k2',[467,1446],60,[0,188],wrap=460)['note']='exits: Bastok Markets; gamemap: printed at (400, 1650); centred under its arrow'
exl('exit.residential:zmri',[1280,1641],14,[0,151])['note']='exits: Residential Area; gamemap: printed at (1315, 1795); centred under its arrow'
json.dump({'units':'px','labels':L},open('out/labels.json','w'),indent=1)
