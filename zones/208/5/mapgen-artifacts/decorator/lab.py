import json
p='out/labels.json';d=json.load(open(p))
P={'exit.zone_line:z5sw':((1136,640),(1016,522),'(1016, 516)',[1136,640]),
   'exit.zone_line:z5sm':((487,1024),(340,906),'(340, 900)',None)}
for l in d['labels']:
    a,c,pr,_=P[l['id']]
    l['anchor']['map']=list(a)
    l['arrow'].update(angle=180.0,gap=48,length=84)
    l['label']={'text':'Western\nAltepa Desert','offset':[c[0]-a[0],c[1]-a[1]],'align':'center','valign':'middle'}
    l['note']=f"gamemap: printed at {pr}, in these two lines over the arrow; text also in exits.json"
json.dump(d,open(p,'w'),indent=2)
