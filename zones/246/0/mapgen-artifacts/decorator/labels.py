import json
L=json.load(open('labels.json')) if json.load(open('labels.json')).get('labels') else json.loads(__import__('subprocess').run(['git','show','04ebd81:out/labels.json'],capture_output=True,text=True).stdout)
E={l['id']:l for l in L['labels']}
def ex(i,gap,length,off,**k):
    e=E['exit.'+i];e['arrow'].update(gap=gap,length=length);e['label']['offset']=off;e['label'].update(k)
ex('zone_line:z6u0',136,84,[236,0])
ex('zone_line:z6u4',42,84,[-37,-157],valign='middle')
E['exit.zone_line:z6u2']['arrow']['angle']=105
ex('zone_line:z6u2',82,120,[-236,283],valign='middle')
ex('residential:zmrs',10,60,[-82,0])
def lab(i,t,a,text,off,note,rot=None,align='center',leader=None,room=None,**k):
    l={'id':i,'type':t,'anchor':{'map':a},'label':{'text':text,'offset':off,'align':align,'valign':'middle',**k},'note':note}
    if rot: l['label']['rotate']=rot
    if leader: l['leader']=leader
    if room: l['room']=room
    L['labels'].append(l)
lab('bridge.harbor','place',[1300,985],'Harbor Bridge',[112,-50],'gamemap: printed at (1412, 943)')
for n,y,p in(('north',896,865),('south',1152,1176)):
    lab('agency.'+n,'door',[1097,y],'Air Travel Agency',[0,0],f'gamemap: printed at (1109, {p}); there it runs across the walls of both halls, so it stands wrapped, in a smaller type, between the two halls it names',wrap=105)
for i,t,x,y,p in(('sandoria',"San d'Oria",995,620,(994,576)),('kazham','Kazham',1197,620,(1196,598)),('bastok','Bastok',992,1428,(992,1432)),('windurst','Windurst',1195,1428,(1195,1455))):
    lab('dock.'+i,'water_name',[x,y],t,[0,0],f'gamemap: printed at {p}',rot=-90)
lab('shop.dutyfree','building',[1002,1037],'Duty-Free Shop',[-140,363],'gamemap: printed at (882, 1634); moved up along the same leader, nearer to the shop',align='right',room=469,leader={'points':[[-120,0]],'shape':'elbow','start':'dot'},wrap=200)
lab('shop.stables','building',[1228,1028],'Chocobo Stables',[184,154],'gamemap: printed at (1627, 1194)',align='left',room=468,leader={'points':[[154,154]],'shape':'straight','start':'dot'})
json.dump(L,open('out/labels.json','w'),indent=1,ensure_ascii=False)
