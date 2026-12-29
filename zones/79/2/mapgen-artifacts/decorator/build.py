import re,sys
sys.path.insert(0,'scratch')
from coast import P
src=re.sub(r'(<g id="[^"]+" data-name="[^"]*">\n).*?(</g>)',r'\1\2',open('decor.svg').read(),flags=re.S)
out={k:[] for k in('coast','mire-g6','mire-h9','mire-g10','mire-i10','tunnels')}
f=lambda pts:'M'+' L'.join(f'{x:g},{y:g}' for x,y in pts)
isl=[[(1656,1103),(1662,1099),(1668,1102),(1664,1108),(1657,1107)],
     [(1739,342),(1746,338),(1752,343),(1747,351),(1740,348)],
     [(1739,458),(1745,457),(1747,463),(1741,465)],
     [(1755,481),(1761,478),(1765,483),(1760,489),(1755,487)]]
d=['M64,64 L1984,64 L1984,1984 L64,1984 Z']
for n,(p,pts) in P.items():
    q=[(min(x,1984),y) for x,y in pts]
    if n<=6: q=[(1984,q[0][1])]+q
    if n==7: q=[(1984,1268)]+q
    d.append(f(q)+' Z')
d+=[f(i)+' Z' for i in isl]
out['coast'].append('<path id="water.sea" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="'+' '.join(d)+'"/>')
for i,q in enumerate(isl,1):
    out['coast'].append(f'<path id="islet-{i}" data-layer="decorations" data-unreached="1" class="rm-s-decoration" d="{f(q)} Z"/>')
def pond(area,name,fill,edge):
    out[area].append(f'<path id="water.{name}" data-layer="water" class="rm-f-pond" d="{fill} Z"/>')
    out[area].append(f'<path id="water.{name}.edge" data-layer="water" class="rm-s-water_edge" d="{edge}"/>')
pond('mire-h9','pond-h8','M946,1059 L950,1060 L956,1068 L956,1076 L950,1082 L937,1081 L938,1072 L939,1062','M946,1059 L950,1060 L956,1068 L956,1076 L950,1082 L937,1081')
pond('mire-h9','pond-h9','M984,1126 L972,1126 L966,1128 L965,1138 L968,1148 L984,1149 L981,1138 L981,1130','M984,1126 L972,1126 L966,1128 L965,1138 L968,1148 L984,1149')
a='M921,1225 L921,1229 L918,1232 L918,1241 L914,1241 L903,1231 L903,1226 L905,1223 L917,1222'
pond('mire-g10','pond-g10',a,a+' Z')
a='M1064,1222 L1067,1223 L1075,1229 L1081,1230 L1081,1237 L1075,1245 L1066,1244 L1059,1232 L1059,1230'
pond('mire-i10','pond-h10',a,a+' Z')
a='M1101,1191 L1113,1201 L1113,1206 L1109,1210 L1098,1209 L1094,1205 L1097,1200 L1098,1192'
pond('mire-i10','pond-i9',a,a+' Z')
pond('mire-g10','spring-west','M837,1257 L835,1264 L837,1274 L841,1274 L844,1267 L841,1262','M835,1264 L841,1262 L844,1267 L841,1274')
pond('mire-g10','spring-east','M858,1259 L853,1260 L853,1268 L858,1268 L859,1266 L859,1260','M858,1259 L853,1260 L853,1268 L858,1268')
def arrow(area,i,X,Y):
    out[area].append(f'<use id="one-way-{i}" data-layer="decorations" href="#rm-one-way" x="{X-28.6:g}" y="{Y-13.65:g}" width="72.8" height="26" transform="rotate(90 {X} {Y})"/>')
arrow('mire-g6',1,832,807);arrow('mire-g6',2,825,873);arrow('mire-g10',3,935,1190)
# hills of the game map: foot in px, scale, mirrored
H=[(817,758,1,0),(842,746,1.06,1),(868,756,.95,0),
 (942,808,.94,1),(962,826,1,0),(906,870,.95,1),
 (924,976,1,1),(949,970,1.05,0),
 (751,927,.93,0),(764,914,1,1),(812,985,1,0),
 (934,1006,.95,1),(950,1020,1.05,0),
 (906,1066,1.06,0),(923,1044,.95,1),
 (1022,1054,.94,0),(1046,1040,1.06,0),(1080,1052,1,1),
 (1131,1066,.95,1),(1157,1073,1.05,0),(1186,1084,.95,0),
 (1178,1051,.95,0),(1204,1051,1.05,1),(1231,1050,.93,1),
 (1249,1122,1.05,0),(1277,1126,.95,1),(1222,1174,1.05,1),(1137,1162,1,0),
 (1044,1130,1,1),(1008,1172,1.05,0),(976,1220,1,1),
 (858,1144,.95,0),(889,1143,1.06,1),(870,1172,1,1),
 (788,1112,1,0),(756,1172,1.05,1),(789,1206,.95,1),(764,1238,1,0),(754,1286,1,1),(812,1290,.95,0),
 (776,1346,.95,0),(800,1356,1.06,1),(826,1348,1,0),
 (886,1356,1,1),(912,1344,1.08,0),(938,1356,.95,1),
 (1032,1318,1,0),(1062,1324,1.05,1),
 (1072,1364,.95,0),(1098,1372,1,1),(1154,1276,1,0),
 (1146,1386,.95,1),(1198,1384,1.07,0),(1222,1376,.94,0)]
for i,(X,Y,s) in enumerate([(1054,1056,1),(897,1378,.92)],1):
    out['coast'].append(f'<use id="mountain-{i}" data-layer="decorations" href="#rm-mountain" x="{X-60*s:g}" y="{Y-78*s:g}" width="{120*s:g}" height="{80*s:g}"/>')
out['mire-i10'].append('<use id="camp-tent" data-layer="landmarks" href="#rm-hut" x="1172" y="1092" width="32" height="28"/>')
# second arrow of the shared name of z27c and z27e, at the end of z27c's tunnel
out['tunnels'].append('<path id="exit-arrow-z27c" data-layer="decorations" class="rm-s-leader" d="M883,1080 L883,1038"/>')
out['tunnels'].append('<path id="exit-arrow-z27c-head" data-layer="decorations" class="rm-f-label" d="M883,1025 L890.5,1046 L883,1040 L875.5,1046 Z"/>')
for i,(X,Y,s,m) in enumerate(H,1):
    if i in(16,17,18,44,45,46): continue
    t=f' transform="translate({2*X} 0) scale(-1 1)"' if m else ''
    out['coast'].append(f'<use id="hill-{i}" data-layer="decorations" href="#rm-hill" x="{X-18*s:.1f}" y="{Y-32*s:.1f}" width="{36*s:.1f}" height="{34*s:.1f}"{t}/>')
for k,v in out.items():
    src=re.sub(rf'(<g id="{k}"[^>]*>\n)',lambda m:m[1]+'\n'.join(v)+('\n' if v else ''),src)
open('out/decor.svg','w').write(src)
