import json
p='out/labels.json';d=json.load(open(p));l=d['labels'][0]
l['anchor']={'map':[908,1640]}
l['arrow']={'angle':90.0,'gap':56,'length':52}
l['label'].update(align='center',valign='middle',offset=[0,156]);l['label']['wrap']=400
l['note']="exits.json: the exit label compose generates (rid:z068>z05b); moved from the exit line at (1058, 1464) to the open mouth of the cave, where the drawn way ends (E-05)"
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
