import json
def e(id,text,box,who=('decorator','reviewer'),meant=False):
    d={'id':id,'for':list(who),'text':text,'applies_to':{'box':box}}
    if meant:d['meant']=True
    return d
H=[
e('coast','The coast is drawn here, in the group coast (wall-901 to wall-904), from the game map: the data has no sea. Water goes on its outer side; no second line is needed. It is open at the three bridges.',[64,400,1700,1984],('decorator',)),
e('ponds','The four ponds are holes in the floor with no line. Their water and thin edge are the decorator\'s.',[524,1160,1338,1426]),
e('market-bridge','Market Bridge is on the game map only, drawn after it as context. It has no exit, so reach calls it an island.',[1405,340,1535,525],meant=True),
e('great-jeuno-bridge','The bridge to Sauromugue Champaign follows the angle of the data (24 degrees), not the steeper one of the game map. The exit label and arrow start out on top of it and need another place.',[1495,535,1700,640]),
e('keep','A keep with four corner towers and a tall tower in the middle; nobody can enter it, so it is a closed outline. A tower landmark would explain it.',[1312,864,1344,896],meant=True),
e('breastworks','Four free-standing pieces of thick fort wall, each a narrow closed block. Their short spurs are left out.',[1183,718,1324,814],('reviewer',),True),
e('gate-towers','The small squares in pairs are the towers of the gates; the way goes between them.',[1074,605,1500,1752],('decorator','reviewer')),
e('fort-wall','The wall with a walk on top. Its two stairs, plain floor here, run along the inner side: one comes down at (1253, 687), the other at (1300, 716). The gate _2j1 at (1271, 707) is left open in both lines so that the way through shows; its sides are on walls-hidden.',[1216,656,1336,752]),
e('gun-platforms','The small horseshoes are raised stone platforms with a ramp at the open end.',[790,1015,1163,1580]),
e('ledges','ledge-1 to ledge-24 follow the bare rock faces in the height map, 1.3 to 2.6 yalm high. Low places between them can be walked up, so the lines have gaps and open ends.',[600,960,1300,1680]),
e('pale-ridges','ledge-25 to ledge-33 are the pale ridges; where a ridge is too narrow for two sides it is one line. The game map does not draw them. Nobody gets on top.',[1344,786,1484,1358]),
]
for i,b in enumerate([[1344,786,1384,886],[1342,1286,1392,1358],[1414,942,1438,976],[1464,1070,1483,1109]]): H.append(e('ridge-top-%d'%(i+1),'The top of a pale ridge, which nobody reaches.',b,('reviewer',),True))
for i,b in enumerate([[1149,607,1171,631],[1379,675,1398,699],[1076,775,1095,800],[1289,818,1314,835],[1476,1115,1500,1125],[1075,1733,1100,1751]]): H.append(e('tower-%d'%(i+1),'The inside of the two gate towers, which nobody enters.',b,('reviewer',),True))
json.dump(H,open('out/handoff.json','w'),indent=1)
