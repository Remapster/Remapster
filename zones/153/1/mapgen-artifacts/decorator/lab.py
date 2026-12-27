import json
p='out/labels.json';d=json.load(open(p));a,b=d['labels']
a['arrow'].update(gap=44);a['label'].update(offset=[71,-130],align='center',wrap=350)
b['anchor']['map']=[1547,730];b['arrow'].update(gap=50,length=52);b['label'].update(offset=[233,38],align='center',valign='middle',wrap=350)
a['note']="exits: name from exits.json; gamemap: printed at (1780, 1028)"
b['note']="exits: name from exits.json; the game map leaves this exit out. Anchor moved 20 px east, onto the middle of the tunnel's end"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
