import json
d=json.load(open('scratch/labels.start.json')); L={l['id']:l for l in d['labels']}
def ex(i,anchor,ang,gap,ln,at,align='center',valign='middle',wrap=None,why=''):
    l=L['exit.'+i]; l['anchor']['map']=anchor; l['arrow']={'angle':ang,'gap':gap,'length':ln}
    b=l['label']; b['offset']=[at[0]-anchor[0],at[1]-anchor[1]]; b['align']=align; b['valign']=valign
    b.pop('wrap',None)
    if wrap: b['wrap']=wrap
    l['note']+='; '+why
ex('zone_line:z742',[443,1107],180,50,40,(334,1088),'right',wrap=320,why='on the land of the way, the arrow from the end of the drawn road')
ex('zone_line:z744',[1532,1128],0,196,46,(1802,1142),'left',wrap=320,why='past the arrow, which starts where the bridge ends')
ex('zone_line:z748',[754,685],0,4,30,(772,782.5),'right',wrap=240,why='just below the arrow, set to the right so that both lines keep clear of the coast; the game map does not print it')
ex('zone_line:z74a',[1356,1000],225,4,40,(1195,924),why='on open land, clear of the square; the game map does not print it')
ex('zone_line:z746',[1193,1498],180,0,40,(1310,1498),'left',why='on the water: no room on the land by the way; leader in place of an arrow, which would lie on the square')
l=L['exit.zone_line:z746']; del l['arrow']; l['leader']={'points':[],'shape':'straight','start':'dot'}
ex('residential:zms8',[942,1491],135,46,48,(895,1650),why='gamemap: printed at (820, 1656), moved off the city wall')
def add(i,t,text,anchor,at,note,align='center',wrap=None,leader=None):
    l={'id':i,'type':t,'anchor':{'map':list(anchor)},'label':{'text':text,'offset':[at[0]-anchor[0],at[1]-anchor[1]],'align':align,'valign':'middle'},'note':note}
    if wrap: l['label']['wrap']=wrap
    if leader is not None: l['leader']={'points':[[x-anchor[0],y-anchor[1]] for x,y in leader],'shape':'straight','start':'dot'}
    d['labels'].append(l)
add('place.platea','door','Platea Triumphus',(1020,1088),(1004,1004),'gamemap: printed at (1119, 1006), across the wall; moved inside the square, in the size that fits there')
add('place.big-bridge','place','Big Bridge',(1560,1088),(1553,1056),'gamemap: printed at (1580, 1087)')
add('place.jorius','region','Jorius Yett',(560,1088),(545,1068),'gamemap: printed at (560, 1219); moved into the street it names')
add('hall.couriers','building',"Couriers' Coalition",(871,951),(740,870),'gamemap: printed at (324, 603); moved off the city wall','right',leader=[(790,870)])
add('hall.pioneers','building',"Pioneers' Coalition",(650,1003),(588.5,925),'gamemap: printed at (326, 807); moved off the city wall','center',leader=[])
add('hall.mummers','building',"Mummers'\nCoalition",(850,1363),(774,1514),'gamemap: printed at (380, 1496); moved to the water by the hall, as its leader crossed the city wall')
d['labels'][-1]['leader']={'points':[],'shape':'straight','start':'dot'}
add('hall.inventors','building',"Inventors' Coalition",(1272,1250),(1500,1418),'gamemap: printed at (1712, 1417)','left',leader=[(1440,1418)])
add('auction','building','Western Auction House',(672,1274),(478,1406),'gamemap: printed at (391, 1382); moved left off the city wall','right',leader=[(540,1406)])
json.dump(d,open('out/labels.json','w'),indent=2,ensure_ascii=False)

json.dump([
{"id":"exit-rala-south-no-arrow","for":["reviewer"],"text":"The exit to Rala Waterways has a leader with a dot in place of an arrow. The covered way ends right beside the square, so an arrow from its end would lie on the square's floor. The land beside it is too narrow for the name, so the name stands on the water.","applies_to":{"box":[1170,1470,1600,1530]}},
{"id":"leaders-as-printed","for":["reviewer"],"text":"The leaders of Western Auction House and Inventors' Coalition cross more lines than N-11 allows: the first the city wall and the coast, the second the street. The game map draws both this way, and neither name fits on the land by its building.","applies_to":{"box":[140,1240,1790,1440]}},
{"id":"lighthouse-on-quay-wall","for":["reviewer"],"text":"The base of the lighthouse overlaps the quay wall, as on the game map. decor-check names it; it is meant.","applies_to":{"box":[1300,438,1328,466]}},
{"id":"residence-past-exit","for":["reviewer"],"text":"The gold residence runs about 40 px past the residential exit, as the game map fills it (R-06). No way is drawn there; the arrow starts at its end.","applies_to":{"box":[896,1448,1006,1535]}},
{"id":"ceizak-name-two-rows","for":["reviewer"],"text":"Ceizak Battlegrounds keeps one line of text on each side of the grid line y 1088, which touches no letter. The land of the way is 140 px high, from y 1018 to 1158: 70 px of it lie in each row, and the two lines need 88. In one line the name is too long for the land beside the arrow. The game map prints it in the same two lines.","applies_to":{"box":[64,1018,400,1158]}},
{"id":"rala-north-west-text-box","for":["reviewer"],"text":"The text box of the north-west Rala Waterways overlaps the coast at its top left corner only, where the short first line leaves it empty. The letters keep clear of the coast.","applies_to":{"box":[560,735,780,832]}}
],open('out/handoff.json','w'),indent=1)
