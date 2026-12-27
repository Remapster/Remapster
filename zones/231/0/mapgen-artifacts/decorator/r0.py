import json
p='out/labels.json'; d=json.load(open(p)); L={l['id']:l for l in d['labels']}
S='straight'
def put(i,typ,anchor,off,align,text=None,wrap=None,arrow=None,rot=None,pts=None,shape=S,attach=None):
    l=L[i]; l['type']=typ; l['anchor']={'map':anchor}
    b=l['label']; b.update(offset=off,align=align,valign='middle')
    if text: b['text']=text
    b.pop('wrap',None); b.pop('rotate',None)
    if wrap: b['wrap']=wrap
    if rot: b['rotate']=rot
    l.pop('leader',None); l.pop('arrow',None)
    if arrow: l['arrow']=dict(zip(('angle','gap','length'),arrow))
    if pts is not None:
        l['leader']={'points':pts,'shape':shape,'start':'dot'}
        if attach: l['leader']['attach']=attach
    src=l['note'].split(';')[0]
    if i=='exit.zone_line:z6f8': src=l['note']
    l['note']=src+'; placed after feedback:labels-after-sketch'
put('exit.zone_line:z6fa','exit',[800,585],[184,-217],'left',"Carpenters'\nLanding",pts=[[142,-217]],shape='elbow',attach='left')
put('exit.zone_line:z6f6','exit',[820.8,350.3],[260.2,-192.3],'center',wrap=420,arrow=(315,52,84))
put('place.laborman','place',[821,746],[88,0],'left',"Laborman's\nWay",pts=[],attach='left')
put('exit.zone_line:z6f8','exit',[452.2,876.9],[-185.2,-78.9],'center',wrap=320,arrow=(180,42,84))
put('exit.zone_line:z6f2','exit',[409.1,1075.5],[-187.1,74.5],'center',wrap=320,arrow=(180,77,84))
put('shop.bastok','building',[1364,1246],[84,186],'left',"Consulate of\nBastok",pts=[[0,186]],attach='left')
put('exit.residential:zmr2','exit',[1648,1243],[99,151],'left',wrap=240,arrow=(45,28,50))
put('place.drawbridge','region',[1216,880],[0,0],'center',rot=90)
put('place.parade','place',[1216,1170],[0,0],'center')
put('shop.carpenters','building',[652,317],[-169,-103],'right',pts=[[-103,-103]])
put('shop.blacksmiths','building',[592,698],[-152,-85],'right',pts=[[-42,0],[-127,-85]])
put('shop.armoury','building',[619,551],[-172,-133],'right',pts=[[-44,0],[-154,-133]])
put('shop.furniture','building',[901,1082],[-79,240],'right',pts=[[0,240]])
put('shop.inn','building',[765,1038],[-95,204],'right',pts=[[0,204]])
put('building.cathedral','building',[1686,772],[69,-255],'center',pts=[[69,0]],attach='bottom')
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
