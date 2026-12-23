import json
j=json.load(open('scratch/exits0.json')); L=j['labels']
ex={l['id'].split(':')[1]:l for l in L}
e=ex['z6n6']; e['label'].update(offset=[545,-82],align='left',valign='middle',wrap=440); e['arrow'].update(gap=8,length=24)
e['leader']={'points':[[82,-82]],'shape':'straight'}
e['note']+='; not printed on the gamemap. Moved out to the paper with a leader: the exit lies under the middle of the hero isle'
def mv(i,x,y,al,n,**k):
    e=ex[i]; a=e['anchor']['map']; e['label'].update(offset=[round(x-a[0],1),round(y-a[1],1)],align=al,valign='middle',**k); e['note']+='; gamemap: printed at (%d, %d)'%n
ex['z6n0']['anchor']['map'][1]=822; ex['z6n0']['arrow']['gap']=20
mv('z6n0',120,922,'left',(292,945)); mv('z6n2',1015,1792,'left',(1138,1866)); mv('zmr8',135,1408,'left',(262,1450)); ex['zmr8']['arrow']['gap']=20; ex['z6n2']['arrow']['gap']=40
def b(i,room,a,text,x,y,pts,al,n,**k):
    d={'id':i,'type':'building','anchor':{'map':a},'label':{'text':text,'offset':[x-a[0],y-a[1]],'align':al,'valign':'middle',**k},'note':'gamemap: printed at (%d, %d)'%n}
    if room: d['room']=room
    if pts: d['leader']={'points':[[p-a[0],q-a[1]] for p,q in pts],'shape':'straight','start':'dot'}
    L.append(d)
b('manor.hero',403,[915,386],'House of the Hero',645,352,[(878,348.6)],'right',(458,352))
b('manor.yoran-oran',402,[658,620],"Yoran-Oran's Manor",490,512,[(556,500)],'right',(350,519),wrap=280)
b('manor.zonpa-zippa',404,[1394,642],"Zonpa-Zippa's Manor",1569,512,[(1520,496.7)],'left',(1718,498),wrap=300)
b('consulate',406,[1445,785],'Consulate\nof Jeuno',1648,655,[(1535,674)],'left',(1750,695),wrap=230)
b('manor.shantotto',405,[1443,930],"Shantotto's Manor",1652,1030,[(1590,1050)],'left',(1765,1041),wrap=240)
b('manor.koru-moru',401,[645,912],"Koru-Moru's Manor",530,1152,[(645,1146)],'right',(400,1161),wrap=280)
b('auction-house',None,[1215,1442],'North\nAuction House',1455,1408,[(1268,1392.7)],'left',(1615,1408),wrap=330)
b('heavens-tower',None,[1024,757],'Heavens Tower',1024,757,None,'center',(1028,762),wrap=170)
json.dump(j,open('out/labels.json','w'),indent=1)
