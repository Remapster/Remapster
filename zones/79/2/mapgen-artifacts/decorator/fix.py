import re
s=open('scratch/build.py').read()
a=s.index('H=[');b=s.index('for i,(X,Y,s,m)')
s=s[:a]+'''H=[(817,758,1,0),(842,746,1.06,1),(868,756,.95,0),
 (942,808,.94,1),(962,826,1,0),(912,868,.95,1),
 (917,908,1,1),(941,902,1.05,0),
 (751,927,.93,0),(764,914,1,1),(812,985,1,0),
 (930,1000,.95,1),(950,1020,1.05,0),
 (906,1066,1.06,0),(923,1044,.95,1),
 (1030,1050,.94,0),(1054,1038,1.06,0),(1080,1052,1,1),
 (1116,1074,.95,1),(1143,1070,1.05,0),(1190,1080,.95,0),
 (1184,1044,.95,0),(1210,1036,1.05,1),(1234,1044,.93,1),
 (1249,1122,1.05,0),(1277,1126,.95,1),(1222,1174,1.05,1),(1137,1162,1,0),
 (1044,1130,1,1),(1008,1172,1.05,0),(976,1220,1,1),
 (858,1144,.95,0),(882,1134,1.06,1),(870,1172,1,1),
 (788,1112,1,0),(756,1172,1.05,1),(789,1206,.95,1),(764,1238,1,0),(754,1286,1,1),(812,1290,.95,0),
 (776,1346,.95,0),(800,1356,1.06,1),(826,1348,1,0),
 (886,1356,1,1),(912,1344,1.08,0),(938,1356,.95,1),
 (1032,1318,1,0),(1062,1324,1.05,1),
 (1072,1364,.95,0),(1098,1372,1,1),(1154,1276,1,0),
 (1146,1386,.95,1),(1198,1384,1.07,0),(1222,1376,.94,0)]
# second arrow of the shared name of z27c and z27e, at the end of z27c's tunnel
out['tunnels'].append('<path id="exit-arrow-z27c" data-layer="decorations" class="rm-s-leader" d="M883,1080 L883,1038"/>')
out['tunnels'].append('<path id="exit-arrow-z27c-head" data-layer="decorations" class="rm-f-label" d="M883,1025 L890.5,1046 L883,1040 L875.5,1046 Z"/>')
'''+s[b:]
open('scratch/build.py','w').write(s)
import json
L=json.load(open('out/labels.json'))
D={l['id']:l for l in L['labels']}
def ex(k,ax,ay,ang,ln,x,y,al,why,**kw):
    l=D['exit.zone_line:'+k]
    l['anchor']={'map':[ax,ay]};l['arrow']={'angle':ang,'gap':0,'length':ln}
    l['label'].update(offset=[x-ax,y-ay],align=al,valign='middle',**kw)
    base=l['note'].split('; ')[0]
    l['note']=base+'; '+why
ex('z27g',904,819,33,48,964,868,'left','arrow from the end of the drawn tunnel')
ex('z27c',876,1003,300,40,890,934,'left','one name for z27c and z27e; the arrow stands at z27e, that of z27c is drawn in decor.svg (exit-arrow-z27c)')
ex('z27a',1014,984,0,40,1072,988,'left','beside the last bend of the tunnel: west of its end there is no room')
ex('z27s',979,1318,90,140,935,1524,'center','on the open sea: the land round the tunnel has no room')
ex('z27q',1171,1350,90,108,1230,1524,'center','on the open sea: the land round the tunnel has no room')
D['sharug-isle'].update(anchor={'map':[695,486]})
D['sharug-isle']['note']='gamemap: printed at (686, 456); moved down so that no grid line runs through it'
D['dvucca-isle'].update(anchor={'map':[1150,796]})
D['dvucca-isle']['note']='gamemap: printed at (1199, 888); moved up, clear of the inlet and the exit names'
i=D['arrapago-islands'];i['type']='place';i['anchor']={'map':[1130,384]};i['label']['text']='The Arrapago Islands'
i['note']='gamemap: printed at (1457, 390), in wide letters across the islands from x 965 on; it stands on the open water at the west part of that name, where it crosses no coast. Not a sea, so no sea capitals'
json.dump(L,open('out/labels.json','w'),indent=2)
