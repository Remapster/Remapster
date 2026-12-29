import json
p='out/labels.json';d=json.load(open(p));L={l['id']:l for l in d['labels']}
l=L['exit.zone_line:z2ck'];l.pop('arrow',None)
l['anchor']={'map':[559,847]};l['label'].update(offset=[-99,37],align='right',valign='middle')
l['leader']={'points':[[-8,-8],[-72,-8]],'shape':'straight'}
l['note']=l['note'].replace('West of the mound, clear of Aged Arbor','West of the mound, clear of Aged Arbor, with a leader into the covered way (F001)')
l=L['exit.zone_line:z2c0'];l['arrow']['gap']=48;l['label']['offset']=[-148,0];l['note']+='. Arrow from the end of the drawn road (F002)'
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
