import json
d=json.load(open('out/labels.json')); L={l['id'].split(':')[-1]:l for l in d['labels'] if l['type']=='exit'}
def ex(k,start,ang,gap,ln,c,al,wrap,va='middle'):
    l=L[k];l['anchor']['map']=list(start);l['arrow']=dict(angle=ang,gap=gap,length=ln)
    l['label'].update(offset=[c[0]-start[0],c[1]-start[1]],align=al,valign=va,wrap=wrap)
ex('z2j2',(1087,320),270,10,84,(1087,150),'center',460)
ex('z2j4',(1692,545),336,12,84,(1822,384),'center',300)
ex('z2ja',(780,757),255,10,84,(728,656),'right',460)
ex('z2j8',(462,1457),180,8,60,(382,1444),'right',460)
ex('z2j6',(814,1708),92,8,60,(792,1702),'right',460)
ex('z2j0',(960,1797),180,8,60,(968,1912),'center',300)
out=[l for l in d['labels'] if l['type']=='exit']
def lab(i,t,text,a,c,note,al='center',lead=None,wrap=None):
    e=dict(id=i,type=t,anchor={'map':list(a)},label=dict(text=text,offset=[c[0]-a[0],c[1]-a[1]],align=al,valign='middle'),note=note)
    if lead:e['leader']=lead
    if wrap:e['label']['wrap']=wrap
    out.append(e)
lab('bridge.bolicevre','place','Lord Bolicevre Bridge',(1087,393),(1072,393),'gamemap: printed at (1080, 393); moved left so that the bridge does not run through it','right')
lab('bridge.market','place','Market Bridge',(1490,396),(1468,396),'gamemap: printed at (1513, 396); moved left so that the bridge does not run through it','right')
lab('bridge.jeuno','place','Great Jeuno Bridge',(1640,565),(1790,636),'gamemap: printed at (1787, 588), on two lines there too; moved down off the grid line',wrap=240)
lab('water.promises','water_name','Fountain of Promises',(585,1190),(436,1042),'gamemap: printed at (320, 1040), on two lines and with a leader there too','right',dict(points=[[-105,-148]],shape='elbow',start='dot'),170)
lab('water.partings','water_name','Fountain of Partings',(543,1385),(408,1264),'gamemap: printed at (286, 1236), on two lines and with a leader there too','right',dict(points=[[-97,-121]],shape='elbow',start='dot'),170)
lab('field.brutus','region',"Brutus's Field",(1290,1300),(1290,1418),'gamemap: printed at (1190, 1201); six ledges and a pond leave no clear spot there in any size, so it stands south of the field with a leader',lead=dict(points=[],shape='straight',start='dot'))
lab('field.dietmund','region',"Dietmund's Field",(778,1502),(656,1534),'gamemap: printed at (778, 1502); moved left, beside the field, clear of its cliff and ledges')
lab('water.bastore','water_name','Bastore Sea',(1687,1536),(1687,1536),'gamemap: printed at (1687, 1560), on two lines there too',wrap=110)
d['labels']=out;json.dump(d,open('out/labels.json','w'),indent=1)
