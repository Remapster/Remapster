import re
D=open('drawing.svg').read()
def W(i,rev=False):
    d=re.search(r'id="%s"[^>]* d="([^"]+)"'%re.escape(i),D).group(1)
    p=[tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',d)]
    return p[::-1] if rev else p
def P(pts,close=True):
    o=[]
    for q in pts:
        if not o or o[-1]!=q:o.append(q)
    return 'M'+' L'.join('%d,%d'%q for q in o)+(' Z' if close else '')
north=[(1358,867),(1371,851),(1389,846),(1398,829),(1421,817),(1432,798),(1456,788),(1469,769),(1494,757),(1503,736),(1527,719),(1531,694),(1552,671),(1549,642),(1567,611),(1561,574),(1580,540),(1573,498),(1592,455),(1584,408),(1603,361),(1596,309),(1618,258),(1609,203),(1628,148),(1620,92),(1636,40),(1632,0)]
south=[(1149,1333),(1139,1348),(1144,1369),(1131,1388),(1136,1412),(1122,1436),(1130,1466),(1118,1493),(1125,1527),(1109,1561),(1117,1601),(1100,1642),(1110,1688),(1092,1731),(1101,1780),(1083,1828),(1092,1879),(1074,1930),(1083,1984),(1070,2048)]
w29=W('wall-29'); i=w29.index((1256,1150)); j=w29.index((1268,1188))
w28=W('wall-28'); a=w28.index((1247,1111)); b=w28.index((1246,1146))
sea=(north[::-1]+W('wall-32')+W('wall-14',True)+W('wall-2',True)+W('wall-15')+W('wall-23')+w28[a:b+1]+W('wall-24')
 +w29[j:i+1][::-1]+W('wall-25')+south+[(2048,2048),(2048,0)])
sea_d=' '.join([P(sea)]+[P(W(k)) for k in('wall-16','wall-17','wall-18')])
pool_d=P(W('wall-3')+W('wall-13'))+' '+P(W('wall-20'))
X=[]
def add(area,s): X.append((area,s))
add('cove',f'<path id="water.pool" class="rm-f-water" data-layer="water" fill-rule="evenodd" d="{pool_d}"/>')
add('cove',f'<path id="water.sea" class="rm-f-water" data-layer="water" fill-rule="evenodd" d="{sea_d}"/>')
add('north-shore',f'<path id="coast.north" class="rm-s-decoration" data-layer="decorations" data-unreached="1" d="{P(north,False)}"/>')
add('far-shore',f'<path id="coast.south" class="rm-s-decoration" data-layer="decorations" data-unreached="1" d="{P(south,False)}"/>')
def wreck(i,pts): add('headlands',f'<path id="wreck.{i}" class="rm-f-paper rm-s-decoration" data-layer="landmarks" d="{P(pts)}"/>')
# south piece of the wreck: long spars first, then platforms and mast stumps over them
wreck('south.spar-1',[(1384,1220),(1392,1192),(1424,1149),(1446,1127),(1449,1130),(1428,1152),(1396,1194),(1388,1221)])
wreck('south.spar-2',[(1409,1160),(1413,1139),(1425,1118),(1442,1103),(1445,1106),(1429,1121),(1417,1141),(1413,1161)])
wreck('south.top-1',[(1418,1109),(1432,1114),(1427,1122),(1413,1117)])
wreck('south.top-2',[(1419,1126),(1434,1131),(1428,1142),(1413,1137)])
wreck('south.mast',[(1419,1100),(1423,1100),(1423,1148),(1419,1148)])
wreck('south.deck',[(1413,1158),(1430,1167),(1416,1188),(1399,1179)])
wreck('north.mast',[(1438,955),(1442,955),(1444,993),(1440,993),(1437,968)])
wreck('north.top',[(1429,931),(1443,933),(1443,945),(1433,944)])
wreck('north.deck',[(1438,940),(1455,941),(1453,955),(1437,954)])
def deb(i,pts): add('cove',f'<path id="debris.{i}" class="rm-f-paper rm-s-decoration" data-layer="decorations" d="{P(pts)}"/>')
deb('plank-1',[(870,1118),(874,1117),(880,1136),(876,1137)])
deb('plank-2',[(931,1109),(941,1117),(938,1120),(928,1112)])
deb('plank-3',[(1015,1137),(1018,1135),(1024,1152),(1020,1153)])
deb('box-1',[(1006,1086),(1012,1086),(1012,1092),(1006,1092)])
deb('barrel-1',[(990,1116),(997,1116),(997,1121),(990,1121)])
deb('barrel-2',[(1000,1112),(1005,1112),(1006,1118),(1001,1119)])
deb('plank-4',[(938,977),(948,984),(946,987),(936,980)])
S=open('decor.svg').read()
for area in dict.fromkeys(a for a,_ in X):
    S=re.sub(r'(<g id="%s"[^>]*>\n)'%area,lambda m:m.group(1)+''.join(s+'\n' for a,s in X if a==area),S,count=1)
open('out/decor.svg','w').write(S)
