import json
d=json.load(open('out/labels.json'))
ex=d['labels'][0]
ex['anchor']={'map':[1083,736]}
ex['arrow']={'angle':270.0,'gap':0,'length':70}
ex['label']['offset']=[22,-88]
def L(i,text,typ,an,off,pr,leader=None,room=None,extra='',**k):
    o={'id':i,'type':typ,'anchor':{'map':an},'label':{'text':text,'offset':off,'align':'left',**k},'note':f'gamemap: printed at ({pr[0]}, {pr[1]}){extra}'}
    if room:o['room']=room
    if leader:o['leader']=leader
    return o
d['labels']=[ex,
L('guild.weavers',"Weavers' Guild Salesroom",'building',[1073,1126],[400-1073,911-1126],(400,909),{'points':[[-235,-235]],'shape':'elbow','start':'none'},481,wrap=330),
L('guild.fishermen',"Fishermen's Guild Salesroom",'building',[979,1127],[400-979,1039-1127],(400,1037),{'points':[[-108,-108]],'shape':'elbow','start':'none'},480,wrap=400),
L('residence.mayor',"Mayor's Residence",'building',[816,1163],[408-816,1152-1163],(408,1213),{'points':[[-60,20]],'shape':'elbow','start':'none'},484,', which lies across a grid line; moved up between two lines',wrap=230),
L('gate.main',"Main Gate",'place',[1120,885],[1180-1120,858-885],(1180,858)),
L('inn.shepherds',"Shepherd's Muster",'building',[1218,1068],[1384-1218,988-1068],(1384,961),{'points':[[80,-80]],'shape':'elbow','start':'none'},482,', which lies on a grid line; moved down below it'),
L('agency.sea-travel',"Sea Travel Agency",'building',[1116,1258],[1344-1116,1293-1258],(1344,1293),{'points':[[35,35]],'shape':'elbow','start':'none'}),
]
json.dump(d,open('out/labels.json','w'),indent=1)
