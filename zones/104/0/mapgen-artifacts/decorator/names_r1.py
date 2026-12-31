import json
f='out/labels.json'; d=json.load(open(f))
N={n['id']:n for n in json.load(open('exits.json'))['names']}
a=N['teleport.maw_abyssea_left:217']; a['label']['offset']=[155,-45]
a['leader'].update(points=[[28,-38.5]],shape='elbow')
a['note']+='; leader led over the floor north of the tunnel to Carpenters\' Landing, off its mouth (F009)'
b=N['teleport.maw_present_right:82']; b['label'].update(offset=[119.5,-51],align='left',wrap=130,text='Jugner Forest [S]')
b['leader'].update(points=[[66.5,-50.97]],shape='elbow')
b['label']['offset'][1]=-50.97
b['note']+='; moved east of the brook, wrapped, so that its leader no longer crosses the way to Davoi (F010)'
d['labels']=[l for l in d['labels'] if l['id'] not in N]+[a,b]
json.dump(d,open(f,'w'),indent=2,ensure_ascii=False)
