import json
p='out/labels.json';d=json.load(open(p))
P={
'z7h0':([836,607],180,20,'center',[-296,-62],'gamemap: printed at (540, 545); one line as there; arrow from the end of the drawn road, as on the game map'),
'z7h4':([948,1568],0,18,'center',[323,82],'gamemap: printed at (1271, 1650); arrow from the end of the drawn road'),
'z7h2':([1268,1375],0,18,'left',[132,0],'exits: the game map prints this name once, at (1271, 1650), for both roads; they end 370 px apart, so each has its own (E-05)'),
'z7h6':([508,1431],90,18,'center',[0,196],'exits: the game map draws this road but no name; arrow from the end of the drawn road'),
}
for l in d['labels']:
    a,ang,gap,al,off,n=P[l['id'].split(':')[1]]
    l['anchor']['map']=a;l['arrow'].update(angle=ang,gap=gap,length=84)
    l['label'].update(align=al,offset=off,valign='middle',wrap=640);l['note']=n
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
