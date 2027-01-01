import json
p='out/labels.json'; d=json.load(open(p))
L=d['labels']
m=next(l for l in L if l['id']=='teleport.maw_abyssea_left:216')
m['anchor']['map']=[1152,1123]
m['label'].update(align='center',offset=[-16,-75],text='Abyssea -\nMisareaux')
m['leader'].update(attach='bottom',points=[])
m['note']="exits.json: the zone that the maw abyssea left here leads to; feedback ticket-2026-12-31: moved from the land in the southeast onto the sand north of Siren Sands, wrapped, so that the leader crosses no line; its dot moved 8 px off the cliff line onto the sand"
L[:]=[l for l in L if l['id']!='teleport.dynamis:39']
L.append({"id":"teleport.dynamis:39","type":"door","anchor":{"map":[937,930]},
 "label":{"align":"right","offset":[-22,-129],"text":"Dynamis -\nValkurm","valign":"middle"},
 "leader":{"attach":"bottom","points":[],"shape":"straight","start":"dot"},
 "link":{"zone":39},
 "note":"feedback: dynamis-name, the way into Dynamis at (944, 908); the dot is on the sand in front of it, clear of the cliff line"})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
