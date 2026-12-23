import json
L=json.load(open('out/labels.json'));keep=[l for l in L['labels'] if l['id'] in('exit.zone_line:z1e0','exit.residential:zmry')]
def l(id,type,text,anchor,at,align,note,leader=None,**k):
    o={'id':id,'type':type,'anchor':{'map':list(anchor)},'label':{'text':text,'offset':[at[0]-anchor[0],at[1]-anchor[1]],'align':align,'valign':'middle',**k.pop('lab',{})}}
    if leader:o['leader']=leader
    o.update(k);o['note']=note;keep.append(o)
def lead(anchor,*pts): return {'points':[[x-anchor[0],y-anchor[1]] for x,y in pts],'shape':'straight','start':'dot'}
l('guild.alchemists','building',"Alchemists' Guild",(832,672),(680,536),'center','gamemap: printed at (680, 538)',room=567)
l('hall.auction','building','Auction\nHouse',(664,832),(440,789),'left','gamemap: printed at (462, 830); moved up so that the grid line at y 832 does not run between its lines',room=568)
l('port.ephramad','place','Port Ephramad',(1108,508),(1108,506),'center','gamemap: printed at (1108, 508)')
l('port.al-zahbi','place','Port Al Zahbi',(1085,1660),(1085,1662),'center','gamemap: printed at (1085, 1660)')
l('street.philosophers','place',"Philosopher's\nAlley",(736,760),(722,650),'right','gamemap: printed at (588, 705); moved up between two grid lines')
l('square.stoneserpent','place','Stoneserpent\nSquare',(760,1420),(722,1428),'right','gamemap: printed at (620, 1470); moved up between two grid lines')
l('gate.victory','place','Victory Gate',(525,1090),(525,1090),'center','gamemap: printed at (525, 1090), turned',lab={'rotate':-90})
l('gate.imperial','place','Imperial Whitegate',(1628,1088),(1628,1088),'center','gamemap: printed at (1628, 1088), turned',lab={'rotate':90})
l('street.balrahn','place','Balrahn Way',(760,1088),(790,1066),'center','gamemap: printed at (760, 1090); moved up off the grid line at y 1088')
a=(1148,1052)
l('square.serpentking','place','Serpentking\nSquare',a,(1275,780),'center','gamemap: printed at (1084, 1084), across the square\'s walls and the fountain; too wide for the square, so moved out with a leader',{**lead(a,(1232,1010)),'attach':'bottom'})
l('street.devout','region','Way of the Devout',(1390,1088),(1379,1108),'center','gamemap: printed at (1390, 1088); on one line below the grid line, a size smaller to fit')
a=(1346,920)
l('temple.walahra','building','Walahra\nTemple',a,(1403,764),'left','gamemap: printed at (1484, 703); moved down between two grid lines',lead(a,(1380,782)),room=562)
a=(1490,925)
l('chamber.passage','building','Chamber of\nPassage',a,(1655,766),'left','gamemap: printed at (1775, 760)',lead(a,(1615,788)),room=560)
a=(1518,1206)
l('agency.commissions','building','Commissions\nAgency',a,(1680,1276),'left','gamemap: printed at (1810, 1275)',lead(a,(1640,1298)),room=561)
a=(1430,1343)
l('way.colosseum','building','The Colosseum',a,(1680,1402),'left','gamemap: printed at (1820, 1403); names the way there, the place itself is not on this map (note colosseum-own-map)',lead(a,(1562,1398.6)))
l('street.gladiators','place',"Gladiator's Alley",(1420,1420),(1640,1448),'center','gamemap: printed at (1590, 1472); on one line between two grid lines, clear of the Colosseum icon')
a=(1350,1424)
l('way.pit','building','The Pit',a,(1612,1568),'left','gamemap: printed at (1670, 1570)',lead(a,(1530,1564.6)))
l('teahouse.shararat','building','Shararat\nTeahouse',(1344,1505),(1322,1664),'left','gamemap: printed at (1408, 1666)',room=565)
E='notes: ferry-labels; features.geojson marker '
l('exit.ferry:nashmau','exit','Nashmau',(1193,606),(1350,606),'left',E+'marker.hand.ferry.0 leads to zone 53',link={'zone':53},style='label.exit.city',arrow={'angle':0,'gap':16,'length':122})
l('exit.ferry:mhaura','exit','Mhaura',(983,1570),(826,1570),'right',E+'marker.hand.ferry.1 leads to zone 249',link={'zone':249},style='label.exit.city',arrow={'angle':180,'gap':16,'length':122})
for id,z,a,pts,at,m in [('north',52,(949,908),[(941,944),(745,944)],(700,934),'marker.hand.zone.18'),('south',51,(949,1268),[(941,1235),(745,1235)],(700,1240),'marker.hand.zone.19')]:
    l('exit.low-gate:'+id,'exit',{'key':'zone.name','args':{'zone':z}},a,at,'right',f'zone: the name of zone {z}, filled in by compose; features.geojson {m} at the gate (F002)',{**lead(a,*pts),'start':'none'},link={'zone':z},style='label.exit.field',arrow={'angle':180,'gap':2,'length':13})
for q in keep:
    if q['id']=='exit.residential:zmry': q['arrow'].update(gap=12,length=164)
    if q['id']=='exit.residential:zmry': q['label']['offset']=[-192,51]
    if q['id']=='exit.zone_line:z1e0': q['label']['offset']=[-192,30]
json.dump({'units':'px','labels':keep},open('out/labels.json','w'),indent=1,ensure_ascii=False)
