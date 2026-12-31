import re
m=lambda P:[(2136-x,y) for x,y in P]
d=lambda P,z=False:'M'+' L'.join('%d,%d'%p for p in P)+('Z' if z else '')
out={'hall':[], 'corridor':[], 'corridor-west':[], 'tunnel':[]}
def w(a,id,P,cls='rm-s-wall_built',un=0,z=False,extra=''):
    out[a].append(f'<path id="{id}" class="{cls}" data-layer="walls"{" data-unreached=\"1\"" if un else ""}{extra} d="{d(P,z)}"/>')
def f(a,id,s,cls='rm-f-floor_built',layer='floor-L0',extra=''):
    out[a].insert(0,f'<path id="{id}" class="{cls}" data-layer="{layer}"{extra} fill-rule="evenodd" d="{s}"/>')
# hall, west half, from the door north; the east half mirrors it on x 1068
low=[(1057,842),(1041,842),(1023,832),(1025,826),(1018,818),(1009,821),(994,808),(998,803),(996,793),(984,793),(977,775),(973,757),(982,752),(982,744),(971,739),(967,725),(969,712),(962,703),(952,707),(939,696),(933,681),(922,660),(918,645),(926,640),(926,632),(918,627),(922,611),(933,591),(939,576),(952,564),(956,569),(962,569),(969,557),(967,547),(968,534),(979,531),(982,526)]
top=[(982,526),(979,518),(968,514),(971,495),(979,477),(996,471),(990,460),(1004,446),(1017,450),(1022,436),(1015,424),(1025,417),(1034,423),(1043,416),(1043,409),(1068,407)]
stage=[(967,547),(979,542),(993,545),(1008,537),(1023,550),(1035,562),(1051,573),(1051,597)]
bench=[(982,526),(1008,527),(1009,508),(1018,488),(1031,475),(1045,468)]
rear=[(979,518),(983,498),(996,471),(1017,450),(1045,438)]
jamb=[(1055,860),(1057,853),(1057,842)]
w('hall','wall-t4fbc7',low); w('hall','wall-t733e4',m(low))
w('hall','wall-t8ac4c',top+m(top)[::-1][1:],un=1)
w('hall','ledge-tae510',stage); w('hall','ledge-t4fd68',m(stage))
w('hall','ledge-teddce',bench); w('hall','ledge-tef06c',m(bench))
w('hall','ledge-t94b43',rear,un=1); w('hall','ledge-t48cde',m(rear),un=1)
holes=''
for id,cx,cy in (('td5c4d',1009,611),('t590f9',1127,611),('tf884e',1009,670),('t2166e',1127,670),('tb25c4',1023,737),('t447ca',1113,737)):
    P=[(cx+a,cy+b) for a,b in((-4,-11),(4,-11),(11,-4),(11,4),(4,11),(-4,11),(-11,4),(-11,-4))]
    w('hall','wall-'+id,P,z=True); holes+=' '+d(P,True)
hall=low+top[1:]; hall=hall+m(hall)[::-1][1:]
f('hall','floor-1',d(hall,True)+holes)
# corridor
rimE=[(967,1071),(970,1078),(973,1085),(974,1091),(972,1097)]
rimW=[(947,1071),(944,1078),(941,1084),(943,1090),(943,1097)]
cw=[(1057,842),(1057,853),(1055,860),(1055,1047),(1031,1071),(967,1071)]
ce=[(1079,842),(1079,853),(1081,860),(1081,1058),(1042,1097),(972,1097)]
w('corridor','wall-t9cb0f',cw); w('corridor','wall-tf2e05',ce)
w('corridor','ledge-1',rimE,'rm-s-wall')
f('corridor','floor-2',d(cw+rimE[1:]+ce[::-1][1:],True))
n=[(947,1071),(870,1071),(831,1110),(831,1196),(857,1196),(857,1121),(881,1097),(943,1097)]
w('corridor-west','wall-t0c88e',n,un=1)
w('corridor-west','wall-1',[(904,1071),(902,1084),(904,1097)],'rm-s-wall',un=1)
w('corridor-west','ledge-2',rimW,'rm-s-wall')
f('corridor-west','floor-3',d(n+rimW[::-1][1:-1],True))
# tunnel
tw=[(943,1097),(941,1108),(942,1124),(950,1130),(950,1145),(944,1150),(926,1158),(922,1173),(925,1185),(925,1207),(929,1220),(939,1241),(948,1264),(950,1278),(966,1283),(972,1295),(971,1308)]
te=[(972,1097),(975,1129),(976,1152),(964,1170),(962,1180),(970,1190),(974,1198),(987,1203),(990,1219),(1001,1241),(1008,1263),(1011,1286),(1011,1308)]
w('tunnel','wall-2',tw,'rm-s-wall'); w('tunnel','wall-3',te,'rm-s-wall')
w('tunnel','wall-4',[(947,1071),(967,1071)])
f('tunnel','floor-4',d(rimW+tw[1:]+te[::-1]+rimE[::-1][1:],True),'rm-f-floor_field')
c=[(971,1308),(965,1317),(943,1328),(932,1353),(986,1376),(994,1353),(1004,1330),(1011,1308)]
f('tunnel','floor-5',d(c,True),'rm-f-floor_field','context')
s=open('drawing.svg').read()
names={'hall':'Hall','corridor':'Corridor','corridor-west':'Corridor, west part','tunnel':'Tunnel'}
g=''.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(v)+'\n</g>\n' for k,v in out.items())
open('out/drawing.svg','w').write(s.replace('</svg>',g+'</svg>'))
