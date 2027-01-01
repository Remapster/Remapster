import json,subprocess,copy,sys
b=json.load(open('labels.json'))
for lid,t,dx,dy in [('place.drawbridge','region',0,0),('place.drawbridge','place',0,0),('place.north-gate','region',0,0),('place.north-gate','region',6,0),('place.north-gate','region',0,-12)]:
    d=copy.deepcopy(b)
    for l in d['labels']:
        if l['id']==lid:
            l['type']=t; l['label']['offset'][0]+=dx; l['label']['offset'][1]+=dy
    json.dump(d,open('scratch/try.json','w'))
    print('##',lid,t,dx,dy,flush=True)
    subprocess.run(['./mgpy','svgq.py','labels','-l','scratch/try.json','--label',lid,'--full'])
