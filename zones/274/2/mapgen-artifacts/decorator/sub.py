import json,sys
p='out/labels.json';d=json.load(open(p))
x,y=map(float,sys.argv[1:3])
for l in d['labels']:
    if l['id']=='lift.elevator.east':
        l['label']={"text":"Elevator","sub":"Ra'Kaznar\nInner Court","align":"left","valign":"middle","offset":[x,y]}
        l['leader']={"attach":"left","points":[],"shape":"straight","start":"dot"}
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
