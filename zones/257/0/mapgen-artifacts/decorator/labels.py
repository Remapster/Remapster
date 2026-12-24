import json
L=json.load(open('scratch/base-labels.json'))
e={l['id']:l for l in L['labels']}
w=e['exit.zone_line:z752']; w['arrow'].update(gap=272); w['label'].update(offset=[-392,110],align='left',wrap=400)
w['note']='exits: moved under its arrow. gamemap: printed at (285, 1161)'
r=e['exit.zone_line:z754']; r['anchor']={'map':[704,898]}; r['arrow'].update(gap=8,length=24); r['label'].update(offset=[-170,0],align='right',wrap=400); r['leader']={'points':[],'shape':'straight','start':'dot'}
r['note']='exits: not printed on the game map; stands outside the sea, beside the quay'
z=e['exit.residential:zmsa']; z['arrow'].update(gap=4,length=44); z['label'].update(offset=[-16,178],align='right',wrap=240)
z['note']='exits: left of the shore line. gamemap: printed at (1010, 1661); two lines, because one line crosses the shore line'
def a(id,t,x,y,txt,ox,oy,al,pts,note,**k):
    d={'id':id,'type':t,'anchor':{'map':[x,y]},'label':{'text':txt,'offset':[ox,oy],'align':al,'valign':'middle'},'note':note}
    if 'wrap' in k: d['label']['wrap']=k['wrap']
    if pts is not None: d['leader']={'points':pts,'shape':'elbow','start':'dot'}
    if 'room' in k: d['room']=k['room']
    L['labels'].append(d)
a('cafe','building',912,948,'Café des Larmes',-182,-548,'left',[[-240,-548]],'gamemap: printed at (892, 398)')
a('peacekeepers','building',783,935,"Peacekeepers' Coalition",-288,-293,'right',[[-207,-293]],'gamemap: printed at (363, 658), in two lines',wrap=270,room=589)
a('scouts','building',775,1152,"Scouts' Coalition",-240,299,'right',[[-190,299]],'gamemap: printed at (370, 1462)',room=590)
a('library','building',778,1290,'Celennia Memorial Library',-78,506,'left',[[-146,506]],'gamemap: printed at (948, 1798)')
a('auction','building',1065,1345,'Eastern Auction House',20,340,'left',[[-12,340]],'gamemap: printed at (1332, 1440); there it crosses the aqueduct and the walls, so it stands south of the town with a leader')
a('castle','place',1802,1142,'Adoulin Castle',0,0,'center',None,'gamemap: printed at (1802, 1142)')
a('esplanade','region',1318,1182,'Coronal Esplanade',0,0,'center',None,'gamemap: printed at (1370, 1184); the next smaller type, to stand clear of the ramp wall and the gate')
a('big-bridge','place',470,1040,'Big Bridge',0,0,'center',None,'gamemap: printed at (450, 1042)')
json.dump(L,open('out/labels.json','w'),indent=1,ensure_ascii=False)
