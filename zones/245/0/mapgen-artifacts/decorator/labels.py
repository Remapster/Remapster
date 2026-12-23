import json,subprocess
L=json.loads(subprocess.run(['git','show','1f7de76:./out/labels.json'],capture_output=True,text=True).stdout)['labels']
ex={l['id'].split(':')[1]:l for l in L}
def e(k,anc,ang,gap,ln,off,al,va,n):
    l=ex[k];l['anchor']={'map':anc};l['arrow']={'angle':ang,'gap':gap,'length':ln}
    l['label'].update(offset=[off[0]-anc[0],off[1]-anc[1]],align=al,valign=va)
    l['note']='exits: the zone line. '+n
e('z6t0',[765,1481],120,88,84,[455,1606],'left','top','gamemap: printed at (579, 1610); feedback: rolanberry-label, clear of the road, the arrow leads on from its end')
e('z6t2',[1153,641],228,160,70,[926,524],'right','bottom','gamemap: printed at (757, 498); the arrow starts outside both rings of the tower')
e('z6t4',[1247,699],20,150,84,[1530,778],'left','top','gamemap: printed at (1675, 806); the arrow starts outside both rings of the tower')
e('zmru',[1293,549],300,12,84,[1348,414],'left','bottom','gamemap: printed at (1471, 319); moved down off the grid line')
def l(id,t,text,anc,at,al,bend=None,room=None,note='',**k):
    d={'id':id,'type':t,'anchor':{'map':anc},'label':{'text':text,'offset':[at[0]-anc[0],at[1]-anc[1]],'align':al,'valign':'middle'},'note':note}
    if room:d['room']=room
    if bend is not None:d['leader']={'points':[[b[0]-anc[0],b[1]-anc[1]] for b in bend],'shape':'straight','start':'dot'}
    for a,b in k.items():
        (d['leader'] if a=='attach' else d['label'])[a]=b
    L.append(d)
G='gamemap: printed at '
l('place.holy-owens-square','place',"Holy Owen's Square",[1085,800],[926,662],'right',[[947,662]],note=G+'(720, 662)',attach='right')
l('building.chamber','building',"Chamber of\nCommerce and Industry",[1030,888],[856,780],'right',[[922,780]],464,G+'(600, 780)',attach='right')
l('building.lower-auction-house','building',"Lower Auction House",[1100,924],[853,924],'right',[],note=G+'(619, 922); feedback: lower-auction-house',attach='right')
l('place.market-bridge','place',"Market Bridge",[950,1142],[888,1142],'right',note=G+'(792, 1142); moved left off the street\'s wall')
l('shop.neptunes-spire','building',"Neptune's\nSpire Inn",[1258,838],[1417,904],'left',[[1324,904]],455,G+'(1524, 947); moved up off the grid line',attach='left')
l('place.tenshodo-hq','building',"Tenshodo HQ",[1276,976],[1314,1000],'left',room=456,note='feedback: tenshodo-hall; not on the game map')
l('place.aldos-room','building',"Aldo's Room",[1221,1017],[1264,1063],'center',[],457,"feedback: aldos-room; not on the game map",attach='top')
l('shop.merry-minstrel','building',"Merry Minstrel\nMeadhouse",[1106,1034],[1290,1134],'left',[[1206,1134]],462,G+'(1448, 1112); moved down off the grid line',attach='left')
l('shop.othons','building',"Othon's Garments",[1089,1132],[1290,1240],'left',[[1197,1240]],458,G+'(1487, 1240)',attach='left')
l('shop.waag-deegs','building',"Waag-Deeg's Magic Shop",[1064,1128],[1290,1314],'left',[[1250,1314]],461,G+'(1554, 1314)',attach='left')
l('shop.gems','building',"Gems by Kshama",[1047,1218],[1290,1430],'left',[[1259,1430]],459,G+'(1473, 1430)',attach='left')
l('shop.chocobo-stables','building',"Chocobo Stables",[861,1487],[1049,1630],'left',[[1004,1630]],454,G+'(1229, 1614); moved down off the grid line',attach='left')
json.dump({'units':'px','labels':L},open('out/labels.json','w'),indent=1,ensure_ascii=False)
