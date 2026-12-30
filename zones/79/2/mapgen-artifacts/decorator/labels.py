import json
p='out/labels.json'; d=json.load(open(p)); L={l['id']:l for l in d['labels']}
a=L['exit.zone_line:z27g']; a['arrow'].update(angle=260,length=98); a['label'].update(offset=[-259,-170])
a['note']="exits.json: the exit label compose generates (rid:z27g>z1ib); arrow from the end of the drawn tunnel. Moved from (1087, 855) to the open water north-west: with the map's number under it, it lay on the name of z27c, and the land beside the tunnel holds only one of the two names (#92)"
a=L['exit.zone_line:z27a']; a['label']['offset'][1]=27; a['note']+="; 2 px up, so that name and number keep 3 px from the coast"
for i,dx in (('z27q',4),('z27s',-4)):
    a=L['exit.zone_line:'+i]; a['label']['offset'][0]+=dx; a['label']['offset'][1]-=9; a['note']+="; 9 px up, so that no grid line runs through the map's number"
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
