import json,re
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union,linemerge
r=json.load(open('scratch/raw.json'))
P=lambda s:[tuple(int(v) for v in p.split(',')) for p in s.split()]
s=' '.join('%d,%d'%tuple(p) for p in r['out'])
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rep('794,815 792,904 820,910','792,814 792,875 792,886 792,908 820,910')
rep('850,1429 846,1432 846,1477 844,1480 847,1503 852,1512','850,1424 852,1440 850,1456 853,1470 848,1482 848,1503 852,1512')
rep('850,1416 ','')
rep('1046,1456 1056,1451 1071,1455','1046,1456 1056,1452 1072,1455')
rep('1317,1450 1328,1450 1352,1453 1353,1460 1356,1462 1366,1459 1367,1453 1361,1448','1317,1450 1324,1450 1333,1450 1352,1453 1361,1449')
rep('1453,487 1448,472 1419,465','1453,487 1450,476 1447,470 1434,470 1419,465')
rep('998,628 992,630 973,626 957,630 940,625 928,625 913,630 912,741 883,768 888,783 878,795 866,788 845,814 794,815','998,628 992,630 973,626 957,630 940,626 928,625 912,628 912,742 882,768 890,780 878,794 868,786 844,814 792,814')
rep('845,1137 846,1167','845,1137 845,1167')
rep('1395,653 1395,647 1391,644','1395,651')
ring=P(s)
if ring[0]==ring[-1]: ring=ring[:-1]
massif=[tuple(p) for p in r['massif']]
rv=' || '.join(' '.join('%d,%d'%tuple(q) for q in p[:-1]) for p in r['river'])
def rr(a,b):
    global rv
    assert rv.count(a)==1,a; rv=rv.replace(a,b)
rr('972,628 974,675','972,620 974,675');rr('978,671 979,628','978,671 979,620')
rr('1036,723 1036,717','1044,723 1044,717')
rr('1195,1387 1199,1390 1203,1390 1205,1387','1195,1398 1205,1398')
rr('1139,852 1133,852','1139,842 1133,842')
rr('842,814 843,816 847,818','840,814 847,818')
rivers=[P(x) for x in rv.split(' || ')]
river=unary_union([Polygon(p) for p in rivers])
hillA=P('1208,800 1211,794 1217,792 1228,795 1231,800 1228,805 1217,808 1211,806')
hillB=P('1240,800 1242,794 1249,791 1255,796 1257,806 1261,815 1268,818 1277,824 1285,826 1288,832 1285,838 1280,840 1274,837 1271,829 1264,824 1256,819 1252,809 1243,807')
land=Polygon(ring).difference(unary_union([Polygon(massif),Polygon(hillA),Polygon(hillB)]))
assert Polygon(ring).is_valid
slabs=[P('970,653 982,653 982,659 970,659'),P('1129,877 1143,877 1143,883 1129,883'),P('1002,941 1014,941 1014,947 1002,947'),P('1126,1165 1146,1165 1146,1171 1126,1171')]
sl=unary_union([Polygon(q) for q in slabs])
water=river.difference(sl)
floor=land.difference(water)
f=lambda pts:'M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in pts)
def fpath(g):
    d=[]
    for p in getattr(g,'geoms',[g]):
        if p.area<20: continue
        from shapely.geometry.polygon import orient
        p=orient(p)
        for c in [p.exterior,*p.interiors]:
            if Polygon(c).area>4: d.append(f(list(c.coords)[:-1])+' Z')
    return ' '.join(d)
print('floor parts',[round(p.area) for p in getattr(floor,'geoms',[floor])])
G={}
def add(area,name,layer,cls,d,**k):
    G.setdefault((area,name),[]).append((k.get('un'),layer,cls,d))
def seg(a,b):
    i=ring.index(a);j=ring.index(b)
    return ring[i:j+1] if i<=j else ring[i:]+ring[:j+1]
