import json,re
def L(i,a,pts,area): return area,f'<path id="{i}" data-layer="stairs" class="rm-s-stair" d="{pts}"/>'
S={
'main-gate':[('gate',[(1074,981,1099,981),(1074,989,1099,989),(1074,997,1099,997),(1074,1005,1099,1005),(1073,1013,1100,1013),(1072,1021,1101,1021)])],
'west-terrace':[('west-n',[(915,1103,935,1103),(910,1111,935,1111)]),
 ('west-diagonal',[(923,1088,935,1100),(928,1082,940,1094),(933,1077,945,1089)]),
 ('west-up',[(873,1115,873,1139),(881,1115,881,1139),(889,1115,889,1140),(897,1115,897,1141),(905,1114,905,1141)]),
 ('west-s',[(908,1141,935,1141),(906,1149,936,1149),(907,1157,937,1157),(908,1165,938,1165)])],
'guild-terraces':[('guild-n',[(1005,1094,1042,1094),(1009,1102,1039,1102),(1011,1110,1037,1110),(1011,1118,1037,1118)]),
 ('guild-s',[(1011,1142,1039,1142),(1011,1150,1039,1150),(1010,1158,1039,1158),(1010,1166,1040,1166),(1009,1174,1042,1174)]),
 ('roof-w',[(963,1095,963,1108),(971,1095,971,1108),(979,1095,979,1108)]),
 ('roof-e',[(1088,1095,1088,1108),(1080,1095,1080,1108),(1072,1095,1072,1108)])],
'inn-terrace':[('inn-n',[(1120,1078,1155,1078),(1124,1086,1155,1086),(1127,1094,1155,1094),(1127,1102,1155,1102),(1127,1110,1155,1110)]),
 ('inn-up',[(1162,1142,1162,1178),(1170,1146,1170,1178),(1178,1147,1178,1178),(1186,1147,1186,1178),(1194,1147,1194,1178),(1202,1148,1202,1178)]),
 ('inn-s',[(1127,1182,1156,1182),(1122,1190,1156,1190),(1125,1198,1156,1198),(1126,1206,1156,1206),(1127,1214,1156,1214)])],
'harbour':[('quay-e',[(905,1212,892,1224),(912,1217,897,1231)]),('quay-w',[(866,1250,854,1262),(872,1254,859,1270)])],
}
out={}
sea=("M0,1345 L440,1345 L524,1383 L545,1386 L586,1382 L626,1386 L661,1386 L691,1383 L724,1386 L750,1383 L768,1380 L782,1371 L806,1353 L818,1344 L827,1332 L836,1310 "
"L851,1306 L866,1299 L891,1276 L908,1257 L916,1255 L998,1256 L1015,1253 L1024,1248 L1030,1229 L1038,1227 L1053,1231 L1061,1240 L1063,1254 L1060,1268 L1060,1293 L1066,1312 L1076,1316 "
"L1088,1318 L1107,1322 L1170,1322 L1176,1331 L1193,1346 L1214,1353 L1232,1349 L1254,1337 L1268,1340 L1293,1340 L1325,1337 L1357,1350 L1372,1350 L1396,1342 L1446,1340 L1498,1346 L1536,1342 L1610,1303 L2048,1303 L2048,2048 L0,2048 Z")
out['harbour']=[f'<path id="water.sea" data-layer="water" class="rm-f-water" d="{sea}"/>']
def lm(i,f,d): return f'<path id="{i}" data-layer="landmarks" class="{f} rm-s-building" d="{d}"/>'
G='rm-f-building'
out['main-gate']=[lm('guard-house',G,'M1106,874 L1136,874 L1140,880 L1140,892 L1136,898 L1106,898 L1102,892 L1102,880 Z')]
out['harbour']+=[lm('sea-travel-agency-wings',G,'M1094,1244 L1126,1244 L1126,1263 L1094,1263 Z'),
 lm('sea-travel-agency',G,'M1105,1239 L1115,1239 L1119,1243 L1119,1264 L1115,1268 L1105,1268 L1101,1264 L1101,1243 Z'),
 lm('boat','rm-f-paper','M960,1267 L968,1262 L987,1262 L995,1267 L987,1272 L968,1272 Z')]
