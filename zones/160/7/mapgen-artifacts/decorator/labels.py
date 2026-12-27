import json
L=json.load(open('out/labels.json'))
for l in L['labels']:
    if l['id'].endswith('z4ga'):
        l['anchor']['map']=[672,844]
        l['arrow']={'angle':270.0,'gap':10,'length':56}
        l['label'].update(offset=[24,-140],valign='middle',align='center',wrap=200)
        l['note']="gamemap: printed at (696, 704), on two lines; brief: exit z4ga. The anchor is the middle of the drawn road's end, so that the arrow starts there"
    else:
        l['anchor']['map']=[1342,1112]
        l['arrow']={'angle':12.0,'gap':12,'length':56}
        l['label'].update(offset=[104,40],valign='middle',align='left',wrap=240)
        l['note']="exits: exit z4g0 (rid:z4g0>z4fb); the game map does not print it. It stands east of the exit: above it lie the passage to 160/8 and the east cave. The anchor is the end of the drawn road, so that the arrow starts there"
json.dump(L,open('out/labels.json','w'),indent=2)
