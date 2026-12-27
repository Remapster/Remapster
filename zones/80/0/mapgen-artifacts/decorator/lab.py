import json
d=json.load(open('out/labels.json'))
ex=[l for l in d['labels'] if l['type']=='exit']
L=[]
for e in ex:
    if 'z280' in e['id']: e['arrow'].update(gap=30,length=84); e['label'].update(offset=[100,104],wrap=400)
    else: e['arrow'].update(gap=22,length=70); e['label']['offset']=[-8,-135.6]
def lab(i,ty,an,xy,text,pr,al='center',lead=None,rot=None,wrap=None,why=''):
    e={"id":i,"type":ty,"anchor":{"map":list(an)},"label":{"text":text,"offset":[xy[0]-an[0],xy[1]-an[1]],"align":al,"valign":"middle"}}
    if rot: e['label']['rotate']=rot
    if wrap: e['label']['wrap']=wrap
    if lead: e['leader']={"points":[[x-an[0],y-an[1]] for x,y in lead],"shape":"straight","start":"dot"}
    e['note']=f'gamemap: printed at {pr}'+(('; '+why) if why else '')
    L.append(e)
lab('place.manor','place',(300,724),(107,636),"Count Caffaule's\nManor",(255,684),'left',why='both lines above the grid line at y 704')
lab('place.pikeman','place',(531,920),(333,931),"Pikeman's Way",(333,931))
lab('place.watchdog','place',(864,876),(966,888),"Watchdog\nAlley",(985,905),'left',why='moved east, clear of the house')
lab('place.victory','place',(1152,1130),(1152,1130),"Victory Square",(1145,1015),why='moved south inside the square, clear of the inner walls and stairs')
lab('place.lion','place',(1570,806),(1622,806),"Lion Square",(1675,807),'left',why='moved east, off the wall at x 1599')
lab('place.squire','place',(1640,944),(1744,937),"Squire Alley",(1808,942),'left',why='moved east, clear of the house')
lab('place.cavalry','place',(1550,1044),(1658,1115),"Cavalry Way",(1658,1115))
lab('place.westgate','region',(846,1159),(846,1159),"Westgate",(745,1207),rot=45,why='turned, inside its court; one type smaller, so that it lies on the lawn between the wall, the steps and the grid line')
lab('place.eastgate','region',(1460,1159),(1460,1159),"Eastgate",(1553,1205),rot=-45,why='turned, inside its court; one type smaller, so that it lies on the lawn between the wall, the steps and the grid line')
lab('shop.raimbroy','building',(724,962),(470,552),"Raimbroy's Grocery",(287,552),'right',[(815,884),(815,700),(560,552)],why='the leader goes round by the north, where it crosses only the two edges of the street')
lab('shop.taumila','building',(690,1097),(517,1232),"Taumila's Sundries",(347,1232),'right',[(567,1232)])
lab('guild.tanners','building',(557,1007),(365,1152),"Tanners' Guild",(228,1152),'right',[(420,1152)])
lab('shop.tavern','building',(1433,716),(1320,392),"Lion Springs Tavern",(1130,392),'right',[(1408,392)])
lab('shop.helbort','building',(1393,893),(1210,492),"Helbort's Blades",(1058,492),'right',[(1305,492)])
lab('shop.rosel','building',(1399,966),(1098,552),"Rosel's Armour Shop",(898,552),'right',[(1328,900),(1170,552)])
lab('building.auction','building',(1152,1250),(985,1666),"South\nAuction House",(1145,1666),'left',[(910,1350),(910,1666)])
json.dump({"units":"px","labels":ex+L},open('out/labels.json','w'),indent=1,ensure_ascii=False)
