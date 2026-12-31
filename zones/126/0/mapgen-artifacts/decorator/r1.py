import json
p='out/decor.svg'; s=open(p).read()
assert '1224,1028 1238,1056' in s
open(p,'w').write(s.replace('1224,1028 1238,1056','1226,1026 1244,1052'))
p='out/labels.json'; j=json.load(open(p))
n={l['id']:l for l in json.load(open('exits.json'))['names']}
a=n['teleport.swirling_vortex:25']; a['anchor']['map']=[684,753]; a['label']['offset']=[-82,-123]; a['leader']['points']=[[-23,-103]]
a['note']+='; dot in the middle of the arm, slanted leader (F011)'
b=n['teleport.undulating_confluence:288']; b['anchor']['map']=[866,968]
b['label'].update(text="Escha -\nZi'Tah",align='center',offset=[52,82])
b['note']+='; dot on the walked floor, name in two lines on the plateau (F010)'
j['labels']+=[a,b]
json.dump(j,open(p,'w'),indent=2,ensure_ascii=False)
