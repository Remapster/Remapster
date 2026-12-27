import re
from shapely.geometry import Polygon,LineString
from shapely.geometry.polygon import orient
s=open('walls.svg').read()
def tr(i):
    return [tuple(map(int,x.split(','))) for x in re.findall(r'\d+,\d+',re.search('"wall-%s".*? d="([^"]*)'%i,s)[1])]
def simp(p,closed=True,t=1.0):
    q=list(LineString(p+[p[0]] if closed else p).simplify(t).coords)
    q=[(int(x),int(y)) for x,y in q]
    return q[:-1] if closed else q
def d(p,closed=True): return 'M'+' L'.join('%d,%d'%x for x in p)+(' Z' if closed else '')
def ring(p,ccw):
    c=list(orient(Polygon(p),1 if ccw else -1).exterior.coords)[:-1]
    return d([(int(x),int(y)) for x,y in c])
def insert(p,a,b,v):   # v between the neighbours a and b
    k=p.index(a); n=(k+1)%len(p); assert p[n]==b,(a,p[n],b); return p[:k+1]+[v]+p[k+1:]
west=tr('t06967')
west=insert(west,(488,722),(479,723),(480,723)); west=insert(west,(478,749),(487,749),(480,749))
i=west.index((786,1049)); j=west.index((813,1049))
openw=[(813,1056)]+west[j:]+west[:i+1]+[(787,1056)]
def keep(p,vs,closed=True):
    q=p
    for t in [1.0]:
        idx=sorted({0,len(p)-1}|{p.index(v) for v in vs}); out=[]
        for a,b in zip(idx,idx[1:]): out+=simp(p[a:b+1],False,t)[:-1]
        out.append(p[-1])
    return out
openw=keep(openw,[(480,723),(480,749)])
east=tr('t6ee85'); east=insert(east,(1689,750),(1729,743),(1696,749)); east=insert(east,(1699,723),(1690,723),(1696,723))
se=tr('t500f8'); se=insert(se,(1319,1044),(1311,1043),(1312,1043)); se=insert(se,(1301,1066),(1320,1071),(1312,1069))
G={
 'western-ground':('Western ground','t06967',openw,False,[('tfbaf0',None),(None,[(1005,945),(1009,944),(1012,950),(1010,954),(1005,954),(1004,949)])],[]),
 'northern-ground':('Northern ground','tbacea',simp(tr('tbacea')),True,[('td3144',None),(None,[(1100,684),(1104,687),(1098,692),(1094,690),(1094,685)])],[]),
 'eastern-ground':('Eastern ground','t6ee85',keep(east,[(1696,749),(1696,723)]),True,[('tdcc63',None)],[]),
 'southeastern-ground':('Southeastern ground','t500f8',keep(se,[(1312,1043),(1312,1069)]),True,[('tc6c08',None),(None,[(1355,1132),(1360,1137),(1354,1140),(1350,1138),(1350,1133)])],
   [('t5dc65',[(1652,1325),(1659,1328),(1661,1335),(1658,1338),(1659,1345),(1655,1348),(1651,1346),(1651,1338),(1647,1330)]),
    ('tbe3cd',[(1572,1189),(1576,1191),(1574,1202),(1566,1205),(1558,1202),(1554,1199),(1556,1195),(1566,1196)]),
    ('td6e45',[(1531,1255),(1533,1261),(1530,1264),(1529,1275),(1522,1279),(1518,1279),(1515,1275),(1517,1267),(1526,1256)]),
    ('t4d857',[(1360,1168),(1367,1171),(1372,1168),(1376,1171),(1372,1177),(1364,1178),(1361,1182),(1356,1181),(1352,1175)]),
    ('t722d2',[(1353,1202),(1358,1206),(1358,1211),(1345,1216),(1342,1212),(1348,1203)]),
    ('tc2c52',[(1281,1136),(1286,1136),(1294,1142),(1286,1146),(1284,1149),(1277,1144)])]),
 'southern-ground':('Southern ground','t1eb31',simp(tr('t1eb31')),True,[('t30679',None),(None,[(1099,1388),(1104,1391),(1098,1396),(1094,1394),(1094,1389)])],[]),
}
built={'western-ground':['M522,733 L553,733','M553,720 L553,742','M553,749 L553,780',
   'M598,813 L598,826','M573,838 L598,838 L598,832','M618,810 L618,838 L624,838','M630,838 L650,838',
   'M567,854 L598,854 L598,899','M733,902 L733,893 L765,893',
   'M480,723 L480,731','M480,741 L480,749','M787,1056 L795,1056','M805,1056 L813,1056'],
 'eastern-ground':['M1696,723 L1696,731','M1696,741 L1696,749'],
 'southeastern-ground':['M1312,1043 L1312,1051','M1312,1061 L1312,1069']}
