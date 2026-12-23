import json
d=json.load(open('out/labels.json'));ex={l['id']:l for l in d['labels'] if l['type']=='exit'}
def E(i,a,ar,off,al,text=None,va='middle',note=''):
    l=ex[i];l['anchor']={'map':a};l['arrow']=ar;l['label'].update(offset=off,align=al,valign=va)
    if text:l['label']['text']=text
    l['note']=note
E('exit.zone_line:z6e2',[664,1246],{'angle':135.0,'gap':6,'length':70},[-81,164],'left','West\nRonfaure',note='exits: West Ronfaure (100); gamemap: printed at (691, 1412); the anchor and arrow start at the end of the drawn road')
E('exit.zone_line:z6e0',[1640,1246],{'angle':45.0,'gap':6,'length':70},[-25,164],'left','East\nRonfaure',note='exits: East Ronfaure (101); gamemap: printed at (1723, 1412); the anchor and arrow start at the end of the drawn road')
E('exit.zone_line:z6e4',[1152,902.5],{'angle':270.0,'gap':132,'length':62},[-42,-260],'center',"Northern\nSan d'Oria",note="exits: Northern San d'Oria (231); gamemap: printed at (1089, 735); moved up, as the drawn road runs through that place")
r=ex['exit.residential:zmr0'];r['arrow'].update(gap=14,length=84);r['label'].update(offset=[-14,-177],valign='middle');r['note']='exits: Residential Area; gamemap: printed at (1794, 386)'
L=list(ex.values())
def P(i,t,a,off,typ='place',al='center',note='',**k):
    l=dict(id=i,type=typ,anchor={'map':a},label=dict(text=t,offset=[off[0]-a[0],off[1]-a[1]],align=al,valign='middle',**k),note=note);L.append(l);return l
def S(i,t,room,a,at,al,bends,note):
    l=P(i,t,a,at,'building',al,note);
    if room:l['room']=room
    l['leader']=dict(points=[[x-a[0],y-a[1]] for x,y in bends],shape='elbow',start='dot')
g=lambda x,y,m='':f'gamemap: printed at ({x}, {y})'+('; '+m if m else '')
P('place.manor',"Count Caffaule's\nManor",[301,730],[109,646],'region','left',g(258,684,'moved up off the grid line at y 704 and the manor wall'))
P('place.pikemans',"Pikeman's Way",[530,920],[334,930],note=g(334,931))
P('place.watchdog',"Watchdog\nAlley",[858,920],[956,896],al='left',note=g(994,905,"moved right, clear of the outline of house 343"))
P('place.victory',"Victory Square",[1152,1016],[1152,1016],'region',note=g(1147,1015,'one size smaller, to pass between the wall ends'))
P('place.westgate',"Westgate",[836,1225],[836,1225],rotate=45,note=g(746,1207,'turned along the slanted square, as the level text crossed its wall'))
P('place.eastgate',"Eastgate",[1468,1225],[1468,1225],rotate=-45,note=g(1555,1203,'turned along the slanted square, as the level text crossed its wall'))
P('place.lion',"Lion Square",[1575,806],[1624,806],al='left',note=g(1676,806,'moved right, off the wall of the square'))
P('place.squire',"Squire Alley",[1650,930],[1734,932],al='left',note=g(1808,943,'moved right, off the outline of house 339'))
P('place.cavalry',"Cavalry Way",[1540,1040],[1659,1115],note=g(1659,1115))
S('shop.raimbroy',"Raimbroy's Grocery",333,[704,970],[472,553],'right',[(530,553)],g(287,553,'notes: raimbroy-on-room-333'))
S('shop.tanners',"Tanners' Guild",326,[562,1052],[366,1152],'right',[(462,1152)],g(229,1152))
S('shop.taumila',"Taumila's Sundries",330,[690,1118],[518,1240],'right',[(568,1240)],g(348,1232,'8 px down, off the grid line at y 1216'))
S('shop.helbort',"Helbort's Blades",331,[1386,882],[1211,492],'right',[(1306,492)],g(1059,492))
S('shop.rosel',"Rosel's Armour Shop",332,[1374,968],[1100,552],'right',[(1246,552)],g(900,552))
S('shop.lion',"Lion Springs Tavern",329,[1432,713],[1321,392],'right',[(1410,392)],g(1131,392))
S('shop.stables',"Chocobo Stables",328,[1129,1400],[1192,1535],'left',[(1129,1535)],g(1374,1535))
S('shop.auction',"South\nAuction House",None,[1058,1278],[892,1680],'right',[(912,1424),(912,1680)],'gamemap: printed at (1144, 1667); notes: auction-label-side puts the text left of the bend')
json.dump({'units':'px','labels':L},open('out/labels.json','w'),indent=1,ensure_ascii=False)
