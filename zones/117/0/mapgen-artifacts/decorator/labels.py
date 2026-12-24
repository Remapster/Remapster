import json
p='out/labels.json'; d=json.load(open(p)); L={l['id']:l for l in d['labels']}
def e(i,off,al,va,gap,ln,wrap,note):
    l=L['exit.zone_line:'+i]; l['label'].update(offset=off,align=al,valign=va,wrap=wrap); l['arrow'].update(gap=gap,length=ln); l['note']=note
    if wrap is None: l['label'].pop('wrap')
src='exits.json: the exit label compose generates; '
e('z392',[-264,-136],'left','middle',12,84,220,src+'gamemap: printed at (645, 317)')
e('z396',[187,-10],'left','middle',56,84,220,src+'gamemap: printed at (1685, 1007)')
e('z390',[-85,166],'left','middle',14,84,250,src+'gamemap: printed at (1057, 1793)')
e('z394',[132,-34],'left','middle',36,84,None,src+'the game map does not print it')
L['exit.zone_line:z392']['anchor']['map']=[847,392]
L['exit.zone_line:z390']['anchor']['map']=[993,1624]
for i in ('ahropahgo','crag'): L.pop(i,None)
L['ahropahgo']={"id":"ahropahgo","type":"region","anchor":{"map":[1142,1309]},"label":{"text":"Ahropahgo Pass","offset":[0,0],"align":"center","valign":"middle"},"note":"gamemap: printed at (1083, 1323), spaced wide across the walls; set close and moved east into the rock so that it crosses no wall"}
L['crag']={"id":"crag","type":"region","anchor":{"map":[1186,764]},"label":{"text":"Crag of Mea","offset":[304,-80],"align":"left","valign":"middle"},"leader":{"points":[[80,-80]],"shape":"elbow","start":"none"},"note":"gamemap: printed at (1613, 681)"}
d['labels']=list(L.values()); json.dump(d,open(p,'w'),indent=1)
