import json
p='out/labels.json'; d=json.load(open(p)); L={l['id']:l for l in d['labels']}
F=' ; feedback: labels-balanced'.replace(' ;',';')
def s(i,text,an,off,al,va='middle',lead=None,att=None,typ=None,rot=None):
    l=L[i]; l['anchor']={'map':an}; b=l['label']
    b['text']=text; b['offset']=off; b['align']=al; b['valign']=va
    if rot is not None: b['rotate']=rot
    if typ: l['type']=typ
    if att: l['leader']={'attach':att,'points':lead,'shape':'straight','start':'dot'}
    l['note']=l['note'].split('; on one line')[0].replace('; feedback: auction-label-side','').replace(F,'')+F
s('place.manor',"Count Caffaule's\nManor",[218,774],[-67,-238],'left',lead=[],att='bottom',typ='building')
L['place.manor']['room']=335
s('shop.grocery',"Raimbroy's\nGrocery",[700,950],[-91,-336],'left',lead=[],att='bottom')
s('exit.zone_line:z6e4',"Northern San d'Oria",[1152,902.5],[0,-204.5],'center','bottom')
s('shop.armour',"Rosel's Armour\nShop",[1398,966],[-100,-450],'right',lead=[[-63,-63],[-63,-450]],att='right')
s('shop.blades',"Helbort's\nBlades",[1395,892],[5,-393],'left',lead=[[-20,-20],[-20,-393]],att='left')
s('shop.tavern',"Lion Springs\nTavern",[1435,711],[345,-71],'left',lead=[[71,-71]],att='left')
s('auction.south',"South Auction\nHouse",[1064,1255],[-85,257],'right',lead=[[-132,132]],att='top')
s('place.pikemans-way',"Pikeman's Way",[881,1088],[0,0],'center',rot=45)
s('place.cavalry-way',"Cavalry Way",[1423,1088],[0,0],'center',rot=-45)
s('place.westgate',"Westgate",[835,1226],[0,0],'center',rot=45)
s('place.eastgate',"Eastgate",[1469,1226],[0,0],'center',rot=-45)
s('shop.sundries',"Taumila's Sundries",[690,1100],[-200,140],'right',lead=[[-140,140]],att='right')
s('guild.tanners',"Tanners' Guild",[555,1057],[-189,95],'right',lead=[[-95,95]],att='right')
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
