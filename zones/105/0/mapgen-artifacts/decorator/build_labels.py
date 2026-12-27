import json
f='out/labels.json'; d=json.load(open(f)); L={l['id']:l for l in d['labels'] if l['type'] in('exit','sea')}
def ex(k,cx,cy,align,arrow,lead=None,anchor=None,why='',text_w=222):
    l=L['exit.zone_line:'+k]
    if anchor: l['anchor']['map']=list(anchor)
    ax,ay=l['anchor']['map']
    x={'left':cx-text_w/2,'right':cx+text_w/2,'center':cx}[align]
    l['label'].update(align=align,valign='middle',offset=[round(x-ax,1),round(cy-ay,1)])
    l['arrow'].update(arrow)
    l.pop('leader',None)
    if lead is not None: l['leader']=lead
    l['note']=l['note'].split(' | ')[0]+(' | '+why if why else '')
sl=lambda *p:{'points':[list(q) for q in p],'shape':'straight','start':'none'}
ex('z2x0',468,1152,'right',dict(gap=48,length=84))
ex('z2x6',687,396,'center',dict(gap=44,length=48),why='two lines fit between grid lines')
ex('z2x4',1842,1312,'left',dict(angle=45,gap=16,length=84),anchor=(1648,1206),why='anchor and arrow at the far end of the Artisan Bridge, as on the game map')
ex('z2x2',1450,1660,'center',dict(angle=94,gap=14,length=48),anchor=(1453,1542),why='anchor and arrow at the far end of the bridge, as on the game map')
o='no room on the downs: name outside, with a leader'
ex('z2xm',368,768,'right',dict(gap=8,length=48),why='outside the wall, beside its arrow')
ex('z2x8',830,497,'center',dict(gap=28,length=28),anchor=(722,684),lead=dict(sl((36,0),(36,-84)),attach='bottom'),why=o)
ex('z2xa',908,1166,'center',dict(angle=315,gap=20,length=28),anchor=(905,1018),lead=sl(),why=o+'; one name for the three exits z2xa, z2xe and z2xg, with anchor and leader at z2xg, the nearest to the name; the arrows of the other two are in decor.svg')
ex('z2xc',1440,752,'left',dict(gap=26,length=28),anchor=(1138,845),lead=sl((97,-5)),why=o+', on open water as the land is full')
ex('z2xi',1016,1394,'right',dict(gap=28,length=24),anchor=(1205,1268),lead=sl(),why=o+', on open water')
ex('z2xk',1101,1534,'right',dict(gap=20,length=40),why='on the water beside the island')
def nm(i,t,x,y,note,ty='region',**k):
    L[i]={'id':i,'type':ty,'anchor':{'map':[x,y]},'label':dict(text=t,offset=[0,0],align='center',valign='middle',**k),'note':note}
nm('place.aged-arbor','Aged Arbor',470,608,'gamemap: printed at (430, 608)')
nm('place.coveffe-barrows','Coveffe\nBarrows',811,994,'gamemap: printed at (1020, 992), spread across the downs. Wrapped and moved west to clear the barrows, walls and mountains')
nm('place.artisan-bridge','Artisan Bridge',1742,1172,'gamemap: printed at (1715, 1172). Moved east to clear the bridge')
nm('place.lord-bolieevre-bridge','Lord Bolieevre Bridge',1610,1408,'gamemap: printed at (1588, 1408). Moved east to clear the bridge')
d['labels']=list(L.values()); json.dump(d,open(f,'w'),indent=1,ensure_ascii=False)
