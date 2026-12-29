import json
p='out/labels.json'; d=json.load(open(p))
e=next(l for l in d['labels'] if l['id'].startswith('exit.'))
e['label'].update(text="Northern\nSan d'Oria", offset=[0,-208])
e['arrow'].update(gap=60,length=100)
e['note']="gamemap: printed at (889, 643), on two lines with this break; centred over the arrow. The arrow starts where the drawn road ends (E-05)"
d['labels']=[l for l in d['labels'] if l['id']!='north-landing']+[{
 "id":"north-landing","type":"place","anchor":{"map":[986,1042]},
 "label":{"text":"North\nLanding","offset":[-258,126],"align":"center"},
 "leader":{"points":[[-148,148]],"shape":"elbow","start":"dot"},
 "note":"gamemap: printed at (728, 1168), on two lines, with a leader to the landing"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
