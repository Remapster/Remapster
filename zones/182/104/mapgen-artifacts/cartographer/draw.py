import re
# (area, id, class b/n, points); consecutive pieces share end points and close into one ring
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
B,N='rm-s-wall_built','rm-s-wall'
ring=[
('top-arena','wall-t26938',B,P('1064,679 1402,679')),
('top-arena','wall-te76a9',B,P('1402,679 1402,687 1406,691 1406,705')),
('top-arena','wall-t414e5',B,P('1406,705 1301,705 1301,756 1299,771 1295,785 1288,799 1278,810 1267,820 1253,827 1239,831 1224,833 917,833')),
('fountain-arena','wall-t7a1bd',B,P('917,833 917,935')),
('garden-arena','wall-t606e0',B,P('917,935 1243,935')),
('garden-arena','wall-t513e8',N,P('1243,935 1250,938 1256,945 1262,948 1275,961 1291,970 1298,974 1301,986')),
('garden-arena','wall-t569c8',B,P('1301,986 1301,1038 1339,1038 1339,1114 1301,1114 1301,1191 1406,1191')),
('garden-arena','wall-t502ba',B,P('1406,1191 1406,1205 1402,1209 1402,1217')),
('garden-arena','wall-t81578',B,P('1402,1217 917,1217')),
('west-arena','wall-tbfb48',B,P('917,1217 917,1319')),
('conflux-arena','wall-tfaf0f',B,P('917,1319 1243,1319')),
('conflux-arena','wall-tcfc47',N,P('1243,1319 1250,1322 1256,1332 1256,1345 1262,1358 1268,1364 1282,1362 1296,1368 1303,1373')),
('conflux-arena','wall-t81ba3',B,P('1303,1373 1303,1396 1301,1411 1295,1425 1288,1439 1278,1450 1267,1460 1253,1467 1239,1471 1224,1473')),
('conflux-arena','wall-t012df',B,P('1224,1473 1209,1471 1195,1467 1181,1460 1170,1450 1160,1439 1153,1425 1149,1411 1147,1396 1147,1345')),
('west-arena','wall-t18d3c',B,P('1147,1345 814,1345 814,1383 738,1383 738,1345')),
('west-arena','wall-t99741',B,P('738,1345 712,1345 697,1343 683,1339 669,1332 658,1322 648,1311 641,1297 637,1283 635,1268 635,1249')),
('west-arena','wall-t44cc8',N,P('635,1249 638,1242 645,1236 648,1230 661,1217 665,1205 674,1194 686,1191')),
('west-arena','wall-te17a2',B,P('686,1191 744,1191')),
('west-arena','wall-tef78f',N,P('744,1191 757,1193 776,1198 789,1198 795,1194 812,1191')),
('west-arena','wall-td152d',B,P('812,1191 1147,1191')),
('garden-arena','wall-t3251a',B,P('1147,1191 1147,1114 1109,1114 1109,1038 1147,1038 1147,961')),
('fountain-arena','wall-te779c',B,P('1147,961 814,961 814,999 738,999 738,961')),
('fountain-arena','wall-ta30a2',B,P('738,961 661,961 661,1030')),
('fountain-arena','wall-t14cae',B,P('661,1030 656,1032 646,1040 635,1043 635,706')),
('fountain-arena','wall-t02ebe',B,P('635,706 643,706 647,702 661,702')),
('fountain-arena','wall-tb2f86',B,P('661,702 661,807 738,807 738,769 814,769 814,807')),
('fountain-arena','wall-tbf2aa',B,P('814,807 1147,807')),
('top-arena','wall-te34fc',B,P('1147,807 1147,705 1077,705')),
('top-arena','wall-1',B,P('1077,705 1077,700 1068,689 1064,679')),
]
for a,b in zip(ring,ring[1:]+ring[:1]): assert a[3][-1]==b[3][0],(a[1],b[1])
closed=[
('fountain-arena','wall-2',B,P('749,846 803,846 814,857 814,911 803,922 749,922 738,911 738,857')),
('fountain-arena','wall-t4653e',B,P('707,879 717,879 717,889 707,889')),
('fountain-arena','wall-tf6625',B,P('835,879 845,879 845,889 835,889')),
('west-arena','wall-t86a62',B,P('707,1263 717,1263 717,1273 707,1273')),
('west-arena','wall-t4b633',B,P('835,1263 845,1263 845,1273 835,1273')),
('conflux-arena','wall-t8d354',N,P('1260,1426 1268,1429 1268,1435 1266,1441 1260,1444 1254,1441 1252,1435 1255,1430')),
]
def edge(i): return next(r[3] for r in ring if r[1]==i)
sand=[
('garden-arena','floor-2',edge('wall-t513e8')+P('1300,993 1288,995 1277,1004 1268,1005 1254,1000 1242,1001 1232,993 1231,981 1235,970 1234,948')),
('garden-arena','floor-3',P('1261,1019 1272,1026 1284,1039 1296,1050 1295,1066 1306,1075 1309,1087 1297,1100 1288,1119 1275,1126 1262,1126 1251,1116 1246,1103 1236,1093 1228,1080 1232,1066 1240,1058 1237,1044 1250,1031')),
('west-arena','floor-4',edge('wall-t44cc8')+P('697,1197 699,1210 705,1224 701,1237 702,1251 688,1261 672,1259 660,1255 648,1258')),
('west-arena','floor-5',edge('wall-tef78f')+P('806,1199 802,1206 790,1209 776,1205 762,1204 750,1200')),
('conflux-arena','floor-6',edge('wall-tcfc47')+P('1298,1377 1286,1382 1268,1382 1256,1376 1244,1371 1238,1364 1241,1346 1234,1332')),
]
d=lambda p,z=True:'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if z else '')
outer=[]
for r in ring: outer+=r[3][:-1]
names={'terraces':'Terraces','top-arena':'Top arena','fountain-arena':'Fountain arena','garden-arena':'Garden arena','west-arena':'West arena','conflux-arena':'Conflux arena'}
g={k:[] for k in names}
g['terraces'].append(f'<path id="floor-1" data-layer="floor-L0" class="rm-f-floor_built" fill-rule="evenodd" d="{d(outer)} {" ".join(d(c[3]) for c in closed)}"/>')
for a,i,p in sand: g[a].append(f'<path id="{i}" data-layer="floor-L0" class="rm-f-floor_field" d="{d(p)}"/>')
for a,i,c,p in ring: g[a].append(f'<path id="{i.replace("auto-","wall-")}" data-layer="walls" class="{c}" d="{d(p,False)}"/>')
for a,i,c,p in closed: g[a].append(f'<path id="{i}" data-layer="walls" class="{c}" d="{d(p)}"/>')
s=open('drawing.svg').read()
body='\n'.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(v)+'\n</g>' for k,v in g.items())
open('out/drawing.svg','w').write(s.replace('</defs>','</defs>\n'+body))
