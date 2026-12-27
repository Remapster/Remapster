import json
P='out/labels.json'
d=json.load(open(P))
L={l['id']:l for l in d['labels']}
S="feedback: labels-as-before, position by the editor"
def put(i,typ,a,o,al,wrap=None,rot=None,lead=None,arrow=None,gm=None):
    l=L[i]; l['type']=typ; l['anchor']={'map':a}
    b={'text':l['label']['text'],'offset':o,'align':al,'valign':'middle'}
    if wrap: b['wrap']=wrap
    if rot is not None: b['rotate']=rot
    l['label']=b
    l.pop('leader',None)
    if lead is not None: l['leader']={'points':lead,'shape':'straight','start':'dot'}
    if arrow: l['arrow']=dict(zip(('angle','gap','length'),arrow))
    l['note']=(l['note'] if typ=='exit' else 'gamemap: printed at '+gm)+'; '+S
put('exit.zone_line:z6m0','exit',[831.4,515.8],[60,-132],'left',320,arrow=(270,128,66))
put('exit.zone_line:z6m4','exit',[1472.4,1118.8],[192,33],'left',320,arrow=(0,92,84))
put('exit.residential:zmr6','exit',[1471.8,1517.1],[68,147],'left',320,arrow=(90,92,84))
put('place.odins-gate','place',[830,565],[-116,43.6],'center',120,gm='(676, 578)')
put('shop.ensasa','building',[1010,1094],[12,-472.4],'center',240,lead=[[50,-59],[50,-432]],gm='(1010, 682)')
put('building.optistery','building',[784,960],[-264,-152],'center',lead=[[0,-152]],gm='(520, 822)')
put('shop.culinarians','building',[567,1104],[-303,-102],'center',lead=[[0,-102]],gm='(275, 1004)')
put('shop.tavern','building',[738,1217],[-478,-43],'center',260,lead=[[-93,-40]],gm='(250, 1182)')
put('shop.hostelry','building',[697,1312],[-497,74],'center',240,lead=[[-44,74]],gm='(220, 1368)')
put('building.aurastery','building',[1489,782],[317,-132],'center',lead=[[111,0],[111,-132]],gm='(1790, 683)')
put('place.court','region',[840,1075],[-8,-31],'center',200,gm='(838, 1075)')
put('building.hostel','building',[1485,535],[165,0],'left',lead=[],gm='(1545, 568)')
put('water.blacktea','water_name',[1312,1528],[0,0],'center',rot=67,gm='(1400, 1765)')
json.dump(d,open(P,'w'),indent=2,ensure_ascii=False)