out['west-terrace']=[lm('small-shed',G,'M840,1236 L846,1242 L834,1254 L828,1248 Z')]
out['guild-terraces']=[lm('sheep-shed',G,'M1099,1165 L1119,1165 L1119,1180 L1099,1180 Z')]
def fl(i,d): return f'<path id="{i}" data-layer="decorations" class="rm-f-paper" d="{d}"/>'
def li(i,d): return f'<path id="{i}" data-layer="decorations" class="rm-s-decoration" d="{d}"/>'
out['room-482']=[fl('inn-closed-wing','M1159,1045 L1236,1045 L1236,1082 L1159,1082 Z'),
 fl('inn-counter-back','M1217,1100 L1236,1100 L1236,1113 L1217,1113 Z'),li('inn-counter','M1217,1100 L1217,1113 L1236,1113')]
out['room-484']=[fl('mayor-counter-back','M808,1145 L820,1158 L809,1170 L796,1157 Z'),li('mayor-counter','M808,1145 L820,1158 L809,1170')]
out['town']=[]
for n,(x,y,k) in enumerate([(958,876,1),(835,996,.93),(1207,962,1.06),(1264,1226,.95),(1214,1268,1.05)],1):
  w,h=round(48*k),round(52*k)
  out['town'].append(f'<use id="palm-{n}" data-layer="decorations" href="#rm-palm" x="{round(x-24*k)}" y="{round(y-50*k)}" width="{w}" height="{h}"/>')
for a,fs in S.items():
  for n,ls in fs:
    for j,(x,y,u,v) in enumerate(ls,1):
      out.setdefault(a,[]).append(f'<path id="stair-{n}-{j}" data-layer="stairs" class="rm-s-stair" d="M{x},{y} L{u},{v}"/>')
s=open('decor.svg').read()
for a,e in out.items():
  s=re.sub(rf'(<g id="{a}"[^>]*>\n)',lambda m:m[1]+'\n'.join(e)+'\n',s)
open('out/decor.svg','w').write(s)
d=json.load(open('out/labels.json')); ex=[l for l in d['labels'] if l['type']=='exit']
def lab(i,t,a,text,tx,ty,al,note,bend=None,**k):
  l={"id":i,"type":t,"anchor":{"map":list(a)},"label":{"text":text,"offset":[tx-a[0],ty-a[1]],"align":al,"valign":"middle"},"note":note}
  if 'wrap' in k:l['label']['wrap']=k['wrap']
  if 'room' in k:l['room']=k['room']
  if bend:l['leader']={"points":[[bend[0]-a[0],bend[1]-a[1]]],"shape":"elbow","start":"dot","attach":"left" if al=='left' else "right"}
  return l
d['labels']=ex+[
 lab('guild.weavers','building',(1074,1130),"Weavers' Guild Salesroom",712,896,'right','gamemap: printed at (556, 909), on two lines there too',(840,896),wrap=300,room=481),
 lab('guild.fishermen','building',(976,1144),"Fishermen's Guild Salesroom",730,1024,'right','gamemap: printed at (591, 1037), on two lines there too',(894,1024),wrap=330,room=480),
 lab('house.mayor','building',(838,1175),"Mayor's Residence",616,1175,'right','gamemap: printed at (512, 1213), on two lines there too; moved up to clear the grid line at y 1216',None,wrap=200,room=484),
 lab('inn.shepherds-muster','building',(1230,1126),"Shepherd's Muster",1384,994,'left','gamemap: printed at (1578, 961); moved down off the grid line at y 960',(1362,994),room=482),
 lab('shop.sea-travel-agency','building',(1110,1254),"Sea Travel Agency",1344,1292,'left','gamemap: printed at (1534, 1292)',(1148,1292)),
 lab('gate.main','place',(1081,886),"Main Gate",1180,858,'left','gamemap: printed at (1286, 858), in italics and as large as the other names, so a place and not a door')]
m=[l for l in d['labels'] if l['id']=='house.mayor'][0]
m['leader']={"points":[[-100,0]],"shape":"elbow","start":"dot","attach":"right"}
json.dump(d,open('out/labels.json','w'),indent=1)