n=1;out=[]
ctx=[(787,1056),(813,1056),(806,1072),(805,1083),(810,1091),(807,1102),(812,1112),(817,1122),(816,1134),(826,1148),(836,1152),(843,1163),(852,1166),(877,1166),(884,1160),(887,1150),(893,1139),(899,1136),(921,1137),(926,1145),(926,1160),(920,1169),(911,1175),(893,1174),(886,1181),(878,1184),(874,1200),(880,1218),(879,1231),(868,1235),(866,1246),(854,1254),(850,1266),(842,1277),(820,1290),(812,1294),(810,1310),(818,1318),(824,1332),(823,1346),(817,1356),(800,1359),(783,1356),(777,1346),(777,1332),(783,1318),(790,1310),(789,1294),(780,1290),(758,1277),(750,1266),(746,1254),(734,1243),(732,1235),(721,1231),(720,1216),(727,1209),(728,1200),(723,1184),(714,1181),(707,1174),(689,1174),(680,1166),(674,1158),(675,1144),(683,1137),(704,1136),(710,1144),(716,1156),(723,1166),(748,1166),(757,1162),(764,1152),(774,1148),(784,1134),(783,1122),(788,1112),(790,1098),(794,1087)]
assert Polygon(ctx).is_valid
for g,(name,tid,o,closed,pits,rocks) in G.items():
    P=[(t,simp(tr(t)) if t else p) for t,p in pits]
    assert Polygon(o).is_valid,g
    for _,p in P+rocks: assert Polygon(o).contains(Polygon(p)),(g,p)
    fd=' '.join([ring(o,True)]+[ring(p,False) for _,p in P+rocks])
    out.append(f'<g id="{g}" data-name="{name}">\n<path id="floor-{len(out)+1}" class="rm-f-floor_field" data-layer="floor-L0" d="{fd}"/>')
    b=[f'<path id="wall-{tid}" class="rm-s-wall" data-layer="walls" d="{d(o,closed)}"/>']
    for t,p in P:
        if t: i='wall-'+t
        else: i=f'wall-{n}';n+=1
        b.append(f'<path id="{i}" class="rm-s-wall" data-layer="walls" data-pit="1" d="{d(p)}"/>')
    for t,p in rocks: b.append(f'<path id="wall-{t}" class="rm-s-wall" data-layer="walls" d="{d(p)}"/>')
    for q in built.get(g,[]): b.append(f'<path id="wall-{n}" class="rm-s-wall_built" data-layer="walls" d="{q}"/>');n+=1
    out[-1]+='\n'+'\n'.join(b)+'\n</g>'
k=ctx.index((817,1122)); m=ctx.index((783,1122))
sp=ctx[k:m+1]; neck=ctx[:k+1]+ctx[m:]
out.append(f'''<g id="spire-of-vahzl" data-name="Spire of Vahzl">
<path id="floor-6" class="rm-f-floor_field" data-layer="context" d="{d(neck)}"/>
<path id="floor-7" class="rm-f-floor_field" data-layer="floor-L0" d="{d(sp)}"/>
<path id="wall-{n}" class="rm-s-wall" data-layer="walls" data-unreached="1" d="{d(sp,False)}"/>
</g>''')
h=open('drawing.svg').read()
open('out/drawing.svg','w').write(h.replace('</svg>','\n'.join(out)+'\n</svg>'))
