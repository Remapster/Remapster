import json
p='out/labels.json'; d=json.load(open(p))
S={'exit.zone_line:z4p0':([704,672],180,8,60,[-90,0],'right','middle',"Inner Horutoto Ruins"," The game map prints Horutoto Ruins at (577, 768), arrow down; here the road ends to the west, so arrow and name stand there."),
'exit.zone_line:z4p6':([754,678],100,8,60,[-14,90],'center','top',"Full Moon Fountain"," Not on the game map. The way runs west and then south under the way to Inner Horutoto Ruins, so the arrow points south."),
'exit.zone_line:z4p4':([832,928],180,8,60,[-90,0],'right','middle',"Full Moon Fountain"," Not on the game map. The road past the exit turns west and ends there, so arrow and name stand there.")}
for l in d['labels']:
    a,an,g,n,o,al,va,t,note=S[l['id']]
    l['anchor']={'map':a}; l['arrow']={'angle':an,'gap':g,'length':n}
    l['label']={'text':t,'offset':o,'align':al,'valign':va}
    l['note']=l['note'].split(' The game')[0].split(' Not on')[0]+'.'*(not l['note'].split(' The game')[0].split(' Not on')[0].endswith('.'))+note
json.dump(d,open(p,'w'),indent=2)
