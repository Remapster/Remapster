import json,math
d=json.load(open('scratch/labels.base.json'));L={l['id'].split(':')[1]:l for l in d['labels']}
def ex(k,a,b,off,align,wrap=None,why=''):
    l=L[k];l['anchor']={'map':list(a)}
    l['arrow']={'angle':round(math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])),1),'gap':4,'length':round(math.hypot(b[0]-a[0],b[1]-a[1])-4)}
    l['label'].update(offset=[off[0]-a[0],off[1]-a[1]],align=align,valign='middle')
    if wrap:l['label']['wrap']=wrap
    l['note']+='; '+why
ex('z3f4',(1224,1009),(1282,1042),(1292,1050),'left',320,'gamemap: printed at (1404, 1220); one name for the exits at y 1008 and 1072, moved up beside their arrows')
ex('z3f8',(1240,1320),(1294,1372),(1304,1390),'left',320,'gamemap: printed at (1404, 1220) for all four exits; this one is for y 1328 and 1454')
ex('z3f2',(521,1431),(440,1431),(428,1408),'right',320,'not on the game map')
ex('z3fc',(1462,668),(1530,660),(1542,654),'left',340,'not on the game map; turned east, clear of Mount Yuhtunga')
ex('z3f0',(896,604),(896,558),(917,527),'center',320,'gamemap: printed at (917, 533)')
d['labels']+=[
 {"id":"mount-yuhtunga","type":"relief_name","anchor":{"map":[1471,416]},"label":{"text":"Mount Yuhtunga","offset":[0,0],"align":"center","valign":"middle"},"note":"gamemap: printed at (1471, 451), on a grid line; moved up between the lines"},
 {"id":"gemini-falls","type":"water_name","anchor":{"map":[1458,862]},"label":{"text":"Gemini Falls","offset":[168,-126],"align":"left","valign":"middle"},"leader":{"points":[[47,-12],[132,-126]],"shape":"straight","start":"none"},"note":"gamemap: printed at (1751, 735)"},
 {"id":"hidden-valley","type":"region","anchor":{"map":[744,1424]},"label":{"text":"Hidden Valley","offset":[-212,144],"align":"right","valign":"middle"},"leader":{"points":[[0,144]],"shape":"elbow","start":"none"},"note":"gamemap: printed at (391, 1580)"},
 {"id":"outpost","type":"building","anchor":{"map":[897,1460]},"label":{"text":"Outpost","offset":[46,176],"align":"left","valign":"middle"},"leader":{"points":[[0,176]],"shape":"elbow","start":"none"},"note":"gamemap: printed at (1018, 1640)"}]
json.dump(d,open('out/labels.json','w'),indent=1)
