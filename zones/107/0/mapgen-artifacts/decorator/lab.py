import json
d=json.load(open('scratch/labels.start.json')); L=d['labels']
L+=json.load(open('water-names.json'))['labels']
L[-1]['note']='gamemap: printed at (1432, 1792); given position from water-names.json'
L+=[
 {"id":"region.fumaroles","type":"region","anchor":{"map":[640,1060]},"label":{"text":"The Fumaroles","offset":[-180,4],"align":"center","valign":"middle"},"note":"gamemap: printed at (519, 1071); moved west off the wall and the pits"},
 {"id":"region.vomp-hill","type":"door","anchor":{"map":[1200,1070]},"label":{"text":"Vomp Hill","offset":[125,-90],"align":"center","valign":"middle"},"note":"gamemap: printed at (1203, 1098); beside the hill in the smaller type, as on it every place crosses a ledge"},
 {"id":"building.morhen-lighthouse","type":"building","anchor":{"map":[1607,1275]},"label":{"text":"Morhen\nLighthouse","offset":[123,-115],"align":"center","valign":"middle"},"note":"gamemap: printed at (1730, 1160), on two lines there too"}]
E={'z2z4':(984,672,58,-164),'z2z6':(638,831,55,-161),'z2z2':(1245,880,55,-184),'z2z0':(1501,977,53,-159)}
for q in L:
    k=q['id'].split(':')[-1]
    if k in E:
        x,y,g,o=E[k]; q['anchor']['map']=[x,y]; q['arrow']['gap']=g; q['label']['offset'][1]=o
    if k=='z2z8': q['anchor']['map']=[540,1186]; q['arrow']['gap']=85; q['label']['offset'][0]=-193
    if q['type']=='exit': q['note']+='; the arrow moved to the end of the drawn way'
json.dump(d,open('out/labels.json','w'),indent=1)
