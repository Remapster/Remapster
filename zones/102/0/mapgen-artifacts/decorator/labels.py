import json
p='out/labels.json'; L=json.load(open(p))
b={l['id']:l for l in L['labels']}
def ex(id,anchor=None,arrow=None,offset=None,align=None,valign=None,wrap=None,text=None,leader=None,note=''):
    l=b['exit.zone_line:'+id]
    if anchor: l['anchor']['map']=anchor
    if arrow: l['arrow'].update(arrow)
    t=l['label']
    for k,v in dict(offset=offset,align=align,valign=valign,wrap=wrap,text=text).items():
        if v is not None: t[k]=v
    if leader: l['leader']=leader
    if note: l['note']=l['note'].split('; ')[0]+'; '+note
ex('z2u8',anchor=[976,866],offset=[-6,-166],align='center',valign='middle',wrap=180,leader=dict(points=[[-20,-112]],shape='straight',start='dot'),note='moved out north of the land with a leader: the pond, the lake and two rocks leave no room beside the exit; no arrow, as the way on runs under the pond')
b['exit.zone_line:z2u8'].pop('arrow',None)
ex('z2u2',anchor=[1701,1022],arrow=dict(gap=4,length=84),offset=[141,-66],align='center',valign='middle',wrap=180,note='wrapped and placed as the game map prints it, at (1842, 930)')
ex('z2u0',arrow=dict(gap=36),offset=[0,-136],note='the arrow starts at the end of the drawn road')
ex('z2u4',arrow=dict(gap=46),offset=[0,146],note='the arrow starts at the end of the drawn road')
new=[{"id":"water.the-ephemere","type":"water_name","anchor":{"map":[1056,896]},"label":{"text":"The Ephemere","offset":[60,-337],"align":"center","valign":"middle"},"leader":{"points":[[0,-317]],"shape":"straight","start":"dot"},"note":"gamemap: printed at (1117, 555); position from water-names.json; with the leader the game map draws, as the name stands far from its lake"},
{"id":"place.crag-of-holla","type":"place","anchor":{"map":[1360,1048]},"label":{"text":"Crag of Holla","offset":[236,142],"align":"left","valign":"middle"},"leader":{"points":[[142,142]],"shape":"elbow","start":"dot"},"note":"gamemap: printed at (1735, 1195)"}]
L['labels']=[l for l in L['labels'] if l['id'] not in {n['id'] for n in new}]+new
json.dump(L,open(p,'w'),indent=2,ensure_ascii=False)
u=b['exit.zone_line:z2u6']; u.pop('style',None); u.pop('arrow',None)
u.update(anchor={'map':[772,921]},type='door',leader={'points':[[23,89]],'shape':'straight','start':'dot'})
u['label'].update(offset=[45,121],align='center',valign='middle',wrap=130)
u['note']=u['note'].split('; ')[0]+'; two types smaller, wrapped and moved off the road with a leader (F002): the only clear floor near the exit'
u=b['exit.zone_line:z2ua']; u.pop('style',None); u.pop('leader',None)
u.update(anchor={'map':[1039,1210]},type='building',arrow={'angle':270.0,'gap':2,'length':18})
u['label'].update(offset=[-43,-45],align='center',valign='middle',wrap=320)
u['note']=u['note'].split('; ')[0]+'; next smaller type, on one line below the road (F003)'
json.dump(L,open(p,'w'),indent=2,ensure_ascii=False)
