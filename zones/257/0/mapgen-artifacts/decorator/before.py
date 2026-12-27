import json
p='out/labels.json'; d=json.load(open(p)); L={l['id']:l for l in d['labels']}
R='feedback: labels-as-before; '
def put(i,typ,anchor,off,align,valign='middle',wrap=None,arrow=None,leader=None,why=''):
    l=L[i]; l['type']=typ; l['anchor']={'map':anchor}
    lb={'text':l['label']['text'],'offset':off,'align':align,'valign':valign}
    if wrap: lb['wrap']=wrap
    l['label']=lb
    l.pop('arrow',None); l.pop('leader',None)
    if arrow: l['arrow']=dict(zip(('angle','gap','length'),arrow))
    if leader is not None: l['leader']={'points':leader,'shape':'elbow' if leader else 'straight','start':'dot'}
    src=l['note'].split(';')[0]
    l['note']=src+'; '+R+(why or 'the place it had before 2026-12-23 evening')
put('exit.zone_line:z752','exit',[592,1052],[-392,110],'left',wrap=400,arrow=(180,272,84))
put('exit.zone_line:z754','exit',[704,898],[-170,0],'right',wrap=400,arrow=(0,8,24),leader=[])
put('exit.residential:zmsa','exit',[940.8,1436],[-16,178],'right','top',wrap=240,arrow=(90,68,64),why='label as before, arrow starts south of the gold building')
put('shop.cafe','building',[912,948],[-182,-548],'left',leader=[[-240,-548]])
put('shop.peacekeepers','building',[783,935],[-288,-293],'right',wrap=270,leader=[[-207,-293]])
put('shop.scouts','building',[775,1152],[-240,299],'right',leader=[[-190,299]])
put('shop.library','building',[778,1290],[-78,506],'left',wrap=280,leader=[[-146,506]],why='place and leader as before, in two lines, clear of the south coast')
put('shop.auction','building',[1065,1345],[20,340],'left',leader=[[-12,340]])
put('region.castle','place',[1802,1142],[0,0],'center')
put('place.coronal_esplanade','door',[1318,1182],[0,0],'center',why='place as before, in the door type, clear of the ramp wall')
put('place.big_bridge','place',[470,1040],[0,0],'center')
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
q='out/decor.svg'; s=open(q).read()
a='M947,1037 L957,1037 L965,1030 L968,1030 L977,1037 L977,1068'
assert a in s
open(q,'w').write(s.replace(a,a.replace('977','978')))
