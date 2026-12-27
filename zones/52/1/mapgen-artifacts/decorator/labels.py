import json,re
o=json.load(open('labels.json')) if len(json.load(open('labels.json')).get('labels',[])) else json.loads(open('out/labels.json').read())
L={l['id'].split(':')[-1]:l for l in o['labels'] if l['type']=='exit'}
def ex(k,anchor=None,arrow=None,leader=None,why='',**lab):
    l=L[k]
    if anchor: l['anchor']={'map':anchor}
    if arrow: l['arrow']=arrow
    else: l.pop('arrow',None)
    if leader: l['leader']=leader
    l['label'].update(lab); l['note']=l['note'].split('; ')[0]+'; '+why
ex('z1g6',arrow=dict(angle=0,gap=46,length=84),offset=[148,0],why='gamemap: printed at (1420, 1283)')
ex('z1g0',arrow=dict(angle=90,gap=60,length=110),offset=[0,206],why='gamemap: printed at (1120, 1482), moved below the grid line at 1472')
ex('z1gc',arrow=dict(angle=180,gap=25,length=100),offset=[-142,0],why='not on the game map; on the sea, no room on the land')
ex('z1gg',arrow=dict(angle=-30,gap=37,length=100),offset=[136,-99],why='not on the game map; on the sea, no room on the land')
ex('z1g2',anchor=[1168,924],leader=dict(points=[],shape='straight',start='dot'),offset=[126,-26],align='left',why='not on the game map; leader in place of an arrow, no room for the name between the ways')
ex('z1g4',anchor=[880,929],leader=dict(points=[[-29,-29]],shape='elbow',start='dot'),offset=[-202,-31],align='right',why='not on the game map; leader in place of an arrow, no room for the name between the ways')
n=json.load(open('water-names.json'))['labels']
for l in n: l['note']='gamemap: position and line breaks from water-names.json'
new=[
 dict(id='landmark.ahmibi-watchtower',type='building',anchor={'map':[782,1145]},label=dict(text='Ahmibi\nWatchtower',offset=[-170,0],align='right',valign='middle'),leader=dict(points=[],shape='straight',start='dot'),note='gamemap: printed at (500, 1220), wrapped as there; moved up between two grid lines, clear of Sicklemoon Straits'),
 dict(id='landmark.ulhaba-signal-tower',type='building',anchor={'map':[1144,846]},label=dict(text='Ulhaba\nSignal Tower',offset=[168,-91],align='left',valign='middle'),leader=dict(points=[[91,-91]],shape='elbow',start='dot'),note='gamemap: printed at (1440, 655), wrapped as there; moved down to keep both lines between two grid lines'),
 dict(id='region.cape-mazklah',type='door',anchor={'map':[785,979]},label=dict(text='Cape Mazklah',offset=[-6,-1],align='center',valign='middle'),note='gamemap: printed at (680, 960); moved onto the land, as the coast is further east in the data; next smaller type, as the land is narrow there'),
]
o['labels']=[l for l in o['labels'] if l['type']=='exit']+n+new
json.dump(o,open('out/labels.json','w'),indent=2,ensure_ascii=False)
