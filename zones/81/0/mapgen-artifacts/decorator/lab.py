import json,subprocess
L=json.load(open('exits.json'))
G=json.loads(subprocess.check_output(['git','show','HEAD:./out/labels.json']) or b'{}')
G=G if G.get('labels') else json.load(open('out/labels.json'))
a,b=[l for l in G['labels'] if l['type']=='exit']
a['anchor']['map']=[858,742];a['arrow'].update(angle=270.0,gap=14,length=100)
a['label'].update(align='center',offset=[-69,-230],valign='middle',wrap=400,text="Southern\nSan d'Oria [S]")
a['note']='exits: zone name; moved above the city, clear of its walls; the arrow starts where the drawn way ends'
b['anchor']['map']=[1408,1498];b['arrow'].update(gap=10,length=84)
b['label'].update(offset=[114,4],wrap=400)
b['note']='exits: zone name; anchor moved to the end of the drawn way'
c={"id":"water.cheval-river","type":"water_name","anchor":{"map":[1169,1262]},"label":{"text":"Cheval River","offset":[333,-94],"align":"center","valign":"middle"},"leader":{"points":[],"shape":"straight","start":"dot"},"note":"gamemap: printed at (1420, 1535), with a leader to the river; the name's position is the one water-names.json gives, (1502, 1168)"}
json.dump({"units":"px","labels":[a,b,c]},open('out/labels.json','w'),indent=1,ensure_ascii=False)