W='rm-s-wall';B='rm-s-wall_built'
FL='rm-f-floor_field'
add('ronfaure-land','Ronfaure, the land','floor-L0',FL,fpath(floor))
c=('san-doria-wall',"City wall of San d'Oria")
add(*c,'walls',B,f([(912,628),(912,742),(882,768),(890,780)]))
add(*c,'walls',B,f([(878,794),(868,786),(844,814),(792,814),(792,875)]))
add(*c,'walls',B,f([(792,886),(792,908)]))
add(*c,'walls',B,f([(778,875),(778,814),(730,814),(692,776)]))
add(*c,'walls',B,f([(778,886),(778,907)]))
add(*c,'walls',B,f([(902,634),(902,742),(875,768)]))
add(*c,'walls',B,f([(865,781),(840,806),(733,806),(698,771)]))
add(*c,'walls',W,f([(792,908),(778,907),(764,906),(748,911),(738,908)]))
add(*c,'context','rm-f-floor_built',f([(890,780),(878,794),(868,786),(865,781),(857,772),(854,765),(854,736),(864,736),(864,759),(875,768),(882,768)])+' Z')
add(*c,'context',FL,f([(792,875),(792,886),(744,886),(744,875)])+' Z')
add('northern-cliffs','Northern cliffs','walls',W,f(seg((1447,470),(912,628))[0:]))
add('northern-cliffs','Northern cliffs','context',FL,f(P('1447,470 1452,460 1453,450 1453,444 1459,444 1461,457 1459,465 1450,476'))+' Z')
e=('eastern-cliffs','Eastern cliffs')
add(*e,'walls',W,f(seg((1333,1450),(1450,476))))
add(*e,'context',FL,f(P('1324,1450 1333,1450 1332,1460 1334,1472 1332,1480 1333,1488 1323,1488 1322,1480 1326,1472 1324,1460'))+' Z')
k=('western-cliffs','Western cliffs')
add(*k,'walls',W,f(seg((792,908),(845,1137))))
add(*k,'context',FL,f(P('845,1137 826,1136 806,1134 797,1138 797,1175 811,1173 826,1169 845,1167'))+' Z')
add(*k,'walls',W,f(seg((845,1167),(850,1424))))
S_=('southern-cliffs','Southern cliffs')
add(*S_,'walls',W,f(seg((850,1424),(1072,1455))),un=1)
add(*S_,'walls',W,f(seg((1072,1455),(1324,1450))))
add('central-hills','Hills in the middle','walls',W,f(massif[:-1])+' Z')
add('central-hills','Hills in the middle','walls',W,f(hillA)+' Z')
add('central-hills','Hills in the middle','walls',W,f(hillB)+' Z')
# banks: the river's edge inside the land
bank=water.boundary.intersection(land.buffer(-.01)).difference(sl.buffer(.05))
bank=linemerge(bank) if bank.geom_type!='LineString' else bank
for l in getattr(bank,'geoms',[bank]):
    if l.length>4: add('cheval-river','Cheval River','walls','rm-s-water_edge',f(l.coords))
u=('ruins','Ruined walls')
for q in ['850,1424 955,1424','966,1424 1072,1424 1072,1455','912,1392 944,1392','944,1360 944,1424','1007,1424 1007,1391 1040,1391','880,1424 880,1488','864,1488 928,1488','912,1488 912,1457 976,1457 976,1424',
  '1007,1232 1007,1264','1071,1264 1071,1231 1104,1231','931,1283 931,1304','941,1279 951,1279 951,1296','934,1311 958,1311','1059,1347 1059,1373','1059,1382 1059,1397 1068,1397','992,1259 992,1276 1002,1276',
  '966,1394 966,1415','963,1385 954,1385 954,1402','996,1384 996,1402 988,1402','1148,1341 1172,1341','1174,1350 1184,1350 1184,1367','1281,1405 1307,1405',
  '1201,1112 1201,1138','1200,1148 1200,1164 1208,1164','1094,1238 1094,1255 1085,1255']:
    add(*u,'walls',B,f(P(q)),un=min(y for x,y in P(q))>=1424 and max(y for x,y in P(q))>1460)
add('watchtowers','Watchtowers','walls',B,f(P('1202,631 1206,631 1206,617 1193,617 1193,631 1197,631')))
add('watchtowers','Watchtowers','walls',B,f(P('1321,1421 1321,1417 1335,1417 1335,1430 1321,1430 1321,1426')))
head=open('drawing.svg').read().split('</style></defs>')[0]+'</style></defs>\n'
cnt={}
o=[head]
for (a,n),it in G.items():
    o.append(f'<g id="{a}" data-name="{n}">\n')
    for i,l,cl,d in it:
        kd={'floor-L0':'floor','context':'floor','interiors':'wall','walls':'wall'}[l]
        cnt[kd]=cnt.get(kd,0)+1
        o.append(f'<path id="{kd}-{cnt[kd]}" class="{cl}" data-layer="{l}"{' data-unreached="1"' if i else ''} d="{d}"/>\n')
    o.append('</g>\n')
o.append('</svg>\n');open('out/drawing.svg','w').write(''.join(o))
