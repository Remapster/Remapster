import json
d=json.load(open('scratch/labels.start.json')); L=[l for l in d['labels']]
def lab(id,type,text,anchor,off,align='left',note='',**k):
    e=dict(id=id,type=type,anchor={'map':list(anchor)},label=dict(text=text,offset=[off[0]-anchor[0],off[1]-anchor[1]],align=align,valign='middle'),note=note)
    if 'wrap' in k: e['label']['wrap']=k.pop('wrap')
    if 'pts' in k: e['leader']=dict(points=[[x-anchor[0],y-anchor[1]] for x,y in k.pop('pts')],shape='straight',start=k.pop('start','dot'),attach=k.pop('attach'))
    e.update(k); L.append(e)
g=lambda x,y:f'gamemap: printed at ({x}, {y})'
lab('place.manor','place',"Count Caffaule's Manor",(217,775),(106,650),note=g(258,684)+'; on one line above the 704 grid line, which the second line would cross')
lab('place.pikemans-way','place',"Pikeman's Way",(530,930),(484,930),'right',note=g(334,930))
lab('place.watchdog-alley','place','Watchdog\nAlley',(865,930),(952,888),note=g(994,904))
lab('place.victory-square','region','Victory Square',(1152,1005.6),(1152,1005.6),'center',note=g(1147,1014))
lab('place.westgate','place','Westgate',(800,1210),(730,1190),'right',note=g(746,1205))
lab('place.eastgate','place','Eastgate',(1504,1210),(1578,1190),note=g(1555,1203))
lab('place.lion-square','place','Lion Square',(1560,806),(1622,806),note=g(1676,806))
lab('place.squire-alley','place','Squire Alley',(1630,955),(1704,912),note=g(1808,942))
lab('place.cavalry-way','place','Cavalry Way',(1530,1077),(1546,1118),note=g(1660,1115))
lab('shop.tavern','building','Lion Springs Tavern',(1432,712),(1320,392),'right',note=g(1130,392),room=329,pts=[(1410,392)],attach='right')
lab('shop.blades','building',"Helbort's Blades",(1392,890),(1211,492),'right',note=g(1060,492),room=331,pts=[(1304,492)],attach='right')
lab('shop.armour','building',"Rosel's Armour Shop",(1376,966),(1099,552),'right',note=g(900,552),room=332,pts=[(1210,552)],attach='right')
lab('shop.grocery','building',"Raimbroy's Grocery",(698,945),(472,552),'right',note=g(288,552)+'; feedback: raimbroy-on-room-333',room=333,pts=[(500,552)],attach='right')
lab('guild.tanners','building',"Tanners' Guild",(565,1051),(366,1152),'right',note=g(230,1151),room=326,pts=[(464,1152)],attach='right')
lab('shop.sundries','building',"Taumila's Sundries",(680,1076),(490,1240),'right',note=g(347,1232),room=330,pts=[(516,1240)],attach='right')
lab('auction.south','building','South Auction House',(1060,1281),(900,1668),'right',note=g(1145,1665)+'; feedback: auction-label-side',pts=[(912,1429),(912,1668)],attach='right')
lab('stables','building','Chocobo Stables',(1130,1398),(1194,1534),note=g(1374,1534),pts=[(1130,1534)],attach='left')
for l in L:
    if l['id'].endswith('z6e4'): l['arrow'].update(gap=44); l['label'].update(wrap=240,offset=[1100-1152.04,698-902.48])
    if l['id'].endswith('zmr0'): l['arrow'].update(gap=20)
json.dump(dict(units='px',labels=L),open('out/labels.json','w'),indent=1,ensure_ascii=False)
